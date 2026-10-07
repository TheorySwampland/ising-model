#!/usr/bin/env python3
"""Exact conditional-norm vs replica-gluing check; Python standard library."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json


def law(n, edges):
    rows = []
    for spin in product((-1, 1), repeat=n):
        weight = F(1)
        for a, b, t in edges:
            weight *= 1 + t * spin[a] * spin[b]
        assert weight >= 0
        rows.append((spin, weight))
    total = sum((w for _, w in rows), F())
    return [(spin, w / total) for spin, w in rows]


def check(u, s):
    # Original order: boundary 0, interior 1/2, boundary 3.
    original = law(4, [(0, 1, s), (1, 2, u), (2, 3, s)])
    mean = sum((p * spin[1] * spin[2] for spin, p in original), F())
    assert mean == u
    marginal = {}
    numerator = {}
    for spin, p in original:
        key = (spin[0], spin[3])
        marginal[key] = marginal.get(key, F()) + p
        numerator[key] = numerator.get(key, F()) + p * (spin[1] * spin[2] - mean)
    actual = sum((numerator[key] ** 2 / p for key, p in marginal.items()), F())
    # Replica order: boundary 0/1, first interior 2/3, second interior 4/5.
    edge = [(0, 2, s), (2, 3, u), (3, 1, s), (0, 4, s), (4, 5, u), (5, 1, s)]
    observable = lambda x: (x[2] * x[3] - mean) * (x[4] * x[5] - mean)
    glued = sum((p * observable(spin) for spin, p in law(6, edge)), F())
    v = u * s ** 2
    corrected_law = law(6, edge + [(0, 1, -v)])
    corrected = sum((p * observable(spin) for spin, p in corrected_law), F())
    corrected_marginal = {}
    for spin, p in corrected_law:
        key = (spin[0], spin[1])
        corrected_marginal[key] = corrected_marginal.get(key, F()) + p
    expected = s ** 4 * (1 - u ** 2) ** 2
    assert actual == expected / (1 - v ** 2)
    assert glued == expected / (1 + v ** 2)
    assert corrected == actual
    assert marginal == corrected_marginal
    assert glued <= actual
    if u > 0 and s > 0:
        assert glued < actual
    return {'u': str(u), 's': str(s), 'actual_conditional_norm_squared': str(actual), 'uncorrected_replica_product': str(glued), 'corrected_replica_product': str(corrected), 'ratio': str(glued / actual) if actual else None, 'boundary_correction_tanh': str(-v), 'passed': True}


def main():
    cases = [check(F(1, 2), F(1, 2)), check(F(1, 3), F(2, 5)), check(F(2, 3), F(3, 4)), check(F(0), F(1, 2)), check(F(1, 2), F(0))]
    result = {'arithmetic': 'exact rational enumeration of conditional and replica laws', 'case': cases, 'scope': 'finite identity and counterexample only; no critical estimate', 'passed': True}
    output = Path(__file__).with_name('shared_boundary_result.json')
    output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({'passed': True, 'case_count': len(cases), 'main_actual': cases[0]['actual_conditional_norm_squared'], 'main_glue': cases[0]['uncorrected_replica_product'], 'result': output.name}))


if __name__ == '__main__':
    main()
