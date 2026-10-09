"""One exact algebra check for the radial zero-class manuscript.

The mathematical all-order proof uses degree and rank multiplicity.
This checker expands determinants independently and cross-checks the
logarithmic-derivative coefficients against Gamma-moment cumulants.
It does not locate complex zeros numerically or test a critical limit.
"""
from datetime import datetime, timezone
from fractions import Fraction as F
from hashlib import sha256
from itertools import permutations
from math import comb, factorial
from pathlib import Path
import json


def clean(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def add(a, b):
    c = [F(0)] * max(len(a), len(b))
    for i, v in enumerate(a):
        c[i] += v
    for i, v in enumerate(b):
        c[i] += v
    return clean(c)


def scale(a, c):
    return clean([c * v for v in a])


def mul(a, b):
    c = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] += x * y
    return clean(c)


def power(a, n):
    out = [F(1)]
    for _ in range(n):
        out = mul(out, a)
    return out


def value(a, t):
    out = F(0)
    for x in reversed(a):
        out = out * t + x
    return out


def determinant(matrix):
    n = len(matrix)
    out = [F(0)]
    for p in permutations(range(n)):
        inversions = sum(p[i] > p[j] for i in range(n) for j in range(i + 1, n))
        term = [F((-1) ** inversions)]
        for i in range(n):
            term = mul(term, matrix[i][p[i]])
        out = add(out, term)
    return out


def cumulants(t, q, order):
    moments = [F(0)] * (order + 1)
    moments[0] = F(1)
    for k in range(1, order // 2 + 1):
        moments[2 * k] = moments[2 * k - 2] * (t + 2 * k - 1) / q
    cumulant = [F(0)] * (order + 1)
    for k in range(1, order + 1):
        cumulant[k] = moments[k] - sum(
            comb(k - 1, j - 1) * cumulant[j] * moments[k - j]
            for j in range(1, k)
        )
    return cumulant


def kummer_coefficients(t, order):
    a, b = -t / 2, F(1, 2)
    c = [F(1)]
    for k in range(1, order + 1):
        c.append(c[-1] * (a + k - 1) / ((b + k - 1) * k))
    return c


MAX_M = 5
A = {1: [F(0), F(1)]}
for k in range(2, 2 * MAX_M + 1):
    rhs = A[k - 1]
    for i in range(1, k):
        rhs = add(rhs, mul(A[i], A[k - i]))
    A[k] = scale(rhs, F(2, 2 * k - 1))

counts = {
    "polynomial_determinants": 0,
    "rank_root_values": 0,
    "negative_interval_values": 0,
    "positive_integer_values": 0,
    "gamma_cumulant_comparisons": 0,
    "kummer_reflection_coefficients": 0,
    "explicit_eighth_order_determinants": 0,
}
constants = {}
determinants = {}
for m in range(1, MAX_M + 1):
    h = determinant([[A[i + j + 2] for j in range(m)] for i in range(m)])
    p = [F(1)]
    for n in range(m):
        p = mul(p, power([F(-2 * n * (2 * n + 1)), F(1), F(1)], m - n))
    c = value(h, F(2 * m)) / value(p, F(2 * m))
    assert c > 0
    assert h == scale(p, c), (m, "all-coefficient determinant identity")
    assert len(h) - 1 == m * (m + 1)
    constants[str(m)] = str(c)
    determinants[m] = h
    counts["polynomial_determinants"] += 1
    for n in range(m):
        assert value(h, F(2 * n)) == 0
        assert value(h, F(-2 * n - 1)) == 0
        counts["rank_root_values"] += 2
    for n in [m, m + 1, m + 3]:
        assert value(h, F(2 * n)) > 0
        counts["positive_integer_values"] += 1
    if m >= 2:
        k = m - 2
        for fraction in [F(1, 4), F(1), F(7, 4)]:
            assert value(h, F(2 * k) + fraction) < 0
            counts["negative_interval_values"] += 1
assert constants["1"] == "2/3"
assert constants["2"] == "16/4725"

for t in [F(0), F(1, 3), F(1), F(2), F(3), F(7, 2), F(4), F(7)]:
    for q in [F(1), F(3, 2)]:
        cs = cumulants(t, q, 4 * MAX_M)
        ps = {}
        for k in range(2, 2 * MAX_M + 1):
            p = F((-1) ** (k - 1), 2 * factorial(2 * k - 1)) * cs[2 * k]
            assert p == value(A[k], t) / (2 * q) ** k
            ps[k] = p
            counts["gamma_cumulant_comparisons"] += 1
        explicit = t ** 2 * (t + 1) ** 2 * (t - 2) * (t + 3) / (18900 * q ** 6)
        assert ps[2] * ps[4] - ps[3] ** 2 == explicit
        counts["explicit_eighth_order_determinants"] += 1

for n in range(6):
    order = 12
    positive = kummer_coefficients(F(2 * n), order)
    negative = kummer_coefficients(F(-2 * n - 1), order)
    for k in range(order + 1):
        transformed = sum(
            positive[j] * (-1) ** j / factorial(k - j)
            for j in range(k + 1)
        )
        assert transformed == negative[k]
        counts["kummer_reflection_coefficients"] += 1

result = {
    "status": "PASS",
    "unit": "Ising 3.3.7",
    "batch": "007",
    "script_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
    "run_at_utc": datetime.now(timezone.utc).isoformat(),
    "arithmetic": "Python standard-library exact Fraction and polynomial arithmetic",
    "counts": counts,
    "hankel_constants_C_m": constants,
    "maximum_determinant_size": MAX_M,
    "maximum_cumulant_order": 4 * MAX_M,
    "scope": "Finite exact algebra calibration; the all-m theorem is proved by rank multiplicity and degree, not by this finite check.",
    "not_tested": [
        "complex zero locations by numerical search",
        "an original infinite-volume positive-time path",
        "critical non-Gaussian amplitude or a continuum limit",
    ],
}
out = Path(__file__).with_suffix(".json")
out.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
