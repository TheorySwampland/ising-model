"""One deterministic discovery check of a new two-terminal variance sign.

Run with uv run --no-project python. Floating discovery is not a proof.
Any discovered violation is recomputed exactly with rational Ising weights.
No previous checker is rerun. Output is JSON and retains the experiment.
"""
from fractions import Fraction as Q
from itertools import product
import json
import random


def variance(n, edges, source, b, exact=False):
    zero = Q(0) if exact else 0.0
    z = m = second = zero
    for interior in product((-1, 1), repeat=n):
        spins = (1, b) + interior
        mass = Q(1) if exact else 1.0
        for i, j, t in edges:
            mass *= 1 + (t if exact else float(t)) * spins[i] * spins[j]
        y = sum(w * s for w, s in zip(source, interior))
        z += mass
        m += mass * y
        second += mass * y * y
    return second / z - (m / z) ** 2


def main():
    seed = 1336
    rng = random.Random(seed)
    parameters = [Q(1, 20), Q(1, 5), Q(1, 2), Q(4, 5), Q(19, 20)]
    count = 0
    closest = None
    witness = None
    for n in range(2, 7):
        for trial in range(200):
            edges = []
            for i in range(n + 2):
                for j in range(i + 1, n + 2):
                    if (i, j) == (0, 1):
                        continue
                    if rng.random() < 0.55:
                        edges.append((i, j, rng.choice(parameters)))
            source = [rng.randrange(0, 6) for _ in range(n)]
            if not any(source):
                source[0] = 1
            count += 1
            plus = variance(n, edges, source, 1)
            mixed = variance(n, edges, source, -1)
            difference = plus - mixed
            if closest is None or difference > closest:
                closest = difference
            if difference > 1e-8:
                qp = variance(n, edges, source, 1, exact=True)
                qm = variance(n, edges, source, -1, exact=True)
                if qp > qm:
                    witness = {"n_interior": n, "trial": trial,
                               "edges_tanh_J": [[i, j, str(t)] for i, j, t in edges],
                               "source": source, "variance_pp": str(qp),
                               "variance_pm": str(qm), "difference": str(qp - qm)}
                    break
        if witness is not None:
            break
    print(json.dumps({"purpose": "test only Var(Y|++) <= Var(Y|+-) before any adoption",
                      "seed": seed, "planned_graphs": 1000, "checked_graphs": count,
                      "max_floating_difference": closest, "exact_witness": witness,
                      "scope": "finite free zero-field ferromagnets; no 3D critical claim"},
                     indent=2))


if __name__ == "__main__":
    main()
