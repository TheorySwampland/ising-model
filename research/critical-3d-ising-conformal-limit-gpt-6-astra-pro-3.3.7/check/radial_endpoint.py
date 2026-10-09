#!/usr/bin/env python3
"""Exact new coefficient checks for RE9, RE11, RE25, and RE28.

This file does not rerun an earlier checker, approximate beta_c, evaluate a
radial integral numerically, or test a thermodynamic/scaling limit.  The
uniform analytic estimates are proved in work/radial-endpoint.md.
"""

from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path


def padd(*polys):
    out = {}
    for poly in polys:
        for key, value in poly.items():
            out[key] = out.get(key, F(0)) + value
    return {key: value for key, value in out.items() if value}


def pscale(poly, scalar):
    return {key: scalar * value for key, value in poly.items() if scalar * value}


def pmul(left, right):
    out = {}
    for lk, lv in left.items():
        for rk, rv in right.items():
            key = tuple(a + b for a, b in zip(lk, rk))
            out[key] = out.get(key, F(0)) + lv * rv
    return {key: value for key, value in out.items() if value}


def ppow(poly, n):
    out = {(0, 0, 0, 0): F(1)}
    for _ in range(n):
        out = pmul(out, poly)
    return out


def pderiv(poly, coordinate):
    out = {}
    for key, value in poly.items():
        power = key[coordinate]
        if power:
            new_key = list(key)
            new_key[coordinate] -= 1
            out[tuple(new_key)] = value * power
    return out


one = {(0, 0, 0, 0): F(1)}
t = {(1, 0, 0, 0): F(1)}
d = {(0, 1, 0, 0): F(1)}
h = {(0, 0, 1, 0): F(1)}
delta = {(0, 0, 0, 1): F(1)}
q = padd(t, d)
r = padd(one, delta)
polynomial_checks = 0
expected_derivatives = [one, padd(one, pscale(delta, 2)),
                        padd(pscale(delta, 2), pscale(ppow(delta, 2), 3))]
for k in range(3):
    test = pmul(r, ppow(delta, k))
    assert pderiv(test, 3) == expected_derivatives[k]
    polynomial_checks += 1
    actual_score_product = pmul(
        padd(pmul(q, ppow(r, 2)), pscale(pmul(h, r), -1), pscale(t, -1)),
        ppow(delta, k),
    )
    expected_score_product = padd(
        pmul(padd(d, pscale(h, -1)), ppow(delta, k)),
        pmul(padd(pscale(q, 2), pscale(h, -1)), ppow(delta, k + 1)),
        pmul(q, ppow(delta, k + 2)),
    )
    assert actual_score_product == expected_score_product
    polynomial_checks += 1


def graph(name, vertices, edges):
    vertices = list(vertices)
    edges = [tuple(sorted(edge)) for edge in edges]
    assert len(set(edges)) == len(edges)
    neighbors = {x: set() for x in vertices}
    for x, y in edges:
        assert x != y
        neighbors[x].add(y)
        neighbors[y].add(x)
    return name, vertices, edges, neighbors


cube_vertices = list(product(range(2), repeat=3))
cube_index = {x: i for i, x in enumerate(cube_vertices)}
cube_edges = [(cube_index[x], cube_index[y])
              for x, y in combinations(cube_vertices, 2)
              if sum(abs(a - b) for a, b in zip(x, y)) == 1]
graphs = [
    graph("isolated", range(1), []),
    graph("path3", range(3), [(0, 1), (1, 2)]),
    graph("square", range(4), [(0, 1), (1, 2), (2, 3), (0, 3)]),
    graph("six_leaf_star", range(7), [(0, i) for i in range(1, 7)]),
    graph("cube2", range(8), cube_edges),
]


def primitive(vertices, edges, signed_edges, diagonals):
    row = {x: F(0) for x in vertices}
    for x, y in edges:
        row[x] += signed_edges[x, y]
        row[y] += signed_edges[x, y]
    return sum((row[x] ** 2 + (1 - 2 * diagonals[x]) * row[x]) / 4
               for x in vertices)


def correction(vertices, edges, spin, beta, diagonals):
    signed = {(x, y): beta * spin[x] * spin[y] for x, y in edges}
    return primitive(vertices, edges, signed, diagonals)


