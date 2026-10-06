#!/usr/bin/env python3
"""Exact regression for boundary-window-boundedness-equivalence.md.

Run from the pro unit with:
    uv run --offline python checks/check_boundary_window_boundedness.py

Only --write-results writes a report. This is not a critical-scale simulation,
proof assistant, or the repository-wide consistency checker.
"""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction as F
from itertools import product
import json
from math import isqrt
from pathlib import Path
from typing import Iterable

Edge = tuple[int, int, F]


def spin_law(n: int, edges: tuple[Edge, ...], active: int | None = None,
             plus: bool = False) -> list[tuple[tuple[int, ...], F]]:
    """Finite induced Gibbs law, with an optional all-plus exterior in this graph.

    tanh(K)=p/q contributes integer weight q+p*s_i*s_j. Constants cancel.
    Isolated vertices and zero couplings are retained correctly.
    """
    if active is None:
        active = (1 << n) - 1
    vertices = [i for i in range(n) if active >> i & 1]
    records: list[tuple[tuple[int, ...], int]] = []
    for values in product((-1, 1), repeat=len(vertices)):
        spins = [1] * n
        for i, value in zip(vertices, values):
            spins[i] = value
        weight = 1
        for u, v, t in edges:
            if not (0 <= u < n and 0 <= v < n and u != v and 0 <= t < 1):
                raise ValueError("Invalid finite ferromagnetic graph")
            inside_u, inside_v = bool(active >> u & 1), bool(active >> v & 1)
            if (inside_u and inside_v) or (plus and (inside_u != inside_v)):
                weight *= t.denominator + t.numerator * spins[u] * spins[v]
        records.append((tuple(spins), weight))
    partition = sum(weight for _, weight in records)
    if partition <= 0:
        raise AssertionError("Nonpositive Gibbs partition")
    return [(spins, F(weight, partition)) for spins, weight in records]


def moment(law: list[tuple[tuple[int, ...], F]], indices: Iterable[int]) -> F:
    indices = tuple(indices)
    answer = F(0)
    for spins, prob in law:
        value = 1
        for i in indices:
            value *= spins[i]
        answer += prob * value
    return answer


