#!/usr/bin/env python3
"""Exact finite algebra for the trajectory-information/source gap.

No Gaussian quadrature or scaling assertion is made.  The infinite-time
integrals are proved analytically in the companion manuscript.
"""

from fractions import Fraction as Q
from itertools import product
import json


checks = 0


def equal(actual, expected, label):
    global checks
    checks += 1
    if actual != expected:
        raise AssertionError((label, str(actual), str(expected)))


def law(means):
    states = []
    for spin in product((-1, 1), repeat=len(means)):
        weight = Q(1)
        for x, m in zip(spin, means):
            weight *= (1 + m * x) / 2
        states.append((spin, weight))
    equal(sum(p for _, p in states), Q(1), "probability normalization")
    return states


def expectation(states, function):
    return sum((p * function(spin) for spin, p in states), Q(0))


def moments(states, n):
    mean_x = expectation(states, sum)
    means = [expectation(states, lambda s, i=i: s[i]) for i in range(n)]
    covariance = [
        expectation(states, lambda s, i=i: sum(s) * s[i])
        - mean_x * means[i]
        for i in range(n)
    ]
    return mean_x, means, covariance


native_rows = []
posterior_rows = []
for n in (1, 2, 4, 6):
    zero_law = law([Q(0)] * n)
    variance = expectation(zero_law, lambda s: sum(s) ** 2)
    fourth = expectation(zero_law, lambda s: sum(s) ** 4)
    cumulant = fourth - 3 * variance**2
    equal(variance, Q(n), "original variance")
    equal(cumulant, Q(-2 * n), "original fourth cumulant")
    equal(-cumulant / (2 * variance**2), Q(1, n), "original defect")
    endpoint_mass = Q(0)
    for i in range(n):
        equal(
            expectation(zero_law, lambda s, i=i: sum(s) * s[i]),
            Q(1),
            "original source potential and lambda",
        )
        for j in range(n):
            correlation = expectation(
                zero_law, lambda s, i=i, j=j: s[i] * s[j]
            )
            equal(correlation, Q(int(i == j)), "original pair covariance")
            mass = correlation / variance
            equal(mass, Q(int(i == j), n), "ordered endpoint probability")
            endpoint_mass += mass
    equal(endpoint_mass, Q(1), "ordered endpoint normalization")
    native_rows.append(
        {
            "n": n,
            "variance": str(variance),
            "fourth_cumulant": str(cumulant),
            "delta": str(Q(1, n)),
            "lambda": "1",
            "all_rates": "1",
            "root_probability": str(Q(1, n)),
            "native_law": "S={I}; only diagonal endpoints have mass; the edgeless current is uniquely zero",
        }
    )

    profiles = [
        ("zero", [Q(0)] * n),
        ("mixed_thirds", [Q((i % 3) - 1, 3) for i in range(n)]),
        ("alternating", [Q((-1) ** i * (i + 1), n + 2) for i in range(n)]),
    ]
    for name, means in profiles:
        states = law(means)
        mean_x, observed_means, covariance = moments(states, n)
        nu = [1 - m * m for m in means]
        equal(mean_x, sum(means), "posterior source mean")
        for i in range(n):
            equal(observed_means[i], means[i], "posterior coordinate mean")
            equal(covariance[i], nu[i], "posterior source covariance")

        j_total = b_total = trace_total = cross_total = Q(0)
        for root in range(n):
            j = b = trace = cross = drift_square_difference = beta_square = Q(0)
            for pin in (-1, 1):
                mass = sum(p for s, p in states if s[root] == pin)
                conditioned = [(s, p / mass) for s, p in states if s[root] == pin]
                pin_mean_x, pin_means, pin_covariance = moments(conditioned, n)
                z = pin_mean_x - mean_x
                d = [x - y for x, y in zip(pin_means, means)]
                beta = sum(c * di for c, di in zip(covariance, d))
                equal(z, Q(pin) - means[root], "source hard-posterior difference")
                for i in range(n):
                    equal(d[i], Q(pin) - means[root] if i == root else Q(0), "coordinate hard difference")
                    equal(pin_covariance[i], Q(0) if i == root else nu[i], "hard covariance")
                j += mass * z * z
                b += mass * sum((a - c) ** 2 for a, c in zip(pin_covariance, covariance))
                trace += mass * sum(di * di for di in d)
                cross += mass * z * beta
                beta_square += mass * beta * beta
                drift_square_difference += mass * (
                    sum(a * a for a in pin_covariance)
                    - sum(c * c for c in covariance)
                )
            equal(j, nu[root], "root source gain")
            equal(trace, nu[root], "root microscopic trace")
            equal(b, nu[root] ** 2, "root covariance discrepancy")
            equal(cross, nu[root] ** 2, "root source-drift cross term")
            equal(beta_square, nu[root] ** 3, "root squared drift")
            equal(drift_square_difference, -nu[root] ** 2, "difference of squared covariances")
            equal(b - 2 * cross, drift_square_difference, "two-filtration identity")
            j_total += j / n
            b_total += b / n
            trace_total += trace / n
            cross_total += cross / n

        equal(j_total, sum(nu) / n, "uniform original-root average")
        equal(b_total, sum(x * x for x in nu) / n, "uniform covariance-square average")
        equal(trace_total, n * (j_total / n), "trace versus variance-normalized source gain")
        equal(cross_total, b_total, "averaged drift cross term")
        for m, v in zip(means, nu):
            entropy_second_derivative = -1 / v
            equal(v * v * entropy_second_derivative / 2, -v / 2, "binary entropy generator")
            equal(v * v * Q(-2) / 2, -v * v, "scalar variance generator")
        posterior_rows.append(
            {
                "n": n,
                "profile": name,
                "means": [str(m) for m in means],
                "normalized_source_gain": str(j_total / n),
                "normalized_covariance_discrepancy": str(b_total / n),
                "microscopic_trace": str(trace_total),
                "trace_to_normalized_source_gain_ratio": str(trace_total / (j_total / n)),
                "normalized_drift_cross_term": str(cross_total / n),
            }
        )


print(
    json.dumps(
        {
            "status": "PASS",
            "arithmetic": "fractions.Fraction only; no floating point",
            "exact_equality_checks": checks,
            "native_source_models": native_rows,
            "posterior_fixtures": posterior_rows,
            "analytic_integrals_not_numerical_tests": {
                "microscopic_trace": "2 log(2)",
                "normalized_source_covariance_discrepancy": "1/n",
                "normalized_source_gain": "2 log(2)/n",
                "justification": "scalar filtering generator identities plus almost-sure spin recovery; see TI17-TI19",
            },
            "scope": "Finite edgeless original-native benchmark. No Gaussian quadrature, critical 3D computation, current-count truncation, or scaling-limit test.",
        },
        indent=2,
        sort_keys=True,
    )
)
