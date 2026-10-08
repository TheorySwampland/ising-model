#!/usr/bin/env python3
"""Exact finite checks for cluster-flow.md; standard library only.

This is a new quadratic-observation and tree-recursion check, not a repetition
of the batch-003 zero-bias enumeration. All assertions use Fraction arithmetic.
Run from any directory with uv; the JSON is saved beside this script.
"""

from __future__ import annotations

from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path


def spin_law(n, edges):
    atoms = []
    z = F(0)
    for sig in product((-1, 1), repeat=n):
        wt = F(1)
        for i, j, theta in edges:
            wt *= 1 + theta * sig[i] * sig[j]
        atoms.append((sig, wt))
        z += wt
    return [(sig, wt / z) for sig, wt in atoms]


def component(n, edges, bits):
    parent = list(range(n))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    for (i, j, _), b in zip(edges, bits):
        if b:
            parent[find(i)] = find(j)
    parts = {}
    for i in range(n):
        parts.setdefault(find(i), []).append(i)
    return tuple(tuple(c) for c in parts.values())


def fk_law(n, edges):
    atoms = []
    z = F(0)
    for bits in product((0, 1), repeat=len(edges)):
        parts = component(n, edges, bits)
        wt = F(2 ** len(parts))
        for (_, _, theta), b in zip(edges, bits):
            # p/(1-p) = 2 theta/(1-theta); common edge factors cancel.
            wt *= 2 * theta if b else 1 - theta
        atoms.append((parts, wt))
        z += wt
    return [(parts, wt / z) for parts, wt in atoms]


def expectation(atoms, fun):
    return sum((p * fun(x) for x, p in atoms), F(0))


def matmul(a, b):
    n = len(a)
    return [[sum((a[i][k] * b[k][j] for k in range(n)), F(0))
             for j in range(n)] for i in range(n)]


def trace_square(a):
    return sum((a[i][j] * a[j][i]
                for i in range(len(a)) for j in range(len(a))), F(0))


def graph_distance(n, edges):
    d = [[0 if i == j else n + 1 for j in range(n)] for i in range(n)]
    for i, j, _ in edges:
        d[i][j] = d[j][i] = 1
    for k in range(n):
        for i in range(n):
            for j in range(n):
                d[i][j] = min(d[i][j], d[i][k] + d[k][j])
    return d


def connection(parts, n):
    c = [[0] * n for _ in range(n)]
    for part in parts:
        for i in part:
            for j in part:
                c[i][j] = 1
    return c


