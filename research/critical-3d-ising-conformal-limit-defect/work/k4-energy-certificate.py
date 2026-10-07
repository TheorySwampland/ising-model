#!/usr/bin/env python3
"""Exact polynomial certificate for the signed K4 energy covariance bound.

Run with ``uv run python work/k4-energy-certificate.py`` from the unit root.
The default output is the adjacent JSON summary; --output selects another path.
Only standard-library integer arithmetic is used. Full coefficient lists are
not retained: their canonical SHA256 digests permit comparison of reruns.

For finite zero-field pair couplings on four vertices, the certified inequality
is |Cov(01,23)| <= G_abs(02) G_abs(13) + G_abs(03) G_abs(12).
Vertex relabeling gives the other two disjoint pairings. This certificate does
not cover larger graphs or four-spin laws with additional many-spin terms.
"""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from math import comb
from pathlib import Path

Exponent = tuple[int, ...]
Polynomial = dict[Exponent, int]
EDGES = ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3))
ONE: Polynomial = {(0,) * 6: 1}
PLUS = (1,) * 6
SOURCE_MASKS = {
    "empty": 0, "01": 3, "02": 5, "03": 9,
    "12": 6, "13": 10, "23": 12, "0123": 15,
}


def add(*polynomials: Polynomial) -> Polynomial:
    result: Polynomial = {}
    for polynomial in polynomials:
        for exponent, coefficient in polynomial.items():
            result[exponent] = result.get(exponent, 0) + coefficient
    return {exponent: value for exponent, value in result.items() if value}


def scale(polynomial: Polynomial, factor: int) -> Polynomial:
    return {exponent: factor * value for exponent, value in polynomial.items()
            if factor * value}


def multiply(left: Polynomial, right: Polynomial) -> Polynomial:
    result: Polynomial = {}
    for exponent, coefficient in left.items():
        for other_exponent, other_coefficient in right.items():
            product_exponent = tuple(a + b for a, b in
                                     zip(exponent, other_exponent))
            result[product_exponent] = (result.get(product_exponent, 0)
                                       + coefficient * other_coefficient)
    return {exponent: value for exponent, value in result.items() if value}


def source(mask: int, signs: tuple[int, ...]) -> Polynomial:
    """Sum edge-subset monomials having the specified odd-degree boundary."""
    result: Polynomial = {}
    for bits in itertools.product((0, 1), repeat=6):
        boundary = 0
        coefficient = 1
        for bit, (i, j), sign in zip(bits, EDGES, signs):
            if bit:
                boundary ^= (1 << i) | (1 << j)
                coefficient *= sign
        if boundary == mask:
            result[bits] = coefficient
    assert len(result) == 8
    return result


def covariance_numerator(signs: tuple[int, ...]) -> Polynomial:
    return add(multiply(source(15, signs), source(0, signs)),
               scale(multiply(source(3, signs), source(12, signs)), -1))


def positive_orthant_transform(polynomial: Polynomial
                                ) -> tuple[tuple[int, ...], Polynomial]:
    """Clear denominators after x_i = u_i/(1+u_i), coordinate by coordinate."""
    degree = tuple(max(exponent[i] for exponent in polynomial)
                   for i in range(6))
    result = polynomial
    for i, bound in enumerate(degree):
        transformed: Polynomial = {}
        for exponent, coefficient in result.items():
            for increment in range(bound - exponent[i] + 1):
                new_exponent = list(exponent)
                new_exponent[i] += increment
                key = tuple(new_exponent)
                transformed[key] = (transformed.get(key, 0)
                                    + coefficient * comb(bound - exponent[i],
                                                         increment))
        result = {exponent: value for exponent, value in transformed.items()
                  if value}
    return degree, result


def canonical_digest(polynomial: Polynomial) -> str:
    payload = [[list(exponent), value]
               for exponent, value in sorted(polynomial.items())]
    encoded = json.dumps(payload, separators=(",", ":")).encode("ascii")
    return hashlib.sha256(encoded).hexdigest()


def check_factorization(signs: tuple[int, ...]) -> None:
    variables = []
    for i, sign in enumerate(signs):
        exponent = [0] * 6
        exponent[i] = 1
        variables.append({tuple(exponent): sign})
    a, b, c, d, e, f = variables

    def one_minus_square(polynomial: Polynomial) -> Polynomial:
        return add(ONE, scale(multiply(polynomial, polynomial), -1))

    core = add(
        multiply(multiply(b, e), multiply(one_minus_square(c),
                                          one_minus_square(d))),
        multiply(multiply(c, d), multiply(one_minus_square(b),
                                          one_minus_square(e))),
    )
    factored = multiply(multiply(one_minus_square(a), one_minus_square(f)),
                        core)
    assert factored == covariance_numerator(signs)


def check_gauge_reduction() -> int:
    """Check every sign assignment, including the covariance gauge factor."""
    count = 0
    for signs in itertools.product((1, -1), repeat=6):
        gauge = (1, signs[0], signs[1], signs[2])
        reduced = tuple(sign * gauge[i] * gauge[j]
                        for sign, (i, j) in zip(signs, EDGES))
        assert reduced[:3] == (1, 1, 1)
        for mask in SOURCE_MASKS.values():
            factor = 1
            for i in range(4):
                if mask & (1 << i):
                    factor *= gauge[i]
            assert source(mask, reduced) == scale(source(mask, signs), factor)
        count += 1
    return count


