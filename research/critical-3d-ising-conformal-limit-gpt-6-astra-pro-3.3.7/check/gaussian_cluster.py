"""Exact finite identities for batch006 Gaussian sign cluster / radial pinning.

All arithmetic is rational. This is not a numerical scaling-limit calculation.
Run from any directory; output is written next to this script.
"""

from collections import defaultdict
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
import json
from pathlib import Path


def invert(matrix):
    n = len(matrix)
    a = [
        list(map(F, row)) + [F(i == j) for j in range(n)]
        for i, row in enumerate(matrix)
    ]
    for j in range(n):
        pivot = next(i for i in range(j, n) if a[i][j])
        a[j], a[pivot] = a[pivot], a[j]
        a[j] = [v / a[j][j] for v in a[j]]
        for i in range(n):
            if i != j:
                multiple = a[i][j]
                a[i] = [x - multiple * y for x, y in zip(a[i], a[j])]
    return [row[n:] for row in a]


def dot(x, y):
    return sum((a * b for a, b in zip(x, y)), F(0))


def mv(matrix, x):
    return [dot(row, x) for row in matrix]


def color_law(partition_law, n):
    law = defaultdict(F)
    for partition, prob in partition_law:
        for color in product((-1, 1), repeat=len(partition)):
            spin = [0] * n
            for block, value in zip(partition, color):
                for vertex in block:
                    spin[vertex] = value
            law[tuple(spin)] += prob / 2 ** len(partition)
    return dict(law)


def partition_stat(partition_law):
    mean_s2 = mean_s4 = mean_s2_square = F(0)
    for partition, probability in partition_law:
        s2 = sum(len(block) ** 2 for block in partition)
        s4 = sum(len(block) ** 4 for block in partition)
        mean_s2 += probability * s2
        mean_s4 += probability * s4
        mean_s2_square += probability * s2 * s2
    return {
        "E_S2": mean_s2,
        "E_S4": mean_s4,
        "Var_S2": mean_s2_square - mean_s2 * mean_s2,
    }


def normal_even(n):
    assert n % 2 == 0
    result = 1
    for j in range(1, n, 2):
        result *= j
    return F(result)


def log_even(n):
    """Return (coefficient of E log|Z|, rational remainder)."""
    assert n % 2 == 0
    coefficient, remainder = F(1), F(0)
    for j in range(2, n + 1, 2):
        coefficient *= j - 1
        remainder = (j - 1) * remainder + normal_even(j - 2)
    return coefficient, remainder


def poly_add(a, b):
    c = [F(0)] * max(len(a), len(b))
    for i, x in enumerate(a):
        c[i] += x
    for i, x in enumerate(b):
        c[i] += x
    return c


def hermite(n):
    previous, current = [F(1)], [F(0), F(1)]
    if n == 0:
        return previous
    for j in range(1, n):
        previous, current = current, poly_add(
            [F(0)] + current, [-j * x for x in previous]
        )
    return current


def integrate_log(poly):
    coefficient = remainder = F(0)
    for n, a in enumerate(poly):
        if n % 2 == 0:
            c, r = log_even(n)
            coefficient += a * c
            remainder += a * r
    return coefficient, remainder


def integrate_normal(poly):
    return sum(
        (a * normal_even(n) for n, a in enumerate(poly) if n % 2 == 0),
        F(0),
    )


def evaluate(poly, t):
    answer = F(0)
    for c in reversed(poly):
        answer = answer * t + c
    return answer


def derivative(poly):
    return [j * poly[j] for j in range(1, len(poly))]


