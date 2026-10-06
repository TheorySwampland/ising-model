#!/usr/bin/env python3
"""Finite regression checks for the independent critical-Ising research unit.

Run:
    uv run --offline python checks/check_research_identities.py
    uv run --offline python checks/check_research_identities.py --report /absolute/path/report.json

Only the Python standard library is used. Fraction calculations verify exact
finite-graph identities; binary64 calculations sample analytic formulas and
bounds, with explicit tolerances and root-tail allowances. These checks are not
proofs of infinite-volume convergence, critical exponents, non-Gaussian scaling
limits, or conformal covariance.
"""

from __future__ import annotations

import argparse
import cmath
from fractions import Fraction as Q
import hashlib
import itertools
import json
import math
from pathlib import Path
import sys


BASELINE = "f0b3f4bdf6165b10c6b543626709258e0f2dc13d"
HALF = Q(1, 2)


def product(values):
    answer = 1
    for value in values:
        answer *= value
    return answer


class Checks:
    def __init__(self):
        self.counts = {}
        self.failures = []

    def check(self, section, condition, label, details=None):
        counts = self.counts.setdefault(section, {"checks": 0, "failures": 0})
        counts["checks"] += 1
        if not condition:
            counts["failures"] += 1
            if len(self.failures) < 30:
                self.failures.append(
                    {"section": section, "label": label, "details": details}
                )

    def exact(self, section, actual, expected, label):
        self.check(
            section, actual == expected, label,
            {"actual": str(actual), "expected": str(expected)},
        )

    def close(self, section, actual, expected, label, atol=2e-12, rtol=2e-11):
        error = abs(actual - expected)
        tolerance = atol + rtol * max(abs(actual), abs(expected))
        self.check(
            section, error <= tolerance, label,
            {"error": error, "tolerance": tolerance,
             "actual": repr(actual), "expected": repr(expected)},
        )
        return error


class FiniteIsing:
    """Free-boundary zero-field spin law, computed by explicit spin enumeration."""

    def __init__(self, name, vertices, edges, tanhs=None):
        self.name = name
        self.vertices = vertices
        self.edges = tuple(edges)
        self.tanhs = tuple(tanhs or [HALF] * len(edges))
        raw = []
        for spins in itertools.product((-1, 1), repeat=vertices):
            weight = product(
                1 + t * spins[u] * spins[v]
                for (u, v), t in zip(self.edges, self.tanhs)
            )
            raw.append((spins, weight))
        normalizer = sum(weight for _, weight in raw)
        self.states = [(spins, weight / normalizer) for spins, weight in raw]
        self.correlations = {
            mask: self.expect(
                lambda spins, mask=mask: product(
                    spins[v] for v in range(vertices) if mask & (1 << v)
                )
            )
            for mask in range(1 << vertices)
        }

    def expect(self, function):
        return sum(probability * function(spins)
                   for spins, probability in self.states)

    def source(self, spins, weights):
        return sum(w * spin for w, spin in zip(weights, spins))

    def correlation(self, mask):
        return self.correlations[mask]


class ParityCurrent:
    """Independent edge-parity enumeration of current generating functions.

    Dividing every edge parity sum by cosh(J_e) gives weight 1 for even
    multiplicity and tanh(J_e) for odd multiplicity.
    """

    def __init__(self, model):
        self.model = model
        self.terms = {mask: [] for mask in range(1 << model.vertices)}
        self.partition = {mask: Q(0) for mask in self.terms}
        for parity in range(1 << len(model.edges)):
            boundary = 0
            weight = Q(1)
            for e, ((u, v), t) in enumerate(zip(model.edges, model.tanhs)):
                if parity & (1 << e):
                    boundary ^= (1 << u) | (1 << v)
                    weight *= t
            self.terms[boundary].append(parity)
            self.partition[boundary] += weight

    def toggle_boundary(self, multiindex):
        boundary = 0
        for k, (u, v) in zip(multiindex, self.model.edges):
            if k % 2:
                boundary ^= (1 << u) | (1 << v)
        return boundary

    def scaled_factorial_moment(self, source, multiindex):
        """E prod(n_e)_(k_e), divided by prod J_e**k_e, by parity sums."""
        numerator = Q(0)
        for parity in self.terms[source]:
            weight = Q(1)
            for e, (k, t) in enumerate(zip(multiindex, self.model.tanhs)):
                # An edge factorial derivative reverses parity exactly k times.
                if ((parity >> e) & 1) ^ (k % 2):
                    weight *= t
            numerator += weight
        return numerator / self.partition[source]


def connected_models():
    return [
        FiniteIsing("chain_3", 3, [(0, 1), (1, 2)]),
        FiniteIsing("triangle_3", 3, [(0, 1), (1, 2), (2, 0)]),
        FiniteIsing("square_with_diagonal_4", 4,
                    [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)]),
    ]


