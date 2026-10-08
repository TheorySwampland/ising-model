"""Exact finite Ising checks for semigroup-stein.md.

Run:
  uv run --no-project --python "$CODEX_PRIMARY_RUNTIME_PYTHON" python \
    research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/check/semigroup_stein.py

Rational tests solve the Poisson equation on all configurations. A separate
floating-point cube check evaluates the time survival by a reversible spectral
decomposition. No Monte Carlo or claim about critical scaling is involved.
"""
from fractions import Fraction as F
from itertools import product
from math import comb
from pathlib import Path
import json
import numpy as np


def solve_exact(a, b):
    n, k = len(a), len(b[0])
    m = [list(a[i]) + list(b[i]) for i in range(n)]
    for j in range(n):
        pivot = next(i for i in range(j, n) if m[i][j])
        m[j], m[pivot] = m[pivot], m[j]
        v = m[j][j]
        m[j] = [x / v for x in m[j]]
        for i in range(n):
            if i != j and m[i][j]:
                v = m[i][j]
                m[i] = [x - v*y for x, y in zip(m[i], m[j])]
    return [row[n:] for row in m]


def exact_case(name, n, edges, source):
    # Each edge is (i,j,r), where exp(2 J_ij)=r >= 1.
    states = list(product((-1, 1), repeat=n))
    index = {s: k for k, s in enumerate(states)}
    raw = [F(1) for _ in states]
    flips = []
    for k, s in enumerate(states):
        for i, j, r in edges:
            if s[i] == s[j]:
                raw[k] *= F(r)
        flips.append([index[s[:i]+(-s[i],)+s[i+1:]] for i in range(n)])
    z = sum(raw)
    mu = [w/z for w in raw]
    rates = [[raw[flips[k][i]]/(raw[k]+raw[flips[k][i]])
              for i in range(n)] for k in range(len(states))]
    size = len(states)
    neg_l = [[F(0) for _ in states] for _ in states]
    for k in range(size):
        for i in range(n):
            neg_l[k][k] += rates[k][i]
            neg_l[k][flips[k][i]] -= rates[k][i]
    # Fix all scalar Poisson solutions to zero at state 0, then solve
    # the remaining equations. The missing row follows from reversibility.
    sub = [row[1:] for row in neg_l[1:]]
    rhs = [[F(x) for x in s] for s in states[1:]]
    solutions = [[F(0)]*n] + solve_exact(sub, rhs)
    for k in range(size):
        for j in range(n):
            assert sum(neg_l[k][l]*solutions[l][j] for l in range(size)) == states[k][j]
    spin_sum = [sum(F(w)*s[i] for i, w in enumerate(source)) for s in states]
    variance = sum(mu[k]*spin_sum[k]**2 for k in range(size))
    green = [[sum(mu[k]*states[k][i]*states[k][j] for k in range(size))
              for j in range(n)] for i in range(n)]
    gradients = [[[F(states[k][i], 2)*(solutions[k][j]-solutions[flips[k][i]][j])
                    for j in range(n)] for i in range(n)] for k in range(size)]
    assert all(x >= 0 for row in gradients for col in row for x in col)
    edge_density = [[[F(source[i])*source[j]*2*rates[k][i]*gradients[k][i][j]/variance
                      for j in range(n)] for i in range(n)] for k in range(size)]
    pair = [[sum(mu[k]*edge_density[k][i][j] for k in range(size))
             for j in range(n)] for i in range(n)]
    assert pair == [[F(source[i])*source[j]*green[i][j]/variance
                     for j in range(n)] for i in range(n)]
    t_i = [[sum(edge_density[k][i]) for i in range(n)] for k in range(size)]
    t_factor = [sum(row) for row in t_i]
    assert sum(mu[k]*t_factor[k] for k in range(size)) == 1
    for k in range(size):
        for i in range(n):
            other = flips[k][i]
            assert mu[k]*t_i[k][i] == mu[other]*t_i[other][i]
    fourth = sum(mu[k]*spin_sum[k]**4 for k in range(size))/variance**2
    deficit = 3-fourth
    b_term = sum(F(source[i])**3*sum(green[i][j]*source[j] for j in range(n))
                 for i in range(n))/variance**2
    covariance = sum(mu[k]*t_factor[k]*spin_sum[k]**2
                     for k in range(size))/variance-1
    assert deficit == -3*covariance+2*b_term
    assert b_term <= F(max(source)**2)/variance
    for power in range(5):
        chord = F(0)
        for k in range(size):
            for i in range(n):
                left = spin_sum[k]
                jump = spin_sum[flips[k][i]]-left
                mean = sum(F(comb(power, l), l+1)*left**(power-l)*jump**l
                           for l in range(power+1))
                chord += mu[k]*t_i[k][i]*mean
        target = sum(mu[k]*spin_sum[k]**(power+2) for k in range(size))/((power+1)*variance)
        assert chord == target
    f_sum = [sum(F(source[j])*solutions[k][j] for j in range(n)) for k in range(size)]
    mean_time = sum(mu[k]*spin_sum[k]*f_sum[k] for k in range(size))/variance
    dirichlet = sum(mu[k]*sum(2*rates[k][i]*F(source[i])**2 for i in range(n))
                    for k in range(size))/variance
    assert mean_time*dirichlet >= 1
    return dict(name=name, vertices=n, configurations=size,
                edge_activities=[list(e) for e in edges], source=source,
                variance=str(variance), fourth_deficit=str(deficit),
                microscopic_correction_B=str(b_term),
                response_square_covariance=str(covariance),
                mean_selected_time=str(mean_time),
                normalized_dirichlet_energy=str(dirichlet),
                exact_source_pair_entries=n*n, exact_chord_moments=5,
                status="all rational identities passed")


