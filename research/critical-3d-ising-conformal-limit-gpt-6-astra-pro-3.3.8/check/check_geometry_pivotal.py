#!/usr/bin/env python3
"""Exact mixed-boundary geometry/coin/spin decomposition, batch04.

p=1/2, tanh(beta)=1/3. Enumerate joint ES states, then condition in
two different orders. This is a finite algebra test, not critical numerics.
Run with `uv run python check/check_geometry_pivotal.py` from the unit.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product
import hashlib
import json
from pathlib import Path

counts = defaultdict(int)


def check(label, condition):
    counts[label] += 1
    assert condition, label


def zeros(d):
    return [[F(0) for _ in range(d)] for _ in range(d)]


def determinant(a):
    a = [row[:] for row in a]
    result = F(1)
    for i in range(len(a)):
        pivot = next((j for j in range(i, len(a)) if a[j][i]), None)
        if pivot is None:
            return F(0)
        if pivot != i:
            a[i], a[pivot] = a[pivot], a[i]
            result = -result
        value = a[i][i]
        result *= value
        for j in range(i + 1, len(a)):
            ratio = a[j][i] / value
            for k in range(i + 1, len(a)):
                a[j][k] -= ratio * a[i][k]
    return result


def psd(label, a):
    for n in range(1, len(a) + 1):
        for subset in combinations(range(len(a)), n):
            check(label, determinant([[a[i][j] for j in subset] for i in subset]) >= 0)


def graph_record(name, n, edges, boundary):
    cell = tuple(v for v in range(n) if v not in boundary)
    d = len(cell)
    rows = []
    by_sigma = defaultdict(list)
    by_tau = defaultdict(list)
    for bits in product((0, 1), repeat=len(edges)):
        parent = list(range(n))

        def find(v):
            while parent[v] != v:
                v = parent[v]
            return v

        for bit, (u, v) in zip(bits, edges):
            if bit:
                parent[find(u)] = find(v)
        groups = defaultdict(set)
        for v in range(n):
            groups[find(v)].add(v)
        clusters = list(groups.values())
        k = [[int(any(x in c and y in c and not c.intersection(boundary)
                       for c in clusters)) for y in cell] for x in cell]
        for colors in product((-1, 1), repeat=len(clusters)):
            sigma = [0] * n
            b = [0] * d
            for c, color in zip(clusters, colors):
                for v in c:
                    sigma[v] = color
                if c.intersection(boundary):
                    for i, v in enumerate(cell):
                        if v in c:
                            b[i] = color
            sigma = tuple(sigma)
            row = {"sigma": sigma, "b": b, "k": k, "bits": bits}
            rows.append(row)
            by_sigma[sigma].append(row)
            by_tau[tuple(sigma[v] for v in boundary)].append(row)

    beta = {}
    coin_cov = {}
    first_chaos = {}
    mean_pivotal = {}
    for sigma, sr in by_sigma.items():
        z = len(sr)
        check("ES_spin_marginal", z == 2 ** sum(sigma[u] == sigma[v] for u, v in edges))
        beta[sigma] = [F(sum(row["b"][i] for row in sr), z) for i in range(d)]
        coin_cov[sigma] = [[F(sum(row["b"][i] * row["b"][j] for row in sr), z)
                            - beta[sigma][i] * beta[sigma][j]
                            for j in range(d)] for i in range(d)]
        first_chaos[sigma] = zeros(d)
        mean_pivotal[sigma] = []
        for e, (u, v) in enumerate(edges):
            if sigma[u] != sigma[v]:
                mean_pivotal[sigma].append(F(0))
                continue
            # Standardized Bernoulli(p=1/2) coordinate is 2*omega_e-1.
            coefficient = [F(sum(row["b"][i] * (2 * row["bits"][e] - 1)
                                 for row in sr), z) for i in range(d)]
            pivotal = 2 * sigma[u] * sum(coefficient)
            check("positive_pivotal_mass", pivotal >= 0)
            mean_pivotal[sigma].append(pivotal)
            for i in range(d):
                for j in range(d):
                    first_chaos[sigma][i][j] += coefficient[i] * coefficient[j]
        for i in range(d):
            for j in range(d):
                check("coin_cov_entrywise", coin_cov[sigma][i][j] >= 0)
                if sigma[cell[i]] != sigma[cell[j]]:
                    check("opposite_spin_independence", coin_cov[sigma][i][j] == 0)

    # Check monotonicity even across a change of a boundary spin.
    for sigma in by_sigma:
        for v in range(n):
            if sigma[v] != -1:
                continue
            changed = list(sigma)
            changed[v] = 1
            changed = tuple(changed)
            for i in range(d):
                check("beta_spin_monotonicity", beta[sigma][i] <= beta[changed][i])

    reports = []
    for tau, tr in by_tau.items():
        z = len(tr)
        sigmas = {row["sigma"] for row in tr}
        mean_spin = [F(sum(row["sigma"][v] for row in tr), z) for v in cell]
        q = zeros(d)
        k = zeros(d)
        b = zeros(d)
        h = zeros(d)
        first = zeros(d)
        for i in range(d):
            check("tower_beta_mean", sum(F(len(by_sigma[s]), z) * beta[s][i]
                                          for s in sigmas) == mean_spin[i])
            for j in range(d):
                q[i][j] = F(sum(row["sigma"][cell[i]] * row["sigma"][cell[j]]
                                for row in tr), z) - mean_spin[i] * mean_spin[j]
                k[i][j] = F(sum(row["k"][i][j] for row in tr), z)
                b[i][j] = sum(F(len(by_sigma[s]), z) * coin_cov[s][i][j] for s in sigmas)
                h[i][j] = (sum(F(len(by_sigma[s]), z) * beta[s][i] * beta[s][j]
                               for s in sigmas) - mean_spin[i] * mean_spin[j])
                first[i][j] = sum(F(len(by_sigma[s]), z) * first_chaos[s][i][j]
                                  for s in sigmas)
                check("Q_equals_K_B_H", q[i][j] == k[i][j] + b[i][j] + h[i][j])
                check("three_entrywise_positive_kernels", min(k[i][j], b[i][j], h[i][j]) >= 0)
        remainder = [[b[i][j] - first[i][j] for j in range(d)] for i in range(d)]
        for label, matrix in (("K_PSD", k), ("B_PSD", b), ("H_PSD", h),
                              ("first_chaos_PSD", first), ("coin_projection_remainder_PSD", remainder)):
            psd(label, matrix)
        geom = sum(map(sum, b)) + sum(map(sum, h))
        boundary_bound = F(0)
        boundary_identities = []
        for e, (u0, v0) in enumerate(edges):
            if (u0 in cell) == (v0 in cell):
                continue
            u, v = (u0, v0) if u0 in cell else (v0, u0)
            index = cell.index(u)
            arow = sum(k[index])
            pi = sum(F(len(by_sigma[s]), z) for s in sigmas if s[u] == s[v])
            average_i = sum(F(len(by_sigma[s]), z) * mean_pivotal[s][e] for s in sigmas)
            average_i2 = sum(F(len(by_sigma[s]), z) * mean_pivotal[s][e] ** 2 for s in sigmas)
            # 2(1-p)=1 here, so CL14 is average_i == arow.
            check("boundary_response_factor", average_i == arow)
            check("weighted_Cauchy_Schwarz", average_i2 * pi >= average_i ** 2)
            boundary_bound += F(1, 4) * arow ** 2 / pi
            boundary_identities.append({"edge": [u, v], "A_row": str(arow),
                                        "agreement_probability": str(pi),
                                        "mean_pivotal_mass": str(average_i)})
        check("geometry_boundary_trace_lower_bound", geom >= boundary_bound)
        check("bond_first_chaos_lower_bound", sum(map(sum, b)) >= sum(map(sum, first)))
        check("positive_geometry_mass", geom > 0)
        reports.append({"boundary": list(tau), "geometry_mass": str(geom),
                        "coin_mass": str(sum(map(sum, b))), "spin_response_mass": str(sum(map(sum, h))),
                        "first_chaos_mass": str(sum(map(sum, first))),
                        "boundary_trace_lower_bound": str(boundary_bound),
                        "boundary_identities": boundary_identities})
    return {"graph": name, "spins": n, "joint_ES_states": len(rows),
            "conditional_boundary_patterns": len(by_tau), "records": reports}


graphs = [graph_record("six-site path", 6, [(i, i + 1) for i in range(5)], (0, 5)),
          graph_record("two-by-three ladder", 6,
                       [(0, 1), (1, 2), (3, 4), (4, 5), (0, 3), (1, 4), (2, 5)], (0, 5))]
result = {"status": "passed", "coupling": "p=1/2, tanh(beta)=1/3",
          "scope": "Finite mixed-boundary algebra; no critical asymptotic inference",
          "exact_assertions": sum(counts.values()), "assertion_classes": dict(sorted(counts.items())),
          "graphs": graphs,
          "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
target = Path(__file__).with_name("geometry-pivotal-result.json")
target.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({k: v for k, v in result.items() if k != "graphs"}, indent=2))
