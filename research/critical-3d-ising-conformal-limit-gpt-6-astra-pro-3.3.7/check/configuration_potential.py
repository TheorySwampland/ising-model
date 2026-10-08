"""Exact finite Ising checks; Python standard library only.

Run with: uv run python check/configuration_potential.py
All probabilities are rational in t=tanh(beta). No floating point is used.
"""

from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path


def mm(a, b):
    return [[sum((x * b[k][j] for k, x in enumerate(row)), F(0))
             for j in range(len(b[0]))] for row in a]


def inverse(a):
    n = len(a)
    b = [list(row) + [F(i == j) for j in range(n)]
         for i, row in enumerate(a)]
    for i in range(n):
        pivot = next(j for j in range(i, n) if b[j][i])
        b[i], b[pivot] = b[pivot], b[i]
        z = b[i][i]
        b[i] = [x / z for x in b[i]]
        for j in range(n):
            if j != i and b[j][i]:
                z = b[j][i]
                b[j] = [x - z * y for x, y in zip(b[j], b[i])]
    return [row[n:] for row in b]


def polynomial_add(a, b):
    c = [0] * max(len(a), len(b))
    for i, x in enumerate(a):
        c[i] += x
    for i, x in enumerate(b):
        c[i] += x
    while len(c) > 1 and c[-1] == 0:
        c.pop()
    return c


def polynomial_mul(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] += x * y
    return c


def polynomial_power(a, n):
    c = [1]
    for _ in range(n):
        c = polynomial_mul(c, a)
    return c


def cube_check():
    vertices = list(product(range(2), repeat=3))
    edges = [(i, j) for i in range(8) for j in range(i + 1, 8)
             if sum(abs(x - y) for x, y in zip(vertices[i], vertices[j])) == 1]
    t = F(1, 3)
    normalizer = F(0)
    covariance = [[F(0) for _ in vertices] for _ in vertices]
    # Direct spin enumeration, independent of the parity-polynomial route below.
    for spin in product((-1, 1), repeat=8):
        weight = F(1)
        for i, j in edges:
            weight *= 1 + t * spin[i] * spin[j]
        normalizer += weight
        for i in range(8):
            for j in range(8):
                covariance[i][j] += weight * spin[i] * spin[j]
    covariance = [[x / normalizer for x in row] for row in covariance]
    precision = inverse(covariance)
    expected = [F(178149375, 117762304), F(-47577375, 117762304),
                F(-47577375, 117762304), F(-131625, 117762304),
                F(-47577375, 117762304), F(-131625, 117762304),
                F(-131625, 117762304), F(-35775, 117762304)]
    assert precision[0] == expected

    # Edge-subset expansion, with source sets at distances 0, 1, 2, 3.
    source = [0, (1 << 0) ^ (1 << 1), (1 << 0) ^ (1 << 3),
              (1 << 0) ^ (1 << 7)]
    polynomial = {s: [0] * 13 for s in source}
    for mask in range(1 << len(edges)):
        parity = 0
        for k, (i, j) in enumerate(edges):
            if mask >> k & 1:
                parity ^= (1 << i) ^ (1 << j)
        if parity in polynomial:
            polynomial[parity][mask.bit_count()] += 1
    z, a, b, c = [polynomial_add(polynomial[s], [0]) for s in source]
    eigen_numerator = []
    for coefficient in ((3, 3, 1), (1, -1, -1),
                        (-1, -1, 1), (-3, 3, -1)):
        n = z[:]
        for factor, p in zip(coefficient, (a, b, c)):
            n = polynomial_add(n, [factor * x for x in p])
        eigen_numerator.append(n)

    identity = []
    for coefficients, degree, remainder in (
        ((1, -1, -1, 1), 8, [1, 0, 3, 0, 7, 0, 5]),
        ((1, -3, 3, -1), 9, [1, 0, 1, 0, 3, 0, 11]),
    ):
        numerator = [0]
        for i, factor in enumerate(coefficients):
            term = [factor]
            for j, n in enumerate(eigen_numerator):
                if i != j:
                    term = polynomial_mul(term, n)
            numerator = polynomial_add(numerator, term)
        claimed = polynomial_mul([0] * degree + [-64],
                                 polynomial_mul(polynomial_power([1, 0, -1], 6),
                                                remainder))
        assert numerator == claimed
        identity.append(True)
    return {"vertices": vertices, "covariance_first_row": list(map(str, covariance[0])),
            "precision_first_row": list(map(str, precision[0])),
            "parity_polynomial": {str(s): polynomial[s] for s in source},
            "distance_2_and_3_factor_identity": identity}