def check_pairing_relabeling() -> list[dict]:
    """Audit source-polynomial equivariance for the three pairings."""
    result = []
    for permutation in ((0, 1, 2, 3), (0, 2, 1, 3), (0, 3, 1, 2)):
        edge_permutation = tuple(EDGES.index(tuple(sorted((permutation[i],
                                                          permutation[j]))))
                                 for i, j in EDGES)
        assert sorted(edge_permutation) == list(range(6))
        for mask in SOURCE_MASKS.values():
            new_mask = sum(1 << permutation[i] for i in range(4)
                           if mask & (1 << i))
            relabeled: Polynomial = {}
            for exponent, coefficient in source(mask, PLUS).items():
                new_exponent = [0] * 6
                for i, image in enumerate(edge_permutation):
                    new_exponent[image] = exponent[i]
                relabeled[tuple(new_exponent)] = coefficient
            assert relabeled == source(new_mask, PLUS)
        result.append({
            "vertex_permutation": permutation,
            "edge_permutation": edge_permutation,
            "observed_pairing": [[permutation[0], permutation[1]],
                                 [permutation[2], permutation[3]]],
            "source_equivariance_verified": True,
        })
    return result


def build_summary() -> dict:
    gauge_count = check_gauge_reduction()
    pairing_audit = check_pairing_relabeling()
    partition_plus = source(0, PLUS)
    rhs_numerator = add(multiply(source(5, PLUS), source(10, PLUS)),
                        multiply(source(9, PLUS), source(6, PLUS)))
    partition_plus_squared = multiply(partition_plus, partition_plus)
    rows = []
    for leaf_signs in itertools.product((1, -1), repeat=3):
        signs = (1, 1, 1) + leaf_signs
        check_factorization(signs)
        partition_signed = source(0, signs)
        common = multiply(rhs_numerator,
                          multiply(partition_signed, partition_signed))
        covariance = multiply(covariance_numerator(signs),
                              partition_plus_squared)
        for epsilon in (-1, 1):
            polynomial = add(common, scale(covariance, epsilon))
            degree, transformed = positive_orthant_transform(polynomial)
            assert degree == (4,) * 6
            negative_count = sum(value < 0 for value in transformed.values())
            assert negative_count == 0, (signs, epsilon, negative_count)
            assert min(transformed.values()) == 2
            label = "".join("p" if sign == 1 else "m" for sign in leaf_signs)
            label += "_minus" if epsilon == -1 else "_plus"
            rows.append({
                "label": label, "signs": signs, "epsilon": epsilon,
                "degree": degree,
                "raw_nonzero_coefficient_count": len(polynomial),
                "transformed_nonzero_coefficient_count": len(transformed),
                "transformed_zero_coefficient_count": 5 ** 6 - len(transformed),
                "minimum_nonzero_transformed_coefficient": min(transformed.values()),
                "negative_transformed_coefficient_count": negative_count,
                "canonical_transformed_sha256": canonical_digest(transformed),
            })
    return {
        "schema_version": 1,
        "claim": "abs(Cov_signed(01,23)) <= G_abs(02)*G_abs(13) + G_abs(03)*G_abs(12)",
        "scope": "Four zero-field Ising spins, arbitrary finite real pair couplings; subgraphs by zero couplings.",
        "edge_order": EDGES,
        "source_masks": SOURCE_MASKS,
        "source_definition": "N_A^s(x) = sum_{F subset E: boundary(F)=A} product_{e in F} s_e*x_e",
        "domain": "x_e=abs(tanh(kappa_e)) in [0,1); u_e=x_e/(1-x_e) in [0,infinity)",
        "denominator_positivity": "Z_s=2^(-4)*sum_sigma product_e(1+s_e*x_e*sigma_i*sigma_j)>0, since every factor is strictly positive.",
        "gauge_reduction": {
            "checked_sign_assignments": gauge_count,
            "gauge": "g=(1,s01,s02,s03); s'_ij=s_ij*g_i*g_j",
            "canonical_classes": 8,
            "zero_coupling": "Either sign may be assigned; gauge identities remain exact. Also follows by continuity.",
            "covariance_factor": "g0*g1*g2*g3; absolute covariance and unsigned RHS are invariant.",
        },
        "pairing_relabeling": pairing_audit,
        "polynomial": "P_(s,epsilon)=(N02+*N13+ + N03+*N12+)*Z_s^2 + epsilon*(N0123_s*Z_s-N01_s*N23_s)*Z_+^2",
        "transformation": "Q(u)=product_i(1+u_i)^4 * P(u_i/(1+u_i))",
        "coefficient_formula": "q_beta=sum_{alpha<=beta} p_alpha*product_i binom(4-alpha_i,beta_i-alpha_i)",
        "factorization": {
            "variables": "(a,b,c,d,e,f)=(s01*x01,s02*x02,s03*x03,s12*x12,s13*x13,s23*x23)",
            "identity": "C=(1-a^2)*(1-f^2)*(b*e*(1-c^2)*(1-d^2)+c*d*(1-b^2)*(1-e^2))",
            "verified_classes": 8,
        },
        "hash_encoding": "SHA256 of ASCII json.dumps([[list(exponent),coefficient],...],separators=(',',':')), sorted by exponent, zero coefficients omitted",
        "polynomial_count": len(rows),
        "all_coefficients_nonnegative": True,
        "certificate": rows,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_suffix(".json"))
    arguments = parser.parse_args()
    summary = build_summary()
    arguments.output.write_text(json.dumps(summary, indent=2) + "\n",
                                encoding="utf-8")
    print(f"Certified {summary['polynomial_count']} polynomials in exact integer arithmetic; "
          f"summary: {arguments.output}")


if __name__ == "__main__":
    main()
