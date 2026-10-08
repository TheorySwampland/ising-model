"""Exact conditional hierarchy identities on one nine-spin free path.

This checks the new tower and covariance bookkeeping only. It does not compute
the critical three-dimensional model, a scaling exponent, or a continuum limit.
Run with uv run python check/check_hierarchical_local_noise.py.
"""
from __future__ import annotations

from fractions import Fraction as F
from itertools import product
from pathlib import Path
import hashlib
import json

N = 9
RADII = (1, 2, 4, 8)
STATES = tuple(product((-1, 1), repeat=N))
WEIGHTS = {}
for state in STATES:
    weight = 1
    for x in range(N - 1):
        weight *= 3 + state[x] * state[x + 1]
    WEIGHTS[state] = weight
assert sum(WEIGHTS.values()) == 2**N * 3**(N - 1)

checks = 0
def require(condition, message):
    global checks
    if not condition:
        raise AssertionError(message)
    checks += 1

def observed(radius):
    return tuple(range(0, N, radius))

def key(state, radius):
    return tuple(state[x] for x in observed(radius))

GROUPS = {}
MEANS = {}
COVS = {}
for radius in RADII:
    groups = {}
    for state in STATES:
        groups.setdefault(key(state, radius), []).append(state)
    GROUPS[radius] = groups
    for boundary, states in groups.items():
        z = sum(WEIGHTS[state] for state in states)
        mean = tuple(F(sum(WEIGHTS[state] * state[x] for state in states), z)
                     for x in range(N))
        MEANS[radius, boundary] = mean
        # Needed for the independent conditional total-covariance calculation.
        cov = tuple(tuple(
            F(sum(WEIGHTS[state] * state[x] * state[y] for state in states), z)
            - mean[x] * mean[y] for y in range(N)) for x in range(N))
        COVS[radius, boundary] = cov

def conditional_average(states, values):
    z = sum(WEIGHTS[state] for state in states)
    return sum((WEIGHTS[state] * values(state) for state in states), F(0)) / z

def predictor(state, radius):
    return MEANS[radius, key(state, radius)]

INCREMENTS = {}
for state in STATES:
    INCREMENTS[state] = tuple(tuple(
        predictor(state, RADII[i])[x] - predictor(state, RADII[i + 1])[x]
        for x in range(N)) for i in range(len(RADII) - 1))

def matrix_quadratic(matrix, vector):
    return sum((vector[x] * matrix[x][y] * vector[y]
                for x in range(N) for y in range(N)), F(0))

