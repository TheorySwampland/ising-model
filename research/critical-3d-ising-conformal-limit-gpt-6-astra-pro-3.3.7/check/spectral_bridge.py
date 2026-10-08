#!/usr/bin/env python3
"""Exact finite algebra checks for work/spectral-bridge.md.

Run with uv. Only the Python standard library is used. The two-center product
calculation checks conditional polynomial algebra; its chosen means are not
claimed to form a sample of the original infinite critical Gibbs state. The
free cube has degree three, so it is used for force and generator identities,
not for the full six-neighbor lower bound.
"""

from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path
import json


def prod(values):
    out = Q(1)
    for value in values:
        out *= value
    return out


def tanh_multiple(k, theta):
    ratio = ((1 + theta) / (1 - theta)) ** k
    return (ratio - 1) / (ratio + 1)


def c5(theta):
    t = tanh_multiple(2, theta)
    return t**5 / (2 * (1 + t * t) * (1 + 3 * t * t))


def fraction_text(value):
    return str(value)


def neighbor(site):
    out = set()
    for coordinate in range(3):
        for step in (-1, 1):
            target = list(site)
            target[coordinate] += step
            out.add(tuple(target))
    return out


def walsh_check():
    state = list(product((-1, 1), repeat=6))
    rows = []
    for theta in (Q(1, 10), Q(1, 2), Q(9, 10)):
        value = [tanh_multiple(sum(s), theta) for s in state]
        computed = []
        for subset in combinations(range(6), 5):
            coefficient = sum(
                (v * prod(s[i] for i in subset) for s, v in zip(state, value)),
                Q(0),
            ) / 64
            assert coefficient == c5(theta) > 0
            computed.append(fraction_text(coefficient))
        degree_six = sum(
            (v * prod(s) for s, v in zip(state, value)), Q(0)
        ) / 64
        assert degree_six == 0
        direct_three_tanh = (
            tanh_multiple(6, theta)
            - 4 * tanh_multiple(4, theta)
            + 5 * tanh_multiple(2, theta)
        ) / 32
        assert direct_three_tanh == c5(theta)
        rows.append(
            {
                "theta_tanh_beta": fraction_text(theta),
                "c5": fraction_text(c5(theta)),
                "degree_five_coefficients_checked": len(computed),
                "degree_six_coefficient": "0",
            }
        )
    return {"states_per_parameter": 64, "parameter_count": 3, "result": rows}


def geometry_check():
    center = (0, 0, 0)
    near = neighbor(center)
    tested = 0
    max_common = 0
    for other in product(range(-4, 5), repeat=3):
        if other == center or sum(other) % 2:
            continue
        common = len(near & neighbor(other))
        assert common <= 2
        max_common = max(max_common, common)
        tested += 1
    owners = {}
    center_count = 0
    for other in product(range(-2, 3), repeat=3):
        if sum(other) % 2:
            continue
        center_count += 1
        for subset in combinations(sorted(neighbor(other)), 5):
            key = frozenset(subset)
            assert key not in owners
            owners[key] = other
    return {
        "relative_centers_checked": tested,
        "maximum_common_neighbor_count": max_common,
        "centers_for_five_set_collision_check": center_count,
        "unique_five_neighbor_sets": len(owners),
    }


