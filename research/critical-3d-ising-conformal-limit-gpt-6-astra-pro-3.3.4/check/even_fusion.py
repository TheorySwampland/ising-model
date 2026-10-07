#!/usr/bin/env python3
"""Exact finite checks for work/even-fusion.md; no external dependency.

Run from the repository root:
  uv run python research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/check/even_fusion.py

All finite-spin comparisons use rational high-temperature edge weights and
integer spin enumeration. The limiting counterexample is proved in the note.
"""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations
from math import prod
from pathlib import Path
import json
import random


class Poly:
    """Tiny exact multivariate polynomial ring, used only for identity checks."""

    def __init__(self, value=0):
        if isinstance(value, dict):
            self.coeff = {m: c for m, c in value.items() if c}
        elif isinstance(value, Poly):
            self.coeff = dict(value.coeff)
        else:
            self.coeff = {(): value} if value else {}

    def __add__(self, other):
        out = defaultdict(int, self.coeff)
        for m, c in Poly(other).coeff.items():
            out[m] += c
        return Poly(out)

    __radd__ = __add__

    def __neg__(self):
        return Poly({m: -c for m, c in self.coeff.items()})

    def __sub__(self, other):
        return self + -Poly(other)

    def __rsub__(self, other):
        return Poly(other) + -self

    def __mul__(self, other):
        out = defaultdict(int)
        for m, c in self.coeff.items():
            for n, d in Poly(other).coeff.items():
                out[tuple(sorted(m + n))] += c * d
        return Poly(out)

    __rmul__ = __mul__

    def __pow__(self, exponent):
        assert isinstance(exponent, int) and exponent >= 0
        out = Poly(1)
        for _ in range(exponent):
            out *= self
        return out


def symbolic_check():
    t, u, g, h, f, p, q, v, w = [
        Poly({(name,): 1}) for name in "t u g h f p q v w".split()
    ]
    z = 1 + t * g + u * h + t * u * f
    gab = g + t + u * f + t * u * h
    gcd = h + t * f + u + t * u * g
    four = f + t * h + u * g + t * u
    residual_cov = four * z - gab * gcd - (1 - t**2) * (1 - u**2) * (f - g * h)
    gac = p + t * w + u * v + t * u * q
    gbd = q + t * v + u * w + t * u * p
    gad = v + t * q + u * p + t * u * w
    gbc = w + t * p + u * q + t * u * v
    expanded_w = (
        (1 + t**2) * (1 + u**2) * (p * q + v * w)
        + 2 * t * (1 + u**2) * (p * v + q * w)
        + 2 * u * (1 + t**2) * (p * w + q * v)
        + 2 * t * u * (p**2 + q**2 + v**2 + w**2)
    )
    residual_w = gac * gbd + gad * gbc - expanded_w
    assert not residual_cov.coeff
    assert not residual_w.coeff
    return {"covariance_identity": "exact", "cross_wick_identity": "exact"}


def enumerate_spin(n, edges, corner=(0, 1, 2, 3)):
    """edges=(i,j,tanh(K)); return exact corner moments and deficits."""
    a, b, c, d = corner
    monomials = ((a, b), (c, d), (a, c), (b, d), (a, d), (b, c), (a, b, c, d))
    denominator = 0
    numerator = [0] * len(monomials)
    integer_edges = [(i, j, t.numerator, t.denominator) for i, j, t in edges]
    for mask in range(1 << n):
        spin = [1 - 2 * ((mask >> i) & 1) for i in range(n)]
        weight = prod(den + num * spin[i] * spin[j] for i, j, num, den in integer_edges)
        denominator += weight
        for k, indexes in enumerate(monomials):
            numerator[k] += weight * prod(spin[i] for i in indexes)
    gab, gcd, gac, gbd, gad, gbc, four = [Q(x, denominator) for x in numerator]
    covariance = four - gab * gcd
    wick = gac * gbd + gad * gbc
    return {
        "C": covariance,
        "W": wick,
        "D": (wick - covariance) / wick if wick else None,
        "minus_U": wick - covariance,
        "single_cross": 2 * gac * gbd,
        "close_pair": 2 * gab * gcd,
    }


def coefficient(t, u):
    return (1 - t * t) * (1 - u * u) / ((1 + t * t) * (1 + u * u) + 4 * t * u)


