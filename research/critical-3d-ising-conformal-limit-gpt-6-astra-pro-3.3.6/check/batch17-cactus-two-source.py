"""One fixed exact check of the B17 two-source block extension.

This is a new original-spin enumeration of one seven-vertex, two-cycle cactus.
It imports no earlier checker and performs no scan, optimization, or simulation.
"""

from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json


def solve(matrix, rhs):
    rows = [list(row) + [value] for row, value in zip(matrix, rhs)]
    n = len(rows)
    for col in range(n):
        pivot = next(i for i in range(col, n) if rows[i][col])
        rows[col], rows[pivot] = rows[pivot], rows[col]
        scale = rows[col][col]
        rows[col] = [value / scale for value in rows[col]]
        for i in range(n):
            if i == col:
                continue
            scale = rows[i][col]
            rows[i] = [x - scale * y for x, y in zip(rows[i], rows[col])]
    return [row[-1] for row in rows]


def expectation(states, values):
    normalizer = sum(weight for _, weight in states)
    return sum(weight * value for (_, weight), value in zip(states, values)) / normalizer


def model(vertices, edges, source):
    index = {vertex: i for i, vertex in enumerate(vertices)}
    states = []
    for spin in product((-1, 1), repeat=len(vertices)):
        weight = F(1)
        for a, b, tangent in edges:
            weight *= 1 + tangent * spin[index[a]] * spin[index[b]]
        assert weight > 0
        states.append((spin, weight))
    x = [sum(source.get(v, F(0)) * spin[index[v]] for v in vertices) for spin, _ in states]
    correlation = [[expectation(states, [spin[i] * spin[j] for spin, _ in states]) for j in range(len(vertices))] for i in range(len(vertices))]
    response = [expectation(states, [value * spin[i] for (spin, _), value in zip(states, x)]) for i in range(len(vertices))]
    covariance = [[value * value for value in row] for row in correlation]
    p = [value * value for value in response]
    charge = solve(covariance, p)
    energy = sum(a * b for a, b in zip(p, charge))
    variance = expectation(states, [value * value for value in x])
    fourth = expectation(states, [value ** 4 for value in x])
    deficit = (3 * variance ** 2 - fourth) / 2
    insertion = sum(source.get(v, F(0)) * response[index[v]] ** 3 for v in vertices)
    inverse = [[solve(covariance, [F(i == j) for i in range(len(vertices))])[row] for j in range(len(vertices))] for row in range(len(vertices))]
    assert all(inverse[i][j] <= 0 for i in range(len(vertices)) for j in range(len(vertices)) if i != j)
    assert all(value >= 0 for value in charge)
    return dict(vertices=vertices, index=index, states=states, G=correlation, c=covariance, response=response, p=p, C=variance, K=deficit, D0=insertion, E=energy, D=energy-insertion, H=deficit-insertion)


def ratio_record(value):
    return {"numerator": str(value.numerator), "denominator": str(value.denominator), "decimal_display_only": float(value)}


left_edges = [(0, 1, F(1, 2)), (1, 2, F(2, 3)), (2, 3, F(3, 4)), (3, 0, F(1, 3))]
right_edges = [(0, 4, F(2, 5)), (4, 5, F(1, 2)), (5, 6, F(3, 5)), (6, 0, F(4, 5))]
global_source = {0: F(3), 1: F(1), 5: F(2)}
whole = model(list(range(7)), left_edges + right_edges, global_source)
g_left = whole["G"][0][1]
g_right = whole["G"][0][5]
assert g_left == F(8, 13)
assert g_right == F(85, 137)
left_source = {0: 3 + 2 * g_right, 1: F(1)}
right_source = {0: 3 + g_left, 5: F(2)}
left = model([0, 1, 2, 3], left_edges, left_source)
right = model([0, 4, 5, 6], right_edges, right_source)

