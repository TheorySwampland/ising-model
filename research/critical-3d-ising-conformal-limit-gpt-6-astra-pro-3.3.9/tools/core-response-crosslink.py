"""Exact two-parameter EF13 diagnostic on a nearest-neighbor cube subgraph.

Cycle edges have transmission t, crosslink 1--6 has transmission s, and the
prospective response edge 0--3 has coefficient zero. Whole polynomials are
computed by standard-library integer and Fraction arithmetic, not sampling.
"""
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from math import comb, gcd
from pathlib import Path
import json

coordinates = [
    [0, 0, 0], [0, 0, 1], [0, 1, 1], [0, 1, 0],
    [1, 1, 0], [1, 1, 1], [1, 0, 1], [1, 0, 0],
]
cycle = [(i, (i + 1) % 8) for i in range(8)]
cross, response = (1, 6), (0, 3)
edges = cycle + [cross]
edge_mask = sum(1 << i for i in response)

def clean(poly):
    return {degree: value for degree, value in poly.items() if value}

def add(*polys):
    out = defaultdict(int)
    for poly in polys:
        for degree, value in poly.items():
            out[degree] += value
    return clean(out)

def scale(poly, factor):
    return clean({degree: factor * value for degree, value in poly.items()})

def multiply(left, right):
    out = defaultdict(int)
    for (a, b), x in left.items():
        for (c, d), y in right.items():
            out[(a + c, b + d)] += x * y
    return clean(out)

def entries(poly):
    return [[a, b, int(poly[(a, b)])] for a, b in sorted(poly)]

def expression(poly):
    if not poly:
        return "0"
    pieces = []
    for (a, b), value in sorted(poly.items()):
        factors = [str(abs(value))]
        if a:
            factors.append("t" if a == 1 else "t**" + str(a))
        if b:
            factors.append("s" if b == 1 else "s**" + str(b))
        term = "*".join(factors)
        pieces.append(("-" if value < 0 else "+") + term)
    out = " ".join(pieces)
    return out[1:] if out.startswith("+") else out

def divide_t_linear(poly, sign):
    """Return q when poly=(1+sign*t)*q exactly, and None otherwise."""
    if not poly:
        return None
    degree_t = max(a for a, _ in poly)
    if degree_t == 0:
        return None
    out = {}
    for b in {b for _, b in poly}:
        previous = 0
        for a in range(degree_t + 1):
            value = poly.get((a, b), 0) - sign * previous
            if a == degree_t:
                if value:
                    return None
            elif value:
                out[(a, b)] = value
            previous = value
    return clean(out)

def factor_trivial(poly):
    if not poly:
        return {"zero": True, "remaining": {}}
    content = 0
    for value in poly.values():
        content = gcd(content, abs(value))
    minimum_t = min(a for a, _ in poly)
    minimum_s = min(b for _, b in poly)
    remaining = {(a - minimum_t, b - minimum_s): value // content
                 for (a, b), value in poly.items()}
    powers = []
    for sign in (-1, 1):
        count = 0
        while True:
            quotient = divide_t_linear(remaining, sign)
            if quotient is None:
                break
            remaining = quotient
            count += 1
        powers.append(count)
    rebuilt = remaining
    for sign, count in zip((-1, 1), powers):
        for _ in range(count):
            rebuilt = multiply(rebuilt, {(0, 0): 1, (1, 0): sign})
    rebuilt = {(a + minimum_t, b + minimum_s): value * content
               for (a, b), value in rebuilt.items()}
    assert clean(rebuilt) == clean(poly)
    return {"content": content, "power_t": minimum_t,
            "power_s": minimum_s, "power_1_minus_t": powers[0],
            "power_1_plus_t": powers[1], "remaining": remaining}

def serial_factor(factor):
    if factor.get("zero"):
        return {"zero": True}
    return {key: (entries(value) if key == "remaining" else value)
            for key, value in factor.items()}

def bernstein_certificate(poly):
    if not poly:
        return {"kind": "identically_zero"}
    nt = max(a for a, _ in poly)
    ns = max(b for _, b in poly)
    matrix = []
    for i in range(nt + 1):
        row = []
        for j in range(ns + 1):
            value = sum(
                Fraction(c * comb(i, a) * comb(j, b),
                         comb(nt, a) * comb(ns, b))
                for (a, b), c in poly.items() if a <= i and b <= j
            )
            row.append(value)
        matrix.append(row)
    minimum = min(value for row in matrix for value in row)
    return {
        "kind": ("nonnegative_bernstein_certificate"
                 if minimum >= 0 else "bernstein_sign_inconclusive"),
        "degrees": [nt, ns], "minimum_coefficient": str(minimum),
        "coefficient_rows": [[str(value) for value in row] for row in matrix],
    }

