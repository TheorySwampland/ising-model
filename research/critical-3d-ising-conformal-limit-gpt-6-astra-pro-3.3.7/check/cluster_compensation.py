#!/usr/bin/env python3
"""Exact dictionary checks for cluster-compensation.md, not a critical simulation.

Run with uv. Only the new triangle/ranked-tail/higher-moment/sign-cone formulas
are checked; previous tree and Curie-Weiss tests are not called.
"""
from __future__ import annotations

from collections import defaultdict
from fractions import Fraction as F
from itertools import product
import json
from math import prod
from pathlib import Path


def spin_law(n, edges):
    rows = []
    for sig in product((-1, 1), repeat=n):
        wt = prod((1 + th * sig[i] * sig[j] for i, j, th in edges), start=F(1))
        rows.append((sig, wt))
    norm = sum((wt for _, wt in rows), F(0))
    return [(s, wt / norm) for s, wt in rows]


def components(n, edges, bits):
    parent = list(range(n))
    def root(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i
    for (i, j, _), op in zip(edges, bits):
        if op:
            parent[root(i)] = root(j)
    groups = defaultdict(list)
    for i in range(n):
        groups[root(i)].append(i)
    return tuple(sorted(tuple(v) for v in groups.values()))


def fk_law(n, edges):
    weights = defaultdict(F)
    for bits in product((0, 1), repeat=len(edges)):
        parts = components(n, edges, bits)
        # The omitted edge factors are common to all configurations.
        wt = F(2 ** len(parts))
        for (_, _, th), op in zip(edges, bits):
            wt *= 2 * th if op else 1 - th
        weights[parts] += wt
    norm = sum(weights.values(), F(0))
    return [(parts, wt / norm) for parts, wt in sorted(weights.items())]


def ev(rows, fun):
    return sum((p * fun(s) for s, p in rows), F(0))


def odd_double_factorial(k):
    return prod(range(1, 2 * k, 2))


def check_graph(name, n, edges):
    spins, fk = spin_law(n, edges), fk_law(n, edges)
    a = [F(i + 1, n + 1) for i in range(n)]
    masks = [
        ([x * F(i + 1, n + 2) for i, x in enumerate(a)],
         [x * (1 - F(i + 1, n + 2)) for i, x in enumerate(a)]),
        ([x if i % 2 == 0 else F(0) for i, x in enumerate(a)],
         [x if i % 2 else F(0) for i, x in enumerate(a)]),
    ]
    probes = [[a[i] * F(((i + 2 * j) % n) + 1, 3 * n)
               for i in range(n)] for j in range(3)]
    evaluate = lambda b, sig: sum((x * y for x, y in zip(b, sig)), F(0))
    moment = lambda b, k: ev(spins, lambda sig: evaluate(b, sig) ** k)
    v = moment(a, 2)
    raw_f = 3 * v * v - moment(a, 4)
    deficit = raw_f / (v * v)
    assert 0 <= deficit <= 2
    envelope_checks = 0
    triangle_from_spin = []
    for u, z in masks:
        assert all(u[i] + z[i] == a[i] for i in range(n))
        for b in (u, z, [u[i] + z[i] for i in range(n)]):
            vb = moment(b, 2)
            fb = 3 * vb * vb - moment(b, 4)
            assert 0 <= fb <= raw_f
            envelope_checks += 1
        triangle_from_spin.append(ev(
            spins, lambda sig: abs(evaluate(u, sig)) + abs(evaluate(z, sig))
            - abs(evaluate(a, sig))))

    triangle_fk = [F(0)] * len(masks)
    r1 = F(0)
    er1sq = F(0)
    es2k = {k: F(0) for k in (1, 2, 3, 4)}
    eqk = {k: F(0) for k in (2, 3, 4)}
    er1k = {k: F(0) for k in (2, 3, 4)}
    triangle_checks = 0
    rank_checks = 0
    conditional_moment_checks = 0
    colored_atoms = 0
    cone_p = F(0)
    small = {t: [F(0)] * 3 for t in (F(1, 20), F(1, 5))}
    errors = {(m, t): [F(0)] * 3 for m in (1, 2, 3)
              for t in (F(1, 20), F(1, 5))}
    for parts, geom_p in fk:
        masses = [sum((a[i] for i in c), F(0)) for c in parts]
        order = sorted(range(len(parts)), key=lambda j: (-masses[j], parts[j]))
        squares = [x * x / v for x in masses]
        s = sum(squares, F(0))
        q = sum((x * x for x in squares), F(0))
        r = s - max(squares)
        area = s * s - q
        assert r * r <= s * r <= area
        rank_checks += 1
        r1 += geom_p * r
        er1sq += geom_p * r * r
        for k in es2k:
            es2k[k] += geom_p * s ** k
        for k in eqk:
            value = sum((x ** k for x in squares), F(0))
            assert value <= s ** k - r ** k
            eqk[k] += geom_p * value
            er1k[k] += geom_p * r ** k
            rank_checks += 1
        source_masks = [
            ([sum((u[i] for i in c), F(0)) for c in parts],
             [sum((z[i] for i in c), F(0)) for c in parts])
            for u, z in masks]
        probe_mass = [[sum((b[i] for i in c), F(0)) for c in parts]
                      for b in probes]
        color_p = F(1, 2 ** len(parts))
        cmom = {k: F(0) for k in (2, 3, 4)}
        triangles = [F(0)] * len(masks)
        for signs in product((-1, 1), repeat=len(parts)):
            colored_atoms += 1
            y = sum((x * eps for x, eps in zip(masses, signs)), F(0))
            for k in cmom:
                cmom[k] += color_p * y ** (2 * k) / v ** k
            for j, (u, z) in enumerate(source_masks):
                xval = sum((x * eps for x, eps in zip(u, signs)), F(0))
                zval = sum((x * eps for x, eps in zip(z, signs)), F(0))
                triangles[j] += color_p * (abs(xval) + abs(zval) - abs(xval + zval))
            xp = [sum((x * eps for x, eps in zip(b, signs)), F(0))
                  for b in probe_mass]
            joint_p = geom_p * color_p
            cone_p += joint_p * int(all(x >= 0 for x in xp))
            for t in small:
                for j in range(3):
                    small[t][j] += joint_p * int(abs(xp[j]) <= 3 * t)
                for m in (1, 2, 3):
                    selected = set(order[:m])
                    for j in range(3):
                        rem = sum((probe_mass[j][c] * signs[c]
                                   for c in range(len(parts)) if c not in selected), F(0))
                        errors[(m, t)][j] += joint_p * int(abs(rem) > t)
        assert cmom[2] == s * s + 2 * area
        for k in cmom:
            assert cmom[k] >= s ** k + k * r ** k
            conditional_moment_checks += 1
        for j, value in enumerate(triangles):
            assert value * value <= 8 * v * r
            triangle_fk[j] += geom_p * value
            triangle_checks += 1

    assert es2k[1] == 1
    assert er1sq <= 1 - (eqk[2] + deficit) / 3
    assert eqk[2] <= 3 - deficit - 3 * r1 * r1
    assert es2k[2] - 1 <= 2 - deficit - 2 * r1 * r1
    assert triangle_fk == triangle_from_spin
    for value in triangle_fk:
        assert value * value <= 8 * v * r1
    moment_records = []
    for k in (2, 3, 4):
        spin_moment = moment(a, 2 * k) / v ** k
        gaussian = F(odd_double_factorial(k))
        assert spin_moment <= gaussian * (1 - deficit / 3)
        assert es2k[k] <= spin_moment - k * er1k[k]
        assert es2k[k] <= gaussian * (1 - deficit / 3) - k * r1 ** k
        assert eqk[k] <= gaussian * (1 - deficit / 3) - (k + 1) * r1 ** k
        moment_records.append({"k": k, "spin_moment": str(spin_moment),
                               "conditional_variance_moment": str(es2k[k]),
                               "cluster_mass_moment": str(eqk[k])})
    cone_records = []
    for m in (1, 2, 3):
        for t in small:
            lower = F(1, 2 ** m) - sum(small[t], F(0)) - 2 * sum(errors[(m, t)], F(0))
            assert cone_p >= lower
            cone_records.append({"selected_clusters": m, "t": str(t),
                                 "positive_cone_probability": str(cone_p),
                                 "uncentered_union_lower": str(lower)})
    return {"graph": name, "vertices": n, "edges": len(edges),
            "spin_atoms": len(spins), "fk_partitions": len(fk),
            "colored_atoms": colored_atoms, "envelope_checks": envelope_checks,
            "rank_checks": rank_checks,
            "conditional_triangle_checks": triangle_checks,
            "conditional_moment_checks": conditional_moment_checks,
            "raw_variance": str(v), "deficit": str(deficit),
            "expected_tail": str(r1),
            "triangle": list(map(str, triangle_fk)), "moments": moment_records,
            "cone_checks": cone_records}


def main():
    cube = list(product((0, 1), repeat=3))
    cube_edges = [(i, j, F(1, 3)) for i in range(8) for j in range(i + 1, 8)
                  if sum(abs(cube[i][k] - cube[j][k]) for k in range(3)) == 1]
    graphs = [
        ("edge", 2, [(0, 1, F(1, 2))]),
        ("square", 4, [(0, 1, F(1, 3)), (1, 2, F(1, 2)),
                        (2, 3, F(1, 3)), (3, 0, F(1, 2))]),
        ("cube", 8, cube_edges),
    ]
    results = [check_graph(*g) for g in graphs]
    out = {"status": "PASS", "arithmetic": "fractions.Fraction only",
           "scope": "New finite FK dictionaries only; no beta_c numerics, no continuum inference",
           "graphs": results,
           "totals": {key: sum(g[key] for g in results) for key in
                      ("spin_atoms", "fk_partitions", "colored_atoms",
                       "envelope_checks", "rank_checks",
                       "conditional_triangle_checks", "conditional_moment_checks")},
           "old_checkers_called": False}
    path = Path(__file__).with_suffix(".json")
    path.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"status": out["status"], "totals": out["totals"]}))


if __name__ == "__main__":
    main()

