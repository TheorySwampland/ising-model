"""Exact, finite exploratory probe of the six-distinct-source EF13 coefficient.

This is a new coefficient test, not a test of the already proved five-site
pressure theorem. The eight Ising spins have source sites 0,...,5 and edge
ports 6,7. Integer edge weights b+a*sigma_i*sigma_j realize tanh(J)=a/b.
"""
from itertools import combinations
from random import Random
from pathlib import Path
import json
import time

SEED = 3398006
TRIAL_COUNT = 3500
random = Random(SEED)
pair_list = list(combinations(range(8), 2))
source_pairs = [((1 << i) | (1 << j)) for i, j in combinations(range(6), 2)]
source_mask, edge_mask = 63, 192
sign = [[1 - 2 * (((s >> i) ^ (s >> j)) & 1) for s in range(256)]
        for i, j in pair_list]

def evaluate(bonds):
    weight = [1] * 256
    for p, a, b in bonds:
        sp = sign[p]
        weight = [w * (b + a * sp[s]) for s, w in enumerate(weight)]
    # Integer Walsh transform gives every unnormalized spin moment.
    moment = weight[:]
    width = 1
    while width < 256:
        for start in range(0, 256, 2 * width):
            for k in range(start, start + width):
                x, y = moment[k], moment[k + width]
                moment[k], moment[k + width] = x + y, x - y
        width *= 2
    z, e = moment[0], moment[edge_mask]
    lhs_cov_numerator = moment[source_mask ^ edge_mask] * z - moment[source_mask] * e
    rhs = sum((moment[p ^ edge_mask] * z - moment[p] * e)
              * moment[source_mask ^ p] for p in source_pairs)
    lhs = lhs_cov_numerator * z
    return rhs - lhs, lhs, rhs, z, moment

best = None
record = None
started = time.time()
for trial in range(TRIAL_COUNT):
    density = random.choice([0.18, 0.3, 0.5, 0.72, 1.0])
    values = random.choice([
        [1, 5, 20, 50, 80, 95, 99],
        [1, 1, 1, 75, 95, 99],
        [5, 10, 15, 20, 25, 30],
    ])
    bonds = [(p, random.choice(values), 100)
             for p in range(len(pair_list)) if random.random() < density]
    gap, lhs, rhs, z, moment = evaluate(bonds)
    if gap < 0:
        record = {
            "status": "exact_counterexample", "trial": trial, "seed": SEED,
            "bond": [[*pair_list[p], a, b] for p, a, b in bonds],
            "gap_numerator_over_z_cubed": str(gap), "z": str(z),
            "lhs_numerator_over_z_cubed": str(lhs),
            "rhs_numerator_over_z_cubed": str(rhs),
            "moment": list(map(str, moment)),
        }
        break
    if lhs > 0 and (best is None or gap * best[1] < best[0] * lhs):
        best = (gap, lhs, trial)
if record is None:
    record = {
        "status": "no_counterexample_in_finite_search",
        "seed": SEED, "trial_count": TRIAL_COUNT,
        "source": list(range(6)), "edge_ports": [6, 7],
        "exact_integer_arithmetic": True,
        "smallest_relative_gap": None if best is None else {
            "numerator": str(best[0]), "denominator": str(best[1]),
            "trial": best[2],
        },
    }
record["elapsed_seconds"] = time.time() - started
output = Path(__file__).resolve().parents[1] / "output/six-source-coefficient-probe.json"
output.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({k: v for k, v in record.items() if k != "moment"}))