def positive_power_certificate(poly):
    """Write R=P+s(1-s**2)D, with nonnegative integer coefficients."""
    dpoly = {(a, 0): -c for (a, b), c in poly.items() if b == 3 and c < 0}
    correction = multiply(dpoly, {(0, 1): 1, (0, 3): -1})
    ppoly = add(poly, scale(correction, -1))
    assert add(ppoly, correction) == poly
    certified = all(c >= 0 for c in ppoly.values())
    degree = max((a for a, _ in poly), default=0)
    palindromic = all(
        ppoly.get((a, b), 0) == ppoly.get((degree-a, b), 0)
        for a in range(degree+1) for b in range(4)
    ) and all(dpoly.get((a, 0), 0) == dpoly.get((degree-a, 0), 0)
              for a in range(degree+1))
    return {
        "kind": ("nonnegative_power_plus_s_one_minus_s_squared"
                 if certified else "power_certificate_inconclusive"),
        "P_coefficients_t_s": entries(ppoly),
        "D_coefficients_t": [[a, c] for (a, _), c in sorted(dpoly.items())],
        "palindromic_degree": degree if palindromic else None,
        "P_half_vectors_by_s_degree": [
            [ppoly.get((a, b), 0) for a in range(degree//2+1)]
            for b in range(4)
        ] if palindromic else None,
        "D_half_vector": [
            dpoly.get((a, 0), 0) for a in range(degree//2+1)
        ] if palindromic else None,
    }

def substitute_s(poly, value):
    out = defaultdict(int)
    for (a, b), c in poly.items():
        out[(a, 0)] += c * value ** b
    return clean(out)

def diagonal(poly):
    out = defaultdict(int)
    for (a, b), c in poly.items():
        out[(a + b, 0)] += c
    return clean(out)

# 512 high-temperature edge subsets, with actual parity.
moments = [defaultdict(int) for _ in range(256)]
for subset in range(1 << len(edges)):
    boundary = dt = ds = 0
    for k, (i, j) in enumerate(edges):
        if (subset >> k) & 1:
            boundary ^= (1 << i) | (1 << j)
            if k < 8:
                dt += 1
            else:
                ds += 1
    moments[boundary][(dt, ds)] += 1
moments = [clean(poly) for poly in moments]
z, ze = moments[0], moments[edge_mask]

@lru_cache(None)
def covariance_numerator(mask):
    return add(multiply(moments[mask ^ edge_mask], z),
               scale(multiply(moments[mask], ze), -1))

def gap_numerator(source):
    mask = sum(1 << i for i in source)
    pair_masks = [(1 << i) | (1 << j) for i, j in combinations(source, 2)]
    terms = [multiply(covariance_numerator(pair), moments[mask ^ pair])
             for pair in pair_masks]
    terms.append(scale(multiply(covariance_numerator(mask), z), -1))
    return add(*terms)

cases = []
for source in combinations(range(8), 6):
    if all(i in source for i in response):
        continue
    poly = gap_numerator(source)
    factor = factor_trivial(poly)
    certificate = bernstein_certificate(factor["remaining"])
    cases.append({
        "source": list(source),
        "omitted": [i for i in range(8) if i not in source],
        "response_endpoint_overlap": len(set(source) & set(response)),
        "gap_times_Z_cubed": expression(poly),
        "coefficients_t_s": entries(poly),
        "factorization": serial_factor(factor),
        "remaining_polynomial": expression(factor["remaining"]),
        "remaining_sign_certificate": certificate,
        "positive_power_certificate": positive_power_certificate(factor["remaining"]),
        "s_zero_factorization": serial_factor(factor_trivial(substitute_s(poly, 0))),
        "s_one_factorization": serial_factor(factor_trivial(substitute_s(poly, 1))),
        "s_equals_t_factorization": serial_factor(factor_trivial(diagonal(poly))),
    })

all_proved = all(case["remaining_sign_certificate"]["kind"] in
                 {"nonnegative_bernstein_certificate", "identically_zero"}
                 for case in cases)
record = {
    "kind": "exact_symbolic_crosslink_diagnostic",
    "coordinates": coordinates,
    "cycle_edges_transmission_t": [list(e) for e in cycle],
    "cross_edge_transmission_s": list(cross),
    "response_edge": list(response),
    "response_edge_coefficient": 0,
    "source_scope": "six distinct sites; response overlap zero or one",
    "Z_even": expression(z),
    "Z_response": expression(ze),
    "parameter_domain": "0 <= t,s < 1",
    "normalization": "full EF13 RHS minus LHS, multiplied by Z_even**3",
    "cases": cases,
    "status": ("all_thirteen_exact_sign_certificates"
               if all_proved else "some_exact_polynomial_signs_unresolved"),
    "run_history": [
        "Initial SymPy-dependent version stopped at import before computation.",
        "Successful version uses standard-library integer/Fraction arithmetic.",
    ],
}
output = Path(__file__).resolve().parents[1] / "output/core-response-crosslink.json"
output.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({
    "output": str(output), "Z": expression(z), "Z_response": expression(ze),
    "case_count": len(cases), "status": record["status"],
}))
for case in cases:
    factor = case["factorization"]
    print(json.dumps({
        "omitted": case["omitted"],
        "factor": {key: value for key, value in factor.items() if key != "remaining"},
        "certificate": case["remaining_sign_certificate"]["kind"],
        "minimum_bernstein": case["remaining_sign_certificate"].get("minimum_coefficient"),
        "positive_power_certificate": {
            key: value for key, value in case["positive_power_certificate"].items()
            if key not in {"P_coefficients_t_s", "D_coefficients_t"}
        },
    }))
