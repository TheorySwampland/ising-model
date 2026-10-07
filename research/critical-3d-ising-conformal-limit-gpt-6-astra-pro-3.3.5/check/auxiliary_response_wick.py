#!/usr/bin/env python3
"""Independent exact matrix/Wick audit of auxiliary-response.md.

Run with uv run.  Only the standard library is used.  Gaussian monomials are
contracted by the pair recursion, not by the quadratic-form covariance formula
being checked.  The reference graph is the three-vertex path with J_12=J_23=1
and b=4.  The physical bond mean is m=tanh(1); spin expectations are retained as
exact polynomials in m, and are never replaced by floating-point values.
"""

from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
import json


N = 3
ZERO = (0,) * N


def matrix(rows):
    return [[Q(v) for v in row] for row in rows]


def identity():
    return matrix([[int(i == j) for j in range(N)] for i in range(N)])


def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(N))
             for j in range(N)] for i in range(N)]


def matadd(a, b):
    return [[a[i][j] + b[i][j] for j in range(N)] for i in range(N)]


def matscale(a, c):
    return [[c * v for v in row] for row in a]


def inverse(a):
    row = [a[i][:] + identity()[i] for i in range(N)]
    for i in range(N):
        pivot = next(j for j in range(i, N) if row[j][i])
        row[i], row[pivot] = row[pivot], row[i]
        scale = row[i][i]
        row[i] = [v / scale for v in row[i]]
        for j in range(N):
            if j != i:
                scale = row[j][i]
                row[j] = [x - scale * y for x, y in zip(row[j], row[i])]
    return [r[N:] for r in row]


def trace(a):
    return sum(a[i][i] for i in range(N))


def constant(c):
    return {ZERO: Q(c)} if c else {}


def add(a, b):
    out = dict(a)
    for key, value in b.items():
        out[key] = out.get(key, Q(0)) + value
    return {key: value for key, value in out.items() if value}


def scale(a, c):
    return {key: value * c for key, value in a.items() if value * c}


def multiply(a, b):
    out = {}
    for key_a, value_a in a.items():
        for key_b, value_b in b.items():
            key = tuple(x + y for x, y in zip(key_a, key_b))
            out[key] = out.get(key, Q(0)) + value_a * value_b
    return {key: value for key, value in out.items() if value}


def psi_polynomial(spin):
    out = []
    for i in range(N):
        exponent = [0] * N
        exponent[i] = 1
        out.append(add(constant(spin[i]), {tuple(exponent): Q(1)}))
    return out


def quadratic(a, psi):
    out = {}
    for i in range(N):
        for j in range(N):
            out = add(out, scale(multiply(psi[i], psi[j]), a[i][j]))
    return out


def spin_quadratic(a, spin):
    return sum(spin[i] * a[i][j] * spin[j]
               for i in range(N) for j in range(N))


B = matrix([[4, 1, 0], [1, 4, 1], [0, 1, 4]])
C = inverse(B)
H = matrix([[0, 1, 0], [1, 0, 0], [0, 0, 0]])
K = matrix([[0, 0, 0], [0, 0, 1], [0, 1, 0]])
L = matadd(H, matscale(K, 2))
I = identity()
M0 = matrix([[0] * N for _ in range(N)])
assert matmul(B, C) == I
assert C == matscale(matrix([[15, -4, 1], [-4, 16, -4], [1, -4, 15]]), Q(1, 56))
assert matmul(H, K) != matmul(K, H)
assert matmul(matmul(H, C), K) != matmul(matmul(K, C), H)


@lru_cache(None)
def gaussian_moment(exponent):
    if sum(exponent) == 0:
        return Q(1)
    if sum(exponent) % 2:
        return Q(0)
    i = next(i for i in range(N) if exponent[i])
    remaining = list(exponent)
    remaining[i] -= 1
    answer = Q(0)
    for j, count in enumerate(remaining):
        if count:
            tail = remaining[:]
            tail[j] -= 1
            answer += count * C[i][j] * gaussian_moment(tuple(tail))
    return answer


def gaussian_expectation(polynomial):
    return sum(value * gaussian_moment(exponent)
               for exponent, value in polynomial.items())


def score(a, psi):
    return scale(add(quadratic(a, psi), constant(-trace(matmul(C, a)))), Q(1, 2))


def second_score(a, b, second, psi):
    sym = matadd(matmul(matmul(a, C), b), matmul(matmul(b, C), a))
    out = add(score(second, psi), scale(quadratic(sym, psi), Q(-1, 2)))
    return add(out, constant(Q(1, 2) * trace(matmul(matmul(matmul(C, a), C), b))))


def variance_term(a, b, spin):
    return (spin_quadratic(matmul(matmul(a, C), b), spin)
            + Q(1, 2) * trace(matmul(matmul(matmul(C, a), C), b)))