checks = []
for label, block, first, second, source in [("left", left, 0, 1, left_source), ("right", right, 0, 5, right_source)]:
    ia, ib = block["index"][first], block["index"][second]
    g = block["G"][ia][ib]
    alpha, beta = source[first], source[second]
    v = [row[ia] * row[ib] for row in block["G"]]
    qv = solve(block["c"], v)
    mixed_energy = sum(a * b for a, b in zip(v, qv))
    cap = [F(1, 2) * (row[ia] + row[ib]) for row in block["c"]]
    assert all(value >= 0 for value in qv)
    assert all(a <= b for a, b in zip(v, cap))
    assert g * g <= mixed_energy <= g
    h_formula = g * (1 - g * g) * (alpha ** 3 * beta + alpha * beta ** 3)
    d_formula = h_formula + 4 * (mixed_energy - g * g) * alpha ** 2 * beta ** 2
    coefficient = 1 + 2 / (1 + g)
    assert block["H"] == h_formula > 0
    assert block["D"] == d_formula
    assert block["D"] <= coefficient * block["H"]
    assert coefficient < 3
    for vertex in block["vertices"]:
        assert block["response"][block["index"][vertex]] == whole["response"][vertex]
    checks.append({"block": label, "pair_correlation": ratio_record(g), "mixed_energy": ratio_record(mixed_energy), "H": ratio_record(block["H"]), "D": ratio_record(block["D"]), "coefficient": ratio_record(coefficient), "residual_ratio": ratio_record(block["D"] / block["H"])})

counterterm = whole["response"][0] ** 4
for quantity in ("E", "K", "D0"):
    assert whole[quantity] == left[quantity] + right[quantity] - counterterm
for quantity in ("D", "H"):
    assert whole[quantity] == left[quantity] + right[quantity]
coefficient = max(1 + 2 / (1 + g_left), 1 + 2 / (1 + g_right))
assert whole["D"] <= coefficient * whole["H"]
assert whole["E"] + (coefficient - 1) * whole["D0"] <= coefficient * whole["K"]

window = [1, 2, 4, 6]
window_c = [[whole["c"][i][j] for j in window] for i in window]
window_p = [whole["p"][i] for i in window]
window_charge = solve(window_c, window_p)
window_energy = sum(a * b for a, b in zip(window_p, window_charge))
assert all(value >= 0 for value in window_charge)
assert window_energy <= whole["E"]
assert window_energy + (coefficient - 1) * whole["D0"] <= coefficient * whole["K"]

# New pinned-three-spin factorization on the original heterogeneous left cycle.
pinned = [(spin, weight) for spin, weight in left["states"] if spin[0] == 1]
mom = lambda labels: expectation(pinned, [F(1) if not labels else F(__import__("functools").reduce(lambda x, j: x * spin[j], labels, 1)) for spin, _ in pinned])
third = mom([1, 2, 3]) - mom([1])*mom([2, 3]) - mom([2])*mom([1, 3]) - mom([3])*mom([1, 2]) + 2*mom([1])*mom([2])*mom([3])
a, b, c, d = [edge[2] for edge in left_edges]
pinned_formula = 2*b*c*(a*b+c*d)*(1-a*a)*(1-d*d)/(1+a*b*c*d)**3
assert -third == pinned_formula > 0

record = {
    "design": "One fixed seven-vertex cactus with two heterogeneous unbalanced four-cycles, three original nonnegative source sites, all-vertex and source-omitting windows.",
    "arithmetic": "fractions.Fraction throughout every mathematical assertion; decimals are display only",
    "original_state_count": 128,
    "block_state_count_each": 16,
    "original_source": {str(k): ratio_record(v) for k, v in global_source.items()},
    "left_effective_source": {str(k): ratio_record(v) for k, v in left_source.items()},
    "right_effective_source": {str(k): ratio_record(v) for k, v in right_source.items()},
    "block_checks": checks,
    "whole": {key: ratio_record(whole[key]) for key in ("C", "K", "D0", "E", "D", "H")},
    "whole_residual_ratio": ratio_record(whole["D"]/whole["H"]),
    "whole_coefficient": ratio_record(coefficient),
    "window": window,
    "window_energy": ratio_record(window_energy),
    "pinned_third_negative": ratio_record(-third),
    "assertions": "PASS: M-matrix and charge signs; geometric-mean cap; both exact two-source expansions; both response-preserving effective sources; E/K/D0 articulation subtractions; D/H additivity; refined coefficient and retained window budget; pinned-third factorization.",
    "nonclaims": "No all-source cycle theorem, no continuum simulation, no parameter scan, no prior checker import or execution.",
}
target = Path(__file__).with_suffix(".json")
target.write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(json.dumps({"status": "PASS", "output": str(target), "whole_coefficient": float(coefficient), "whole_residual_ratio": float(whole["D"]/whole["H"]), "blocks": [{"block": row["block"], "residual_ratio": row["residual_ratio"]["decimal_display_only"]} for row in checks]}))
