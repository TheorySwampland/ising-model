"""Exact finite-graph checks for batch006 two-crossing covariance bounds.

No simulation, beta_c approximation, or old force/sign scan is performed.
Rational tanh couplings make the unnormalized spin weights integers after
discarding one common denominator.  A Walsh transform gives every spin
correlation numerator exactly; all inequalities are compared as integers.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import combinations
import json
from pathlib import Path


def double_factorial(n: int) -> int:
    out = 1
    while n > 0:
        out *= n
        n -= 2
    return out


def correlation_numerator(
    n: int, edges: list[tuple[int, int, Fraction]]
) -> tuple[list[int], int]:
    weights = []
    for spin_bits in range(1 << n):
        weight = 1
        for x, y, t in edges:
            sign = 1 if ((spin_bits >> x) ^ (spin_bits >> y)) & 1 == 0 else -1
            weight *= t.denominator + sign * t.numerator
        assert weight > 0
        weights.append(weight)
    total = sum(weights)
    transform = weights[:]
    step = 1
    while step < len(transform):
        for base in range(0, len(transform), 2 * step):
            for j in range(step):
                left = transform[base + j]
                right = transform[base + j + step]
                transform[base + j] = left + right
                transform[base + j + step] = left - right
        step *= 2
    assert transform[0] == total
    assert all(v >= 0 for v in transform)
    assert all(transform[a] == 0 for a in range(1 << n) if a.bit_count() & 1)
    return transform, total


def check_graph(
    name: str, n: int, edges: list[tuple[int, int, Fraction]]
) -> dict[str, object]:
    numerator, total = correlation_numerator(n, edges)
    even = [a for a in range(1 << n) if a.bit_count() % 2 == 0]
    vertex = {a: [i for i in range(n) if a >> i & 1] for a in even}
    count = {
        "one_step_gaussian_pairing": 0,
        "even_set_two_spin_covariance": 0,
        "coincident_or_overlapping_two_spin_case": 0,
        "disjoint_even_set_first_crossing": 0,
        "disjoint_even_set_two_crossing": 0,
    }

    for a in even:
        for x in vertex[a]:
            rhs = sum(
                numerator[(1 << x) ^ (1 << y)]
                * numerator[a ^ (1 << x) ^ (1 << y)]
                for y in vertex[a]
                if y != x
            )
            assert numerator[a] * total <= rhs, (name, "CA12", a, x)
            count["one_step_gaussian_pairing"] += 1

        for y in range(n):
            for z in range(n):
                yz = (1 << y) ^ (1 << z)
                cov_num = numerator[a ^ yz] * total - numerator[a] * numerator[yz]
                rhs = sum(
                    numerator[(1 << i) ^ (1 << y)]
                    * numerator[(1 << j) ^ (1 << z)]
                    * numerator[a ^ (1 << i) ^ (1 << j)]
                    for i in vertex[a]
                    for j in vertex[a]
                    if i != j
                )
                assert cov_num >= 0, (name, "GKS", a, y, z)
                assert cov_num * total <= rhs, (name, "CA17", a, y, z)
                count["even_set_two_spin_covariance"] += 1
                if y == z or a & ((1 << y) | (1 << z)):
                    count["coincident_or_overlapping_two_spin_case"] += 1

    for a in even:
        if not a:
            continue
        for b in even:
            if not b or a & b:
                continue
            cov_num = numerator[a ^ b] * total - numerator[a] * numerator[b]
            cross = [(1 << x) | (1 << y) for x in vertex[a] for y in vertex[b]]
            first = sum(numerator[c] * numerator[a ^ b ^ c] for c in cross)
            assert 0 <= cov_num <= first, (name, "CA16", a, b)
            count["disjoint_even_set_first_crossing"] += 1
            constant = a.bit_count() * b.bit_count() * double_factorial(
                a.bit_count() + b.bit_count() - 3
            )
            max_cross = max(numerator[c] for c in cross)
            assert cov_num <= constant * max_cross**2, (name, "CA14", a, b)
            count["disjoint_even_set_two_crossing"] += 1

    return {
        "name": name,
        "vertex_count": n,
        "edge": [[x, y, str(t)] for x, y, t in edges],
        "spin_atom_count": 1 << n,
        "integer_partition_digits": len(str(total)),
        "check": count,
        "status": "PASS",
    }


def main() -> None:
    cube_edge = [
        (x, x ^ (1 << j))
        for x in range(8)
        for j in range(3)
        if x < x ^ (1 << j)
    ]
    coupling = [Fraction(1, 4), Fraction(1, 3), Fraction(2, 5)]
    graph = [
        (
            "disconnected_pair",
            4,
            [(0, 1, Fraction(1, 3)), (2, 3, Fraction(2, 5))],
        ),
        (
            "heterogeneous_path",
            4,
            [(0, 1, Fraction(1, 5)), (1, 2, Fraction(2, 5)), (2, 3, Fraction(3, 5))],
        ),
        (
            "square",
            4,
            [(x, y, Fraction(2, 5)) for x, y in [(0, 1), (1, 2), (2, 3), (3, 0)]],
        ),
        (
            "six_leaf_star",
            7,
            [(0, x, Fraction(1, 3)) for x in range(1, 7)],
        ),
        (
            "heterogeneous_cube",
            8,
            [(x, y, coupling[i % 3]) for i, (x, y) in enumerate(cube_edge)],
        ),
    ]
    result = [check_graph(*g) for g in graph]
    key = list(result[0]["check"])
    total = {k: sum(g["check"][k] for g in result) for k in key}
    output = {
        "unit": "Ising 3.3.7",
        "batch": "006",
        "date_utc": "2026-10-09",
        "arithmetic": "integer spin weights and exact Walsh correlation numerators",
        "scope": "Finite zero-field ferromagnetic covariance inequalities only; no critical simulation or asymptotic validation.",
        "graph": result,
        "total": total,
        "spin_atom_count": sum(g["spin_atom_count"] for g in result),
        "status": "PASS",
    }
    target = Path(__file__).with_suffix(".json")
    target.write_text(json.dumps(output, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"status": "PASS", "total": total, "spin_atom_count": output["spin_atom_count"]}))


if __name__ == "__main__":
    main()
