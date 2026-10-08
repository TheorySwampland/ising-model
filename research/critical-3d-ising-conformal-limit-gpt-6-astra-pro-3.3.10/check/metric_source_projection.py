"""Finite checks for metric-source-projection.md.

Use: uv run --no-project python <this file>.
All Walsh/Fisher checks are exact Fractions. The finite nonlinear entropy
identities use 80-digit Decimal arithmetic, without interval certification.
No beta_c estimate or limiting-model claim is made.
"""

from decimal import Decimal as D, localcontext
from fractions import Fraction as F
from itertools import combinations, product
import json
from pathlib import Path


def prod(values):
    answer = F(1)
    for value in values:
        answer *= value
    return answer


def dec(value):
    return D(value.numerator) / D(value.denominator)


def tanh_field_from_spins(values):
    exp_twice = F(2) ** sum(values)
    return (exp_twice - 1) / (exp_twice + 1)


signs6 = tuple(product((-1, 1), repeat=6))
high_sets = tuple(combinations(range(6), 4)) + (tuple(range(6)),)
t = F(3, 5)
den = (1 + t * t) * (1 + 3 * t * t)
alpha5 = t ** 5 / (2 * den)
alpha3 = -t ** 3 / (4 * (1 + 3 * t * t))
alpha1 = alpha5 + (2 * t / (1 + t * t)) / 4
gamma = -t ** 3 / (4 * (1 + t * t))
assert alpha3 - alpha5 == gamma
for s in signs6:
    expansion = sum(alpha * sum(prod(s[j] for j in a)
                                 for a in combinations(range(6), degree))
                    for degree, alpha in ((1, alpha1), (3, alpha3), (5, alpha5)))
    assert expansion == tanh_field_from_spins(s)

jacobian = []
for a in high_sets:
    row = []
    for j in range(6):
        direct = sum(tanh_field_from_spins(s) * s[j]
                     * prod(s[q] for q in a) for s in signs6) / 64
        predicted = (gamma * int(j in a) + alpha5) if len(a) == 4 else alpha5
        assert direct == predicted
        row.append(direct)
    jacobian.append(row)
gram = [[sum(row[i] * row[j] for row in jacobian)
         for j in range(6)] for i in range(6)]
lambda_perp = 4 * gamma * gamma
lambda_parallel = t ** 6 * (5 + 3 * t ** 4) / (2 * den * den)
assert lambda_parallel > lambda_perp > 0
for i in range(6):
    for j in range(6):
        assert gram[i][j] == ((lambda_perp if i == j else 0)
                              + (lambda_parallel - lambda_perp) / 6)

directions = tuple(tuple(sign if axis == j else 0 for j in range(3))
                   for axis in range(3) for sign in (-1, 1))


def add(x, y):
    return tuple(a + b for a, b in zip(x, y))


def neighbors(x):
    return frozenset(add(x, step) for step in directions)


origin = (0, 0, 0)
common_checks = 0
for center in product(range(-4, 5), repeat=3):
    if center == origin or sum(center) % 2:
        continue
    common = neighbors(origin) & neighbors(center)
    assert len(common) <= 2
    if common:
        assert sum(abs(x) for x in center) == 2
    common_checks += 1
residues = tuple(x for x in product(range(6), repeat=3) if sum(x) % 2 == 0)
assert len(residues) == 108

# Two complete even stars with two common odd neighbors: a finite NN subgraph.
centers = ((0, 0, 0), (1, 1, 0))
odd_sites = tuple(sorted(neighbors(centers[0]) | neighbors(centers[1])))
assert len(odd_sites) == 10
vertices = centers + odd_sites
vertex_index = {v: i for i, v in enumerate(vertices)}
edges = tuple((vertex_index[x], vertex_index[y])
              for x in centers for y in sorted(neighbors(x)))
assert len(vertices) == 12 and len(edges) == 12
configs = tuple(product((-1, 1), repeat=12))
raw = {s: F(2) ** sum(s[x] == s[y] for x, y in edges) for s in configs}
z = sum(raw.values())
mu = {s: weight / z for s, weight in raw.items()}
records = tuple(product((-1, 1), repeat=10))
nu_raw = {o: sum(raw[h + o] for h in product((-1, 1), repeat=2))
          for o in records}
nu = {o: weight / z for o, weight in nu_raw.items()}

