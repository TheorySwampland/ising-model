"""One fixed symbolic identity check and one six-spin original-law certificate.

This script does not scan parameters, run a previous checker, or import an
earlier project's numerical helpers.  The analytic proof remains in the main.
"""

from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json

import sympy as sp


def inverse(matrix):
    n = len(matrix)
    a = [list(row) + [F(i == j) for j in range(n)]
         for i, row in enumerate(matrix)]
    for j in range(n):
        pivot = next(i for i in range(j, n) if a[i][j])
        a[j], a[pivot] = a[pivot], a[j]
        scale = a[j][j]
        a[j] = [x / scale for x in a[j]]
        for i in range(n):
            if i != j:
                scale = a[i][j]
                a[i] = [x - scale * y for x, y in zip(a[i], a[j])]
    return [row[n:] for row in a]


def matvec(matrix, vector):
    return [sum((x * y for x, y in zip(row, vector)), F(0)) for row in matrix]


def dot(a, b):
    return sum((x * y for x, y in zip(a, b)), F(0))


def symbolic_check():
    b, a = sp.symbols("b a", positive=True)
    z = b**2
    k = b * (3 + z) / (1 + 3 * z)
    q = (1 - z)**3 / (1 + 3 * z)**2
    f = (3 + z) / (1 + 3 * z)
    g = (1 - z) / (1 + 3 * z)
    amplitude_squared = f**2 * (1 - z)
    integral_f2 = 3 * amplitude_squared * b * (a + 1 / (1 - z))
    m0 = k + 3 * q * b * a
    contrast = integral_f2 * (amplitude_squared - q * integral_f2 / m0) / (2 * k)
    h_equal = 6 * g * (1 - g) * (1 + 4 * g)
    denominator_m = (3 + z) * (1 + 3 * z) + 3 * (1 - z)**3 * a
    t_polynomial = 3 - 93 * z + 33 * z**2 - 7 * z**3
    numerator_n = (3 + z) * (1 + 22 * z - 7 * z**2) + (1 - z) * t_polynomial * a
    remainder = 24 * z * (1 - z) * numerator_n / ((1 + 3 * z)**3 * denominator_m)
    assert sp.factor(1 - k**2 - q) == 0
    assert sp.factor(2 * h_equal - contrast - remainder) == 0
    rational_upper_a = 1 + z / (3 * (1 - z))
    p4 = 9 - 42 * z + 144 * z**2 - 54 * z**3 + 7 * z**4
    assert sp.factor(numerator_n.subs(a, rational_upper_a) - 2 * p4 / 3) == 0
    quadratic = 90 * (z - sp.Rational(7, 30))**2 + sp.Rational(41, 10)
    assert sp.factor(p4 - quadratic - 54 * z**2 * (1 - z) - 7 * z**4) == 0

    x, y, zz, h, pair_margin, equal_margin = sp.symbols("x y zz h pair_margin equal_margin")
    pairs = [(x, y), (x, zz), (y, zz)]
    raw = (h * sum(u**3 * v + u * v**3 for u, v in pairs)
           + (pair_margin - 2 * h) * sum(u**2 * v**2 for u, v in pairs)
           + (equal_margin / 3 - pair_margin) * x * y * zz * (x + y + zz))
    paid = (h * sum(u * v * (u - v)**2 for u, v in pairs)
            + pair_margin * ((x * y - y * zz)**2 + (y * zz - zz * x)**2
                             + (zz * x - x * y)**2) / 2
            + equal_margin * x * y * zz * (x + y + zz) / 3)
    assert sp.expand(raw - paid) == 0
    return {
        "one_fixed_symbolic_design": True,
        "free_symbols": ["b", "a"],
        "physical_specialization": "0 < b < 1; z=b^2; a=atanh(b)/b",
        "analytic_remainder_identity": str(sp.factor(remainder)),
        "polynomial_n": str(sp.expand(numerator_n)),
        "upper_a_substitution": str(sp.factor(numerator_n.subs(a, rational_upper_a))),
        "positive_quadratic": str(sp.expand(quadratic)),
        "symmetric_quartic_identity": "exactly zero after expansion",
        "assertions": 5,
    }


