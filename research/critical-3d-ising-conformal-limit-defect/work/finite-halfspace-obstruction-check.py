"""Exact algebra for msg/halfspace-tube-certificate.md.

Run: uv run --with sympy python <path-to-this-file>
No numerical value of the three-dimensional critical coupling is used.
"""

from collections import Counter
from itertools import product

import sympy as sp


def cube_polynomial():
    t = sp.symbols("t")
    edges = []
    for offset in (0, 4):
        edges += [
            (offset, offset + 1, 1),
            (offset + 2, offset + 3, 1),
            (offset, offset + 2, 1),
            (offset + 1, offset + 3, 1),
        ]
    edges += [(i, i + 4, 1 if i < 2 else -1) for i in range(4)]
    coefficients = {0: Counter(), 3: Counter()}
    for mask in range(1 << len(edges)):
        boundary, sign = 0, 1
        for index, (a, b, coupling_sign) in enumerate(edges):
            if (mask >> index) & 1:
                boundary ^= (1 << a) | (1 << b)
                sign *= coupling_sign
        if boundary in coefficients:
            coefficients[boundary][mask.bit_count()] += sign
    denominator = sum(c * t**n for n, c in coefficients[0].items())
    numerator = sum(c * t**n for n, c in coefficients[3].items())
    assert sp.expand(denominator - (1 - t**2) ** 2 * (1 + 2*t**2 + 5*t**4)) == 0
    assert sp.expand(numerator - t * (1 - t**2) ** 2 * (1 + t**2) * (1 + 3*t**2)) == 0
    difference = sp.factor(numerator / denominator - (t + t**3) / (1 + t**4))
    expected = t**3 * (1 - t**2) * (1 + t**2) * (1 - 3*t**2) / ((1 + t**4) * (1 + 2*t**2 + 5*t**4))
    assert sp.cancel(difference - expected) == 0
    print("Cube difference:", difference)


def transfer_crossing_certificate():
    q, r, c = sp.symbols("q r c")
    t = (q - 1) / (q + 1)
    k = (q*q + 1) ** 2 / (q * (q*q - 1))
    w = r / t
    # Any equality of the stated tube/ladder rates has a common root.
    tube = sp.together(w**4 + 1 - k*(k + c)*w*(w - 1)**2).as_numer_denom()[0]
    ladder = (q - 1)*r*r - (q*q + 1)*r + q*(q - 1)
    crossing = sp.resultant(tube, ladder, r)
    norm = sp.factor(sp.resultant(crossing, c*c - 2, c))
    nonzero_factor = 4*q**6 * (q - 1)**18 * (q + 1)**4 * (q*q + 1)**4
    polynomial = sp.Poly(sp.cancel(norm / nonzero_factor), q)
    assert polynomial.degree() == 22
    assert polynomial.LC() == 1
    # q=(5u+2)/(2u+2) maps u>0 bijectively onto 1<q<5/2.
    certificate = polynomial.transform(sp.Poly(5*q + 2, q), sp.Poly(2*q + 2, q))
    assert len(certificate.all_coeffs()) == 23
    assert all(coefficient < 0 for coefficient in certificate.all_coeffs())
    print("Crossing polynomial:", polynomial.as_expr())
    print("Transformed coefficient, degree 22 down to 0:", certificate.all_coeffs())
    print("Every transformed coefficient is strictly negative: no rate crossing on 1<q<5/2.")


def transfer_characteristic():
    q, ell = sp.symbols("q ell")
    states = list(product((-1, 1), repeat=4))

    def energy(state):
        a, b, c, d = state
        return a*b + b*c + c*d - d*a

    def entry(left, right):
        exponent = 3 + (energy(left) + energy(right)) // 4 + sum(a*b for a, b in zip(left, right)) // 2
        return q**exponent

    # The magnetic rotations act transitively on each E=+2 or E=-2 class.
    # Their invariant subspace contains the unique positive PF vector.
    representatives = [next(state for state in states if energy(state) == e) for e in (2, -2)]
    quotient = sp.Matrix([
        [sum(entry(left, right) for right in states if energy(right) == e) for e in (2, -2)]
        for left in representatives
    ])
    a = (q*q - 1)*(q*q + 1)**2
    d = q*(q*q - 1)**2
    trace = (q + 1)**2 * (q*q + 1)**2
    determinant = q*q * (q - 1)**2 * (q + 1)**6
    assert sp.expand(quotient.trace() - trace) == 0
    assert sp.expand(quotient.det() - determinant) == 0
    positive_first = [state for state in states if state[0] == 1]
    odd = sp.Matrix([
        [entry(left, right) - entry(left, tuple(-spin for spin in right)) for right in positive_first]
        for left in positive_first
    ])
    expected = ((ell*ell - a*ell + d*d)**2 - 2*d*d*ell*ell)**2
    assert sp.expand(odd.charpoly(ell).as_expr() - expected) == 0
    print("Exact tube even PF quadratic and odd characteristic polynomial verified.")


if __name__ == "__main__":
    cube_polynomial()
    transfer_characteristic()
    transfer_crossing_certificate()