def cube_time_check():
    coords = list(product(range(2), repeat=3))
    edges = [(i, j) for i in range(8) for j in range(i)
             if sum(abs(x-y) for x, y in zip(coords[i], coords[j])) == 1]
    states = np.array(list(product((-1, 1), repeat=8)), dtype=float)
    # Homogeneous exp(2 beta)=2, hence tanh(beta)=1/3. Not beta_c.
    raw = np.array([2.0**sum(s[i] == s[j] for i, j in edges) for s in states])
    mu = raw/raw.sum()
    index = {tuple(s): k for k, s in enumerate(states)}
    flips = np.array([[index[tuple(np.concatenate((s[:i], [-s[i]], s[i+1:])))]
                       for i in range(8)] for s in states])
    rates = raw[flips]/(raw[:, None]+raw[flips])
    neg_l = np.zeros((256, 256))
    for k in range(256):
        for i in range(8):
            neg_l[k, k] += rates[k, i]
            neg_l[k, flips[k, i]] -= rates[k, i]
    sqrt_mu = np.sqrt(mu)
    symmetric = sqrt_mu[:, None]*neg_l/sqrt_mu[None, :]
    assert np.max(np.abs(symmetric-symmetric.T)) < 1e-13
    eigenvalues, basis = np.linalg.eigh(symmetric)
    source = np.arange(1, 9, dtype=float)
    spin_sum = states@source
    variance = np.dot(mu, spin_sum**2)
    y = spin_sum/np.sqrt(variance)
    spectral_weights = (basis.T@(sqrt_mu*y))**2
    active = eigenvalues > 1e-10
    assert spectral_weights[~active].sum() < 1e-20
    lam, weights = eigenvalues[active], spectral_weights[active]
    assert abs(weights.sum()-1) < 1e-12
    e_dir = np.dot(weights, lam)
    solution = np.linalg.solve(neg_l+np.ones((256, 1))*mu[None, :], y)
    grad = (solution[:, None]-solution[flips])*states/2
    assert grad.min() >= -1e-12
    t_i = (source/np.sqrt(variance))[None, :]*2*rates*grad
    t_factor = t_i.sum(axis=1)
    b_term = np.dot(mu, (t_i*(source**2/variance)[None, :]).sum(axis=1))
    deficit = 3-np.dot(mu, y**4)
    cov = np.dot(mu, t_factor*y*y)-1
    residual = abs(deficit+3*cov-2*b_term)
    assert residual < 2e-12
    rows = []
    for time in (.125, .5, 2.0, 8.0):
        survival = np.dot(weights, np.exp(-lam*time))
        density = np.dot(weights, lam*np.exp(-lam*time))
        assert survival+1e-13 >= np.exp(-time*e_dir)
        assert 1-survival <= time*e_dir+1e-13
        assert density >= 0
        rows.append(dict(time=time, survival=float(survival), density=float(density),
                         exponential_lower=float(np.exp(-time*e_dir))))
    return dict(name="homogeneous induced cube", vertices=8, configurations=256,
                tanh_beta="1/3 (test value, not a critical-coupling estimate)",
                fourth_deficit=float(deficit), covariance=float(cov),
                B=float(b_term), fourth_identity_residual=float(residual),
                source=source.tolist(), spectral_time_checks=rows,
                status="numerical spectral checks passed")


def main():
    out = {
        "scope": "Finite Ising identities; no critical or continuum inference from numerical checks.",
        "exact": [
            exact_case("single spin", 1, [], [1]),
            exact_case("weighted independent spins", 3, [], [1, 2, 3]),
            exact_case("weighted ferromagnetic path", 4,
                       [(0, 1, 2), (1, 2, 3), (2, 3, 2)], [1, 2, 1, 3]),
            exact_case("homogeneous induced square", 4,
                       [(0, 1, 2), (1, 2, 2), (2, 3, 2), (3, 0, 2)], [1, 1, 1, 1]),
        ],
        "numerical_cube": cube_time_check(),
    }
    target = Path(__file__).with_suffix(".json")
    target.write_text(json.dumps(out, indent=2)+"\n")
    print(json.dumps({"output":str(target), "rational_cases":len(out["exact"]),
                      "rational_source_pair_entries":sum(x["exact_source_pair_entries"] for x in out["exact"]),
                      "rational_chord_moments":sum(x["exact_chord_moments"] for x in out["exact"]),
                      "cube_fourth_residual":out["numerical_cube"]["fourth_identity_residual"]}))


if __name__ == "__main__":
    main()