ROW = []
conditional_check = 0
for spin in product((-1, 1), repeat=N):
    psi = psi_polynomial(spin)
    qh, qk = score(H, psi), score(K, psi)
    qb = add(score(I, psi), constant(Q(-N, 2)))
    sh, sk = Q(1, 2) * spin_quadratic(H, spin), Q(1, 2) * spin_quadratic(K, spin)
    vhk = variance_term(H, K, spin)
    assert gaussian_expectation(qh) == sh
    assert gaussian_expectation(qk) == sk
    assert gaussian_expectation(qb) == 0
    assert gaussian_expectation(multiply(qh, qk)) - sh * sk == vhk
    assert gaussian_expectation(multiply(qh, qh)) - sh * sh == variance_term(H, H, spin)
    for second in (M0, L):
        qhk = second_score(H, K, second, psi)
        shk = Q(1, 2) * spin_quadratic(second, spin)
        assert gaussian_expectation(qhk) == shk - vhk
        assert gaussian_expectation(add(multiply(qh, qk), qhk)) == sh * sk + shk
        conditional_check += 1
    qbh = second_score(I, H, M0, psi)
    qbb = second_score(I, I, M0, psi)
    assert gaussian_expectation(add(multiply(qb, qh), qbh)) == 0
    assert gaussian_expectation(add(multiply(qb, qb), qbb)) == 0
    assert gaussian_expectation(multiply(qb, qb)) > 0
    b1, b2 = spin[0] * spin[1], spin[1] * spin[2]
    # Polynomial coefficients indexed by powers of formal m.  At m=tanh(1),
    # this is exactly the physical Ising law for the B chosen above.
    weight = {(0,): Q(1, 8), (1,): Q(b1 + b2, 8), (2,): Q(b1 * b2, 8)}
    ROW.append({"spin": spin, "weight": weight, "qh": qh, "qk": qk,
                "qb": qb, "qhk": second_score(H, K, M0, psi), "qbh": qbh,
                "sh": sh, "sk": sk, "F": b1 * b2, "F_b": b1, "vhk": vhk})


def moment(spin_factor=lambda row: Q(1), gaussian_factor=()):
    out = {}
    for row in ROW:
        polynomial = constant(1)
        for key in gaussian_factor:
            polynomial = multiply(polynomial, row[key])
        coefficient = spin_factor(row) * gaussian_expectation(polynomial)
        out = add(out, scale(row["weight"], coefficient))
    return out


def covariance_moment(efg, ef, eg):
    return add(efg, scale(multiply(ef, eg), -1))


def third(efgh, efg, efh, egh, ef, eg, eh):
    out = efgh
    for pair, single in ((efg, eh), (efh, eg), (egh, ef)):
        out = add(out, scale(multiply(pair, single), -1))
    return add(out, scale(multiply(multiply(ef, eg), eh), 2))


F = lambda r: r["F"]
FH = lambda r: r["F_b"]
SH = lambda r: r["sh"]
SK = lambda r: r["sk"]
V = lambda r: r["vhk"]
f = moment(F)
qh, qk = moment(gaussian_factor=("qh",)), moment(gaussian_factor=("qk",))
auxiliary = third(moment(F, ("qh", "qk")), moment(F, ("qh",)),
                  moment(F, ("qk",)), moment(gaussian_factor=("qh", "qk")), f, qh, qk)
spin = third(moment(lambda r: F(r) * SH(r) * SK(r)),
             moment(lambda r: F(r) * SH(r)), moment(lambda r: F(r) * SK(r)),
             moment(lambda r: SH(r) * SK(r)), f, moment(SH), moment(SK))
missing = covariance_moment(moment(lambda r: F(r) * V(r)), f, moment(V))
contact = covariance_moment(moment(F, ("qhk",)), f, moment(gaussian_factor=("qhk",)))
assert auxiliary == add(spin, missing)
assert add(auxiliary, contact) == spin
assert spin == {(0,): Q(1), (2,): Q(-2), (4,): Q(1)}
assert missing == {(0,): Q(2, 7), (1,): Q(-1, 7), (3,): Q(1, 7), (4,): Q(-2, 7)}

null_b_third = third(moment(FH, ("qb", "qh")), moment(FH, ("qb",)),
                     moment(FH, ("qh",)), moment(gaussian_factor=("qb", "qh")),
                     moment(FH), moment(gaussian_factor=("qb",)), qh)
null_b_contact = covariance_moment(moment(FH, ("qbh",)), moment(FH),
                                   moment(gaussian_factor=("qbh",)))
assert null_b_third == {(0,): Q(31, 56), (1,): Q(-1, 14),
                        (2,): Q(-31, 56), (3,): Q(1, 14)}
assert add(null_b_third, null_b_contact) == {}


def encode_polynomial(poly):
    return {str(key[0]): str(value) for key, value in sorted(poly.items())}


print(json.dumps({
    "status": "all exact matrix, Wick, and normalized-response assertions passed",
    "graph": "three-vertex path, J12=J23=1, auxiliary b=4",
    "physical_m": "tanh(1)",
    "covariance_C": [[str(v) for v in row] for row in C],
    "noncommuting_direction_matrix": True,
    "conditional_affine_or_curved_check_count": conditional_check,
    "spin_third_cumulant_coefficient_by_m_power": encode_polynomial(spin),
    "omitted_contact_error_coefficient_by_m_power": encode_polynomial(missing),
    "omitted_contact_error_factored": "(1-m^2)*(2*m^2-m+2)/7 > 0 for |m|<1",
    "null_b_score_third_cumulant_coefficient_by_m_power": encode_polynomial(null_b_third),
    "null_b_score_third_cumulant_factored": "(1-m^2)*(31-4*m)/56 > 0 for |m|<1",
    "null_b_score_with_contact": "zero exactly",
}, indent=2))
