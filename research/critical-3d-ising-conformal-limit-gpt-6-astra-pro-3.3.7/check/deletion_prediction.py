"""Exact checks for batch010 deletion and nonlinear boundary prediction.

This is a new finite-model check, not a current/IIC or scaling-limit test.
All Ising sums and all matrix operations below use exact rational arithmetic.
The cube high-temperature polynomials are an explicitly credited input from
batch002 CP20; their old edge enumeration/precision check is not repeated.
"""

from collections import Counter, defaultdict
from datetime import datetime, timezone
from fractions import Fraction as Q
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, permutations, product
from pathlib import Path
import json
import platform


START = datetime.now(timezone.utc).isoformat()
COUNTS = Counter()


def verify(group, condition):
    COUNTS[group] += 1
    if not condition:
        raise AssertionError((group, COUNTS[group]))


def invert(matrix):
    size = len(matrix)
    rows = [
        [Q(value) for value in row]
        + [Q(i == j) for j in range(size)]
        for i, row in enumerate(matrix)
    ]
    for j in range(size):
        k = next(k for k in range(j, size) if rows[k][j])
        rows[j], rows[k] = rows[k], rows[j]
        pivot = rows[j][j]
        rows[j] = [value / pivot for value in rows[j]]
        for k in range(size):
            if k != j:
                pivot = rows[k][j]
                rows[k] = [
                    value - pivot * other
                    for value, other in zip(rows[k], rows[j])
                ]
    return [row[size:] for row in rows]


VERTICES = tuple(product(range(2), repeat=3))
EDGES = tuple(
    (i, j)
    for i, j in combinations(range(8), 2)
    if sum(abs(a - b) for a, b in zip(VERTICES[i], VERTICES[j])) == 1
)


def distribution(vertices, fixed=()):
    """Induced graph, with optional fixed spins and their actual incident fields."""
    fixed = dict(fixed)
    out = []
    total = 0
    for signs in product((-1, 1), repeat=len(vertices)):
        spin = dict(zip(vertices, signs))
        spin.update(fixed)
        weight = 1
        for i, j in EDGES:
            if i in spin and j in spin:
                weight *= 3 + spin[i] * spin[j]  # tanh(beta) = 1/3
        total += weight
        out.append((spin, weight))
    return [(spin, Q(weight, total)) for spin, weight in out]


def moment(law, labels):
    ans = Q(0)
    for spin, weight in law:
        value = 1
        for i in labels:
            value *= spin[i]
        ans += weight * value
    return ans


@lru_cache(maxsize=None)
def covariance(vertices):
    law = distribution(vertices)
    return {
        (i, j): moment(law, (i, j))
        for i in vertices for j in vertices
    }


ALL = tuple(range(8))
C = covariance(ALL)
U, V = 1, 2
BOUNDARY = (0, 3, 5)
REMAINING = tuple(i for i in ALL if i not in BOUNDARY)
GDD = [[C[i, j] for j in BOUNDARY] for i in BOUNDARY]
GDD_INV = invert(GDD)
LINEAR = {
    u: [
        sum(C[u, BOUNDARY[i]] * GDD_INV[i][j] for i in range(3))
        for j in range(3)
    ]
    for u in REMAINING
}
SCHUR = {
    (u, v): C[u, v] - sum(
        LINEAR[u][j] * C[BOUNDARY[j], v] for j in range(3)
    )
    for u in REMAINING for v in REMAINING
}
DELETED = covariance(REMAINING)
verify("counterexample", DELETED[U, V] == 0)
verify("counterexample", SCHUR[U, V] == Q(32, 47925))
verify("counterexample", DELETED[U, V] - SCHUR[U, V] < 0)

# Directly group the full 256 spin configurations by their three boundary spins.
GROUP = defaultdict(list)
for spin, weight in distribution(ALL):
    GROUP[tuple(spin[z] for z in BOUNDARY)].append((spin, weight))
