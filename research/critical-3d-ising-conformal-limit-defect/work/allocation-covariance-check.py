"""Exact certificates for msg/allocation-covariance-obstruction.md.

Run: uv run --with sympy python <path-to-this-file>
"""

from collections import Counter
from itertools import product

import sympy as sp


def square_counterexample():
    x = sp.symbols("x", positive=True)
    counts = [Counter() for _ in range(6)]
    for state in product((-1, 1), repeat=8):
        sigma, tau = state[:4], state[4:]
        alpha = [sigma[i] * tau[i] for i in range(4)]
        exponent = sum(
            sigma[i] * sigma[(i + 1) % 4] + tau[i] * tau[(i + 1) % 4]
            for i in range(4)
        )
        exponent += alpha[0] + alpha[2] - (alpha[1] + alpha[3]) // 2
        observables = (
            1,
            alpha[1],
            alpha[3],
            alpha[1] * alpha[3],
            sigma[1] * sigma[3],
            sigma[1] * tau[3],
        )
        for counter, observable in zip(counts, observables):
            counter[exponent] += observable
    polynomials = [sum(n * x**power for power, n in counter.items()) for counter in counts]
    partition, a, b, ab, spin, mixed = polynomials
    numerator = sp.factor(partition * ab - a*b - spin*spin - mixed*mixed)
    hyperbolic_sine = (x*x - x**-2) / 2
    hyperbolic_cosine = (x*x + x**-2) / 2
    expected = 4096 * hyperbolic_sine**6 * hyperbolic_cosine * (
        1 + hyperbolic_cosine - hyperbolic_cosine**2
    )
    assert sp.expand(numerator - expected) == 0
    print("Square Z²(Cov−L²−M²):", numerator)
    print("Verified: 4096 sinh(2β)^6 cosh(2β) [1+cosh(2β)−cosh(2β)^2].")


def diamond_chain_counterexample():
    u, z = sp.symbols("u z", positive=True)
    a = 1 + (1 + u) * z
    b = 1 + (1 - u) * z
    determinant = sp.expand((a*a + 1) * (b*b + 1) - 4 * (1 + z)**2)
    assert sp.expand(determinant - z*z * (2 + (1 - u*u)*z)**2) == 0
    tuned_odd_square = (a*a - 1) * (b*b - 1)
    assert sp.expand(determinant - tuned_odd_square - 4*u*u*z*z) == 0
    print("Tuned diamond: det(even) − odd eigenvalue² = 4 u² z² > 0.")
    odd_square = (1 - u*u) * z*z * (2 + (1 + u)*z)**2
    ratio = sp.factor(determinant / odd_square)
    # tanh h = 1/5, tanh J = 1/10, z = sinh(2J)^2.
    exact = sp.factor(ratio.subs({u: sp.Rational(1, 5), z: sp.Rational(400, 9801)}))
    assert exact == sp.Rational(277389025, 268857816)
    assert exact > 1
    print("Diamond allocation rate / spin rate²:", ratio)
    print("Exact admissible witness:", exact, "> 1")


if __name__ == "__main__":
    square_counterexample()
    diamond_chain_counterexample()
