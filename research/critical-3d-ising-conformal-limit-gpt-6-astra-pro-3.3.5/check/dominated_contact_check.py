"""Exact finite calibrations for DC8/DC10; no critical-limit numerical claim.

Run from the unit: uv run --offline python check/dominated_contact_check.py
Only Python's standard library is used. All probabilities and moments are
Fractions. The Gaussian moment uses Wick recursion on the same polynomial
at every order. Finite checks supplement, and do not prove, the general
clock comparison or the infinite-volume statements.
"""
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import prod
from pathlib import Path
import hashlib
import json


def cmul(x, y):
    return (x[0] * y[0] - x[1] * y[1],
            x[0] * y[1] + x[1] * y[0])


def cprod(xs):
    out = (F(1), F(0))
    for x in xs:
        out = cmul(out, x)
    return out


fourier_cases = 0
for n in (2, 4, 6):
    factor = F(2) ** (1 - n // 2)
    for eps in product((-1, 1), repeat=n):
        sc = [(F(1, 2), F(e, 2)) for e in eps]
        tc = [(F(1, 2), F(-e, 2)) for e in eps]
        s, t = cprod(sc), cprod(tc)
        difference = (s[0] - t[0], s[1] - t[1])
        expected = factor if sum(eps) % 4 == 2 else F(0)
        assert difference[0] == 0
        assert abs(difference[1]) == expected
        rhs = [F(0), F(0)]
        for mask in range(1 << n):
            if mask.bit_count() % 2:
                c = cprod([sc[j] if mask >> j & 1 else tc[j]
                           for j in range(n)])
                rhs[0] += factor * c[0]
                rhs[1] += factor * c[1]
        assert tuple(rhs) == (expected, F(0))
        fourier_cases += 1


def ising_law(n, edges, ts):
    unnormalized = {}
    for spin in product((-1, 1), repeat=n):
        unnormalized[spin] = prod(
            (1 + t * spin[a] * spin[b])
            for (a, b), t in zip(edges, ts)
        )
    z = sum(unnormalized.values())
    assert z > 0
    return {s: w / z for s, w in unnormalized.items()}


def mean(law, fn):
    return sum(p * fn(s) for s, p in law.items())


edges = ((0, 1), (1, 2), (2, 3), (3, 0))
reference = ising_law(4, edges, (F(1, 3),) * 4)
covariance = tuple(tuple(mean(reference, lambda s, i=i, j=j: s[i] * s[j])
                         for j in range(4)) for i in range(4))
terms = (((0, 1), F(1)), ((0, 1, 2, 3), F(-2, 3)))


def observable(spin):
    return sum(b * prod(spin[i] for i in a) for a, b in terms)


polynomial = defaultdict(F)
for a, b in terms:
    coeff = abs(b) * F(2) ** (1 - len(a) // 2)
    for mask in range(1 << len(a)):
        if mask.bit_count() % 2:
            powers = [0] * 8
            for j, i in enumerate(a):
                powers[i + (0 if mask >> j & 1 else 4)] += 1
            polynomial[tuple(powers)] += coeff
polynomial = dict(polynomial)


def eval_poly(s, t):
    values = s + t
    return sum(c * prod(values[i] ** p for i, p in enumerate(powers))
               for powers, c in polynomial.items())


@lru_cache(None)
def wick(powers):
    if sum(powers) % 2:
        return F(0)
    if not any(powers):
        return F(1)
    i = next(j for j, p in enumerate(powers) if p)
    remaining = list(powers)
    remaining[i] -= 1
    total = F(0)
    for j, count in enumerate(remaining):
        if count:
            rest = remaining.copy()
            rest[j] -= 1
            total += count * covariance[i][j] * wick(tuple(rest))
    return total


power_poly = {(0,) * 8: F(1)}
gaussian_moments = {}
gaussian_term_counts = {}
for order in range(1, 7):
    out = defaultdict(F)
    for ps, c in power_poly.items():
        for qs, d in polynomial.items():
            out[tuple(p + q for p, q in zip(ps, qs))] += c * d
    power_poly = dict(out)
    if order % 2 == 0:
        gaussian_moments[order] = sum(
            c * wick(ps[:4]) * wick(ps[4:])
            for ps, c in power_poly.items()
        )
        gaussian_term_counts[order] = len(power_poly)

positive_majorant = {
    order: sum(ps * pt * eval_poly(s, t) ** order
               for s, ps in reference.items() for t, pt in reference.items())
    for order in (2, 4, 6)
}
assert all(positive_majorant[o] <= gaussian_moments[o] for o in (2, 4, 6))

comparisons = []
for signs in product((-1, 1), repeat=4):
    law = ising_law(4, edges, tuple(F(s, 3) for s in signs))
    ey = mean(law, observable)
    for order in (2, 4, 6):
        centered = mean(law, lambda s: (observable(s) - ey) ** order)
        replica = sum(ps * pt * (observable(s) - observable(t)) ** order
                      for s, ps in law.items() for t, pt in law.items())
        assert 0 <= centered <= replica <= positive_majorant[order]
        comparisons.append({
            "signs": signs, "order": order, "centered": str(centered),
            "replica_difference": str(replica),
            "positive_clock_majorant": str(positive_majorant[order]),
            "same_polynomial_gaussian": str(gaussian_moments[order]),
        })

triangle_edges = ((0, 1), (1, 2), (2, 0))
triangle_positive = ising_law(3, triangle_edges, (F(1, 2),) * 3)
triangle_signed = ising_law(
    3, triangle_edges, (F(-1, 2), F(1, 2), F(1, 2)))
mp = mean(triangle_positive, lambda s: s[0] * s[1])
ms = mean(triangle_signed, lambda s: s[0] * s[1])
assert (mp, 1 - mp * mp, ms, 1 - ms * ms) == (
    F(2, 3), F(5, 9), F(-2, 7), F(45, 49))
assert 1 - ms * ms > 1 - mp * mp

script = Path(__file__).read_bytes()
result = {
    "batch": 12,
    "status": "all_exact_finite_calibrations_passed",
    "author": "root; author calibration, separate proof review required",
    "scope": [
        "Formal Fourier coefficient identity DC8 on even sets of size 2,4,6",
        "Four-cycle: all 16 sign patterns, mixed degree-2/4 Y, moments 2,4,6",
        "Same Gaussian polynomial and covariance used for every moment",
        "Triangle centered-positive-Ising-variance shortcut fails exactly",
        "No inference of critical asymptotics or finite-tilt estimates from enumeration",
    ],
    "arithmetic": "fractions.Fraction throughout; Gaussian Wick recursion",
    "fourier_cases": fourier_cases,
    "moment_chains": len(comparisons),
    "gaussian_polynomial_monomials": len(polynomial),
    "gaussian_power_monomials": gaussian_term_counts,
    "positive_covariance": [[str(x) for x in row] for row in covariance],
    "triangle": {"positive_mean": str(mp), "positive_variance": str(1 - mp * mp),
                 "signed_mean": str(ms), "signed_variance": str(1 - ms * ms)},
    "comparisons": comparisons,
    "script_sha256": hashlib.sha256(script).hexdigest(),
}
out_path = Path(__file__).with_suffix(".json")
out_path.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({k: result[k] for k in (
    "status", "fourier_cases", "moment_chains",
    "gaussian_polynomial_monomials", "gaussian_power_monomials",
    "triangle", "script_sha256")}, ensure_ascii=False))
