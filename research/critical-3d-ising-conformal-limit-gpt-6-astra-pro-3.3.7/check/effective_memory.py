"""Exact finite calibration for EM score calculus and orthogonal memory.

This is not a simulation of the critical cubic state.  It tests new finite
identities, without rerunning the previous batch's Walsh or spectral checks.
Run with uv run --no-project --python "$CODEX_PRIMARY_RUNTIME_PYTHON" python ...
"""

from __future__ import annotations

from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import comb
from pathlib import Path
import json


def dot(a, b):
    return sum((x * y for x, y in zip(a, b)), F(0))


def matvec(matrix, vector):
    return [dot(row, vector) for row in matrix]


def solve(matrix, rhs):
    n = len(rhs)
    aug = [list(row) + [rhs[i]] for i, row in enumerate(matrix)]
    for col in range(n):
        pivot = next(i for i in range(col, n) if aug[i][col])
        aug[col], aug[pivot] = aug[pivot], aug[col]
        scale = aug[col][col]
        aug[col] = [x / scale for x in aug[col]]
        for row in range(n):
            if row == col or not aug[row][col]:
                continue
            scale = aug[row][col]
            aug[row] = [x - scale * y for x, y in zip(aug[row], aug[col])]
    return [row[-1] for row in aug]


class Model:
    def __init__(self, n, edges, theta):
        self.n = n
        self.states = list(product((-1, 1), repeat=n))
        self.lookup = {state: i for i, state in enumerate(self.states)}
        self.edges = list(edges)
        self.theta = theta
        self.neighbors = [[] for _ in range(n)]
        for i, j in self.edges:
            self.neighbors[i].append(j)
            self.neighbors[j].append(i)
        raw = []
        for state in self.states:
            weight = F(1)
            for i, j in self.edges:
                weight *= 1 + theta * state[i] * state[j]
            raw.append(weight)
        total = sum(raw)
        self.prob = [p / total for p in raw]
        self.means = []
        self.flips = []
        self.H = [[F(0) for _ in self.states] for _ in self.states]
        for index, state in enumerate(self.states):
            means, flips = [], []
            for site in range(n):
                plus, minus = F(1), F(1)
                for neighbor in self.neighbors[site]:
                    plus *= 1 + theta * state[neighbor]
                    minus *= 1 - theta * state[neighbor]
                mean = (plus - minus) / (plus + minus)
                means.append(mean)
                new_state = list(state)
                new_state[site] *= -1
                target = self.lookup[tuple(new_state)]
                flips.append(target)
                rate = (1 - state[site] * mean) / 2
                self.H[index][index] += rate
                self.H[index][target] -= rate
            self.means.append(means)
            self.flips.append(flips)

    def expect(self, values):
        return dot(self.prob, values)

    def inner(self, left, right):
        return self.expect([x * y for x, y in zip(left, right)])

    def source(self, coefficients):
        return [dot(coefficients, state) for state in self.states]

    def delta(self, values, state_index, site):
        state = self.states[state_index]
        return F(state[site], 2) * (
            values[state_index] - values[self.flips[state_index][site]]
        )

    def gamma_from_linear(self, coefficients, values):
        result = []
        for index, state in enumerate(self.states):
            result.append(
                sum(
                    (
                        coefficients[site]
                        * (1 - state[site] * self.means[index][site])
                        * self.delta(values, index, site)
                        for site in range(self.n)
                    ),
                    F(0),
                )
            )
        return result


def fraction_text(value):
    return f"{value.numerator}/{value.denominator}"


def score_checks(model, b, a, counters):
    A = model.source(b)
    X = matvec(model.H, A)
    Y = model.source(a)
    force_series = [
        sum(
            (
                b[site] * (state[site] - model.means[index][site])
                for site in range(model.n)
            ),
            F(0),
        )
        for index, state in enumerate(model.states)
    ]
    assert X == force_series
    counters["new_force_representation_instances"] += 1
    J = model.gamma_from_linear(b, X)
    assert model.expect(J) == model.inner(X, X)
    counters["cross_gamma_mean_instances"] += 1
    for k in range(5):
        for ell in range(4):
            P = [x**k * y**ell for x, y in zip(X, Y)]
            rhs = model.expect(model.gamma_from_linear(b, P))
            assert model.inner(X, P) == rhs
            counters["score_polynomial_identities"] += 1
            for state_index in range(len(model.states)):
                for site in range(model.n):
                    g = model.delta(X, state_index, site)
                    q = a[site]
                    spin = model.states[state_index][site]
                    x_bar = X[state_index] - spin * g
                    y_bar = Y[state_index] - spin * q
                    expansion = sum(
                        (
                            F(comb(k, u) * comb(ell, v))
                            * x_bar ** (k - u)
                            * y_bar ** (ell - v)
                            * g**u
                            * q**v
                            for u in range(k + 1)
                            for v in range(ell + 1)
                            if (u + v) % 2
                        ),
                        F(0),
                    )
                    assert model.delta(P, state_index, site) == expansion
                    counters["endpoint_polynomial_expansions"] += 1


