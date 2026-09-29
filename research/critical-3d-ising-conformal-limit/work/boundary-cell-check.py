"""Exact finite-cell checks for the boundary-regression obstruction.

Every edge has tanh(J) = 1/2.  Its Boltzmann factor, up to a common
constant, is 2 + sigma_i sigma_j, so all computations use rational numbers.
Run with: uv run --no-project python work/boundary-cell-check.py
"""

from fractions import Fraction as Q
from itertools import product


def solve(matrix, vector):
    """Solve the positive-definite covariance system over the rationals."""
    rows = [list(row) + [value] for row, value in zip(matrix, vector)]
    for column in range(len(vector)):
        pivot = rows[column][column]
        assert pivot > 0
        rows[column] = [value / pivot for value in rows[column]]
        for row in range(len(vector)):
            if row != column:
                factor = rows[row][column]
                rows[row] = [
                    value - factor * basis
                    for value, basis in zip(rows[row], rows[column])
                ]
    return tuple(row[-1] for row in rows)


def check_cell(name, size, edges, plus, minus, boundary, expected):
    rows = []
    for spins in product((-1, 1), repeat=size):
        weight = 1
        for left, right in edges:
            weight *= 2 + spins[left] * spins[right]
        rows.append((spins, weight))
    partition = sum(weight for _, weight in rows)

    def mean(observable):
        return Q(
            sum(weight * observable(spins) for spins, weight in rows),
            partition,
        )

    covariance = tuple(
        tuple(mean(lambda s, i=i, j=j: s[i] * s[j]) for j in boundary)
        for i in boundary
    )
    cross = tuple(mean(lambda s, i=i: s[plus] * s[i]) for i in boundary)
    coefficients = solve(covariance, cross)
    side_covariance = mean(lambda s: s[plus] * s[minus])
    residual = side_covariance - sum(
        coefficient * value for coefficient, value in zip(coefficients, cross)
    )

    assert covariance == expected["covariance"]
    assert cross == expected["cross"]
    assert coefficients == expected["linear"]
    assert side_covariance == expected["side"]
    assert residual == expected["residual"] > 0

    # Verify the conditional mean, reflected conditional factorization,
    # and residual norm separately for every boundary configuration.
    groups = {}
    for spins, weight in rows:
        signs = tuple(spins[index] for index in boundary)
        sums = groups.setdefault(signs, [0, 0, 0, 0])
        sums[0] += weight
        sums[1] += weight * spins[plus]
        sums[2] += weight * spins[minus]
        sums[3] += weight * spins[plus] * spins[minus]

    residual_direct = Q(0)
    for signs, (weight, plus_sum, minus_sum, product_sum) in groups.items():
        conditional_mean = Q(plus_sum, weight)
        conditional_formula = sum(
            coefficient * sign
            for coefficient, sign in zip(expected["walsh_linear"], signs)
        ) + expected["walsh_cubic"] * signs[0] * signs[1] * signs[2]
        assert conditional_mean == conditional_formula
        assert Q(minus_sum, weight) == conditional_mean
        assert Q(product_sum, weight) == conditional_mean**2
        linear = sum(coefficient * sign for coefficient, sign in zip(coefficients, signs))
        residual_direct += Q(weight, partition) * (conditional_mean - linear) ** 2
    assert residual_direct == residual

    fourth_mixed = (
        mean(lambda s: s[plus] ** 2 * s[minus] ** 2)
        - mean(lambda s: s[plus] ** 2) * mean(lambda s: s[minus] ** 2)
        - 2 * side_covariance**2
    )
    assert fourth_mixed == -2 * side_covariance**2
    print(f"{name}: residual={residual}; mixed fourth cumulant={fourth_mixed}; PASS")


def main():
    check_cell(
        "K2,3",
        size=5,
        edges=tuple((center, boundary) for center in (0, 1) for boundary in (2, 3, 4)),
        plus=0,
        minus=1,
        boundary=(2, 3, 4),
        expected={
            "covariance": (
                (Q(1), Q(10, 19), Q(10, 19)),
                (Q(10, 19), Q(1), Q(10, 19)),
                (Q(10, 19), Q(10, 19), Q(1)),
            ),
            "cross": (Q(25, 38),) * 3,
            "linear": (Q(25, 78),) * 3,
            "side": Q(49, 76),
            "residual": Q(3, 247),
            "walsh_linear": (Q(5, 14),) * 3,
            "walsh_cubic": Q(-1, 7),
        },
    )

    # Actual Z^3 nearest-neighbor coordinates, with x=0 as the separating plane.
    vertices = tuple((x, y, 0) for x in (-1, 0, 1) for y in (-1, 0, 1))
    edges = tuple(
        (i, j)
        for i, left in enumerate(vertices)
        for j, right in enumerate(vertices)
        if i < j and sum(abs(a - b) for a, b in zip(left, right)) == 1
    )
    assert len(edges) == 12
    common = {
        "size": len(vertices),
        "plus": vertices.index((1, 0, 0)),
        "minus": vertices.index((-1, 0, 0)),
        "boundary": tuple(vertices.index((0, y, 0)) for y in (0, -1, 1)),
    }
    walsh = {
        "walsh_linear": (Q(83, 182), Q(17, 91), Q(17, 91)),
        "walsh_cubic": Q(-4, 91),
    }
    check_cell(
        "Induced 3x3 nearest-neighbor grid",
        edges=edges,
        **common,
        expected={
            "covariance": (
                (Q(1), Q(475, 686), Q(475, 686)),
                (Q(475, 686), Q(1), Q(697, 1372)),
                (Q(475, 686), Q(697, 1372), Q(1)),
            ),
            "cross": (Q(475, 686), Q(389, 686), Q(389, 686)),
            "linear": (Q(9025, 19142), Q(1527, 9571), Q(1527, 9571)),
            "side": Q(697, 1372),
            "residual": Q(2025, 3282853),
            **walsh,
        },
    )
    deleted_edges = tuple(
        (i, j) for i, j in edges if not (vertices[i][0] == vertices[j][0] == 0)
    )
    assert len(deleted_edges) == 10
    check_cell(
        "Grid with boundary edges deleted",
        edges=deleted_edges,
        **common,
        expected={
            "covariance": (
                (Q(1), Q(68, 265), Q(68, 265)),
                (Q(68, 265), Q(1), Q(8, 53)),
                (Q(68, 265), Q(8, 53), Q(1)),
            ),
            "cross": (Q(289, 530), Q(17, 53), Q(17, 53)),
            "linear": (Q(7225, 15906), Q(1411, 7953), Q(1411, 7953)),
            "side": Q(77, 212),
            "residual": Q(240, 140503),
            **walsh,
        },
    )


if __name__ == "__main__":
    main()
