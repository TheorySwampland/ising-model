"""Exact finite Ising conditional source test for RW17--RW19.

This is a genuine 2 x 2 x 2 nearest-neighbor free cube, with
exp(2 beta) = 2.  Rational weights are 2**(number of aligned bonds);
the common Gibbs normalizer cancels.  The calculation tests conditional
source algebra through six labelled external legs.  It supplies no
critical estimate and does not assume Gaussian conditional noise.
"""
from fractions import Fraction as F
from itertools import product
from functools import lru_cache
from pathlib import Path
import json
import math

N_LEG = 6
vertices = list(product(range(2), repeat=3))
index = {x: i for i, x in enumerate(vertices)}
edges = [
    (i, j) for i, x in enumerate(vertices) for j, y in enumerate(vertices)
    if i < j and sum(abs(x[k] - y[k]) for k in range(3)) == 1
]
odd = [i for i, x in enumerate(vertices) if sum(x) % 2]
even = [i for i, x in enumerate(vertices) if not sum(x) % 2]
neighbors = {i: [v if u == i else u for u, v in edges if i in (u, v)]
             for i in range(len(vertices))}
# Distinct labelled linear probes with nontrivial signs and all overlaps.
probe = [
    [F(((r + 2) * (j + 1) + j * j + 3 * r) % 11 - 5, r + 3)
     for j in range(len(vertices))]
    for r in range(N_LEG)
]
b = F(1, 7)
full = (1 << N_LEG) - 1

@lru_cache(None)
def labels(mask):
    return tuple(i for i in range(N_LEG) if mask & (1 << i))

def subset_product(values):
    out = [F(1)] * (1 << N_LEG)
    for mask in range(1, 1 << N_LEG):
        low = mask & -mask
        i = low.bit_length() - 1
        out[mask] = values[i] * out[mask ^ low]
    return out

@lru_cache(None)
def partitions(mask):
    """Each tuple is an unordered set partition in canonical first-label order."""
    if mask == 0:
        return ((),)
    low = mask & -mask
    rest = mask ^ low
    out = []
    sub = rest
    while True:
        block = low | sub
        for tail in partitions(rest ^ sub):
            out.append((block,) + tail)
        if sub == 0:
            break
        sub = (sub - 1) & rest
    return tuple(out)

@lru_cache(None)
def partial_pairings(mask):
    """(pairs, unpaired-mask), each partial matching exactly once."""
    if mask == 0:
        return (((), 0),)
    low = mask & -mask
    i = low.bit_length() - 1
    rest = mask ^ low
    out = []
    for pairs, unpaired in partial_pairings(rest):
        out.append((pairs, unpaired | low))
    for j in labels(rest):
        for pairs, unpaired in partial_pairings(rest ^ (1 << j)):
            out.append((((i, j),) + pairs, unpaired))
    return tuple(out)

def bernoulli_cumulants(m):
    # Raw moment/cumulant recurrence, independent of any closed formulas.
    raw = [F(1)] + [m if n % 2 else F(1) for n in range(1, N_LEG + 1)]
    cumulant = [F(0)] * (N_LEG + 1)
    for n in range(1, N_LEG + 1):
        cumulant[n] = raw[n] - sum(
            (F(math.comb(n - 1, j - 1)) * cumulant[j] * raw[n - j]
             for j in range(1, n)),
            F(0),
        )
    assert cumulant[2] == 1 - m * m
    assert cumulant[3] == -2 * m * (1 - m * m)
    assert cumulant[4] == -2 * (1 - m * m) * (1 - 3 * m * m)
    return cumulant

# Direct original Gibbs enumeration.  No conditional product formula is used
# to compute the left side's moments or odd-marginal weights.
records = {}
for spins in product((-1, 1), repeat=len(vertices)):
    key = tuple(spins[i] for i in odd)
    weight = F(2 ** sum(spins[i] == spins[j] for i, j in edges))
    field = [b * sum((probe[r][j] * spins[j] for j in range(len(vertices))), F(0))
             for r in range(N_LEG)]
    moments = subset_product(field)
    rec = records.setdefault(key, {
        "weight": F(0), "moment": [F(0)] * (1 << N_LEG),
        "states": [], "predictor": F(0),
    })
    rec["weight"] += weight
    for mask in range(1 << N_LEG):
        rec["moment"][mask] += weight * moments[mask]
    rec["states"].append((spins, weight))
    # An actual signed plaquette bilinear, without the harmless common beta/2.
    p0, pi, pj, pij = [index[x] for x in
        ((0, 0, 0), (1, 0, 0), (0, 1, 0), (1, 1, 0))]
    q = F(spins[pi] * spins[pj] - spins[p0] * spins[pij])
    rec["predictor"] += weight * q