def memory_checks(model, coefficients, counters):
    y = model.source(coefficients)
    variance = model.inner(y, y)
    Hy = matvec(model.H, y)
    d = model.inner(y, Hy) / variance
    r = [u - d * v for u, v in zip(Hy, y)]
    assert model.inner(y, r) == 0
    assert model.expect(r) == 0
    n = len(y)
    K = [
        [
            model.H[i][j]
            - y[i] * model.prob[j] * Hy[j] / variance
            - Hy[i] * model.prob[j] * y[j] / variance
            + d * y[i] * model.prob[j] * y[j] / variance
            for j in range(n)
        ]
        for i in range(n)
    ]
    assert all(z == 0 for z in matvec(K, y))
    v = model.inner(r, r) / variance
    xi = model.inner(r, matvec(K, r)) / variance
    assert v > 0 and xi >= 0
    for s in (F(1, 5), F(1), F(3)):
        shifted_H = [
            [model.H[i][j] + (s if i == j else 0) for j in range(n)]
            for i in range(n)
        ]
        shifted_K = [
            [K[i][j] + (s if i == j else 0) for j in range(n)]
            for i in range(n)
        ]
        R = model.inner(y, solve(shifted_H, y)) / variance
        M = model.inner(r, solve(shifted_K, r)) / variance
        assert R * (s + d - M) == 1
        assert 0 < M < d
        assert M >= v * v / (s * v + xi)
        counters["schur_complement_values"] += 1
        counters["memory_positivity_values"] += 1
        counters["memory_cauchy_values"] += 1
    rho_derivatives = []
    memory_derivatives = []
    hy, kr = y, r
    for degree in range(7):
        rho_derivatives.append(
            (-1) ** degree * model.inner(y, hy) / variance
        )
        memory_derivatives.append(
            (-1) ** degree * model.inner(r, kr) / variance
        )
        hy = matvec(model.H, hy)
        kr = matvec(K, kr)
    assert rho_derivatives[1] == -d
    for degree in range(1, 6):
        rhs = -d * rho_derivatives[degree] + sum(
            memory_derivatives[j] * rho_derivatives[degree - 1 - j]
            for j in range(degree)
        )
        assert rho_derivatives[degree + 1] == rhs
        counters["mori_taylor_identities"] += 1


def main():
    counters = {
        "new_force_representation_instances": 0,
        "cross_gamma_mean_instances": 0,
        "score_polynomial_identities": 0,
        "endpoint_polynomial_expansions": 0,
        "schur_complement_values": 0,
        "memory_positivity_values": 0,
        "memory_cauchy_values": 0,
        "mori_taylor_identities": 0,
        "negative_cross_gamma_configurations": 0,
    }
    models = [
        (
            "three_site_path",
            Model(3, [(0, 1), (1, 2)], F(1, 2)),
            [
                [F(1, 3), F(2, 3), F(1, 3)],
                [F(1, 5), F(-2, 5), F(3, 5)],
            ],
            [F(1, 2), F(-1, 4), F(1, 4)],
        ),
        (
            "four_site_cycle",
            Model(4, [(0, 1), (1, 2), (2, 3), (3, 0)], F(2, 3)),
            [
                [F(i, 7) for i in range(1, 5)],
                [F(1, 5), F(-2, 5), F(3, 5), F(-4, 5)],
            ],
            [F(1, 6), F(1, 6), F(-1, 6), F(1, 3)],
        ),
    ]
    for _, model, sources, probe in models:
        for source in sources:
            score_checks(model, source, probe, counters)
            memory_checks(model, source, counters)

    star = Model(7, [(0, j) for j in range(1, 7)], F(4, 5))
    star_coefficients = [F(1)] * 7
    star_A = star.source(star_coefficients)
    star_X = matvec(star.H, star_A)
    star_J = star.gamma_from_linear(star_coefficients, star_X)
    selected = (1, 1, 1, 1, -1, -1, -1)
    witness = star_J[star.lookup[selected]]
    assert witness == -F(149, 205)
    counters["negative_cross_gamma_configurations"] += 1
    result = {
        "status": "PASS",
        "arithmetic": "fractions.Fraction only",
        "checker_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "counts": counters,
        "graphs": [
            {
                "name": name,
                "vertices": model.n,
                "states": len(model.states),
                "tanh_coupling": fraction_text(model.theta),
                "source_count": len(sources),
            }
            for name, model, sources, _ in models
        ],
        "signed_cross_gamma_witness": {
            "graph": "six_leaf_star",
            "tanh_coupling": "4/5",
            "source_coefficients": "one at all seven vertices",
            "configuration_center_then_leaves": selected,
            "Gamma_A_HA": fraction_text(witness),
        },
        "scope": (
            "Finite exact score/endpoint, Schur-complement and Taylor identities. "
            "No critical-temperature estimate, asymptotic simulation, CLT proof, "
            "or full-six-neighbor coercivity test is claimed. "
            "The global exponential bound and every limit are analytic."
        ),
    }
    output = Path(__file__).with_suffix(".json")
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": result["status"], "counts": counters}, indent=2))


if __name__ == "__main__":
    main()