PROB = {tau: sum(weight for _, weight in law) for tau, law in GROUP.items()}
COND = {
    tau: [(spin, weight / PROB[tau]) for spin, weight in law]
    for tau, law in GROUP.items()
}
MEAN = {
    (u, tau): moment(law, (u,))
    for tau, law in COND.items() for u in REMAINING
}
NOISE = {
    (u, tau): MEAN[u, tau] - sum(
        LINEAR[u][j] * tau[j] for j in range(3)
    )
    for tau in COND for u in REMAINING
}
CONDITIONAL = {
    (u, v): sum(
        PROB[tau] * (
            moment(law, (u, v)) - MEAN[u, tau] * MEAN[v, tau]
        )
        for tau, law in COND.items()
    )
    for u in REMAINING for v in REMAINING
}
NONLINEAR = {
    (u, v): sum(
        PROB[tau] * NOISE[u, tau] * NOISE[v, tau] for tau in COND
    )
    for u in REMAINING for v in REMAINING
}
for u in REMAINING:
    for j in range(3):
        verify(
            "boundary_orthogonality",
            sum(PROB[tau] * NOISE[u, tau] * tau[j] for tau in COND) == 0,
        )
    for v in REMAINING:
        verify(
            "conditional_prediction_decomposition",
            SCHUR[u, v] == CONDITIONAL[u, v] + NONLINEAR[u, v],
        )
for tau, law in COND.items():
    verify(
        "separator",
        moment(law, (U, V)) == MEAN[U, tau] * MEAN[V, tau],
    )

# Three-spin odd sector: residual after linear projection has exactly one channel.
CUBIC = {
    u: sum(MEAN[u, tau] * tau[0] * tau[1] * tau[2] for tau in COND) / 8
    for u in REMAINING
}
R = [C[BOUNDARY[(j + 1) % 3], BOUNDARY[(j + 2) % 3]] for j in range(3)]
QR = [sum(R[i] * GDD_INV[i][j] for i in range(3)) for j in range(3)]
QB = {
    tau: tau[0] * tau[1] * tau[2] - sum(QR[j] * tau[j] for j in range(3))
    for tau in COND
}
QVAR = sum(PROB[tau] * QB[tau] ** 2 for tau in COND)
for u in REMAINING:
    for tau in COND:
        verify("three_spin_channel", NOISE[u, tau] == CUBIC[u] * QB[tau])
verify("three_spin_calibration", CUBIC[U] == -Q(1, 18))
verify("three_spin_calibration", CUBIC[V] == -Q(1, 70))
verify("three_spin_calibration", QVAR == Q(896, 1065))
verify("three_spin_calibration", CUBIC[U] * CUBIC[V] * QVAR == SCHUR[U, V])

# Single deletion: compare an independent induced-graph sum with the actual
# conditioned original law. This tests the entrywise GHS consequence, not PSD.
for z in ALL:
    rest = tuple(i for i in ALL if i != z)
    free = covariance(rest)
    conditioned = distribution(rest, ((z, 1),))
    mean = {u: moment(conditioned, (u,)) for u in rest}
    for u in rest:
        for v in rest:
            chi = moment(conditioned, (u, v)) - mean[u] * mean[v]
            verify("single_conditioning", chi == C[u, v] - C[u, z] * C[z, v])
            verify("single_ghs_entrywise", free[u, v] >= chi)

# Every order of the selected three-site deletion, retaining the true
# intermediate Ising covariances and directly conditioned covariance.
ORDER_RECORD = []
for order in permutations(BOUNDARY):
    present = ALL
    rank_sum = Q(0)
    correction_sum = Q(0)
    for z in order:
        before = covariance(present)
        rest = tuple(i for i in present if i != z)
        after = covariance(rest)
        conditional = distribution(rest, ((z, 1),))
        chi = (
            moment(conditional, (U, V))
            - moment(conditional, (U,)) * moment(conditional, (V,))
        )
        correction = after[U, V] - chi
        rank = before[U, z] * before[z, V]
        verify("ordered_deletion_step", before[U, V] - after[U, V] == rank - correction)
        verify("ordered_deletion_step", correction >= 0)
        rank_sum += rank
        correction_sum += correction
        present = rest
    verify("ordered_deletion_total", rank_sum - correction_sum == C[U, V])
    verify(
        "ordered_deletion_total",
        C[U, V] <= rank_sum <= sum(C[U, z] * C[z, V] for z in BOUNDARY),
    )
    ORDER_RECORD.append({
        "order": [VERTICES[z] for z in order],
        "rank_sum": str(rank_sum),
        "correction_sum": str(correction_sum),
    })


def padd(a, b, scale=1):
    return [
        (a[i] if i < len(a) else 0) + scale * (b[i] if i < len(b) else 0)
        for i in range(max(len(a), len(b)))
    ]


def pmul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