def check_current_identities(checks, models):
    section = "exact_current_parity_and_domination"
    details = []
    for model in models:
        currents = ParityCurrent(model)
        even = [mask for mask in model.correlations if mask.bit_count() % 2 == 0]
        for mask in model.correlations:
            checks.exact(
                section,
                currents.partition[mask] / currents.partition[0],
                model.correlation(mask),
                model.name + ": parity partition versus spin correlation",
            )
        overlap_cases = 0
        for source in even:
            for boundary in even:
                base = model.correlation(source)
                gb = model.correlation(boundary)
                ratio = model.correlation(source ^ boundary) / base
                checks.check(section, gb <= ratio <= 1 / gb,
                             model.name + ": GKS ratio domination")
                if source & boundary:
                    overlap_cases += 1
            for multiindex in itertools.product(
                    range(3), repeat=len(model.edges)):
                boundary = currents.toggle_boundary(multiindex)
                actual = currents.scaled_factorial_moment(source, multiindex)
                expected = (model.correlation(source ^ boundary)
                            / model.correlation(source))
                checks.exact(
                    section, actual, expected,
                    model.name + ": factorial parity-toggle identity",
                )
        details.append({
            "graph": model.name,
            "vertices": model.vertices,
            "edges": len(model.edges),
            "even_source_sets": len(even),
            "factorial_orders_per_edge": [0, 1, 2],
            "overlapping_source_boundary_pairs": overlap_cases,
        })

    # An independent numerical check: directly enumerate integer currents
    # on the two chain edges, including factorial orders greater than one.
    section = "numerical_truncated_integer_currents"
    model = models[0]
    currents = ParityCurrent(model)
    coupling = math.log(3.0) / 2
    cutoff = 22
    terms = {source: [] for source in currents.terms}
    for n0 in range(cutoff + 1):
        for n1 in range(cutoff + 1):
            source = currents.toggle_boundary((n0, n1))
            weight = (coupling ** (n0 + n1)
                      / (math.factorial(n0) * math.factorial(n1)))
            terms[source].append((n0, n1, weight))

    def falling(n, k):
        return product(range(n - k + 1, n + 1)) if n >= k else 0

    def exponential_tail(n, k):
        # Sum_{m>n} (m)_k J^m/m! bounded by a geometric majorant.
        first = n - k + 1
        return (coupling ** k * coupling ** first / math.factorial(first)
                / (1 - coupling / (first + 1)))

    maximum_error = 0.0
    maximum_tail_allowance = 0.0
    for source in [mask for mask in currents.terms
                   if currents.partition[mask] > 0]:
        denominator = math.fsum(weight for _, _, weight in terms[source])
        true_denominator = (math.cosh(coupling) ** 2
                            * float(currents.partition[source]))
        denominator_tail = (2 * exponential_tail(cutoff, 0)
                            * math.exp(coupling))
        checks.close(section, denominator, true_denominator,
                     "direct integer-current normalizer")
        for k in itertools.product(range(5), repeat=2):
            numerator = math.fsum(
                falling(n0, k[0]) * falling(n1, k[1]) * weight
                for n0, n1, weight in terms[source]
            )
            actual = numerator / denominator
            expected = coupling ** sum(k) * float(
                model.correlation(source ^ currents.toggle_boundary(k))
                / model.correlation(source)
            )
            numerator_tail = (
                exponential_tail(cutoff, k[0])
                * coupling ** k[1] * math.exp(coupling)
                + exponential_tail(cutoff, k[1])
                * coupling ** k[0] * math.exp(coupling)
            )
            allowance = ((numerator_tail + abs(expected) * denominator_tail)
                         / denominator)
            error = abs(actual - expected)
            maximum_error = max(maximum_error, error)
            maximum_tail_allowance = max(maximum_tail_allowance, allowance)
            checks.check(
                section, error <= allowance + 3e-12 * max(1, abs(expected)),
                "direct integer-current factorial moment",
                {"source_mask": source, "orders": k, "error": error,
                 "analytic_truncation_allowance": allowance},
            )
    return {
        "exact_graphs": details,
        "direct_chain_current_cutoff_per_edge": cutoff,
        "direct_factorial_orders_per_edge": [0, 1, 2, 3, 4],
        "maximum_binary64_error": maximum_error,
        "maximum_analytic_truncation_allowance": maximum_tail_allowance,
    }


