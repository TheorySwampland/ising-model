"""Exact finite algebra for accepted-interaction-response.md.

Run with uv run --offline python accepted_interaction_check.py.
This does not test a critical exponent or an infinite-volume claim.
"""

from fractions import Fraction as F
from itertools import combinations, product
import json
import math
from pathlib import Path

VERTICES = tuple(range(6))
EDGES = ((0, 1), (1, 2), (2, 3), (3, 0), (0, 4), (2, 5), (1, 3))
SOURCE = (1, 2, 1, 3, 2, 1)
EXP_BETA = F(5, 4)
COSH = F(41, 40)
SINH = F(9, 40)
TANH = F(9, 41)
FULL = (1 << len(VERTICES)) - 1
assert COSH**2 - SINH**2 == 1
assert COSH + SINH == EXP_BETA


def vertices(mask):
    return [v for v in VERTICES if mask & (1 << v)]


def internal(mask):
    return [e for e in EDGES if mask & (1 << e[0]) and mask & (1 << e[1])]


def connected(mask, edges):
    vv = vertices(mask)
    if not vv:
        return False
    seen = {vv[0]}
    while True:
        old = len(seen)
        for a, b in edges:
            if a in seen:
                seen.add(b)
            if b in seen:
                seen.add(a)
        if old == len(seen):
            break
    return len(seen) == len(vv)


def parity(edges):
    ans = 0
    for a, b in edges:
        ans ^= (1 << a) | (1 << b)
    return ans


SPIN = {}
for mask in range(FULL + 1):
    vv = vertices(mask)
    ee = internal(mask)
    states = []
    partition = F(0)
    for ss in product((-1, 1), repeat=len(vv)):
        spins = dict(zip(vv, ss))
        weight = EXP_BETA ** sum(spins[a] * spins[b] for a, b in ee)
        states.append((spins, weight))
        partition += weight
    z0 = partition / 2**len(vv)
    corr = {(a, b): sum(weight * spins[a] * spins[b] for spins, weight in states)
            / partition for a in vv for b in vv}
    potential = {a: sum(SOURCE[b] * corr[a, b] for b in vv) for a in vv}
    variance = sum(SOURCE[a] * potential[a] for a in vv)
    SPIN[mask] = (z0, corr, potential, variance, states, partition)

ACTIVITY = {}
activity_comparisons = 0
colored_states = 0
connected_supports = 0
for mask in range(1, FULL + 1):
    ee = internal(mask)
    if not connected(mask, ee):
        continue
    connected_supports += 1
    exact_num = {}
    # Absent, occupied even/even, odd/even, even/odd, odd/odd.
    atom_weight = (1600, 81, 369, 369, 81)
    for state in product(range(5), repeat=len(ee)):
        colored_states += 1
        pos = [e for e, s in zip(ee, state) if s]
        if not connected(mask, pos):
            continue
        src1 = parity(e for e, s in zip(ee, state) if s in (2, 4))
        src2 = parity(e for e, s in zip(ee, state) if s in (3, 4))
        if src2 or src1.bit_count() not in (0, 2):
            continue
        numerator = math.prod(atom_weight[s] for s in state)
        exact_num[src1] = exact_num.get(src1, 0) + numerator
    direct = {p: F(num, 1600**len(ee)) for p, num in exact_num.items()}
    formula = {}
    vv = vertices(mask)
    for amask in range(1 << len(ee)):
        support = [e for i, e in enumerate(ee) if amask & (1 << i)]
        if not connected(mask, support):
            continue
        excess = len(support) - len(vv) + 1
        prefactor = 2**excess * SINH**(2 * len(support))
        for pmask in range(1 << len(support)):
            pp = [e for i, e in enumerate(support) if pmask & (1 << i)]
            src = parity(pp)
            if src.bit_count() not in (0, 2):
                continue
            formula[src] = formula.get(src, F(0)) + prefactor * TANH**(-len(pp))
    assert direct == formula, (mask, direct, formula)
    activity_comparisons += len(direct)
    ACTIVITY[mask] = direct

ZH, GH, FH, VH, states, partition = SPIN[FULL]
Q = {}
QROOT = {x: {} for x in VERTICES}
degree = {x: sum(x in e for e in EDGES) for x in VERTICES}
atom_bounds = 0
for mask, activity in ACTIVITY.items():
    vv = vertices(mask)
    ee = internal(mask)
    n = len(vv)
    ell = n - 1
    excess = len(ee) - ell
    tree_count = sum(connected(mask, tt) for tt in combinations(ee, ell))
    aw = sum(SOURCE[a] * SOURCE[b] * activity[(1 << a) ^ (1 << b)]
             for a in vv for b in vv)
    ext = SPIN[FULL ^ mask][0]**2 / ZH**2
    Q[mask] = aw * ext / VH
    for x in VERTICES:
        QROOT[x][mask] = (sum(SOURCE[a] * activity[(1 << x) ^ (1 << a)]
                                  for a in vv) * ext / FH[x]) if x in vv else F(0)
    aver = TANH**ell * math.prod((1 - TANH**2)**(degree[x] - 2) for x in vv)
    rhs = ((1 - TANH**2)**2 / VH * sum(SOURCE[a] for a in vv)**2
           * tree_count * (1 - TANH)**(-2 * excess) * aver)
    assert Q[mask] <= rhs
    atom_bounds += 1
