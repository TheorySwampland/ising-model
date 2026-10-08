"""Exact finite checks for work/weyl-contact.md; standard library only.

Run with uv run --no-project python <this file>.
The graph is a seven-spin free star at exp(2 beta)=2, not a beta_c estimate.
"""

from fractions import Fraction as F
from itertools import combinations, product
import json
from pathlib import Path


def prod(values):
    answer = F(1)
    for value in values:
        answer *= value
    return answer


def fpow(base, exponent):
    return F(base) ** exponent


spins = tuple(product((-1, 1), repeat=7))
edges = tuple((0, j) for j in range(1, 7))
adj = {x: tuple(y if x == z else z for z, y in edges if x in (z, y))
       for x in range(7)}
raw = {s: F(2) ** sum(s[x] == s[y] for x, y in edges) for s in spins}
partition = sum(raw.values())
mu = {s: raw[s] / partition for s in spins}


def flip(s, x):
    t = list(s)
    t[x] *= -1
    return tuple(t)


def ratio(s, x):
    return fpow(2, -s[x] * sum(s[y] for y in adj[x]))


def mean(s, x):
    r = fpow(2, sum(s[y] for y in adj[x]))
    return (r - 1) / (r + 1)


def w(s, x):
    return (1 - ratio(s, x)) / 2


def expect(values):
    return sum(mu[s] * values(s) for s in spins)


counts = {}
zero_fields = set()
for s in spins:
    for x in range(7):
        assert ratio(s, x) == mu[flip(s, x)] / mu[s]
        m = mean(s, x)
        assert w(s, x) == m * (s[x] - m) / (1 - m * m)
        if m == 0:
            assert w(s, x) == 0
            if x == 0:
                zero_fields.add(tuple(s[1:]))
counts["ratio_and_conditional_checks"] = len(spins) * 7
counts["zero_field_neighbor_configurations_at_center"] = len(zero_fields)
assert len(zero_fields) == 20

for env in product((-1, 1), repeat=6):
    hratio = fpow(2, sum(env))
    m = (hratio - 1) / (hratio + 1)
    probabilities = {-1: (1 - m) / 2, 1: (1 + m) / 2}
    assert sum(probabilities[z] * w((z,) + env, 0) for z in (-1, 1)) == 0
    assert sum(probabilities[z] * z * w((z,) + env, 0)
               for z in (-1, 1)) == m
counts["conditional_two_value_systems"] = 64

subsets = [tuple(x for x in range(7) if mask & (1 << x))
           for mask in range(1 << 7)]
for a in subsets:
    moment = expect(lambda s, a=a: prod(s[x] for x in a))
    for x in range(7):
        response = expect(lambda s, a=a, x=x:
                          w(s, x) * prod(s[y] for y in a))
        assert response == (moment if x in a else 0)
counts["all_distinct_site_monomial_responses"] = len(subsets) * 7

# Four fully overlapping linear probes, signed weights, and exact collisions.
b = F(1, 7)
omega = tuple(F(j - 2, j + 2) for j in range(7))
forms = (
    tuple(F(j + 1, 8) for j in range(7)),
    tuple(F((-1) ** j * (j + 2), 9) for j in range(7)),
    tuple(F((j % 3) - 1, 5) for j in range(7)),
    tuple(F(j * j + 1, 13) for j in range(7)),
)


def y(s, r):
    return b * sum(s[x] * forms[r][x] for x in range(7))


def yhat(s, r, x):
    return y(s, r) - b * forms[r][x] * s[x]


def observable(s):
    return prod(y(s, r) for r in range(4))


score_response = expect(lambda s:
                        sum(omega[x] * w(s, x) for x in range(7))
                        * observable(s))
euler_response = expect(lambda s: sum(
    b * sum(omega[x] * forms[r][x] * s[x] for x in range(7))
    * prod(y(s, q) for q in range(4) if q != r) for r in range(4)))
