"""Exact reflection Gram and contact check; not a critical extrapolation."""

from fractions import Fraction
from functools import lru_cache
from itertools import combinations, product
import json
from math import prod
from pathlib import Path


points = list(product(range(-1, 2), range(-1, 2)))
index = {point: i for i, point in enumerate(points)}
edges = [
    (index[x], index[y])
    for x, y in combinations(points, 2)
    if sum(abs(a - b) for a, b in zip(x, y)) == 1
]
samples = []
for spins in product((-1, 1), repeat=len(points)):
    agreements = sum(spins[x] == spins[y] for x, y in edges)
    samples.append((spins, 2**agreements))
partition = sum(weight for _, weight in samples)


def theta(site):
    x, y = points[site]
    return index[(-x, y)]


@lru_cache(None)
def moment(sites):
    return Fraction(
        sum(weight * prod(spins[x] for x in sites) for spins, weight in samples),
        partition,
    )


def evaluate(expression, spins, reflected=False):
    return sum(
        coefficient
        * prod(spins[theta(x) if reflected else x] for x in pair)
        for coefficient, pair in expression
    )


def mean(expression):
    return sum(coefficient * moment(pair) for coefficient, pair in expression)


def reflected_covariance(left, right):
    ml, mr = mean(left), mean(right)
    return sum(
        Fraction(weight, partition)
        * (evaluate(left, spins, True) - ml)
        * (evaluate(right, spins) - mr)
        for spins, weight in samples
    )


def wick_and_connected(expression):
    wick = Fraction(0)
    connected = Fraction(0)
    entries = []
    for c, (x, y) in expression:
        for d, (u, v) in expression:
            tx, ty = theta(x), theta(y)
            cross = moment((tx, u)) * moment((ty, v))
            cross += moment((tx, v)) * moment((ty, u))
            fourth = moment((tx, ty, u, v))
            fourth -= moment((tx, ty)) * moment((u, v)) + cross
            wick += c * d * cross
            connected += c * d * fourth
            entries.append(fourth)
    return wick, connected, entries


a, b, c = (index[(1, y)] for y in (-1, 0, 1))
pairs = [(a, b), (a, c), (b, c)]
packet = list(zip((1, -3, 1), pairs))
probe = list(zip((1, -2, 1), pairs))
norm_probe = reflected_covariance(probe, probe)
norm_packet = reflected_covariance(packet, packet)
mixed = reflected_covariance(probe, packet)
wick, connected, entries = wick_and_connected(packet)
assert norm_probe > 0 and norm_packet > 0 and wick > 0
assert norm_packet == wick + connected
assert all(entry < 0 for entry in entries)
assert norm_probe * norm_packet > mixed**2  # The two probes are not collinear.
lower = mixed**2 / norm_probe - wick
assert 0 < lower < connected
assert norm_probe == Fraction(30784, 1687401)
assert mixed == Fraction(55552, 1687401)
assert connected == Fraction(4906, 562467)

# These represent the zero centered spin function, but not a zero Wick form.
single_diagonal = [(1, (a, a))]
diagonal_difference = [(1, (a, a)), (-1, (c, c))]
null_reports = []
for expression in (single_diagonal, diagonal_difference):
    nw, k4, _ = wick_and_connected(expression)
    actual = reflected_covariance(expression, expression)
    assert actual == 0 and nw > 0 and k4 == -nw
    assert reflected_covariance(probe, expression) == 0
    null_reports.append({"wick": str(nw), "connected": str(k4), "norm": "0"})

report = {
    "status": "passed",
    "graph": "free 3 by 3 planar nearest-neighbor subgraph of Z^3",
    "beta": "log(2)/2; not beta_c",
    "configurations": len(samples),
    "vertices": len(points),
    "edges": len(edges),
    "integer_partition_sum": partition,
    "pair_order_on_positive_side": ["ab", "ac", "bc"],
    "packet_coefficients": [1, -3, 1],
    "probe_coefficients": [1, -2, 1],
    "probe_reflection_norm_squared": str(norm_probe),
    "packet_reflection_norm_squared": str(norm_packet),
    "mixed_reflection_pairing": str(mixed),
    "wick_reference": str(wick),
    "connected_projection": str(connected),
    "strictly_positive_certificate_lower_bound": str(lower),
    "individual_connected_entries": "all nine strictly negative",
    "diagonal_representation_checks": null_reports,
    "scope": "finite identity, signs, centering and contact terms only",
}
destination = Path(__file__).with_suffix(".json")
destination.write_text(json.dumps(report, indent=2) + "\n")
print(json.dumps(report, indent=2))
