"""Exact checks of NN Eg Wick-domination obstructions, not critical fitting.

The all-beta and arbitrary-distance proofs are in stress-norm-estimate.md.
This script independently checks a 4096-configuration example and the
transfer-vector identities at rational values of exp(2 beta).
"""

from fractions import Fraction
from itertools import combinations, product
import json
from math import prod
from pathlib import Path


points = list(product(range(-1, 2), range(2), range(2)))
index = {point: i for i, point in enumerate(points)}
edges = [
    (index[x], index[y])
    for x, y in combinations(points, 2)
    if sum(abs(a - b) for a, b in zip(x, y)) == 1
]
source = []
for x in points:
    if x[0] != 1:
        continue
    for direction, sign in ((1, 1), (2, -1)):
        y = list(x)
        y[direction] += 1
        y = tuple(y)
        if y in index:
            source.append((sign, index[x], index[y]))


def theta(site):
    t, x, y = points[site]
    return index[(-t, x, y)]


positive = [index[(1, x, y)] for x, y in product(range(2), repeat=2)]
two_point_numerators = {(x, y): 0 for x in positive for y in positive}
partition = mean_numerator = norm_numerator = 0
partition_coefficients = [0] * (len(edges) + 1)
v = 2

for spins in product((-1, 1), repeat=len(points)):
    agreements = sum(spins[x] == spins[y] for x, y in edges)
    weight = v**agreements
    value = sum(sign * spins[x] * spins[y] for sign, x, y in source)
    reflected = sum(
        sign * spins[theta(x)] * spins[theta(y)] for sign, x, y in source
    )
    a, b, c, d = (index[(1, x, y)] for x, y in ((0, 0), (1, 0), (0, 1), (1, 1)))
    assert value == (spins[a] - spins[d]) * (spins[b] - spins[c])
    partition += weight
    partition_coefficients[agreements] += 1
    mean_numerator += weight * value
    norm_numerator += weight * value * reflected
    for x, y in two_point_numerators:
        two_point_numerators[x, y] += weight * spins[theta(x)] * spins[y]

gram = {
    pair: Fraction(numerator, partition)
    for pair, numerator in two_point_numerators.items()
}
mean = Fraction(mean_numerator, partition)
norm = Fraction(norm_numerator, partition) - mean**2
wick = sum(
    c * d * (gram[x, u] * gram[y, w] + gram[x, w] * gram[y, u])
    for c, x, y in source
    for d, u, w in source
)
connected = norm - wick

assert len(points) == 12 and len(edges) == 20 and len(source) == 4
assert mean == 0
assert norm == Fraction(2048, 101201)
assert wick == Fraction(84934656, 10241642401)
assert connected == Fraction(122324992, 10241642401) > 0
assert norm / wick == Fraction(partition, 16 * v**6 * (v + 1) ** 8)
assert norm / wick == Fraction(101201, 41472)
assert norm / wick >= Fraction((v + 1) ** 2, 4 * v) ** 6 > 1

# A 16-state layer is ordered as a,b,c,d = 00,10,01,11.
layers = list(product((-1, 1), repeat=4))


def layer_energy(s):
    a, b, c, d = s
    return (a + d) * (b + c)


def layer_agreements(s):
    return (layer_energy(s) + 4) // 2


av = [(a - d) * (b - c) for a, b, c, d in layers]
dv = [a - d for a, b, c, d in layers]
ev = [(a - d) * b * c for a, b, c, d in layers]
assert sum(x * x for x in av) == 64
assert sum(x * x for x in dv) == sum(x * x for x in ev) == 32
assert sum(x * y for x, y in zip(dv, ev)) == 0
assert all(layer_energy(s) == 0 for s, x in zip(layers, av) if x)
assert all(layer_energy(s) == 0 for s, x in zip(layers, dv) if x)

transfer_reports = []
for v in (Fraction(3, 2), Fraction(2), Fraction(3)):
    # T_v = v^4 T_beta, so every entry and listed eigenvalue is rational.
    matrix = [
        [
            v
            ** (
                layer_agreements(s) // 2
                + sum(x == y for x, y in zip(s, t))
                + layer_agreements(t) // 2
            )
            for t in layers
        ]
        for s in layers
    ]
    eigenvalues = (
        v**2 * (v**2 - 1) ** 2,
        v**2 * (v - 1) * (v + 1) ** 3,
        v**2 * (v - 1) ** 3 * (v + 1),
    )
    for vector, eigenvalue in zip((av, dv, ev), eigenvalues):
        assert all(
            sum(entry * value for entry, value in zip(row, vector))
            == eigenvalue * vector[i]
            for i, row in enumerate(matrix)
        )
    lambda_zero_lower = (v + 1) ** 8 / 16
    threshold = eigenvalues[1] ** 2 / eigenvalues[0]
    ratio_lower = lambda_zero_lower / threshold
    assert threshold == v**2 * (v + 1) ** 4
    assert ratio_lower == (v + 1) ** 4 / (16 * v**2) > 1
    transfer_reports.append(
        {
            "exp_two_beta": str(v),
            "eigenvalues_A_d_dprime": [str(x) for x in eigenvalues],
            "perron_lower_bound": str(lambda_zero_lower),
            "ratio_growth_factor_lower_bound": str(ratio_lower),
        }
    )

report = {
    "status": "passed",
    "graph": "free 3 by 2 by 2 nearest-neighbor box in Z^3",
    "vertices": len(points),
    "edges": len(edges),
    "configurations": 2 ** len(points),
    "beta": "log(2)/2; not a critical-point estimate",
    "integer_partition_sum": partition,
    "partition_polynomial_coefficients_in_exp_two_beta": partition_coefficients,
    "source": "A=ab+cd-ac-bd=(a-d)(b-c), a,b,c,d=00,10,01,11",
    "mean": str(mean),
    "reflection_norm_squared": str(norm),
    "wick_reference": str(wick),
    "connected_projection": str(connected),
    "norm_to_wick_ratio": str(norm / wick),
    "transfer_checks": transfer_reports,
    "scope": "finite algebra and transfer eigenvector checks; no critical extrapolation",
}
destination = Path(__file__).with_suffix(".json")
destination.write_text(json.dumps(report, indent=2) + "\n")
print(json.dumps(report, indent=2))
