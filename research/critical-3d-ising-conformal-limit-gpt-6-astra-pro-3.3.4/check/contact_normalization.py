#!/usr/bin/env python3
"""Exact finite checks of contact summation and block-witness normalization.

Run: uv run python check/contact_normalization.py
Uses integer high-temperature weights and a Walsh transform of the full spin
law, independent of current sampling. No critical-limit claim follows.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json


def moment_table(n, edges):
    weight = []
    for state in range(1 << n):
        w = 1
        for a, b, t in edges:
            spinprod = 1 if ((state >> a) ^ (state >> b)) & 1 == 0 else -1
            w *= t.denominator + t.numerator * spinprod
        weight.append(w)
    step = 1
    while step < len(weight):
        for base in range(0, len(weight), 2 * step):
            for j in range(step):
                a, b = weight[base + j], weight[base + step + j]
                weight[base + j], weight[base + step + j] = a + b, a - b
        step *= 2
    z = weight[0]
    assert z > 0
    assert all(weight[m] == 0 for m in range(1 << n) if m.bit_count() % 2)
    return [F(x, z) for x in weight]


def cumulant(table, q):
    a, b, c, d = q
    g = lambda x, y: table[(1 << x) ^ (1 << y)]
    return table[(1 << a) ^ (1 << b) ^ (1 << c) ^ (1 << d)] - g(a, b) * g(c, d) - g(a, c) * g(b, d) - g(a, d) * g(b, c)


def torus(side, dimension, t):
    coord = list(product(range(side), repeat=dimension))
    index = {x: i for i, x in enumerate(coord)}
    edge_set = set()
    for x in coord:
        for j in range(dimension):
            y = list(x)
            y[j] = (y[j] + 1) % side
            a, b = sorted((index[x], index[tuple(y)]))
            if a != b:
                edge_set.add((a, b))
    return coord, index, [(a, b, t) for a, b in sorted(edge_set)]


def exact_contact_case(side, dimension, length, t):
    coord, index, edges = torus(side, dimension, t)
    table = moment_table(len(coord), edges)
    source = list(product(range(length), repeat=dimension))
    labels = [index[tuple(y % side for y in x)] for x in source]
    g = lambda a, b: table[(1 << a) ^ (1 << b)]
    row = [sum((g(a, b) for b in labels), F()) for a in labels]
    variance = sum(row, F())
    nu = [x / variance for x in row]
    assert sum(nu) == 1
    assert max(nu) <= F(4 ** dimension, length ** dimension)
    larger = [index[tuple(y % side for y in x)] for x in product(range(2 * length), repeat=dimension)]
    variance2 = sum((g(a, b) for a in larger for b in larger), F())
    chi = sum((g(index[(0,) * dimension], index[tuple(y % side for y in z)]) for z in product(range(1 - length, length), repeat=dimension)), F())
    assert variance2 <= 4 ** dimension * variance
    assert length ** dimension * chi <= variance2
    full = F()
    one_contact = [F(), F()]
    any_contact = [F(), F()]
    count = 0
    for q in product(range(len(source)), repeat=4):
        value = -cumulant(table, tuple(labels[i] for i in q)) / (2 * variance ** 2)
        assert value >= 0
        full += value
        count += 1
        for r in (0, 1):
            close = lambda i, j: max(abs(source[q[i]][k] - source[q[j]][k]) for k in range(dimension)) <= r
            if close(0, 1):
                one_contact[r] += value
            if any(close(i, j) for i in range(4) for j in range(i + 1, 4)):
                any_contact[r] += value
    probabilities = []
    for r in (0, 1):
        prob = sum((nu[i] * nu[j] for i, x in enumerate(source) for j, y in enumerate(source) if max(abs(x[k] - y[k]) for k in range(dimension)) <= r), F())
        probabilities.append(prob)
        assert one_contact[r] <= prob
        assert any_contact[r] <= 6 * prob
        assert prob <= (2 * r + 1) ** dimension * max(nu)
    # Exact equality for x1=x2 is stronger than the general inequality.
    assert one_contact[0] == sum(x * x for x in nu)
    return {'dimension': dimension, 'period': side, 'source_length': length, 'tanh_coupling': str(t), 'quadruple_count': count, 'variance': str(variance), 'max_endpoint_atom': str(max(nu)), 'total_defect': str(full), 'one_pair_contact': list(map(str, one_contact)), 'any_pair_contact': list(map(str, any_contact)), 'independent_endpoint_probability': list(map(str, probabilities)), 'passed': True}


def witness_case():
    # Four disjoint singleton blocks on a path. All repeat-label cumulants
    # enter the sum, so this checks the combinatorial factor 24 independently.
    table = moment_table(4, [(0, 1, F(1, 3)), (1, 2, F(2, 5)), (2, 3, F(3, 7))])
    mixed_defect = -cumulant(table, (0, 1, 2, 3))
    full_defect = sum((-cumulant(table, q) for q in product(range(4), repeat=4)), F())
    assert mixed_defect > 0
    assert full_defect >= 24 * mixed_defect
    g = lambda a, b: table[(1 << a) ^ (1 << b)]
    cross = g(0, 2) * g(1, 3) + g(0, 3) * g(1, 2)
    eta = mixed_defect / cross
    rho = min(g(i, j) for i, j in ((0, 2), (1, 3), (0, 3), (1, 2)))
    variance = sum((g(i, j) for i in range(4) for j in range(4)), F())
    assert full_defect / (2 * variance ** 2) >= F(3, 32) * eta * rho ** 2
    return {'mixed_defect': str(mixed_defect), 'full_defect': str(full_defect), 'eta': str(eta), 'rho': str(rho), 'passed': True}


def main():
    cases = [exact_contact_case(8, 1, 3, F(0)), exact_contact_case(8, 1, 3, F(1, 3)), exact_contact_case(3, 2, 2, F(2, 5)), exact_contact_case(2, 3, 2, F(1, 4))]
    result = {'arithmetic': 'exact integer spin weights and Fraction moments', 'scope': 'finite checks only; analytic proof is in work/contact-normalization.md', 'contact_case': cases, 'witness_case': witness_case(), 'passed': True}
    output = Path(__file__).with_name('contact_normalization_result.json')
    output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({'passed': True, 'model_count': len(cases), 'quadruple_count': sum(c['quadruple_count'] for c in cases), 'result': output.name}))


if __name__ == '__main__':
    main()
