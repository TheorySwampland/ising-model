#!/usr/bin/env python3
"""Focused exact-rational checks for the DLR score structure proof.

The finite Ising weights are proportional to product_e(1+q_e*s_i*s_j),
where q_e=tanh(beta J_e) is rational. No numerical beta_c, asymptotic
claim, or approximate arithmetic enters these checks.
"""

from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction as Q
import hashlib
from itertools import combinations, product
import json
from pathlib import Path


COUNTS: Counter[str] = Counter()


def check_equal(actual, expected, group: str, detail: str) -> None:
    if actual != expected:
        raise AssertionError(f"{group}: {detail}: {actual!r} != {expected!r}")
    COUNTS[group] += 1


def check_true(condition: bool, group: str, detail: str) -> None:
    check_equal(bool(condition), True, group, detail)


def multiply(values):
    result = Q(1)
    for value in values:
        result *= value
    return result


def tanh_multiple(q: Q, n: int) -> Q:
    """tanh(n*atanh(q)), exactly, for integer n."""
    if n < 0:
        return -tanh_multiple(q, -n)
    plus, minus = (1 + q) ** n, (1 - q) ** n
    return (plus - minus) / (plus + minus)


def six_star_checks() -> dict:
    states = list(product((-1, 1), repeat=6))
    means = [Q(-3, 5), Q(-1, 3), Q(-1, 7), Q(2, 9), Q(1, 2), Q(4, 5)]
    probabilities = {
        s: multiply((1 + mu * spin) / 2 for mu, spin in zip(means, s))
        for s in states
    }
    check_equal(sum(probabilities.values()), Q(1), "biased_product", "mass")
    cases = []
    for q in (Q(1, 7), Q(1, 3), Q(2, 3)):
        values = {s: tanh_multiple(q, sum(s)) for s in states}
        direct_formula = (
            tanh_multiple(q, 6)
            - 4 * tanh_multiple(q, 4)
            + 5 * tanh_multiple(q, 2)
        ) / 32
        z = tanh_multiple(q, 2)
        rational_formula = z**5 / (2 * (1 + z**2) * (1 + 3 * z**2))
        check_equal(direct_formula, rational_formula, "c5_formula", str(q))
        check_true(rational_formula > 0, "c5_positive", str(q))
        for subset in combinations(range(6), 5):
            walsh = sum(
                values[s] * multiply(s[i] for i in subset) for s in states
            ) / 64
            check_equal(walsh, rational_formula, "c5_walsh", f"{q}, {subset}")
            biased = sum(
                probabilities[s]
                * values[s]
                * multiply(s[i] - means[i] for i in subset)
                for s in states
            )
            target = rational_formula * multiply(1 - means[i] ** 2 for i in subset)
            check_equal(biased, target, "c5_biased", f"{q}, {subset}")
        raw_six = sum(values[s] * multiply(s) for s in states) / 64
        biased_six = sum(
            probabilities[s]
            * values[s]
            * multiply(s[i] - means[i] for i in range(6))
            for s in states
        )
        check_equal(raw_six, Q(0), "degree_six", f"raw, {q}")
        check_equal(biased_six, Q(0), "degree_six", f"biased, {q}")
        cases.append({"q": str(q), "c5": str(rational_formula)})
    return {
        "states_per_case": len(states),
        "cases": cases,
        "biased_means": [str(mu) for mu in means],
        "scope": "All six degree-five subsets, exact biased coefficients, raw and biased degree six.",
    }


def geometry_checks() -> dict:
    directions = {
        (1, 0, 0), (-1, 0, 0), (0, 1, 0),
        (0, -1, 0), (0, 0, 1), (0, 0, -1),
    }
    # If two stars share a vertex, their displacement is a difference
    # of two unit-neighbor directions. This enumerates every possibility.
    displacements = {
        tuple(a[i] - b[i] for i in range(3))
        for a in directions for b in directions if a != b
    }
    check_equal(len(displacements), 18, "star_geometry", "all overlapping displacements")
    max_overlap = 0
    for center in sorted(displacements):
        other_star = {
            tuple(center[i] + direction[i] for i in range(3))
            for direction in directions
        }
        overlap = len(directions & other_star)
        max_overlap = max(max_overlap, overlap)
        check_true(overlap <= 2, "star_geometry", f"overlap at {center}")
        for omitted in directions:
            selected = directions - {omitted}
            check_true(
                not selected <= other_star,
                "five_set_unique",
                f"center {center}, omitted {omitted}",
            )
    return {
        "all_possible_overlapping_center_displacements": len(displacements),
        "maximum_shared_neighbors": max_overlap,
        "scope": "Every possible overlap of distinct cubic stars, and all six omitted directions.",
    }


