"""Reproduce the bounded batch-06 matrix-candidate exploration.

This source consolidates the three inline programs actually executed during
research. The consolidated file was saved afterwards and was not itself rerun.
No negative matrix was found in the declared positive-field search range.
That finite result is not evidence sufficient for a universal Loewner theorem.

Use: uv run python magnetic_matrix_exploration.py [exact|float|all]
The float branch additionally needs numpy, available during the recorded run.
"""

from fractions import Fraction as F
from itertools import combinations, product
from random import Random
import json
import sys


def covariance(n, edges, coupling, field):
    total = F(0)
    mean = [F(0)] * n
    second = [[F(0)] * n for _ in range(n)]
    for spin in product((-1, 1), repeat=n):
        weight = F(1)
        for i, j in edges:
            weight *= 1 + coupling * spin[i] * spin[j]
        for i in range(n):
            weight *= 1 + field[i] * spin[i]
        total += weight
        for i in range(n):
            mean[i] += weight * spin[i]
            for j in range(n):
                second[i][j] += weight * spin[i] * spin[j]
    mean = [value / total for value in mean]
    return [[second[i][j] / total - mean[i] * mean[j]
             for j in range(n)] for i in range(n)]


def minus_third_matrix(n, edges, coupling, field):
    rows = []
    total = F(0)
    for spin in product((-1, 1), repeat=n):
        weight = F(1)
        for i, j in edges:
            weight *= 1 + coupling * spin[i] * spin[j]
        for i in range(n):
            weight *= 1 + field[i] * spin[i]
        rows.append((spin, weight))
        total += weight
    mean = [sum(weight * spin[i] for spin, weight in rows) / total
            for i in range(n)]
    return [[[-sum(weight * (spin[i] - mean[i]) * (spin[j] - mean[j])
                   * (spin[k] - mean[k]) for spin, weight in rows) / total
              for j in range(n)] for i in range(n)] for k in range(n)]


def is_psd_exact(matrix):
    """Symmetric elimination including a zero-pivot row test, over Fraction."""
    size = len(matrix)
    reduced = [row[:] for row in matrix]
    for k in range(size):
        if reduced[k][k] < 0:
            return False
        if reduced[k][k] == 0:
            if any(reduced[k][j] for j in range(k + 1, size)):
                return False
            continue
        for i in range(k + 1, size):
            for j in range(k + 1, size):
                reduced[i][j] -= (reduced[i][k] * reduced[k][j]
                                  / reduced[k][k])
    return True


SMALL_GRAPH = [
    (2, [(0, 1)]),
    (3, [(0, 1), (1, 2)]),
    (3, [(0, 1), (1, 2), (2, 0)]),
    (4, [(0, 1), (0, 2), (0, 3)]),
    (4, [(0, 1), (1, 2), (2, 3)]),
    (4, [(0, 1), (1, 2), (2, 3), (3, 0)]),
]
COUPLING = (F(1, 5), F(1, 2), F(4, 5))
FIELD = (F(0), F(1, 5), F(1, 2), F(4, 5))


def exact_deficit_search():
    count = 0
    for n, edges in SMALL_GRAPH:
        for coupling in COUPLING:
            zero = covariance(n, edges, coupling, [F(0)] * n)
            for field in product(FIELD, repeat=n):
                tilted = covariance(n, edges, coupling, field)
                deficit = [[zero[i][j] - tilted[i][j] for j in range(n)]
                           for i in range(n)]
                count += 1
                if not is_psd_exact(deficit):
                    return {"count": count, "counterexample_found": True,
                            "n": n, "edges": edges,
                            "coupling": str(coupling),
                            "field": list(map(str, field)),
                            "matrix": [[str(v) for v in row]
                                       for row in deficit]}
    return {"count": count, "counterexample_found": False}


def exact_cubic_search():
    count = 0
    for n, edges in SMALL_GRAPH[1:]:
        for coupling in COUPLING:
            for field in product(FIELD, repeat=n):
                for k, matrix in enumerate(
                        minus_third_matrix(n, edges, coupling, field)):
                    count += 1
                    if not is_psd_exact(matrix):
                        return {"count": count, "counterexample_found": True,
                                "n": n, "edges": edges,
                                "coupling": str(coupling),
                                "field": list(map(str, field)), "k": k,
                                "matrix": [[str(v) for v in row]
                                           for row in matrix]}
    return {"count": count, "counterexample_found": False}


def floating_search():
    import numpy as np

    rng = Random(33806)
    count = 0
    eigenvalue_calls = 0
    graphs = [
        (5, [(0, 1), (0, 2), (0, 3), (0, 4)]),
        (5, list(combinations(range(5), 2))),
        (6, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0), (0, 3)]),
        (8, [(i, j) for i in range(8) for j in range(i)
             if (i ^ j) in (1, 2, 4)]),
    ]
    coupling_values = (.02, .1, .25, .5, .75, .9, .99)
    field_values = (0, .01, .1, .4, .7, .9, .99)
    for n, edges in graphs:
        spins = np.array(list(product((-1, 1), repeat=n)), dtype=float)
        for trial in range(500):
            coupling = [rng.choice(coupling_values) for _ in edges]
            field = np.array([rng.choice(field_values) for _ in range(n)])
            weight = np.ones(len(spins))
            for (i, j), value in zip(edges, coupling):
                weight *= 1 + value * spins[:, i] * spins[:, j]
            zero_weight = weight / weight.sum()
            zero = spins.T @ (zero_weight[:, None] * spins)
            weight *= np.prod(1 + field * spins, axis=1)
            weight /= weight.sum()
            mean = weight @ spins
            centered = spins - mean
            covariance_h = centered.T @ (weight[:, None] * centered)
            deficit = zero - covariance_h
            count += 1
            values, vectors = np.linalg.eigh(deficit)
            eigenvalue_calls += 1
            if values[0] < -1e-9:
                return {"type": "H", "count": count,
                        "counterexample_candidate_found": True,
                        "n": n, "edges": edges, "coupling": coupling,
                        "field": field.tolist(), "eigenvalues": values.tolist(),
                        "vector": vectors[:, 0].tolist()}
            for k in range(n):
                matrix = -centered.T @ (
                    (weight * centered[:, k])[:, None] * centered)
                values, vectors = np.linalg.eigh(matrix)
                eigenvalue_calls += 1
                if values[0] < -1e-9:
                    return {"type": "minus_kappa3", "count": count,
                            "counterexample_candidate_found": True,
                            "n": n, "edges": edges, "coupling": coupling,
                            "field": field.tolist(), "k": k,
                            "eigenvalues": values.tolist(),
                            "vector": vectors[:, 0].tolist()}
    return {"configuration_count": count,
            "eigenvalue_calls": eigenvalue_calls,
            "counterexample_candidate_found": False,
            "threshold": -1e-9, "seed": 33806}


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "all"
    if mode not in ("exact", "float", "all"):
        raise SystemExit("mode must be exact, float, or all")
    result = {}
    if mode in ("exact", "all"):
        result["exact_deficit"] = exact_deficit_search()
        result["exact_cubic"] = exact_cubic_search()
    if mode in ("float", "all"):
        result["floating"] = floating_search()
    print(json.dumps(result, indent=2))
