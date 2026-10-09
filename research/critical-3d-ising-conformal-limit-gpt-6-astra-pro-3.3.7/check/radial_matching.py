#!/usr/bin/env python3
"""Exact finite checks for RM7, RM12, RM16 and RM22.

The matching calculation labels every copy separately. The comparison moments
use a multi-index Gaussian integration-by-parts recurrence and a multinomial
expansion of the source. No numerical zero solver or old checker is used.
"""

from __future__ import annotations

from collections import Counter
from datetime import datetime, timezone
from fractions import Fraction as F
from functools import cache
from hashlib import sha256
from math import factorial
from pathlib import Path
import json
import sys


def inverse(matrix):
    size = len(matrix)
    rows = [
        list(row) + [F(int(i == j)) for j in range(size)]
        for i, row in enumerate(matrix)
    ]
    for column in range(size):
        pivot = next(i for i in range(column, size) if rows[i][column])
        rows[column], rows[pivot] = rows[pivot], rows[column]
        scale = rows[column][column]
        rows[column] = [x / scale for x in rows[column]]
        for i in range(size):
            if i != column:
                scale = rows[i][column]
                rows[i] = [
                    x - scale * y for x, y in zip(rows[i], rows[column])
                ]
    return tuple(tuple(row[size:]) for row in rows)


def matvec(matrix, vector):
    return tuple(sum(x * y for x, y in zip(row, vector)) for row in matrix)


def gaussian_moment_function(covariance):
    @cache
    def moment(alpha):
        degree = sum(alpha)
        if degree == 0:
            return F(1)
        if degree % 2:
            return F(0)
        i = next(i for i, count in enumerate(alpha) if count)
        remaining = list(alpha)
        remaining[i] -= 1
        total = F(0)
        for j, multiplicity in enumerate(remaining):
            if multiplicity:
                pair_removed = remaining.copy()
                pair_removed[j] -= 1
                total += (
                    multiplicity
                    * covariance[i][j]
                    * moment(tuple(pair_removed))
                )
        return total

    return moment


def compositions(total, parts):
    if parts == 1:
        yield (total,)
        return
    for first in range(total + 1):
        for rest in compositions(total - first, parts - 1):
            yield (first,) + rest


def matching_polynomial(covariance, source, n):
    size = len(source)
    labels = tuple(x for x in range(size) for _ in range(2 * n))
    means = matvec(covariance, source)

    @cache
    def coefficients(mask):
        if not mask:
            return (F(1),)
        first_bit = mask & -mask
        i = first_bit.bit_length() - 1
        remainder = mask ^ first_bit
        monomer = coefficients(remainder)
        answer = [F(0)] * (mask.bit_count() + 1)
        for power, coefficient in enumerate(monomer):
            answer[power + 1] += means[labels[i]] * coefficient
        candidates = remainder
        while candidates:
            bit = candidates & -candidates
            j = bit.bit_length() - 1
            for power, coefficient in enumerate(coefficients(remainder ^ bit)):
                answer[power] += covariance[labels[i]][labels[j]] * coefficient
            candidates ^= bit
        return tuple(answer)

    result = coefficients((1 << len(labels)) - 1)
    return result, coefficients.cache_info().currsize


def direct_source_moment(moment, source, n, degree):
    base = tuple(2 * n for _ in source)
    denominator = moment(base)
    numerator = F(0)
    for alpha in compositions(degree, len(source)):
        coefficient = F(factorial(degree))
        for power, b in zip(alpha, source):
            coefficient *= b**power / factorial(power)
        numerator += coefficient * moment(tuple(x + y for x, y in zip(base, alpha)))
    return numerator / denominator


