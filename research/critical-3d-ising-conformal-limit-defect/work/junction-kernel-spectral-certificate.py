"""Exact polynomial-square certificate for a physical junction kernel.

The verification path uses only integers and fractions.  The optional discovery
path uses mpmath to propose dyadic data; those proposals have no evidentiary role
until the independent exact interval verification succeeds.

Run with uv run --no-project python <file> to verify the adjacent JSON artifact.
Use --discover with mpmath available to regenerate a proposed witness.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
from pathlib import Path


VERTEX = tuple((x, y) for x in range(3) for y in range(2))
INDEX = {vertex: index for index, vertex in enumerate(VERTEX)}
MODEL_TAG = "physical-free-3x2-junction-tanh-beta-1/10"


def spin(state: int, index: int) -> int:
    return 1 if (state >> index) & 1 else -1


def state_from(values: list[int]) -> int:
    return sum((value == 1) << index for index, value in enumerate(values))


def layer_swap(state: int) -> int:
    return state_from([spin(state, INDEX[(x, 1 - y)]) for x, y in VERTEX])


def junction_involution(state: int) -> int:
    return state_from([
        (1 if y == 0 else -1) * spin(state, INDEX[(2 - x, y)])
        for x, y in VERTEX
    ])


def bond_value(state: int) -> int:
    return spin(state, INDEX[(1, 0)]) * spin(state, INDEX[(1, 1)])


def plus_energy(state: int) -> int:
    horizontal = sum(
        spin(state, INDEX[(x, y)]) * spin(state, INDEX[(x + 1, y)])
        for x in range(2) for y in range(2)
    )
    rung = sum(
        (1 if x <= 1 else -1)
        * spin(state, INDEX[(x, 0)]) * spin(state, INDEX[(x, 1)])
        for x in range(3)
    )
    return horizontal + rung


def model() -> dict:
    """Build the exact 20-orbit integer transfer and physical weights."""
    remaining = set(range(64))
    orbit = []
    while remaining:
        state = min(remaining)
        swapped = layer_swap(state)
        block = sorted({state, state ^ 63, swapped, swapped ^ 63})
        orbit.append(block)
        remaining.difference_update(block)
    where = {state: i for i, block in enumerate(orbit) for state in block}
    representative = [block[0] for block in orbit]
    size = [len(block) for block in orbit]
    x = [bond_value(state) for state in representative]
    involution = [where[junction_involution(state)] for state in representative]

    def full_entry(left: int, right: int) -> int:
        dot = sum(spin(left, j) * spin(right, j) for j in range(6))
        exponent = (13 + dot + plus_energy(right)) // 2
        assert 0 <= exponent <= 13
        return 11 ** exponent * 9 ** (13 - exponent)

    matrix = [
        [sum(full_entry(left, right) for right in block) for block in orbit]
        for left in representative
    ]
    dplus = []
    dmid = []
    for state in representative:
        exponent = (7 + plus_energy(state)) // 2
        dplus.append(11 ** exponent * 9 ** (7 - exponent))
        exponent = (6 + plus_energy(state) - bond_value(state)) // 2
        dmid.append(11 ** exponent * 9 ** (6 - exponent))
    weight = [size[i] * dplus[i] for i in range(len(orbit))]
    for i, state in enumerate(representative):
        assert size[involution[i]] == size[i]
        assert involution[involution[i]] == i
        assert x[involution[i]] == -x[i]
        assert plus_energy(junction_involution(state)) == plus_energy(state) - 2 * x[i]
        for j in range(len(orbit)):
            assert weight[i] * matrix[i][j] == weight[j] * matrix[j][i]
        for alternative in orbit[i]:
            assert bond_value(alternative) == x[i]
            assert plus_energy(alternative) == plus_energy(state)
            assert [sum(full_entry(alternative, r) for r in block) for block in orbit] == matrix[i]
    assert len(orbit) == 20
    return dict(matrix=matrix, size=size, x=x, involution=involution,
                dmid=dmid, weight=weight, representative=representative)


class DyadicInterval:
    """Closed intervals with outward rounding on a common dyadic grid."""

    def __init__(self, bits: int):
        self.bits = bits
        self.scale = 1 << bits

    def fraction(self, value: Fraction) -> tuple[int, int]:
        numerator = value.numerator * self.scale
        denominator = value.denominator
        return numerator // denominator, -((-numerator) // denominator)

    def bounds(self, lower: Fraction, upper: Fraction) -> tuple[int, int]:
        assert lower <= upper
        return self.fraction(lower)[0], self.fraction(upper)[1]

    @staticmethod
    def add(left, right):
        return left[0] + right[0], left[1] + right[1]

    @staticmethod
    def subtract(left, right):
        return left[0] - right[1], left[1] - right[0]

    @staticmethod
    def integer(value: int, interval):
        ends = (value * interval[0], value * interval[1])
        return min(ends), max(ends)

    def multiply(self, left, right):
        products = [a * b for a in left for b in right]
        lower, upper = min(products), max(products)
        return lower // self.scale, -((-upper) // self.scale)


def perron_enclosure(matrix: list[list[int]], candidate: list[int]):
    """Exact Collatz bounds and an elementary minorization error bound.

    Candidate coordinates share an arbitrary positive denominator, which cancels
    from all expressions here.  The actual Perron vector can be scaled so every
    coordinate lies between candidate_i and Q*candidate_i.
    """
    assert all(value > 0 for value in candidate)
    image = [sum(a * b for a, b in zip(row, candidate)) for row in matrix]
    ratio = [Fraction(value, candidate[i]) for i, value in enumerate(image)]
    lower, upper = min(ratio), max(ratio)
    column_min = [min(row[j] for row in matrix) for j in range(len(matrix))]
    gamma = Fraction(sum(a * b for a, b in zip(column_min, candidate)), max(image))
    assert 0 < gamma <= 1
    spread = upper / lower
    denominator = 1 - spread * (1 - gamma)
    assert denominator > 0
    factor = spread * gamma / denominator
    assert factor >= 1
    return lower, upper, factor, gamma


def verify(artifact: Path) -> dict:
    data = json.loads(artifact.read_text())
    assert data["model"] == MODEL_TAG
    candidate_bits = int(data["candidate_bits"])
    root_bits = int(data["root_bits"])
    interval_bits = int(data["interval_bits"])
    candidate = [int(value) for value in data["perron_candidate"]]
    roots = [Fraction(int(value), 1 << root_bits) for value in data["polynomial_roots"]]
    built = model()
    matrix = built["matrix"]
    count = len(matrix)
    assert len(candidate) == count
    assert len(roots) == 19
    assert roots[-1] == 1
    lower, upper, factor, gamma = perron_enclosure(matrix, candidate)
    assert gamma > Fraction(1, 10)
    assert factor - 1 < Fraction(1, 1 << 1000)
    assert upper / lower - 1 < Fraction(1, 1 << 1000)
    arithmetic = DyadicInterval(interval_bits)
    vector = [
        arithmetic.bounds(Fraction(value, 1 << candidate_bits),
                          factor * Fraction(value, 1 << candidate_bits))
        for value in candidate
    ]
    normalized = [
        [arithmetic.bounds(Fraction(value, 1) / upper,
                           Fraction(value, 1) / lower) for value in row]
        for row in matrix
    ]
    root_intervals = [arithmetic.fraction(root) for root in roots]

    def apply_polynomial(argument):
        current = argument
        for root in root_intervals:
            result = []
            for i, row in enumerate(normalized):
                total = (0, 0)
                for entry, coordinate in zip(row, current):
                    total = arithmetic.add(total, arithmetic.multiply(entry, coordinate))
                result.append(arithmetic.subtract(total, arithmetic.multiply(root, current[i])))
            current = result
        return current

    right = [arithmetic.integer(value, coordinate)
             for value, coordinate in zip(built["x"], vector)]
    image = apply_polynomial(apply_polynomial(right))
    numerator = (0, 0)
    for i in range(count):
        left = arithmetic.integer(
            built["size"][i] * built["x"][i] * built["dmid"][i],
            vector[built["involution"][i]],
        )
        numerator = arithmetic.add(numerator, arithmetic.multiply(left, image[i]))
    assert numerator[0] <= numerator[1]
    if numerator[1] >= 0:
        raise ArithmeticError("Exact interval does not certify a negative polynomial-square value.")
    # A concise exact consequence of the certified upper endpoint.
    exponent = (-numerator[1]).bit_length() - 1 - interval_bits
    result = {
        "model": MODEL_TAG,
        "orbit_count": count,
        "polynomial_degree": len(roots),
        "moment_degree": 2 * len(roots),
        "interval_bits": interval_bits,
        "certified_negative": True,
        "numerator_upper_at_most": f"-2^({exponent})",
        "gamma_lower_greater_than": "1/10" if gamma > Fraction(1, 10) else "0",
        "perron_relative_enclosure_below": "2^(-1000)" if factor - 1 < Fraction(1, 1 << 1000) else "not reported",
        "eigenvalue_relative_enclosure_below": "2^(-1000)" if upper / lower - 1 < Fraction(1, 1 << 1000) else "not reported",
    }
    print(json.dumps(result, indent=2))
    return result


def discover(artifact: Path):
    import mpmath as mp

    mp.mp.dps = 380
    built = model()
    matrix, weight = built["matrix"], built["weight"]
    count = len(matrix)
    symmetric = mp.matrix(count)
    for i in range(count):
        for j in range(count):
            symmetric[i, j] = mp.sqrt(mp.mpf(weight[i]) / weight[j]) * matrix[i][j]
    eigenvalue, eigenvector = mp.eigsy(symmetric)
    ground = eigenvector[:, count - 1]
    if sum(ground) < 0:
        ground = -ground
    shifted = mp.matrix([ground[built["involution"][i]] for i in range(count)])
    overlap = sum(ground[i] * shifted[i] for i in range(count))
    cosh_square = mp.mpf(100) / 99
    left = mp.matrix([built["x"][i] * shifted[i] for i in range(count)])
    right = mp.matrix([built["x"][i] * ground[i] for i in range(count)])
    spectral_weight = []
    for j in range(count - 1):
        first = sum(eigenvector[i, j] * left[i] for i in range(count))
        second = sum(eigenvector[i, j] * right[i] for i in range(count))
        spectral_weight.append(first * second / (overlap * cosh_square))
    target = min(range(count - 1), key=lambda j: spectral_weight[j])
    assert spectral_weight[target] < 0
    candidate_bits = root_bits = 1024
    root_scale = 1 << root_bits
    roots = [
        int(mp.nint((eigenvalue[j] / eigenvalue[-1]) * root_scale))
        for j in range(count - 1) if j != target
    ] + [root_scale]
    perron = [ground[i] / mp.sqrt(weight[i]) for i in range(count)]
    maximum = max(perron)
    candidate = [int(mp.nint(value / maximum * (1 << candidate_bits))) for value in perron]
    data = {
        "model": MODEL_TAG,
        "tanh_beta": {"numerator": 1, "denominator": 10},
        "candidate_bits": candidate_bits,
        "root_bits": root_bits,
        "interval_bits": 1536,
        "perron_candidate": [str(value) for value in candidate],
        "polynomial_roots": [str(value) for value in roots],
    }
    artifact.write_text(json.dumps(data, indent=2) + "\n")
    print("Diagnostic proposal only:", mp.nstr(eigenvalue[target] / eigenvalue[-1], 18),
          mp.nstr(spectral_weight[target], 18))
    verify(artifact)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run this exact verifier without Python optimization flags.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--artifact", type=Path, default=Path(__file__).with_suffix(".json"))
    parser.add_argument("--discover", action="store_true")
    argument = parser.parse_args()
    if argument.discover:
        discover(argument.artifact)
    else:
        verify(argument.artifact)