# New numerator identity only; the four polynomials are inherited CP20 input.
Z = [1, 0, 0, 0, 6, 0, 16, 0, 9]
P1 = [0, 1, 0, 2, 0, 12, 0, 14, 0, 3]
P2 = [0, 0, 2, 0, 6, 0, 14, 0, 10]
P3 = [0, 0, 0, 6, 0, 6, 0, 18, 0, 2]
NUMERATOR = padd(
    pmul(P2, padd(Z, P2, 2)),
    pmul(P1, padd([2 * x for x in P1], P3)),
    -1,
)
FACTORED = [0] * 8 + [8]
for factor in ([1, 0, -1],) * 3 + ([1, 0, 1], [1, 0, 3]):
    FACTORED = pmul(FACTORED, factor)
verify("all_beta_factor", NUMERATOR == FACTORED)


def tanh_multiple(k, t=Q(1, 3)):
    if k < 0:
        return -tanh_multiple(-k, t)
    return ((1 + t) ** k - (1 - t) ** k) / ((1 + t) ** k + (1 - t) ** k)


# Symbolic signed multiplicities establish the six-spin cubic coefficient
# at every beta; the rational value is an additional exact calibration.
GROUPED_MULTIPLICITY = defaultdict(int)
SIGNS6 = tuple(product((-1, 1), repeat=6))
for tau in SIGNS6:
    GROUPED_MULTIPLICITY[sum(tau)] += tau[0] * tau[1] * tau[2]
verify(
    "six_spin_symbolic_count",
    {k: v for k, v in GROUPED_MULTIPLICITY.items() if v}
    == {-6: -1, -2: 3, 2: -3, 6: 1},
)
r = tanh_multiple(2)
c3 = -r ** 3 / (4 * (1 + 3 * r ** 2))
for triple in combinations(range(6), 3):
    coefficient = sum(
        tanh_multiple(sum(tau))
        * tau[triple[0]] * tau[triple[1]] * tau[triple[2]]
        for tau in SIGNS6
    ) / 64
    verify("six_spin_cubic_coefficient", coefficient == c3)
verify("six_spin_cubic_coefficient", c3 == (tanh_multiple(6) - 3 * tanh_multiple(2)) / 32)
q = Q(1, 65)  # exp(12 beta) = 64 when tanh(beta) = 1/3
local_lower_bound = 64 * q ** 6 * 20 * c3 ** 2
verify("six_spin_local_constant", local_lower_bound == 80 * q ** 6 * r ** 6 / (1 + 3 * r ** 2) ** 2)
verify("six_spin_local_constant", local_lower_bound > 0)

RESULT = {
    "unit": "Ising 3.3.7",
    "batch": "010",
    "started_utc": START,
    "completed_utc": datetime.now(timezone.utc).isoformat(),
    "python": platform.python_version(),
    "arithmetic": "fractions.Fraction and exact integer polynomials only",
    "source_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
    "status": "PASS",
    "checks": dict(sorted(COUNTS.items())),
    "total_checks": sum(COUNTS.values()),
    "counterexample": {
        "vertices": VERTICES,
        "edges": EDGES,
        "tanh_beta": "1/3",
        "u": VERTICES[U],
        "v": VERTICES[V],
        "deleted": [VERTICES[z] for z in BOUNDARY],
        "original_covariance": str(C[U, V]),
        "true_deleted_covariance": str(DELETED[U, V]),
        "schur_covariance": str(SCHUR[U, V]),
        "conditional_covariance_average": str(CONDITIONAL[U, V]),
        "nonlinear_prediction_covariance": str(NONLINEAR[U, V]),
        "cubic_u": str(CUBIC[U]),
        "cubic_v": str(CUBIC[V]),
        "orthogonal_boundary_cubic_variance": str(QVAR),
        "new_polynomial_numerator": NUMERATOR,
        "orders": ORDER_RECORD,
    },
    "local_six_spin": {
        "signed_multiplicity": dict(sorted(GROUPED_MULTIPLICITY.items())),
        "cubic_coefficient_at_tanh_beta_one_third": str(c3),
        "finite_energy_q": str(q),
        "local_lower_bound_at_tanh_beta_one_third": str(local_lower_bound),
    },
    "scope": [
        "Genuine finite free cubic graph and its actual conditional/deleted laws.",
        "The all-beta numerator factor is a polynomial identity.",
        "The six-spin signed multiplicity is beta-independent.",
        "No general Loewner comparison or inverse M-matrix theorem is tested.",
        "No old current, IIC, critical exponent, or field scaling-limit test is run.",
    ],
}
output = Path(__file__).with_suffix(".json")
output.write_text(json.dumps(RESULT, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({
    "status": RESULT["status"],
    "total_checks": RESULT["total_checks"],
    "source_sha256": RESULT["source_sha256"],
    "result": str(output),
    "schur_covariance": str(SCHUR[U, V]),
}, ensure_ascii=False))