def original_law_check():
    n = 6
    tangents = [F(2, 3), F(3, 4)] * 3
    edges = [(i, (i + 1) % n, tangents[i]) for i in range(n)]
    states = []
    for sigma in product((-1, 1), repeat=n):
        mass = F(1)
        for i, j, t in edges:
            mass *= 1 + t * sigma[i] * sigma[j]
        assert mass > 0
        states.append((sigma, mass))
    partition = sum((mass for _, mass in states), F(0))
    probabilities = [(sigma, mass / partition) for sigma, mass in states]
    G = [[sum((mass * sigma[i] * sigma[j] for sigma, mass in probabilities), F(0))
          for j in range(n)] for i in range(n)]
    c = [[g * g for g in row] for row in G]
    Q = inverse(c)
    assert all(Q[i][j] < 0 for i in range(n) for j in range(n) if i != j)
    assert all(G[i][j] == F(2, 3) for i, j in [(0, 2), (0, 4), (2, 4)])

    def quantities(weights, observers=None):
        response = matvec(G, weights)
        p = [value * value for value in response]
        variance = dot(weights, response)
        fourth = sum((mass * sum(w * spin for w, spin in zip(weights, sigma))**4
                      for sigma, mass in probabilities), F(0))
        K = (3 * variance**2 - fourth) / 2
        D0 = sum((w * value**3 for w, value in zip(weights, response)), F(0))
        I = list(range(n)) if observers is None else observers
        window_c = [[c[i][j] for j in I] for i in I]
        window_p = [p[i] for i in I]
        energy = dot(window_p, matvec(inverse(window_c), window_p))
        return {"weights": weights, "observers": I, "F": response, "p": p,
                "C": variance, "EX4": fourth, "K": K, "D0": D0,
                "energy": energy, "remainder": 2 * K - energy - D0,
                "normalized_remainder": (2 * K - energy - D0) / variance**2}

    weights = [F(1), F(0), F(2), F(0), F(3), F(0)]
    actual = quantities(weights)
    window = quantities(weights, [1, 3, 5])
    equal = quantities([F(1), F(0)] * 3)
    pair = quantities([F(1), F(0), F(1), F(0), F(0), F(0)])
    g = F(2, 3)
    h = g * (1 - g**2)
    # The actual finite observer array has rotation by two vertices.  Its
    # three pair energies and three squared-label coefficients agree.
    assert actual["remainder"] == 20 * h + 13 * pair["remainder"] + 12 * equal["remainder"]
    assert actual["remainder"] > 0
    assert equal["remainder"] > 0
    assert pair["remainder"] > 0
    assert window["energy"] <= actual["energy"]
    assert window["remainder"] >= actual["remainder"]
    # This example lies outside the B18 source-pair sufficient test.
    source_weights = [F(1), F(2), F(3)]
    ordered_balance_tests = [g * source_weights[i] >= F(4, 5) * source_weights[j]
                             for i in range(3) for j in range(3) if i != j]
    assert not all(ordered_balance_tests)
    return {"states": len(states), "edges": edges, "arc_products": [F(1, 2)] * 3,
            "source_sites": [0, 2, 4], "G": G, "c": c, "Q": Q,
            "partition": partition, "actual": actual, "source_free_window": window,
            "equal_source": equal, "two_source": pair,
            "ordered_b18_balance_tests": ordered_balance_tests,
            "retained_polynomial_identity": "R(1,2,3) = 20 h + 13 R(1,1,0) + 12 R(1,1,1)"}


def encode(value):
    if isinstance(value, F):
        return str(value)
    if isinstance(value, dict):
        return {k: encode(v) for k, v in value.items()}
    if isinstance(value, (tuple, list)):
        return [encode(v) for v in value]
    return value


def main():
    result = {"symbolic": symbolic_check(), "finite_original_law": original_law_check()}
    destination = Path(__file__).with_suffix(".json")
    if destination.exists():
        raise RuntimeError("Refusing to overwrite a saved mathematical result")
    destination.write_text(json.dumps(encode(result), indent=2) + "\n")
    print("PASS: one fixed symbolic design and one 64-state original Ising law")
    print("No previous-batch mathematical checker, graph scan, or parameter optimization ran.")
    for label in ("actual", "source_free_window", "equal_source", "two_source"):
        print(label + " remainder = " + str(result["finite_original_law"][label]["remainder"]))
    print("saved " + destination.name)


if __name__ == "__main__":
    main()