def check_graph(name, n, edges):
    spins, fk = spin_law(n, edges), fk_law(n, edges)
    g = [[expectation(spins, lambda sig, i=i, j=j: sig[i] * sig[j])
          for j in range(n)] for i in range(n)]
    fk_conn = [(parts, p, connection(parts, n)) for parts, p in fk]
    for i in range(n):
        for j in range(n):
            assert sum((p * c[i][j] for _, p, c in fk_conn), F(0)) == g[i][j]

    # Square roots are rational: this checks placement of sqrt(w), not a
    # numerical approximation to the separate infinite Gaussian estimate.
    root_w = [F(i + 2, i + 3) for i in range(n)]
    w = [x * x for x in root_w]
    source = lambda sig: sum((w[i] * sig[i] for i in range(n)), F(0))
    v = expectation(spins, lambda sig: source(sig) ** 2)
    m4 = expectation(spins, lambda sig: source(sig) ** 4)
    cmat = [[root_w[i] * g[i][j] * root_w[j] for j in range(n)] for i in range(n)]
    schur = max(sum(row, F(0)) for row in cmat)
    distance = graph_distance(n, edges)
    edge_set = {(min(i, j), max(i, j)) for i, j, _ in edges}
    masks = {
        "diagonal": [[F(i == j) for j in range(n)] for i in range(n)],
        "adjacency_indefinite": [[F((min(i, j), max(i, j)) in edge_set and i != j)
                                    for j in range(n)] for i in range(n)],
        "full": [[F(1) for _ in range(n)] for _ in range(n)],
        "distance_one": [[F(distance[i][j] <= 1) for j in range(n)] for i in range(n)],
        "far_label": [[F(abs(i - j) >= n - 2) for j in range(n)] for i in range(n)],
        "fractional": [[F((i + j) % 3, 3) if i != j else F(0)
                         for j in range(n)] for i in range(n)],
    }
    records = []
    for label, k in masks.items():
        araw = [[w[i] * k[i][j] * w[j] for j in range(n)] for i in range(n)]
        bmat = [[root_w[i] * k[i][j] * root_w[j] for j in range(n)] for i in range(n)]
        u = [(sum((araw[i][j] * c[i][j]
                   for i in range(n) for j in range(n)), F(0)) / v, p)
             for _, p, c in fk_conn]
        mu = sum((x * p for x, p in u), F(0))
        variance = sum((x * x * p for x, p in u), F(0)) - mu * mu
        spin_q = lambda sig: sum((araw[i][j] * sig[i] * sig[j]
                                 for i in range(n) for j in range(n)), F(0)) / v
        assert expectation(spins, spin_q) == mu
        spin_var = expectation(spins, lambda sig: spin_q(sig) ** 2) - mu * mu
        trace = trace_square(matmul(araw, g)) / (v * v)
        trace_reweighted = trace_square(matmul(bmat, cmat)) / (v * v)
        hs = sum((z * z for row in bmat for z in row), F(0))
        assert trace == trace_reweighted
        assert 0 <= variance <= spin_var <= 2 * trace
        assert trace <= schur * schur * hs / (v * v)
        records.append({"mask": label, "variance": str(variance),
                        "spin_quadratic_variance": str(spin_var),
                        "twice_trace": str(2 * trace),
                        "weighted_hs_bound": str(2 * schur * schur * hs / (v * v))})

    # A nonzero zero-diagonal symmetric adjacency mask cannot be PSD: PSD
    # would imply each off-diagonal entry squared <= K_ii K_jj = 0.
    assert any(masks["adjacency_indefinite"][i][j] for i in range(n) for j in range(n))

    cluster_records = []
    for radius in (1, 2):
        vals = []
        for parts, p, conn in fk_conn:
            mass = [(part, sum((w[i] for i in part), F(0))) for part in parts]
            small = [z for part, z in mass
                     if max(distance[i][j] for i in part for j in part) <= radius]
            a = sum((z ** 2 for z in small), F(0)) / v
            t = sum((z ** 4 for z in small), F(0)) / (v * v)
            s2 = sum((z ** 2 for _, z in mass), F(0)) / v
            s4 = sum((z ** 4 for _, z in mass), F(0)) / (v * v)
            u = sum((w[i] * w[j] * conn[i][j]
                     for i in range(n) for j in range(n)
                     if distance[i][j] <= radius), F(0)) / v
            assert 0 <= a <= u <= s2 and 0 <= t <= a * a
            vals.append((p, a, t, s2, s4, u))
        av = lambda index, power=1: sum((row[0] * row[index] ** power for row in vals), F(0))
        mean_s, mean_b = av(3), av(3) - av(1)
        var_s = av(3, 2) - mean_s * mean_s
        var_b = sum((p * (s2 - a) ** 2 for p, a, _, s2, _, _ in vals), F(0)) - mean_b ** 2
        q2 = av(5, 2)
        deficit = 3 - m4 / (v * v)
        large_deficit = 2 * (av(4) - av(2)) - 3 * var_b
        assert mean_s == 1 and 0 <= var_s <= 2
        assert deficit == 2 * av(4) - 3 * var_s
        assert av(1, 2) <= q2 and av(2) <= q2
        variance_error = abs(var_s - var_b)
        if variance_error > q2:
            assert (variance_error - q2) ** 2 <= 8 * q2
        deficit_error = abs(deficit - large_deficit)
        if deficit_error > 5 * q2:
            assert (deficit_error - 5 * q2) ** 2 <= 72 * q2
        cluster_records.append({"radius": radius, "small_second_moment": str(av(1, 2)),
                                "short_pair_second_moment": str(q2),
                                "small_fourth_mass": str(av(2)),
                                "deficit_error": str(deficit_error)})
    return {"graph": name, "vertices": n, "edges": len(edges),
            "spin_atoms": len(spins), "fk_atoms": len(fk),
            "pair_checks": n * n, "mask_check": records,
            "small_cluster_check": cluster_records}


def tree_step(b):
    _, a, c, d, e = b
    return [F(1), 2*a, 2*c + 2*a*a, 2*d + 6*a*c,
            2*e + 8*a*d + 6*c*c]


def tree_recursion(depth, theta):
    a, c, total = [F(1)] * 5, [F(1)] * 5, F(1)
    for _ in range(depth):
        an = tree_step([F(1)] + [a[k] * (theta if k % 2 else 1) for k in range(1, 5)])
        cn = tree_step([F(1)] + [theta * c[k] for k in range(1, 5)])
        total = 2 * total + cn[4] - 2 * theta * c[4]
        a, c = an, cn
    return a, c, total


