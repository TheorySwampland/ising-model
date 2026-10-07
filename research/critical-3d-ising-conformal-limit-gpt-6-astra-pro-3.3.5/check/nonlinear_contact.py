"""Exact finite Ising check of NC17--NC26, not a critical-scale proof.

Run with uv run python check/nonlinear_contact.py from the unit directory.
The seven ferromagnetic edges all have tanh(beta)=1/3.  Rational weights
prod(3+s_x*s_y) avoid floating point and reproduce the Gibbs law exactly.
"""

from fractions import Fraction as F
from itertools import product
from math import factorial
from pathlib import Path
import json


def partitions(items):
    if not items:
        yield ()
        return
    first, *rest = items
    for part in partitions(rest):
        yield ((first,),) + part
        for j in range(len(part)):
            yield part[:j] + ((first,) + part[j],) + part[j + 1 :]


def expectation(values, law):
    return sum((p * x for p, x in zip(law, values)), F(0))


def point_product(arrays):
    if not arrays:
        raise ValueError("nonempty product required")
    return [product_value(items) for items in zip(*arrays)]


def product_value(items):
    value = F(1)
    for item in items:
        value *= item
    return value


def cumulant(arrays, law):
    total = F(0)
    for part in partitions(list(range(len(arrays)))):
        coefficient = (-1) ** (len(part) - 1) * factorial(len(part) - 1)
        term = F(coefficient)
        for block in part:
            term *= expectation(point_product([arrays[j] for j in block]), law)
        total += term
    return total


states = list(product((-1, 1), repeat=6))
edges = [(0, 1), (0, 4), (1, 5), (2, 3), (2, 4), (3, 5), (4, 5)]
weights = [product_value(3 + s[x] * s[y] for x, y in edges) for s in states]
normalizer = sum(weights)
law = [w / normalizer for w in weights]
raw_a = [F(s[0] * s[1] + s[0] * s[4] - s[1] * s[5]) for s in states]
raw_b = [F(s[2] * s[3] + 2 * s[2] * s[4] - s[3] * s[5]) for s in states]
a = [x - expectation(raw_a, law) for x in raw_a]
b = [x - expectation(raw_b, law) for x in raw_b]
spectator = [F(s[4] * s[5]) for s in states]
groups = {outside: [j for j, s in enumerate(states) if s[4:] == outside]
          for outside in product((-1, 1), repeat=2)}
means_a = [F(0)] * len(states)
means_b = [F(0)] * len(states)
contacts = {m: [F(0)] * len(states) for m in (2, 3, 4)}
factorization_checks = []
for indices in groups.values():
    mass = sum(law[j] for j in indices)
    local_law = [law[j] / mass for j in indices]
    local_a = [a[j] for j in indices]
    local_b = [b[j] for j in indices]
    ma, mb = expectation(local_a, local_law), expectation(local_b, local_law)
    factorization_checks.append(
        expectation(point_product([local_a, local_b]), local_law) == ma * mb
    )
    local_c = {m: cumulant([local_a] * m, local_law) for m in contacts}
    for j in indices:
        means_a[j], means_b[j] = ma, mb
        for m in contacts:
            contacts[m][j] = local_c[m]

v, c3, c4 = (contacts[m] for m in (2, 3, 4))
checks = []
for m in (1, 2, 3, 4):
    difference = cumulant([spectator] + [a] * m, law) - cumulant(
        [spectator] + [means_a] * m, law
    )
    if m == 1:
        contact_side = F(0)
    elif m == 2:
        contact_side = cumulant([spectator, v], law)
    elif m == 3:
        contact_side = 3 * cumulant([spectator, v, means_a], law) + cumulant(
            [spectator, c3], law
        )
    else:
        contact_side = (
            6 * cumulant([spectator, v, means_a, means_a], law)
            + 3 * cumulant([spectator, v, v], law)
            + 4 * cumulant([spectator, c3, means_a], law)
            + cumulant([spectator, c4], law)
        )
    assert difference == contact_side
    checks.append({"response_order": m, "difference": str(difference),
                   "contact_side": str(contact_side), "exact": True})

separated_left = expectation(point_product([spectator, a, b]), law)
separated_right = expectation(point_product([spectator, means_a, means_b]), law)
assert separated_left == separated_right
assert all(factorization_checks)
assert cumulant([spectator, v], law) != 0

normal_products = {
    2: [x*x - vv for x, vv in zip(a, v)],
    3: [x**3 - 3*vv*x - cc for x, vv, cc in zip(a, v, c3)],
}
for m, values in normal_products.items():
    for indices in groups.values():
        mass = sum(law[j] for j in indices)
        lhs = sum(law[j] * values[j] for j in indices) / mass
        assert lhs == means_a[indices[0]] ** m

report = {
    "status": "passed",
    "scope": "Exact six-spin ferromagnetic finite conditional algebra; no critical or scaling inference",
    "states": len(states), "edges": edges,
    "tanh_beta": "1/3",
    "conditional_blocks": [[0, 1], [2, 3]], "exterior": [4, 5],
    "conditional_independence": all(factorization_checks),
    "response_checks": checks,
    "separate_block_product": {"left": str(separated_left), "right": str(separated_right)},
    "quadratic_contact_is_not_deterministic_or_discardable": str(cumulant([spectator, v], law)),
    "normal_products_orders_2_3": "passed for every exterior configuration",
}
destination = Path(__file__).with_suffix(".json")
destination.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n")
print(json.dumps(report, indent=2, ensure_ascii=False))
