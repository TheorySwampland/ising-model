#!/usr/bin/env python3
"""Exact finite-volume audit of anisotropic coupling response.

Run from the repository root with
  uv run research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/check/anisotropic_response.py

The graph is the free 2 x 2 x 2 nearest-neighbor cube, not an estimate of the
critical infinite-volume model.  At beta = log(2)/2, a configuration has an
integer weight proportional to 2**number_of_agreeing_edges.  Every reported
quantity and assertion uses Fraction arithmetic; no finite difference, Monte
Carlo sample, or floating-point tolerance enters the check.
"""

from fractions import Fraction as Q
from itertools import product
import json
from math import prod


VERTEX = list(product(range(2), repeat=3))
INDEX = {x: i for i, x in enumerate(VERTEX)}
EDGE = []
for x in VERTEX:
    for axis in range(3):
        if x[axis] == 0:
            y = list(x)
            y[axis] += 1
            EDGE.append((INDEX[x], INDEX[tuple(y)], axis))
assert len(EDGE) == 12

ROW = []
for spin in product((-1, 1), repeat=len(VERTEX)):
    bond = [spin[x] * spin[y] for x, y, _ in EDGE]
    energy_axis = [sum(b for b, (_, _, a) in zip(bond, EDGE) if a == i)
                   for i in range(3)]
    ROW.append({
        "weight": 2 ** sum(b == 1 for b in bond),
        "bond": bond,
        "E_axis": energy_axis,
        "E": sum(energy_axis),
        "M2": sum(spin) ** 2,
        "A": energy_axis[0] - energy_axis[1],
        "B": energy_axis[0] + energy_axis[1] - 2 * energy_axis[2],
    })

Z = sum(row["weight"] for row in ROW)


def expectation(*observable):
    return Q(sum(row["weight"] * prod(f(row) for f in observable)
                 for row in ROW), Z)


def covariance(f, g):
    return expectation(f, g) - expectation(f) * expectation(g)


def cumulant3(f, g, h):
    return (expectation(f, g, h)
            - expectation(f, g) * expectation(h)
            - expectation(f, h) * expectation(g)
            - expectation(g, h) * expectation(f)
            + 2 * expectation(f) * expectation(g) * expectation(h))


def multiply_series(a, b):
    """Ordinary t**0, t**1, t**2 coefficients, truncated at degree two."""
    return [sum(a[j] * b[k - j] for j in range(k + 1)) for k in range(3)]


def direct_second_derivative(f, first, second):
    """Expand each edge weight and divide partition series independently.

    K_i(t) = beta + first[i]*t + second[i]*t**2/2.
    This route does not call covariance(), cumulant3(), or expectation().
    """
    numerator = [Q(0)] * 3
    denominator = [Q(0)] * 3
    for row in ROW:
        series = [Q(1), Q(0), Q(0)]
        for b, (_, _, axis) in zip(row["bond"], EDGE):
            u, v = first[axis], second[axis]
            edge_series = [Q(1), Q(u * b), Q(u * u + v * b, 2)]
            series = multiply_series(series, edge_series)
        for i, coefficient in enumerate(series):
            denominator[i] += row["weight"] * coefficient
            numerator[i] += row["weight"] * f(row) * coefficient
    ratio = [Q(0)] * 3
    for i in range(3):
        ratio[i] = (numerator[i]
                    - sum(denominator[j] * ratio[i - j]
                          for j in range(1, i + 1))) / denominator[0]
    return 2 * ratio[2]


E = lambda r: r["E"]
M2 = lambda r: r["M2"]
A = lambda r: r["A"]
B = lambda r: r["B"]
EA = [lambda r, i=i: r["E_axis"][i] for i in range(3)]

assert len(ROW) == 256
assert expectation(A) == expectation(B) == 0
assert covariance(E, A) == covariance(E, B) == 0
assert covariance(M2, A) == covariance(M2, B) == 0
axis_covariance = [[covariance(f, g) for g in EA] for f in EA]
assert len({axis_covariance[i][i] for i in range(3)}) == 1
assert len({axis_covariance[i][j] for i in range(3)
            for j in range(3) if i != j}) == 1
assert covariance(A, B) == 0
assert covariance(B, B) == 3 * covariance(A, A)
assert covariance(E, E) > 0

result = {
    "status": "exact finite-volume algebra; no critical-limit claim",
    "graph": {"boundary": "free", "side": 2, "vertex": 8, "edge": 12},
    "base_beta": "log(2)/2 (not beta_c)",
    "weight": "2**number_of_agreeing_edges",
    "configuration_count": len(ROW),
    "integer_partition_sum": Z,
    "mean_energy": str(expectation(E)),
    "energy_variance": str(covariance(E, E)),
    "axis_energy_covariance": [[str(v) for v in row]
                               for row in axis_covariance],
    "observable": {},
}
curvature = {}
for name, f in (("E", E), ("M2", M2)):
    linear = direct_second_derivative(f, (1, -1, 0), (0, 0, 0))
    bent = direct_second_derivative(f, (1, -1, 0), (1, 1, 1))
    third = cumulant3(f, A, A)
    contact = covariance(f, E)
    assert linear == third
    assert bent == third + contact
    assert bent - linear == contact
    assert cumulant3(f, A, B) == 0
    assert cumulant3(f, B, B) == 3 * third
    assert contact != 0
    # K = beta*1 + h + r(h)*1, r(h) = c*||h||**2/2 + o(||h||**2).
    # Here ||(1,-1,0)||**2 = 2.
    curvature[name] = -third / (2 * contact)
    result["observable"][name] = {
        "linear_path_second_derivative": str(linear),
        "bent_path_second_derivative": str(bent),
        "thermal_contact_difference": str(contact),
        "fixed_expectation_surface_curvature": str(curvature[name]),
    }

assert curvature["E"] != curvature["M2"]
result["distinct_finite_volume_curvature"] = True
result["assertion_status"] = "all exact assertions passed"
print(json.dumps(result, indent=2))
