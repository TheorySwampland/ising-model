"""Ten prescribed genuine zero-field ferro models; exact rational arithmetic.

This is a finite research calculation, not a random search or a proof for
unlisted parameters. q_e=exp(2 J_e) is integral and >=1; multiplying all
Boltzmann weights by exp(sum J_e) leaves weight prod(q_e if spins agree).
The two target spins 0,1 have no edge. Their four common neighbors are 2..5.
They have opposing dominant neighbors 5 and 2, chosen to make the cubic
Walsh coefficient sign mechanism nontrivial. We test each of the three
internal-edge symmetry types at q=2,4,16, plus the exact K_2,4 baseline.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json


def inverse(a):
    n = len(a)
    b = [[F(x) for x in row] + [F(i == j) for j in range(n)]
         for i, row in enumerate(a)]
    for j in range(n):
        k = next(k for k in range(j, n) if b[k][j])
        b[j], b[k] = b[k], b[j]
        pivot = b[j][j]
        b[j] = [x / pivot for x in b[j]]
        for i in range(n):
            if i != j:
                fac = b[i][j]
                b[i] = [x - fac * y for x, y in zip(b[i], b[j])]
    return [row[n:] for row in b]


def exact_model(extra):
    edges = [(0, 2, 2), (0, 3, 2), (0, 4, 2), (0, 5, 16),
             (1, 2, 16), (1, 3, 2), (1, 4, 2), (1, 5, 2)] + extra
    z = 0
    m = [[0] * 6 for _ in range(6)]
    for spins in product((-1, 1), repeat=6):
        weight = 1
        for i, j, q in edges:
            if spins[i] == spins[j]:
                weight *= q
        z += weight
        for i in range(6):
            for j in range(6):
                m[i][j] += weight * spins[i] * spins[j]
    precision = [[z * v for v in row] for row in inverse(m)]
    # Verify the full inverse as exact fractions, not merely an entry sign.
    for i in range(6):
        for j in range(6):
            assert sum(F(m[i][k], z) * precision[k][j] for k in range(6)) == (i == j)
    return {"edges_exp_2J": edges, "configurations": 64,
            "scaled_partition": z, "correlation_numerators": m,
            "precision": [[str(v) for v in row] for row in precision],
            "target_precision_01": str(precision[0][1]),
            "positive_offdiagonals": [[i, j, str(precision[i][j])]
                for i in range(6) for j in range(i + 1, 6) if precision[i][j] > 0]}


fixtures = [("baseline", [])]
for name, edge in [("dominant_endpoints", (2, 5)),
                   ("weak_middle", (3, 4)),
                   ("mixed", (2, 3))]:
    for q in (2, 4, 16):
        fixtures.append((name + "_q" + str(q), [(*edge, q)]))
report = {"models": [{"name": name, **exact_model(edges)} for name, edges in fixtures],
          "model_count": len(fixtures), "configuration_count": 64 * len(fixtures),
          "arithmetic": "untruncated exact integer Boltzmann weights and Fraction inverses",
          "scope": "only the ten predeclared models; no random scan; no floating arithmetic"}
Path(__file__).with_name("prescribed-six-spin-results.json").write_text(
    json.dumps(report, indent=2) + "\n")
for m in report["models"]:
    print(m["name"], "P01=" + m["target_precision_01"],
          "positive_offdiagonals=" + str(m["positive_offdiagonals"]))