def conditional_two_center_check():
    centers = ((0, 0, 0), (1, 1, 0))
    neighborhood = [neighbor(c) for c in centers]
    assert len(neighborhood[0] & neighborhood[1]) == 2
    variables = sorted(neighborhood[0] | neighborhood[1])
    index = {site: i for i, site in enumerate(variables)}
    local_neighborhood = [sorted(index[x] for x in n) for n in neighborhood]
    theta = Q(1, 2)
    center_coefficient = (Q(2), Q(-3))
    means = [Q(2 * i - 9, 12) for i in range(len(variables))]
    variances = [1 - m * m for m in means]
    selected = []
    for which, sites in enumerate(local_neighborhood):
        for subset in combinations(sites, 5):
            selected.append((which, subset))
    assert len({subset for _, subset in selected}) == 12

    rows = []
    for spin in product((-1, 1), repeat=len(variables)):
        probability = prod((1 + mean * s) / 2 for mean, s in zip(means, spin))
        value = sum((Q((i % 3) - 1) * s for i, s in enumerate(spin)), Q(0))
        value -= sum(
            (
                center_coefficient[k]
                * tanh_multiple(sum(spin[i] for i in sites), theta)
                for k, sites in enumerate(local_neighborhood)
            ),
            Q(0),
        )
        centered_product = [
            prod(spin[i] - means[i] for i in subset) for _, subset in selected
        ]
        rows.append((probability, value, centered_product))

    assert sum((p for p, _, _ in rows), Q(0)) == 1
    mean_value = sum((p * value for p, value, _ in rows), Q(0))
    variance = sum((p * (value - mean_value) ** 2 for p, value, _ in rows), Q(0))
    bessel_sum = Q(0)
    for j, (which, subset) in enumerate(selected):
        squared_norm = prod(variances[i] for i in subset)
        direct_norm = sum((p * z[j] ** 2 for p, _, z in rows), Q(0))
        direct_mean = sum((p * z[j] for p, _, z in rows), Q(0))
        assert direct_norm == squared_norm and direct_mean == 0
        coefficient = sum((p * value * z[j] for p, value, z in rows), Q(0)) / squared_norm
        assert coefficient == -center_coefficient[which] * c5(theta)
        bessel_sum += coefficient**2 * squared_norm
    assert variance >= bessel_sum > 0
    pair_tests = ((0, 1), (0, 6), (1, 9), (5, 11))
    for j, k in pair_tests:
        assert sum((p * z[j] * z[k] for p, _, z in rows), Q(0)) == 0
    return {
        "centers": centers,
        "common_neighbor_count": 2,
        "independent_variables": len(variables),
        "states": len(rows),
        "biased_means": [fraction_text(m) for m in means],
        "coefficient_checks": len(selected),
        "orthogonal_pair_checks": len(pair_tests),
        "conditional_variance": fraction_text(variance),
        "selected_bessel_sum": fraction_text(bessel_sum),
        "variance_minus_bessel_sum": fraction_text(variance - bessel_sum),
        "scope": "Biased product algebra only; no sampling of the critical Gibbs state.",
    }


