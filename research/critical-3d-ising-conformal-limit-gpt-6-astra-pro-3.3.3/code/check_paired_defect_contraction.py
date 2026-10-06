"""Exact collision-inclusive audit of the paired fourth-defect contraction.

The current enumerator sums the zero, positive-even, and odd counts exactly,
without a current-count cutoff. All probabilities and matrix pivots are rational.
Run from this unit with: uv run code/check_paired_defect_contraction.py
"""

from functools import lru_cache
from fractions import Fraction as Q
from itertools import combinations
import json

from check_current_path_transport import VERTICES, cluster_law, spin_correlation


@lru_cache(maxsize=None)
def corr(labels, keep=VERTICES):
    parity = set()
    for label in labels:
        parity.symmetric_difference_update((label,))
    if not parity <= set(keep):
        return Q(0)
    return spin_correlation(parity, keep)


def psd(matrix):
    a = [row[:] for row in matrix]
    rank = 0
    for k in range(len(a)):
        pivot = a[k][k]
        assert pivot >= 0
        if not pivot:
            assert all(a[k][j] == 0 for j in range(k + 1, len(a)))
            continue
        rank += 1
        for i in range(k + 1, len(a)):
            for j in range(i, len(a)):
                a[i][j] -= a[i][k] * a[k][j] / pivot
                a[j][i] = a[i][j]
    return rank


def subtract(a, b):
    return [[x - y for x, y in zip(ar, br)] for ar, br in zip(a, b)]


def main():
    g = [[corr((u, v)) for v in VERTICES] for u in VERTICES]
    assert psd(g) == len(VERTICES)
    records = []
    collision_count = off_diagonal_count = 0
    for s, t in combinations(VERTICES, 2):
        q = g[s][t]
        law = cluster_law((), (s, t), s)
        assert sum(law.values()) == 1
        d = [[-(corr((u, v, s, t)) - g[u][v] * q
                - g[u][s] * g[v][t] - g[u][t] * g[v][s]) / (2 * q)
              for v in VERTICES] for u in VERTICES]
        k = [[sum(mass * corr((u, v), tuple(x for x in VERTICES if x not in component))
                  for component, mass in law.items()
                  if u not in component and v not in component)
              for v in VERTICES] for u in VERTICES]
        assert subtract(g, d) == k
        for u in VERTICES:
            assert d[u][u] == g[u][s] * g[u][t] / q
            assert d[s][u] == g[s][u]
            assert d[t][u] == g[t][u]
            for v in VERTICES:
                if len({u, v, s, t}) < 4:
                    collision_count += 1
                else:
                    off_diagonal_count += 1
        p = [[(g[u][s] * g[v][s] + g[u][t] * g[v][t]
               - q * (g[u][s] * g[v][t] + g[u][t] * g[v][s])) / (1 - q * q)
              for v in VERTICES] for u in VERTICES]
        remainder = subtract(d, p)
        for u in VERTICES:
            a, b = g[u][s], g[u][t]
            assert remainder[u][u] == (a - q * b) * (b - q * a) / (q * (1 - q * q))
        records.append({"sources": [s, t], "rank_D": psd(d), "rank_K": psd(k),
                        "rank_source_projection": psd(p), "rank_remainder": psd(remainder)})
        assert psd(p) == 2
        psd(subtract(g, p))
    # A deterministic deletion is not ordered in the same Loewner sense.
    q = Q(1, 2)
    individual_deletion_difference = [[Q(0), q], [q, Q(1)]]
    determinant = (individual_deletion_difference[0][0] * individual_deletion_difference[1][1]
                   - individual_deletion_difference[0][1] ** 2)
    assert determinant == -Q(1, 4)
    # Exact added constraint for the peer's formal tensor family, not an Ising moment claim.
    formal = []
    for m in range(2, 51):
        n, g0 = m * m, Q(1, m)
        t0 = (2 * (n - 2) * g0 ** 3 / (1 + g0) - g0 ** 2) / (n - 3)
        transverse = 1 - 2 * g0 + t0 / g0
        constant = 1 - g0 + (n - 3) * (g0 - t0 / g0)
        assert constant == (1 - g0) * (1 + (n - 1) * g0) / (1 + g0)
        assert transverse > 0 and constant > 0
        formal.append(m)
    print(json.dumps({"all_checks_exact": True, "source_pairs": len(records),
                      "collision_matrix_entries": collision_count,
                      "distinct_matrix_entries": off_diagonal_count,
                      "individual_deletion_determinant": str(determinant),
                      "formal_family_checked_m": [min(formal), max(formal)],
                      "matrices": records}, indent=2))


if __name__ == "__main__":
    main()
