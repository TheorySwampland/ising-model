"""Targeted reviewer check: the avoidance density is not a conditional hazard.

Triangle, exp(J)=2 on all three edges, a=b=0, c=d=1.  Conditioning
the original two-current record to ({0},{1}) forces both currents
to vanish.  Only the independent vacuum current remains random.
"""

from fractions import Fraction
from itertools import product
import json
from pathlib import Path

edges = ((0, 1), (0, 2), (1, 2))
classes = (4, 1, 3)  # zero, positive even, odd; common edge scale 4
vacuum = 0
connected = 0

for states in product(range(3), repeat=3):
    source = 0
    mass = 1
    neighbors = [set() for _ in range(3)]
    for state, (left, right) in zip(states, edges):
        mass *= classes[state]
        if state:
            neighbors[left].add(right)
            neighbors[right].add(left)
        if state == 2:
            source ^= (1 << left) ^ (1 << right)
    if source:
        continue
    vacuum += mass
    seen = {0}
    frontier = [0]
    while frontier:
        for vertex in neighbors[frontier.pop()]:
            if vertex not in seen:
                seen.add(vertex)
                frontier.append(vertex)
    if 1 in seen:
        connected += mass

z_triangle = Fraction(vacuum, 4**3)
z_pair = Fraction(5, 4)
ratio = z_triangle / z_pair**2
density_h = 1 - 1 / ratio
actual_conditional_extra = Fraction(connected, vacuum)
assert z_triangle == Fraction(19, 8)
assert ratio == Fraction(38, 25)
assert density_h == Fraction(13, 38)
assert actual_conditional_extra == Fraction(7, 19)
assert actual_conditional_extra - density_h == Fraction(1, 38)

report = {
    "graph": "triangle",
    "exp_J_each_edge": "2",
    "physical_marks": {"a": 0, "b": 0, "c": 1, "d": 1},
    "conditioned_native_components": [[0], [1]],
    "compressed_single_current_classes_checked": 27,
    "scaled_vacuum_partition": vacuum,
    "scaled_connecting_mass": connected,
    "partition_ratio_r": str(ratio),
    "density_h": str(density_h),
    "actual_conditional_extra_probability": str(actual_conditional_extra),
    "difference": str(actual_conditional_extra - density_h),
    "scope": "A counterexample only to the extra conditional-hazard interpretation; not to the avoidance-density identities.",
}
target = Path(__file__).with_name("conditional-record-boundary.json")
target.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
print(json.dumps(report, indent=2, sort_keys=True))