def check_bond_defects(checks, models):
    section = "exact_finite_bond_defect_ratios"
    cases = 0
    for model in models:
        old = ParityCurrent(model)
        changes = []
        for e in range(len(model.edges)):
            for replacement in [Q(1, 4), Q(2, 3), Q(3, 4)]:
                updated = list(model.tanhs)
                updated[e] = replacement
                changes.append(updated)
        changes.append([
            Q(1, 3) if e % 2 == 0 else Q(2, 3)
            for e in range(len(model.edges))
        ])
        for updated in changes:
            modified = FiniteIsing(
                model.name + "_defect", model.vertices, model.edges, updated)
            new = ParityCurrent(modified)
            for source in model.correlations:
                if source == 0 or source.bit_count() % 2:
                    continue
                # In E^S R_J / E^empty R_J the cosh(J'_e)/cosh(J_e)
                # factors cancel; the remaining parity sums are exact rational.
                current_ratio = (
                    (new.partition[source] / old.partition[source])
                    / (new.partition[0] / old.partition[0])
                )
                spin_ratio = (modified.correlation(source)
                              / model.correlation(source))
                checks.exact(section, current_ratio, spin_ratio,
                             model.name + ": bond-defect identity")
                checks.check(section, current_ratio > 0,
                             model.name + ": positive defect amplitude")
                cases += 1

    chain = models[0]
    source = (1 << 0) | (1 << 2)
    endpoint_ratio = (chain.correlation((1 << 1) | (1 << 2))
                      / chain.correlation(source))
    for replacement in [Q(1, 4), Q(1, 3), Q(2, 3), Q(3, 4)]:
        tanh_difference = (replacement - HALF) / (1 - replacement * HALF)
        formula = ((1 + endpoint_ratio * tanh_difference)
                   / (1 + HALF * tanh_difference))
        modified = FiniteIsing("one_defect", 3, chain.edges,
                               [replacement, HALF])
        checks.exact(section, formula,
                     modified.correlation(source) / chain.correlation(source),
                     "single source-incident bond closed ratio")
    return {"defect_source_cases": cases,
            "includes_increased_and_decreased_positive_couplings": True,
            "zero_or_negative_couplings_not_used_for_positive_amplitude_claim": True}


def source_vectors(vertices):
    vectors = [
        tuple(Q(int(i == j)) for i in range(vertices))
        for j in range(vertices)
    ]
    vectors += [
        tuple(Q(1) for _ in range(vertices)),
        tuple(Q(i + 1, 2) for i in range(vertices)),
        tuple(Q(1 if i % 2 == 0 else 0) for i in range(vertices)),
    ]
    return list(dict.fromkeys(vectors))


def check_binder(checks, models):
    section = "exact_two_source_binder_algebra"
    pairs = 0
    for model in models:
        vectors = source_vectors(model.vertices)
        for aw, bw in itertools.product(vectors, repeat=2):
            values = [
                (model.source(spins, aw), model.source(spins, bw), probability)
                for spins, probability in model.states
            ]

            def moment(i, j):
                return sum(prob * a ** i * b ** j for a, b, prob in values)

            h, f, c = moment(2, 0), moment(0, 2), moment(1, 1)
            r, x = f / h, c / h
            ba, bb = 3 - moment(4, 0) / h ** 2, 3 - moment(0, 4) / f ** 2
            u31 = moment(3, 1) - 3 * h * c
            u22 = moment(2, 2) - h * f - 2 * c ** 2
            u13 = moment(1, 3) - 3 * f * c
            checks.check(section, 0 <= ba <= 2 and 0 <= bb <= 2,
                         "standardized fourth-deficit interval")
            checks.check(section, -3 * h * c <= u31 <= 0,
                         "mixed 31 cumulant interval")
            checks.check(section, -2 * c ** 2 <= u22 <= 0,
                         "mixed 22 cumulant interval with overlaps")
            checks.check(section, -3 * f * c <= u13 <= 0,
                         "mixed 13 cumulant interval")
            for q in [Q(0), Q(1, 4), Q(1, 2), Q(1), Q(2)]:
                variance = sum(prob * (a + q * b) ** 2
                               for a, b, prob in values)
                fourth = sum(prob * (a + q * b) ** 4
                             for a, b, prob in values)
                binder = 3 - fourth / variance ** 2
                epsilon = -(4 * q * u31 + 6 * q ** 2 * u22
                            + 4 * q ** 3 * u13) / h ** 2
                bound = 12 * q * x + 12 * q ** 2 * x ** 2 + 12 * q ** 3 * r * x
                checks.check(section, 0 <= epsilon <= bound,
                             "exact mixed-cumulant epsilon bound")
                rhs = ((ba + bb * q ** 4 * r ** 2 + epsilon)
                       / (1 + 2 * q * x + q ** 2 * r) ** 2)
                checks.exact(section, binder, rhs,
                             "Binder computed by spin enumeration")
                b0 = (ba + bb * q ** 4 * r ** 2) / (1 + q ** 2 * r) ** 2
                checks.check(section, abs(binder - b0)
                             <= 20 * (q * x + q ** 2 * x ** 2),
                             "explicit denominator perturbation constant")
                if q > 0:
                    bias = (ba - b0) / (2 * ba * q ** 2) - r
                    bias_formula = -(
                        ((3 * ba + bb) / (2 * ba)) * q ** 2 * r ** 2
                        + q ** 4 * r ** 3
                    ) / (1 + q ** 2 * r) ** 2
                    checks.exact(section, bias, bias_formula,
                                 "exact recovery bias, including its sign")
                    if q <= 1:
                        constant = (((3 * ba + bb) / (2 * ba)) * r ** 2
                                    + r ** 3 + 10 / ba)
                        reconstruction_error = abs(
                            (ba - binder) / (2 * ba * q ** 2) - r)
                        checks.check(
                            section, reconstruction_error
                            <= constant * (q ** 2 + x / q + x ** 2),
                            "finite explicit reconstruction error bound",
                        )
            pairs += 1

    # A decoupled finite comparison illustrates the nonzero q^2 reconstruction
    # bias even when the cross covariance is exactly zero.
    comparison = []
    ba = bb = Q(2)
    r = Q(4)
    for m in [2, 4, 8, 16, 32]:
        q = Q(1, m)
        bsum = (ba + bb * q ** 4 * r ** 2) / (1 + q ** 2 * r) ** 2
        reconstructed = (ba - bsum) / (2 * ba * q ** 2)
        bias = reconstructed - r
        comparison.append({
            "m": m, "variance_ratio": str(r),
            "reconstructed_ratio": str(reconstructed),
            "bias": str(bias), "bias_divided_by_q_squared": str(bias / q ** 2),
        })
        checks.check(section, bias <= 0, "zero-cross-covariance bias sign")
    return {"positive_source_pairs": pairs,
            "overlapping_sources_included": True,
            "q_values": ["0", "1/4", "1/2", "1", "2"],
            "independent_two_spin_comparison_only": comparison}


