"""Targeted finite algebra and quadrature calibration for curvature-batch-02.

Uses a free eight-spin cube and a separate eight-spin cycle at tanh(K)=1/3.
Neither is the infinite three-dimensional critical state. Exact checks
validate finite matrix algebra, positive nested-grid innovation, and the
mixture-jet coefficients. Gaussian-source diagnostics check the displayed
quadrature formulas with ordinary floating-point arithmetic. The analytic
critical-model theorem does not depend on this script.
"""

from fractions import Fraction as F
from itertools import product
from math import ceil, exp, pi, prod, ulp
from pathlib import Path
import json


site = list(product((1, 2), repeat=3))
edge = [
    (i, j)
    for i in range(len(site))
    for j in range(i)
    if sum(abs(a - b) for a, b in zip(site[i], site[j])) == 1
]
assert len(site) == 8 and len(edge) == 12
states = list(product((-1, 1), repeat=len(site)))
weight = [prod(3 + s[i] * s[j] for i, j in edge) for s in states]
partition = sum(weight)
q = [
    [F(sum(w * s[i] * s[j] for w, s in zip(weight, states)), partition)
     for j in range(len(site))]
    for i in range(len(site))
]

exact_count = 0


def checked(condition):
    global exact_count
    if not condition:
        raise AssertionError(f"Exact assertion {exact_count + 1} failed")
    exact_count += 1


for i in range(8):
    checked(q[i][i] == 1)
    checked(sum(q[i]) == sum(q[0]))
    for j in range(8):
        checked(q[i][j] == q[j][i])
        checked(q[i][j] >= 0)

# Positive definiteness by exact Gaussian elimination of a symmetric matrix.
ldl = [row[:] for row in q]
pivots = []
for k in range(8):
    pivot = ldl[k][k]
    checked(pivot > 0)
    pivots.append(pivot)
    for i in range(k + 1, 8):
        for j in range(k + 1, 8):
            ldl[i][j] -= ldl[i][k] * ldl[k][j] / pivot

r = 3
mass = sum(sum(row) for row in q) / r**3
moment2 = [
    [sum(q[i][j] * (site[j][a] - site[i][a]) *
         (site[j][b] - site[i][b])
         for i in range(8) for j in range(8)) / r**3
     for b in range(3)]
    for a in range(3)
]
laplace_mass = sum(moment2[i][i] for i in range(3)) / 3
for a in range(3):
    for b in range(3):
        checked(moment2[a][b] == (laplace_mass if a == b else 0))
checked(F(0) < mass)
checked(F(0) <= laplace_mass <= r**2 * mass)

# Spectral multiplier at the 4^3 exact quarter-turn frequencies.
cos_quarter = (1, 0, -1, 0)
sin_quarter = (0, 1, 0, -1)
spectral_min = None
for frequency in product(range(4), repeat=3):
    re = F(0)
    im = F(0)
    for i in range(8):
        for j in range(8):
            phase = sum(frequency[a] * (site[j][a] - site[i][a])
                        for a in range(3)) % 4
            re += q[i][j] * cos_quarter[phase] / r**3
            im += q[i][j] * sin_quarter[phase] / r**3
    checked(im == 0)
    checked(re >= 0)
    spectral_min = re if spectral_min is None else min(spectral_min, re)

# A distinct test for the new entrywise-positive innovation theorem:
# on an eight-site periodic chain, observe every second/every fourth spin.
# This is a one-dimensional finite calibration, not the critical cubic state.
cycle_state = list(product((-1, 1), repeat=8))
cycle_weight = [prod(3 + s[i] * s[(i + 1) % 8] for i in range(8))
                for s in cycle_state]
cycle_partition = sum(cycle_weight)


def projection_covariance(observed):
    group = {}
    for index, s in enumerate(cycle_state):
        key = tuple(s[i] for i in observed)
        group.setdefault(key, []).append(index)
    mean = []
    value = {}
    for key, indices in group.items():
        total = sum(cycle_weight[j] for j in indices)
        value[key] = [F(sum(cycle_weight[j] * cycle_state[j][i]
                            for j in indices), total)
                      for i in range(8)]
    for s in cycle_state:
        mean.append(value[tuple(s[i] for i in observed)])
    covariance = [[
        sum(F(w, cycle_partition) * (s[i] - m[i]) * (s[j] - m[j])
            for w, s, m in zip(cycle_weight, cycle_state, mean))
        for j in range(8)] for i in range(8)]
    return mean, covariance


fine_mean, fine_cov = projection_covariance((0, 2, 4, 6))
coarse_mean, coarse_cov = projection_covariance((0, 4))
innovation = [[
    sum(F(w, cycle_partition) * (mf[i] - mc[i]) * (mf[j] - mc[j])
        for w, mf, mc in zip(cycle_weight, fine_mean, coarse_mean))
    for j in range(8)] for i in range(8)]
for i in range(8):
    for j in range(8):
        checked(innovation[i][j] == coarse_cov[i][j] - fine_cov[i][j])
        checked(innovation[i][j] >= 0)
        if i in (0, 4) or j in (0, 4):
            checked(innovation[i][j] == 0)
        if (i in (1, 2, 3) and j in (5, 6, 7)) or (
            i in (5, 6, 7) and j in (1, 2, 3)
        ):
            checked(innovation[i][j] == 0)

cycle_m2 = fine_cov[1][1] / 2
cycle_m4 = sum(coarse_cov[i][j] for i in (1, 2, 3)
                for j in (1, 2, 3)) / 4
