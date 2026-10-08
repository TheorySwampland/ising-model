"""Finite checks for reflection-stress-gap.md; no fitted Ising exponent.

The Ising-strip checks use exact rational arithmetic.  The cycle calculations
check the displayed trigonometric formula at finite N, not its asymptotic proof.
For rationality, the strip transfer and insertion matrices are both divided by
4*cosh(K)**2, not by the Perron eigenvalue lambda_0 used in the manuscript.
Thus the reported strip odd_eigenvalues can exceed one; they are not eigenvalues
of the manuscript's positive contraction.  Equal-eigenvalue obstructions and
commutator_lower_bound are unchanged by this common positive scalar rescaling.
The cycle transfer is already Perron-normalized.
Run with uv run --no-project python check/reflection_stress_gap.py.
"""

from fractions import Fraction as Q
from itertools import product
from math import cos, sin, pi, sqrt
from pathlib import Path
import json


def mv(a, v):
    return [sum(x * y for x, y in zip(row, v)) for row in a]


def mm(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def add(a, b, sign=1):
    return [[x + sign * y for x, y in zip(ar, br)]
            for ar, br in zip(a, b)]


def scaled(c, v):
    return [c * x for x in v]


def transpose(a):
    return [list(x) for x in zip(*a)]


def diag(v):
    return [[x if i == j else Q(0) for j in range(len(v))]
            for i, x in enumerate(v)]


def strip(t, q):
    states = list(product((1, -1), repeat=2))
    single = lambda s, u: (1 + t * s * u) / 2
    d = [q if s[0] == s[1] else 1 / q for s in states]
    transfer = [[d[i] * single(s[0], u[0]) * single(s[1], u[1]) * d[j]
                 for j, u in enumerate(states)] for i, s in enumerate(states)]
    m1 = diag([Q(s[0]) for s in states])
    m2 = diag([Q(s[1]) for s in states])
    w = add(mm(mm(m1, transfer), m2), mm(mm(m2, transfer), m1), -1)
    direct = [[transfer[i][j] * (s[0] * u[1] - s[1] * u[0])
               for j, u in enumerate(states)] for i, s in enumerate(states)]
    assert w == direct
    assert w == [[-x for x in row] for row in transpose(w)]
    assert all(x > 0 for row in transfer for x in row)
    ga = [Q(1), Q(0), Q(0), Q(-1)]
    gb = [Q(0), Q(1), Q(-1), Q(0)]
    ea = [Q(1), Q(0), Q(0), Q(1)]
    eb = [Q(0), Q(1), Q(1), Q(0)]
    assert mv(transfer, ga) == scaled(t * q * q, ga)
    assert mv(transfer, gb) == scaled(t / (q * q), gb)
    assert mv(w, ga) == scaled(1 - t * t, gb)
    assert mv(w, gb) == scaled(-(1 - t * t), ga)
    assert mv(w, ea) == [0] * 4 and mv(w, eb) == [0] * 4
    for s in states:
        for u in states:
            v = lambda a, b: a[0] * b[1] - a[1] * b[0]
            assert v(u, s) == -v(s, u)
            assert v(tuple(-x for x in s), tuple(-x for x in u)) == v(s, u)
            assert v(s[::-1], u[::-1]) == -v(s, u)
    if q == 1:
        # Equal eigenvalues, nonzero block: the commutator equation has no solution.
        assert t * q * q == t / (q * q)
        assert dot(ga, mv(w, gb)) == -2 * (1 - t * t) != 0
        vacuum = [Q(1, 2)] * 4
        plus = add(m1, m2)
        minus = add(m1, m2, -1)
        assert mv(plus, vacuum) == ga
        assert mv(minus, vacuum) == gb
        assert mv(w, vacuum) == [0] * 4
    else:
        primitive = (1 - t * t) / (t * (q * q - q ** -2))
        assert primitive > 0
        # In the orthonormal odd basis, Q_ab=Q_ba=-primitive.
        gap = t * (q * q - q ** -2)
        assert gap * (-primitive) == -(1 - t * t)
    return {"t": str(t), "exp_J_over_2": str(q),
            "odd_eigenvalues": [str(t * q * q), str(t / (q * q))],
            "odd_insertion_magnitude": str(1 - t * t),
            "commutator_lower_bound": None if q == 1 else str(primitive)}


def cycle(n):
    angle = 2 * pi / n
    delta = sin(pi / n) ** 2
    psi = 1 / sqrt(n)
    h = [sin(angle * s) for s in range(n)]
    vforward = [cos(angle * (s + 0.5)) for s in range(n)]
    # Applying W needs just its two oriented off-diagonal entries.
    u = [psi * (vforward[s] - vforward[(s - 1) % n]) / 4
         for s in range(n)]
    expected = [-sin(pi / n) * x / (2 * sqrt(n)) for x in h]
    tu = [u[s] / 2 + (u[(s - 1) % n] + u[(s + 1) % n]) / 4
          for s in range(n)]
    uv2 = sum(x * x for x in u)
    ef2 = sum(x * x for x in vforward) / (2 * n)
    errors = {
        "insertion_vector": max(abs(a - b) for a, b in zip(u, expected)),
        "eigenvector": max(abs(a - (1 - delta) * b) for a, b in zip(tu, u)),
        "vector_norm": abs(uv2 - delta / 8),
        "slab_second_moment": abs(ef2 - 1 / 4),
        "half_derivative_equality": abs(uv2 / delta - ef2 / 2),
    }
    assert max(errors.values()) < 2e-12
    return {"N": n, "delta": delta, "errors": errors,
            "half_primitive_norm": sqrt(uv2 / delta),
            "full_primitive_norm": sqrt(uv2) / delta}


def main():
    strips = [strip(t, q) for t in (Q(1, 3), Q(3, 5), Q(4, 5))
              for q in (Q(1), Q(5, 4), Q(3, 2))]
    near = [strip(Q(3, 5), 1 + Q(1, n)) for n in (4, 16, 64, 256)]
    cycles = [cycle(n) for n in (5, 8, 16, 32, 64, 128)]
    result = {"status": "passed",
              "transfer_normalization": (
                  "Ising-strip matrices are S = T_raw / (4 cosh(K)^2) and "
                  "V = W_raw / (4 cosh(K)^2), not Perron-normalized. The manuscript "
                  "uses T_raw / lambda_0 and W_raw / lambda_0. The cycle transfer "
                  "T_N = I/2 + (S_shift + S_shift*)/4 is Perron-normalized."),
              "field_scope": (
                  "In both strip-case arrays, odd_eigenvalues and "
                  "odd_insertion_magnitude refer to the jointly rescaled S and V; "
                  "odd_eigenvalues may exceed one. The commutator obstruction and "
                  "commutator_lower_bound are invariant under this common positive "
                  "scalar rescaling and apply to the manuscript normalization. "
                  "Cycle fields use the manuscript normalization."),
              "exact_strip_cases": strips,
              "near_degenerate_positive_coupling_cases": near,
              "cycle_formula_checks": cycles,
              "scope": "Finite checks; proofs and infinite-volume limits are in the manuscript."}
    dest = Path(__file__).with_suffix(".json")
    dest.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"status": "passed", "exact_strip_cases": len(strips) + len(near),
                      "cycle_cases": len(cycles), "output": str(dest)}))


if __name__ == "__main__":
    main()
