#!/usr/bin/env python3
"""Exact two-parameter certificate for the specified signed cube family.

The cube has equal positive intralayer tangents t and rung tangents
(h,h,h,-h), with 0<=t,h<1. For every triple of distinct rungs, the
absolute third energy cumulant is bounded by the positive-reference
eight-term Gaussian triangle. The analytic reductions are recorded in
msg/cube-rung-three-energy.md. This script checks the single remaining
polynomial certificate; it does not scan coupling values or sign patterns.

Run: uv run <this-file> [--output <path>]
Only Python standard-library integer arithmetic is used.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from math import comb
from pathlib import Path

Exponent = tuple[int, int]
Polynomial = dict[Exponent, int]
ONE: Polynomial = {(0, 0): 1}
B: Polynomial = {(1, 0): 1}
W: Polynomial = {(0, 1): 1}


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


def power(polynomial: Polynomial, order: int) -> Polynomial:
    return multiply(*([polynomial] * order)) if order else ONE


def positive_orthant_transform(polynomial: Polynomial
                                ) -> tuple[tuple[int, int], Polynomial]:
    """Clear b=u/(1+u), w=v/(1+v) by exact binomial expansion."""
    degree = tuple(max(exponent[i] for exponent in polynomial)
                   for i in range(2))
    result = polynomial
    for index, bound in enumerate(degree):
        transformed: Polynomial = {}
        for exponent, coefficient in result.items():
            for increment in range(bound - exponent[index] + 1):
                new_exponent = list(exponent)
                new_exponent[index] += increment
                key = tuple(new_exponent)
                transformed[key] = (transformed.get(key, 0)
                                    + coefficient
                                    * comb(bound - exponent[index], increment))
        result = {exponent: coefficient
                  for exponent, coefficient in transformed.items() if coefficient}
    return degree, result


def coefficient_list(polynomial: Polynomial) -> list:
    return [[list(exponent), coefficient]
            for exponent, coefficient in sorted(polynomial.items())]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_suffix(".json"))
    args = parser.parse_args()

    b, w = B, W
    b2, w2 = power(b, 2), power(w, 2)
    bw = multiply(b, w)
    p = add(ONE, multiply(add(scale(b, 2), scale(b2, 4)), w),
            multiply(b2, w2))
    s = add(ONE, multiply(add(ONE, scale(b, 5)), w), multiply(b, w2))
    v = add(ONE, scale(multiply(add(ONE, b), w), 3), multiply(b, w2))
    c = add(ONE, b, scale(bw, 2))
    e = add(scale(ONE, 3), b, multiply(add(ONE, scale(b, 3)), w))
    h = add(multiply(e, add(power(s, 2), scale(multiply(w, power(c, 2)), 4))),
            scale(multiply(s, c, v), 4))
    polynomial = add(
        multiply(h, add(ONE, scale(bw, -1)), power(add(ONE, bw), 3)),
        scale(multiply(power(add(ONE, scale(w, -1)), 3),
                       add(ONE, b), power(p, 3)), -1),
    )

    degree, transformed = positive_orthant_transform(polynomial)
    assert degree == (7, 9)
    assert len(polynomial) == 46
    assert len(transformed) == 79
    assert min(transformed.values()) == 6
    assert all(coefficient >= 0 for coefficient in transformed.values())
    table = [[transformed.get((i, j), 0) for j in range(10)]
             for i in range(8)]
    assert table[7][9] == 0

    payload = coefficient_list(transformed)
    canonical = json.dumps(payload, separators=(",", ":")).encode("ascii")
    digest = hashlib.sha256(canonical).hexdigest()
    summary = {
        "claim": "Specified signed cube family: absolute third cumulant of any three distinct rung energies <= positive-reference eight-term Gaussian triangle.",
        "scope": "Two identical positive C4 layers with tangent t; four rungs with tangents (h,h,h,-h); 0<=t,h<1.",
        "variables": {
            "b": "2*t^2/(1+t^4), in [0,1)",
            "w": "h^2, in [0,1)",
        },
        "polynomials": {
            "P": "1+(2*b+4*b^2)*w+b^2*w^2",
            "S": "1+(1+5*b)*w+b*w^2",
            "V": "1+3*(1+b)*w+b*w^2",
            "C": "1+b+2*b*w",
            "E": "3+b+(1+3*b)*w",
            "H": "E*(S^2+4*w*C^2)+4*S*C*V",
            "R": "H*(1-b*w)*(1+b*w)^3-(1-w)^3*(1+b)*P^3",
        },
        "transformation": "Q(u,v)=(1+u)^7*(1+v)^9*R(u/(1+u),v/(1+v))",
        "degree": degree,
        "raw_nonzero_coefficient_count": len(polynomial),
        "transformed_nonzero_coefficient_count": len(transformed),
        "negative_coefficient_count": 0,
        "minimum_nonzero_coefficient": min(transformed.values()),
        "coefficient_table_rows_u_columns_v": table,
        "raw": coefficient_list(polynomial),
        "transformed": payload,
        "canonical_transformed_sha256": digest,
        "hash_encoding": "ASCII compact JSON [[list(exponent),coefficient],...], sorted lexicographically; zero coefficients omitted.",
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "all_coefficients_nonnegative": True,
    }
    args.output.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print("Certified signed cube family: 79 nonnegative coefficients, "
          "degree (7, 9), minimum 6.")
    print(f"Coefficient SHA256: {digest}")
    print(f"Script SHA256: {summary['script_sha256']}")
    print(f"Result: {args.output}")


if __name__ == "__main__":
    main()

