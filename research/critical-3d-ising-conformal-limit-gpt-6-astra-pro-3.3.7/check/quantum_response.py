"""Actual finite-Ising checks for positive gap overlap and pendant attenuation.

Run with uv run python check/quantum_response.py from the unit directory.
The rational recurrence checks are exact. Eigensystem checks are numerical
corroboration, not proofs or estimates of the critical coupling.
"""

from fractions import Fraction
from itertools import product
from pathlib import Path
import json
import math

import numpy as np
from scipy.linalg import eigh
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh


def actual_ising(vertices, t):
    vertices = list(vertices)
    n = len(vertices)
    edges = [(i, j) for i in range(n) for j in range(i + 1, n)
             if sum(abs(a - b) for a, b in zip(vertices[i], vertices[j])) == 1]
    states = np.arange(1 << n)
    spins = 2 * ((states[:, None] >> np.arange(n)) & 1) - 1
    adjacency = np.zeros((n, n))
    for i, j in edges:
        adjacency[i, j] = adjacency[j, i] = 1
    beta = math.atanh(float(t))
    means = np.tanh(beta * (spins @ adjacency))
    rates = (1 - spins * means) / 2
    logw = beta * sum(spins[:, i] * spins[:, j] for i, j in edges)
    mu = np.exp(logw - np.max(logw))
    mu /= mu.sum()
    rows, cols, vals = [states], [states], [rates.sum(axis=1)]
    for i in range(n):
        flipped = states ^ (1 << i)
        rows.append(states)
        cols.append(flipped)
        vals.append(-np.sqrt(rates[:, i] * rates[flipped, i]))
    hamiltonian = coo_matrix(
        (np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))),
        shape=(1 << n, 1 << n),
    ).tocsr()
    assert np.max(np.abs(hamiltonian @ np.sqrt(mu))) < 2e-14
    return vertices, edges, spins, mu, means, hamiltonian


def principal_check(name, vertices, t):
    vs, es, spins, mu, means, h = actual_ising(vertices, t)
    values, vectors = eigh(h.toarray(), subset_by_index=(0, 3))
    gap = values[1]
    psi = vectors[:, 1] / np.sqrt(mu)
    if np.dot(mu * spins.sum(axis=1), psi) < 0:
        psi = -psi
    states = np.arange(len(mu))
    gradients = []
    overlaps = (mu * psi) @ spins
    identities = []
    for i in range(len(vs)):
        minus = states[(states & (1 << i)) == 0]
        grad = (psi[minus ^ (1 << i)] - psi[minus]) / 2
        gradients.append(float(np.min(grad)))
        full_grad = (psi[states | (1 << i)] - psi[states & ~(1 << i)]) / 2
        identities.append(float(abs(gap * overlaps[i] -
                                    np.dot(mu * (1 - means[:, i] ** 2), full_grad))))
    odd_error = float(np.max(np.abs(psi + psi[states ^ (len(mu) - 1)])))
    assert min(gradients) > 1e-9
    assert min(overlaps) > 0
    assert max(identities) < 2e-11
    assert odd_error < 2e-10
    assert values[2] - gap > 1e-6
    return dict(name=name, vertices=len(vs), edges=len(es), tanh_beta=str(t),
                gap=float(gap), next_rate=float(values[2]),
                minimum_discrete_derivative=min(gradients),
                source_overlaps=overlaps.tolist(),
                source_identity_max_residual=max(identities),
                oddness_max_residual=odd_error)


def recurrence_exact():
    count = 0
    records = []
    for t in [Fraction(1, 5), Fraction(1, 3), Fraction(3, 4)]:
        gamma = 2 * t / (1 + t * t)
        omega = (1 - gamma) / 2
        for lam in [Fraction(0), omega / 2, omega]:
            s = 1 - lam
            q = (float(s) - math.sqrt(float(s * s - gamma * gamma))) / float(gamma)
            for n in range(1, 17):
                # Impose the real degree-one endpoint equation first.
                b = {n: Fraction(1), n - 1: s / t}
                for i in range(n - 1, 0, -1):
                    b[i - 1] = 2 * s * b[i] / gamma - b[i + 1]
                scale = b[0]
                b = {i: value / scale for i, value in b.items()}
                assert b[0] == 1
                assert s * b[n] == t * b[n - 1]
                for i in range(1, n):
                    assert s * b[i] == gamma * (b[i - 1] + b[i + 1]) / 2
                assert b[n] > 0
                assert float(b[n]) <= q ** n + 2e-14
                if lam == 0:
                    assert b[n] == t ** n
                count += 1
                if n in (1, 4, 16):
                    records.append(dict(tanh_beta=str(t), rate=str(lam), length=n,
                                        exact_endpoint_ratio=str(b[n]),
                                        q_power=q ** n))
    return dict(exact_boundary_and_recurrence_cases=count,
                zero_rate_identity="r_n(0) = tanh(beta)^n",
                selected_cases=records)