# Compare original configuration summation with the exact integrated stars.
for o in records:
    factor = F(1)
    for center_index in range(2):
        at = [y - 2 for x, y in edges if x == center_index]
        factor *= sum(F(2) ** sum(hidden == o[y] for y in at)
                      for hidden in (-1, 1))
    assert factor == nu_raw[o]

columns = {}
for o in records:
    values = []
    for x, y in edges:
        neighbor_values = [o[v - 2] for u, v in edges if u == x]
        values.append(tanh_field_from_spins(neighbor_values) * o[y - 2])
    columns[o] = values
means = [sum(nu[o] * columns[o][j] for o in records) for j in range(12)]
cov = [[sum(nu[o] * columns[o][i] * columns[o][j] for o in records)
        - means[i] * means[j] for j in range(12)] for i in range(12)]

# Exact radius-three local detector for every original edge. The conditional
# odd-block probability is evaluated from the original graph marginal.
gram_inverse = [[(1 / lambda_perp if i == j else 0)
                 + (1 / lambda_parallel - 1 / lambda_perp) / 6
                 for j in range(6)] for i in range(6)]
dual_coefficients = [[sum(jacobian[a][k] * gram_inverse[k][j] for k in range(6))
                      for j in range(6)] for a in range(len(high_sets))]
detectors = {o: [F(0) for _ in range(12)] for o in records}
conditional_detector_checks = 0
for center in range(2):
    selected_edges = [j for j, (x, y) in enumerate(edges) if x == center]
    block = tuple(edges[j][1] - 2 for j in selected_edges)
    outside = tuple(j for j in range(10) if j not in block)
    exterior_mass = {}
    for o in records:
        key = tuple(o[j] for j in outside)
        exterior_mass[key] = exterior_mass.get(key, F(0)) + nu[o]
    for o in records:
        conditional_probability = nu[o] / exterior_mass[tuple(o[j] for j in outside)]
        local = tuple(o[j] for j in block)
        for label, edge in enumerate(selected_edges):
            chi = sum(dual_coefficients[a][label]
                      * prod(local[j] for j in high_sets[a])
                      for a in range(len(high_sets)))
            detectors[o][edge] = chi / (64 * conditional_probability)
    for key in exterior_mass:
        for edge in selected_edges:
            assert sum(nu[o] * detectors[o][edge] for o in records
                       if tuple(o[j] for j in outside) == key) == 0
            conditional_detector_checks += 1
for edge in range(12):
    for source in range(12):
        pairing = sum(nu[o] * detectors[o][edge] * columns[o][source] for o in records)
        assert pairing == int(edge == source)

# Exact positive definiteness of the retained Fisher matrix minus the
# manuscript's conservative isotropic diagonal lower bound.
c_iso = F(2, 65) ** 6 * 4 * gamma * gamma / 108
shifted = [[cov[i][j] - (c_iso if i == j else 0)
            for j in range(12)] for i in range(12)]
lower = [[F(0) for _ in range(12)] for _ in range(12)]
pivots = []
for j in range(12):
    pivot = shifted[j][j] - sum(lower[j][k] ** 2 * pivots[k] for k in range(j))
    assert pivot > 0
    pivots.append(pivot)
    lower[j][j] = 1
    for i in range(j + 1, 12):
        lower[i][j] = (shifted[i][j]
                       - sum(lower[i][k] * lower[j][k] * pivots[k]
                             for k in range(j))) / pivot

# Independently check the variance tower against direct full configurations.
directions_to_check = [
    tuple(F(int(j == i)) for j in range(12)) for i in range(12)
] + [tuple(F((-1) ** j * (j + 1), 13) for j in range(12))]
for k in directions_to_check:
    b_values = {s: sum(k[e] * s[x] * s[y] for e, (x, y) in enumerate(edges))
                for s in configs}
    mean_b = sum(mu[s] * b_values[s] for s in configs)
    var_b = sum(mu[s] * (b_values[s] - mean_b) ** 2 for s in configs)
    m_values = {o: sum(k[j] * columns[o][j] for j in range(12)) for o in records}
    mean_m = sum(nu[o] * m_values[o] for o in records)
    var_m = sum(nu[o] * (m_values[o] - mean_m) ** 2 for o in records)
    lost = F(0)
    for o in records:
        for x in range(2):
            selected = [j for j, (u, _) in enumerate(edges) if u == x]
            m = tanh_field_from_spins([o[edges[j][1] - 2] for j in selected])
            delta_h = sum(k[j] * o[edges[j][1] - 2] for j in selected)
            lost += nu[o] * (1 - m * m) * delta_h * delta_h
    assert mean_b == mean_m
    assert var_b == var_m + lost
    assert lost <= 6 * sum(x * x for x in k)
    assert var_m >= c_iso * sum(x * x for x in k)

