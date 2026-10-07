#!/usr/bin/env python3
"""Exact certificate for the symmetric hidden-hub energy comparison.

Four terminal spins have a common hub coupling h >= 0. Probe couplings 01 and
23 equal alpha; all four cross couplings equal J. Both alpha and J may have
either sign. The comparison uses the absolute values of all original couplings.
This is one three-parameter family, not a result on arbitrary hidden graphs.

Run with uv run <this-file>. Only exact standard-library integer arithmetic
is used. The adjacent JSON file records the six polynomial certificates.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

Exponent = tuple[int, int, int]
Polynomial = dict[Exponent, int]
ONE: Polynomial = {(0, 0, 0): 1}


def add(*polynomials: Polynomial) -> Polynomial:
    result: Polynomial = {}
    for polynomial in polynomials:
        for exponent, coefficient in polynomial.items():
            result[exponent] = result.get(exponent, 0) + coefficient
    return {exponent: coefficient for exponent, coefficient in result.items()
            if coefficient}


def scale(polynomial: Polynomial, factor: int) -> Polynomial:
    return {exponent: coefficient * factor
            for exponent, coefficient in polynomial.items()
            if coefficient * factor}


def multiply(*polynomials: Polynomial) -> Polynomial:
    result = ONE
    for polynomial in polynomials:
        product: Polynomial = {}
        for left, first in result.items():
            for right, second in polynomial.items():
                exponent = tuple(a + b for a, b in zip(left, right))
                product[exponent] = product.get(exponent, 0) + first * second
        result = {exponent: coefficient
                  for exponent, coefficient in product.items() if coefficient}
    return result


def square(polynomial: Polynomial) -> Polynomial:
    return multiply(polynomial, polynomial)


def shifted_variable(index: int) -> Polynomial:
    exponent = [0, 0, 0]
    exponent[index] = 1
    return add(ONE, {tuple(exponent): 1})


def main() -> None:
    # c=1+C, y=1+Y, z=1+Z; the coefficients are in nonnegative C,Y,Z.
    c, y, z = (shifted_variable(index) for index in range(3))
    d = add(scale(square(c), 2), scale(ONE, -1))
    positive_partition = add(multiply(d, square(y)), ONE)
    positive_difference = add(multiply(d, square(y)), scale(ONE, -1))
    positive_denominator = add(
        multiply(square(z), positive_partition),
        scale(multiply(c, y, z), 4), scale(y, 2),
    )
    rows = []
    for cross_sign in (1, -1):
        if cross_sign == 1:
            signed_partition = positive_partition
            numerator = multiply(
                add(y, scale(ONE, -1)),
                add(multiply(d, y), scale(ONE, -1)),
            )
        else:
            signed_partition = add(square(y), d)
            numerator = multiply(
                add(y, scale(ONE, -1)), add(y, scale(d, -1)),
            )
        for probe_sign in (1, -1):
            if probe_sign == 1:
                signed_denominator = add(
                    multiply(square(z), signed_partition),
                    scale(multiply(c, y, z), 4), scale(y, 2),
                )
            else:
                signed_denominator = add(
                    signed_partition, scale(multiply(c, y, z), 4),
                    scale(multiply(y, square(z)), 2),
                )
            numerator_signs = (1,) if cross_sign == 1 else (1, -1)
            for numerator_sign in numerator_signs:
                polynomial = add(
                    multiply(square(z), square(positive_difference),
                             square(signed_denominator)),
                    scale(multiply(y, numerator, square(positive_denominator)),
                          -4 * numerator_sign),
                )
                negative_count = sum(coefficient < 0
                                     for coefficient in polynomial.values())
                assert negative_count == 0
                payload = [[list(exponent), coefficient]
                           for exponent, coefficient in sorted(polynomial.items())]
                digest = hashlib.sha256(
                    json.dumps(payload, separators=(",", ":")).encode("ascii")
                ).hexdigest()
                rows.append({
                    "cross_sign": cross_sign,
                    "probe_sign": probe_sign,
                    "numerator_sign": numerator_sign,
                    "nonzero_coefficient_count": len(polynomial),
                    "negative_coefficient_count": negative_count,
                    "minimum_nonzero_coefficient": min(polynomial.values()),
                    "degree": [max(exponent[index] for exponent in polynomial)
                               for index in range(3)],
                    "canonical_sha256": digest,
                })
    summary = {
        "claim": "abs(Cov_signed(01,23)) <= 2*G_abs(0,2)^2",
        "scope": "One hidden hub; all four spokes h>=0; probes 01,23 both alpha; all four cross bonds J; arbitrary finite alpha,J.",
        "variables": {
            "c": "cosh(2h) >= 1",
            "y": "exp(4*abs(J)) >= 1",
            "z": "exp(2*abs(alpha)) >= 1",
            "d": "2*c^2-1",
        },
        "substitution": "c=1+C, y=1+Y, z=1+Z, with C,Y,Z>=0",
        "positive_polynomial": "P=d*y^2+1; Q=d*y^2-1; M=z^2*P+4*c*y*z+2*y",
        "signed_polynomial": "P_+=P; P_-=y^2+d; N_+=(y-1)*(d*y-1); N_-=(y-1)*(y-d)",
        "signed_denominator": "M_s=z^2*P_s+4*c*y*z+2*y for alpha>=0; M_s=P_s+4*c*y*z+2*y*z^2 for alpha<=0",
        "certificate_polynomial": "F=z^2*Q^2*M_s^2-4*numerator_sign*y*N_s*M^2",
        "hash_encoding": "SHA256 of ASCII compact JSON [[list(exponent),coefficient],...], lexicographically sorted, zero coefficients omitted",
        "certificate": rows,
        "all_coefficients_nonnegative": True,
    }
    destination = Path(__file__).with_suffix(".json")
    destination.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(f"Certified {len(rows)} exact symmetric-hub polynomials; summary: {destination}")


if __name__ == "__main__":
    main()
