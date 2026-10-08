"""New exact checks for loop-action-response.md; standard library only.

Run with uv run --no-project python check/loop_action_response.py.
The checks concern finite conditional algebra and the explicit bare tensor.
They do not test a critical exponent or a continuum stress limit.
"""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path
from random import Random
import json


STATES = tuple(product((-1, 1), repeat=4))


def energy(A, s):
    return sum(s[k] * s[(k + 1) % 4] + A[k] * s[k] for k in range(4))


def tangent(A, s):
    return sum(A[k] * (s[(k + 1) % 4] - s[(k - 1) % 4]) for k in range(4))


def cs(x, n):
    return (x ** n + x ** (-n)) / 2


def sn(x, n):
    return (x ** n - x ** (-n)) / 2


def conditional_projection(A, x=Q(2)):
    weights = {s: x ** (energy(A, s) // 2) for s in STATES}
    Z = sum(weights.values())
    direct = sum(weights[s] * tangent(A, s) for s in STATES) / Z
    q, r = A[0] - A[2], A[1] - A[3]
    formula = 16 * (
        q * sn(x, r // 2) * cs(x, A[0] // 2) * cs(x, A[2] // 2)
        - r * sn(x, q // 2) * cs(x, A[1] // 2) * cs(x, A[3] // 2)
    ) / Z
    assert direct == formula
    return direct


def local_checks():
    fields = tuple(product((-4, -2, 0, 2, 4), repeat=4))
    values = {A: conditional_projection(A) for A in fields}
    for A, value in values.items():
        assert values[A[1:] + A[:1]] == value
        assert values[(A[0], A[3], A[2], A[1])] == -value
        assert values[tuple(-z for z in A)] == value
    witness = (4, 2, 0, 0)
    numerator, denominator = defaultdict(int), defaultdict(int)
    for s in STATES:
        power = energy(witness, s) // 2
        numerator[power] += tangent(witness, s)
        denominator[power] += 1
    numerator = {k: v for k, v in numerator.items() if v}
    assert numerator == {-3: -8, -1: 24, 1: -24, 3: 8}
    assert dict(denominator) == {-3: 4, -1: 5, 1: 3, 3: 3, 5: 1}
    assert values[witness] == Q(27, 65)

    # All cyclic averages of degree-two monomials in four group sums are
    # reflection even. Group-internal averaging and spin parity are analytic.
    quadratic_orbits = 0
    for i in range(4):
        for j in range(i, 4):
            powers = tuple((k == i) + (k == j) for k in range(4))
            orbit = {powers[r:] + powers[:r] for r in range(4)}
            reflected = {(p[0], p[3], p[2], p[1]) for p in orbit}
            assert reflected == orbit
            quadratic_orbits += 1

    # Actual convex path at beta=2 log 2: quarter parameters have rational
    # weights. Endpoints agree, while a specified intermediate normalizer differs.
    path_checks = 0
    path_values = {}
    for direction in (-1, 1):
        path = []
        for t in (Q(0), Q(1, 4), Q(1, 2), Q(3, 4), Q(1)):
            Z = Q(0)
            for s in STATES:
                e0 = energy(witness, s)
                delta = sum(witness[k] * (s[(k + direction) % 4] - s[k]) for k in range(4))
                exponent = 2 * (e0 + t * delta)
                assert exponent.denominator == 1
                Z += Q(2) ** int(exponent)
            path.append(Z)
            path_checks += 1
        assert path[0] == path[-1]
        assert path[2] != path[0]
        path_values[str(direction)] = [str(z / path[0]) for z in path]
    return {
        "conditional_projection_formulas": len(fields),
        "dihedral_and_spin_parity_checks": 3 * len(fields),
        "quadratic_cyclic_orbit_checks": quadratic_orbits,
        "convex_path_normalizer_checks": path_checks,
        "witness_C_over_beta_at_exp_2beta_2": str(values[witness]),
        "witness_numerator_laurent": dict(sorted(numerator.items())),
        "witness_denominator_laurent": dict(sorted(denominator.items())),
        "normalizer_path_at_beta_2_log_2": path_values,
    }


def tensor_checks():
    side = 5
    vertices = tuple(product(range(side), repeat=3))
    rng = Random(33010)

    def shift(x, axis, distance=1):
        y = list(x)
        y[axis] = (y[axis] + distance) % side
        return tuple(y)

    count = 0
    divergence_checks = 0
    for i, j in combinations(range(3), 2):
        for trial in range(8):
            spin = {x: rng.choice((-1, 1)) for x in vertices}
            h = {x: rng.randrange(-3, 4) for x in vertices}
            J = {x: [0, 0, 0] for x in vertices}
            for x in vertices:
                J[x][i] = h[x] - h[shift(x, j, -1)]
                J[x][j] = -h[x] + h[shift(x, i, -1)]
            Nspin = {
                x: sum(spin[shift(x, k, direction)]
                       for k in range(3) for direction in (-1, 1))
                for x in vertices
            }
            local_D = 0
            for x in vertices:
                p = (x, shift(x, i), shift(shift(x, i), j), shift(x, j))
                core = set(p)
                fields = [
                    sum(spin[shift(z, k, direction)]
                        for k in range(3) for direction in (-1, 1)
                        if shift(z, k, direction) not in core)
                    for z in p
                ]
                local_D += h[x] * sum(
                    fields[k] * (spin[p[(k + 1) % 4]] - spin[p[(k - 1) % 4]])
                    for k in range(4))
            flow_D = sum(
                J[x][k] * (Nspin[x] * spin[shift(x, k)]
                            - Nspin[shift(x, k)] * spin[x])
                for x in vertices for k in range(3))
            assert local_D == flow_D
            twice_tensor = 0
            for x in vertices:
                diag = [J[x][k] - J[shift(x, k, -1)][k] for k in range(3)]
                assert sum(diag) == 0
                divergence_checks += 1
                for k in range(3):
                    twice_tensor += diag[k] * (
                        1 - spin[shift(x, k, -1)] * spin[shift(x, k)])
                for k, ell in combinations(range(3), 2):
                    strain = (J[shift(x, k)][ell] - J[x][ell]
                              + J[shift(x, ell)][k] - J[x][k])
                    twice_tensor += strain * (
                        spin[shift(x, k)] * spin[shift(x, ell)]
                        - spin[x] * spin[shift(shift(x, k), ell)])
            # beta and a cancel here. This is D_a + T^0(e^a) = 0.
            assert local_D + twice_tensor == 0
            count += 1
    return {
        "periodic_side": side,
        "independent_local_energy_flow_and_tensor_checks": count,
        "pointwise_discrete_divergence_checks": divergence_checks,
        "random_seed": 33010,
        "comment": "Exact integers; fixed configurations are algebra checks, not Gibbs samples.",
    }


def main():
    result = {
        "status": "all checks passed",
        "scope": "New finite projection, normalizer, symmetry, and tensor identities only.",
        "local": local_checks(),
        "tensor": tensor_checks(),
    }
    target = Path(__file__).with_suffix(".json")
    target.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
