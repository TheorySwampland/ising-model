"""Exact finite-Ising checks for the positive-probe moment-defect bound.

Run from this directory with: uv run lee_yang.py
No random sampling, inferred critical exponent, or numerical zero fitting is used.
"""

from fractions import Fraction as Q
from itertools import product
import json
from math import comb, prod
from pathlib import Path


def odd_factorial(n):
    return prod(range(n, 0, -2))


def check_model(name, probe, edges):
    weighted = []
    for spins in product((-1, 1), repeat=len(probe)):
        weight = prod(1 + t * spins[i] * spins[j] for i, j, t in edges)
        variable = sum((w * spin for w, spin in zip(probe, spins)), Q(0))
        weighted.append((weight, variable))
    partition = sum((weight for weight, _ in weighted), Q(0))
    moments = {
        k: sum((weight * variable**k for weight, variable in weighted), Q(0))
        / partition
        for k in range(13)
    }
    assert all(moments[k] == 0 for k in range(1, 13, 2))
    variance = moments[2]
    deficit4 = 3 * variance**2 - moments[4]
    assert variance > 0 and deficit4 > 0
    orders = []
    for n in range(2, 7):
        actual = odd_factorial(2 * n - 1) * variance**n - moments[2 * n]
        upper = comb(2 * n, 4) * odd_factorial(2 * n - 5) * variance ** (n - 2) * deficit4
        assert 0 <= actual <= upper, (name, n, actual, upper)
        if n == 2:
            assert actual == upper == deficit4
        orders.append({"order": 2 * n, "defect": str(actual), "upper": str(upper)})
    return {
        "name": name,
        "configurations": len(weighted),
        "variance": str(variance),
        "fourth_deficit": str(deficit4),
        "positive_probe": [str(w) for w in probe],
        "all_checks_passed": True,
        "orders": orders,
    }


def main():
    cases = [
        ("single_spin", [Q(1)], []),
        ("three_independent_weighted_spins", [Q(1), Q(2), Q(3)], []),
        (
            "inhomogeneous_ferromagnetic_square",
            [Q(1), Q(1, 2), Q(2), Q(3, 2)],
            [(0, 1, Q(1, 3)), (1, 2, Q(1, 2)), (2, 3, Q(2, 3)), (3, 0, Q(1, 4))],
        ),
        (
            "path_with_zero_probe_weights",
            [Q(1), Q(0), Q(2), Q(0)],
            [(0, 1, Q(1, 2)), (1, 2, Q(1, 2)), (2, 3, Q(1, 2))],
        ),
    ]
    model_results = [check_model(*case) for case in cases]
    raw_left = odd_factorial(9) - 1
    raw_right = Q(3, 2) * comb(10, 4) * 1 * 2
    correct_upper = comb(10, 4) * odd_factorial(5) * 2
    assert raw_left == 944 and raw_right == 630
    assert raw_left > raw_right and raw_left <= correct_upper
    result = {
        "scope": "Exact finite zero-field ferromagnets; no claim about critical 3D scaling.",
        "arithmetic": "fractions.Fraction; high-temperature weights 1+t*sigma_i*sigma_j",
        "models": model_results,
        "ten_repeated_labels": {
            "left_W10_minus_S10": raw_left,
            "raw_remaining_moment_RHS": str(raw_right),
            "raw_formula_fails": True,
            "positive_probe_Gaussian_remaining_upper": correct_upper,
        },
        "all_checks_passed": True,
    }
    destination = Path(__file__).with_suffix(".json")
    destination.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({"all_checks_passed": True, "models": len(cases), "orders": [4, 6, 8, 10, 12], "repeated_label_counterexample": [raw_left, int(raw_right)]}))


if __name__ == "__main__":
    main()