def characteristic(model, phases):
    return math.fsum(
        float(prob) * math.cos(sum(theta * spin
                                  for theta, spin in zip(phases, spins)))
        for spins, prob in model.states
    )


def characteristic_gradient(model, phases):
    return [
        -math.fsum(float(prob) * spins[v] * math.sin(
            sum(theta * spin for theta, spin in zip(phases, spins)))
            for spins, prob in model.states)
        for v in range(model.vertices)
    ]


def characteristic_mixed(model, phases, u, v):
    return -math.fsum(
        float(prob) * spins[u] * spins[v] * math.cos(
            sum(theta * spin for theta, spin in zip(phases, spins)))
        for spins, prob in model.states
    )


def chain_roots(blocks):
    theta = math.acos(math.sqrt(5.0) / 3.0)
    return [
        base + k * math.pi
        for k in range(blocks)
        for base in (theta, math.pi / 2, math.pi - theta)
    ]


def variance_float(model, weights):
    return math.fsum(
        float(prob) * float(model.source(spins, weights)) ** 2
        for spins, prob in model.states
    )


def normalized_mgf(model, weights, z):
    variance = variance_float(model, weights)
    return sum(
        float(prob) * cmath.exp(z * float(model.source(spins, weights))
                                / math.sqrt(variance))
        for spins, prob in model.states
    )


def normalized_mgf_source_derivative(model, weights, direction, z):
    variance = variance_float(model, weights)
    cov = math.fsum(
        float(prob) * float(model.source(spins, weights))
        * float(model.source(spins, direction))
        for spins, prob in model.states
    )
    k = cov / variance
    return sum(
        float(prob)
        * cmath.exp(z * float(model.source(spins, weights)) / math.sqrt(variance))
        * z / math.sqrt(variance)
        * (float(model.source(spins, direction))
           - k * float(model.source(spins, weights)))
        for spins, prob in model.states
    )


def radial_root(model, weights, starting_root):
    value = starting_root
    for _ in range(30):
        sums = [(float(model.source(spins, weights)), float(prob))
                for spins, prob in model.states]
        f = math.fsum(prob * math.cos(value * total) for total, prob in sums)
        derivative = -math.fsum(
            prob * total * math.sin(value * total) for total, prob in sums)
        correction = f / derivative
        value -= correction
        if abs(correction) <= 5e-15 * max(1, abs(value)):
            break
    residual = characteristic(model, [value * w for w in weights])
    if abs(residual) > 3e-12:
        raise ArithmeticError("local Newton root did not reach its tolerance")
    return value