def gradient_check():
    n = 4
    edges = [(0, 1), (0, 2), (0, 3)]
    t = F(1, 2)
    neighbors = [[j if i == x else i for i, j in edges if x in (i, j)]
                 for x in range(n)]
    states = list(product((-1, 1), repeat=n))
    index = {s: i for i, s in enumerate(states)}
    section = []
    for j in range(n):
        for bits in product((-1, 1), repeat=n - 1):
            state = list(bits)
            state.insert(j, 0)
            section.append((j, tuple(state)))
    section_index = {s: i for i, s in enumerate(section)}

    def conditional_mean(i, state):
        plus = minus = F(1)
        for j in neighbors[i]:
            plus *= 1 + t * state[j]
            minus *= 1 - t * state[j]
        return (plus - minus) / (plus + minus)

    def replace(state, j, value):
        state = list(state)
        state[j] = value
        return tuple(state)

    size = len(states)
    L = [[F(0) for _ in states] for _ in states]
    weights = []
    for k, state in enumerate(states):
        weight = F(1)
        for i, j in edges:
            weight *= 1 + t * state[i] * state[j]
        weights.append(weight)
        for i in range(n):
            m = conditional_mean(i, state)
            L[k][k] -= 1
            for sign in (-1, 1):
                L[k][index[replace(state, i, sign)]] += (1 + sign * m) / 2
    total = sum(weights, F(0))
    probability = [w / total for w in weights]
    derivative = [[F(0) for _ in states] for _ in section]
    A = [[F(0) for _ in section] for _ in section]
    for row, (j, state) in enumerate(section):
        derivative[row][index[replace(state, j, 1)]] = F(1, 2)
        derivative[row][index[replace(state, j, -1)]] = F(-1, 2)
        A[row][row] -= 1
        for i in range(n):
            if i == j:
                continue
            m_plus = conditional_mean(i, replace(state, j, 1))
            m_minus = conditional_mean(i, replace(state, j, -1))
            average = (m_plus + m_minus) / 2
            influence = (m_plus - m_minus) / 2
            assert influence >= 0
            A[row][row] -= 1
            for sign in (-1, 1):
                target = (j, replace(state, i, sign))
                A[row][section_index[target]] += (1 + sign * average) / 2
                target = (i, replace(replace(state, j, sign), i, 0))
                A[row][section_index[target]] += influence / 2
    assert mm(derivative, L) == mm(A, derivative)
    assert all(A[i][j] >= 0 for i in range(len(section))
               for j in range(len(section)) if i != j)

    # Solve the original scalar Poisson equation first, not a presumed section inverse.
    poisson_matrix = [[-L[i][j] + probability[j] for j in range(size)]
                      for i in range(size)]
    poisson_inverse = inverse(poisson_matrix)
    observable = [[F(state[j]) for j in range(n)] for state in states]
    potential = mm(poisson_inverse, observable)
    response = mm(derivative, potential)
    h = [sum(row, F(0)) for row in response]
    assert min(h) >= 1
    assert mm(A, [[x] for x in h]) == [[F(-1)] for _ in h]

    # Conditional Dirichlet formula checked against direct equilibrium covariance.
    correlation = [[sum(probability[k] * states[k][x] * states[k][y]
                        for k in range(size)) for y in range(n)] for x in range(n)]
    covariance_from_poisson = [[F(0) for _ in range(n)] for _ in range(n)]
    for k, state in enumerate(states):
        for x in range(n):
            variance = 1 - conditional_mean(x, state) ** 2
            row = section_index[(x, replace(state, x, 0))]
            for y in range(n):
                covariance_from_poisson[x][y] += probability[k] * variance * response[row][y]
    assert correlation == covariance_from_poisson

    transformed = [[A[i][j] * h[j] / h[i] for j in range(len(section))]
                   for i in range(len(section))]
    for i in range(len(section)):
        transformed[i][i] += 1 / h[i]
        assert sum(transformed[i], F(0)) == 0
        assert all(transformed[i][j] >= 0 for j in range(len(section)) if i != j)
    return {"graph": "three-leaf star", "tanh_beta": str(t),
            "gradient_intertwining_exact": True, "covariance_resolvent_exact": True,
            "positive_doob_generator_exact": True,
            "original_minimum_killing": str(min(-sum(row, F(0)) for row in A)),
            "h_range": [str(min(h)), str(max(h))],
            "doob_killing_range": [str(1 / max(h)), str(1 / min(h))]}


def critical_pattern_check():
    direction = [(1, 0, 0), (0, 1, 0), (0, 0, 1),
                 (-1, 0, 0), (0, -1, 0), (0, 0, -1)]
    negative = {tuple(x + y for x, y in zip(direction[k], direction[(k + 1) % 6]))
                for k in range(6)}
    sums = []
    for v in direction:
        total = 0
        for d in direction:
            z = tuple(x + y for x, y in zip(v, d))
            if z != (0, 0, 0):
                total += -1 if z in negative else 1
        sums.append(total)
    assert sums == [1] * 6
    t = F(1, 5)
    tanh_twice = 2 * t / (1 + t * t)
    killing = 1 - 3 * tanh_twice
    assert killing == F(-2, 13)
    return {"negative_sites": sorted(negative), "six_neighbor_cavity_sum": sums,
            "killing_at_tanh_beta_one_fifth": str(killing)}


if __name__ == "__main__":
    result = {"method": "exact rational arithmetic and integer polynomial identity",
              "cube": cube_check(), "gradient": gradient_check(),
              "critical_pattern": critical_pattern_check()}
    path = Path(__file__).with_suffix(".json")
    path.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