def random_graph_check():
    rng = random.Random(20261007)
    count = 0
    zero_wick = 0
    minimum_slack = None
    for n in range(4, 10):
        for _ in range(20):
            edges = []
            for i, j in combinations(range(n), 2):
                if (i, j) in ((0, 1), (2, 3)) or rng.random() < 0.42:
                    edges.append((i, j, Q(rng.randrange(1, 10), 13)))
            t = next(z for i, j, z in edges if (i, j) == (0, 1))
            u = next(z for i, j, z in edges if (i, j) == (2, 3))
            value = enumerate_spin(n, edges)
            slack = coefficient(t, u) * value["W"] - value["C"]
            assert value["C"] >= 0
            assert slack >= 0, (n, edges, value)
            count += 1
            zero_wick += value["W"] == 0
            if value["W"]:
                relative = slack / value["W"]
                minimum_slack = relative if minimum_slack is None else min(minimum_slack, relative)
    return {
        "graph_count": count,
        "vertex_range": [4, 9],
        "seed": 20261007,
        "comparison": "exact rational",
        "zero_wick_count": zero_wick,
        "minimum_normalized_slack": str(minimum_slack),
    }


def equality_check():
    count = 0
    for t in (Q(0), Q(1, 9), Q(2, 5), Q(4, 5)):
        for u in (Q(0), Q(1, 7), Q(3, 5), Q(8, 9)):
            for s in (Q(1, 10), Q(1, 2), Q(9, 10)):
                edges = [(0, 1, t), (2, 3, u), (0, 2, s), (1, 3, s)]
                value = enumerate_spin(4, edges)
                assert value["D"] == 1 - coefficient(t, u)
                count += 1
    return {"four_cycle_equality_count": count, "comparison": "exact rational"}


def rectangle(r, big_r, tau):
    """Perimeter graph: corner order around the cycle is a,b,d,c."""
    coordinate = (
        [(0, y) for y in range(r)]
        + [(x, r) for x in range(big_r)]
        + [(big_r, y) for y in range(r, 0, -1)]
        + [(x, 0) for x in range(big_r, 0, -1)]
    )
    n = len(coordinate)
    assert n == 2 * (r + big_r) and len(set(coordinate)) == n
    edges = [(i, (i + 1) % n, tau) for i in range(n)]
    corner = tuple(coordinate.index(c) for c in ((0, 0), (0, r), (big_r, 0), (big_r, r)))
    return n, edges, corner


def perimeter_deficit(r, tau):
    x2 = tau ** (2 * r)
    return 8 * x2 / (1 + 6 * x2 + x2 * x2)


def rectangle_check():
    count = 0
    for r, big_r in ((1, 1), (1, 3), (2, 2), (2, 3), (3, 3)):
        for tau in (Q(1, 5), Q(1, 2), Q(4, 5)):
            n, edges, corner = rectangle(r, big_r, tau)
            value = enumerate_spin(n, edges, corner)
            expected = perimeter_deficit(r, tau)
            assert value["D"] == expected
            x, y = tau**r, tau**big_r
            assert value["minus_U"] == 8 * x * x * y * y / (1 + x * x * y * y)**2
            assert value["minus_U"] / value["close_pair"] == 4 * y * y / (1 + y * y)**2
            count += 1
    table = []
    tau = Q(1, 4)
    for big_r in (10, 20, 40, 80, 160):
        r = big_r // 10
        table.append({
            "R": big_r,
            "r": r,
            "tau": str(tau),
            "D_exact": str(perimeter_deficit(r, tau)),
            "D_decimal": float(perimeter_deficit(r, tau)),
            "D_at_fixed_r_1": float(perimeter_deficit(1, tau)),
        })
    return {"direct_perimeter_enumeration_count": count, "mesoscopic_table": table}


def connected(n, edges, mask, a, b):
    reached = {a}
    for _ in range(n):
        before = len(reached)
        for k, (i, j, _) in enumerate(edges):
            if (mask >> k) & 1 and (i in reached or j in reached):
                reached.update((i, j))
        if len(reached) == before:
            break
    return b in reached


def parity_law(n, edges, sources):
    out = []
    for mask in range(1 << len(edges)):
        boundary = 0
        weight = Q(1)
        for k, (i, j, t) in enumerate(edges):
            if (mask >> k) & 1:
                boundary ^= (1 << i) | (1 << j)
                weight *= t
        if boundary == sources:
            out.append((mask, weight))
    z = sum(weight for _, weight in out)
    assert z > 0
    return [(mask, weight / z) for mask, weight in out]