def matching_source_moment(polynomial, variance, degree):
    coefficient = F(0)
    for gaussian_pairs in range(degree // 2 + 1):
        polynomial_power = degree - 2 * gaussian_pairs
        if polynomial_power < len(polynomial):
            coefficient += (
                polynomial[polynomial_power]
                / polynomial[0]
                * variance**gaussian_pairs
                / (2**gaussian_pairs * factorial(gaussian_pairs))
            )
    return factorial(degree) * coefficient


def nn_precision(vertices, beta):
    size = len(vertices)
    return tuple(
        tuple(
            6 * beta
            if i == j
            else -beta
            if sum(abs(x - y) for x, y in zip(vertices[i], vertices[j])) == 1
            else F(0)
            for j in range(size)
        )
        for i in range(size)
    )


def positive_sources(size):
    candidates = [
        tuple(F(1) for _ in range(size)),
        tuple(F(i + 1, size) for i in range(size)),
        tuple(F(int(i == 0)) for i in range(size)),
    ]
    return tuple(dict.fromkeys(candidates))


def text_fraction(number):
    return str(number.numerator) if number.denominator == 1 else str(number)


def main():
    counts = Counter()
    cases = []
    beta = F(1, 5)  # Exact illustrative coupling; not an approximation to beta_c.
    d = 6 * beta
    graphs = [
        ("singleton", ((0, 0, 0),), (1, 2, 3, 4)),
        ("edge", ((0, 0, 0), (1, 0, 0)), (1, 2)),
        ("three_path", ((0, 0, 0), (1, 0, 0), (2, 0, 0)), (1,)),
        ("four_square", ((0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0)), (1,)),
    ]
    for name, vertices, n_values in graphs:
        q_base = nn_precision(vertices, beta)
        g_base = inverse(q_base)
        size = len(vertices)
        for n in n_values:
            t = 2 * n
            for path in ("GC", "PT"):
                tau = tuple(
                    F(t)
                    if path == "GC"
                    else F(t, t + 1) * (t + 1 / g_base[i][i])
                    for i in range(size)
                )
                precision = tuple(
                    tuple(q_base[i][j] + (tau[i] if i == j else 0) for j in range(size))
                    for i in range(size)
                )
                covariance = inverse(precision)
                assert all(x >= 0 for row in covariance for x in row)
                moment = gaussian_moment_function(covariance)
                for source in positive_sources(size):
                    polynomial, states = matching_polynomial(covariance, source, n)
                    v0 = sum(x * y for x, y in zip(source, matvec(covariance, source)))
                    denominator = moment(tuple(t for _ in range(size)))
                    assert polynomial[0] == denominator > 0
                    counts["perfect_matching_normalizers"] += 1
                    assert all(not polynomial[i] for i in range(1, len(polynomial), 2))
                    counts["parity_identities"] += 1
                    computed = {}
                    for degree in range(9):
                        direct = direct_source_moment(moment, source, n, degree)
                        generated = matching_source_moment(polynomial, v0, degree)
                        assert direct == generated, (name, path, n, source, degree)
                        computed[degree] = direct
                        counts["source_moment_identities"] += 1
                    variance = computed[2]
                    for k in range(1, 5):
                        wick_constant = F(factorial(2 * k), 2**k * factorial(k))
                        assert computed[2 * k] <= wick_constant * variance**k
                        counts["actual_variance_moment_bounds"] += 1
                    a0 = polynomial[0]
                    a1 = polynomial[2]
                    a2 = polynomial[4] if len(polynomial) > 4 else F(0)
                    deficit = 3 - computed[4] / variance**2
                    assert deficit == 12 * (a1 * a1 - 2 * a0 * a2) / (a0 * a0 * variance**2)
                    assert deficit > 0
                    counts["fourth_coefficient_identities"] += 1
                    fraction = v0 / variance
                    bound = (
                        (t + d) / (t * (t + 1))
                        if path == "GC"
                        else (t * t + 2 * d * t + d) / (t * t * (t + 1))
                    )
                    assert fraction <= min(F(1), bound)
                    counts["original_shape_gaussian_fraction_bounds"] += 1
                    for i in range(size):
                        alpha = tuple(t + 2 * int(j == i) for j in range(size))
                        diagonal = moment(alpha) / denominator
                        assert diagonal >= F(t + 1) / precision[i][i]
                        counts["coordinate_radial_lower_bounds"] += 1
                    cases.append(
                        {
                            "graph": name,
                            "path": path,
                            "n": n,
                            "source": [text_fraction(x) for x in source],
                            "variance": text_fraction(variance),
                            "gaussian_fraction": text_fraction(fraction),
                            "fraction_bound": text_fraction(bound),
                            "deficit": text_fraction(deficit),
                            "matching_subsets_evaluated": states,
                        }
                    )

    # Actual GC t=2 signed-source failure from RM12, independently moment-checked.
    covariance = ((F(1, 4), F(1, 8)), (F(1, 8), F(1, 4)))
    source = (F(1), F(-1))
    polynomial, _ = matching_polynomial(covariance, source, 1)
    assert tuple(x / polynomial[0] for x in polynomial) == (
        F(1), F(0), F(0), F(0), F(1, 384)
    )
    moment = gaussian_moment_function(covariance)
    for degree in range(9):
        assert direct_source_moment(moment, source, 1, degree) == matching_source_moment(
            polynomial, F(1, 4), degree
        )
        counts["signed_source_moment_identities"] += 1
    signed_variance = direct_source_moment(moment, source, 1, 2)
    signed_fourth = direct_source_moment(moment, source, 1, 4)
    assert signed_variance == F(1, 4)
    assert signed_fourth - 3 * signed_variance**2 == F(1, 16)
    assert 3 - signed_fourth / signed_variance**2 == -1
    counts["signed_source_exact_failure"] += 1

    # Independent-site zero mass and fourth deficit, with direct binomial sums.
    for n in (1, 2, 3, 5, 11):
        variance = F(1)
        fourth = F(2 * n + 3, 2 * n + 1)
        for size in (1, 2, 3, 7):
            sum_fourth = (size * fourth + 3 * size * (size - 1) * variance**2) / size**2
            deficit = 3 - sum_fourth
            fraction = F(1, 2 * n + 1)
            effective = 3 * (1 - fraction)**2 / deficit
            assert deficit == F(4 * n, size * (2 * n + 1))
            assert effective == F(3 * size * n, 2 * n + 1)
            counts["independent_site_exact_formulas"] += 1

    script = Path(__file__).resolve()
    output = {
        "status": "PASS",
        "unit": "Ising 3.3.7",
        "batch": "007",
        "author": "radial_matching007",
        "run_utc": datetime.now(timezone.utc).isoformat(),
        "arithmetic": "fractions.Fraction; no numerical zero finding",
        "python": sys.version.split()[0],
        "script_bytes": script.stat().st_size,
        "script_sha256": sha256(script.read_bytes()).hexdigest(),
        "rational_coupling": "1/5, illustrative and not an approximation to beta_c",
        "counts": dict(sorted(counts.items())),
        "positive_source_cases": len(cases),
        "signed_failure": {
            "mgf": "exp(z^2/8) * (1 + z^4/384)",
            "variance": "1/4",
            "fourth_cumulant": "1/16",
            "normalized_fourth_deficit": "-1",
        },
        "cases": cases,
        "scope": (
            "Finite exact identity checks only. Analytic proofs establish general "
            "half-plane and variance bounds. No critical amplitude or original "
            "scaling-limit assertion; no prior checker execution."
        ),
    }
    destination = script.with_suffix(".json")
    destination.write_text(json.dumps(output, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({k: v for k, v in output.items() if k != "cases"}, indent=2))


if __name__ == "__main__":
    main()
