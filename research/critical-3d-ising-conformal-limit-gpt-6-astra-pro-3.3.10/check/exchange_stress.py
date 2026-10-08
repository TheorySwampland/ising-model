"""Exact finite checks for the exchange / oriented-plaquette Ward note.

Run: uv run --no-project python check/exchange_stress.py
Only standard-library rational arithmetic is used.  This verifies new finite
identities and the sign / factor 2 in the continuum stencil, not a scaling limit.
"""

from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json


def two_power(n):
    return Q(2 ** n, 1) if n >= 0 else Q(1, 2 ** (-n))


def mono(s, mask):
    result = 1
    for i, spin in enumerate(s):
        if mask & (1 << i):
            result *= spin
    return result


def transpose_checks():
    # beta = log(2)/2; all 2^10 exterior configurations are checked.
    count = 0
    conditional_score_count = 0
    for exterior in product((-1, 1), repeat=10):
        A, B = sum(exterior[:5]), sum(exterior[5:])
        D = A - B
        states = list(product((-1, 1), repeat=2))
        weights = {
            s: two_power((s[0] * s[1] + A * s[0] + B * s[1] - 1) // 2)
            for s in states
        }
        ratios = {s: two_power((s[1] - s[0]) * D // 2) for s in states}
        m = (two_power(D) - 1) / (two_power(D) + 1)
        for s in states:
            assert ratios[s] == weights[(s[1], s[0])] / weights[s]
            residual = Q(0)
            if s[0] != s[1]:
                residual = (s[0] - m) / (1 - m * m)
            assert ratios[s] - 1 == -2 * m * residual
            conditional_score_count += 1
        for mask in range(4):
            lhs = sum(weights[s] * (ratios[s] - 1) * mono(s, mask) for s in states)
            rhs = sum(weights[s] * (mono((s[1], s[0]), mask) - mono(s, mask)) for s in states)
            assert lhs == rhs
            count += 1
    return count, conditional_score_count


def cycle_spin(s, direction):
    # T_pi moves the spin at k to k + direction.
    return tuple(s[(k - direction) % 4] for k in range(4))


def plaquette_checks():
    # The 16 exterior spins form four disjoint groups of four.  Their fields
    # take all 5^4 possible values; each is realizable on the actual lattice.
    count = 0
    formula_count = 0
    states = list(product((-1, 1), repeat=4))
    for A in product((-4, -2, 0, 2, 4), repeat=4):
        weights = {}
        ratios = {}
        for s in states:
            energy = sum(s[k] * s[(k + 1) % 4] + A[k] * s[k] for k in range(4))
            weights[s] = two_power(energy // 2)
            for direction in (-1, 1):
                delta = sum(A[k] * (s[(k + direction) % 4] - s[k]) for k in range(4))
                ratios[s, direction] = two_power(delta // 2)
        for s in states:
            for direction in (-1, 1):
                assert ratios[s, direction] == weights[cycle_spin(s, -direction)] / weights[s]
                formula_count += 1
        for mask in range(16):
            lhs = sum(weights[s] * (ratios[s, 1] - ratios[s, -1]) * mono(s, mask) for s in states)
            rhs = sum(weights[s] * (mono(cycle_spin(s, 1), mask) - mono(cycle_spin(s, -1), mask)) for s in states)
            assert lhs == rhs
            count += 1
    return count, formula_count


def shifted(p, axis, amount):
    p = list(p)
    p[axis] += amount
    return tuple(p)


def stencil_A(h, f, p, a):
    result = Q(0)
    for axis, transverse, sign in ((0, 1, 1), (1, 0, -1)):
        for direction in (-1, 1):
            middle = shifted(p, axis, direction * a / 2)
            dh = h(shifted(middle, transverse, a / 2)) - h(shifted(middle, transverse, -a / 2))
            result += sign * direction * dh * f(shifted(p, axis, direction * a))
    return result


def stencil_L(c, f, p, a):
    return sum(
        c(shifted(p, 0, direction * a / 2))
        * (f(shifted(p, 0, direction * a)) - f(p))
        for direction in (-1, 1)
    )


def stencil_checks():
    count = 0
    for a in (Q(1), Q(1, 2), Q(1, 4), Q(1, 8)):
        for p in product((Q(-2), Q(0), Q(3, 2)), repeat=2):
            # Nonzero first-order drift from the oriented cycle difference.
            assert stencil_A(lambda q: q[1], lambda q: q[0], p, a) / (2 * a * a) == 1
            # This witness has a nonzero O(a^2) error, and fixes its coefficient.
            observed = stencil_A(lambda q: q[0] * q[1], lambda q: q[0] ** 2, p, a) / (2 * a * a)
            assert observed == 2 * p[0] ** 2 + a * a / 2
            # The unoriented swap has a second-order operator instead.
            assert stencil_L(lambda q: 1, lambda q: q[0] ** 2, p, a) / (a * a) == 2
            observed = stencil_L(lambda q: q[0] ** 2, lambda q: q[0] ** 2, p, a) / (a * a)
            assert observed == 6 * p[0] ** 2 + a * a / 2
            count += 4
    # Every finite weighted circulation gives a skew matrix with zero row sum.
    J = {}
    for x, y in product(range(-1, 2), repeat=2):
        vertices = ((x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1))
        weight = Q(3 * x + y + 7, 5)
        for k, u in enumerate(vertices):
            v = vertices[(k + 1) % 4]
            J[u, v] = J.get((u, v), Q(0)) + weight
            J[v, u] = J.get((v, u), Q(0)) - weight
    vertices = {u for u, v in J}
    for u in vertices:
        assert sum(J.get((u, v), 0) for v in vertices) == 0
    for (u, v), value in J.items():
        assert value == -J[v, u]
    return count, len(vertices), len(J)


def closed_star(points):
    result = set(points)
    for point in points:
        for axis in range(3):
            for direction in (-1, 1):
                result.add(shifted(point, axis, direction))
    return result


def main():
    trans, conditional = transpose_checks()
    plaquette, cycle_ratios = plaquette_checks()
    stencil, rows, entries = stencil_checks()
    pair_support = closed_star(((0, 0, 0), (1, 0, 0)))
    plaquette_support = closed_star(((0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0)))
    assert len(pair_support) == 12
    assert len(plaquette_support) == 20
    result = {
        "status": "passed",
        "parameter": "beta = log(2)/2; exact rational arithmetic",
        "transposition_conditional_Ward_checks": trans,
        "transposition_normalized_pair_score_checks": conditional,
        "plaquette_conditional_Ward_checks": plaquette,
        "plaquette_Radon_Nikodym_formula_checks": cycle_ratios,
        "exact_polynomial_stencil_checks": stencil,
        "finite_circulation_rows": rows,
        "finite_circulation_directed_entries": entries,
        "pair_support_sites": len(pair_support),
        "plaquette_support_sites": len(plaquette_support),
        "scope": "Finite algebra, support, and stencil factors only; no critical-limit estimate is tested."
    }
    output = Path(__file__).with_suffix(".json")
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
