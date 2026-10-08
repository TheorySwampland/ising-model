#!/usr/bin/env python3
"""Independent numerical cross-check of the analytic plane result.

Run: uv run --no-project --python "$CODEX_PRIMARY_RUNTIME_PYTHON" python check/plane_rank.py
Numerical values are not interval certificates. Strict positivity is proved in
output/plane-rank.md. No critical Ising exponent is estimated here.
"""
import json
import math
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from scipy.special import beta, gamma, kv

def integral(f):
    value, error = quad(f, 0.0, np.inf, epsabs=2e-11, epsrel=2e-11, limit=300)
    return value, error

projection = []
for delta in (0.5, 0.55, 0.65, 0.75, 0.9):
    nu = 1.0 - delta
    bessel, err = integral(lambda u: u * kv(nu, u) ** 2)
    expected = gamma(1 + nu) * gamma(1 - nu) / 2
    assert abs(bessel - expected) < 2e-8
    for height in (0.7, 1.0, 2.0):
        predicted = (1 - delta) * height ** (-2 * delta)
        # Direct radial integral of positive Poisson decoder times cross kernel.
        real_value, real_error = integral(
            lambda r: 2 * nu * height ** (2 * nu) * r / (height * height + r * r) ** 2
        )
        spectral_value = 2 * height ** (-2 * delta) * bessel / (gamma(delta) * gamma(1 - delta))
        assert abs(real_value - predicted) < 2e-9
        assert abs(spectral_value - predicted) < 2e-8
        projection.append({
            "delta": delta, "height": height,
            "real_integral": real_value, "spectral_integral": spectral_value,
            "closed_value": predicted,
            "residual_fraction": 1 - 2 ** (2 * delta) * (1 - delta),
            "quadrature_error_estimate": max(err, real_error),
        })

rank = []
for delta in (0.6, 0.75, 0.9):
    rho = 1.5 - delta
    order = rho - 0.5
    def laplace(t):
        if t == 0:
            return 1.0
        return 2 / gamma(order) * (t / 2) ** order * kv(order, t)
    z = 0.5 * beta(rho - 0.5, 1 - rho)
    for n in (1, 2, 3, 4):
        heights = np.arange(1, n + 1, dtype=float)
        mat = np.array([[laplace(a+b) for b in heights] for a in heights])
        vec = np.array([laplace(a) for a in heights])
        residual = mat - np.outer(vec, vec)
        intervals = [(1+j, 1+j+0.5) for j in range(1, n+1)]
        masses = [quad(lambda r: (r*r-1) ** (-rho) / z, lo, hi)[0]
                  for lo, hi in intervals]
        logdet_bound = -2 * sum(hi for _, hi in intervals) + sum(math.log(p) for p in masses)
        for i in range(n):
            for j in range(i + 1, n):
                gap = math.exp(-intervals[i][1]) - math.exp(-intervals[j][0])
                logdet_bound += 2 * math.log(gap)
        eigmin = float(np.linalg.eigvalsh(mat)[0])
        residual_eigmin = float(np.linalg.eigvalsh(residual)[0])
        eigen_bound = math.exp(logdet_bound) / n ** (n - 1)
        assert eigmin > 0 and residual_eigmin > 0 and eigen_bound <= eigmin
        rank.append({
            "delta": delta, "n": n, "q": 1,
            "minimum_eigenvalue": eigmin,
            "centered_minimum_eigenvalue": residual_eigmin,
            "explicit_eigenvalue_lower_bound": eigen_bound,
        })
result = {
    "scope": "numerical cross-check only; proofs and hypotheses are in output/plane-rank.md",
    "projection": projection, "rank": rank,
}
destination = Path(__file__).with_suffix(".json")
destination.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({"projection_cases":len(projection),"rank_cases":len(rank),
                  "output":str(destination),"status":"passed"}))