def finite_graph_checks(name: str, n: int, edges: list[tuple[int, int, Q]]) -> dict:
    states = list(product((-1, 1), repeat=n))
    adjacency = [[] for _ in range(n)]
    edge_pairs = set()
    for i, j, q in edges:
        adjacency[i].append((j, q))
        adjacency[j].append((i, q))
        edge_pairs.add(frozenset((i, j)))
    weights = {
        s: multiply(1 + q * s[i] * s[j] for i, j, q in edges)
        for s in states
    }
    check_true(all(w > 0 for w in weights.values()), "finite_measure", name)
    partition = sum(weights.values())
    probabilities = {s: weight / partition for s, weight in weights.items()}
    check_equal(sum(probabilities.values()), Q(1), "finite_measure", f"{name}: mass")

    def mean(s, i):
        plus = multiply(1 + q * s[j] for j, q in adjacency[i])
        minus = multiply(1 - q * s[j] for j, q in adjacency[i])
        return (plus - minus) / (plus + minus)

    def flip_to(s, i, value):
        return s[:i] + (value,) + s[i + 1:]

    means = {s: [mean(s, i) for i in range(n)] for s in states}
    scores = {s: [s[i] - means[s][i] for i in range(n)] for s in states}
    variances = {s: [1 - means[s][i] ** 2 for i in range(n)] for s in states}

    def expectation(function):
        return sum(probabilities[s] * function(s) for s in states)

    def nonlinear(s):
        linear = sum((i + 1) * s[i] for i in range(n))
        return Q(7, 5) + linear + Q(1, 7) * linear**2 + Q(1, 11) * linear**3

    kappas = [expectation(lambda s, i=i: variances[s][i]) for i in range(n)]
    covariances = {}
    for i in range(n):
        check_equal(expectation(lambda s, i=i: scores[s][i]), Q(0), "score_mean", f"{name}: {i}")
        for j in range(n):
            contact = expectation(lambda s, i=i, j=j: scores[s][i] * s[j])
            check_equal(contact, kappas[i] if i == j else Q(0), "contact", f"{name}: {i},{j}")
        left = expectation(lambda s, i=i: scores[s][i] * nonlinear(s))
        right = expectation(
            lambda s, i=i: variances[s][i]
            * (nonlinear(flip_to(s, i, 1)) - nonlinear(flip_to(s, i, -1))) / 2
        )
        check_equal(left, right, "nonlinear_ibp", f"{name}: {i}")
        for j in range(i, n):
            covariance = expectation(lambda s, i=i, j=j: scores[s][i] * scores[s][j])
            covariances[(i, j)] = covariance
            if i == j:
                check_equal(covariance, kappas[i], "score_diagonal", f"{name}: {i}")
            elif frozenset((i, j)) not in edge_pairs:
                check_equal(covariance, Q(0), "nonneighbor_covariance", f"{name}: {i},{j}")
            else:
                target = -expectation(
                    lambda s, i=i, j=j: variances[s][i]
                    * (mean(flip_to(s, i, 1), j) - mean(flip_to(s, i, -1), j)) / 2
                )
                check_equal(covariance, target, "neighbor_covariance", f"{name}: {i},{j}")
                check_true(covariance < 0, "neighbor_sign", f"{name}: {i},{j}")
    return {
        "name": name,
        "vertices": n,
        "states": len(states),
        "edge_q": [[i, j, str(q)] for i, j, q in edges],
        "partition_in_product_weights": str(partition),
        "kappa_by_vertex": [str(kappa) for kappa in kappas],
        "nonneighbor_pairs_checked": sum(
            1 for i, j in combinations(range(n), 2)
            if frozenset((i, j)) not in edge_pairs
        ),
        "nonlinear_probe": "7/5 + L + L^2/7 + L^3/11, L=sum_i(i+1)*sigma_i",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    six_star = six_star_checks()
    geometry = geometry_checks()
    graphs = [
        finite_graph_checks("path_5", 5, [
            (0, 1, Q(1, 5)), (1, 2, Q(2, 7)), (2, 3, Q(1, 3)), (3, 4, Q(3, 8)),
        ]),
        finite_graph_checks("square_4", 4, [
            (0, 1, Q(1, 4)), (1, 2, Q(2, 5)), (2, 3, Q(1, 6)), (3, 0, Q(3, 7)),
        ]),
        finite_graph_checks("six_star_7", 7, [(0, j, Q(3, 11)) for j in range(1, 7)]),
    ]
    report = {
        "all_checks_passed": True,
        "arithmetic": "Exact fractions.Fraction; no floating point.",
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "checks_by_group": dict(sorted(COUNTS.items())),
        "total_equalities_or_inequalities_checked": sum(COUNTS.values()),
        "six_spin_coefficient_checks": six_star,
        "cubic_geometry_checks": geometry,
        "finite_boltzmann_checks": graphs,
        "limitations": [
            "These finite checks supplement the written general proofs; they do not replace them.",
            "No numerical or exact value of the three-dimensional critical coupling is used.",
            "No scaling limit, central limit theorem, infinite-volume amplitude, or continuum law is tested.",
            "Finite graphs use free boundary conditions and the explicitly listed rational tanh couplings.",
        ],
    }
    rendered = json.dumps(report, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.write_text(rendered, encoding="utf-8")
    print(rendered, end="")


if __name__ == "__main__":
    main()
