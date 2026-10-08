"""Independent exact raw-bond check for work/energy-bridge.md.

Run with uv run --no-project python check/energy_bridge_exact.py.
Only Python's standard library is needed. The check enumerates all 16^5
four-replica bond configurations of the six-vertex double-star tree.
It evaluates the original clock insertion directly from physical spins,
without using the proposed parity-source factorization in that evaluation.
It verifies every parity sector at five different rational bond tangents,
the signed fixed-energy coefficients, and a separate finite character
transfer calculation for central chains of lengths 1 through 8.
"""

from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import prod
import json


def convolution(a, b):
    out = defaultdict(int)
    for ka, va in a.items():
        for kb, vb in b.items():
            out[ka + kb] += va * vb
    return {key: value for key, value in out.items() if value}


def power(poly, exponent):
    out = {0: 1}
    for _ in range(exponent):
        out = convolution(out, poly)
    return out


def g(t, q):
    return (t + q * t**3) / (1 + q * t**4)


def f(t, q):
    return 2 * t**2 / (1 + t**4) if q == 1 else Fraction(0)


def clock_value(source_spin, first):
    # exp(i theta) = exp(-i pi / 4) (sigma + i tau) / sqrt(2).
    # With four source insertions the common phase and magnitude give -1/4.
    value = 1 + 0j
    for spin in source_spin:
        value *= complex(spin[first], spin[first + 1])
    assert value.real in (-4, 0, 4)
    return -int(value.real) // 4


def multiply_spin(a, b):
    return tuple(x * y for x, y in zip(a, b))


def main():
    bond = list(product((-1, 1), repeat=4))
    parity = [prod(b) for b in bond]
    energy = [sum(b) for b in bond]
    tangent = [Fraction(1, 5), Fraction(1, 4), Fraction(1, 6), Fraction(1, 7), Fraction(1, 8)]
    # Multiplying every single-copy edge weight by its common denominator
    # leaves each conditional probability unchanged and permits integer sums.
    edge_weight = [
        [prod(t.denominator + t.numerator * s for s in b) for b in bond]
        for t in tangent
    ]
    denominator = defaultdict(int)
    numerator_x2 = defaultdict(int)
    micro_denominator = defaultdict(int)
    micro_numerator_x2 = defaultdict(int)
    seen = 0
    for index in product(range(16), repeat=5):
        center, arm1, arm2, arm3, arm4 = (bond[i] for i in index)
        source = (arm1, arm2, multiply_spin(center, arm3), multiply_spin(center, arm4))
        x2 = clock_value(source, 0) + clock_value(source, 2)
        q = tuple(parity[i] for i in index)
        weight = prod(edge_weight[e][i] for e, i in enumerate(index))
        denominator[q] += weight
        numerator_x2[q] += weight * x2
        if all(value == 1 for value in q):
            center_energy = energy[index[0]]
            arm_energy = sum(energy[i] for i in index[1:])
            assert arm_energy % 4 == 0
            cell = center_energy, arm_energy // 4
            micro_denominator[cell] += 1
            micro_numerator_x2[cell] += x2
        seen += 1
    assert seen == 16**5
    assert len(denominator) == 32
    for q, den in denominator.items():
        actual = Fraction(numerator_x2[q], 2 * den)
        expected = f(tangent[0], q[0]) * prod(g(t, qe) for t, qe in zip(tangent[1:], q[1:]))
        assert actual == expected, (q, actual, expected)

    # With root spins fixed, all four roots cancel from the clock insertion.
    # The conditional all-plus-parity energy polynomials are therefore
    # n_e (z + 6 + z^-1)^4 and 2 n_e h_e (z - z^-1)^4 for the 2X numerator.
    leaf_den = power({-1: 1, 0: 6, 1: 1}, 4)
    leaf_num = power({-1: -1, 1: 1}, 4)
    for center_energy, multiplicity, x2_factor in ((-4, 1, 2), (0, 6, -4), (4, 1, 2)):
        for exponent in range(-4, 5):
            assert micro_denominator[(center_energy, exponent)] == multiplicity * leaf_den.get(exponent, 0)
            assert micro_numerator_x2[(center_energy, exponent)] == x2_factor * leaf_num.get(exponent, 0)

    # A separate exact transfer calculation checks the charged second
    # character through arbitrary core parity strings. The state records
    # the two clock bond products, so multiplication is componentwise.
    t = Fraction(1, 5)
    local = {}
    for q in (-1, 1):
        mass = defaultdict(Fraction)
        for b in bond:
            if prod(b) == q:
                mass[(b[0] * b[1], b[2] * b[3])] += prod((1 + t * s) / 2 for s in b)
        total = sum(mass.values())
        local[q] = {key: value / total for key, value in mass.items()}
    transfer_count = 0
    for length in range(1, 9):
        for qs in product((-1, 1), repeat=length):
            law = {(1, 1): Fraction(1)}
            for q in qs:
                next_law = defaultdict(Fraction)
                for (a, b), old_weight in law.items():
                    for (c, d), new_weight in local[q].items():
                        next_law[(a * c, b * d)] += old_weight * new_weight
                law = next_law
            observed = sum(weight * Fraction(a + b, 2) for (a, b), weight in law.items())
            expected = f(t, 1)**length if all(q == 1 for q in qs) else Fraction(0)
            assert observed == expected, (qs, observed, expected)
            transfer_count += 1

    print(json.dumps({
        "status": "passed",
        "raw_four_replica_bond_configuration_count": seen,
        "full_parity_sector_count": len(denominator),
        "microcanonical_center_energy": [-4, 0, 4],
        "conditional_insertion_divided_by_leaf_factor": ["1", "-1/3", "1"],
        "chain_parity_string_count": transfer_count,
        "chain_length_max": 8,
        "arithmetic": "integer enumeration and exact rational transfer",
        "scope": "finite free induced cubic tree; no infinite-lattice conclusion"
    }, indent=2))


if __name__ == "__main__":
    main()