collision = F(0)
for x in range(7):
    for k in range(2, 5):
        for selected in combinations(range(4), k):
            remaining = tuple(r for r in range(4) if r not in selected)
            collision += (
                2 * omega[x] * (k // 2) * b ** k
                * prod(forms[r][x] for r in selected)
                * expect(lambda s, x=x, k=k, remaining=remaining:
                         s[x] ** k * prod(yhat(s, r, x) for r in remaining)))
assert score_response == euler_response - collision
assert collision != 0
counts["overlapping_four_probe_collision_identity"] = 1

pair_response = expect(lambda s:
                       sum(omega[x] * w(s, x) for x in range(7))
                       * y(s, 0) * y(s, 1))
pair_euler = expect(lambda s:
                    b * sum(omega[x] * forms[0][x] * s[x] for x in range(7))
                    * y(s, 1)
                    + b * sum(omega[x] * forms[1][x] * s[x] for x in range(7))
                    * y(s, 0))
pair_collision = 2 * b * b * sum(omega[x] * forms[0][x] * forms[1][x]
                               for x in range(7))
assert pair_response == pair_euler - pair_collision
counts["overlapping_two_probe_collision_identity"] = 1

# The true infinitesimal independent-noise marginal has the negative score.
rates = tuple(F(x + 1, 8) for x in range(7))
for s in spins:
    probability_derivative = sum(
        rates[x] * (mu[flip(s, x)] - mu[s]) / 2 for x in range(7))
    score_derivative = -mu[s] * sum(rates[x] * w(s, x) for x in range(7))
    assert probability_derivative == score_derivative
counts["true_noise_probability_tangent"] = len(spins)

# Finite decorated leaf law, independently summed as a spin convolution.
p = tuple(F(x + 1, x + 3) for x in range(7))
noise = {eta: prod((1 + p[x] * eta[x]) / 2 for x in range(7))
         for eta in spins}
nu = {}
for tau in spins:
    nu[tau] = sum(mu[s] * noise[tuple(tau[x] * s[x] for x in range(7))]
                  for s in spins)
assert sum(nu.values()) == 1
assert all(value > 0 for value in nu.values())
for a in subsets:
    leaf = sum(nu[tau] * prod(tau[x] for x in a) for tau in spins)
    core = expect(lambda s, a=a: prod(s[x] for x in a))
    assert leaf == prod(p[x] for x in a) * core
counts["finite_decorated_noise_monomials"] = len(subsets)
assert sum(nu[tau] * tau[0] ** 2 for tau in spins) == 1
assert p[0] ** 2 != 1
counts["repeated_site_euler_obstruction"] = 1

# Full degree-six star coefficient: no nearest-neighbor tangent can have it.
coefficient = sum(w(s, 0) * prod(s[j] for j in range(1, 7))
                  for s in spins) / F(len(spins))
c_beta, s_beta = F(5, 4), F(3, 4)
assert coefficient == -s_beta ** 6 / 2
for s in spins:
    expanded = (1 - c_beta ** 6) / 2
    for k in range(1, 7):
        ek = sum(prod(s[j] for j in selected)
                 for selected in combinations(range(1, 7), k))
        expanded += ((-1) ** (k + 1) * c_beta ** (6 - k)
                     * s_beta ** k * s[0] ** k * ek / 2)
    assert expanded == w(s, 0)
counts["scalar_walsh_expansion"] = len(spins)

# Source identity (4.2), with exp(J_x) rational instead of approximating J_x.
exp_source = tuple(F(x + 2, x + 1) for x in range(7))
cosh_source = tuple((z + 1 / z) / 2 for z in exp_source)
sinh_source = tuple((z - 1 / z) / 2 for z in exp_source)
mgf = lambda s: prod(exp_source[x] ** s[x] for x in range(7))
z_source = expect(mgf)
source_lhs = -expect(lambda s:
                     sum(omega[x] * w(s, x) for x in range(7)) * mgf(s))
source_rhs = sum(omega[x] * (
    sinh_source[x] ** 2 * z_source
    - sinh_source[x] * cosh_source[x]
    * expect(lambda s, x=x: s[x] * mgf(s))) for x in range(7))
assert source_lhs == source_rhs
leaf_mgf = sum(nu[tau] * mgf(tau) for tau in spins)
conditional_leaf_mgf = expect(lambda s: prod(
    cosh_source[x] + p[x] * s[x] * sinh_source[x] for x in range(7)))
assert leaf_mgf == conditional_leaf_mgf
counts["source_generating_identity"] = 1
counts["finite_noise_source_identity"] = 1

# The local coefficient used in the raw-variance lower bound, independently
# evaluated on the two-step cubic ball with all noncentral spins fixed plus.
origin = (0, 0, 0)
directions = tuple(tuple(sign if j == axis else 0 for j in range(3))
                   for axis in range(3) for sign in (-1, 1))
centers = (origin,) + directions


def lattice_add(x, y):
    return tuple(x[j] + y[j] for j in range(3))


def plus_ball_w(center, origin_spin):
    sigma_center = origin_spin if center == origin else 1
    neighbor_sum = sum(origin_spin if lattice_add(center, step) == origin
                       else 1 for step in directions)
    return (1 - fpow(2, -sigma_center * neighbor_sum)) / 2


coefficient_center = (F(2) ** 6 - F(2) ** -6) / 4
coefficient_neighbor = F(2) ** -5 * (F(2) - F(1, 2)) / 4
for index, center in enumerate(centers):
    direct = (plus_ball_w(center, 1) - plus_ball_w(center, -1)) / 2
    expected = coefficient_center if index == 0 else coefficient_neighbor
    assert direct == expected
counts["variance_lower_bound_local_coefficients"] = len(centers)

result = {
    "status": "all exact checks passed",
    "graph": "seven-spin free star",
    "parameter": "exp(2 beta) = 2; not beta_c",
    "normalization_sum": str(partition),
    "checks": counts,
    "four_probe_score_response": str(score_response),
    "four_probe_euler_response": str(euler_response),
    "four_probe_collision": str(collision),
    "two_probe_collision": str(pair_collision),
    "six_neighbor_walsh_coefficient": str(coefficient),
    "scope": "finite rational algebra only; no scaling-limit or stress estimate",
}
target = Path(__file__).with_suffix(".json")
target.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
