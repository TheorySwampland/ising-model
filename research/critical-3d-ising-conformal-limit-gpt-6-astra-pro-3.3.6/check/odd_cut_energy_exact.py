"""Exact microcanonical check for work/odd-cut-energy.md.

Run with uv run --no-project python check/odd_cut_energy_exact.py.
The original four-source clock insertion is evaluated directly on physical
four-replica vertex spins. Every one of the 16^3 core configurations with
the root fixed is enumerated. No conditional source table is used to
evaluate the checked numerator.
"""

from collections import defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import prod
import json


def clock(spin, first):
    value = 1 + 0j
    for vertex in spin:
        value *= complex(vertex[first], vertex[first + 1])
    assert value.real in (-4, 0, 4)
    return -int(value.real) // 4


def clean(poly):
    return {key: value for key, value in poly.items() if value}


def evaluate(poly, variable):
    return sum(Fraction(value) * variable**power for power, value in poly.items())


def coordinate_check(length):
    core = [(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0)]
    direction = [(-1, 0, 0), (0, -1, 0), (1, 0, 0), (0, 1, 0)]
    vertex = set(core)
    expected = {frozenset((core[k], core[(k + 1) % 4])) for k in range(4)}
    arm = []
    for root, step in zip(core, direction):
        points = [root]
        for r in range(1, length + 1):
            points.append(tuple(a + r * b for a, b in zip(root, step)))
            vertex.add(points[-1])
            expected.add(frozenset((points[-2], points[-1])))
        arm.append(points)
    actual = {
        frozenset((a, b))
        for a, b in combinations(vertex, 2)
        if sum(abs(x - y) for x, y in zip(a, b)) == 1
    }
    assert actual == expected
    inside = set(arm[0])
    boundary = {edge for edge in actual if len(edge & inside) == 1}
    assert boundary == {
        frozenset((core[0], core[1])),
        frozenset((core[0], core[3])),
    }
    source = {points[-1] for points in arm}
    assert len(source) == 4
    assert len(source & inside) == 1
    assert not source & set().union(*boundary)
    return len(vertex)


def main():
    state = list(product((-1, 1), repeat=4))
    root = (1, 1, 1, 1)

    # The single-edge odd character is pointwise E/4 before conditioning
    # on energy; repeated core labels represent already integrated leaves.
    for b in state:
        spin = (root, b, b, b)
        x2 = clock(spin, 0) + clock(spin, 2)
        assert Fraction(x2, 2) == Fraction(sum(b), 4)

    denominator = defaultdict(lambda: defaultdict(int))
    numerator_x2 = defaultdict(lambda: defaultdict(int))
    count = 0
    for s1, s2, s3 in product(state, repeat=3):
        spin = (root, s1, s2, s3)
        p = tuple(prod(s) for s in spin[1:])
        cut_energy = sum(s1) + sum(s3)
        interior_energy = sum(a * b for a, b in zip(s1, s2)) + sum(a * b for a, b in zip(s2, s3))
        assert interior_energy % 2 == 0
        power = interior_energy // 2
        x2 = clock(spin, 0) + clock(spin, 2)
        denominator[p, cut_energy][power] += 1
        numerator_x2[p, cut_energy][power] += x2
        count += 1
    assert count == 4096

    # Exact global odd-cut spin flip: all energy degeneracy polynomials
    # are even in cut energy, and every source polynomial is odd.
    for p, e in denominator:
        assert clean(denominator[p, e]) == clean(denominator[p, -e])
        assert clean(numerator_x2[p, e]) == {
            k: -v for k, v in clean(numerator_x2[p, -e]).items()
        }

    expected_den = {
        8: {-4: 1, 0: 6, 4: 1},
        4: {-2: 24, 0: 48, 2: 24},
        0: {-4: 6, -2: 48, 0: 196, 2: 48, 4: 6},
    }
    expected_num_x2 = {
        8: {-4: -2, 4: 2},
        4: {-2: 8, 2: -8},
        0: {},
    }
    p = (1, 1, 1)
    for e in (0, 4, 8):
        assert clean(denominator[p, e]) == expected_den[e]
        assert clean(numerator_x2[p, e]) == expected_num_x2[e]

    # One exact rational evaluation is a readable calibration of the
    # polynomial identity. K=atanh(1/5) gives exp(2K)=3/2.
    x = Fraction(3, 2)
    value_4 = evaluate(numerator_x2[p, 4], x) / (2 * evaluate(denominator[p, 4], x))
    value_8 = evaluate(numerator_x2[p, 8], x) / (2 * evaluate(denominator[p, 8], x))
    assert value_4 == -Fraction(5, 78)
    assert value_8 == Fraction(6305, 14593)

    # Check the full positive source amplitude as a bivariate Laurent
    # identity in x=exp(2K) and y=exp(4j), using the raw enumerated counts.
    actual_amplitude = {}
    for e in (-8, -4, 0, 4, 8):
        for power, coefficient in clean(numerator_x2[p, e]).items():
            assert coefficient % 2 == 0
            actual_amplitude[power, e // 4] = coefficient // 2

    def multiply(left, right):
        out = defaultdict(int)
        for (a, b), c in left.items():
            for (d, e), f in right.items():
                out[a + d, b + e] += c * f
        return clean(out)

    # (x^2-x^-2)(y-y^-1)[(x^2+x^-2)(y+y^-1)-4]
    bracket = {(2, 1): 1, (2, -1): 1, (-2, 1): 1, (-2, -1): 1, (0, 0): -4}
    expected_amplitude = multiply(
        multiply({(2, 0): 1, (-2, 0): -1}, {(0, 1): 1, (0, -1): -1}),
        bracket,
    )
    assert clean(actual_amplitude) == expected_amplitude

    vertex_count = [coordinate_check(length) for length in range(1, 9)]
    print(json.dumps({
        "status": "passed",
        "raw_core_configuration_count": count,
        "core_parity_sector_count": 8,
        "all_plus_core_configuration_count": 512,
        "energy_layer": [-8, -4, 0, 4, 8],
        "negative_positive_energy_layer": 4,
        "rational_K_tangent": "1/5",
        "conditional_X_over_leaf_factor_at_E4": str(value_4),
        "conditional_X_over_leaf_factor_at_E8": str(value_8),
        "full_source_amplitude": "exact bivariate Laurent identity passed",
        "induced_coordinate_arm_length_checked": [1, 8],
        "coordinate_vertex_count": vertex_count,
        "scope": "finite free induced cubic unicyclic graph; source-excluding 1|3 cut",
    }, indent=2))


if __name__ == "__main__":
    main()