def cube_check():
    vertex = list(product((0, 1), repeat=3))
    edges = [
        (i, j)
        for i, x in enumerate(vertex)
        for j, y in enumerate(vertex)
        if i < j and sum(abs(x[k] - y[k]) for k in range(3)) == 1
    ]
    neighborhood = [[j for j in range(8) if (min(i, j), max(i, j)) in edges] for i in range(8)]
    state = list(product((-1, 1), repeat=8))
    index = {spin: k for k, spin in enumerate(state)}
    theta = Q(1, 2)
    weights = [Q(3) ** sum(s[i] == s[j] for i, j in edges) for s in state]
    partition = sum(weights, Q(0))
    probability = [w / partition for w in weights]
    conditional_mean = [
        [tanh_multiple(sum(s[j] for j in neighborhood[i]), theta) for i in range(8)]
        for s in state
    ]
    local_variance = [[1 - m * m for m in row] for row in conditional_mean]
    residual = [[s[i] - conditional_mean[k][i] for i in range(8)] for k, s in enumerate(state)]
    flip = []
    for s in state:
        line = []
        for i in range(8):
            other = list(s)
            other[i] = -other[i]
            line.append(index[tuple(other)])
        flip.append(line)

    def expectation(values):
        return sum((p * value for p, value in zip(probability, values)), Q(0))

    def apply_h(values):
        return [
            sum(
                (
                    (1 - s[i] * conditional_mean[k][i])
                    * (values[k] - values[flip[k][i]])
                    / 2
                    for i in range(8)
                ),
                Q(0),
            )
            for k, s in enumerate(state)
        ]

    def difference(values, site):
        return [(values[k] - values[flip[k][site]]) / (2 * s[site]) for k, s in enumerate(state)]

    nu = [expectation([row[i] for row in local_variance]) for i in range(8)]
    covariance = [[Q(0) for _ in range(8)] for _ in range(8)]
    conditional_pair_checks = 0
    for i in range(8):
        for j in range(8):
            force_spin = expectation([residual[k][i] * s[j] for k, s in enumerate(state)])
            assert force_spin == (nu[i] if i == j else 0)
            value = expectation([row[i] * row[j] for row in residual])
            covariance[i][j] = value
            if i == j:
                assert value == nu[i]
            elif j not in neighborhood[i]:
                assert value == 0
            else:
                derivative = difference([row[j] for row in conditional_mean], i)
                predicted = -expectation([local_variance[k][i] * derivative[k] for k in range(len(state))])
                assert value == predicted < 0
            conditional_pair_checks += 1

    source_rows = []
    for coefficients in ([1, 2, 3, 4, 5, 6, 7, 8], [1, -2, 0, 3, -1, 2, 4, -3]):
        source = [sum((Q(a) * s[i] for i, a in enumerate(coefficients)), Q(0)) for s in state]
        first_force = apply_h(source)
        force_from_residual = [sum((Q(a) * row[i] for i, a in enumerate(coefficients)), Q(0)) for row in residual]
        assert first_force == force_from_residual
        second_force = apply_h(first_force)
        variance = expectation([v * v for v in source])
        first_moment = expectation([x * y for x, y in zip(source, first_force)])
        second_moment = expectation([x * x for x in first_force])
        third_moment = expectation([x * y for x, y in zip(first_force, second_force)])
        assert first_moment == sum((Q(a) ** 2 * nu[i] for i, a in enumerate(coefficients)), Q(0))
        assert second_moment == sum((Q(a) * Q(b) * covariance[i][j] for i, a in enumerate(coefficients) for j, b in enumerate(coefficients)), Q(0))
        force_derivative = [difference(first_force, i) for i in range(8)]
        third_by_form = sum((expectation([local_variance[k][i] * force_derivative[i][k] ** 2 for k in range(len(state))]) for i in range(8)), Q(0))
        assert third_moment == third_by_form
        assert third_moment <= (1 + 3 * theta) ** 2 * sum(Q(a) ** 2 for a in coefficients)
        gamma = [sum((Q(a) ** 2 * (1 - s[i] * conditional_mean[k][i]) for i, a in enumerate(coefficients)), Q(0)) for k, s in enumerate(state)]
        cubic_pairing = expectation([force * spin_source**3 for force, spin_source in zip(first_force, source)])
        cubic_predicted = 3 * expectation([g * v**2 for g, v in zip(gamma, source)]) - 2 * sum((Q(a) ** 4 * nu[i] for i, a in enumerate(coefficients)), Q(0))
        assert cubic_pairing == cubic_predicted
        source_rows.append(
            {
                "coefficients": coefficients,
                "source_variance": fraction_text(variance),
                "normalized_first_spectral_moment": fraction_text(first_moment / variance),
                "normalized_second_spectral_moment": fraction_text(second_moment / variance),
                "normalized_third_spectral_moment": fraction_text(third_moment / variance),
                "normalized_cubic_force_pairing": fraction_text(cubic_pairing / variance**2),
                "cubic_jump_correction": fraction_text(2 * sum((Q(a) ** 4 * nu[i] for i, a in enumerate(coefficients)), Q(0)) / variance**2),
            }
        )
    return {
        "vertices": 8,
        "edges": len(edges),
        "states": len(state),
        "theta_tanh_beta": fraction_text(theta),
        "force_spin_and_force_force_pair_checks": conditional_pair_checks,
        "source_count": len(source_rows),
        "source_result": source_rows,
        "scope": "Free degree-three cube; six-neighbor lower bound is not asserted here.",
    }


def main():
    result = {
        "unit": "Ising 3.3.7",
        "batch": "004",
        "status": "PASS",
        "arithmetic": "fractions.Fraction; no floating point",
        "walsh": walsh_check(),
        "geometry": geometry_check(),
        "biased_conditional_component": conditional_two_center_check(),
        "finite_generator": cube_check(),
        "proof_boundary": "Finite algebra checks only. Infinite-volume passage, critical self-averaging, and spectral asymptotics are proved in work/spectral-bridge.md.",
    }
    destination = Path(__file__).with_suffix(".json")
    destination.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({"status": result["status"], "output": str(destination), "walsh_states": 3 * 64, "two_center_states": 1024, "cube_states": 256, "degree_five_coefficients_checked": 18 + 12, "generator_source_count": 2}, ensure_ascii=False))


if __name__ == "__main__":
    main()
