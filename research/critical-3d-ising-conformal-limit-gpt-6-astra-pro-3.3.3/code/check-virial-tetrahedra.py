"""Exact finite verification of the quartic polar witness; no correlation estimates."""
from fractions import Fraction
from itertools import permutations, product
from pathlib import Path
import json


def scale(sign, point):
    return tuple(sign * value for value in point)


def canonical_translation(shape):
    anchor = min(shape)
    return tuple(sorted(tuple(x - y for x, y in zip(point, anchor)) for point in shape))


def signed_permutation(shape, permutation, signs):
    return frozenset(
        tuple(sum(signs[i] * point[i] if permutation[i] == j else 0 for i in range(3)) for j in range(3))
        for point in shape
    )


def verify():
    zero = (0, 0, 0)
    axes = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    signs = list(product((-1, 1), repeat=3))
    stars = {
        sign: frozenset([zero] + [scale(sign[i], axes[i]) for i in range(3)])
        for sign in signs
    }
    assert len(set(map(canonical_translation, stars.values()))) == 8
    for sign, shape in stars.items():
        centroid = tuple(sum(Fraction(point[i]) for point in shape) / 4 for i in range(3))
        assert centroid == tuple(Fraction(value, 4) for value in sign)
        centered = [tuple(Fraction(value) - center for value, center in zip(point, centroid)) for point in shape]
        rho2 = sum(sum(value * value for value in point) for point in centered)
        skewness = tuple(sum(point[i] * sum(value * value for value in point) for point in centered) for i in range(3))
        assert rho2 == Fraction(9, 4)
        assert skewness == tuple(Fraction(value, 8) for value in sign)
    transformations = 0
    for permutation in permutations(range(3)):
        for sign in signs:
            transformations += 1
            for component in range(3):
                actual = {signed_permutation(shape, permutation, sign): orientation[component] for orientation, shape in stars.items()}
                expected = {shape: sign[component] * orientation[permutation[component]] for orientation, shape in stars.items()}
                assert actual == expected
    for i in range(3):
        for j in range(3):
            assert sum(sign[i] * sign[j] for sign in signs) == (8 if i == j else 0)
    return {
        "status": "passed",
        "arithmetic": "integer and Fraction; no floating point",
        "translation_orbits": 8,
        "signed_coordinate_permutations": transformations,
        "polar_components": 3,
        "coefficient_gram_matrix": [[8 if i == j else 0 for j in range(3)] for i in range(3)],
        "rho_squared": "9/4",
        "skewness": "sign vector / 8",
        "scope": "finite witness algebra only; no virial exclusion or Ising correlation estimate"
    }


if __name__ == "__main__":
    result = verify()
    destination = Path(__file__).resolve().parents[1] / "checks" / "virial-tetrahedra.json"
    destination.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
