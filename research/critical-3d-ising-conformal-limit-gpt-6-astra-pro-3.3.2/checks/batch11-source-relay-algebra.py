"""Independent exact square-block algebra; no occupation cutoff or floats."""
from collections import Counter
from fractions import Fraction
from math import comb
import json


def trim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def add(a, b):
    return trim([(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)
                 for i in range(max(len(a), len(b)))])


def scale(a, k):
    return trim([k*x for x in a])


def mul(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] += x*y
    return trim(c)


def power(a, n):
    c = [1]
    for _ in range(n):
        c = mul(c, a)
    return c


def value(a, x):
    return sum(v*x**i for i, v in enumerate(a))


edges = ((0, 1), (1, 2), (2, 3), (3, 0))


def cluster(mask, root):
    reached = {root}
    while True:
        extended = set(reached)
        for i, (u, v) in enumerate(edges):
            if (mask >> i) & 1 and (u in reached or v in reached):
                extended.update((u, v))
        if reached == extended:
            return reached
        reached = extended


hit = Counter()
for left in range(16):
    for right in range(16):
        if cluster(left, 0) & cluster(right, 2):
            hit[left.bit_count()+right.bit_count()] += 1
T = [0]*9
for k, count in hit.items():
    for j in range(9-k):
        T[k+j] += count*(-1)**j*comb(8-k, j)
T = trim(T)
assert T == [0, 0, 6, -4, -9, 12, -4]

z = [0, 1]
z2 = power(z, 2)
D = [1, 0, 1]
D2, D4 = power(D, 2), power(D, 4)
one_minus_z = [1, -1]
R_num = mul(mul(power(one_minus_z, 2), [3, 1]), [2, 2, -1, 1])
eta_num = add(add(D4, [-1]), T)
identity_1 = add(add(eta_num, scale(mul(z2, D2), -4)), scale(mul(z2, R_num), -1))
assert identity_1 == [0]

Q_diff = add(D2, scale(z2, -4))
lhs_2 = add(add(scale(mul(Q_diff, D2), 4), scale(power(Q_diff, 2), 2)), scale(mul(R_num, D2), -1))
rhs_2 = mul(mul(z, power(one_minus_z, 4)), [4, 7, 0, -2, -4, -1])
assert add(lhs_2, scale(rhs_2, -1)) == [0]

lhs_3 = add(add(eta_num, scale(mul(z2, D2), -8)), scale(power(z, 4), 16))
rhs_3 = mul(mul(z2, power(one_minus_z, 4)), [2, 4, 1])
assert add(lhs_3, scale(rhs_3, -1)) == [0]

at = Fraction(9, 25)
report = {
    "method": "256 ordered Bernoulli mask pairs, then integer polynomial identities",
    "hit_mask_count_by_total_open_edges": dict(sorted(hit.items())),
    "T_low_to_high": T,
    "cleared_denominator_identities_passed": 3,
    "q_at_t_three_fifths": str(4*at**2 / (1+at**2)**2),
    "square_minus_equal_covariance_edge": str(value(rhs_3, at) / (1+at**2)**4),
}
print(json.dumps(report, indent=2))
