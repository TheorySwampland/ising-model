"""Narrow counterexample scout on small finite zero-field ferromagnets.

Numerical candidates are never evidence by themselves: the first candidate is
recomputed with Fraction arithmetic, including G inverse, before reporting.
No cube is included. Integer vertex labels in cumulants remain occurrences.
"""
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, product
import json
import random
import numpy as np


def moments(n, edges, exact=False):
    spins = [(1,) + s for s in product((-1, 1), repeat=n-1)]
    weights = []
    for sig in spins:
        v = Fraction(1) if exact else 1.0
        for i, j, numerator, denominator in edges:
            t = Fraction(numerator, denominator) if exact else numerator / denominator
            v *= 1 + t * sig[i] * sig[j]
        weights.append(v)
    normalizer = sum(weights)
    result = {}
    for mask in range(1 << n):
        if mask.bit_count() % 2:
            result[mask] = Fraction(0) if exact else 0.0
            continue
        result[mask] = sum(
            weight * np.prod([sig[i] for i in range(n) if mask & (1 << i)], dtype=int).item()
            for sig, weight in zip(spins, weights)
        ) / normalizer
    return result


def cumulant_function(M):
    def moment(labels):
        mask = 0
        for x in labels:
            mask ^= 1 << x
        return M[mask]

    @lru_cache(None)
    def cumulant(labels):
        if len(labels) % 2:
            return 0
        if len(labels) == 2:
            return moment(labels)
        value = moment(labels)
        other = tuple(range(1, len(labels)))
        for size in range(2, len(labels), 2):
            for selected in combinations(other, size - 1):
                included = (0,) + selected
                complement = tuple(i for i in other if i not in selected)
                block = tuple(labels[i] for i in included)
                remaining = tuple(labels[i] for i in complement)
                value -= cumulant(tuple(sorted(block))) * moment(remaining)
        return value
    return cumulant


def solve_exact(matrix, vector):
    n = len(vector)
    a = [list(row) + [value] for row, value in zip(matrix, vector)]
    for k in range(n):
        pivot = next(i for i in range(k, n) if a[i][k])
        a[k], a[pivot] = a[pivot], a[k]
        divisor = a[k][k]
        a[k] = [v / divisor for v in a[k]]
        for i in range(n):
            if i == k:
                continue
            factor = a[i][k]
            a[i] = [x - factor * y for x, y in zip(a[i], a[k])]
    answer = [row[-1] for row in a]
    assert all(sum(matrix[i][j] * answer[j] for j in range(n)) == vector[i] for i in range(n))
    return answer


def inspect(n, edges, orders):
    M = moments(n, edges)
    G = np.array([[M[(1 << i) ^ (1 << j)] for j in range(n)] for i in range(n)])
    cumulant = cumulant_function(M)
    minimum = 0.0
    for rank in orders:
        sign = (-1) ** (rank // 2 - 1)
        for B in combinations(range(n), rank - 1):
            U = np.array([cumulant(tuple(sorted((x,) + B))) for x in range(n)])
            signed = sign * np.linalg.solve(G, U)
            minimum = min(minimum, float(signed.min()))
            threshold = 1e-8 * max(1.0, float(np.max(np.abs(signed))))
            if signed.min() < -threshold:
                exact_M = moments(n, edges, exact=True)
                exact_G = [[exact_M[(1 << i) ^ (1 << j)] for j in range(n)] for i in range(n)]
                exact_cumulant = cumulant_function(exact_M)
                exact_U = [exact_cumulant(tuple(sorted((x,) + B))) for x in range(n)]
                exact_signed = [sign * x for x in solve_exact(exact_G, exact_U)]
                if any(x < 0 for x in exact_signed):
                    return {"n": n, "edges_tanh": edges, "rank": rank, "B": B,
                            "signed_exact": list(map(str, exact_signed)),
                            "signed_numerical": signed.tolist()}, minimum
    return None, minimum


def main():
    rng = random.Random(3391601)
    choices = [(1, 10), (1, 4), (1, 2), (3, 4), (9, 10)]
    total = 0
    minimum = 0.0
    for n, repetitions in [(5, 80), (6, 50), (7, 25)]:
        for run in range(repetitions):
            density = (0.2, 0.5, 0.8, 1.0)[run % 4]
            # A mandatory cycle prevents disconnected graphs and leaf appendages.
            mandatory = {tuple(sorted((i, (i+1) % n))) for i in range(n)}
            edges = []
            for i, j in combinations(range(n), 2):
                if (i, j) in mandatory or rng.random() < density:
                    a, b = rng.choice(choices)
                    edges.append((i, j, a, b))
            orders = [4, 6] + ([8] if n == 7 else [])
            candidate, this_minimum = inspect(n, edges, orders)
            total += 1
            minimum = min(minimum, this_minimum)
            if candidate is not None:
                print(json.dumps({"status": "EXACT_NEGATIVE", "graphs": total,
                                  "candidate": candidate}, indent=2))
                return
    print(json.dumps({"status": "NO_EXACT_NEGATIVE_FOUND", "graphs": total,
                      "most_negative_float": minimum,
                      "scope": "Finite scouting only; no positivity theorem."}, indent=2))


if __name__ == "__main__":
    main()