def cube_pendant_check(n):
    base = list(product((-1, 0), (0, 1), (0, 1)))
    vertices = base + [(i, 0, 0) for i in range(1, n + 1)]
    t = Fraction(3, 4)
    vs, es, spins, mu, means, h = actual_ising(vertices, t)
    # The largest computed eigenvalue exceeds the cutoff, so all rates below
    # that cutoff are represented among these lowest eigenvectors.
    values, vectors = eigsh(h, k=8, which="SA", tol=2e-13,
                           v0=np.linspace(1, 2, h.shape[0]))
    order = np.argsort(values)
    values, vectors = values[order], vectors[:, order]
    gamma = 2 * float(t) / (1 + float(t) ** 2)
    omega = (1 - gamma) / 2
    assert values[-1] > omega + 1e-4
    assert abs(values[0]) < 2e-12
    low = np.flatnonzero((values > 1e-9) & (values <= omega))
    assert len(low) >= 1
    weighted_spins = np.sqrt(mu)[:, None] * spins
    coeffs = weighted_spins.T @ vectors
    root = vertices.index((0, 0, 0))
    tip = len(vertices) - 1
    q_omega = ((1 - omega) - math.sqrt((1 - omega) ** 2 - gamma ** 2)) / gamma
    ratio_errors = []
    equation_errors = []
    for k in low:
        lam, s = values[k], 1 - values[k]
        q = (s - math.sqrt(s * s - gamma * gamma)) / gamma
        kappa = (s - float(t) / q) / (s - float(t) * q)
        expected = q ** n * (1 - kappa) / (1 - kappa * q ** (2 * n))
        ratio_errors.append(abs(coeffs[tip, k] - expected * coeffs[root, k]))
        branch = [root] + list(range(len(base), len(vertices)))
        for i in range(1, n):
            equation_errors.append(abs(s * coeffs[branch[i], k] -
                                       gamma * (coeffs[branch[i - 1], k] +
                                                coeffs[branch[i + 1], k]) / 2))
        equation_errors.append(abs(s * coeffs[tip, k] -
                                   float(t) * coeffs[branch[-2], k]))
    mass = float(np.sum(coeffs[tip, low] ** 2))
    assert mass <= q_omega ** (2 * n) + 2e-10
    assert max(ratio_errors) < 2e-9
    assert max(equation_errors) < 2e-11
    residual = float(np.max(np.linalg.norm(h @ vectors - vectors * values, axis=0)))
    assert residual < 2e-10
    _, _, _, base_mu, _, _ = actual_ising(base, t)
    marginal = np.bincount(np.arange(len(mu)) % (1 << len(base)), weights=mu,
                           minlength=1 << len(base))
    marginal_error = float(np.max(np.abs(marginal - base_mu)))
    assert marginal_error < 2e-14
    return dict(pendant_length=n, vertices=len(vs), edges=len(es),
                tanh_beta=str(t), cutoff=omega, q_cutoff=q_omega,
                gap=float(values[1]), largest_computed_rate=float(values[-1]),
                rates_below_cutoff=values[low].tolist(),
                tip_low_spectral_mass=mass,
                rigorous_mass_bound=q_omega ** (2 * n),
                endpoint_formula_max_residual=float(max(ratio_errors)),
                generator_recurrence_max_residual=float(max(equation_errors)),
                eigenpair_max_residual=residual,
                exact_blob_marginal_numerical_residual=marginal_error)


def main():
    result = dict(
        scope="Exact rational endpoint recurrence; numerical actual free induced cubic graphs. "
              "Test temperatures are not estimates of beta_c.",
        principal_mode=[
            principal_check("induced three-leaf star",
                            [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)],
                            Fraction(1, 3)),
            principal_check("induced eight-vertex cube", list(product((0, 1), repeat=3)),
                            Fraction(1, 3)),
        ],
        rational_recurrence=recurrence_exact(),
        actual_cube_with_pendant=[cube_pendant_check(n) for n in (1, 2, 3)],
        result="PASS",
    )
    out = Path(__file__).with_suffix(".json")
    out.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(dict(result="PASS",
                          exact_recurrence_cases=result["rational_recurrence"][
                              "exact_boundary_and_recurrence_cases"],
                          principal_graphs=len(result["principal_mode"]),
                          pendant_graphs=len(result["actual_cube_with_pendant"]),
                          output=str(out))))


if __name__ == "__main__":
    main()