cycle_increment_mass = sum(innovation[i][j] for i in (1, 2, 3)
                           for j in (1, 2, 3)) / 4
checked(cycle_increment_mass == cycle_m4 - cycle_m2)
checked(cycle_increment_mass > 0)

# Mixture identity with independently prescribed local logarithmic jets.
mixture_count = 0
for W, R, kp, kr, cp, cr in product(
    map(F, (1, 2, 5)), map(F, (1, 3, 7)),
    (F(-2), F(0), F(3, 2), F(9, 4)),
    (F(0), F(3, 2)), (F(-1, 3), F(0), F(2, 7)),
    (F(0), F(1, 5))
):
    V = W + R
    V1 = 2 * (kp * W + kr * R)
    V2 = (2 * cp + 4 * kp**2) * W + (2 * cr + 4 * kr**2) * R
    k_direct = V1 / (2 * V)
    c_direct = V2 / (2 * V) - V1**2 / (2 * V**2)
    d = R / V
    checked(k_direct == (1 - d) * kp + d * kr)
    checked(c_direct == (1 - d) * cp + d * cr
            + 2 * d * (1 - d) * (kp - kr)**2)
    checked(c_direct == (1 - d) * cp + d * cr
            + 2 * d / (1 - d) * (k_direct - kr)**2)
    mixture_count += 1

# For psi(x)=exp(-|x|^2/2), the continuum overlap is exact:
# integral psi(x) psi(x+d/L) dx = pi^(3/2) exp(-|d|^2/(4L^2)).
diagnostic = []
floating_count = 0
for L in (3.0, 4.5, 6.0, 9.0):
    ratio = L / r
    gaussian_overlap_sum = sum(
        float(q[i][j]) * exp(-sum((site[j][a] - site[i][a])**2
                                 for a in range(3)) / (4 * L**2))
        for i in range(8) for j in range(8)
    )
    convolution = ratio**3 * pi**1.5 * gaussian_overlap_sum
    contact = L**3 * float(mass) * pi**1.5
    contact_laplacian = contact - 3 * L * float(laplace_mass) * pi**1.5 / 4
    taylor_upper = (pi**1.5 / (32 * L * r**3)) * sum(
        float(q[i][j]) * sum((site[j][a] - site[i][a])**2
                            for a in range(3))**2
        for i in range(8) for j in range(8)
    )
    tolerance = 64 * ulp(max(convolution, contact))
    assert -tolerance <= convolution - contact_laplacian <= taylor_upper + tolerance
    floating_count += 1

    theta_t = exp(-pi**2 * ratio**2)
    one_dim_relative_bound = 2 * theta_t / (1 - theta_t**3)
    relative_alias_bound = (3 * one_dim_relative_bound
                            + 3 * one_dim_relative_bound**2
                            + one_dim_relative_bound**3)
    cutoff = ceil(12 * ratio) + 3
    for origin in ((0, 0, 0), (1, 1, 1), (2, 0, 1)):
        lattice = 0.0
        for i in range(8):
            for j in range(8):
                displacement_sq = sum((site[j][a] - site[i][a])**2
                                      for a in range(3))
                theta_product = 1.0
                for a in range(3):
                    midpoint = (site[i][a] + site[j][a]) / 2 + origin[a]
                    theta_product *= sum(
                        exp(-((r * z + midpoint) / L)**2)
                        for z in range(-cutoff, cutoff + 1)
                    )
                lattice += (float(q[i][j]) * exp(-displacement_sq / (4 * L**2))
                            * theta_product)
        relative_error = (lattice - convolution) / convolution
        assert abs(lattice - convolution) <= (
            convolution * relative_alias_bound + 128 * ulp(convolution)
        )
        floating_count += 1
        diagnostic.append({
            "L": L,
            "r": r,
            "origin": origin,
            "relative_lattice_minus_convolution": relative_error,
            "analytic_theta_relative_bound": relative_alias_bound,
            "relative_convolution_minus_white": (convolution - contact) / contact,
            "relative_laplacian_remainder": (convolution - contact_laplacian) / contact,
            "floating_tolerance_absolute": 128 * ulp(convolution),
        })

result = {
    "status": "passed",
    "scope": (
        "Finite free 2x2x2 Ising cube and a separate 8-site periodic chain, both "
        "at tanh(K)=1/3; exact matrix, nested-grid innovation, and variance-jet "
        "algebra, plus floating Gaussian quadrature diagnostics. Neither is the "
        "original critical state; no critical asymptotic or self-averaging is proved."
    ),
    "states": len(states),
    "edges": len(edge),
    "unnormalized_partition": partition,
    "exact_assertions": exact_count,
    "mixture_jet_cases": mixture_count,
    "floating_diagnostics": floating_count,
    "mass_m_r": str(mass),
    "laplace_mass_b_r": str(laplace_mass),
    "exact_quarter_frequency_minimum": str(spectral_min),
    "cycle_m2": str(cycle_m2),
    "cycle_m4": str(cycle_m4),
    "cycle_increment_mass": str(cycle_increment_mass),
    "ldl_pivots": [str(p) for p in pivots],
    "gaussian_quadrature": diagnostic,
}
destination = Path(__file__).with_name("curvature-contact-result.json")
destination.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({k: v for k, v in result.items()
                  if k not in ("ldl_pivots", "gaussian_quadrature")}, indent=2))
