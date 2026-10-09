"""A new exact test of the one-overlap six-source coefficient and a stronger
positive-pin five-term reduction. This does not rerun the batch-08 eight-site,
disjoint-port probe. All coefficient comparisons use integers.
"""
from itertools import combinations
from random import Random
from pathlib import Path
import json

SEED, TRIAL_COUNT, SPIN_COUNT = 3399006, 1600, 7
SOURCE, EDGE = 63, 65  # source {0,...,5}, prospective edge {0,6}
PAIRS = list(combinations(range(SPIN_COUNT), 2))
PAIR_MASK = [(1 << i) | (1 << j) for i, j in combinations(range(6), 2)]
STAR_MASK = [1 | (1 << i) for i in range(1, 6)]
STATE_COUNT = 1 << SPIN_COUNT
SIGN = [[1 - 2 * (((s >> i) ^ (s >> j)) & 1) for s in range(STATE_COUNT)]
        for i, j in PAIRS]
RNG = Random(SEED)

def evaluate(bond):
    weight = [1] * STATE_COUNT
    for p, a, b in bond:
        sign = SIGN[p]
        weight = [w * (b + a * sign[s]) for s, w in enumerate(weight)]
    m = weight[:]
    width = 1
    while width < STATE_COUNT:
        for start in range(0, STATE_COUNT, 2 * width):
            for k in range(start, start + width):
                x, y = m[k], m[k + width]
                m[k], m[k + width] = x + y, x - y
        width *= 2
    z, e = m[0], m[EDGE]
    lhs = (m[SOURCE ^ EDGE] * z - m[SOURCE] * e) * z
    def rhs(mask):
        return sum((m[p ^ EDGE] * z - m[p] * e) * m[SOURCE ^ p]
                   for p in mask)
    return rhs(PAIR_MASK) - lhs, rhs(STAR_MASK) - lhs, z, m

record = {"seed": SEED, "trial_count": TRIAL_COUNT, "spin_count": SPIN_COUNT,
          "source": list(range(6)), "edge": [0, 6], "edge_coefficient": 0,
          "candidate": "full EF13 and stronger five terms containing endpoint 0",
          "full_counterexample": None, "strong_counterexample": None}
completed = 0
for trial in range(TRIAL_COUNT):
    density = RNG.choice([0.2, 0.35, 0.5, 0.7, 1.0])
    palette = RNG.choice([[1, 5, 20, 50, 80, 95, 99],
                          [1, 1, 75, 95, 99], [5, 10, 15, 20, 25, 30]])
    bond = [(p, RNG.choice(palette), 100)
            for p, pair in enumerate(PAIRS)
            if pair != (0, 6) and RNG.random() < density]
    full, strong, z, m = evaluate(bond)
    def witness(gap):
        return {"trial": trial, "bond": [[*PAIRS[p], a, b] for p, a, b in bond],
                "gap_numerator_over_z_cubed": str(gap), "z": str(z),
                "moment": list(map(str, m))}
    if full < 0:
        record["full_counterexample"] = witness(full)
        completed = trial + 1
        break
    if strong < 0 and record["strong_counterexample"] is None:
        record["strong_counterexample"] = witness(strong)
    completed = trial + 1
record["completed_trials"] = completed
record["status"] = ("full_counterexample" if record["full_counterexample"] else
                    "stronger_reduction_refuted" if record["strong_counterexample"] else
                    "neither_counterexample_found_in_finite_search")
output = Path(__file__).resolve().parents[1] / "output/six-source-response-probe.json"
output.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({k: v for k, v in record.items()
                  if k not in ("full_counterexample", "strong_counterexample")}))
for label in ("full_counterexample", "strong_counterexample"):
    w = record[label]
    if w:
        print(json.dumps({label: {k: v for k, v in w.items() if k != "moment"}}))
