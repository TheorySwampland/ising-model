"""Exact finite coefficient checks for RP, Ising 3.3.7 batch 008.

No numerical critical coupling, simulation, zero finder, or old checker is used.
The all-order analytic claims are proved in work/radial-phase.md.
"""

from datetime import datetime, timezone
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import comb, factorial
from pathlib import Path
import json
import platform


def even_moment(t, q, n):
    answer = F(1)
    for j in range(1, n + 1):
        answer *= (t + 2 * j - 1) / q
    return answer


def centered_square_direct(t, q, n):
    s2 = (t + 1) / q
    return sum(
        (F(comb(n, j)) * (-s2) ** (n - j) * even_moment(t, q, j)
         for j in range(n + 1)), F(0)
    )


def centered_square_by_cumulants(t, q, maximum):
    """Bell recurrence; kappa_1 = 0 for the centered Gamma square."""
    shape = (t + 1) / 2
    cumulant = [F(0)] * (maximum + 1)
    for j in range(2, maximum + 1):
        cumulant[j] = shape * factorial(j - 1) * (F(2) / q) ** j
    moment = [F(1)]
    for n in range(1, maximum + 1):
        moment.append(sum(
            (F(comb(n - 1, j - 1)) * cumulant[j] * moment[n - j]
             for j in range(1, n + 1)), F(0)
        ))
    return moment


