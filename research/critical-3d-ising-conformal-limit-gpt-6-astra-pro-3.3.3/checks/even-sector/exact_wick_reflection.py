"""Exact finite Ising reflection/Wick comparison; no floating-point inference.

Graph: {0,...,8} x {-1,0,1}^2 with free nearest-neighbor edges.
Every edge has exp(2 beta)=5.  A plane has 9 spins, so an exact 512-state
transfer computes the 81-spin finite sums.  The tensor-product update is
the matrix with entry 5^(number of agreeing spins in adjacent planes).
"""

from fractions import Fraction
from functools import reduce
from itertools import product
from math import gcd
from pathlib import Path
import json


def multiply_cross_plane(row, p=5, d=1):
    """Multiply by [[p,d],[d,p]] tensor-powered nine times, exactly."""
    result = list(row)
    for bit in range(9):
        step = 1 << bit
        for start in range(0, 512, 2 * step):
            for j in range(start, start + step):
                a, b = result[j], result[j + step]
                result[j] = p * a + d * b
                result[j + step] = d * a + p * b
    return result


def exact_certificate():
    states = list(product((-1, 1), repeat=9))
    plane_edges = (
        [(3 * i + j, 3 * (i + 1) + j) for i in range(2) for j in range(3)]
        + [(3 * i + j, 3 * i + j + 1) for i in range(3) for j in range(2)]
    )
    weight = [5 ** sum(s[i] == s[j] for i, j in plane_edges) for s in states]
    one = [1] * 512
    spin = [s[4] for s in states]
    angular = [s[1] + s[7] - s[3] - s[5] for s in states]
    bond = [spin[j] * angular[j] for j in range(512)]
    observables = [one, spin, angular, bond]
    rows = [[weight[j] * f[j] for j in range(512)] for f in observables]
    for _ in range(8):
        rows = [
            [v * weight[j] for j, v in enumerate(multiply_cross_plane(row))]
            for row in rows
        ]
    values = [sum(row[j] * f[j] for j in range(512)) for row, f in zip(rows, observables)]
    z, ns, na, nx = values
    assert z > 0 and ns > 0 and na > 0 and nx > 0
    assert sum(rows[0][j] * bond[j] for j in range(512)) == 0
    assert sum(rows[3]) == 0
    assert sum(rows[1][j] * angular[j] for j in range(512)) == 0
    assert sum(rows[2][j] * spin[j] for j in range(512)) == 0
    common = reduce(gcd, values)
    zr, sr, ar, xr = [v // common for v in values]
    difference_numerator = xr * zr - sr * ar
    assert difference_numerator > 0
    actual = Fraction(xr, zr)
    wick = Fraction(sr * ar, zr * zr)
    assert actual > wick > 0
    return {
        "vertices": 81,
        "edges": 180,
        "plane_states": 512,
        "exp_2_beta": "5",
        "observable": "X=spin(center)*(spin(north)+spin(south)-spin(west)-spin(east))",
        "common_integer_factor": str(common),
        "reduced_Z": str(zr),
        "reduced_spin_numerator": str(sr),
        "reduced_angular_numerator": str(ar),
        "reduced_bond_numerator": str(xr),
        "positive_difference_numerator": str(difference_numerator),
        "difference_denominator": str(zr * zr),
        "actual_reflection_norm_squared": str(actual),
        "gaussian_wick_reflection_norm_squared": str(wick),
        "ratio_for_orientation_only": float(actual / wick),
        "all_four_mixed_and_mean_checks": "exactly zero",
    }


if __name__ == "__main__":
    result = exact_certificate()
    output = Path(__file__).with_name("wick_reflection_certificate.json")
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