def bernoulli_connection(n, edges, forced=0, either_pair=False):
    free = [k for k in range(len(edges)) if not (forced >> k) & 1]
    answer = Q(0)
    for subset in range(1 << len(free)):
        mask, probability = forced, Q(1)
        for j, k in enumerate(free):
            q = edges[k][2] ** 2
            if (subset >> j) & 1:
                mask |= 1 << k
                probability *= q
            else:
                probability *= 1 - q
        event = connected(n, edges, mask, 0, 1)
        if either_pair:
            event = event or connected(n, edges, mask, 2, 3)
        if event:
            answer += probability
    return answer


def parity_support_check():
    graph_list = [
        (4, [(0, 1, Q(1, 3)), (2, 3, Q(2, 5)), (0, 2, Q(1, 2)), (1, 3, Q(1, 2))]),
        (4, [(i, j, Q(i + j + 1, 9)) for i, j in combinations(range(4), 2)]),
        (5, [(0, 4, Q(1, 3)), (1, 4, Q(2, 3)), (2, 4, Q(1, 2)), (3, 4, Q(3, 5))]),
    ]
    output = []
    for n, edges in graph_list:
        first = parity_law(n, edges, (1 << 0) | (1 << 2))
        second = parity_law(n, edges, (1 << 1) | (1 << 3))
        probability = sum(
            wa * wb * bernoulli_connection(n, edges, ma | mb)
            for ma, wa in first for mb, wb in second
        )
        value = enumerate_spin(n, edges)
        assert probability == value["minus_U"] / value["single_cross"]
        minorization = bernoulli_connection(n, edges, either_pair=True)
        assert probability >= minorization
        assert value["D"] >= minorization
        output.append({
            "vertices": n,
            "edges": len(edges),
            "current_connection_exact": str(probability),
            "bernoulli_minorization_exact": str(minorization),
        })
    return {"source_parity_support_cases": output}


def field_moment(n, edges, field):
    integer_edges = [(i, j, t.numerator, t.denominator) for i, j, t in edges]
    integer_field = [(u.numerator, u.denominator) for u in field]
    denominator, first, second, pair = 0, 0, 0, 0
    for mask in range(1 << n):
        spin = [1 - 2 * ((mask >> i) & 1) for i in range(n)]
        weight = prod(den + num * spin[i] * spin[j] for i, j, num, den in integer_edges)
        weight *= prod(den + num * spin[i] for i, (num, den) in enumerate(integer_field))
        denominator += weight
        first += weight * spin[0]
        second += weight * spin[1]
        pair += weight * spin[0] * spin[1]
    return Q(first, denominator), Q(second, denominator), Q(pair, denominator)


def field_response_check():
    rng = random.Random(20261008)
    count = 0
    for n in range(2, 8):
        for _ in range(16):
            edges = [
                (i, j, Q(rng.randrange(1, 8), 11))
                for i, j in combinations(range(n), 2)
                if (i, j) == (0, 1) or rng.random() < 0.5
            ]
            t = next(value for i, j, value in edges if (i, j) == (0, 1))
            field = [Q(rng.randrange(8), 9) for _ in range(n)]
            _, _, g_zero = field_moment(n, edges, [Q(0)] * n)
            m_a, m_b, g_field = field_moment(n, edges, field)
            delta = g_field - g_zero
            assert 0 <= delta <= (1 - t) * m_a * m_b
            count += 1
    # Infinite fields can be represented exactly by high-temperature factor 1+sigma.
    for t in (Q(0), Q(1, 3), Q(4, 5)):
        edges = [(0, 1, t)]
        _, _, g_zero = field_moment(2, edges, [Q(0), Q(0)])
        m_a, m_b, g_field = field_moment(2, edges, [Q(1), Q(1)])
        assert g_field - g_zero == (1 - t) * m_a * m_b
    return {"nonnegative_field_graph_count": count, "sharp_pinned_pair_count": 3,
            "comparison": "exact rational", "seed": 20261008}


def main():
    result = {
        "status": "all checks passed",
        "arithmetic": "exact rational; only table display uses floating point",
        "symbolic": symbolic_check(),
        "random_graph": random_graph_check(),
        "sharpness": equality_check(),
        "rectangle": rectangle_check(),
        "parity_support": parity_support_check(),
        "field_response": field_response_check(),
        "limitation": "Finite checks support the included proofs; no inference about the full critical Z^3 scaling limit is made.",
    }
    target = Path(__file__).with_name("even_fusion_result.json")
    target.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
