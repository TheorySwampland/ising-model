"""Exact finite polynomial checks for batch 21; Python standard library only.

Run with uv run python checks/batch21-noise-polynomials.py.
This checks coefficients, not an Ising limit, a uniform analytic estimate,
or the correctness of an imported theorem.
"""

from hashlib import sha256
from math import comb
from pathlib import Path
import json


def trim(a):
    while a and a[-1] == 0:
        a.pop()
    return a


def add(a, b, factor=1):
    c = a[:] + [0] * max(0, len(b) - len(a))
    for j, x in enumerate(b):
        c[j] += factor * x
    return trim(c)


def mul(a, b):
    c = [0] * (len(a) + len(b))
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] += x * y
    return trim(c)


# Bernoulli raw moments are pi at every positive order.  The general
# raw-moment/cumulant recurrence computes kappa_n as a polynomial in pi.
bernoulli = {1: [0, 1]}
for n in range(2, 7):
    value = [0, 1]
    for k in range(1, n):
        value = add(value, mul(bernoulli[k], [0, 1]), -comb(n - 1, k - 1))
    bernoulli[n] = value

expected = {
    2: [1],
    3: [1, -1],
    4: [1, -4, 1],
    5: [1, -11, 11, -1],
    6: [1, -26, 66, -26, 1],
}
for n in range(2, 7):
    # t^n * kappa_n(pi)/pi^n, at pi=t/(1+t), is
    # sum_j c_j t^j (1+t)^(n-j) = t P_{n-2}(t).
    numerator = []
    for j, coefficient in enumerate(bernoulli[n]):
        term = [0] * j + [coefficient * comb(n - j, k) for k in range(n - j + 1)]
        numerator = add(numerator, term)
    assert numerator == [0] + expected[n], (n, numerator)


# Sparse integer polynomials in formal cumulants (mu,v,k3,k4,k5,k6).
DIM = 6
ZERO = (0,) * DIM


def padd(a, b, factor=1):
    c = a.copy()
    for monomial, value in b.items():
        c[monomial] = c.get(monomial, 0) + factor * value
        if c[monomial] == 0:
            del c[monomial]
    return c


def pmul(a, b):
    c = {}
    for ka, va in a.items():
        for kb, vb in b.items():
            key = tuple(x + y for x, y in zip(ka, kb))
            c[key] = c.get(key, 0) + va * vb
    return {key: value for key, value in c.items() if value}


def var(j):
    key = [0] * DIM
    key[j] = 1
    return {tuple(key): 1}


def monomial(coefficient, **powers):
    names = ("mu", "v", "k3", "k4", "k5", "k6")
    return {tuple(powers.get(name, 0) for name in names): coefficient}


def moment_table(cumulants):
    moments = [{ZERO: 1}]
    for n in range(1, 7):
        value = {}
        for k in range(1, n + 1):
            value = padd(value, pmul(cumulants[k - 1], moments[n - k]), comb(n - 1, k - 1))
        moments.append(value)
    return moments


moments = moment_table([var(j) for j in range(DIM)])
gaussian_noise = moment_table([var(0), var(1), {}, {}, {}, {}])
expected_six = {}
for coefficient, powers in [
    (20, {"mu": 3, "k3": 1}),
    (15, {"mu": 2, "k4": 1}),
    (6, {"mu": 1, "k5": 1}),
    (60, {"mu": 1, "k3": 1, "v": 1}),
    (1, {"k6": 1}),
    (15, {"k4": 1, "v": 1}),
    (10, {"k3": 2}),
]:
    expected_six = padd(expected_six, monomial(coefficient, **powers))
assert padd(moments[6], gaussian_noise[6], -1) == expected_six
assert padd(moments[4], gaussian_noise[4], -1) == padd(
    monomial(4, mu=1, k3=1), monomial(1, k4=1)
)


def partitions(items):
    if not items:
        yield []
        return
    first, *rest = items
    for tail in partitions(rest):
        yield [(first,)] + tail
        for i, block in enumerate(tail):
            yield tail[:i] + [(first,) + block] + tail[i + 1:]


# In E[Z_l Z_h^3], only partitions with a block of size 3 or 4
# differ from the conditionally Gaussian noise with the same covariance.
mixed_terms = {}
for partition in partitions([0, 1, 2, 3]):
    if max(map(len, partition)) <= 2:
        continue
    factors = tuple(sorted("".join(sorted("l" if i == 0 else "h" for i in block)) for block in partition))
    mixed_terms[factors] = mixed_terms.get(factors, 0) + 1
assert mixed_terms == {("h", "hhl"): 3, ("hhh", "l"): 1, ("hhhl",): 1}


# Independent check of the normal-ordered cubic square.  Use formal
# variables (nu,v,m4,m6) as coordinates 0,1,2,3 in the same algebra.
nu, v, m4, m6 = (var(j) for j in range(4))
total_variance = padd(nu, v)
z4 = padd(padd(m4, pmul(nu, v), 6), pmul(v, v), 3)
z6 = padd(padd(padd(m6, pmul(m4, v), 15), pmul(nu, pmul(v, v)), 45), pmul(v, pmul(v, v)), 15)
normal_square = padd(padd(z6, pmul(total_variance, z4), -6), pmul(total_variance, pmul(total_variance, total_variance)), 9)
square_expected = {}
for coefficient, expression in [
    (6, pmul(v, pmul(v, v))),
    (18, pmul(nu, pmul(v, v))),
    (9, pmul(m4, v)),
    (-9, pmul(pmul(nu, nu), v)),
    (1, m6),
    (-6, pmul(nu, m4)),
    (9, pmul(nu, pmul(nu, nu))),
]:
    square_expected = padd(square_expected, expression, coefficient)
assert normal_square == square_expected

report = {
    "unit": "Ising 3.3.2",
    "batch": 21,
    "arithmetic": "Exact integers; polynomial identities, no numerical tolerances",
    "checks_passed": 9,
    "bernoulli_kappa_n_over_pi_n": {
        str(n): {"denominator": f"t^{n-1}", "numerator_coefficients_low_to_high": expected[n]}
        for n in range(2, 7)
    },
    "other_identities": [
        "Fourth conditional-moment difference",
        "Sixth conditional-moment difference including 10*k3^2",
        "Mixed l,h,h,h moment difference with multiplicity 3",
        "Normal-ordered cubic square with leading 6*v^3",
    ],
    "scope": "Checks only these finite formal identities. Does not certify uniform estimates, source hypotheses, infinite volume, non-Gaussianity, or the original scaling limit.",
    "script_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
}
destination = Path(__file__).with_name("batch21-noise-polynomials-report.json")
destination.write_text(json.dumps(report, indent=2) + "\n")
print(json.dumps({"passed": report["checks_passed"], "report": str(destination)}))