# Nonlinear endpoint probabilities are exact rational. Logarithms and square
# roots for entropy/affinity are checked at Decimal precision 80.
exp2_l = tuple(F(2) * F(10000 + (-1) ** j * (j + 1), 10000)
               for j in range(12))
raw_l = {s: prod(exp2_l[j] for j, (x, y) in enumerate(edges) if s[x] == s[y])
         for s in configs}
z_l = sum(raw_l.values())
mu_l = {s: raw_l[s] / z_l for s in configs}
nu_l = {o: sum(mu_l[h + o] for h in product((-1, 1), repeat=2)) for o in records}

with localcontext() as ctx:
    ctx.prec = 80

    def kl(p, q):
        return sum(dec(p[x]) * dec(p[x] / q[x]).ln() for x in p)

    full_kl = kl(mu, mu_l)
    kept_kl = kl(nu, nu_l)
    reverse_full_kl = kl(mu_l, mu)
    reverse_kept_kl = kl(nu_l, nu)
    conditional_kl = D(0)
    for o in records:
        p = {h: mu[h + o] / nu[o] for h in product((-1, 1), repeat=2)}
        q = {h: mu_l[h + o] / nu_l[o] for h in product((-1, 1), repeat=2)}
        conditional_kl += dec(nu[o]) * kl(p, q)
    assert abs(full_kl - kept_kl - conditional_kl) < D("1e-70")
    beta = D(2).ln() / 2
    gamma_d = abs(dec(gamma))
    epsilon = min(beta / 2, gamma_d / D(18).sqrt())
    delta_k = tuple(dec(value / 2).ln() / 2 for value in exp2_l)
    assert max(abs(value) for value in delta_k) < epsilon
    q_square = sum(value * value for value in delta_k)
    p_min = 1 / (1 + (12 * (beta + epsilon)).exp())
    c_near = (2 * p_min) ** 6 * gamma_d * gamma_d / 108
    eta = c_near / (c_near + 6)
    affinity = sum((dec(nu[o]) * dec(nu_l[o])).sqrt() for o in records)
    tv = sum(abs(dec(nu[o]) - dec(nu_l[o])) for o in records) / 2
    assert kept_kl >= c_near * q_square / 2
    assert reverse_kept_kl >= c_near * q_square / 2
    assert conditional_kl <= 3 * q_square
    assert eta * full_kl <= kept_kl <= full_kl
    assert eta * reverse_full_kl <= reverse_kept_kl <= reverse_full_kl
    assert affinity <= (-c_near * q_square / 8).exp()
    assert tv >= 1 - affinity
    entropy_summary = {
        "precision": 80,
        "interval_certified": False,
        "full_KL_K_to_L": str(full_kl),
        "retained_KL_K_to_L": str(kept_kl),
        "conditional_KL": str(conditional_kl),
        "retained_affinity": str(affinity),
        "retained_TV": str(tv),
        "coupling_square_sum": str(q_square),
        "chain_rule_absolute_error": str(abs(full_kl - kept_kl - conditional_kl)),
    }

result = {
    "status": "all checks passed",
    "parameter": "exp(2 beta)=2, not beta_c",
    "exact_checks": {
        "six_spin_tanh_expansion": 64,
        "high_degree_jacobian_entries": 96,
        "gram_entries": 36,
        "star_intersection_displacements": common_checks,
        "block_residue_classes": len(residues),
        "original_graph_vertices": len(vertices),
        "original_graph_edges": len(edges),
        "original_graph_configurations": len(configs),
        "retained_records": len(records),
        "retained_Fisher_LDL_positive_pivots": len(pivots),
        "local_detector_conditional_centering": conditional_detector_checks,
        "local_detector_bond_duality_matrix": 144,
        "full_variance_towers": len(directions_to_check),
    },
    "gamma": str(gamma),
    "high_degree_perpendicular_eigenvalue": str(lambda_perp),
    "high_degree_parallel_eigenvalue": str(lambda_parallel),
    "isotropic_Fisher_lower_constant": str(c_iso),
    "nonlinear_entropy_checks": entropy_summary,
    "scope": "finite algebra and endpoint identities only; no critical exponent, continuum stress, or limiting-field claim",
}
target = Path(__file__).with_suffix(".json")
target.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