def check_chain(checks, chain):
    exact_section = "exact_chain_low_moments"
    unit = (Q(1), Q(1), Q(1))
    variance = chain.expect(lambda spins: sum(spins) ** 2)
    fourth = chain.expect(lambda spins: sum(spins) ** 4)
    deficit = 3 - fourth / variance ** 2
    checks.exact(exact_section, variance, Q(11, 2), "chain variance")
    checks.exact(exact_section, fourth, Q(46), "chain fourth moment")
    checks.exact(exact_section, deficit, Q(179, 121), "chain fourth deficit")
    probabilities = {
        total: sum(prob for spins, prob in chain.states if sum(spins) == total)
        for total in [-3, -1, 1, 3]
    }
    checks.exact(exact_section, probabilities[3], Q(9, 32), "mass at S=3")
    checks.exact(exact_section, probabilities[1], Q(7, 32), "mass at S=1")

    section = "numerical_chain_characteristic_and_edge_inequality"
    maximum_char_error = 0.0
    for theta in [0.0, 0.1, 0.5, 1.0, math.pi / 2, 2.0, math.pi, 4.3]:
        direct = characteristic(chain, [theta] * 3)
        closed = (9 * math.cos(3 * theta) + 7 * math.cos(theta)) / 16
        maximum_char_error = max(maximum_char_error, checks.close(
            section, direct, closed, "closed chain characteristic function"))

    edge_slack = math.inf
    grid = [-math.pi / 2, -0.7, 0.0, 0.4, math.pi / 3]
    gamma = [Q(1, 4), Q(1, 8), Q(1, 4)]
    for phases in itertools.product(grid, repeat=3):
        value = characteristic(chain, phases)
        gradient = characteristic_gradient(chain, phases)
        for u, v in chain.edges:
            mixed = characteristic_mixed(chain, phases, u, v)
            lhs = value ** 2 + gradient[u] ** 2 + gradient[v] ** 2 + mixed ** 2
            rhs = 2.5 * (gradient[u] * gradient[v] - value * mixed)
            edge_slack = min(edge_slack, rhs - lhs)
            checks.check(section, lhs <= rhs + 4e-13,
                         "edge Rayleigh/deletion inequality")
        for site in range(3):
            checks.check(section,
                         value ** 2 + gradient[site] ** 2
                         >= float(gamma[site] ** 2) - 4e-13,
                         "finite-walk pinned-amplitude lower bound")

    # Root blocks are analytic families. Their truncation errors have explicit
    # integral-test bounds; binary64 checks are not interval arithmetic.
    blocks = 1800
    roots = chain_roots(blocks)
    masses = [4.0 / (11.0 * root ** 2) for root in roots]
    mass_tail_bound = 12.0 / (11.0 * math.pi ** 2 * (blocks - 1))
    square_tail_bound = 16.0 / (
        121.0 * math.pi ** 4 * (blocks - 1) ** 3)
    partial_mass = math.fsum(masses)
    partial_squares = math.fsum(p * p for p in masses)
    checks.check(section, -3e-14 <= 1 - partial_mass <= mass_tail_bound,
                 "inverse-square root sum with explicit remaining tail")
    checks.check(
        section,
        -3e-14 <= float(deficit / 3) - partial_squares
        <= square_tail_bound + 3e-14,
        "fourth deficit versus squared root masses with explicit tail",
    )

    outer = (Q(3, 10), Q(2, 5), Q(3, 10))
    center = (Q(2, 5), Q(1, 5), Q(2, 5))
    families = (outer, center, outer)
    gw = tuple(sum(chain.correlation((1 << x) ^ (1 << y))
                   for y in range(3)) for x in range(3))
    for site in range(3):
        mixture = Q(9, 11) * outer[site] + Q(2, 11) * center[site]
        checks.exact(exact_section, mixture, gw[site] / variance,
                     "root-family barycenter equals G w / V")
    for j, root in enumerate(roots[:12]):
        value = characteristic(chain, [root] * 3)
        gradient = characteristic_gradient(chain, [root] * 3)
        total_derivative = math.fsum(gradient)
        checks.close(section, value, 0.0, "explicit ordered root")
        checks.check(section, all(g * total_derivative > 0 for g in gradient),
                     "all source derivatives have the same nonzero sign")
        for site in range(3):
            checks.close(section, gradient[site] / total_derivative,
                         float(families[j % 3][site]),
                         "explicit root-family source-response coefficients")

    complex_grid = [
        0.25, 1.0, 2.0, 0.5 + 0.75j, 1.0 + 1.0j,
        2.0j, 2.7j, 2.0 + 1.0j,
    ]
    completion_section = "numerical_chain_finite_root_completion"
    max_completion_ratio = 0.0
    max_chain_gaussian_ratio = 0.0
    for z in complex_grid:
        direct = normalized_mgf(chain, unit, z)
        closed = (9 * cmath.cosh(3 * z / math.sqrt(float(variance)))
                  + 7 * cmath.cosh(z / math.sqrt(float(variance)))) / 16
        checks.close(completion_section, direct, closed,
                     "closed normalized mgf versus spin enumeration")
        gaussian = cmath.exp(z * z / 2)
        gaussian_bound = (abs(z) ** 4 * math.exp(abs(z) ** 2 / 2)
                          * float(deficit / 3) / 8)
        ratio = abs(direct - gaussian) / gaussian_bound
        max_chain_gaussian_ratio = max(max_chain_gaussian_ratio, ratio)
        checks.check(completion_section, ratio <= 1 + 2e-11,
                     "actual chain versus Gaussian squared-mass bound")
        for retained in [1, 2, 3, 5, 8, 16, 32, 64, 128]:
            head = masses[:retained]
            approximation = (cmath.exp(
                z * z / 2 * (1 - math.fsum(head)))
                * product(1 + p * z * z / 2 for p in head))
            bound = (abs(z) ** 4 * math.exp(abs(z) ** 2 / 2)
                     / (32 * retained))
            error = abs(direct - approximation)
            max_completion_ratio = max(max_completion_ratio, error / bound)
            checks.check(completion_section, error <= bound + 3e-12,
                         "sharp 1/(32 J) complex finite-root bound")

    derivative_section = "numerical_chain_source_derivatives"
    directions = [
        (Q(1), Q(0), Q(0)),
        (Q(0), Q(1), Q(0)),
        (Q(1, 5), Q(7, 10), Q(2, 5)),
        (Q(-1), Q(1, 5), Q(0)),
        (Q(1), Q(1), Q(1)),
    ]
    maximum_root_derivative_error = 0.0
    maximum_mass_derivative_error = 0.0
    maximum_product_derivative_error = 0.0
    maximum_product_tail_allowance = 0.0
    step = 1e-4
    for direction in directions:
        k = sum(d * gw_i for d, gw_i in zip(direction, gw)) / variance
        ell_family = [
            sum(d * a for d, a in zip(direction, family))
            for family in families
        ]
        delta_family = [ell - k for ell in ell_family]
        expected_square_speed = 0.0
        observed_square_speed = 0.0
        for j, root in enumerate(roots[:12]):
            ell = ell_family[j % 3]
            delta = delta_family[j % 3]
            p = masses[j]

            def perturbed_values(s):
                weights = [1.0 + s * float(d) for d in direction]
                new_root = radial_root(chain, weights, root)
                new_variance = variance_float(chain, weights)
                new_mass = 2.0 / (new_variance * new_root ** 2)
                return new_root, new_mass, new_mass ** 2

            def difference(h):
                plus, minus = perturbed_values(h), perturbed_values(-h)
                return [(u - v) / (2 * h) for u, v in zip(plus, minus)]

            coarse, fine = difference(step), difference(step / 2)
            observed = [(4 * fine_i - coarse_i) / 3
                        for coarse_i, fine_i in zip(coarse, fine)]
            expected = [
                -root * float(ell),
                2 * p * float(delta),
                4 * p ** 2 * float(delta),
            ]
            maximum_root_derivative_error = max(
                maximum_root_derivative_error, checks.close(
                    derivative_section, observed[0], expected[0],
                    "implicit root motion versus source derivative",
                    atol=3e-8, rtol=3e-9))
            maximum_mass_derivative_error = max(
                maximum_mass_derivative_error, checks.close(
                    derivative_section, observed[1], expected[1],
                    "normalized root-mass centered velocity",
                    atol=2e-9, rtol=2e-8))
            checks.close(
                derivative_section, observed[2], expected[2],
                "squared root-mass centered velocity",
                atol=3e-9, rtol=2e-8)
            observed_square_speed += abs(observed[2])
            expected_square_speed += 4 * p ** 2 * abs(float(delta))
        checks.close(
            derivative_section, observed_square_speed, expected_square_speed,
            "finite squared-mass l1 speed equals four times quadratic budget",
            atol=2e-8, rtol=2e-8)

        for z in complex_grid:
            mgf = normalized_mgf(chain, unit, z)
            direct = normalized_mgf_source_derivative(chain, unit, direction, z)
            terms = [
                p ** 2 * float(delta_family[j % 3])
                * mgf / (1 + p * z * z / 2)
                for j, p in enumerate(masses)
            ]
            series = -z ** 4 / 2 * complex(
                math.fsum(term.real for term in terms),
                math.fsum(term.imag for term in terms),
            )
            allowance = (abs(z) ** 4 / 2 * math.exp(abs(z) ** 2 / 2)
                         * max(abs(float(d)) for d in delta_family)
                         * square_tail_bound)
            error = abs(series - direct)
            maximum_product_derivative_error = max(
                maximum_product_derivative_error, error)
            maximum_product_tail_allowance = max(
                maximum_product_tail_allowance, allowance)
            checks.check(
                derivative_section,
                error <= allowance + 2e-11 * max(1, abs(direct)),
                "entire source derivative with explicit inverse-fourth tail",
                {"error": error, "tail_allowance": allowance},
            )

        # Check the entire derivative identity directly AT several simple zeros.
        # Only the deleted factor at that zero survives, so there is no division
        # by a zero-valued mgf and no infinite-series truncation here.
        for j, root in enumerate(roots[:3]):
            z = 1j * math.sqrt(float(variance)) * root
            direct = normalized_mgf_source_derivative(chain, unit, direction, z)
            derivative_z = sum(
                float(prob) * (sum(spins) / math.sqrt(float(variance)))
                * cmath.exp(z * sum(spins) / math.sqrt(float(variance)))
                for spins, prob in chain.states
            )
            expected = z * float(delta_family[j % 3]) * derivative_z
            checks.close(
                derivative_section, direct, expected,
                "entire source derivative at a simple imaginary zero",
                atol=2e-11, rtol=2e-10)

    return {
        "coupling": "J = log(3)/2; tanh(J) = 1/2",
        "characteristic_function": "(9 cos(3 theta) + 7 cos(theta))/16",
        "variance": str(variance),
        "fourth_moment": str(fourth),
        "standardized_fourth_deficit": str(deficit),
        "positive_zero_families": [
            "theta0 + k*pi", "pi/2 + k*pi", "pi - theta0 + k*pi",
        ],
        "theta0": "acos(sqrt(5)/3)",
        "root_mass": "4/(11*rho_j^2)",
        "exact_root_family_responses": {
            "outer_zero_families": [str(x) for x in outer],
            "middle_zero_family": [str(x) for x in center],
            "total_middle_family_mass": "2/11",
            "total_outer_family_mass": "9/11",
        },
        "root_blocks_retained_for_series_checks": blocks,
        "roots_retained_for_series_checks": len(roots),
        "inverse_square_remaining_tail_upper_bound": mass_tail_bound,
        "inverse_fourth_remaining_tail_upper_bound": square_tail_bound,
        "maximum_characteristic_error": maximum_char_error,
        "minimum_sampled_edge_inequality_slack": edge_slack,
        "maximum_completion_error_divided_by_sharp_bound": max_completion_ratio,
        "maximum_chain_vs_gaussian_error_divided_by_metric_bound":
            max_chain_gaussian_ratio,
        "maximum_root_derivative_error": maximum_root_derivative_error,
        "maximum_mass_derivative_error": maximum_mass_derivative_error,
        "maximum_entire_source_derivative_error": maximum_product_derivative_error,
        "maximum_entire_source_derivative_tail_allowance":
            maximum_product_tail_allowance,
        "finite_difference_method": "central Richardson, h=1e-4 and h/2",
        "nonmonotone_source_direction_included": True,
        "at_zero_entire_derivative_cases_included": True,
    }


