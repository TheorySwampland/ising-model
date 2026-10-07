"""Exact finite checks for ward-bridge.md; no critical extrapolation.

Run from the repository root with:
  uv run research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/check/ward_bridge.py
Only Python's standard library is required.
"""

from fractions import Fraction as F
from itertools import product, combinations
import json


def add(x, y):
    return tuple(a + b for a, b in zip(x, y))


def sub(x, y):
    return tuple(a - b for a, b in zip(x, y))


def scale(c, x):
    return tuple(c * a for a in x)


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def orbit(points):
    points = sorted(points)
    return tuple(sorted(sub(p, points[0]) for p in points))


def mq(neighbor_sum):
    """Exact m=tanh(beta*s), q=sech²(beta*s), beta=log(2)/2."""
    r = F(2) ** neighbor_sum
    return (r - 1) / (r + 1), 4 * r / (r + 1) ** 2


def star_walsh():
    star = [(0, 0, 0), (1, 0, 0), (-1, 0, 0),
            (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]
    score = []
    for sig in product((-1, 1), repeat=7):
        m, q = mq(sum(sig[1:]))
        p = (sig[0] - m) / q * F(sig[1] - sig[2], 2)
        score.append((sig, p))
    coeff = {}
    for size in range(0, 8, 2):
        for indices in combinations(range(7), size):
            value = F(0)
            for sig, p in score:
                monomial = 1
                for i in indices:
                    monomial *= sig[i]
                value += p * monomial / 128
            if value:
                coeff[indices] = value
    sums = {}
    for indices, value in coeff.items():
        if indices:
            key = orbit([star[i] for i in indices])
            sums[key] = sums.get(key, F(0)) + value
    target = orbit([(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)])
    expected = F(1, 4) * F(5, 4) ** 2 * F(3, 4) ** 2
    assert coeff[(0, 1, 3, 5)] == expected
    assert sums[target] == expected
    return {"local_four_spin_coefficient": str(expected),
            "translation_orbit_coefficient": str(sums[target]),
            "nonzero_local_walsh_term_count": len(coeff)}


def cube_check():
    vertices = list(product((0, 1), repeat=3))
    edges = [(i, j) for i in range(8) for j in range(i + 1, 8)
             if sum(abs(a - b) for a, b in zip(vertices[i], vertices[j])) == 1]
    neighbor = {i: [] for i in range(8)}
    for i, j in edges:
        neighbor[i].append(j)
        neighbor[j].append(i)
    coef = [F((-1) ** k * (1 + k % 5), 5) for k in range(len(edges))]
    rows = []
    for sig in product((-1, 1), repeat=8):
        aligned = sum(sig[i] == sig[j] for i, j in edges)
        weight = F(2 ** aligned)
        s = sum(c * sig[i] * sig[j] for c, (i, j) in zip(coef, edges))
        m, q = mq(sum(sig[j] for j in neighbor[0]))
        f = sig[0] * sig[3] * sig[5]
        dx_f = sig[3] * sig[5]
        v = sig[1] - sig[4]
        f_corrected = sig[0] * sig[3]
        dx_corrected = sig[3]
        rows.append((weight, s, (sig[0] - m) * f, q * dx_f,
                     (sig[0] - m) / q * v * f_corrected, v * dx_corrected))
    z = sum(row[0] for row in rows)
    avg = lambda k: sum(row[0] * row[k] for row in rows) / z
    var = sum(row[0] * row[1] ** 2 for row in rows) / z - avg(1) ** 2
    v_beta = F(256, 4225)  # sech²(6 beta), beta=log(2)/2.
    w = sum(c * c for c in coef)
    lower = v_beta ** 2 * w
    assert var >= lower > 0
    assert avg(2) == avg(3)
    assert avg(4) == avg(5)
    return {"cube_partition_integer": str(z), "bond_square_sum": str(w),
            "bond_variance": str(var), "rigorous_variance_lower_bound": str(lower),
            "dlr_identity": str(avg(2)), "corrected_dlr_identity": str(avg(4))}


def mobius_check():
    e = (F(2, 3), F(2, 3), F(1, 3))
    assert dot(e, e) == 1
    points = [(F(2), F(3), F(1)), (F(-1), F(2), F(4)),
              (F(1, 3), F(-1, 2), F(2))]
    for x in points:
        y = add(x, e)
        den = 1 - 2 * dot(e, y) + dot(y, y)
        ky = scale(1 / den, sub(y, scale(dot(y, y), e)))
        z = add(ky, e)
        reflected = sub(z, scale(2 * dot(e, z), e))
        inversion = scale(1 / dot(x, x), x)
        assert reflected == inversion
    return {"exact_rational_inversion_checks": len(points)}


if __name__ == "__main__":
    result = {"status": "passed", "star": star_walsh(),
              "cube": cube_check(), "mobius": mobius_check(),
              "scope": "finite algebra only; no critical-limit estimate"}
    output = json.dumps(result, indent=2) + "\n"
    from pathlib import Path
    Path(__file__).with_suffix(".json").write_text(output)
    print(output, end="")
