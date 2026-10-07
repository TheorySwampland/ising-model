"""Exact finite-current test of the five-vertex localization inequality.

Run with: uv run research/critical-3d-ising-conformal-limit-defect/work/current-localization-check.py
All arithmetic deciding the inequality is integer arithmetic. No dependencies.
"""

from __future__ import annotations

import argparse
import itertools
import json
import random
from fractions import Fraction
from pathlib import Path


def connected(mask: int, edges: tuple[tuple[int, int], ...], n: int = 5) -> bool:
    seen = 1
    while True:
        enlarged = seen
        for k, (u, v) in enumerate(edges):
            if mask >> k & 1 and seen & ((1 << u) | (1 << v)):
                enlarged |= (1 << u) | (1 << v)
        if enlarged == seen:
            return seen & ((1 << n) - 1) == (1 << n) - 1
        seen = enlarged


def current_support_weights(edges, parameters):
    """Return all source-boundary/support weights, scaled by product 2 P Q."""
    m = len(edges)
    n = max(max(edge) for edge in edges) + 1
    weights = [[0] * (1 << m) for _ in range(1 << n)]
    categories = []
    for (u, v), (p, q) in zip(edges, parameters, strict=True):
        assert p > q > 0
        categories.append((2 * p * q, (p - q) ** 2, p * p - q * q, (1 << u) ^ (1 << v)))

    def extend(k, boundary, support, weight):
        if k == m:
            weights[boundary][support] += weight
            return
        zero, even, odd, endpoints = categories[k]
        extend(k + 1, boundary, support, weight * zero)
        extend(k + 1, boundary, support | (1 << k), weight * even)
        extend(k + 1, boundary ^ endpoints, support | (1 << k), weight * odd)

    extend(0, 0, 0, 1)
    return weights


def subset_transform(values, m, inverse=False):
    result = values.copy()
    sign = -1 if inverse else 1
    for bit in range(m):
        flag = 1 << bit
        for mask in range(1 << m):
            if mask & flag:
                result[mask] += sign * result[mask ^ flag]
    return result


def inspect(edges, parameters):
    m = len(edges)
    supports = current_support_weights(edges, parameters)
    partitions = [sum(values) for values in supports]
    transformed = {boundary: subset_transform(supports[boundary], m) for boundary in range(32) if boundary.bit_count() == 2}
    connected_masks = [mask for mask in range(1 << m) if connected(mask, edges)]
    smallest = None
    for z in range(5):
        endpoint = [i for i in range(5) if i != z]
        rhs = 1
        for i in endpoint:
            rhs *= partitions[(1 << i) ^ (1 << z)]
        for mate in range(1, 4):
            a, b = endpoint[0], endpoint[mate]
            c, d = [i for i in endpoint if i not in (a, b)]
            first, second = (1 << a) ^ (1 << b), (1 << c) ^ (1 << d)
            union = subset_transform([x * y for x, y in zip(transformed[first], transformed[second], strict=True)], m, inverse=True)
            assert min(union) >= 0
            assert sum(union) == partitions[first] * partitions[second]
            numerator = sum(union[mask] for mask in connected_masks)
            lhs = numerator * partitions[0] ** 2
            ratio = Fraction(lhs, rhs)
            record = {
                "vertices": max(max(edge) for edge in edges) + 1,
                "edges": edges,
                "exp_couplings": parameters,
                "a_b_c_d_z": [a, b, c, d, z],
                "event_numerator_scaled": numerator,
                "Z_empty_scaled": partitions[0],
                "Z_ab_scaled": partitions[first],
                "Z_cd_scaled": partitions[second],
                "Z_to_pivot_scaled": [partitions[(1 << i) ^ (1 << z)] for i in (a, b, c, d)],
                "comparison_lhs": lhs,
                "comparison_rhs": rhs,
                "ratio": str(ratio),
                "difference": lhs - rhs,
            }
            if smallest is None or ratio < smallest[0]:
                smallest = (ratio, record)
            if lhs < rhs:
                return False, smallest
    return True, smallest


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path(__file__).with_suffix(".json"))
    parser.add_argument("--random-cases", type=int, default=400)
    parser.add_argument("--max-edges", type=int, default=6, choices=range(4, 11))
    parser.add_argument("--internal-cases", type=int, default=0)
    args = parser.parse_args()
    all_edges = tuple(itertools.combinations(range(5), 2))
    graph_count = 0
    model_count = 0
    smallest = None
    graphs = []

    def check(edges, parameters):
        nonlocal model_count, smallest
        passed, result = inspect(edges, parameters)
        model_count += 1
        if smallest is None or result[0] < smallest[0]:
            smallest = result
        if not passed:
            report = {"status": "COUNTEREXAMPLE", "models_checked": model_count, "witness": result[1]}
            args.output.write_text(json.dumps(report, indent=2) + "\n")
            print(json.dumps(report, indent=2), flush=True)
            return False
        return True

    for edge_count in range(4, args.max_edges + 1):
        for edges in itertools.combinations(all_edges, edge_count):
            if not connected((1 << edge_count) - 1, edges):
                continue
            graph_count += 1
            graphs.append(edges)
            for parameter in ((6, 5), (3, 2), (2, 1), (5, 1)):
                if not check(edges, (parameter,) * edge_count):
                    return
        print(f"Completed connected five-vertex graphs with {edge_count} edges; {model_count} models.", flush=True)

    rng = random.Random(81723)
    choices = ((101, 100), (6, 5), (3, 2), (2, 1), (3, 1), (5, 1), (20, 1))
    for index in range(args.random_cases):
        edges = rng.choice(graphs)
        parameters = tuple(rng.choice(choices) for _ in edges)
        if not check(edges, parameters):
            return
        if (index + 1) % 100 == 0:
            print(f"Completed {index + 1} heterogeneous models.", flush=True)
    all_six_edges = tuple(itertools.combinations(range(6), 2))
    for index in range(args.internal_cases):
        edge_count = rng.randint(6, 10)
        while True:
            edges = tuple(sorted(rng.sample(all_six_edges, edge_count)))
            if connected((1 << edge_count) - 1, edges, n=6):
                break
        parameters = tuple(rng.choice(choices) for _ in edges)
        if not check(edges, parameters):
            return
        if (index + 1) % 100 == 0:
            print(f"Completed {index + 1} six-vertex models with an internal vertex.", flush=True)
    report = {
        "status": "NO_COUNTEREXAMPLE_IN_BOUNDED_CHECK",
        "graphs_checked": graph_count,
        "models_checked": model_count,
        "inequalities_checked": 15 * model_count,
        "uniform_parameters": [[6, 5], [3, 2], [2, 1], [5, 1]],
        "heterogeneous_parameters": choices,
        "five_vertex_heterogeneous_models": args.random_cases,
        "six_vertex_heterogeneous_models": args.internal_cases,
        "random_seed": 81723,
        "smallest_ratio_witness": smallest[1],
        "scope": f"All connected labelled five-vertex graphs with 4 to {args.max_edges} edges at four uniform rational exp couplings, plus the stated seeded heterogeneous samples. Six-vertex events require the five terminals, not the internal vertex, to be connected. Finite checks are not a theorem.",
    }
    args.output.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2), flush=True)


if __name__ == "__main__":
    main()
