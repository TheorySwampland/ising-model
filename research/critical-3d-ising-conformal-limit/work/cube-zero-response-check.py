"""Exact polynomial certificate for the uniformly coupled free Ising cube.

Run with: uv run research/critical-3d-ising-conformal-limit/work/cube-zero-response-check.py
Only the Python standard library is used. No numerical temperatures are sampled.
"""

from functools import cache
from itertools import combinations_with_replacement, product
from math import comb


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def polynomial(coefficients):
    """Canonical integer coefficient tuple, in increasing degree."""
    coefficients = list(coefficients)
    while len(coefficients) > 1 and coefficients[-1] == 0:
        coefficients.pop()
    return tuple(coefficients)


ZERO = (0,)
ONE = (1,)


def add(*polynomials):
    result = [0] * max(map(len, polynomials), default=1)
    for coefficients in polynomials:
        for degree, coefficient in enumerate(coefficients):
            result[degree] += coefficient
    return polynomial(result)


def scale(coefficients, scalar):
    return polynomial(scalar * coefficient for coefficient in coefficients)


def multiply(*polynomials):
    result = ONE
    for coefficients in polynomials:
        value = [0] * (len(result) + len(coefficients) - 1)
        for i, a in enumerate(result):
            for j, b in enumerate(coefficients):
                value[i + j] += a * b
        result = polynomial(value)
    return result


def divide_integer(coefficients, divisor):
    require(all(value % divisor == 0 for value in coefficients), "Nonintegral coefficient")
    return polynomial(value // divisor for value in coefficients)


def positive_on_unit_interval(coefficients, strict):
    """Certify P(q) using nonnegative coefficients of (1+s)^d P(s/(1+s))."""
    degree = len(coefficients) - 1
    certificate = tuple(
        sum(coefficients[k] * comb(degree - k, i - k) for k in range(i + 1))
        for i in range(degree + 1)
    )
    require(min(certificate) >= 0, "A transformed coefficient is negative")
    require(not strict or max(certificate) > 0, "A strict certificate vanishes")
    return certificate


vertices = tuple(range(8))
edges = tuple((x, y) for x in vertices for y in vertices if x < y and (x ^ y).bit_count() == 1)
require(len(edges) == 12, "Incorrect cube edge set")
states = tuple(
    (sigma, sum(sigma[x] != sigma[y] for x, y in edges))
    for sigma in product((-1, 1), repeat=8)
)


@cache
def moment(labels):
    coefficients = [0] * 13
    for sigma, cut in states:
        value = 1
        for x in labels:
            value *= sigma[x]
        coefficients[cut] += value
    return divide_integer(polynomial(coefficients), 2)


def character(p, x):
    return (-1) ** (p & x).bit_count()


partition = moment(())
two_point = tuple(moment((0, x)) for x in vertices)
eigenvalue = tuple(
    add(*(scale(two_point[x], character(p, x)) for x in vertices)) for p in vertices
)
representative = tuple(eigenvalue[p] for p in (0, 1, 3, 7))
for p in vertices:
    require(eigenvalue[p] == representative[p.bit_count()], "Cube symmetry failed")

denominator = multiply(*representative)
complement = tuple(multiply(*(representative[j] for j in range(4) if j != k)) for k in range(4))
inverse_numerator = tuple(
    divide_integer(
        add(*(scale(complement[p.bit_count()], character(p, x)) for p in vertices)), 8
    )
    for x in vertices
)
for x in vertices:
    convolution = add(*(multiply(two_point[y], inverse_numerator[x ^ y]) for y in vertices))
    require(convolution == (denominator if x == 0 else ZERO), "Exact inverse identity failed")
for x in vertices[1:]:
    positive_on_unit_interval(scale(inverse_numerator[x], -1), strict=True)

distinct_count = 0
repeated_count = 0
distinct_numerator = set()
for a, b, c in combinations_with_replacement(vertices, 3):
    fourth_defect = tuple(
        add(
            multiply(two_point[y ^ a], two_point[b ^ c]),
            multiply(two_point[y ^ b], two_point[a ^ c]),
            multiply(two_point[y ^ c], two_point[a ^ b]),
            scale(multiply(partition, moment((y, a, b, c))), -1),
        )
        for y in vertices
    )
    distinct = len({a, b, c}) == 3
    for x in vertices:
        numerator = add(*(multiply(inverse_numerator[x ^ y], fourth_defect[y]) for y in vertices))
        positive_on_unit_interval(numerator, strict=distinct)
        if distinct:
            distinct_count += 1
            distinct_numerator.add(numerator)
        else:
            repeated_count += 1
            repeated = a if a == b else b
            other = c if a == b else a
            expected = scale(multiply(two_point[repeated ^ other], denominator), 2) if x == repeated else ZERO
            require(numerator == expected, "Repeated-label identity failed")

require(distinct_count == 448 and repeated_count == 512, "Incorrect source-row count")
require(len(distinct_numerator) == 15, "Incorrect distinct-polynomial count")
require({len(value) - 1 for value in distinct_numerator} == {51}, "Unexpected numerator degree")
print("PASS: 256 configurations, exact inverse identity, 7 strictly negative precision entries.")
print("PASS: 448 strictly positive distinct-source rows, 512 exact repeated-source rows.")
print("PASS: all 15 degree-51 numerators have nonnegative integer transformed coefficients.")
