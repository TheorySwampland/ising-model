"""Author exploratory screen: exact necessary A/delta gate, no logistic claim.

Each fixture is a genuine finite zero-field pair-Ising model, using rational
tanh couplings and normalized original spin weights. For each nonempty I, use
uniform u_i^2 = 1 / max_i sum_j G_ij^2 on I. This safely enforces M <= I.
The screen cannot exclude nonuniform strengths, other graphs, or a later
critical-model counterexample. Its gate A > 9 delta is necessary for a
positive special covariance at theta=1/3, because b <= sqrt(A)/3.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import hashlib
import json


def fixture_graphs():
    for t in [F(1, 10), F(1, 3), F(3, 4)]:
        for name, n, edges in [
            ("path6", 6, [(i, i + 1) for i in range(5)]),
            ("cycle6", 6, [(i, (i + 1) % 6) for i in range(6)]),
            ("star6", 6, [(0, i) for i in range(1, 6)]),
            ("complete6", 6, [(i, j) for i in range(6) for j in range(i + 1, 6)]),
            ("bipartite33", 6, [(i, j) for i in range(3) for j in range(3, 6)]),
        ]:
            yield name + "_t" + str(t), n, [(i, j, t) for i, j in edges]
    yield "dimers4_t1/3", 8, [(2 * i, 2 * i + 1, F(1, 3)) for i in range(4)]
    yield "AR_history_graph", 4, [(0, 1, F(1, 3)), (1, 2, F(1, 3))]


def spin_law(n, edges):
    raw = []
    for sig in product([-1, 1], repeat=n):
        weight = F(1)
        for i, j, t in edges:
            weight *= 1 + t * sig[i] * sig[j]
        assert weight > 0
        raw.append((sig, weight))
    norm = sum(weight for _, weight in raw)
    return [(sig, weight / norm) for sig, weight in raw]


def fstr(x):
    return str(x.numerator) + "/" + str(x.denominator)


def main():
    records = []
    counts = {"graphs": 0, "source_choices": 0, "observation_sets": 0,
              "original_spin_atoms": 0, "gate_passes": 0}
    maximum = (F(0), None)
    for name, n, edges in fixture_graphs():
        law = spin_law(n, edges)
        G = [[sum(p * sig[i] * sig[j] for sig, p in law)
              for j in range(n)] for i in range(n)]
        H = [[g * g for g in row] for row in G]
        sources = [
            ("uniform", [F(1)] * n),
            ("one_site", [F(int(i == 0)) for i in range(n)]),
            ("two_sites", [F(int(i in [0, n - 1])) for i in range(n)]),
            ("alternating_positive", [F(1 if i % 2 == 0 else 1, 1 if i % 2 == 0 else 10)
                                      for i in range(n)]),
        ]
        if name == "AR_history_graph":
            sources += [("AR_zero_center", [F(1), F(0), F(1), F(1)]),
                        ("AR_positive_center", [F(1), F(1, 100), F(1), F(1)])]
        counts["graphs"] += 1
        counts["original_spin_atoms"] += len(law)
        for source_name, w in sources:
            data = [(sig, p, sum(w[i] * sig[i] for i in range(n))) for sig, p in law]
            C = sum(p * X**2 for _, p, X in data)
            fourth = sum(p * X**4 for _, p, X in data)
            delta = (3 * C * C - fourth) / (2 * C * C)
            h = [sum(p * X * sig[i] for sig, p, X in data) for i in range(n)]
            signal = [v * v / C for v in h]
            assert C > 0 and delta > 0
            counts["source_choices"] += 1
            best = (F(0), None, None)
            for mask in range(1, 1 << n):
                I = [i for i in range(n) if mask >> i & 1]
                row_bound = max(sum(H[i][j] for j in I) for i in I)
                u_squared = 1 / row_bound
                A = u_squared * sum(signal[i]**2 for i in I)
                ratio = A / delta
                counts["observation_sets"] += 1
                if ratio > 9:
                    counts["gate_passes"] += 1
                if ratio > best[0]:
                    best = (ratio, I, u_squared)
            record = {"graph": name, "source": source_name,
                      "weights": [fstr(x) for x in w], "C": fstr(C),
                      "delta": fstr(delta), "best_A_over_delta": fstr(best[0]),
                      "best_I": best[1], "uniform_u_squared": fstr(best[2]),
                      "passes_necessary_gate": best[0] > 9}
            records.append(record)
            if best[0] > maximum[0]:
                maximum = (best[0], record)
            if name == "dimers4_t1/3" and source_name == "uniform":
                assert C == F(32, 3) and delta == F(3, 16)
                assert best[0] == F(16, 15)
    out = {"purpose": "Exploratory exact necessary-gate screen, not a theorem",
           "execution": "author invocation 1 of frozen v1; no prior version executed",
           "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
           "counts": counts, "maximum": maximum[1], "records": records,
           "conclusion": "No positive logistic covariance candidate in these tested uniform-strength designs"
                         if counts["gate_passes"] == 0 else "Necessary-gate candidates require actual logistic evaluation",
           "not_tested": ["nonuniform strengths", "other finite models", "critical cubic source family"],
           "logistic_expectations_evaluated": False}
    target = Path(__file__).with_name("finite_gate_screen_v1_result.json")
    target.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps({"counts": counts, "maximum": maximum[1],
                      "result_sha256": hashlib.sha256(target.read_bytes()).hexdigest()}, indent=2))


if __name__ == "__main__":
    main()
