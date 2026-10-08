#!/usr/bin/env python3
"""Exact finite check for geometric-deformation.md; standard library only.

Run from the repository root:
  uv run --no-project python research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/check/geometric_deformation.py

The geometry is computed directly from the rational SCT coordinates.  A
separate formal power-series calculation reads edge lengths and calibrators,
then differentiates the finite 8-spin partition sum.  No critical exponent,
scaling limit, remeshing estimate, or Ward-defect bound is checked here.
"""

from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
import json
import math


ORDER = 4
A = F(1, 4)
B = (F(1, 3), F(-2, 5), F(1, 7))


def dot(x, y):
    return sum((u * v for u, v in zip(x, y)), F(0))


def sub(x, y):
    return tuple(u - v for u, v in zip(x, y))


def shift(x, i, sign):
    return tuple(v + (sign * A if j == i else 0) for j, v in enumerate(x))


def q(x, t):
    return 1 - 2 * t * dot(B, x) + t * t * dot(B, B) * dot(x, x)


def g(x, t):
    den = q(x, t)
    assert den > 0
    xx = dot(x, x)
    return tuple((v - t * xx * b) / den for v, b in zip(x, B))


def dist2(x, y):
    delta = sub(x, y)
    return dot(delta, delta)


def series(*coeff):
    return tuple(F(coeff[i]) if i < len(coeff) else F(0) for i in range(ORDER + 1))


ZERO = series(0)
ONE = series(1)


def add(x, y):
    return tuple(u + v for u, v in zip(x, y))


def scale(x, r):
    return tuple(r * u for u in x)


def mul(x, y):
    return tuple(sum((x[k] * y[n - k] for k in range(n + 1)), F(0))
                 for n in range(ORDER + 1))


def inv(x):
    assert x[0]
    out = [1 / x[0]]
    for n in range(1, ORDER + 1):
        out.append(-sum((x[k] * out[n - k] for k in range(1, n + 1)), F(0)) / x[0])
    return tuple(out)


def log1(x):
    """Formal log for a series with constant coefficient exactly one."""
    assert x[0] == 1
    h = add(x, scale(ONE, -1))
    power, out = ONE, ZERO
    for k in range(1, ORDER + 1):
        power = mul(power, h)
        out = add(out, scale(power, F((-1) ** (k + 1), k)))
    return out


def exp0(x):
    """Formal exponential for a series with zero constant coefficient."""
    assert x[0] == 0
    power, out = ONE, ONE
    for k in range(1, ORDER + 1):
        power = mul(power, x)
        out = add(out, scale(power, F(1, math.factorial(k))))
    return out


def total(seq):
    out = ZERO
    for x in seq:
        out = add(out, x)
    return out


@lru_cache(None)
def g_series(x):
    xx, bx = dot(x, x), dot(B, x)
    den_inv = inv(series(1, -2 * bx, dot(B, B) * xx))
    return tuple(mul(series(v, -xx * b), den_inv) for v, b in zip(x, B))


@lru_cache(None)
def edge_log(x, y):
    """Compute log(length/a) from the coordinate series, not chord factors."""
    assert dist2(x, y) == A * A
    delta = tuple(add(v, scale(w, -1)) for v, w in zip(g_series(x), g_series(y)))
    squared = scale(total(mul(v, v) for v in delta), 1 / (A * A))
    return scale(log1(squared), F(1, 2))


@lru_cache(None)
def u_series(x):
    return scale(log1(series(1, -2 * dot(B, x), dot(B, B) * dot(x, x))), -1)


def avg_neighbor(fn, x):
    return scale(total(fn(shift(x, i, sign)) for i in range(3) for sign in (-1, 1)), F(1, 6))


@lru_cache(None)
def star(x):
    return scale(total(edge_log(x, shift(x, i, sign))
                       for i in range(3) for sign in (-1, 1)), F(1, 6))


@lru_cache(None)
def corrected(x):
    return scale(add(scale(star(x), 3), scale(avg_neighbor(star, x), -1)), F(1, 2))


def eta(fn, x, y):
    return add(edge_log(x, y), scale(add(fn(x), fn(y)), F(-1, 2)))


def derivative(s, n):
    return math.factorial(n) * s[n]


def finite_geometry_check():
    points = tuple(tuple(A * n for n in v) for v in
                   ((0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1),
                    (1, 2, -1), (-2, 1, 3), (3, -2, 0), (-1, -1, 2)))
    t, s = F(2, 7), F(-1, 9)
    pairs = 0
    for x, y in combinations(points, 2):
        assert dist2(g(x, t), g(y, t)) * q(x, t) * q(y, t) == dist2(x, y)
        pairs += 1
    triangles = 0
    for x in points:
        assert g(g(x, t), s) == g(x, t + s)
        for i in range(3):
            xp, xm = shift(x, i, 1), shift(x, i, -1)
            # Square G8, so no square-root approximation enters.
            ratio_squared = (4 * dist2(g(xp, t), g(x, t)) * dist2(g(xm, t), g(x, t))
                             / (A * A * dist2(g(xp, t), g(xm, t))))
            assert ratio_squared == 1 / q(x, t) ** 2
            triangles += 1
    return points, {"chord_pairs": pairs, "group_compositions": len(points),
                    "triangle_scales": triangles}