def run_checks() -> dict:
    counts: Counter[str] = Counter()
    graphs: list[tuple[str, int, tuple[Edge, ...]]] = [
        ("isolated", 3, ()),
        ("path", 5, tuple((i, i + 1, F(i + 1, i + 3)) for i in range(4))),
        ("square", 4, ((0, 1, F(1, 3)), (1, 2, F(1, 2)),
                       (2, 3, F(2, 3)), (3, 0, F(1, 4)))),
        ("star", 5, tuple((0, i, F(i, i + 2)) for i in range(1, 5))),
        ("two_cycles", 6, tuple((u, v, F(1, 2)) for u, v in
             ((0, 1), (1, 2), (2, 0), (2, 3), (3, 4), (4, 5), (5, 2)))),
        ("disconnected_zero_edge", 5, ((0, 1, F(2, 5)), (1, 2, F(0)),
                                      (3, 4, F(3, 5)))),
    ]
    for name, n, edges in graphs:
        law = spin_law(n, edges)
        g = [[moment(law, (i, j)) for j in range(n)] for i in range(n)]
        assert all(g[i][j] >= 0 for i in range(n) for j in range(n)), name
        sources = [tuple(F(1) for _ in range(n)),
                   tuple(F(i % 2) for i in range(n)),
                   tuple(F(i + 1, n + 1) for i in range(n)),
                   tuple(F(i == 0) for i in range(n))]
        for w in sources:
            support = sum((1 << i) for i, x in enumerate(w) if x)
            W, A = sum(w), max(w)
            v = sum(w[i] * w[j] * g[i][j] for i in range(n) for j in range(n))
            assert v > 0
            for domain in range(1, 1 << n):
                if support & ~domain:
                    continue
                vertices = [i for i in range(n) if domain >> i & 1]
                cross = sum(w[i] * g[i][j] for i in range(n) for j in vertices)
                tv = sum(g[i][j] for i in vertices for j in vertices)
                low_row = min(sum(g[i][j] for j in vertices)
                              for i in range(n) if w[i])
                high_row = max(sum(g[i][j] for j in vertices) for i in vertices)
                assert cross >= W * low_row, (name, "row lower")
                assert tv <= len(vertices) * high_row, (name, "row upper")
                assert v * tv >= cross * cross, (name, "Cauchy--Schwarz")
                assert v >= W * W * low_row * low_row / (len(vertices) * high_row)
                counts["finite_covariance_lower_checks"] += 1
                plus_law = spin_law(n, edges, domain, plus=True)
                free_law = spin_law(n, edges, domain, plus=False)
                plus_mean = sum(prob * sum(w[i] * spins[i] for i in vertices)
                                for spins, prob in plus_law)
                plus_second = sum(prob * sum(w[i] * spins[i] for i in vertices) ** 2
                                  for spins, prob in plus_law)
                free_second = sum(prob * sum(w[i] * spins[i] for i in vertices) ** 2
                                  for spins, prob in free_law)
                assert plus_second - plus_mean ** 2 <= free_second <= v
                counts["finite_plus_variance_checks"] += 1
            source_vertices = [i for i, x in enumerate(w) if x]
            row = max(sum(g[i][j] for j in source_vertices) for i in source_vertices)
            assert v <= A * W * row, (name, "source upper")
            counts["finite_source_upper_checks"] += 1
        means: dict[int, list[F]] = {}
        for active in range(1, 1 << n):
            plus_law = spin_law(n, edges, active, plus=True)
            means[active] = [moment(plus_law, (i,)) if active >> i & 1 else F(1)
                             for i in range(n)]
        for large in range(1, 1 << n):
            small = large
            while small:
                for i in range(n):
                    if small >> i & 1:
                        assert means[small][i] >= means[large][i] >= 0, (
                            name, small, large, i)
                        counts["finite_plus_domain_checks"] += 1
                small = (small - 1) & large
    for N in range(1, 121):
        assert (4 * N + 1) ** 3 <= 125 * N ** 3
        counts["cube_volume_checks"] += 1
        for L in range(2, 33):
            # Coordinate extrema prove all three-dimensional cube inclusions.
            for x in (-N, 0, N):
                assert x - (L - 1) * N >= -L * N
                assert x + (L - 1) * N <= L * N
                assert x - (L + 1) * N <= -L * N
                assert x + (L + 1) * N >= L * N
            counts["cube_sandwich_checks"] += 1
            for K in (F(1), F(3, 2), F(11, 3)):
                R = (L - 1) * N
                # Substitute the scale inequality before cancelling chi_N.
                left = 2000 * K * F(N ** 3, R ** 3) * K * F(R ** 2, N ** 2)
                assert left == 2000 * K * K / (L - 1)
                counts["rate_constant_checks"] += 1
    for k in range(3, 40):
        for r in range(k, 1000):
            N = r // k
            assert k * N <= r < k * (N + 1)
            assert F(r, k * N) ** 3 <= F(N + 1, N) ** 3
            counts["all_radius_floor_checks"] += 1
    # Synthetic quantifier guard: chi_r=r^2, m_r^2=1/(1+floor(sqrt(r))).
    # The mean decreases to zero and sliding-scale bound holds with K=1,
    # but H_(s^2)=s^2/(s+1) diverges. This is NOT an Ising example.
    for s in range(1, 201):
        r = s * s
        H = F(r ** 3, 1 + isqrt(r)) / r ** 2
        assert H == F(s * s, s + 1)
        assert H >= F(s - 1)
        counts["synthetic_quantifier_guards"] += 1
    return {
        "result": "PASS",
        "arithmetic": "integer Gibbs weights and fractions.Fraction; no floating tolerances",
        "graphs": [name for name, _, _ in graphs],
        "checks": dict(sorted(counts.items())),
        "critical_model_estimate_computed": False,
        "independent_agent_review": False,
        "proof_assistant_certification": False,
        "repository_consistency_check": "not performed; requires a full checkout",
        "scope": "Finite identities/domain order and scale algebra only. The new theorem's all-scale input is ADC Theorem 5.6; H_* boundedness remains unproved."
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write-results", type=Path)
    args = parser.parse_args()
    report = run_checks()
    text = json.dumps(report, indent=2, ensure_ascii=False) + "\n"
    if args.write_results:
        args.write_results.parent.mkdir(parents=True, exist_ok=True)
        args.write_results.write_text(text, encoding="utf-8")
    print(text, end="")


if __name__ == "__main__":
    main()