def partitions(total, largest=None):
    if total == 0:
        yield ()
        return
    if largest is None:
        largest = total
    for first in range(min(total, largest), 0, -1):
        for tail in partitions(total - first, first):
            yield (first,) + tail


def analytic_product(parameters, z):
    gaussian_mass = 1 - sum(parameters)
    return (cmath.exp(float(gaussian_mass) * z * z / 2)
            * product(1 + float(p) * z * z / 2 for p in parameters))


def square_metric(p, q):
    return sum(abs(a * a - b * b)
               for a, b in itertools.zip_longest(p, q, fillvalue=Q(0)))


def spectral_measure(parameters):
    result = {Q(0): 1 - sum(parameters)}
    for p in parameters:
        result[p] = result.get(p, Q(0)) + p
    return result


def spectral_wasserstein(p, q):
    left, right = spectral_measure(p), spectral_measure(q)
    locations = sorted(set(left) | set(right))
    cumulative = Q(0)
    distance = Q(0)
    for index, location in enumerate(locations[:-1]):
        cumulative += left.get(location, Q(0)) - right.get(location, Q(0))
        distance += abs(cumulative) * (locations[index + 1] - location)
    return distance


def check_compact_coordinates(checks):
    exact_section = "exact_abstract_squared_mass_bounds"
    parameters = {
        tuple(Q(part, 8) for part in partition)
        for total in range(9) for partition in partitions(total)
    }
    sharp_examples = []
    for retained in range(1, 17):
        p = (Q(1, 2 * retained),) * (2 * retained)
        tail = sum(x * x for x in p[retained:])
        checks.exact(exact_section, tail, Q(1, 4 * retained),
                     "sharp universal squared-tail constant")
        parameters.add(p)
        sharp_examples.append({
            "retained_roots": retained, "total_equal_masses": 2 * retained,
            "mass": str(p[0]), "squared_tail": str(tail),
        })
    parameters = sorted(parameters)
    for p in parameters:
        for retained in range(1, len(p) + 2):
            tail = sum(x * x for x in p[retained:])
            checks.check(exact_section, tail <= Q(1, 4 * retained),
                         "1/(4 J) tail on rational compact parameters")
    max_analytic_ratio = 0.0
    metric_pairs = 0
    complex_grid = [0.2, 1.0, 1.0 + 0.5j, 2.0j, 1.5 + 1.0j]
    values = {
        (p, z): analytic_product(p, z) for p in parameters for z in complex_grid
    }
    for p, q in itertools.product(parameters, repeat=2):
        distance = square_metric(p, q)
        wasserstein = spectral_wasserstein(p, q)
        checks.check(exact_section, wasserstein <= distance,
                     "spectral W1 bounded by squared-mass l1 metric")
        if p == q:
            checks.exact(exact_section, distance, Q(0), "metric diagonal")
        else:
            checks.check(exact_section, distance > 0, "metric separation")
        metric_pairs += 1
        for z in complex_grid:
            bound = (abs(z) ** 4 / 8 * math.exp(abs(z) ** 2 / 2)
                     * float(distance))
            error = abs(values[p, z] - values[q, z])
            if bound:
                max_analytic_ratio = max(max_analytic_ratio, error / bound)
            checks.check(
                "numerical_abstract_entire_metric_comparison",
                error <= bound + 3e-12,
                "entire comparison by squared-mass l1 distance",
            )

    # Include the Gaussian remainder's derivative during interpolation, and
    # avoid divisions by individual factors so that zeros are legitimate.
    interpolation_pairs = [
        ((), (Q(1),)),
        ((Q(1),), (HALF, HALF)),
        ((Q(3, 5), Q(1, 5)), (Q(2, 5), Q(2, 5), Q(1, 5))),
        ((Q(1, 3), Q(1, 3)), (Q(1, 4), Q(1, 4))),
    ]
    maximum_derivative_error = 0.0
    for p, q in interpolation_pairs:
        padded = list(itertools.zip_longest(p, q, fillvalue=Q(0)))
        for s in [Q(0), Q(1, 4), HALF, Q(1)]:
            current = [(1 - s) * a + s * b for a, b in padded]
            increments = [b - a for a, b in padded]
            gaussian = 1 - sum(current)
            gaussian_derivative = -sum(increments)
            for z in [1.0, 1.0 + 0.5j, 1j * math.sqrt(2.0), 2.0j]:
                factors = [1 + float(x) * z * z / 2 for x in current]
                full = product(factors)
                deleted = [
                    product(factor for i, factor in enumerate(factors) if i != j)
                    for j in range(len(factors))
                ]
                exp_factor = cmath.exp(float(gaussian) * z * z / 2)
                direct = exp_factor * z * z / 2 * (
                    float(gaussian_derivative) * full
                    + sum(float(d) * part
                          for d, part in zip(increments, deleted))
                )
                canceled = -z ** 4 / 4 * exp_factor * sum(
                    float(d * value) * part
                    for d, value, part in zip(increments, current, deleted)
                )
                maximum_derivative_error = max(
                    maximum_derivative_error, checks.close(
                        "numerical_abstract_entire_metric_comparison",
                        direct, canceled,
                        "interpolated variance cancellation including Gaussian mass",
                    ))

    # Useful explicit distinction: W1 need not equal the squared-mass metric.
    p, q = (HALF, HALF), (Q(3, 4), Q(1, 4))
    checks.exact(exact_section, spectral_wasserstein(p, q), Q(1, 4),
                 "non-equality metric comparison example: W1")
    checks.exact(exact_section, square_metric(p, q), HALF,
                 "non-equality metric comparison example: squared mass")
    return {
        "finite_rational_parameter_sequences": len(parameters),
        "ordered_pairs": metric_pairs,
        "universal_tail_equality_examples": sharp_examples,
        "maximum_entire_error_divided_by_squared_metric_bound":
            max_analytic_ratio,
        "maximum_interpolation_derivative_error": maximum_derivative_error,
        "parameter_warning": (
            "The abstract compact parameters tested here are not asserted to be "
            "probability mgfs; the entire-function bounds are analytic statements."
        ),
        "extra_metric_comparison": (
            "For h(0)=0 and Lip(h)<=1, x*h(x) changes by at most "
            "|x^2-y^2|; summing yields W1(nu_p,nu_q)<=sum|p_j^2-q_j^2|."
        ),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--report", type=Path,
        default=Path(__file__).resolve().parents[1] / "output" / "research-identities.json")
    args = parser.parse_args()
    checks = Checks()
    models = connected_models()
    report = {
        "title": "Finite mathematical regression checks for critical-Ising research",
        "baseline_commit": BASELINE,
        "scope": (
            "Exact finite-graph rational identities and finite binary64 analytic "
            "samples. This is not a proof of any infinite-volume or scaling-limit "
            "conclusion, and it does not establish a critical non-Gaussian anchor."
        ),
        "dependencies": "Python standard library only",
        "python_version": sys.version.split()[0],
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "reproduce": "uv run --offline python checks/check_research_identities.py",
        "numerical_precision": "binary64, not validated interval arithmetic",
        "sections": {},
    }
    sections = [
        ("current_identities", lambda: check_current_identities(checks, models)),
        ("bond_defect_ratios", lambda: check_bond_defects(checks, models)),
        ("binder_identities", lambda: check_binder(checks, models)),
        ("three_spin_chain", lambda: check_chain(checks, models[0])),
        ("compact_squared_mass_coordinates", lambda: check_compact_coordinates(checks)),
    ]
    for name, run in sections:
        try:
            report["sections"][name] = run()
        except Exception as exc:
            checks.check(name, False, "section raised an exception",
                         {"type": type(exc).__name__, "message": str(exc)})
    report["check_counts"] = checks.counts
    report["total_checks"] = sum(x["checks"] for x in checks.counts.values())
    report["total_failures"] = sum(x["failures"] for x in checks.counts.values())
    report["failures"] = checks.failures
    report["passed"] = report["total_failures"] == 0
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(
        json.dumps(report, indent=2, sort_keys=True, allow_nan=False) + "\n",
        encoding="utf-8",
    )
    print(json.dumps({
        "passed": report["passed"],
        "checks": report["total_checks"],
        "failures": report["total_failures"],
        "report": str(args.report.resolve()),
    }, sort_keys=True))
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
