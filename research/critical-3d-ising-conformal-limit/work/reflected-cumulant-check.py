"""Exact check of the reflected fourth-cumulant obstruction.

Run with:
    uv run research/critical-3d-ising-conformal-limit/work/reflected-cumulant-check.py

The graph is the free nearest-neighbor 4 by 3 rectangle. At tanh(beta)=1/2,
spin configurations have relative weight 3**(number of agreeing edges).
An independent high-temperature expansion weights an edge subset eta by
2**(-len(eta)). Both computations below use exact rational arithmetic.
"""

from collections import defaultdict
from fractions import Fraction
from itertools import product


VERTICES = list(product(range(-1, 3), range(3)))
INDEX = {vertex: i for i, vertex in enumerate(VERTICES)}
EDGES = [
    (i, j)
    for i, x in enumerate(VERTICES)
    for j, y in enumerate(VERTICES)
    if i < j and sum(abs(a - b) for a, b in zip(x, y)) == 1
]
SPECIAL = (1, 1)
ENDPOINTS = [(2, j) for j in range(3)]
DENOMINATOR = 337272392
EXPECTED_NUMERATOR = [
    [142314916, 166025498, 140433124],
    [166025498, 194360449, 166025498],
    [140433124, 166025498, 142314916],
]
VECTOR = (3, -5, 3)


def reflect(vertex):
    return (1 - vertex[0], vertex[1])


def source_mask(vertices):
    source = 0
    for vertex in vertices:
        source ^= 1 << INDEX[vertex]
    return source


def spin_correlator():
    weights = [
        (spins, 3 ** sum(spins[i] == spins[j] for i, j in EDGES))
        for spins in product((-1, 1), repeat=len(VERTICES))
    ]
    partition = sum(weight for _, weight in weights)
    cache = {}

    def correlation(vertices):
        source = source_mask(vertices)
        if source not in cache:
            numerator = 0
            for spins, weight in weights:
                sign = 1
                for i, spin in enumerate(spins):
                    if source >> i & 1:
                        sign *= spin
                numerator += sign * weight
            cache[source] = Fraction(numerator, partition)
        return cache[source]

    return correlation


def parity_correlator():
    partition = defaultdict(int)
    edge_count = len(EDGES)
    for subset in range(1 << edge_count):
        source = 0
        for k, (i, j) in enumerate(EDGES):
            if subset >> k & 1:
                source ^= (1 << i) | (1 << j)
        partition[source] += 1 << (edge_count - subset.bit_count())

    def correlation(vertices):
        return Fraction(partition[source_mask(vertices)], partition[0])

    return correlation


def fourth_cumulant(vertices, correlation):
    a, b, c, d = vertices
    return (
        correlation(vertices)
        - correlation((a, b)) * correlation((c, d))
        - correlation((a, c)) * correlation((b, d))
        - correlation((a, d)) * correlation((b, c))
    )


def reflected_matrix(correlation):
    matrix = []
    for u in ENDPOINTS:
        row = []
        for v in ENDPOINTS:
            vertices = (reflect(u), reflect(SPECIAL), SPECIAL, v)
            assert len(set(vertices)) == 4
            assert tuple(x[0] for x in vertices) == (-1, 0, 1, 2)
            row.append(-fourth_cumulant(vertices, correlation))
        matrix.append(row)
    return matrix


def main():
    assert len(VERTICES) == 12 and len(EDGES) == 17
    spin = spin_correlator()
    parity = parity_correlator()
    assert all(
        spin((x, y)) == parity((x, y)) for x in VERTICES for y in VERTICES
    )
    matrix = reflected_matrix(spin)
    assert matrix == reflected_matrix(parity)
    assert matrix == [
        [Fraction(entry, DENOMINATOR) for entry in row]
        for row in EXPECTED_NUMERATOR
    ]
    quadratic = sum(
        VECTOR[i] * matrix[i][j] * VECTOR[j] for i in range(3) for j in range(3)
    )
    assert quadratic == Fraction(-13053935, DENOMINATOR)
    assert quadratic < 0
    print("PASS: independent spin and edge-subset enumerations agree exactly.")
    print(f"v^T K v = {quadratic} < 0 for v = {VECTOR}.")


if __name__ == "__main__":
    main()
