"""Exact four-cycle diagnostic for CL18 outside the hit set; no current cutoff."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
EDGES = {(0, 1): F(1, 2), (1, 2): F(1, 2), (2, 3): F(1, 2), (0, 3): F(1, 2)}
VERTICES = frozenset(range(4))
ROOT, PIN, TARGET = 0, 2, frozenset({1})


def moments(vertices, fields):
    vertices = tuple(sorted(vertices))
    active_edges = [(u, v, t) for (u, v), t in EDGES.items() if u in vertices and v in vertices]
    z_ht = F(0)
    numerator = {v: F(0) for v in vertices}
    for values in product((-1, 1), repeat=len(vertices)):
        spin = dict(zip(vertices, values))
        weight = F(1)
        for u, v, t in active_edges:
            weight *= 1 + t * spin[u] * spin[v]
        for v in vertices:
            weight *= 1 + fields[v] * spin[v]
        z_ht += weight
        for v in vertices:
            numerator[v] += spin[v] * weight
    mean = {v: numerator[v] / z_ht for v in vertices}
    z_ht /= 2 ** len(vertices)
    z2 = z_ht * z_ht
    for _, _, t in active_edges:
        z2 /= 1 - t * t
    for v in vertices:
        z2 /= 1 - fields[v] * fields[v]
    return z2, mean


def subsets(vertices):
    vertices = tuple(sorted(vertices))
    for flags in product((False, True), repeat=len(vertices)):
        yield frozenset(v for v, present in zip(vertices, flags) if present)


@lru_cache(None)
def zzero2(vertices):
    return moments(vertices, {v: F(0) for v in vertices})[0]


@lru_cache(None)
def root_component_weight(vertices):
    assert ROOT in vertices
    answer = zzero2(vertices)
    for component in subsets(vertices):
        if ROOT in component and component != vertices:
            answer -= root_component_weight(component) * zzero2(vertices - component)
    assert answer >= 0
    return answer


def hit(vertices, fields, target):
    denominator, means = moments(vertices, fields)
    all_mass, hit_mass = F(0), F(0)
    for component in subsets(vertices):
        if ROOT not in component:
            continue
        mass = root_component_weight(component) * moments(vertices - component, fields)[0] / denominator
        all_mass += mass
        if component & target:
            hit_mass += mass
    assert all_mass == 1 - means[ROOT] ** 2
    return hit_mass, means


def pinned_fields(fields, value):
    result = {v: a for v, a in fields.items() if v != PIN}
    for (u, v), t in EDGES.items():
        if u == PIN or v == PIN:
            other = v if u == PIN else u
            result[other] = (result[other] + value * t) / (1 + result[other] * value * t)
    return result


records = []
for amplitude in (F(1, 2), F(9, 10)):
    for signs in product((-1, 1), repeat=3):
        fields = {v: amplitude * sign for v, sign in zip((0, 1, 3), signs)}
        fields[PIN] = F(0)
        before, means = hit(VERTICES, fields, TARGET)
        plus = hit(VERTICES - {PIN}, pinned_fields(fields, 1), TARGET)[0]
        minus = hit(VERTICES - {PIN}, pinned_fields(fields, -1), TARGET)[0]
        averaged = (1 + means[PIN]) * plus / 2 + (1 - means[PIN]) * minus / 2
        defect = averaged - before
        records.append({
            "tanh_fields": {str(v): str(a) for v, a in fields.items()},
            "pin_mean": str(means[PIN]),
            "hit_before": str(before), "hit_after_pin_plus": str(plus),
            "hit_after_pin_minus": str(minus), "average_after": str(averaged),
            "CL18_defect": str(defect), "concavity_violated": defect > 0,
        })

output = {
    "scope": "One finite four-cycle; target spin 0, hit set {1}, pin site 2 outside target set",
    "couplings": {str(edge): str(t) for edge, t in EDGES.items()},
    "method": "Exact spin partition squared; connected current components recovered by the full finite covariance recursion, no occupation cutoff",
    "cases": len(records), "violations": sum(record["concavity_violated"] for record in records),
    "records": records,
}
(BASE / "local-concavity-output.json").write_text(json.dumps(output, indent=2) + "\n")
print(json.dumps({key: value for key, value in output.items() if key != "records"}, indent=2))
for record in records:
    if record["concavity_violated"]:
        print(json.dumps(record, indent=2))