PROBES = (
    tuple(F(1) for x in range(N)),
    tuple(F(x - 4) for x in range(N)),
    tuple(F((x - 4)**2, 16) for x in range(N)),
    tuple(F((-1)**x * (x + 1), 9) for x in range(N)),
)
snapshots = []
for coarse, states in GROUPS[8].items():
    coarse_cov = COVS[8, coarse]
    kernels = []
    for i in range(3):
        kernel = tuple(tuple(conditional_average(
            states, lambda state, i=i, x=x, y=y:
                INCREMENTS[state][i][x] * INCREMENTS[state][i][y])
            for y in range(N)) for x in range(N))
        kernels.append(kernel)
        for x in range(N):
            require(conditional_average(
                states, lambda state, i=i, x=x: INCREMENTS[state][i][x]) == 0,
                ("conditional centered increment", coarse, i, x))
            for y in range(N):
                require(kernel[x][y] >= 0, ("entrywise positive kernel", coarse, i, x, y))
                radius = RADII[i + 1]
                same_interior = (x % radius != 0 and y % radius != 0
                                 and x // radius == y // radius)
                if not same_interior:
                    require(kernel[x][y] == 0, ("local support", coarse, i, x, y))
                # Independent expression: Q_t - E(Q_r | F_t), averaged to F_s.
                rhs = conditional_average(
                    states,
                    lambda state, i=i, x=x, y=y:
                        COVS[RADII[i + 1], key(state, RADII[i + 1])][x][y]
                        - COVS[RADII[i], key(state, RADII[i])][x][y])
                require(kernel[x][y] == rhs, ("averaged total covariance", coarse, i, x, y))
    for i in range(3):
        for j in range(i + 1, 3):
            for x in range(N):
                for y in range(N):
                    cross = conditional_average(
                        states, lambda state, i=i, j=j, x=x, y=y:
                            INCREMENTS[state][i][x] * INCREMENTS[state][j][y])
                    require(cross == 0, ("cross-increment orthogonality", coarse, i, j, x, y))
    row_masses = []
    differences = []
    for i, kernel in enumerate(kernels):
        row = tuple(sum(kernel[x], F(0)) for x in range(N))
        row_masses.append(row)
        difference = tuple(tuple((row[x] if x == y else F(0)) - kernel[x][y]
                                 for y in range(N)) for x in range(N))
        differences.append(difference)
        for x in range(N):
            require(sum(difference[x], F(0)) == 0, ("Laplacian row sum", coarse, i, x))
        for probe in PROBES:
            direct = matrix_quadratic(difference, probe)
            edge = sum((kernel[x][y] * (probe[x] - probe[y])**2
                        for x in range(N) for y in range(N)), F(0)) / 2
            require(direct == edge, ("Dirichlet identity", coarse, i))
            require(direct >= 0, ("Laplacian positive quadratic", coarse, i))
    for x in range(N):
        for y in range(N):
            require(sum((kernels[i][x][y] for i in range(3)), F(0)) == coarse_cov[x][y],
                    ("kernel telescope", coarse, x, y))
            merged = conditional_average(
                states, lambda state, x=x, y=y:
                    (predictor(state, 1)[x] - predictor(state, 4)[x])
                    * (predictor(state, 1)[y] - predictor(state, 4)[y]))
            require(merged == kernels[0][x][y] + kernels[1][x][y],
                    ("coarsening identity", coarse, x, y))
    # Every two-level covariance, including signed probes, matches the
    # independent Gaussian-increment covariance determined by the kernels.
    for i in range(4):
        for j in range(4):
            for p, probe in enumerate(PROBES):
                original = conditional_average(
                    states, lambda state, i=i, j=j, probe=probe:
                        sum((probe[x] * (predictor(state, RADII[i])[x]
                             - predictor(state, 8)[x]) for x in range(N)), F(0))
                        * sum((probe[y] * (predictor(state, RADII[j])[y]
                             - predictor(state, 8)[y]) for y in range(N)), F(0)))
                matched = sum((matrix_quadratic(kernels[k], probe)
                               for k in range(max(i, j), 3)), F(0))
                require(original == matched, ("two-level matching", coarse, i, j, p))
                white = sum((sum((row_masses[k][x] * probe[x]**2
                                  for x in range(N)), F(0))
                             for k in range(max(i, j), 3)), F(0))
                correction = sum((matrix_quadratic(differences[k], probe)
                                  for k in range(max(i, j), 3)), F(0))
                require(white - matched == correction, ("white covariance charge", coarse, i, j, p))
    snapshots.append({
        "coarse_boundary": list(coarse),
        "increment_total_row_masses": [str(sum(row, F(0))) for row in row_masses],
        "total_conditional_mass": str(sum((sum(row, F(0)) for row in coarse_cov), F(0))),
        "signed_probe_whitening_charge": str(sum(
            (matrix_quadratic(difference, PROBES[-1]) for difference in differences), F(0))),
    })

# A realized covariance difference can be negative; the conditional expectation
# in the tower identity must not be dropped.
state = tuple(-1 if x == 2 else 1 for x in range(N))
raw_diagonal_difference = (
    COVS[4, key(state, 4)][1][1] - COVS[2, key(state, 2)][1][1]
)
require(raw_diagonal_difference == -F(225, 1681), "raw covariance difference obstruction")
require(MEANS[4, key(state, 4)][1] == F(15, 41), "four-grid boundary magnetization")
require(MEANS[2, key(state, 2)][1] == 0, "two-grid balanced field")

result = {
    "status": "passed",
    "scope": "Exact finite free nine-spin path; no critical cubic numerics or asymptotic test.",
    "coupling": "tanh(J)=1/3",
    "states": len(STATES),
    "nested_grid_radii": list(RADII),
    "coarse_boundary_patterns": len(GROUPS[8]),
    "exact_assertions": checks,
    "conditional_kernel_checks": snapshots,
    "negative_realized_covariance_difference": str(raw_diagonal_difference),
    "proof_status": "Analytic native-model theorem is in the accompanying manuscript; this is a bookkeeping check.",
    "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
}
target = Path(__file__).with_name("hierarchical-local-noise-result.json")
target.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
print(json.dumps(result, indent=2, ensure_ascii=False))

