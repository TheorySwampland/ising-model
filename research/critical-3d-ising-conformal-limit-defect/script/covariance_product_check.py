#!/usr/bin/env python3
"""Targeted exact tests of a signed energy-covariance product comparison.

Run with uv run from the repository root.  This is exploratory finite-graph
evidence, not a theorem or a test of the larger infinite critical two-point
function.  The older exact_check.py entry point is never executed.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import hashlib
from itertools import product
from math import atanh
from pathlib import Path
import sys
import json

sys.dont_write_bytecode = True
from exact_check import sign_representatives, spin_numerator


def grid(shape: tuple[int, ...]):
    vertices = tuple(product(*(range(length) for length in shape)))
    index = {vertex: i for i, vertex in enumerate(vertices)}
    edges = []
    for i, vertex in enumerate(vertices):
        for axis, length in enumerate(shape):
            if vertex[axis] + 1 < length:
                adjacent = list(vertex)
                adjacent[axis] += 1
                edges.append((i, index[tuple(adjacent)]))
    edges = tuple(sorted(edges))
    roots = list(range(len(vertices)))

    def root(i):
        while roots[i] != i:
            i = roots[i]
        return i

    chords = []
    for j, (u, v) in enumerate(edges):
        a, b = root(u), root(v)
        if a == b:
            chords.append(j)
        else:
            roots[a] = b
    assert len(chords) == len(edges) - len(vertices) + 1
    return vertices, edges, tuple(chords)


def value_record(value: Fraction):
    return {"exact": str(value), "decimal_approximation": float(value)}


def scan_grid(shape: tuple[int, ...], t: Fraction):
    vertices, edges, chords = grid(shape)
    n = len(vertices)
    signs = sign_representatives(chords)
    edge_masks = [(1 << u) | (1 << v) for u, v in edges]
    pairs = [
        (i, j) for i in range(len(edges)) for j in range(i + 1, len(edges))
        if edge_masks[i] & edge_masks[j] == 0
    ]
    positive = spin_numerator(n, edges, 0, t)
    zplus = positive[0]
    pair_data = []
    for i, j in pairs:
        x, y = edges[i]
        u, v = edges[j]
        product_numerator = (
            positive[(1 << x) | (1 << u)] * positive[(1 << y) | (1 << v)]
            + positive[(1 << x) | (1 << v)] * positive[(1 << y) | (1 << u)]
        )
        assert product_numerator > 0
        pair_data.append((i, j, product_numerator))

    best = None
    best_frustrated = None
    best_reinforcing = None
    violations = 0
    reinforcing = 0
    invariant_negative_covariance = 0
    minimum_partition_ratio = Fraction(1)

    def witness(label, negative, i, j, cov_num, denominator, moments):
        z = moments[0]
        return {
            "ratio": value_record(Fraction(abs(cov_num) * zplus**2, z**2 * denominator)),
            "gauge_class": label,
            "negative_edge_index": [k for k in range(len(edges)) if (negative >> k) & 1],
            "edge_pair_index": [i, j],
            "edge_pair_coordinate": [[vertices[w] for w in edges[k]] for k in (i, j)],
            "raw_covariance": value_record(Fraction(cov_num, z**2)),
            "reference_product_sum": value_record(Fraction(denominator, zplus**2)),
            "four_spin_moment": value_record(Fraction(moments[edge_masks[i] ^ edge_masks[j]], z)),
            "edge_mean_product": value_record(Fraction(moments[edge_masks[i]] * moments[edge_masks[j]], z**2)),
            "partition_ratio": value_record(Fraction(z, zplus)),
        }

    for label, negative in enumerate(signs):
        moments = positive if label == 0 else spin_numerator(n, edges, negative, t)
        z = moments[0]
        minimum_partition_ratio = min(minimum_partition_ratio, Fraction(z, zplus))
        for i, j, denominator in pair_data:
            raw_term = moments[edge_masks[i] ^ edge_masks[j]] * z
            mean_term = moments[edge_masks[i]] * moments[edge_masks[j]]
            cov_num = raw_term - mean_term
            ratio = Fraction(abs(cov_num) * zplus**2, z**2 * denominator)
            violations += ratio > 1
            invariant_sign = -1 if ((negative >> i) ^ (negative >> j)) & 1 else 1
            invariant_negative_covariance += invariant_sign * cov_num < 0
            reinforces = raw_term * mean_term < 0
            reinforcing += reinforces
            if best is None or ratio > best[0]:
                best = (ratio, witness(label, negative, i, j, cov_num, denominator, moments))
            if label and (best_frustrated is None or ratio > best_frustrated[0]):
                best_frustrated = (ratio, witness(label, negative, i, j, cov_num, denominator, moments))
            if reinforces and (best_reinforcing is None or ratio > best_reinforcing[0]):
                best_reinforcing = (ratio, witness(label, negative, i, j, cov_num, denominator, moments))
    result = {
        "shape": shape,
        "vertex_count": n,
        "edge": edges,
        "chord_edge_index": chords,
        "gauge_class_count": len(signs),
        "disjoint_edge_pair_count": len(pairs),
        "tanh_K": str(t),
        "K_approximation": atanh(float(t)),
        "comparison_count": len(signs) * len(pairs),
        "coefficient_one_violation_count": violations,
        "reinforcing_subtraction_count": reinforcing,
        "negative_signed_energy_covariance_count": invariant_negative_covariance,
        "minimum_partition_ratio": value_record(minimum_partition_ratio),
        "maximum_ratio": best[1],
        "maximum_frustrated_ratio": best_frustrated[1] if best_frustrated else None,
        "maximum_reinforcing_ratio": best_reinforcing[1] if best_reinforcing else None,
    }
    print(json.dumps({
        "shape": shape, "tanh_K": str(t), "comparisons": result["comparison_count"],
        "violations": violations, "maximum_ratio": float(best[0]),
    }), flush=True)
    return result


STATES = tuple(product((-1, 1), repeat=2))


def ladder_sum(length: int, t: Fraction, bottom_negative: tuple[bool, ...],
               insertion: dict[int, int]):
    """Integer transfer sum; row 0 horizontal edges and every rung are positive."""
    p, q = t.numerator, t.denominator

    def character(state, mask):
        value = 1
        for row in range(2):
            if (mask >> row) & 1:
                value *= state[row]
        return value

    current = [
        (q + p * state[0] * state[1]) * character(state, insertion.get(0, 0))
        for state in STATES
    ]
    for column in range(1, length):
        bottom_sign = -1 if bottom_negative[column - 1] else 1
        following = [0] * 4
        for j, right in enumerate(STATES):
            right_factor = ((q + p * right[0] * right[1])
                            * character(right, insertion.get(column, 0)))
            for i, left in enumerate(STATES):
                horizontal = ((q + p * left[0] * right[0])
                              * (q + p * bottom_sign * left[1] * right[1]))
                following[j] += current[i] * horizontal * right_factor
        current = following
    return sum(current)


def ladder_series(length: int, t: Fraction, pattern: str):
    if pattern == "all_frustrated":
        negative = tuple(True for _ in range(length - 1))
    elif pattern == "alternating_frustration":
        negative = tuple(column % 2 == 0 for column in range(length - 1))
    elif pattern == "one_central_frustration":
        negative = tuple(column == (length - 2) // 2 for column in range(length - 1))
    else:
        raise ValueError(pattern)
    positive = tuple(False for _ in negative)
    z = ladder_sum(length, t, negative, {})
    zplus = ladder_sum(length, t, positive, {})
    first = ladder_sum(length, t, negative, {0: 3})
    last = ladder_sum(length, t, negative, {length - 1: 3})
    both = ladder_sum(length, t, negative, {0: 3, length - 1: 3})
    cov_num = both * z - first * last
    cross = [
        ladder_sum(length, t, positive, {0: 1 << row, length - 1: 1 << other})
        for row, other in ((0, 0), (1, 1), (0, 1), (1, 0))
    ]
    denominator = cross[0] * cross[1] + cross[2] * cross[3]
    ratio = Fraction(abs(cov_num) * zplus**2, z**2 * denominator)
    return {
        "length": length,
        "tanh_K": str(t),
        "pattern": pattern,
        "observable": "first and last rung energies",
        "ratio": value_record(ratio),
        "coefficient_one_holds": ratio <= 1,
        "covariance_sign": (cov_num > 0) - (cov_num < 0),
        "partition_ratio": value_record(Fraction(z, zplus)),
    }


def calibrate_transfer():
    """Check the new transfer implementation against a direct spin sum once."""
    length, t = 4, Fraction(1, 5)
    vertices, edges, _ = grid((length, 2))
    negative_mask = sum(
        1 << j for j, (u, v) in enumerate(edges)
        if vertices[u][1] == vertices[v][1] == 1
    )
    checks = 0
    for negative, insertions in (
        (True, ({}, {0: 3}, {length - 1: 3}, {0: 3, length - 1: 3})),
        (False, ({}, {0: 1, length - 1: 1}, {0: 2, length - 1: 2},
                 {0: 1, length - 1: 2}, {0: 2, length - 1: 1})),
    ):
        numerators = spin_numerator(len(vertices), edges, negative_mask if negative else 0, t)
        pattern = tuple(negative for _ in range(length - 1))
        for insertion in insertions:
            mask = sum(1 << j for j, (column, row) in enumerate(vertices)
                       if (insertion.get(column, 0) >> row) & 1)
            assert numerators[mask] == ladder_sum(length, t, pattern, insertion)
            checks += 1
    return {
        "length": length, "tanh_K": str(t), "exact_integer_identity_count": checks,
        "method": "Independent full-spin Walsh sums versus four-state transfer sums.",
        "status": "pass",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).resolve().parents[1] / "work" / "covariance-product-check.json")
    args = parser.parse_args()
    temperatures = tuple(map(Fraction, ("1/5", "1/2", "4/5")))
    calibration = calibrate_transfer()
    # Increasing ladder rank probes length; the two 3D boxes probe intersecting cycles.
    shapes = ((2, 2), (3, 2), (4, 2), (5, 2), (6, 2), (2, 2, 2), (3, 2, 2))
    exhaustive = [scan_grid(shape, t) for shape in shapes for t in temperatures]
    patterns = ("all_frustrated", "alternating_frustration", "one_central_frustration")
    series = [ladder_series(length, t, pattern)
              for pattern in patterns for t in temperatures for length in (4, 8, 16, 32, 64)]
    report = {
        "scope": "Finite free zero-field graphs, homogeneous magnitudes, disjoint edge energies.",
        "comparison": "|Cov_eta(sigma_x sigma_y,sigma_u sigma_v)| / [G_abs(x,u)G_abs(y,v)+G_abs(x,v)G_abs(y,u)]",
        "reference": "G_abs is the ferromagnetic two-point function on that same finite graph.",
        "arithmetic": "Exact integer spin/transfer sums and Fraction comparisons; decimals are display only.",
        "critical_note": "t=1/5 gives K=atanh(1/5)<=beta_c(Z^3) by the degree-six nonbacktracking-path bound; no sample is asserted to equal beta_c.",
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "reused_spin_transform_sha256": hashlib.sha256(Path(__file__).with_name("exact_check.py").read_bytes()).hexdigest(),
        "transfer_calibration": calibration,
        "exhaustive_grid": exhaustive,
        "long_ladder": series,
        "total": {
            "exhaustive_comparison": sum(row["comparison_count"] for row in exhaustive),
            "exhaustive_coefficient_one_violation": sum(row["coefficient_one_violation_count"] for row in exhaustive),
            "long_ladder_comparison": len(series),
            "long_ladder_coefficient_one_violation": sum(not row["coefficient_one_holds"] for row in series),
        },
        "limitation": "Passing finite samples is not a theorem. A finite-graph failure would not by itself disprove comparison with the larger infinite critical G_c.",
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({"total": report["total"], "output": str(args.output)}, indent=2), flush=True)


if __name__ == "__main__":
    main()