primitive_checks = 0
weighted_laplacian_checks = 0
spin_patterns = 0
beta_values = [F(1, 5), F(2, 9), F(3, 7)]
graph_counts = {}
for name, vertices, edges, neighbors in graphs:
    pattern_count = 0
    for values in product([-1, 1], repeat=len(vertices)):
        spin = dict(zip(vertices, values))
        pattern_count += 1
        spin_patterns += 1
        for beta in beta_values:
            signed = {(x, y): beta * spin[x] * spin[y] for x, y in edges}
            diagonals = {x: F(x + 1, 7) for x in vertices}
            row = {x: sum(signed[tuple(sorted((x, y)))] for y in neighbors[x])
                   for x in vertices}
            for edge in edges:
                x, y = edge
                plus = dict(signed)
                minus = dict(signed)
                step = F(1, 11)
                plus[edge] += step
                minus[edge] -= step
                derivative = (primitive(vertices, edges, plus, diagonals)
                              - primitive(vertices, edges, minus, diagonals)) / (2 * step)
                expected = (1 - diagonals[x] - diagonals[y] + row[x] + row[y]) / 2
                assert derivative == expected
                primitive_checks += 1
            for weights in [{x: F(1) for x in vertices},
                            {x: F((x % 3) - 1, 2) for x in vertices}]:
                stars = {x: beta * spin[x] * sum(spin[y] for y in neighbors[x])
                         for x in vertices}
                lhs = sum(weights[x] * (stars[x] ** 2 + (1 - 12 * beta) * stars[x]) / 4
                          for x in vertices)
                lap = {x: 6 * spin[x] - sum(spin[y] for y in neighbors[x])
                       for x in vertices}
                rhs = (-9 * beta ** 2 * sum(weights.values())
                       + beta / 4 * sum((weights[x] + weights[y]) * spin[x] * spin[y]
                                        for x, y in edges)
                       + beta ** 2 / 4 * sum(weights[x] * lap[x] ** 2 for x in vertices))
                assert lhs == rhs
                weighted_laplacian_checks += 1
    graph_counts[name] = {"vertices": len(vertices), "edges": len(edges),
                          "spin_patterns": pattern_count}


contrast_checks = 0
contrast_pairs = 0
for name, vertices, edges, neighbors in graphs:
    diagonals = {x: F(x + 1, 7) for x in vertices}
    retuning = {edge: F(2 * index - 3, 10) for index, edge in enumerate(edges)}
    for x, z in combinations(vertices, 2):
        common = len(neighbors[x] & neighbors[z])
        if z in neighbors[x] or common == 0:
            continue
        contrast_pairs += 1
        rest = [u for u in vertices if u not in (x, z)]
        for values in product([-1, 1], repeat=len(rest)):
            spin = dict(zip(rest, values))
            for beta in beta_values:
                contrast = F(0)
                for sx, sz in product([-1, 1], repeat=2):
                    spin[x], spin[z] = sx, sz
                    energy_correction = correction(vertices, edges, spin, beta, diagonals)
                    energy_correction += sum(retuning[a, b] * spin[a] * spin[b]
                                             for a, b in edges)
                    contrast += sx * sz * energy_correction
                assert contrast == 2 * beta ** 2 * common
                contrast_checks += 1


result = {
    "status": "PASS",
    "unit": "Ising 3.3.7",
    "batch": "007",
    "script_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
    "arithmetic": "exact fractions and a four-variable polynomial ring",
    "checks": {
        "integration_by_parts_polynomial_identities": polynomial_checks,
        "distinct_spin_patterns": spin_patterns,
        "changed_edge_primitive_derivatives": primitive_checks,
        "weighted_laplacian_identities": weighted_laplacian_checks,
        "distance_two_vertex_pairs": contrast_pairs,
        "distance_two_conditioning_and_retuning_contrasts": contrast_checks,
    },
    "graphs": graph_counts,
    "beta_samples": [str(beta) for beta in beta_values],
    "scope": [
        "New finite coefficient identities only; beta samples are not beta_c estimates.",
        "Both boundary-retained diagonal six and signed local weights are tested.",
        "The distance-two contrast includes heterogeneous bounded diagonal terms and signed nearest-neighbor retuning.",
        "The volume-uniform radial estimates and original critical-state limit are analytic proofs, not consequences of these finite checks.",
        "No old checker is executed.",
    ],
}
output = Path(__file__).with_suffix(".json")
output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
print(json.dumps(result, indent=2, ensure_ascii=False))
