"""Exact finite checks for dense-remeshing.md, not a critical simulation.

Run from this unit with:
  uv run --no-project python check/dense_remeshing.py
Only the new geometry, conditional-curvature witness, and local charge
cancellation are tested. The infinite-volume source bound is a proved input.
"""

from collections import Counter
from fractions import Fraction
from itertools import product
import json
from pathlib import Path


def add(x, y):
    return tuple(a + b for a, b in zip(x, y))


DIR = tuple(tuple(sign if i == j else 0 for i in range(3))
            for j in range(3) for sign in (-1, 1))
P = ((0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0))
PC = set(P)
PI = {p: P[(k + 1) % 4] for k, p in enumerate(P)}


def edge(x, y):
    return tuple(sorted((x, y)))


groups = [set(add(p, d) for d in DIR) - PC for p in P]
assert all(len(g) == 4 for g in groups)
shell = set().union(*groups)
assert len(shell) == 16
closed = PC | shell
for z in product((-4, 0, 4), repeat=3):
    if z != (0, 0, 0):
        assert closed.isdisjoint({add(x, z) for x in closed})

old = {edge(p, add(p, d)) for p in P for d in DIR}
new = {edge(PI.get(x, x), PI.get(y, y)) for x, y in old}
internal = {e for e in old if set(e) <= PC}
assert len(internal) == 4 and old & new == internal
assert len(old - new) == len(new - old) == 16
counts = Counter(sum((x[i] - y[i]) ** 2 for i in range(3))
                 for x, y in new - old)
assert counts == {4: 4, 2: 12}
deg_old = Counter(x for e in old for x in e)
deg_new = Counter(x for e in new for x in e)
assert deg_old == deg_new
assert all(deg_old[p] == 6 for p in P)

spins = tuple(product((-1, 1), repeat=4))
q = Fraction(2)  # e^(2 beta)=2; beta is not beta_c.
domination = q ** (-20)  # e^(-40 beta)


def law(A, s):
    h = [(1 - s) * A[k] + s * A[(k - 1) % 4] for k in range(4)]
    weights = []
    for sig in spins:
        en = sum(sig[k] * sig[(k + 1) % 4] for k in range(4))
        en += sum(h[k] * sig[k] for k in range(4))
        power = en / 2
        assert power.denominator == 1
        weights.append(q ** int(power))
    Z = sum(weights)
    return tuple(w / Z for w in weights)


checked = 0
strict_witness = []
for A in product((-4, -2, 0, 2, 4), repeat=4):
    d = tuple(A[(k - 1) % 4] - A[k] for k in range(4))
    sum_d2 = sum(x*x for x in d)
    values = tuple(sum(d[k] * sig[k] for k in range(4)) for sig in spins)
    for s in (Fraction(0), Fraction(1, 2), Fraction(1)):
        p = law(A, s)
        assert min(p) >= domination / 16
        mean = sum(prob * val for prob, val in zip(p, values))
        var = sum(prob * (val - mean)**2 for prob, val in zip(p, values))
        assert var >= domination * sum_d2
        checked += 1
        if A == (4, 0, 0, 0):
            assert sum_d2 == 32 and var > 0
            strict_witness.append({
                "s": str(s),
                "var_D_over_beta": str(var),
                "uniform_domination_lower_bound": str(domination * sum_d2),
            })

# A fixed linear test inside the remeshed box has exact local zero charge
# and squared source norm 2 a^2. All values here are rational.
linear_tests = 0
for a in (Fraction(1, 8), Fraction(1, 17), Fraction(1, 100)):
    j = tuple(a * (PI[p][0] - p[0]) for p in P)
    assert j == (a, 0, -a, 0)
    assert sum(j) == 0
    assert sum(x*x for x in j) == 2*a*a
    linear_tests += 1

# Arbitrary within-cube permutations preserve each block charge. Check
# a non-linear polynomial test and two cycles on an eight-vertex cube.
cube = tuple(product((0, 1), repeat=3))
for shift in (1, 3, 7):
    cp = {p: cube[(i + shift) % 8] for i, p in enumerate(cube)}
    def f(x):
        return 3*x[0] - x[1]*x[2] + 5*x[0]*x[1]
    assert sum(f(cp[p]) - f(p) for p in cube) == 0

result = {
    "unit": "Ising 3.3.10",
    "proof": "work/dense-remeshing.md",
    "status": "pass",
    "exact_arithmetic": "integer geometry and Fraction",
    "critical_parameter_used": False,
    "geometry": {
        "core_sites": 4, "distinct_shell_sites": 16,
        "tested_neighbor_anchors": 26,
        "preserved_internal_edges": 4, "rewired_boundary_edges": 16,
        "new_boundary_squared_length_counts": dict(counts),
        "incident_degrees_preserved": True,
    },
    "conditional_core_checks": {
        "q_equals_exp_2beta": str(q),
        "exterior_field_patterns": 625,
        "interpolation_parameters": ["0", "1/2", "1"],
        "probability_domination_and_variance_checks": checked,
        "strict_witness": strict_witness,
    },
    "block_charge_checks": {
        "sharp_linear_test_meshes": linear_tests,
        "nonlinear_eight_vertex_cycle_checks": 3,
    },
    "limits": [
        "Finite checks do not prove a scaling limit.",
        "Critical signed-source domination is imported with its audited proof.",
        "Uniformity in arbitrary beta and N is proved analytically in DR6.",
    ],
}
out = Path(__file__).with_suffix(".json")
out.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
print(json.dumps({"status": "pass", "conditional_checks": checked,
                  "output": str(out)}, ensure_ascii=False))