def main():
    counts = {}
    covariance = [
        [F(1), F(1, 2), F(1, 4)],
        [F(1, 2), F(1), F(1, 2)],
        [F(1, 4), F(1, 2), F(1)],
    ]
    precision = [
        [F(4, 3), -F(2, 3), F(0)],
        [-F(2, 3), F(5, 3), -F(2, 3)],
        [F(0), -F(2, 3), F(4, 3)],
    ]
    assert invert(covariance) == precision
    assert invert(precision) == covariance
    assert covariance[0][2] - covariance[0][1] * covariance[1][2] == 0
    assert F(1, 8) - F(1, 9) == F(1, 72)
    counts["chain_matrix_and_conditional_gaussian_identity"] = 4

    singleton = ((0,), (1,), (2,))
    law_a = [(((0, 1, 2),), F(1, 4)), (singleton, F(3, 4))]
    law_b = [
        (((0, 1), (2,)), F(1, 4)),
        (((0, 2), (1,)), F(1, 4)),
        (((0,), (1, 2)), F(1, 4)),
        (singleton, F(1, 4)),
    ]
    colored_a = color_law(law_a, 3)
    colored_b = color_law(law_b, 3)
    assert colored_a == colored_b
    assert sum(colored_a.values(), F(0)) == 1
    moment2 = sum((p * sum(spin) ** 2 for spin, p in colored_a.items()), F(0))
    moment4 = sum((p * sum(spin) ** 4 for spin, p in colored_a.items()), F(0))
    assert (moment2, moment4) == (F(9, 2), F(36))
    stats_a, stats_b = partition_stat(law_a), partition_stat(law_b)
    assert stats_a["E_S4"] == F(45, 2)
    assert stats_b["E_S4"] == F(27, 2)
    for stats in (stats_a, stats_b):
        assert stats["E_S2"] == moment2
        assert (
            2 * stats["E_S4"] - 3 * stats["Var_S2"]
            == 3 * moment2 * moment2 - moment4
        )
    counts["color_pattern_equalities"] = len(colored_a)
    counts["cluster_moment_identities"] = 6

    # A free Ising path has conditionally independent endpoint signs for every
    # edge coupling. Rational tanh couplings make the full check exact.
    path_checks = 0
    for u, v in ((F(1, 4), F(2, 5)), (F(2, 3), F(3, 4)), (F(0), F(4, 5))):
        weights = {
            spin: (1 + u * spin[0] * spin[1]) * (1 + v * spin[1] * spin[2])
            for spin in product((-1, 1), repeat=3)
        }
        for middle in (-1, 1):
            subset = {spin: p for spin, p in weights.items() if spin[1] == middle}
            total = sum(subset.values(), F(0))
            e1 = sum((p * spin[0] for spin, p in subset.items()), F(0)) / total
            e3 = sum((p * spin[2] for spin, p in subset.items()), F(0)) / total
            e13 = sum(
                (p * spin[0] * spin[2] for spin, p in subset.items()), F(0)
            ) / total
            assert e13 == e1 * e3
            path_checks += 1
    counts["ising_path_screening"] = path_checks

    hermite_values = {}
    for degree, expected in ((2, F(1)), (4, -F(2)), (6, F(8)), (8, -F(48))):
        value = integrate_log(hermite(degree))
        assert value == (F(0), expected)
        hermite_values[str(degree)] = expected
    counts["log_radial_hermite_identities"] = 4

    projection_checks = 0
    for b in (
        (F(1), F(1), F(1)),
        (F(1), -F(2), F(1)),
        (F(2), F(0), -F(1)),
        (F(1, 3), F(2, 5), -F(7, 4)),
    ):
        gb = mv(covariance, b)
        variance = dot(b, gb)
        assert variance > 0
        total_response = F(0)
        for c in gb:
            residual = variance - c * c  # all diagonal variances are 1
            assert residual >= 0
            # Conditional fourth Wick polynomial, computed via the independent
            # regression residual, rather than inserted as a Hermite identity.
            conditional = [
                3 * residual * residual - 6 * variance * residual + 3 * variance**2,
                F(0),
                6 * c * c * residual - 6 * variance * c * c,
                F(0),
                c**4,
            ]
            assert conditional == [c**4 * x for x in hermite(4)]
            log_integral = integrate_log(conditional)
            assert log_integral == (F(0), -2 * c**4)
            # Every diagonal quadratic counterterm gives zero contribution.
            assert integrate_normal([F(0), F(0)] + conditional) == 0
            total_response -= log_integral[1]
            projection_checks += 1
        assert total_response == 2 * sum((x**4 for x in gb), F(0))
    counts["gaussian_regression_and_quadratic_counterterm"] = projection_checks

    m2, m4, m6 = F(1, 2), F(3, 4), F(15, 8)
    assert m2 / 2 == F(1, 4)
    assert m4 / 3 == F(1, 4)
    assert -m4 / 4 + m6 / 18 == -F(1, 12)
    counts["laplace_first_correction"] = 3

    graphs = [
        (3, {(0, 1): F(2, 5), (1, 2): F(3, 7)}),
        (3, {(0, 1): F(1, 5), (1, 2): F(2, 7), (0, 2): F(3, 8)}),
        (4, {(0, 1): F(1, 6), (1, 2): F(2, 9),
             (2, 3): F(1, 4), (0, 3): F(3, 11)}),
        (7, {(0, j): F(j, 30) for j in range(1, 7)}),
    ]
    correction_checks = 0
    for n, edges in graphs:
        diagonal = [F(4 + i, 2) for i in range(n)]
        neighbors = [[] for _ in range(n)]
        for (i, j), coupling in edges.items():
            neighbors[i].append((j, coupling))
            neighbors[j].append((i, coupling))
        difference = None
        for spin in product((-1, 1), repeat=n):
            star_energy = [
                sum((j * spin[x] * spin[y] for y, j in neighbors[x]), F(0))
                for x in range(n)
            ]
            radial_correction = sum(
                ((e - d) ** 2 + (e - d) - d for e, d in zip(star_energy, diagonal)),
                F(0),
            ) / 4 - F(n, 12)
            predicted = sum(
                (j * (1 - diagonal[x] - diagonal[y]) * spin[x] * spin[y] / 2
                 for (x, y), j in edges.items()),
                F(0),
            )
            for neighbors_x in neighbors:
                for i, (y, jy) in enumerate(neighbors_x):
                    for z, jz in neighbors_x[i + 1:]:
                        predicted += jy * jz * spin[y] * spin[z] / 2
            current_difference = radial_correction - predicted
            if difference is None:
                difference = current_difference
            assert current_difference == difference
            correction_checks += 1
    counts["hard_pinning_interaction_patterns"] = correction_checks

    numerator = [F(0), F(320002), F(6404), F(34)]
    denominator = [F(160801), F(164811), F(4035), F(25)]
    for t in (F(1), F(2), F(10), F(100), F(1000)):
        v1, v2 = (t + 1) / (t + 1), (t + 1) / (t + 100)
        direct = 2 * t / (t + 1) * (16 * v1**2 + v2**2) / (4 * v1 + v2)**2
        assert direct == evaluate(numerator, t) / evaluate(denominator, t)
    t = F(100)
    derivative_at_100 = (
        evaluate(derivative(numerator), t) * evaluate(denominator, t)
        - evaluate(numerator, t) * evaluate(derivative(denominator), t)
    ) / evaluate(denominator, t)**2
    assert derivative_at_100 < 0
    infinity_value = numerator[-1] / denominator[-1]
    infinity_first = (
        numerator[-2] * denominator[-1] - numerator[-1] * denominator[-2]
    ) / denominator[-1]**2
    assert (infinity_value, infinity_first) == (F(34, 25), F(4582, 125))
    counts["independent_site_pinning_formula"] = 7

    def rationalize(value):
        if isinstance(value, F):
            return str(value)
        if isinstance(value, dict):
            return {k: rationalize(v) for k, v in value.items()}
        if isinstance(value, list):
            return [rationalize(v) for v in value]
        return value

    result = rationalize({
        "status": "PASS",
        "unit": "Ising 3.3.7",
        "batch": "006",
        "arithmetic": "Python standard-library Fraction only; no sampling",
        "scope": (
            "Finite algebraic identities only. No critical beta value, "
            "continuum-limit test, Gaussian sign-cluster continuum theorem, "
            "or pinning monotonicity is inferred."
        ),
        "check_count": counts,
        "partition_A": stats_a,
        "partition_B": stats_b,
        "colored_source_moment_2": moment2,
        "colored_source_moment_4": moment4,
        "log_radial_Hermite_integral": hermite_values,
        "normalized_pinning_derivative_at_100": derivative_at_100,
        "normalized_pinning_infinity": infinity_value,
        "normalized_pinning_first_asymptotic": infinity_first,
        "script_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
    })
    destination = Path(__file__).with_suffix(".json")
    destination.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({"status": result["status"], "check_count": counts}, ensure_ascii=False))


if __name__ == "__main__":
    main()
