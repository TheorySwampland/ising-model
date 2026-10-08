"""Exact calibration of SR7 and SR17--SR20, not a critical asymptotic test.

Each conditional cell is the interior of a four-site free Ising path with
tanh(J)=1/3. Its two boundary spins are fixed. Two such cells are conditionally
independent, each resets at rate one. All calculations use rational arithmetic.
The generator eigenfunction identity determines the full reset semigroup
covariance analytically, so no discretization of time is used.
"""

from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json


checks = defaultdict(int)


def verify(condition, label):
    assert condition, label
    checks[label] += 1


interiors = list(product((-1, 1), repeat=2))
boundaries = list(product((-1, 1), repeat=2))
coefficients = (1, -2)
proxy = F(4, 3) * sum(c*c for c in coefficients)


def source(s):
    return coefficients[0] * s[0] + coefficients[1] * s[1]


def cell_law(eta, tilt=F(1)):
    weights = {}
    for s in interiors:
        whole = (eta[0], s[0], s[1], eta[1])
        w = F(1)
        for x in range(3):
            w *= 3 + whole[x] * whole[x+1]
        weights[s] = w * tilt**source(s)
    z = sum(weights.values(), F(0))
    return {s: w/z for s, w in weights.items()}


def expectation(p, f):
    return sum((p[s] * f(s) for s in p), F(0))


max_squared_third_over_proxy_cubed = F(0)
nonzero_conditional_thirds = 0
for eta in boundaries:
    # This single signed source tilt has t=log(3/2). The check is a finite
    # calibration; the all-real bound in the manuscript is analytic.
    p = cell_law(eta, F(3, 2))
    moments = [expectation(p, lambda s, j=j: F(source(s))**j)
               for j in range(5)]
    mean = moments[1]
    centered = lambda s: F(source(s)) - mean
    variance = expectation(p, lambda s: centered(s)**2)
    third = expectation(p, lambda s: centered(s)**3)
    fourth = expectation(p, lambda s: centered(s)**4)
    verify(third == moments[3] - 3*moments[2]*mean + 2*mean**3,
           "third_log_derivative_centering")
    verify(variance <= proxy, "one_tilt_variance_proxy")
    verify(fourth <= 16*proxy**2, "one_tilt_fourth_moment_bound")
    verify(third**2 <= variance*fourth, "Cauchy_Schwarz_cubic_bound")
    verify(third**2 <= 16*proxy**3, "one_tilt_SR7_squared")
    max_squared_third_over_proxy_cubed = max(
        max_squared_third_over_proxy_cubed, third**2/proxy**3)
    nonzero_conditional_thirds += int(third != 0)


for eta, zeta in product(boundaries, repeat=2):
    p1, p2 = cell_law(eta), cell_law(zeta)
    m1 = expectation(p1, source)
    m2 = expectation(p2, source)
    u1 = {s: F(source(s))-m1 for s in interiors}
    u2 = {s: F(source(s))-m2 for s in interiors}
    q1 = expectation(p1, lambda s: u1[s]**2)
    q2 = expectation(p2, lambda s: u2[s]**2)
    q = q1 + q2
    states = list(product(interiors, repeat=2))
    probabilities = {(s, t): p1[s]*p2[t] for s, t in states}
    u = {(s, t): u1[s] + u2[t] for s, t in states}
    square_sum = {(s, t): u1[s]**2 + u2[t]**2 for s, t in states}
    bracket_error = {a: square_sum[a]-q for a in states}

    def average(values):
        return sum((probabilities[a]*values[a] for a in states), F(0))

    def generator(values, state):
        s, t = state
        return (sum((p1[b]*(values[b, t]-values[s, t])
                     for b in interiors), F(0))
                + sum((p2[b]*(values[s, b]-values[s, t])
                       for b in interiors), F(0)))

    rates = {}
    for a in states:
        s, t = a
        verify(generator(u, a) == -u[a], "linear_source_generator")
        rate = (sum((p1[b]*(u[b, t]-u[s, t])**2
                     for b in interiors), F(0))
                + sum((p2[b]*(u[s, b]-u[s, t])**2
                       for b in interiors), F(0)))
        rates[a] = rate
        verify(rate == q + square_sum[a], "predictable_squared_jump_rate")
        verify(generator(bracket_error, a) == -bracket_error[a],
               "centered_square_sum_generator_eigenfunction")

    verify(average(u) == 0, "stationary_centering")
    verify(average({a: u[a]**2 for a in states}) == q,
           "cell_variance_tensorization")
    verify(average(rates) == 2*q, "mean_bracket_rate")
    verify(-average({a: u[a]*generator(u, a) for a in states}) == q,
           "Dirichlet_form_identity")
    verify(average(bracket_error) == 0, "bracket_error_centering")
    var1 = expectation(p1, lambda s: (u1[s]**2-q1)**2)
    var2 = expectation(p2, lambda s: (u2[s]**2-q2)**2)
    verify(average({a: bracket_error[a]**2 for a in states}) == var1+var2,
           "square_function_variance_tensorization")
    verify(var1+var2 <= 32*proxy**2, "SR19_static_fourth_moment_bound")
    # L R=-R and E R=0 imply P_t R=e^{-t}R exactly. The double integral
    # of this covariance is 2*(T-1+exp(-T))*E R^2, as derived in the text.


record = {
    "scope": "finite conditional Ising/reset identities; no critical scaling inference",
    "cell_model": "four-site path, tanh(J)=1/3, fixed endpoint spins",
    "conditional_cells": 2,
    "joint_boundary_patterns": 16,
    "states_per_joint_boundary": 16,
    "arithmetic": "fractions.Fraction throughout; no time discretization",
    "assertions": dict(sorted(checks.items())),
    "total_exact_assertions": sum(checks.values()),
    "all_passed": True,
    "conditional_skewness_at_source_log_3_over_2": nonzero_conditional_thirds,
    "largest_checked_third_squared_over_proxy_cubed":
        str(max_squared_third_over_proxy_cubed),
    "analytic_semigroup_consequence":
        "Cov(R(t),R(0)|grid)=exp(-t)*Var(R(0)|grid), since L R=-R",
    "analytic_bracket_factor": "2*(T-1+exp(-T))",
    "not_tested": [
        "arbitrary-real-field DSS inequality as a theorem",
        "uniform continuum-source or infinite-lattice estimates by enumeration",
        "critical susceptibility decay, pure-power amplitude, uniqueness, conformality",
    ],
}
destination = Path(__file__).with_name("source-response-reset-result.json")
destination.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n")
print(json.dumps(record, ensure_ascii=False, indent=2))
