"""Exact finite calibration of CG9, CG24 and CG33.

Seven-site free path, tanh(K)=1/3; revealed sites 0,3,6 and two
two-site cells. This is NOT the infinite three-dimensional critical
model. No limit or error-rate assertion is inferred from enumeration.
"""

from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import comb
from pathlib import Path
import json


checks = defaultdict(int)


def verify(condition, category):
    assert condition, category
    checks[category] += 1


sites = range(7)
grid = (0, 3, 6)
cells = ((1, 2), (4, 5))
probes = ((1, 2, -1, 0, 1, -2, 1), (-1, 1, 1, 2, -1, 2, 0))
states = list(product((-1, 1), repeat=7))


def weight(s):
    answer = 1
    for x in range(6):
        answer *= 3 + s[x] * s[x + 1]
    return answer


weights = {s: weight(s) for s in states}
partition = sum(weights.values())
groups = defaultdict(list)
for s in states:
    groups[tuple(s[x] for x in grid)].append(s)


def gaussian_moments(mean, cov):
    @lru_cache(None)
    def moment(a, b):
        if a < 0 or b < 0:
            return F(0)
        if a == 0 and b == 0:
            return F(1)
        if a:
            return (mean[0] * moment(a - 1, b)
                    + (a - 1) * cov[0][0] * moment(a - 2, b)
                    + b * cov[0][1] * moment(a - 1, b - 1))
        return mean[1] * moment(0, b - 1) + (b - 1) * cov[1][1] * moment(0, b - 2)
    return moment


annealed_original = defaultdict(F)
annealed_gaussian = defaultdict(F)
stable_third = F(0)
mean_variance = F(0)
second_variance = F(0)
conditional_thirds = []

for eta, conditional_states in groups.items():
    zeta = sum(weights[s] for s in conditional_states)
    probabilities = {s: F(weights[s], zeta) for s in conditional_states}
    p_eta = F(zeta, partition)

    def expectation(fn):
        return sum((p * fn(s) for s, p in probabilities.items()), F(0))

    means = [expectation(lambda s, x=x: s[x]) for x in sites]
    q = [[expectation(lambda s, x=x, y=y: s[x] * s[y]) - means[x] * means[y]
          for y in sites] for x in sites]
    marginals = []
    for cell in cells:
        marginal = defaultdict(F)
        for s, p in probabilities.items():
            marginal[tuple(s[x] for x in cell)] += p
        marginals.append(marginal)
    for s, p in probabilities.items():
        verify(p == marginals[0][tuple(s[x] for x in cells[0])]
               * marginals[1][tuple(s[x] for x in cells[1])],
               "conditional_product")
    for x in sites:
        for y in sites:
            verify(q[x][y] >= 0, "conditional_FKG")
            if x in grid or y in grid or any(x in cell and y not in cell for cell in cells):
                verify(q[x][y] == 0, "zero_cross_cell_covariance")

    linear = [lambda s, f=f: sum(f[x] * s[x] for x in sites) for f in probes]
    predictor = tuple(sum(F(f[x]) * means[x] for x in sites) for f in probes)
    covariance = tuple(tuple(sum(F(f[x] * g[y]) * q[x][y]
                                 for x in sites for y in sites)
                             for g in probes) for f in probes)
    gm = gaussian_moments(predictor, covariance)
    for a in range(7):
        for b in range(7 - a):
            original = expectation(lambda s, a=a, b=b: linear[0](s)**a * linear[1](s)**b)
            annealed_original[a, b] += p_eta * original
            annealed_gaussian[a, b] += p_eta * gm(a, b)
            if a + b <= 2:
                verify(original == gm(a, b), "conditional_mean_covariance_exact")

    row_mass = [sum(q[x], F(0)) for x in sites]
    difference = [[sum(F(f[x] * g[x]) * row_mass[x] for x in sites)
                   - covariance[i][j]
                   for j, g in enumerate(probes)] for i, f in enumerate(probes)]
    for i, f in enumerate(probes):
        for j, g in enumerate(probes):
            edge_form = sum(q[x][y] * (f[x] - f[y]) * (g[x] - g[y])
                            for x in sites for y in sites) / 2
            verify(difference[i][j] == edge_form, "row_mass_Laplacian_identity")
    verify(difference[0][0] >= 0 and difference[1][1] >= 0
           and difference[0][0] * difference[1][1] >= difference[0][1]**2,
           "row_mass_Laplacian_PSD")
    verify(sum(row_mass) == sum(q[x][y] for x in sites for y in sites),
           "constant_probe_row_mass_exact")

    # A stable odd insertion detects nonzero conditional residual skewness.
    residual = lambda s: sum(F(s[x]) - means[x] for cell in cells for x in cell)
    third = expectation(lambda s: residual(s)**3)
    conditional_thirds.append(third)
    stable_third += p_eta * eta[0] * third
    var = expectation(lambda s: residual(s)**2)
    mean_variance += p_eta * var
    second_variance += p_eta * var**2

    # Independently compare a first-cell Gaussian replacement and CG24.
    first = cells[0]
    f = probes[0]
    first_mean = sum(F(f[x]) * means[x] for x in first)
    u = lambda s: sum(F(f[x]) * (F(s[x]) - means[x]) for x in first)
    w = lambda s: linear[0](s) - u(s)
    first_var = expectation(lambda s: u(s)**2)
    centered_g = gaussian_moments((F(0), F(0)), ((first_var, F(0)), (F(0), F(0))))
    for n in range(3, 7):
        original = expectation(lambda s, n=n: linear[0](s)**n)
        hybrid = sum(F(comb(n, j)) * expectation(lambda s, j=j, n=n: w(s)**(n-j))
                     * centered_g(j, 0) for j in range(n + 1))
        remainder = sum(F(comb(n, j)) * expectation(lambda s, j=j, n=n: w(s)**(n-j))
                        * (expectation(lambda s, j=j: u(s)**j) - centered_g(j, 0))
                        for j in range(3, n + 1))
        verify(original - hybrid == remainder, "polynomial_replacement_remainder")

for (a, b), original in annealed_original.items():
    if (a + b) % 2:
        verify(original == annealed_gaussian[a, b] == 0, "annealed_spin_flip")
verify(any(conditional_thirds), "conditional_third_is_not_zero")
verify(stable_third != 0, "stable_third_does_not_cancel")
variance_of_variance = second_variance - mean_variance**2
verify(variance_of_variance > 0, "random_covariance_cannot_be_averaged")
fourth_gap = 3 * variance_of_variance

record = {
    "model": "free seven-site path, tanh(K)=1/3; grid {0,3,6}; cells {1,2},{4,5}",
    "scope": "exact finite identities and failure calibrations only; not the critical 3D model",
    "arithmetic": "integer weights and fractions.Fraction",
    "spin_configurations": len(states),
    "boundary_configurations": len(groups),
    "assertions": dict(sorted(checks.items())),
    "total_exact_assertions": sum(checks.values()),
    "all_passed": True,
    "E_sigma0_conditional_residual_third": str(stable_third),
    "variance_of_random_conditional_variance": str(variance_of_variance),
    "fourth_moment_gap_random_vs_averaged_residual_Gaussian": str(fourth_gap),
    "claims_not_tested": [
        "infinite-volume critical susceptibility comparison",
        "all-sublinear rate or strong-S-prime tightness",
        "fixed-power amplitude, physical-scale uniqueness, or conformal invariance"
    ],
}
output = Path(__file__).with_name("cell-gaussianization-result.json")
output.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n")
print(json.dumps(record, ensure_ascii=False, indent=2))