total = sum((rec["weight"] for rec in records.values()), F(0))
qbar = [[F(0) for _ in range(N_LEG)] for _ in range(N_LEG)]
retained_factor_checks = 0
for key, rec in records.items():
    spin_o = dict(zip(odd, key))
    means = {}
    kappas = {}
    local_partition = F(1)
    for x in even:
        h = sum(spin_o[y] for y in neighbors[x])
        plus_weight = F(2 ** sum(spin_o[y] == 1 for y in neighbors[x]))
        minus_weight = F(2 ** sum(spin_o[y] == -1 for y in neighbors[x]))
        local_partition *= plus_weight + minus_weight
        m = (plus_weight - minus_weight) / (plus_weight + minus_weight)
        means[x] = m
        kappas[x] = bernoulli_cumulants(m)
    # The retained log-cosh action, in rational Boltzmann coordinates.
    assert rec["weight"] == local_partition
    retained_factor_checks += 1
    psi = [
        b * (sum((probe[r][j] * spin_o[j] for j in odd), F(0))
             + sum((probe[r][x] * means[x] for x in even), F(0)))
        for r in range(N_LEG)
    ]
    rec["psi"] = psi
    rec["kappa"] = kappas
    rec["moment"] = [m / rec["weight"] for m in rec["moment"]]
    rec["predictor"] /= rec["weight"]
    for r in range(N_LEG):
        assert rec["moment"][1 << r] == psi[r]
        for s in range(N_LEG):
            cov = b * b * sum(
                ((1 - means[x] ** 2) * probe[r][x] * probe[s][x] for x in even),
                F(0),
            )
            qbar[r][s] += rec["weight"] * cov / total

checks = 0
weighted_lhs = [F(0)] * (1 << N_LEG)
weighted_rhs = [F(0)] * (1 << N_LEG)
nonzero_higher = 0
nonzero_centered_pair = 0
for key, rec in records.items():
    block = {}
    for mask in range(1, 1 << N_LEG):
        lab = labels(mask)
        if len(lab) == 1:
            block[mask] = rec["psi"][lab[0]]
        else:
            value = b ** len(lab) * sum(
                (rec["kappa"][x][len(lab)] * math.prod(probe[r][x] for r in lab)
                 for x in even),
                F(0),
            )
            if len(lab) == 2:
                value -= qbar[lab[0]][lab[1]]
                nonzero_centered_pair += value != 0
            else:
                nonzero_higher += value != 0
            block[mask] = value
    for mask in range(1 << N_LEG):
        lhs = F(0)
        for pairs, unpaired in partial_pairings(mask):
            coefficient = math.prod(-qbar[r][s] for r, s in pairs)
            lhs += coefficient * rec["moment"][unpaired]
        rhs = sum(
            (math.prod(block[one] for one in partition) for partition in partitions(mask)),
            F(0),
        )
        assert lhs == rhs, (key, mask, lhs, rhs)
        checks += 1
        # Nontrivial bounded retained-record multiplier; still not Gaussian.
        h_record = F(key[0] * key[-1])
        coeff = rec["weight"] / total * rec["predictor"] * h_record
        weighted_lhs[mask] += coeff * lhs
        weighted_rhs[mask] += coeff * rhs
assert weighted_lhs == weighted_rhs
assert nonzero_higher > 0 and nonzero_centered_pair > 0

# n=2 tensor/mean comparison has exactly one centered covariance remainder.
second_leg_checks = 0
for r in range(N_LEG):
    for s in range(r + 1, N_LEG):
        mask = (1 << r) | (1 << s)
        noise = F(0)
        mean_product = F(0)
        for key, rec in records.items():
            h_record = F(key[0] * key[-1])
            coeff = rec["weight"] / total * rec["predictor"] * h_record
            conditional_cov = rec["moment"][mask] - rec["psi"][r] * rec["psi"][s]
            noise += coeff * (conditional_cov - qbar[r][s])
            mean_product += coeff * rec["psi"][r] * rec["psi"][s]
        assert weighted_lhs[mask] - mean_product == noise
        second_leg_checks += 1

output = {
    "status": "PASS",
    "model": "free 2x2x2 3D nearest-neighbor Ising cube",
    "boltzmann_parameter": "exp(2 beta) = 2",
    "spin_configurations": 2 ** len(vertices),
    "physical_nn_edges": len(edges),
    "retained_records": len(records),
    "retained_action_factorizations": retained_factor_checks,
    "maximum_external_leg_count": N_LEG,
    "label_subset_conditional_partition_identities": checks,
    "stress_weighted_record_identities": len(weighted_lhs),
    "exact_two_leg_centered_contact_identities": second_leg_checks,
    "nonzero_higher_conditional_blocks": nonzero_higher,
    "nonzero_centered_pair_blocks": nonzero_centered_pair,
    "six_label_set_partition_count": len(partitions(full)),
    "six_label_partial_pairing_count": len(partial_pairings(full)),
    "scope": [
        "Exact deterministic Gaussian subtraction sign and all Bernoulli contact partitions.",
        "Direct Gibbs sums versus separately computed conditional cumulants.",
        "All labelled probes overlap at the same physical vertices.",
        "Raw plaquette predictor and bounded retained-record weight are kept.",
        "Finite algebra only; no critical estimate or Ward amplitude is tested.",
    ],
}
Path(__file__).with_suffix(".json").write_text(
    json.dumps(output, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
)
print(json.dumps(output, ensure_ascii=False, indent=2))

