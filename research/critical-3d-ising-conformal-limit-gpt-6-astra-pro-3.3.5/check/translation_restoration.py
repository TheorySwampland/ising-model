#!/usr/bin/env python3
"""Exact checks for translation-restoration.md.

No simulation or fitted exponent is used.  Checks:
  * centred derivative stencils K=1,...,10, including the first error coefficient;
  * a real stationary (frequency 1,3) four-point witness with a nonzero a^2
    central-translation defect.

Run from any directory with:
    uv run python path/to/translation_restoration.py
The JSON record is written beside this script.
"""

from fractions import Fraction as F
from math import comb, factorial
from pathlib import Path
import json


def rational(value):
    value = F(value)
    if value.denominator == 1:
        return str(value.numerator)
    return f"{value.numerator}/{value.denominator}"


def add(left, right):
    result = dict(left)
    for power, coefficient in right.items():
        result[power] = result.get(power, F(0)) + coefficient
    return {power: coefficient for power, coefficient in result.items()
            if coefficient}


def scale(poly, factor):
    return {power: F(factor) * coefficient
            for power, coefficient in poly.items() if coefficient}


def multiply(left, right):
    result = {}
    for p, c in left.items():
        for q, d in right.items():
            result[p + q] = result.get(p + q, F(0)) + c * d
    return {power: coefficient for power, coefficient in result.items()
            if coefficient}


def constant(poly):
    return poly.get(0, F(0))


def stencil_checks():
    records = []
    for order in range(1, 11):
        coefficients = [
            F((-1) ** (r + 1) * comb(2 * order, order - r),
              r * comb(2 * order, order))
            for r in range(1, order + 1)
        ]
        moments = []
        for ell in range(order):
            value = 2 * sum(
                coefficient * r ** (2 * ell + 1)
                for r, coefficient in enumerate(coefficients, 1)
            )
            expected = F(1 if ell == 0 else 0)
            assert value == expected, (order, ell, value, expected)
            moments.append(rational(value))
        leading = 2 * sum(
            coefficient * r ** (2 * order + 1)
            for r, coefficient in enumerate(coefficients, 1)
        ) / factorial(2 * order + 1)
        expected = F(
            (-1) ** (order + 1) * factorial(order) ** 2,
            factorial(2 * order + 1),
        )
        assert leading == expected, (order, leading, expected)
        absolute_remainder_constant = 2 * sum(
            abs(coefficient) * r ** (2 * order + 1)
            for r, coefficient in enumerate(coefficients, 1)
        ) / factorial(2 * order + 1)
        records.append({
            "K": order,
            "d_K_r": list(map(rational, coefficients)),
            "odd_moments_through_2K_minus_1": moments,
            "leading_error_c_K": rational(leading),
            "absolute_remainder_L_K": rational(absolute_remainder_constant),
            "passed": True,
        })
    return records


def sharpness_checks():
    # Laurent polynomials in z=e^{i theta}; expectation over uniform theta
    # is the constant coefficient.  Cosines have real rational coefficients.
    cos1 = {1: F(1, 2), -1: F(1, 2)}
    cos3 = {3: F(1, 2), -3: F(1, 2)}
    sine_numerator_1 = {1: F(1), -1: F(-1)}
    sine_numerator_3 = {3: F(1), -3: F(-1)}

    cos1_squared = multiply(cos1, cos1)
    cos1_cubed = multiply(cos1_squared, cos1)

    # sin(theta)*sin(3theta) contributes (1/(2i))^2 = -1/4.
    first_moment = -F(1, 4) * constant(multiply(
        multiply(sine_numerator_1, cos1_squared),
        sine_numerator_3,
    ))
    second_moment = constant(multiply(cos1_cubed, cos3))
    assert first_moment == F(1, 8)
    assert second_moment == F(1, 8)

    # sin(3x)-3sin(x)=-4sin(x)^3 is equivalent to this real
    # Laurent-polynomial identity, without floating point arithmetic.
    cubic = multiply(
        multiply(sine_numerator_1, sine_numerator_1),
        sine_numerator_1,
    )
    assert add(sine_numerator_3,
               scale(sine_numerator_1, -3)) == cubic

    # For the real probes Z(f)=cos(theta), Z(g)=sin(3theta):
    # R_4(f,f,f,g) = [3sin(a)-sin(3a)]/(8a)
    #              = sin(a)^3/(2a).
    # Direct Taylor coefficients are exact rational numbers.
    taylor_coefficients = {}
    for ell in range(4):
        coefficient = F(
            (-1) ** ell * (3 - 3 ** (2 * ell + 1)),
            8 * factorial(2 * ell + 1),
        )
        taylor_coefficients[str(2 * ell)] = rational(coefficient)
    assert taylor_coefficients["0"] == "0"
    assert taylor_coefficients["2"] == "1/2"
    assert taylor_coefficients["4"] == "-1/4"

    return {
        "field": "Z(x)=2cos(x_1+Theta)+2cos(3x_1+3Theta), Theta uniform",
        "real_probes": ["Z(f)=cos(Theta)", "Z(g)=sin(3Theta)"],
        "E_sin1_cos1_squared_sin3": rational(first_moment),
        "E_cos1_cubed_cos3": rational(second_moment),
        "laurent_cubic_identity": "passed",
        "R4_real_exact": "sin(a)^3/(2a)",
        "R4_real_taylor_coefficients_by_power_of_a": taylor_coefficients,
        "R4_real_over_a_squared_limit": "1/2",
        "complex_witness_in_manuscript": "-4*i*sin(a)^3/a",
        "complex_witness_over_a_squared_limit": "-4*i",
        "passed": True,
    }


def main():
    records = {
        "status": "passed",
        "arithmetic": "exact fractions and Laurent polynomials",
        "stencils": stencil_checks(),
        "central_difference_sharpness": sharpness_checks(),
    }
    destination = Path(__file__).with_suffix(".json")
    destination.write_text(
        json.dumps(records, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(json.dumps({
        "status": records["status"],
        "stencil_orders": [1, 10],
        "real_sharpness_limit": "1/2",
        "output": str(destination),
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()

