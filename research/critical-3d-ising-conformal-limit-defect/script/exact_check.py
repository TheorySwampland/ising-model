#!/usr/bin/env python3
"""Exhaustive finite-graph checks with exact integer and rational arithmetic.

Run from the repository root:
    uv run research/critical-3d-ising-conformal-limit-defect/script/exact_check.py

The graphs are finite, free, and at zero field.  No thermodynamic, critical,
continuum, or conformal conclusion is tested by this script.
"""

from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction
import hashlib
import json
from math import atanh
from pathlib import Path


Edge = tuple[int, int]
Partition = tuple[int, ...]


def cube_graph() -> tuple[int, tuple[Edge, ...], tuple[int, ...]]:
    """Fix a spanning tree; its positive signs select the 32 gauge classes."""
    edges = tuple(
        sorted((v, v ^ (1 << axis)) for v in range(8) for axis in range(3)
               if v < (v ^ (1 << axis)))
    )
    tree = {(v & (v - 1), v) for v in range(1, 8)}
    chords = tuple(i for i, edge in enumerate(edges) if edge not in tree)
    assert len(edges) == 12 and len(tree) == 7 and len(chords) == 5
    return 8, edges, chords


def sign_representatives(chords: tuple[int, ...]) -> tuple[int, ...]:
    """A set bit denotes a negative edge."""
    return tuple(
        sum(1 << edge for j, edge in enumerate(chords) if (label >> j) & 1)
        for label in range(1 << len(chords))
    )


def spin_numerator(n: int, edges: tuple[Edge, ...], negative: int,
                   t: Fraction) -> list[int]:
    """Return every unnormalized spin monomial by a Walsh transform.

    For t=p/q, the integer spin weight is product_e(q+p*eta_e*sigma_x*sigma_y).
    Its omitted factor is independent of both spins and bond signs.
    """
    p, q = t.numerator, t.denominator
    values = []
    for spin in range(1 << n):
        weight = 1
        for j, (u, v) in enumerate(edges):
            disagree = ((spin >> u) ^ (spin >> v) ^ (negative >> j)) & 1
            weight *= q - p if disagree else q + p
        values.append(weight)
    width = 1
    while width < len(values):
        for start in range(0, len(values), 2 * width):
            for i in range(start, start + width):
                a, b = values[i], values[i + width]
                values[i], values[i + width] = a + b, a - b
        width *= 2
    return values


def component_data(n: int, edges: tuple[Edge, ...], occupied: int,
                   negative: int) -> tuple[Partition, bool]:
    """Find open components and solve their signed edge constraints by DFS."""
    adjacent: list[list[tuple[int, int]]] = [[] for _ in range(n)]
    for j, (u, v) in enumerate(edges):
        if (occupied >> j) & 1:
            sign = (negative >> j) & 1
            adjacent[u].append((v, sign))
            adjacent[v].append((u, sign))
    orientation: dict[int, int] = {}
    partition = []
    admissible = True
    for root in range(n):
        if root in orientation:
            continue
        orientation[root] = 0
        stack = [root]
        component = 0
        while stack:
            u = stack.pop()
            component |= 1 << u
            for v, sign in adjacent[u]:
                required = orientation[u] ^ sign
                if v in orientation:
                    admissible &= orientation[v] == required
                else:
                    orientation[v] = required
                    stack.append(v)
        partition.append(component)
    return tuple(partition), admissible


def enumerate_bonds(n: int, edges: tuple[Edge, ...], signs: tuple[int, ...]
                    ) -> tuple[list[tuple[int, Partition, tuple[int, ...]]],
                               dict[Partition, tuple[int, ...]]]:
    data = []
    even_subsets: dict[Partition, tuple[int, ...]] = {}
    for occupied in range(1 << len(edges)):
        partition, _ = component_data(n, edges, occupied, 0)
        admitted = tuple(
            label for label, negative in enumerate(signs)
            if component_data(n, edges, occupied, negative)[1]
        )
        data.append((occupied.bit_count(), partition, admitted))
        if partition not in even_subsets:
            even_subsets[partition] = tuple(
                subset for subset in range(1 << n)
                if all((subset & component).bit_count() % 2 == 0
                       for component in partition)
            )
    return data, even_subsets


def fraction_record(value: Fraction) -> dict[str, str | float]:
    return {"exact": str(value), "decimal_approximation": float(value)}


