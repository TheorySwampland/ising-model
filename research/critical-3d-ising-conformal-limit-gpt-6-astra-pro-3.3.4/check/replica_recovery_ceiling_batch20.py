#!/usr/bin/env python3
"""Exact RL normalization, positive-lift, and finite-polynomial checks.

Run with: uv run python check/replica_recovery_ceiling_batch20.py
No numerical integration, sampled spins, downloaded package, or symbolic CAS.
"""

from argparse import ArgumentParser
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb, factorial
from pathlib import Path
import json


def gaussian(k):
    return factorial(2 * k) // (2**k * factorial(k))


def deficit(k):
    return 0 if k < 2 else 2 * comb(2 * k, 4) * gaussian(k - 2)


def add(poly, key, value):
    poly[key] += value


def univariate_product(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def certificate(r):
    n = r + 1
    normalizer = comb(n + 2, 2)
    residual = [
        F((-1)**j * comb(n + 2, n - j), normalizer * 2**j * factorial(j))
        for j in range(n + 1)
    ]
    assert residual[0] == 1
    p = [-residual[j] for j in range(1, n + 1)]
    p_squared = univariate_product(p, p)
    factor = [F(0)] * (len(p_squared) + 1)
    for j, value in enumerate(p):
        factor[j] += 2 * value
    for j, value in enumerate(p_squared):
        factor[j + 1] -= value
    h = defaultdict(F)
    for k, value in enumerate(factor):
        for j in range(k + 1):
            term = value * comb(k, j)
            add(h, (j + 2, k - j), term)
            add(h, (j + 1, k - j + 1), -2 * term)
            add(h, (j, k - j + 2), term)
    h = {key: value for key, value in h.items() if value}
    expected_h = sum(value * gaussian(i) * gaussian(j) for (i, j), value in h.items())
    cost = sum(
        abs(value) * (deficit(i) * gaussian(j) + gaussian(i) * deficit(j))
        for (i, j), value in h.items()
    ) / 2
    integral = sum(
        a * b * 2**(i + j) * factorial(i + j + 1)
        for i, a in enumerate(residual)
        for j, b in enumerate(residual)
    )
    assert integral == F(1, normalizer)
    assert expected_h == 1 - integral
    ceiling = 1 - expected_h / 2
    assert ceiling == F(1, 2) + F(1, (r + 2) * (r + 3))
    assert cost > 0

    # Check the pointwise identity after multiplying by u+v, with exact
    # rational values including zeros, independent of any spin measure.
    point_checks = 0
    for u, v in product([F(0), F(1, 7), F(1, 2), F(1), F(3), F(11, 2)], repeat=2):
        total = u + v
        difference = u - v
        poly_value = sum(value * u**i * v**j for (i, j), value in h.items())
        residual_value = sum(value * total**j for j, value in enumerate(residual))
        assert difference**2 - total * poly_value == difference**2 * residual_value**2
        point_checks += 1
    return {
        "r": r,
        "p": p,
        "h": h,
        "ceiling": ceiling,
        "cost": cost,
        "integral": integral,
        "point_checks": point_checks,
    }


def spin_law(n, edges):
    weighted = []
    for sigma in product([-1, 1], repeat=n):
        weight = F(1)
        for u, v, t in edges:
            assert 0 <= t < 1
            weight *= 1 + t * sigma[u] * sigma[v]
        weighted.append((sigma, weight))
    total = sum(weight for _, weight in weighted)
    return [(sigma, weight / total) for sigma, weight in weighted]


def check_source(n, edges, w, certs, count):
    law = spin_law(n, edges)
    enriched = [(sigma, prob, sum(a * b for a, b in zip(w, sigma))) for sigma, prob in law]
    variance = sum(prob * x**2 for _, prob, x in enriched)
    assert variance > 0
    max_degree = max(max(i, j) for c in certs for i, j in c["h"])
    moments = [sum(prob * x**(2 * k) for _, prob, x in enriched) / variance**k for k in range(max_degree + 1)]
    delta = (3 - moments[2]) / 2
    assert 0 <= delta <= 1
    for k, value in enumerate(moments):
        assert 0 <= gaussian(k) - value <= deficit(k) * delta
        count["moment_deficit"] += 1
    abs_source = sum(prob * abs(x) for _, prob, x in enriched)
    full_error_formula = (1 - abs_source**2 / variance) / 2
    full_error = F(0)
    full_prediction = F(0)
    marginal = defaultdict(F)
    signed = defaultdict(F)
    plus_total = minus_total = F(0)
    for sigma, p_sigma, x in enriched:
        for tau, p_tau, y in enriched:
            base = p_sigma * p_tau
            plus = base * (x + y)**2 / (4 * variance)
            minus = base * (x - y)**2 / (4 * variance)
            mass = plus + minus
            sign_mass = plus - minus
            plus_total += plus
            minus_total += minus
            full_error += min(plus, minus)
            if mass:
                full_prediction += sign_mass**2 / mass
            q = tuple(a * b for a, b in zip(sigma, tau))
            marginal[q] += mass
            signed[q] += sign_mass
            count["replica_atom"] += 1
    assert plus_total == minus_total == F(1, 2)
    assert full_error == full_error_formula
    direct_b = sum(
        p_sigma * p_tau * 2 * x*x * y*y / (variance * (x*x + y*y))
        for _, p_sigma, x in enriched
        for _, p_tau, y in enriched
        if x*x + y*y
    )
    assert full_prediction == direct_b
    assert 0 <= full_prediction <= 1
    count["full_lift"] += 1

    # RL14 expectation is checked against the exact rational two-replica
    # expectation, rather than only its Gaussian special case.
    for cert in certs:
        expected_h = sum(value * moments[i] * moments[j] for (i, j), value in cert["h"].items())
        assert expected_h <= 2 * (1 - direct_b)
        assert direct_b <= 1 - expected_h / 2 <= cert["ceiling"] + cert["cost"] * delta
        count["finite_polynomial_law"] += 1

    correlation = {
        (u, v): sum(prob * sigma[u] * sigma[v] for sigma, prob, _ in enriched)
        for u in range(n) for v in range(n)
    }
    source_linear = {
        u: sum(prob * x * sigma[u] for sigma, prob, x in enriched)
        for u in range(n)
    }
    source_even = {
        (u, v): sum(prob * x*x * sigma[u] * sigma[v] for sigma, prob, x in enriched)
        for u in range(n) for v in range(n)
    }
    least_error = F(1, 2)
    greatest_observed_prediction = F(0)
    for mask in range(2**n):
        sites = [v for v in range(n) if mask & (1 << v)]
        nu = defaultdict(F)
        d = defaultdict(F)
        for q, mass in marginal.items():
            key = tuple(q[v] for v in sites)
            nu[key] += mass
            d[key] += signed[q]
        assert sum(nu.values()) == 1
        assert sum(d.values()) == 0
        error = sum((mass - abs(d[q])) / 2 for q, mass in nu.items())
        prediction = sum(d[q]**2 / mass for q, mass in nu.items() if mass)
        assert full_error <= error <= F(1, 2)
        assert 0 <= prediction <= full_prediction
        count["observation_data_processing"] += 1
        least_error = min(least_error, error)
        greatest_observed_prediction = max(greatest_observed_prediction, prediction)
        for choice in range(3):
            a = {v: F(1) if choice == 0 else F((-1)**v) if choice == 1 else F(v + 1, v + 2) for v in sites}
            t = {q: sum(a[v] * q[j] for j, v in enumerate(sites)) for q in nu}
            h = sum(d[q] * t[q] for q in nu)
            second = sum(nu[q] * t[q]**2 for q in nu)
            direct_h = sum(a[v] * source_linear[v]**2 / variance for v in sites)
            direct_second = sum(
                a[u] * a[v] * correlation[u, v] * source_even[u, v] / variance
                for u in sites for v in sites
            )
            assert h == direct_h and second == direct_second
            theta = h*h / second if second else F(0)
            if not second:
                assert h == 0
            assert 0 <= theta <= prediction
            count["original_overlap_moment"] += 1
    return {
        "source": [str(x) for x in w],
        "variance": str(variance),
        "delta": str(delta),
        "full_error": str(full_error),
        "full_prediction": str(full_prediction),
        "all_observation_minimum_error": str(least_error),
        "all_observation_maximum_prediction": str(greatest_observed_prediction),
    }


def main():
    parser = ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("replica_recovery_ceiling_batch20_result.json"))
    args = parser.parse_args()
    certs = [certificate(r) for r in range(6)]
    cases = [
        ("single", 1, []),
        ("independent3", 3, []),
        ("edge2", 2, [(0, 1, F(1, 3))]),
        ("path3", 3, [(0, 1, F(1, 3)), (1, 2, F(1, 2))]),
        ("triangle3", 3, [(0, 1, F(1, 3)), (1, 2, F(1, 2)), (0, 2, F(2, 5))]),
        ("square4", 4, [(0, 1, F(1, 3)), (1, 2, F(1, 2)), (2, 3, F(2, 5)), (3, 0, F(1, 4))]),
        ("star4", 4, [(0, 1, F(1, 3)), (0, 2, F(1, 2)), (0, 3, F(2, 5))]),
        ("disconnected4", 4, [(0, 1, F(1, 3)), (2, 3, F(2, 5))]),
        ("cycle5", 5, [(0, 1, F(1, 3)), (1, 2, F(1, 2)), (2, 3, F(2, 5)), (3, 4, F(1, 4)), (4, 0, F(2, 7))]),
    ]
    counts = defaultdict(int)
    result_cases = []
    for name, n, edges in cases:
        sources = [tuple(F(v == 0) for v in range(n)), tuple(F(1) for _ in range(n)), tuple(F(v + 1, v + 2) for v in range(n))]
        sources = list(dict.fromkeys(sources))
        result_cases.append({
            "name": name,
            "vertices": n,
            "edges_tanh": [[u, v, str(t)] for u, v, t in edges],
            "sources": [check_source(n, edges, w, certs, counts) for w in sources],
        })
    result = {
        "status": "PASS",
        "arithmetic": "Python standard-library fractions.Fraction; exact enumeration and finite polynomial operations",
        "scope": "Finite normalization and algebra checks only; no critical recovery or scaling-limit claim",
        "graph_count": len(cases),
        "source_count": sum(len(case["sources"]) for case in result_cases),
        "count": dict(sorted(counts.items())),
        "polynomial": [
            {
                "degree": c["r"],
                "p_coefficients_ascending": [str(value) for value in c["p"]],
                "h_terms": [[i, j, str(value)] for (i, j), value in sorted(c["h"].items())],
                "gaussian_ceiling": str(c["ceiling"]),
                "delta_coefficient": str(c["cost"]),
                "laguerre_residual_integral": str(c["integral"]),
                "pointwise_square_identity_count": c["point_checks"],
            }
            for c in certs
        ],
        "case": result_cases,
    }
    args.output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({"status": result["status"], "graph_count": result["graph_count"], "source_count": result["source_count"], "count": result["count"], "polynomial": [{k: row[k] for k in ["degree", "gaussian_ceiling", "delta_coefficient"]} for row in result["polynomial"]]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
