"""Exact finite checks for lattice-ward-route.md; standard library only.

Run from the research unit:
    uv run --no-project python work/ward-check.py

The general identities are proved in the note. These finite checks verify their
signs and normalizations at exp(beta) = 2, using rational arithmetic throughout.
"""

from fractions import Fraction as Q
from itertools import combinations, product
from math import prod


def check_box():
    """Check the Ward identity and fourth-degree product expansion."""
    points = list(product(range(2), repeat=3))
    size = len(points)
    edges = [
        (i, j)
        for i in range(size)
        for j in range(i + 1, size)
        if sum(abs(points[i][k] - points[j][k]) for k in range(3)) == 1
    ]
    neighbors = [
        [j for j in range(size) if (min(i, j), max(i, j)) in edges]
        for i in range(size)
    ]
    delta = Q(7, 10)
    b = (Q(1, 3), Q(-1, 5), Q(1, 7))

    def dot(x, y):
        return sum(a * b for a, b in zip(x, y))

    def velocity(x):
        return tuple(2 * dot(b, x) * x[k] - dot(x, x) * b[k] for k in range(3))

    matrix = [[Q(0) for _ in points] for _ in points]
    for i, j in edges:
        mu = next(k for k in range(3) if points[i][k] != points[j][k])
        matrix[i][j] = (velocity(points[i])[mu] + velocity(points[j])[mu]) / 4
        matrix[j][i] = -matrix[i][j]
    for i, x in enumerate(points):
        matrix[i][i] = (2 * delta - 3) * dot(b, x)

    tests = [
        [Q(((j + 2) * (i + 3)) % 11 - 5, 7) for i in range(size)]
        for j in range(4)
    ]
    weight_scale = Q(2, 5)

    def smears(spins):
        return [weight_scale * dot(f, spins) for f in tests]

    def observable(spins):
        return prod(smears(spins))

    lhs = rhs = mean_score = Q(0)
    for spins in product((-1, 1), repeat=size):
        weight = Q(2) ** sum(spins[i] * spins[j] for i, j in edges)
        a_spins = [dot(row, spins) for row in matrix]
        flip_ratio = [
            Q(2) ** (-2 * spins[i] * sum(spins[j] for j in neighbors[i]))
            for i in range(size)
        ]
        score = sum(
            (
                spins[i]
                * (a_spins[i] - matrix[i][i] * spins[i])
                * (1 + flip_ratio[i])
                + matrix[i][i] * (1 - flip_ratio[i])
            )
            / 2
            for i in range(size)
        )
        value = observable(spins)
        generator_value = Q(0)
        for i in range(size):
            flipped = list(spins)
            flipped[i] *= -1
            rate = -Q(1, 2) * spins[i] * a_spins[i]
            assert rate * (-2 * spins[i]) == a_spins[i]
            generator_value += rate * (observable(flipped) - value)

        values = smears(spins)
        linear = sum(
            weight_scale
            * dot(tests[j], a_spins)
            * prod(values[k] for k in range(4) if k != j)
            for j in range(4)
        )
        remainder = Q(0)
        for count in range(2, 5):
            for subset in combinations(range(4), count):
                inner = sum(
                    spins[i] ** (count + 1)
                    * a_spins[i]
                    * prod(tests[j][i] for j in subset)
                    for i in range(size)
                )
                remainder += (
                    (-1) ** (count + 1)
                    * 2 ** (count - 1)
                    * weight_scale**count
                    * inner
                    * prod(values[j] for j in range(4) if j not in subset)
                )
        assert generator_value == linear + remainder
        lhs += weight * generator_value
        rhs += weight * score * value
        mean_score += weight * score

    assert lhs == rhs
    assert mean_score == 0
    print("Free 2x2x2 box: 256 exact Ward and product-expansion checks passed.")


def check_star_coefficient():
    """Check the six-spin coefficient (UV1), including its diagonal term."""
    off_diagonal = [Q(1, 3), Q(-2, 5), Q(3, 7), Q(-4, 9), Q(5, 11), Q(-6, 13)]
    diagonal = Q(2, 3)
    cosine = Q(17, 8)  # cosh(2 beta) when exp(beta) = 2
    sine = Q(15, 8)
    coefficients = [Q(0) for _ in range(6)]
    for spins in product((-1, 1), repeat=7):
        center, *neighbor = spins
        flip_ratio = Q(2) ** (-2 * center * sum(neighbor))
        off_value = sum(b * s for b, s in zip(off_diagonal, neighbor))
        local_score = (
            center * off_value * (1 + flip_ratio) + diagonal * (1 - flip_ratio)
        ) / 2
        for omitted in range(6):
            monomial = center * prod(neighbor[j] for j in range(6) if j != omitted)
            coefficients[omitted] += local_score * monomial / 128

    for omitted, coefficient in enumerate(coefficients):
        predicted = (
            sine**4 * (cosine**2 * sum(off_diagonal) - off_diagonal[omitted])
            + cosine * sine**5 * diagonal
        ) / 2
        assert coefficient == predicted
    print("Seven-site star: all 6 coefficients checked over 128 states exactly.")


if __name__ == "__main__":
    check_box()
    check_star_coefficient()
