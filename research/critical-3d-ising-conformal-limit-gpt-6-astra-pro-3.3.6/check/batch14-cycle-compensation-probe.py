"""One discovery run for the new source-weighted cycle compensation candidate.

No floating result is a proof or an exact witness. Run with uv run --no-project.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np


def main() -> None:
    rng = np.random.default_rng(1436)
    worst = None
    largest_ratio = -float("inf")
    tested = 0
    by_size = []
    for n in range(3, 13):
        labels = np.arange(2**n, dtype=np.uint64)
        spins = 1.0 - 2.0 * ((labels[:, None] >> np.arange(n, dtype=np.uint64)) & 1)
        edge_products = spins * np.roll(spins, -1, axis=1)
        local_max = -float("inf")
        for trial in range(80):
            if trial < 20:
                t = np.full(n, [0.05, 0.2, 0.5, 0.8, 0.95][trial % 5])
            else:
                t = rng.choice([0.02, 0.05, 0.2, 0.5, 0.8, 0.95, 0.99], n)
            if trial % 4 == 0:
                w = np.ones(n)
            elif trial % 4 == 1:
                w = rng.integers(0, 6, n).astype(float)
            elif trial % 4 == 2:
                w = np.exp(rng.uniform(-5, 1, n))
            else:
                w = np.zeros(n)
                w[rng.choice(n, 2, replace=False)] = rng.uniform(0.1, 2, 2)
            if not np.any(w):
                w[0] = 1.0
            w /= w.sum()
            mass = np.prod(1 + edge_products * t, axis=1)
            mass /= mass.sum()
            g = (spins.T * mass) @ spins
            f = g @ w
            p = f * f
            energy = float(p @ np.linalg.solve(g * g, p))
            x = spins @ w
            second = float(mass @ (x * x))
            fourth = float(mass @ (x**4))
            deficit = (3 * second**2 - fourth) / 2
            diagonal = float(w @ (f**3))
            contrast = energy - diagonal
            ratio = (energy - deficit) / contrast if contrast > 1e-12 * energy else None
            tested += 1
            if ratio is not None:
                local_max = max(local_max, ratio)
                if ratio > largest_ratio:
                    largest_ratio = ratio
                    worst = {"n": n, "trial": trial, "t": t.tolist(), "w": w.tolist(), "energy": energy, "deficit": deficit, "diagonal": diagonal, "contrast": contrast, "ratio": ratio, "candidate_residual": 2 * deficit - energy - diagonal}
        by_size.append({"n": n, "tested": 80, "largest_ratio": local_max})
    result = {"purpose": "new candidate E-K <= (E-sum_i w_i F_i^3)/2 on one physical cycle", "seed": 1436, "tested": tested, "largest_ratio": largest_ratio, "worst": worst, "by_size": by_size, "status": "floating discovery only; not proof, exact certificate, or critical-lattice evidence"}
    out = Path(__file__).with_suffix(".json")
    out.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