def check_cube(n: int, edges: tuple[Edge, ...], signs: tuple[int, ...],
               bonds: list[tuple[int, Partition, tuple[int, ...]]],
               even_subsets: dict[Partition, tuple[int, ...]],
               t: Fraction) -> dict:
    p, q = t.numerator, t.denominator
    m = len(edges)
    spin = [spin_numerator(n, edges, negative, t) for negative in signs]
    fk_partition = [defaultdict(int) for _ in signs]
    for size, partition, admitted in bonds:
        # p_FK=2p/(q+p), so a common positive denominator has been removed.
        weight = (2 * p) ** size * (q - p) ** (m - size) * (1 << len(partition))
        for label in admitted:
            fk_partition[label][partition] += weight
    parity = [[0] * (1 << n) for _ in signs]
    for label, partition_weights in enumerate(fk_partition):
        for partition, weight in partition_weights.items():
            for subset in even_subsets[partition]:
                parity[label][subset] += weight

    zplus = spin[0][0]
    assert zplus > 0
    checks = defaultdict(int)
    equality_nonempty_even = 0
    minimum_ratio = Fraction(1)
    minimum_ratio_class = 0
    for label, numerators in enumerate(spin):
        zsigned = numerators[0]
        assert zsigned > 0
        # This checks the stronger common-normalization identity, hence Zeta/Z+.
        assert zsigned == sum(fk_partition[label].values()), (str(t), label)
        assert parity[label][0] == zsigned
        checks["partition_identity"] += 1
        ratio = Fraction(zsigned, zplus)
        assert 0 < ratio <= 1
        if ratio < minimum_ratio:
            minimum_ratio, minimum_ratio_class = ratio, label
        for subset, signed_numerator in enumerate(numerators):
            assert spin[0][subset] >= 0
            assert parity[0][subset] == spin[0][subset]
            assert abs(signed_numerator) <= parity[label][subset], (str(t), label, subset)
            assert parity[label][subset] * zplus <= parity[0][subset] * zsigned, (
                str(t), label, subset
            )
            assert abs(signed_numerator) * zplus <= spin[0][subset] * zsigned, (
                str(t), label, subset
            )
            checks["full_moment_chain"] += 1
            if subset.bit_count() % 2:
                assert signed_numerator == parity[label][subset] == 0
                checks["odd_spin_flip_zero"] += 1
            elif subset:
                checks["nonempty_even_moment"] += 1
                equality_nonempty_even += (
                    abs(signed_numerator) * zplus == spin[0][subset] * zsigned
                )
    return {
        "tanh_K": str(t),
        "K_approximation": atanh(float(t)),
        "checks": dict(checks),
        "nonempty_even_final_bound_equalities": equality_nonempty_even,
        "minimum_partition_ratio": fraction_record(minimum_ratio),
        "minimum_partition_ratio_class": minimum_ratio_class,
        "status": "pass",
    }


def check_square(t: Fraction) -> dict:
    edges = ((0, 1), (1, 2), (2, 3), (3, 0))
    signed = spin_numerator(4, edges, 1 << 3, t)
    positive = spin_numerator(4, edges, 0, t)
    first = (1 << 0) | (1 << 1)
    opposite = (1 << 2) | (1 << 3)
    mean = Fraction(signed[first], signed[0])
    other_mean = Fraction(signed[opposite], signed[0])
    product = Fraction(signed[first ^ opposite], signed[0])
    covariance = product - mean * other_mean
    expected_mean = t / (1 + t * t)
    expected_covariance = -t * t / (1 + t * t) ** 2
    plus_mean = Fraction(positive[first], positive[0])
    assert mean == other_mean == expected_mean
    assert product == 0
    assert covariance == expected_covariance < 0
    assert plus_mean == (t + t**3) / (1 + t**4)
    return {
        "tanh_K": str(t),
        "K_approximation": atanh(float(t)),
        "positive_edge_mean": fraction_record(mean),
        "opposite_positive_edge_product_mean": fraction_record(product),
        "opposite_positive_edge_covariance": fraction_record(covariance),
        "signed_edge_variance": fraction_record(1 - mean * mean),
        "ferromagnetic_edge_variance": fraction_record(1 - plus_mean * plus_mean),
        "status": "pass",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    default_output = Path(__file__).resolve().parents[1] / "work" / "exact-check.json"
    parser.add_argument("--output", type=Path, default=default_output)
    args = parser.parse_args()
    n, edges, chords = cube_graph()
    signs = sign_representatives(chords)
    bonds, even_subsets = enumerate_bonds(n, edges, signs)
    temperatures = tuple(map(Fraction, ("1/10", "2/9", "1/2", "4/5")))
    cube = [check_cube(n, edges, signs, bonds, even_subsets, t) for t in temperatures]
    square = [check_square(t) for t in temperatures]
    report = {
        "scope": "Finite, free, zero-field Q3 and a frustrated four-cycle; no limit theorem.",
        "arithmetic": "Exact Python integers and Fraction; decimal values are display only.",
        "temperature_note": "K=atanh(t) is sampled at rational t; no sample is asserted to be beta_c.",
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "cube": {
            "vertex_count": n,
            "edge": edges,
            "positive_spanning_tree_edge": [edge for j, edge in enumerate(edges) if j not in chords],
            "chord_edge_index": chords,
            "class_negative_edge_bitmask": signs,
            "gauge_class_count": len(signs),
            "spin_configuration_count_per_class": 1 << n,
            "bond_configuration_count": len(bonds),
            "component_partition_count": len(even_subsets),
            "all_spin_subset_count": 1 << n,
            "moment_chain_checked": "|<sigma_S>_eta| <= phi_eta(E_S) <= phi_+(E_S) = <sigma_S>_+",
            "partition_identity_checked": "Z_eta/Z_+ = phi_+(A_eta)",
            "temperature": cube,
        },
        "frustrated_square": {
            "edge": ((0, 1), (1, 2), (2, 3), (3, 0)),
            "negative_edge_index": 3,
            "opposite_positive_edge_index": (0, 2),
            "temperature": square,
        },
        "total": {
            "full_moment_chain": sum(r["checks"]["full_moment_chain"] for r in cube),
            "nonempty_even_moment": sum(r["checks"]["nonempty_even_moment"] for r in cube),
            "partition_identity": sum(r["checks"]["partition_identity"] for r in cube),
            "negative_square_covariance": len(square),
        },
        "status": "pass",
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({"status": report["status"], "total": report["total"],
                      "output": str(args.output)}, indent=2))


if __name__ == "__main__":
    main()
