"""Check the three-spin boundary-prediction counterexample exactly."""

from fractions import Fraction
from itertools import product


def enumerate_star(with_field):
    mass = {}
    first = {}
    for center, left, right in product((-1, 1), repeat=3):
        weight = 16 ** ((center == left) + (center == right))
        if with_field:
            weight *= 1 if center == 1 else 4
            weight *= 2 if left == 1 else 1
            weight *= 2 if right == 1 else 1
        observed = (left, right)
        mass[observed] = mass.get(observed, 0) + weight
        first[observed] = first.get(observed, 0) + weight * center

    partition = sum(mass.values())
    mean = Fraction(sum(first.values()), partition)
    predictor_second = sum(
        Fraction(first[observed] ** 2, mass[observed] * partition)
        for observed in mass
    )
    conditional_mean = {
        observed: Fraction(first[observed], mass[observed])
        for observed in mass
    }
    return mass, conditional_mean, mean, predictor_second - mean**2


def main():
    mass, conditional_mean, mean, field_variance = enumerate_star(True)
    _, _, zero_mean, zero_variance = enumerate_star(False)

    assert mass == {(1, 1): 1040, (1, -1): 160, (-1, 1): 160, (-1, -1): 1025}
    assert conditional_mean == {
        (1, 1): Fraction(63, 65),
        (1, -1): Fraction(-3, 5),
        (-1, 1): Fraction(-3, 5),
        (-1, -1): Fraction(-1023, 1025),
    }
    assert mean == Fraction(-23, 265)
    assert zero_mean == 0
    assert field_variance == Fraction(164410944, 187149625)
    assert zero_variance == Fraction(225, 257)
    difference = field_variance - zero_variance
    assert difference == Fraction(144946983, 48097453625)
    assert difference > 0

    print("Eight-state exact enumeration passed.")
    print(f"Field predictor variance: {field_variance}")
    print(f"Zero-field predictor variance: {zero_variance}")
    print(f"Positive difference: {difference}")


if __name__ == "__main__":
    main()
