"""Exact one-graph calibration of the susceptibility-biased double current.

No current count is truncated: edge states are zero, positive even, and odd,
whose complete factorial series at J=log(2) are 1, 1/4, and 3/4.
Only one fixed six-cycle is enumerated. All claims are finite rational checks.
Run with uv run python finite-cycle-check.py.
"""

from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json


N = 6
EDGES = [(i, (i + 1) % N) for i in range(N)]
CHECKS = []


def record(name, condition):
    if not condition:
        raise AssertionError(name)
    CHECKS.append(name)


def component(mask, root=0):
    reached = {root}
    while True:
        before = len(reached)
        for e, (x, y) in enumerate(EDGES):
            if mask & (1 << e) and (x in reached or y in reached):
                reached.update((x, y))
        if len(reached) == before:
            return frozenset(reached)


def current_state(code):
    parity, support, weight = 0, 0, 1
    for e, state in enumerate(code):
        # We multiply every edge series by 4, a common factor that cancels.
        weight *= (4, 1, 3)[state]
        if state:
            support |= 1 << e
        if state == 2:
            x, y = EDGES[e]
            parity ^= (1 << x) | (1 << y)
    return parity, support, weight


states = [current_state(code) for code in product(range(3), repeat=N)]
vac = [(mask, wt) for parity, mask, wt in states if parity == 0]
worm = []
source_norm = [0] * N
for parity, mask, wt in states:
    for y in range(N):
        if parity == ((1 << 0) ^ (1 << y)):
            worm.append((y, mask, wt))
            source_norm[y] += wt

dist = {}
for mask1, wt1 in vac:
    for y, mask2, wt2 in worm:
        c = component(mask1 | mask2)
        record_check = y in c
        if not record_check:
            raise AssertionError("physical source endpoint must remain in full component")
        dist[c] = dist.get(c, 0) + wt1 * wt2
current_norm = sum(dist.values())
dist = {c: F(wt, current_norm) for c, wt in dist.items()}
g_current = [F(source_norm[y], source_norm[0]) for y in range(N)]
chi_current = sum(g_current)
record("source normalizers cancel under the actual endpoint prior",
       current_norm == source_norm[0] * sum(source_norm))
record("full exact current law is normalized", sum(dist.values()) == 1)

# Independent spin enumeration: multiplying every Ising edge weight by 2
# makes its equal-spin/unequal-spin weights 4 and 1.
spin_norm = 0
spin_sum = [0] * N
for sigma in product((-1, 1), repeat=N):
    wt = 1
    for x, y in EDGES:
        wt *= 4 if sigma[x] == sigma[y] else 1
    spin_norm += wt
    for y in range(N):
        spin_sum[y] += wt * sigma[0] * sigma[y]
g_spin = [F(value, spin_norm) for value in spin_sum]
record("all source normalizers equal independent Ising correlations", g_spin == g_current)

occupancy = [sum(p for c, p in dist.items() if z in c) for z in range(N)]
record("all six one-site marginals equal G on this transitive graph", occupancy == g_spin)
mean_mass = sum(len(c) * p for c, p in dist.items())
second_mass = sum(len(c) ** 2 * p for c, p in dist.items())
record("exact first mass equals susceptibility", mean_mass == chi_current)
record("paid chain estimate bounds second mass", second_mass <= 2 * chi_current**2)

a = g_spin[1]
b = g_spin[-1]
g = g_spin[2]
joint = sum(p for c, p in dist.items() if 1 in c and 5 in c)
covariance = joint - a * b
record("neighbor occupancy covariance is strictly negative", covariance < 0)
record("retained lower chain bound", joint >= max(a, b) * g)
record("retained upper chain bound", joint <= (a + b) * g - max(a, b) * g**2)

t = F(3, 5)
singleton_formula = (1 - t*t)**2 / (chi_current * (1 + t**N)**2)
record("complete-component singleton formula", dist[frozenset({0})] == singleton_formula)
record("two-neighbor joint from singleton inclusion-exclusion", joint == 2*a - 1 + singleton_formula)

# Independent FK enumeration at p=3/4. The common factor 4^-N cancels.
fk_norm = 0
fk_dist = {}
for mask in range(1 << N):
    unseen = set(range(N))
    count = 0
    while unseen:
        c = component(mask, next(iter(unseen)))
        unseen.difference_update(c)
        count += 1
    wt = 3 ** mask.bit_count() * 2**count
    c = component(mask)
    fk_dist[c] = fk_dist.get(c, 0) + wt
    fk_norm += wt
fk_dist = {c: F(wt, fk_norm) for c, wt in fk_dist.items()}
fk_joint = sum(p for c, p in fk_dist.items() if 1 in c and 5 in c)
fk_occ = [sum(p for c, p in fk_dist.items() if z in c) for z in range(N)]
record("independent FK one-site marginal is the same G", fk_occ == occupancy)
record("FK and current joint membership differ", fk_joint != joint)
record("FK neighbor covariance nonnegative in this example", fk_joint >= a*b)


def exact(value):
    return str(value)


result = {
    "scope": "one exact finite uniform six-cycle, J=log(2), tanh J=3/5; no count truncation or parameter scan",
    "graph": {"vertices": N, "edges": EDGES,
              "induced_cubic_embedding": [[0,0,0],[1,0,0],[1,1,0],[1,1,1],[0,1,1],[0,0,1]]},
    "enumeration": {"single_current_states": len(states), "vacuum_states": len(vac),
                    "worm_states": len(worm), "two_current_pairs": len(vac)*len(worm),
                    "spin_states": 2**N, "fk_states": 2**N},
    "correlations": [exact(v) for v in g_spin],
    "chi": exact(chi_current), "mean_mass": exact(mean_mass), "second_mass": exact(second_mass),
    "current_singleton": exact(singleton_formula),
    "current_neighbor_joint": exact(joint), "product_of_marginals": exact(a*b),
    "current_neighbor_covariance": exact(covariance),
    "fk_neighbor_joint": exact(fk_joint),
    "current_component_distribution": {",".join(map(str, sorted(c))): exact(p) for c,p in sorted(dist.items(), key=lambda item: (len(item[0]), sorted(item[0])))},
    "checks_passed": len(CHECKS), "checks": CHECKS, "status": "PASS"
}
output = Path(__file__).with_suffix(".json")
output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
print(json.dumps({k: result[k] for k in ["status", "checks_passed", "chi", "current_neighbor_joint", "product_of_marginals", "current_neighbor_covariance", "fk_neighbor_joint"]}, indent=2))