def check_tree():
    theta = F(3, 5)
    edges = [(0, 1, theta), (0, 2, theta), (1, 3, theta),
             (1, 4, theta), (2, 5, theta), (2, 6, theta)]
    spins, fk = spin_law(7, edges), fk_law(7, edges)
    a, c, total = tree_recursion(2, theta)
    root_plus = [(sig, 2*p) for sig, p in spins if sig[0] == 1]
    for k in range(1, 5):
        assert a[k] == expectation(root_plus, lambda sig: sum(sig[3:]) ** k)
        assert c[k] == expectation(fk, lambda parts: sum(i >= 3 for part in parts if 0 in part for i in part) ** k)
    direct_total = expectation(fk, lambda parts: sum(sum(i >= 3 for i in part) ** 4 for part in parts))
    assert total == direct_total
    a4, _, total4 = tree_recursion(4, theta)
    ratio = (3 * a4[2] ** 2 - a4[4]) / total4
    assert ratio == F(461993758264, 510757876175) and ratio < 1
    return {"calibration_depth": 2, "calibration_spin_atoms": 128,
            "calibration_fk_atoms": 64, "moment_checks": 9,
            "counterexample_depth": 4, "vertices": 31, "leaves": 16,
            "theta": str(theta), "raw_deficit_to_fk_fourth_ratio": str(ratio)}


def check_bridge():
    left = spin_law(2, [(0, 1, F(2, 5))])
    right = spin_law(2, [(0, 1, F(3, 7))])
    wx, wy, t = (F(1), F(2)), (F(3), F(1)), F(4, 9)

    def moments(law, w, root):
        src = lambda sig: sum(w[i] * sig[i] for i in range(2))
        v = expectation(law, lambda sig: src(sig) ** 2)
        m = expectation(law, lambda sig: src(sig) * sig[root])
        h = 3*v*m - expectation(law, lambda sig: src(sig) ** 3 * sig[root])
        deficit = 3*v*v - expectation(law, lambda sig: src(sig) ** 4)
        return v, m, h, deficit

    vx, mx, hx, dx = moments(left, wx, 1)
    vy, my, hy, dy = moments(right, wy, 0)
    joined = spin_law(4, [(0, 1, F(2, 5)), (1, 2, t), (2, 3, F(3, 7))])
    ww = wx + wy
    src = lambda sig: sum(ww[i] * sig[i] for i in range(4))
    v = expectation(joined, lambda sig: src(sig) ** 2)
    d = 3*v*v - expectation(joined, lambda sig: src(sig) ** 4)
    rhs = dx + dy + 4*t*(my*hx + mx*hy) + 12*t*t*mx*mx*my*my
    assert v == vx + vy + 2*t*mx*my
    assert hx >= 0 and hy >= 0 and d == rhs and d >= dx + dy
    return {"joined_spin_atoms": 16, "deficit": str(d),
            "bridge_increment": str(d-dx-dy), "formula_pass": True}


def main():
    graph = [
        check_graph("path_four", 4, [(0, 1, F(1, 3)), (1, 2, F(1, 2)), (2, 3, F(2, 3))]),
        check_graph("ladder_six", 6, [(0, 1, F(1, 3)), (1, 2, F(1, 2)),
                                     (3, 4, F(2, 3)), (4, 5, F(1, 3)),
                                     (0, 3, F(1, 2)), (1, 4, F(2, 3)), (2, 5, F(1, 3))]),
        check_graph("binary_tree_seven", 7, [(0, 1, F(3, 5)), (0, 2, F(3, 5)),
                                             (1, 3, F(3, 5)), (1, 4, F(3, 5)),
                                             (2, 5, F(3, 5)), (2, 6, F(3, 5))]),
    ]
    result = {"status": "PASS", "arithmetic": "fractions.Fraction",
              "scope": "finite quadratic observation, trace/Schur/HS, small-cluster and bridge/tree checks; not a numerical proof of the infinite theorem",
              "graph_check": graph, "tree_recursion": check_tree(), "bridge": check_bridge(),
              "count": {"main_spin_atoms": sum(x["spin_atoms"] for x in graph),
                        "main_fk_atoms": sum(x["fk_atoms"] for x in graph),
                        "pair_checks": sum(x["pair_checks"] for x in graph),
                        "quadratic_masks": sum(len(x["mask_check"]) for x in graph),
                        "small_cluster_cases": sum(len(x["small_cluster_check"]) for x in graph)}}
    target = Path(__file__).with_suffix(".json")
    target.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": result["status"], "count": result["count"],
                      "tree_ratio": result["tree_recursion"]["raw_deficit_to_fk_fourth_ratio"],
                      "output": str(target)}))


if __name__ == "__main__":
    main()