def wells_mixed_moment(t, q, m, n):
    """E[(X+Y)^m (X-Y)^n], Y=+-sqrt((t+1)/q), by direct expansion."""
    s2 = (t + 1) / q
    answer = F(0)
    for j in range(m + 1):
        for k in range(n + 1):
            y_power = j + k
            x_power = m + n - y_power
            if y_power % 2 or x_power % 2:
                continue
            answer += (
                comb(m, j) * comb(n, k) * (-1) ** k
                * even_moment(t, q, x_power // 2)
                * s2 ** (y_power // 2)
            )
    return answer


def polynomial_product(left, right):
    result = {}
    for exponent_a, coefficient_a in left.items():
        for exponent_b, coefficient_b in right.items():
            exponent = tuple(a + b for a, b in zip(exponent_a, exponent_b))
            result[exponent] = result.get(exponent, F(0)) + coefficient_a * coefficient_b
    return {key: value for key, value in result.items() if value}


def polynomial_add(*summands):
    result = {}
    for item in summands:
        for exponent, coefficient in item.items():
            result[exponent] = result.get(exponent, F(0)) + coefficient
    return {key: value for key, value in result.items() if value}


def signed_power(sign, degree):
    return {(degree - j, j): F(comb(degree, j) * sign ** j)
            for j in range(degree + 1)}


def check():
    counts = {}
    gamma_parameters = list(product(
        [F(1, 2), F(1), F(2), F(7, 2), F(10)],
        [F(1), F(3, 2), F(6)]
    ))
    gamma_checks = 0
    gamma_first_zeros = 0
    for t, q in gamma_parameters:
        moments = centered_square_by_cumulants(t, q, 16)
        for n in range(17):
            assert moments[n] == centered_square_direct(t, q, n)
            assert moments[n] >= 0
            gamma_checks += 1
        assert moments[1] == 0
        assert all(moments[n] > 0 for n in range(2, 17))
        gamma_first_zeros += 1
    counts["gamma_direct_vs_cumulant_and_nonnegative"] = gamma_checks
    counts["canonical_radius_first_centered_moment_zero"] = gamma_first_zeros

    wells_checks = 0
    odd_odd_checks = 0
    for t, q in gamma_parameters:
        for m in range(17):
            for n in range(17 - m):
                value = wells_mixed_moment(t, q, m, n)
                assert value >= 0
                if (m + n) % 2:
                    assert value == 0
                if m % 2 and n % 2:
                    odd_odd_checks += 1
                wells_checks += 1
    counts["wells_all_mixed_moments_total_degree_at_most_16"] = wells_checks
    counts["wells_odd_odd_subcases"] = odd_odd_checks

    # Coefficients of M'' - h M' - (t+1) M vanish.
    ode_checks = 0
    for t in [F(1, 2), F(1), F(2), F(7, 2), F(10)]:
        for r in range(13):
            actual = even_moment(t, F(1), r + 1)
            expected = (t + 2 * r + 1) * even_moment(t, F(1), r)
            assert actual == expected
            ode_checks += 1
    counts["one_site_mgf_ode_coefficients"] = ode_checks

    # Polynomial identity underlying the doubled-variable cone.
    cone_checks = 0
    for degree in range(1, 17):
        plus = signed_power(1, degree)
        minus = {key: -value for key, value in signed_power(-1, degree).items()}
        difference = polynomial_add(plus, minus)
        expected = {(degree - j, j): F(2 * comb(degree, j))
                    for j in range(1, degree + 1, 2)}
        assert difference == expected
        assert all(coefficient > 0 for coefficient in difference.values())
        cone_checks += 1
    counts["doubled_monomial_difference_coefficients"] = cone_checks

    # Exact edge polynomial in the averaged higher Ward identity.
    ward_checks = 0
    for r in range(1, 13):
        odd_difference = {(2 * r - 1, 0): F(1), (0, 2 * r - 1): F(-1)}
        linear_difference = {(1, 0): F(1), (0, 1): F(-1)}
        lhs = polynomial_product(odd_difference, linear_difference)
        rhs = polynomial_add(
            {(2 * r, 0): F(1)}, {(0, 2 * r): F(1)},
            {(2 * r - 1, 1): F(-1)}, {(1, 2 * r - 1): F(-1)}
        )
        assert lhs == rhs
        ward_checks += 1
    counts["higher_ward_edge_polynomial_identities"] = ward_checks

    thermal_checks = 0
    for t, beta in product(
        [F(1, 10), F(1, 2), F(1), F(3), F(20)],
        [F(0), F(1, 10), F(1, 6), F(1, 5), F(1, 3), F(2)]
    ):
        q = t + 6 * beta
        c = (t + 1) / q
        alpha = 6 * beta * c
        assert (alpha < 1) == (beta < F(1, 6))
        assert (alpha == 1) == (beta == F(1, 6))
        if alpha != 1:
            assert c / (1 - alpha) == (t + 1) / (t * (1 - 6 * beta))
        thermal_checks += 1
    counts["exact_temperature_rescaling_and_contraction"] = thermal_checks

    # kappa is an arbitrary formal comparison threshold in these rational examples,
    # not an approximation to the actual critical Ising coupling.
    threshold_checks = 0
    for t, kappa in product(
        [F(1), F(2), F(10), F(100)],
        [F(1, 5), F(1, 4), F(2, 5)]
    ):
        denominator = t + 1 - 6 * kappa
        if denominator <= 0:
            continue
        threshold = kappa * t / denominator
        assert threshold * (t + 1) / (t + 6 * threshold) == kappa
        threshold_checks += 1
    counts["wells_thermal_threshold_equalities"] = threshold_checks

    return {
        "status": "PASS",
        "unit": "Ising 3.3.7",
        "batch": "008",
        "branch": "radial-phase",
        "arithmetic": "exact Python fractions.Fraction and integer polynomials",
        "counts": counts,
        "limits": [
            "Finite coefficient checks only; all-order Gamma/Wells positivity is analytic.",
            "No proof by finite checking of Gaussian domination, Gibbs limits, uniqueness, or phase transitions.",
            "No numerical value of the original critical inverse temperature was used.",
            "No old checker was imported or executed."
        ],
    }


if __name__ == "__main__":
    result = check()
    result["executed_at_utc"] = datetime.now(timezone.utc).isoformat()
    result["python_version"] = platform.python_version()
    result["checker_sha256"] = sha256(Path(__file__).read_bytes()).hexdigest()
    target = Path(__file__).with_suffix(".json")
    target.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, indent=2))
