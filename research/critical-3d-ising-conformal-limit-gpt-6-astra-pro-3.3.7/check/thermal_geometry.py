#!/usr/bin/env python3
"""One-shot exact checks for TG-A/B/C factors, not a critical-model simulation.

Run with uv run --no-project --python "$CODEX_PRIMARY_RUNTIME_PYTHON" python
research/.../check/thermal_geometry.py.  Existing output is never overwritten.
All mathematical arithmetic uses Fraction; finite examples do not prove theorems.
"""

from __future__ import annotations

import hashlib
import itertools
import json
import math
import platform
import sys
import traceback
from datetime import datetime, timezone
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path

SOURCE = Path(__file__).resolve()
OUTPUT = SOURCE.with_suffix(".json")
CHECKS = 0


def utc():
    return datetime.now(timezone.utc).isoformat()


def require(condition, message):
    global CHECKS
    CHECKS += 1
    if not condition:
        raise AssertionError(message)


def enc(value):
    if isinstance(value, Q):
        return str(value)
    if isinstance(value, dict):
        return {str(k): enc(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [enc(v) for v in value]
    return value


def save(report):
    OUTPUT.write_text(
        json.dumps(enc(report), ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


def law(n, edges):
    states = list(itertools.product((-1, 1), repeat=n))
    weights = []
    for sigma in states:
        w = Q(1)
        for i, j, r in edges:
            w *= 1 + r * sigma[i] * sigma[j]
        require(w > 0, "finite Gibbs support must be strictly positive")
        weights.append(w)
    partition = sum(weights, Q())
    return states, [w / partition for w in weights]


def expectation(prob, values):
    return sum((p * v for p, v in zip(prob, values)), Q())


def covariance(states, prob, n):
    return [
        [expectation(prob, [s[i] * s[j] for s in states]) for j in range(n)]
        for i in range(n)
    ]


def matrix(n, edges):
    rmat = [[Q() for _ in range(n)] for _ in range(n)]
    for i, j, weight in edges:
        rmat[i][j] += weight
        if i != j:
            rmat[j][i] += weight
    return rmat


def multiply(a, b):
    n = len(a)
    return [
        [sum((a[i][k] * b[k][j] for k in range(n)), Q()) for j in range(n)]
        for i in range(n)
    ]


def trace(a):
    return sum((a[i][i] for i in range(len(a))), Q())


def energy(sigma, rmat):
    n = len(sigma)
    full = sum(
        (rmat[i][j] * sigma[i] * sigma[j] for i in range(n) for j in range(n)),
        Q(),
    ) / 2
    once = sum((rmat[i][i] / 2 for i in range(n)), Q()) + sum(
        (
            rmat[i][j] * sigma[i] * sigma[j]
            for i in range(n)
            for j in range(i + 1, n)
        ),
        Q(),
    )
    require(full == once, "unordered-edge energy factor")
    return full


def gaussian_trace_moments(gmat, rmat, order):
    n = len(gmat)
    gr = multiply(gmat, rmat)
    power = [[Q(int(i == j)) for j in range(n)] for i in range(n)]
    traces = [Q(n)]
    cumulants = [Q()]
    for k in range(1, order + 1):
        power = multiply(power, gr)
        tk = trace(power)
        traces.append(tk)
        cumulants.append(Q(math.factorial(k - 1), 2) * tk)
    moments = [Q(1)]
    for k in range(1, order + 1):
        moments.append(
            sum(
                (
                    math.comb(k - 1, j - 1) * cumulants[j] * moments[k - j]
                    for j in range(1, k + 1)
                ),
                Q(),
            )
        )
    return moments, traces


def gaussian_wick_polynomial_moments(gmat, rmat, order):
    n = len(gmat)

    @lru_cache(maxsize=None)
    def wick(powers):
        total = sum(powers)
        if total == 0:
            return Q(1)
        if total % 2:
            return Q()
        i = next(i for i, v in enumerate(powers) if v)
        left = list(powers)
        left[i] -= 1
        result = Q()
        for j, multiplicity in enumerate(left):
            if multiplicity:
                remain = left.copy()
                remain[j] -= 1
                result += multiplicity * gmat[i][j] * wick(tuple(remain))
        return result

    terms = {}
    for i in range(n):
        for j in range(i, n):
            coef = rmat[i][j] / 2 if i == j else rmat[i][j]
            if coef:
                powers = [0] * n
                powers[i] += 1
                powers[j] += 1
                terms[tuple(powers)] = coef
    poly = {tuple([0] * n): Q(1)}
    moments = []
    for k in range(order + 1):
        moments.append(sum((c * wick(p) for p, c in poly.items()), Q()))
        if k != order:
            next_poly = {}
            for powers, coefficient in poly.items():
                for addition, factor in terms.items():
                    key = tuple(x + y for x, y in zip(powers, addition))
                    next_poly[key] = next_poly.get(key, Q()) + coefficient * factor
            poly = next_poly
    return moments, wick.cache_info().currsize


def thermal_likelihood_check(n, edges, states, prob, gmat, rmat, traces):
    # u = tanh(delta/2), q = tanh(delta); rational half-tilt identities.
    u = Q(1, 2003)
    q = 2 * u / (1 + u * u)
    q2 = 2 * q / (1 + q * q)
    new_edges = [(i, j, (r + q) / (1 + r * q)) for i, j, r in edges]
    new_states, new_prob = law(n, new_edges)
    require(states == new_states, "configuration order")

    def factor(sigma, h):
        value = Q(1)
        for i, j, _ in edges:
            value *= 1 + h * sigma[i] * sigma[j]
        return value

    full = [factor(s, q) for s in states]
    half = [factor(s, u) for s in states]
    twice = [factor(s, q2) for s in states]
    zfull = expectation(prob, full)
    zhalf = expectation(prob, half)
    ztwice = expectation(prob, twice)
    m = len(edges)
    for p0, p1, f, h, t in zip(prob, new_prob, full, half, twice):
        require(p1 == p0 * f / zfull, "physical Gibbs likelihood")
        require(h * h == (1 + u * u) ** m * f, "half-tilt constant")
        require(f * f == (1 + q * q) ** m * t, "double-tilt constant")
    likelihood = [p1 / p0 for p0, p1 in zip(prob, new_prob)]
    chi2 = sum(
        ((p1 - p0) ** 2 / p0 for p0, p1 in zip(prob, new_prob)), Q()
    )
    require(
        chi2 + 1 == expectation(prob, [l * l for l in likelihood]),
        "chi-square density identity",
    )
    require(
        chi2 + 1 == (1 + q * q) ** m * ztwice / (zfull * zfull),
        "chi-square double-temperature partition identity",
    )
    affinity_squared = zhalf * zhalf / ((1 + u * u) ** m * zfull)
    require(0 < affinity_squared <= 1, "Hellinger affinity range")
    tv = sum((abs(p1 - p0) for p0, p1 in zip(prob, new_prob)), Q()) / 2

    # artanh(q) <= q/(1-q^2), and b <= ||G||_infty ||R||_infty.
    delta_upper = q / (1 - q * q)
    b_upper = max(sum(row, Q()) for row in gmat) * max(
        sum(row, Q()) for row in rmat
    )
    t_exact = traces[2]
    require(2 * delta_upper * b_upper < 1, "twice-tilt smallness")
    exponent_upper = (
        t_exact * delta_upper**2 / (1 - 2 * delta_upper * b_upper)
    )
    require(0 <= exponent_upper < 1, "rational exponential envelope")
    # exp(x)-1 <= x/(1-x) for 0 <= x < 1.
    chi2_upper = exponent_upper / (1 - exponent_upper)
    require(chi2 <= chi2_upper, "TG chi-square rational majorant")
    h2_upper = t_exact * delta_upper**2 / (8 * (1 - delta_upper * b_upper))
    require(0 <= h2_upper < 1, "Hellinger rational comparison range")
    require(
        affinity_squared >= (1 - h2_upper) ** 2,
        "TG Hellinger bound without numerical square roots",
    )
    tv2_upper = t_exact * delta_upper**2 / (4 * (1 - delta_upper * b_upper))
    require(tv * tv <= tv2_upper, "TG TV rational square bound")
    return {
        "half_tanh": u,
        "tanh_delta": q,
        "delta_upper": delta_upper,
        "b_upper": b_upper,
        "T_exact": t_exact,
        "chi_squared": chi2,
        "chi_squared_rational_upper": chi2_upper,
        "affinity_squared": affinity_squared,
        "hellinger_squared_upper": h2_upper,
        "tv": tv,
        "tv_squared_upper": tv2_upper,
    }


def run_case(name, n, edges, insertion=None):
    states, prob = law(n, edges)
    gmat = covariance(states, prob, n)
    require(
        all(gmat[i][i] == 1 for i in range(n)), name + ": covariance diagonal"
    )
    require(all(x >= 0 for row in gmat for x in row), name + ": G positivity")
    rmat = matrix(
        n, insertion if insertion is not None else [(i, j, Q(1)) for i, j, _ in edges]
    )
    require(all(x >= 0 for row in rmat for x in row), name + ": R positivity")
    energies = [energy(s, rmat) for s in states]
    raw = [expectation(prob, [e**k for e in energies]) for k in range(9)]
    gmom, traces = gaussian_trace_moments(gmat, rmat, 8)
    wick, cache_size = gaussian_wick_polynomial_moments(gmat, rmat, 4)
    for k, value in enumerate(wick):
        require(value == gmom[k], name + ": independent Wick/trace order " + str(k))
    for k in range(9):
        require(raw[k] <= gmom[k], name + ": raw moment domination order " + str(k))
    require(raw[1] == traces[1] / 2, name + ": equal first moments")
    variance = raw[2] - raw[1] ** 2
    gaussian_variance = gmom[2] - gmom[1] ** 2
    require(gaussian_variance == traces[2] / 2, name + ": Gaussian variance factor")
    require(variance <= traces[2] / 2, name + ": energy Fisher upper")

    result = {
        "name": name,
        "vertices": n,
        "edge_tanh_parameters": edges,
        "R": rmat,
        "G": gmat,
        "ising_raw_energy_moments_0_through_8": raw,
        "gaussian_raw_energy_moments_0_through_8": gmom,
        "independent_wick_orders": list(range(5)),
        "wick_cache_states": cache_size,
        "variance": variance,
        "gaussian_variance": gaussian_variance,
        "traces_GR_powers_0_through_8": traces,
    }
    if insertion is None:
        result["thermal_likelihood"] = thermal_likelihood_check(
            n, edges, states, prob, gmat, rmat, traces
        )
    else:
        result["thermal_likelihood"] = "Not tested: general weighted/diagonal or zero insertion."
    return result


def main(report):
    cases = [
        ("single_edge", 2, [(0, 1, Q(1, 2))], None),
        ("path_3", 3, [(0, 1, Q(1, 3)), (1, 2, Q(2, 5))], None),
        (
            "square_4", 4,
            [(0, 1, Q(1, 5)), (1, 2, Q(2, 7)), (2, 3, Q(3, 8)), (0, 3, Q(1, 4))],
            None,
        ),
        (
            "cube_8", 8,
            [(i, j, Q(1, 3)) for i in range(8) for j in range(i + 1, 8)
             if (i ^ j) in (1, 2, 4)],
            None,
        ),
        (
            "weighted_positive_insertion_with_diagonal", 3,
            [(0, 1, Q(1, 3)), (1, 2, Q(2, 5))],
            [(0, 0, Q(1, 3)), (0, 1, Q(2, 3)), (1, 2, Q(3, 4)), (0, 2, Q(1, 4))],
        ),
        ("zero_insertion", 2, [(0, 1, Q(1, 2))], []),
    ]
    report["cases"] = []
    for name, n, edges, insertion in cases:
        report["cases"].append(run_case(name, n, edges, insertion))
        report["checks_completed"] = CHECKS
        save(report)

    # Exact indefinite-adjacency calibration.
    edge = report["cases"][0]
    eigenvalues = [Q(3, 2), Q(-1, 2)]
    for k in range(1, 9):
        require(
            edge["traces_GR_powers_0_through_8"][k]
            == sum((x**k for x in eigenvalues), Q()),
            "negative adjacency eigenvalue power " + str(k),
        )
    report["negative_eigenvalue_calibration"] = {
        "single_edge_K_eigenvalues": eigenvalues,
        "verified_trace_orders": list(range(1, 9)),
    }

    # Intentional counterexample: PSD R with negative entries is outside TG.
    states, prob = law(2, [(0, 1, Q(1, 2))])
    gmat = covariance(states, prob, 2)
    signed_r = [[Q(1), Q(-1)], [Q(-1), Q(1)]]
    energies = [energy(s, signed_r) for s in states]
    mean = expectation(prob, energies)
    variance = expectation(prob, [e * e for e in energies]) - mean * mean
    gaussian, traces = gaussian_trace_moments(gmat, signed_r, 2)
    gaussian_variance = gaussian[2] - gaussian[1] ** 2
    require(mean == Q(1, 2), "signed PSD counterexample mean")
    require(variance == Q(3, 4), "signed PSD counterexample Ising variance")
    require(gaussian_variance == Q(1, 2), "signed PSD Gaussian variance")
    require(variance > gaussian_variance, "PSD-only extension intentionally fails")
    report["outside_scope_counterexample"] = {
        "R": signed_r,
        "R_factor": "u u^T with u=(1,-1); hence PSD but not entrywise nonnegative",
        "mean": mean,
        "ising_variance": variance,
        "same_covariance_gaussian_variance": gaussian_variance,
        "conclusion": "Centered positive MGF domination fails already at order two.",
    }

    for radius in range(1, 65):
        s1 = Q(1) + sum(
            (Q(24 * r * r + 2, 1 + r) for r in range(1, 2 * radius + 1)), Q()
        )
        s2 = Q(1) + sum(
            (Q(24 * r * r + 2, (1 + r) ** 2) for r in range(1, 2 * radius + 1)), Q()
        )
        require(s1 <= 79 * radius**2, "S1 shell constant")
        require(s2 <= 53 * radius, "S2 shell constant")
    require(36 * 27 * 53 == 51516, "trace geometric constant")
    require(2 * 51516 == 103032, "chi-square simplified constant")
    report["shell_constant_calibration"] = {
        "radii_checked": [1, 64],
        "analytic_proof_location": "work/thermal-geometry.md TG24--TG27",
        "b_coefficient": 474,
        "T_coefficient": 51516,
        "chi_squared_exponent_coefficient": 103032,
    }


if __name__ == "__main__":
    if OUTPUT.exists():
        raise SystemExit(
            "Refusing to rerun or overwrite existing evidence: " + str(OUTPUT)
        )
    source_bytes = SOURCE.read_bytes()
    report = {
        "status": "RUNNING",
        "started_utc": utc(),
        "unit": "Ising 3.3.7",
        "batch": "010",
        "author_branch": "thermal_geometry010",
        "source_path": str(SOURCE),
        "source_bytes": len(source_bytes),
        "source_sha256": hashlib.sha256(source_bytes).hexdigest(),
        "python_version": platform.python_version(),
        "arithmetic": "fractions.Fraction only for all mathematical comparisons",
        "scope": "One new finite exact checker; not a simulation or proof of the scaling limit.",
        "checks_completed": 0,
    }
    save(report)
    try:
        main(report)
    except BaseException:
        report["status"] = "FAIL"
        report["finished_utc"] = utc()
        report["checks_completed"] = CHECKS
        report["traceback"] = traceback.format_exc()
        report["source_at_failed_execution"] = source_bytes.decode("utf-8")
        save(report)
        raise
    report["status"] = "PASS"
    report["finished_utc"] = utc()
    report["checks_completed"] = CHECKS
    save(report)
    print(json.dumps({
        "status": report["status"],
        "checks_completed": CHECKS,
        "cases": len(report["cases"]),
        "output": str(OUTPUT),
        "source_sha256": report["source_sha256"],
    }, ensure_ascii=False))

