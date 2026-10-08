#!/usr/bin/env python3
"""Exact finite ES diagnostic for CM4/CM19 and root-cluster placement.

No Monte Carlo; p=1/2, hence every compatible bond/color configuration
has the same joint weight. Its spin marginal independently has weight
2**(number of agreeing edges). These are finite noncritical diagnostics.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path

ASSERTIONS = 0


def check(condition):
    global ASSERTIONS
    ASSERTIONS += 1
    assert condition


def finite_graph(n, edges, boundary, cell):
    rows = []
    joint_spin_weights = defaultdict(int)
    for bonds in product((0, 1), repeat=len(edges)):
        parent = list(range(n))

        def find(v):
            while parent[v] != v:
                v = parent[v]
            return v

        for opened, (x, y) in zip(bonds, edges):
            if opened:
                parent[find(x)] = find(y)
        groups = defaultdict(list)
        for v in range(n):
            groups[find(v)].append(v)
        clusters = [set(c) for c in groups.values()]
        internal = [[int(any(x in c and y in c and not c.intersection(boundary)
                             for c in clusters)) for y in cell] for x in cell]
        for colors in product((-1, 1), repeat=len(clusters)):
            spins = [0] * n
            predicted = [0] * len(cell)
            for c, color in zip(clusters, colors):
                for v in c:
                    spins[v] = color
                if c.intersection(boundary):
                    for i, v in enumerate(cell):
                        if v in c:
                            predicted[i] = color
            joint_spin_weights[tuple(spins)] += 1
            rows.append((tuple(spins[v] for v in boundary),
                         [spins[v] for v in cell], predicted, internal))

    # Separate direct spin computation tests the ES normalization and beta.
    for spins in product((-1, 1), repeat=n):
        check(joint_spin_weights[spins] ==
              2 ** sum(spins[x] == spins[y] for x, y in edges))
    total = len(rows)
    by_boundary = defaultdict(list)
    for row in rows:
        by_boundary[row[0]].append(row)

    def averaged_covariance(index):
        matrix = [[F(0) for _ in cell] for _ in cell]
        for group in by_boundary.values():
            for i in range(len(cell)):
                for j in range(len(cell)):
                    matrix[i][j] += (
                        F(sum(row[index][i] * row[index][j] for row in group), total)
                        - F(sum(row[index][i] for row in group)
                            * sum(row[index][j] for row in group), total * len(group))
                    )
        return matrix

    q = averaged_covariance(1)
    geometry = averaged_covariance(2)
    internal = [[F(sum(row[3][i][j] for row in rows), total)
                 for j in range(len(cell))] for i in range(len(cell))]
    for i in range(len(cell)):
        for j in range(len(cell)):
            check(q[i][j] == internal[i][j] + geometry[i][j])
    for a in product((-2, -1, 0, 1, 2), repeat=len(cell)):
        def form(matrix):
            return sum(a[i] * a[j] * matrix[i][j]
                       for i in range(len(cell)) for j in range(len(cell)))
        check(form(q) == form(internal) + form(geometry))
        check(form(geometry) >= 0)
        check(form(internal) >= 0)
    # Exact PSD for a 2x2 matrix: all principal minors.
    for matrix in (q, internal, geometry):
        check(matrix[0][0] >= 0 and matrix[1][1] >= 0)
        check(matrix[0][0] * matrix[1][1] - matrix[0][1] ** 2 >= 0)
    return total, q, internal, geometry


path = finite_graph(4, [(0, 1), (1, 2), (2, 3)], (0, 3), (1, 2))
cycle = finite_graph(6, [(i, (i + 1) % 6) for i in range(6)], (0, 3), (1, 2))
_, q, internal, geometry = path
check(q == [[F(80, 91), F(24, 91)], [F(24, 91), F(80, 91)]])
check(internal == [[F(16, 27), F(4, 27)], [F(4, 27), F(16, 27)]])
check(geometry == [[F(704, 2457), F(284, 2457)],
                   [F(284, 2457), F(704, 2457)]])
check(sum(map(sum, q)) == F(208, 91))
check(sum(map(sum, internal)) == F(40, 27))
check(sum(map(sum, geometry)) == F(1976, 2457))
free_spin = [(spins, 2 ** int(spins[0] == spins[1]))
             for spins in product((-1, 1), repeat=2)]
free_variance = F(sum(weight * sum(spins) ** 2 for spins, weight in free_spin),
                  sum(weight for _, weight in free_spin))
check(free_variance == F(8, 3))
check(sum(map(sum, q)) < free_variance)

shapes = [((0, 0, 0),),
          ((0, 0, 0), (1, 0, 0)),
          ((0, 0, 0), (-1, 0, 0), (-1, 1, 0)),
          ((0, 0, 0), (0, 1, 0), (0, 2, 0), (0, 2, -1)),
          tuple(product(range(-1, 2), repeat=3))]
placement_tests = 0
for shape in shapes:
    span = [max(v[i] for v in shape) - min(v[i] for v in shape) for i in range(3)]
    previous_weight = F(0)
    for r in range(2, 10):
        actual = sum(all(1 <= x[i] + v[i] <= r - 1
                         for v in shape for i in range(3))
                     for x in product(range(1, r), repeat=3))
        predicted = 1
        for d in span:
            predicted *= max(0, r - 1 - d)
        check(actual == predicted)
        weight = F(predicted, r ** 3)
        check(weight >= previous_weight)
        previous_weight = weight
        placement_tests += 1

output = {
    "status": "passed", "exact_assertions": ASSERTIONS,
    "path_joint_configurations": path[0], "cycle_joint_configurations": cycle[0],
    "placement_cases": placement_tests,
    "path_cell_variance": str(sum(map(sum, q))),
    "path_internal_cluster_variance": str(sum(map(sum, internal))),
    "path_geometry_remainder": str(sum(map(sum, geometry))),
    "path_free_cell_variance": str(free_variance),
    "scope": "finite exact diagnostic; no numerical critical conclusion",
}
outpath = Path(__file__).with_name("contact-mass-fk-result.json")
outpath.write_text(json.dumps(output, indent=2) + "\n")
print(json.dumps(output, indent=2))
