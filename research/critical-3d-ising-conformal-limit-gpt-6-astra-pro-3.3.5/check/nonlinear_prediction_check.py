"""Exact finite checks for nonlinear prediction contraction and two scope failures.

Run: uv run --offline python /workspace/scratch/1b6c58997101/batch12-nonlinear-check.py
All arithmetic is Fraction; this is a finite check, not a proof of a scale limit.
"""
from fractions import Fraction as F
from itertools import product, combinations
from pathlib import Path
import hashlib
import json


def law(n, edges, t=F(1, 3), fields=None):
    fields = fields or [F(0)] * n
    out = {}
    for sigma in product((-1, 1), repeat=n):
        weight = F(1)
        for i, j in edges:
            weight *= 1 + t * sigma[i] * sigma[j]
        for i, h in enumerate(fields):
            weight *= 1 + h * sigma[i]
        out[sigma] = weight
    total = sum(out.values(), F(0))
    return {s: p / total for s, p in out.items()}


def project(mu, observable, key):
    mass, weighted = {}, {}
    for s, p in mu.items():
        k = key(s)
        mass[k] = mass.get(k, F(0)) + p
        weighted[k] = weighted.get(k, F(0)) + p * observable[s]
    mean = {k: weighted[k] / p for k, p in mass.items()}
    return {s: mean[key(s)] for s in mu}, mass, mean


def variance(mu, values):
    mean = sum((p * values[s] for s, p in mu.items()), F(0))
    return sum((p * (values[s] - mean) ** 2 for s, p in mu.items()), F(0))


def energy(mu, values, indices):
    projection, _, _ = project(mu, values, lambda s: tuple(s[i] for i in indices))
    return variance(mu, projection)


def fraction(x):
    return str(x.numerator) if x.denominator == 1 else f"{x.numerator}/{x.denominator}"


def contraction_check():
    n = 4
    possible_edges = list(combinations(range(n), 2))
    subsets = [tuple(i for i in range(n) if bits >> i & 1) for bits in range(1 << n)]
    nested = [(a, b) for a in range(1 << n) for b in range(1 << n) if a & b == a]
    field_patterns = ([F(0)] * n, [F(1, 5), F(-1, 4), F(1, 7), F(-1, 6)])
    weights = ([1, 1, 1, 1], [1, 2, 0, 3])
    count, strict, equality = 0, 0, 0
    for edge_bits in range(1 << len(possible_edges)):
        edges = [e for i, e in enumerate(possible_edges) if edge_bits >> i & 1]
        for fields in field_patterns:
            mu = law(n, edges, fields=fields)
            for v in weights:
                x = {s: F(sum(v[i] * s[i] for i in range(n))) for s in mu}
                x_energy = [energy(mu, x, indices) for indices in subsets]
                test_values = (
                    {s: abs(value) for s, value in x.items()},
                    {s: max(F(-3), min(F(2), value)) for s, value in x.items()},
                    {s: max(F(0), min(F(1), value + 1)) for s, value in x.items()},
                )
                for target in test_values:
                    target_energy = [energy(mu, target, indices) for indices in subsets]
                    for a, b in nested:
                        rhs = x_energy[b] - x_energy[a]
                        lhs = target_energy[b] - target_energy[a]
                        assert F(0) <= lhs <= rhs, (edges, fields, v, a, b, lhs, rhs)
                        count += 1
                        strict += lhs < rhs
                        equality += lhs == rhs
    return {
        "graphs": 1 << len(possible_edges),
        "vertices_per_graph": n,
        "field_patterns": [[fraction(h) for h in fs] for fs in field_patterns],
        "positive_weight_vectors": weights,
        "one_lipschitz_targets": ["abs", "clip[-3,2]", "clip[0,1](x+1)"],
        "nested_observation_pairs_per_case": len(nested),
        "inequalities": count,
        "strict": strict,
        "equal": equality,
    }


def signed_source_failure():
    mu = law(4, [(0, 1), (1, 2), (2, 3), (3, 0)])
    x = {s: F(s[0] - s[2]) for s in mu}
    nonlinear = {s: abs(value) for s, value in x.items()}
    e_x = energy(mu, x, (1, 3))
    e_f = energy(mu, nonlinear, (1, 3))
    assert e_x == 0
    assert e_f == F(1296, 42025)
    return {
        "graph": "four-cycle, common tanh(J)=1/3",
        "target": "sigma_0 - sigma_2",
        "observed": [1, 3],
        "nonlinear_target": "abs(target)",
        "linear_posterior_variance": fraction(e_x),
        "nonlinear_posterior_variance": fraction(e_f),
    }


def scalar_score_failure():
    edges = [(0, 1), (0, 2), (0, 3), (1, 4), (1, 5)]
    coordinates = [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1), (1, -1, 0), (1, 0, -1)]
    induced = [(i, j) for i, j in combinations(range(6), 2)
               if sum(abs(coordinates[i][k] - coordinates[j][k]) for k in range(3)) == 1]
    assert sorted(induced) == sorted(edges)
    mu = law(6, edges)
    x = {s: F(s[0] + s[1]) for s in mu}
    f = {s: abs(value) for s, value in x.items()}
    observations = (2, 3, 4, 5)
    key = lambda s: tuple(s[i] for i in observations)
    mx, boundary_mass, boundary_x = project(mu, x, key)
    mf, _, boundary_f = project(mu, f, key)
    mx_score, score_mass, _ = project(mu, x, lambda s: mx[s])
    mf_score, _, _ = project(mu, f, lambda s: mx[s])
    linear_loss = sum((p * (mx[s] - mx_score[s]) ** 2 for s, p in mu.items()), F(0))
    nonlinear_loss = sum((p * (mf[s] - mf_score[s]) ** 2 for s, p in mu.items()), F(0))
    assert linear_loss == 0
    assert nonlinear_loss > 0
    zero_fiber = [{"pins": list(a), "probability": fraction(boundary_mass[a]),
                   "linear_posterior": fraction(boundary_x[a]),
                   "nonlinear_posterior": fraction(boundary_f[a])}
                  for a in boundary_mass if boundary_x[a] == 0]
    assert len(set(row["nonlinear_posterior"] for row in zero_fiber)) >= 2
    return {
        "graph": "connected six-vertex induced nearest-neighbor subtree of Z^3",
        "common_tanh_J": "1/3",
        "vertices": coordinates,
        "edges": edges,
        "positive_target": "sigma_0 + sigma_1",
        "observed": list(observations),
        "coarsening": "exact full-record linear posterior mean",
        "linear_loss": fraction(linear_loss),
        "nonlinear_loss_for_abs": fraction(nonlinear_loss),
        "zero_score_mass": fraction(score_mass[F(0)]),
        "zero_score_fiber": zero_fiber,
        "boundary_linear_energy": fraction(variance(mu, mx)),
        "boundary_nonlinear_energy": fraction(variance(mu, mf)),
        "score_nonlinear_energy": fraction(variance(mu, mf_score)),
    }


def main():
    report = {
        "status": "pass",
        "arithmetic": "fractions.Fraction only",
        "scope": "finite contraction and exact finite obstructions only; no actual critical amplitude lower bound",
        "contraction": contraction_check(),
        "signed_source_failure": signed_source_failure(),
        "scalar_score_failure": scalar_score_failure(),
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    output = Path(__file__).with_suffix(".json")
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"status": report["status"], "contraction": report["contraction"],
                      "signed_source_failure": report["signed_source_failure"],
                      "scalar_score_failure": report["scalar_score_failure"]}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
