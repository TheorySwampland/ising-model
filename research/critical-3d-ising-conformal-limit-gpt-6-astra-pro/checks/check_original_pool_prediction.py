#!/usr/bin/env python3
"""Author-side deterministic calibration of P62 OPP9--OPP13.

This checks only a fixed finite binary-sign/Gaussian kernel.  It does not
sample Ising currents or prove a source-density, critical, or volume limit.

For each component sign state eps, U is computed as the product of the two
source sums, not from the quadratic expansion being tested.  Build the
original *per observed site, per replica* channel matrix A, so Y=A eps+Z.
Enumerate all 2**n fair sign states.  Their likelihood relative to standard
normal Y is exp(Y.(A eps)-|A eps|**2/2); these raw likelihoods give E[U|Y].

To integrate deterministically without a high-dimensional tensor grid,
let Q contain the normalized nonzero columns of A.  Different components
have disjoint channel coordinates, so these columns are orthogonal.  The
orthogonal noise coordinates cancel from every likelihood and integrate
to one.  Hence, writing Y=Q z in the likelihood formula, the exact energy
is an integral over independent standard normal z of

    mean_eps(likelihood) * posterior(U)**2.

The Gauss--Hermite integrator evaluates this expression from the raw
channel means.  It never uses OPP12 or a product-posterior formula.
OPP12 is evaluated separately using a one-dimensional binary Q integral.

Run without network access:
    uv run --offline python checks/check_original_pool_prediction.py
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import product
import json
from pathlib import Path

import numpy as np
from scipy.special import logsumexp, roots_hermitenorm


ORDERS = (32, 64, 96)
SCALAR_ORDER = 256
ENERGY_TOL = 5e-9
ALGEBRA_TOL = 2e-12
CONTROL_GAP = 1e-3


@dataclass(frozen=True)
class Case:
    name: str
    q: tuple[int, ...]
    weights: tuple[tuple[float, ...], ...]
    observed: tuple[tuple[bool, ...], ...]
    alpha: float
    lam: float
    variance: float


CASES = (
    Case(
        "two_same_unequal",
        (1, 1),
        ((0.8, 0.3), (1.2, 0.4)),
        ((True, False), (True, True)),
        0.65, 2.1, 3.7,
    ),
    Case(
        "two_opposite_unequal",
        (1, -1),
        ((0.8, 0.3), (1.2, 0.4)),
        ((True, False), (True, True)),
        0.65, 2.1, 3.7,
    ),
    Case(
        "three_two_plus_one_minus",
        (1, 1, -1),
        ((0.9, 0.2), (0.6, 0.5), (0.7, 0.15)),
        ((True, False), (True, True), (False, True)),
        0.8, 1.7, 3.25,
    ),
    Case(
        "three_same_color_partner_unobserved",
        (1, -1, 1),
        ((0.7, 0.3), (1.0, 0.4), (0.5, 0.2)),
        ((True, True), (True, False), (False, False)),
        0.7, 1.8, 3.4,
    ),
    Case(
        "three_all_minus_unequal_partial",
        (-1, -1, -1),
        ((0.4, 0.25), (0.9, 0.2), (0.6, 0.55)),
        ((True, False), (True, True), (False, True)),
        0.55, 1.85, 3.1,
    ),
    Case(
        "zero_strength_three_mixed",
        (1, -1, 1),
        ((0.7, 0.3), (1.0, 0.4), (0.5, 0.2)),
        ((True, True), (True, True), (True, False)),
        0.0, 1.8, 3.4,
    ),
)


def normal_quadrature(order: int) -> tuple[np.ndarray, np.ndarray]:
    nodes, weights = roots_hermitenorm(order)
    return nodes, weights / np.sqrt(2.0 * np.pi)


def binary_q(u: float, order: int = SCALAR_ORDER) -> float:
    if u == 0.0:
        return 0.0
    nodes, weights = normal_quadrature(order)
    return float(weights @ np.tanh(u + np.sqrt(u) * nodes) ** 2)


def setup(case: Case) -> dict[str, np.ndarray | float]:
    n = len(case.q)
    if n not in (2, 3) or any(q not in (-1, 1) for q in case.q):
        raise AssertionError("Only the specified 2--3 component cases are used")
    if case.alpha < 0 or case.lam <= 0 or case.variance <= 0:
        raise AssertionError("Invalid channel or source normalizer")
    q = np.asarray(case.q, dtype=float)
    a = np.array([sum(group) for group in case.weights])
    b = np.array([
        sum(w for w, seen in zip(group, seen_group, strict=True) if seen)
        for group, seen_group in zip(case.weights, case.observed, strict=True)
    ])
    rows = []
    for c, (group, seen_group) in enumerate(
        zip(case.weights, case.observed, strict=True)
    ):
        for w, seen in zip(group, seen_group, strict=True):
            if w < 0:
                raise AssertionError("Source weights must be nonnegative")
            if seen:
                row = np.zeros(n)
                row[c] = np.sqrt(case.alpha * w / case.lam)
                rows.extend((row, q[c] * row))
    channel = np.asarray(rows).reshape(-1, n)
    states = np.asarray(list(product((-1.0, 1.0), repeat=n)))
    # Direct physical target: this does not use OPP11.
    target = (states @ a) * (states @ (q * a)) / case.variance
    raw_means = states @ channel.T
    gram = channel.T @ channel
    precision = 2.0 * case.alpha * b / case.lam
    r = a * a / case.variance
    d = float(q @ r)
    return {
        "q": q, "a": a, "b": b, "r": r, "d": d,
        "states": states, "target": target, "channel": channel,
        "raw_means": raw_means, "gram": gram, "precision": precision,
    }


def likelihood_energy(data: dict, order: int) -> tuple[float, float]:
    """Integrate the directly enumerated raw-channel posterior squared."""
    channel = data["channel"]
    norms2 = np.sum(channel * channel, axis=0)
    active = norms2 > 0.0
    # This is a change of Gaussian coordinates, not an assumed OPP9 dose.
    basis = channel[:, active] / np.sqrt(norms2[active])
    rank = int(np.sum(active))
    raw_means = data["raw_means"]
    half_norms2 = 0.5 * np.sum(raw_means * raw_means, axis=1)
    log_states = np.log(len(raw_means))
    nodes, weights = normal_quadrature(order)
    energy = 0.0
    total_mass = 0.0
    total_nodes = order**rank
    for start in range(0, total_nodes, 8192):
        stop = min(total_nodes, start + 8192)
        if rank:
            indices = np.array(np.unravel_index(
                np.arange(start, stop), (order,) * rank
            )).T
            coordinates = nodes[indices]
            quadrature_weights = np.prod(weights[indices], axis=1)
        else:
            coordinates = np.zeros((1, 0))
            quadrature_weights = np.ones(1)
        raw_y = coordinates @ basis.T
        log_likelihood = raw_y @ raw_means.T - half_norms2
        log_total = logsumexp(log_likelihood, axis=1)
        posterior_weights = np.exp(log_likelihood - log_total[:, None])
        posterior_target = posterior_weights @ data["target"]
        output_density = np.exp(log_total - log_states)
        integration_weights = quadrature_weights * output_density
        total_mass += float(np.sum(integration_weights))
        energy += float(integration_weights @ (posterior_target**2))
    return energy, total_mass


def formula_energy(
    data: dict,
    *,
    dose_factor: float = 1.0,
    same_color_only: bool = True,
    pair_coefficient: float = 4.0,
) -> tuple[float, np.ndarray]:
    q_values = np.array([binary_q(dose_factor * u) for u in data["precision"]])
    pair_sum = 0.0
    for c in range(len(data["q"])):
        for other in range(c + 1, len(data["q"])):
            if not same_color_only or data["q"][c] == data["q"][other]:
                pair_sum += data["r"][c] * data["r"][other] * q_values[c] * q_values[other]
    return data["d"] ** 2 + pair_coefficient * pair_sum, q_values


def check_case(case: Case) -> dict:
    data = setup(case)
    expected, q_values = formula_energy(data)
    evaluations = [likelihood_energy(data, order) for order in ORDERS]
    energies = [item[0] for item in evaluations]
    direct = energies[-1]
    mass_error = max(abs(item[1] - 1.0) for item in evaluations)
    energy_error = abs(direct - expected)
    convergence_error = abs(energies[-1] - energies[-2])
    precision_error = float(np.max(np.abs(
        data["gram"] - np.diag(data["precision"])
    )))

    expansion = np.full(len(data["states"]), data["d"])
    for c in range(len(case.q)):
        for other in range(c + 1, len(case.q)):
            if case.q[c] == case.q[other]:
                expansion += (
                    2.0 * case.q[c] * np.sqrt(data["r"][c] * data["r"][other])
                    * data["states"][:, c] * data["states"][:, other]
                )
    expansion_error = float(np.max(np.abs(expansion - data["target"])))

    rho = float(np.sum(data["r"]))
    r_star = float(np.max(data["r"]))
    x = float(np.sum(data["b"]) / case.lam)
    s = float(data["r"] @ q_values)
    nonlinear = expected - data["d"] ** 2
    s_upper = min(rho, 2.0 * case.alpha * r_star * x)
    pair_upper = 2.0 * s * s
    final_upper = 4.0 * case.alpha * rho * r_star * x
    inequality_violation = max(
        0.0, s - s_upper, nonlinear - pair_upper, pair_upper - final_upper
    )
    prior_energy = float(np.mean(data["target"]**2))
    prior_bound_violation = max(0.0, direct - prior_energy, data["d"]**2 - direct)
    if energy_error > ENERGY_TOL or convergence_error > ENERGY_TOL:
        raise AssertionError(f"{case.name}: quadrature or OPP12 mismatch")
    if mass_error > ALGEBRA_TOL:
        raise AssertionError(f"{case.name}: output likelihood does not normalize")
    if max(precision_error, expansion_error, inequality_violation,
           prior_bound_violation) > ALGEBRA_TOL:
        raise AssertionError(f"{case.name}: OPP9/11/13 finite algebra failure")

    wrong_dose, _ = formula_energy(data, dose_factor=0.5)
    wrong_filter, _ = formula_energy(data, same_color_only=False)
    wrong_coefficient, _ = formula_energy(data, pair_coefficient=1.0)
    return {
        "case": case.name,
        "q": list(case.q),
        "source_masses": data["a"].tolist(),
        "observed_masses": data["b"].tolist(),
        "raw_channels": int(data["channel"].shape[0]),
        "observed_rank": int(np.sum(data["precision"] > 0)),
        "precisions": data["precision"].tolist(),
        "energy_by_order": dict(zip(map(str, ORDERS), energies, strict=True)),
        "opp12_energy": expected,
        "absolute_error": energy_error,
        "last_order_change": convergence_error,
        "output_mass_error": mass_error,
        "opp9_gram_error": precision_error,
        "opp11_statewise_error": expansion_error,
        "opp13_max_violation": inequality_violation,
        "wrong_formula_gaps": {
            "omit_second_replica_precision": abs(direct - wrong_dose),
            "omit_same_color_filter": abs(direct - wrong_filter),
            "omit_factor_two_in_quadratic_U": abs(direct - wrong_coefficient),
        },
    }


def check_binary_q() -> dict:
    nodes, weights = normal_quadrature(SCALAR_ORDER)
    identity_error = 0.0
    ceiling_violation = 0.0
    convergence_error = 0.0
    grid = (0.0, 0.001, 0.03, 0.2, 0.7, 1.4, 3.0)
    for u in grid:
        value = binary_q(u)
        posterior_identity = float(weights @ np.tanh(u + np.sqrt(u) * nodes))
        identity_error = max(identity_error, abs(value - posterior_identity))
        ceiling_violation = max(ceiling_violation, -value, value - min(1.0, u))
        convergence_error = max(convergence_error, abs(value - binary_q(u, 192)))
    if max(identity_error, ceiling_violation, convergence_error) > ENERGY_TOL:
        raise AssertionError("Binary posterior identity or Q ceiling mismatch")
    return {
        "precisions": list(grid),
        "quadrature_order": SCALAR_ORDER,
        "posterior_identity_max_error": identity_error,
        "q_ceiling_max_violation": max(0.0, ceiling_violation),
        "order_192_to_256_max_change": convergence_error,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-json", type=Path)
    args = parser.parse_args()
    scalar = check_binary_q()
    cases = [check_case(case) for case in CASES]
    control_names = tuple(cases[0]["wrong_formula_gaps"])
    controls = {
        name: {
            "max_gap": max(case["wrong_formula_gaps"][name] for case in cases),
            "detected_cases": [case["case"] for case in cases
                               if case["wrong_formula_gaps"][name] > CONTROL_GAP],
        }
        for name in control_names
    }
    if any(item["max_gap"] <= CONTROL_GAP for item in controls.values()):
        raise AssertionError("A deliberately incorrect formula escaped all controls")
    result = {
        "status": "pass",
        "scope": "author-side finite binary Gaussian kernel calibration only",
        "method": "enumerated raw per-site two-replica likelihood; deterministic orthogonal-coordinate Gauss-Hermite integral",
        "orders": list(ORDERS),
        "energy_tolerance": ENERGY_TOL,
        "algebra_tolerance": ALGEBRA_TOL,
        "scalar_check": scalar,
        "max_opp12_error": max(case["absolute_error"] for case in cases),
        "max_last_order_change": max(case["last_order_change"] for case in cases),
        "cases": cases,
        "deliberately_wrong_controls": controls,
        "does_not_establish": [
            "critical Ising source bias or selected-density transfer",
            "infinite-volume or complete-component passage",
            "positive original response or the original conformal-limit proposition",
            "an independent review verdict",
        ],
    }
    output = json.dumps(result, sort_keys=True, indent=2, allow_nan=False) + "\n"
    if args.output_json is not None:
        args.output_json.write_text(output, encoding="utf-8")
    print(output, end="")


if __name__ == "__main__":
    main()