assert sum(Q.values()) == 1
for x in VERTICES:
    assert sum(QROOT[x].values()) == 1
    for z in VERTICES:
        assert sum(prob for mask, prob in QROOT[x].items() if mask & (1 << z)) == GH[x, z] * FH[z] / FH[x]
for z in VERTICES:
    assert sum(prob for mask, prob in Q.items() if mask & (1 << z)) == FH[z]**2 / VH

mu_av = {}
interaction_checks = 0
for kk, ll in product(Q, repeat=2):
    if kk & ll:
        continue
    w = ZH * SPIN[FULL ^ (kk | ll)][0] / (SPIN[FULL ^ kk][0] * SPIN[FULL ^ ll][0])
    between = sum(bool((kk & (1 << a) and ll & (1 << b))
                       or (ll & (1 << a) and kk & (1 << b))) for a, b in EDGES)
    bkk = sum(bool(kk & (1 << a)) != bool(kk & (1 << b)) for a, b in EDGES)
    bll = sum(bool(ll & (1 << a)) != bool(ll & (1 << b)) for a, b in EDGES)
    assert COSH**between <= w <= EXP_BETA**min(bkk, bll)
    interaction_checks += 1
    mu_av[kk, ll] = Q[kk] * Q[ll] * w**2

mag4 = sum(weight * sum(SOURCE[x] * spins[x] for x in VERTICES)**4
           for spins, weight in states) / partition
delta = (3 * VH**2 - mag4) / (2 * VH**2)
assert sum(mu_av.values()) == 1 - delta
for kk in Q:
    assert sum(mass for (ka, la), mass in mu_av.items() if ka == kk) == Q[kk] * SPIN[FULL ^ kk][3] / VH

occupation_bounds = 0
conditional_identities = 0
for x, y in product(VERTICES, repeat=2):
    mu = {}
    for kk, ll in mu_av:
        w = ZH * SPIN[FULL ^ (kk | ll)][0] / (SPIN[FULL ^ kk][0] * SPIN[FULL ^ ll][0])
        mu[kk, ll] = QROOT[x][kk] * QROOT[y][ll] * w**2
    m2xy = sum(weight * sum(SOURCE[v] * spins[v] for v in VERTICES)**2
               * spins[x] * spins[y] for spins, weight in states) / partition
    rxy = 1 + (VH * GH[x, y] - m2xy) / (2 * FH[x] * FH[y])
    assert sum(mu.values()) == 1 - rxy
    for z, v in product(VERTICES, repeat=2):
        lhs = sum(mass for (kk, ll), mass in mu.items()
                  if kk & (1 << z) and ll & (1 << v))
        conditional = F(0)
        for kk, prob in QROOT[x].items():
            dd = FULL ^ kk
            if kk & (1 << z) and dd & (1 << y) and dd & (1 << v):
                conditional += prob * SPIN[dd][1][y, v] * SPIN[dd][2][v] / FH[y]
        assert lhs == conditional
        conditional_identities += 1
        assert lhs <= (GH[x, z] * FH[z] / FH[x]) * (GH[y, v] * FH[v] / FH[y])
        occupation_bounds += 1

q = F(13, 50)
lam = 5 * q * (1 - q*q)**4
gap = 1 - lam
a = (1 - q*q)**(-2)
u = 1 + gap/4
bound = 4*a/gap
fugacity = 1/(4*(1 + q*bound)**5)
assert 0 < lam < 1
assert a < 2 and u < F(5, 4)
for d in range(1, 7):
    assert (d - 1) * q * (1 - q*q)**(d - 2) <= lam
supersolution = u*a + u*lam*bound + u*a*fugacity*(1 + q*bound)**5
assert supersolution <= bound
alpha = math.log(float(u)) / 8
y = math.expm1(alpha)
dconst = float((1-q)**(-2)) * (1+y)/y
epsilon = min(1/24, alpha/(math.log(1/float(fugacity)) + 2*math.log(dconst)))

report = {
    "status": "passed",
    "scope": "Exact finite algebra; no critical exponent, infinite-volume or asymptotic statistical test.",
    "graph": {"vertices": list(VERTICES), "edges": EDGES, "source": SOURCE,
              "exp_beta": str(EXP_BETA), "tanh_beta": str(TANH)},
    "checks": {
        "colored_edge_states_enumerated": colored_states,
        "connected_vertex_supports": connected_supports,
        "AI18_activity_comparisons": activity_comparisons,
        "AI17_atom_upper_bounds": atom_bounds,
        "AI6_partition_interaction_bounds": interaction_checks,
        "AI4_conditional_identities": conditional_identities,
        "AI4_occupation_upper_bounds": occupation_bounds,
        "Q_root_and_averaged_normalization": True,
        "accepted_mass_and_first_marginal": True,
        "AI19_AI22_exact_rational_constant_checks": True,
    },
    "finite_variance": str(VH),
    "finite_delta": str(delta),
    "constant_certificate": {"lambda": str(lam), "gap": str(gap),
        "supersolution_to_bound_ratio": str(supersolution / bound),
        "alpha_approx_for_orientation_only": alpha,
        "epsilon_approx_for_orientation_only": epsilon},
}
out = Path(__file__).with_suffix(".json")
out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
print(json.dumps(report, ensure_ascii=False, indent=2))
