"""Exact finite test of EM13/EM33 and allocation FKG; no scaling inference."""
from fractions import Fraction as F
from itertools import product
from functools import lru_cache
from pathlib import Path
import json

spin = list(product((-1, 1), repeat=4))
edge = [(0, 1), (1, 2), (2, 3), (3, 0)]


def weight(s):
    value = 1
    for i, j in edge:
        value *= 3 + s[i] * s[j]
    return value


weight_list = [weight(s) for s in spin]
partition = sum(weight_list)
probability = [F(w, partition) for w in weight_list]


def observable(s):
    return F(1, 2) * (
        s[0] * s[1] - F(2, 3) * s[1] * s[2]
        + F(1, 5) * s[0] * s[1] * s[2] * s[3]
    ) - F(4, 5) * (s[2] * s[3] + F(3, 7) * s[0] * s[2])


value = [observable(s) for s in spin]
mean = sum(p * y for p, y in zip(probability, value))
spin_covariance = [
    [sum(p * s[i] * s[j] for p, s in zip(probability, spin)) for j in range(4)]
    for i in range(4)
]
covariance = [
    [spin_covariance[i % 4][j % 4] / 2 if i // 4 == j // 4 else F(0)
     for j in range(8)]
    for i in range(8)
]

# EM32's Gaussian polynomial: replace the original Walsh coefficients by
# their absolute values and expand every replica difference with its factor 2.
monomial = [
    (F(1, 2), (0, 1)), (F(1, 3), (1, 2)),
    (F(1, 10), (0, 1, 2, 3)),
    (F(4, 5), (2, 3)), (F(12, 35), (0, 2)),
]
polynomial = {}
for coefficient, support in monomial:
    for color in product((0, 1), repeat=len(support)):
        if sum(color) % 2 != 1:
            continue
        index = [0] * 8
        for site, selected_color in zip(support, color):
            index[site + 4 * selected_color] += 1
        index = tuple(index)
        polynomial[index] = polynomial.get(index, F(0)) + 2 * coefficient


@lru_cache(None)
def gaussian_moment(index):
    if not any(index):
        return F(1)
    if sum(index) % 2:
        return F(0)
    i = next(i for i, n in enumerate(index) if n)
    remainder = list(index)
    remainder[i] -= 1
    answer = F(0)
    for j, n in enumerate(remainder):
        if n and covariance[i][j]:
            reduced = remainder.copy()
            reduced[j] -= 1
            answer += n * covariance[i][j] * gaussian_moment(tuple(reduced))
    return answer


power = {(0,) * 8: F(1)}
row = []
for order in range(1, 7):
    next_power = {}
    for u, a in power.items():
        for v, b in polynomial.items():
            index = tuple(x + y for x, y in zip(u, v))
            next_power[index] = next_power.get(index, F(0)) + a * b
    power = next_power
    if order % 2:
        continue
    centered = sum(p * (y - mean) ** order for p, y in zip(probability, value))
    symmetrized = sum(
        p * q * (y - z) ** order
        for p, y in zip(probability, value)
        for q, z in zip(probability, value)
    )
    comparison = sum(a * gaussian_moment(index) for index, a in power.items())
    assert 0 <= centered <= symmetrized <= comparison
    row.append({
        "order": order, "centered": str(centered),
        "symmetrized": str(symmetrized), "gaussian_comparison": str(comparison),
        "comparison_terms": len(power),
    })

allocation = {subset: F(0) for subset in range(16)}
for p, s in zip(probability, spin):
    for q, t in zip(probability, spin):
        subset = sum(1 << i for i in range(4) if s[i] == t[i])
        allocation[subset] += p * q
for subset in range(16):
    for other in range(16):
        assert allocation[subset] * allocation[other] <= (
            allocation[subset & other] * allocation[subset | other]
        )

result = {
    "scope": "exact finite 4-cycle algebra; tanh coupling 1/3; signed mixture of degree-2 and degree-4 local monomials; no critical inference",
    "status": "passed", "spin_configurations": 16, "replica_configurations": 256,
    "allocation_lattice_conditions": 256, "mean": str(mean), "moment": row,
    "gaussian_cache": gaussian_moment.cache_info()._asdict(),
}
Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