def local_series_check(points):
    b2 = dot(B, B)
    checked = 0
    for x in points:
        # The independent coordinate calculation reproduces the averaging identity.
        assert star(x) == scale(add(u_series(x), avg_neighbor(u_series, x)), F(1, 2))
        pu = avg_neighbor(u_series, x)
        p2u = avg_neighbor(lambda y: avg_neighbor(u_series, y), x)
        lap2 = add(add(p2u, scale(pu, -2)), u_series(x))
        assert corrected(x) == add(u_series(x), scale(lap2, F(-1, 4)))
        for i in range(3):
            y = shift(x, i, 1)
            raw, simple, improved = edge_log(x, y), eta(star, x, y), eta(corrected, x, y)
            midpoint = tuple((v + w) / 2 for v, w in zip(x, y))
            assert derivative(raw, 1) == 2 * dot(B, midpoint)
            assert derivative(simple, 1) == 0
            assert derivative(simple, 2) == A * A * b2 / 3
            assert all(derivative(improved, j) == 0 for j in (1, 2, 3))
            assert derivative(improved, 4) == F(-2, 3) * A ** 4 * b2 ** 2
            checked += 1
    return {"formal_order": ORDER, "axis_edges": checked,
            "simple_eta_second_derivative": str(A * A * b2 / 3),
            "corrected_eta_fourth_derivative": str(F(-2, 3) * A ** 4 * b2 ** 2)}


def scalar_avg(fn, x):
    return sum((fn(shift(x, i, sign)) for i in range(3) for sign in (-1, 1)), F(0)) / 6


def polynomial_check(points):
    monomial_count = 0
    for powers in product(range(4), repeat=3):
        if sum(powers) > 3:
            continue
        def p(x):
            return math.prod(v ** k for v, k in zip(x, powers))
        for x in points:
            val = scalar_avg(lambda y: scalar_avg(p, y), x) - 2 * scalar_avg(p, x) + p(x)
            assert val == 0
        monomial_count += 1
    return {"monomials_of_degree_at_most_3": monomial_count,
            "evaluations": monomial_count * len(points)}


def partition_check():
    vertices = tuple(tuple(A * n for n in v) for v in product((0, 1), repeat=3))
    edges = tuple((i, j) for i, j in combinations(range(8), 2)
                  if dist2(vertices[i], vertices[j]) == A * A)
    eta_simple = tuple(eta(star, vertices[i], vertices[j]) for i, j in edges)
    eta_improved = tuple(eta(corrected, vertices[i], vertices[j]) for i, j in edges)
    z0 = F(0)
    e1, e2 = F(0), F(0)
    z_simple, n_simple, z_improved, n_improved = ZERO, ZERO, ZERO, ZERO
    for spins in product((-1, 1), repeat=8):
        bonds = tuple(spins[i] * spins[j] for i, j in edges)
        en = sum(bonds)
        nplus = sum(b == 1 for b in bonds)
        # beta0=(log 2)/2, after a configuration-independent rescaling.
        weight = F(2 ** nplus)
        z0 += weight
        e1 += weight * en
        e2 += weight * en * en
        for edge_eta, name in ((eta_simple, "simple"), (eta_improved, "improved")):
            h = total(scale(es, bond) for es, bond in zip(edge_eta, bonds))
            factor = exp0(h)
            if name == "simple":
                z_simple = add(z_simple, scale(factor, weight))
                n_simple = add(n_simple, scale(factor, weight * en))
            else:
                z_improved = add(z_improved, scale(factor, weight))
                n_improved = add(n_improved, scale(factor, weight * en))
    variance = e2 / z0 - (e1 / z0) ** 2
    simple_response = mul(n_simple, inv(z_simple))
    improved_response = mul(n_improved, inv(z_improved))
    b2 = dot(B, B)
    assert variance == F(4352, 225)
    assert derivative(simple_response, 1) == 0
    assert derivative(simple_response, 2) == A * A * b2 / 3 * variance
    assert all(derivative(improved_response, j) == 0 for j in (1, 2, 3))
    assert derivative(improved_response, 4) == F(-2, 3) * A ** 4 * b2 ** 2 * variance
    return {"vertices": len(vertices), "edges": len(edges), "spin_configurations": 256,
            "base_beta": "(log 2)/2, not beta_c",
            "energy_variance": str(variance),
            "simple_energy_second_derivative": str(derivative(simple_response, 2)),
            "corrected_energy_first_three_derivatives": [str(derivative(improved_response, j))
                                                         for j in (1, 2, 3)],
            "corrected_energy_fourth_derivative": str(derivative(improved_response, 4))}


def main():
    points, geometry = finite_geometry_check()
    result = {"status": "passed", "arithmetic": "integer/Fraction, no floating point",
              "a": str(A), "b": [str(x) for x in B],
              "finite_geometry": geometry,
              "local_series": local_series_check(points),
              "polynomial": polynomial_check(points),
              "finite_gibbs": partition_check(),
              "scope": "finite algebra only; no critical scaling or Ward-defect estimate"}
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
