"""Exact finite checks for series-decoration.md; no critical numerics.

Run with:
    uv run --no-project python check/series_decoration.py

The shifted-partition-function theorem and infinite-volume estimates are
analytic inputs/arguments, not claims validated by these finite checks.
"""
from fractions import Fraction as Q
from itertools import product
import json
from pathlib import Path


def must_equal(left, right, label):
    if left != right:
        raise AssertionError((label, str(left), str(right)))


def edge_data(t, u):
    v = t / u
    aa = u * (1 - v * v) / (1 - t * t)
    bb = v * (1 - u * u) / (1 - t * t)
    qq = aa + bb
    theta = bb / qq
    return v, aa, bb, qq, theta


counts = {
    "endpoint_decimation": 0,
    "conditional_regression": 0,
    "barycentric_inverse": 0,
    "constant_effective_coupling_score": 0,
    "calibrated_response": 0,
    "square_core_marginals": 0,
    "square_conditional_noise": 0,
    "anchored_gradient_identity": 0,
}
samples = []
for t in (Q(1, 5), Q(2, 5), Q(3, 7)):
    for u in (Q(1, 2), Q(2, 3), Q(3, 4), Q(4, 5)):
        v, aa, bb, qq, theta = edge_data(t, u)
        assert t < u < 1 and t < v < 1
        recovered_u2 = t * (1 - (1 - t) * theta) / (
            t + (1 - t) * theta
        )
        must_equal(recovered_u2, u * u, "inverse barycenter")
        must_equal(qq, (u + v) / (1 + t), "normalization")
        must_equal(aa / qq, 1 - theta, "left barycenter")
        counts["barycentric_inverse"] += 1
        kp1 = 1 / (1 - u * u)
        vp = -t / (u * u)
        kp2 = vp / (1 - v * v)
        qp = (1 + vp) / (1 + t)
        thetap = -2 * u * t * (1 + t) / (
            (1 - t) * (u * u + t) ** 2
        )
        centered_constants = []
        for sx, sy in product((-1, 1), repeat=2):
            weights = {
                tau: (1 + u * sx * tau) * (1 + v * tau * sy)
                for tau in (-1, 1)
            }
            zz = sum(weights.values())
            must_equal(zz, 2 * (1 + t * sx * sy), "edge decimation")
            counts["endpoint_decimation"] += 1
            mean = sum(tau * ww for tau, ww in weights.items()) / zz
            must_equal(mean, aa * sx + bb * sy, "edge regression")
            must_equal(mean / qq, (1 - theta) * sx + theta * sy,
                       "calibrated regression")
            counts["conditional_regression"] += 1
            coefficient = kp1 * sx + kp2 * sy
            centered_constants.append(mean * coefficient)
            score_mean = sum(
                ww * (tau - mean) * coefficient
                for tau, ww in weights.items()
            ) / zz
            must_equal(score_mean, 0, "conditional score mean")
            counts["constant_effective_coupling_score"] += 1
            # Gibbs response plus the explicit derivative of 1/q.
            response = sum(
                ww * (tau / qq) * (tau - mean) * coefficient
                for tau, ww in weights.items()
            ) / zz - qp * mean / (qq * qq)
            must_equal(response, thetap * (sy - sx),
                       "calibrated response including normalization")
            counts["calibrated_response"] += 1
        assert len(set(centered_constants)) == 1
        samples.append({
            "t": str(t), "u": str(u), "v": str(v),
            "theta": str(theta), "q": str(qq),
        })

# A free square of the cubic lattice, with its two e1 edges subdivided.
# Core order: (0,0,0), (1,0,0), (0,1,0), (1,1,0).
t = Q(1, 5)
paths = ((0, 1, Q(2, 3)), (2, 3, Q(3, 4)))
vertical = ((0, 2), (1, 3))
source = (Q(2, 7), Q(-3, 5))
for sigma in product((-1, 1), repeat=4):
    core_weight = Q(1)
    for xx, yy in ((0, 1), (2, 3), *vertical):
        core_weight *= 1 + t * sigma[xx] * sigma[yy]
    outcomes = []
    for tau_values in product((-1, 1), repeat=2):
        weight = Q(1)
        zetas = []
        residuals = []
        conditional_means = []
        for (xx, yy, u), tau in zip(paths, tau_values):
            v, aa, bb, qq, theta = edge_data(t, u)
            weight *= (1 + u * sigma[xx] * tau)
            weight *= (1 + v * tau * sigma[yy])
            mean = (1 - theta) * sigma[xx] + theta * sigma[yy]
            zetas.append(tau / qq)
            conditional_means.append(mean)
            residuals.append(tau / qq - mean)
        for xx, yy in vertical:
            weight *= 1 + t * sigma[xx] * sigma[yy]
        outcomes.append((weight, zetas, residuals, conditional_means))
    total = sum(item[0] for item in outcomes)
    must_equal(total, 4 * core_weight, "square core marginal")
    counts["square_core_marginals"] += 1
    cross_noise = sum(
        weight * residual[0] * residual[1]
        for weight, _, residual, _ in outcomes
    ) / total
    must_equal(cross_noise, 0, "conditional independence of path noises")
    lhs_var = sum(
        weight * sum(ff * rr for ff, rr in zip(source, residual)) ** 2
        for weight, _, residual, _ in outcomes
    ) / total
    rhs_var = sum(
        ff * ff * sum(
            weight * residual[ii] ** 2
            for weight, _, residual, _ in outcomes
        ) / total
        for ii, ff in enumerate(source)
    )
    must_equal(lhs_var, rhs_var, "noise variances add conditionally")
    counts["square_conditional_noise"] += 1
    lhs = sum(
        ff * (
            (1 - edge_data(t, u)[4]) * sigma[xx]
            + edge_data(t, u)[4] * sigma[yy] - sigma[xx]
        )
        for ff, (xx, yy, u) in zip(source, paths)
    )
    rhs = sum(
        ff * edge_data(t, u)[4] * (sigma[yy] - sigma[xx])
        for ff, (xx, yy, u) in zip(source, paths)
    )
    must_equal(lhs, rhs, "averaging discrepancy is a spin gradient")
    counts["anchored_gradient_identity"] += 1

report = {
    "status": "passed",
    "arithmetic": "exact fractions",
    "scope": (
        "Finite series-decimation, barycentric normalization, Gibbs-score "
        "response, and conditional independence. No critical exponent "
        "or infinite-volume estimate is tested numerically."
    ),
    "counts": counts,
    "parameter_samples": samples,
    "independent_analytic_obligations": [
        "FILS Gaussian domination with the stated edge-count convention",
        "Critical torus-to-free-state passage using established uniqueness",
        "Neutralizing-charge limit for the full signed-source mgf",
        "Cube Poincare / inverse-Laplacian averaging comparison",
        "All finite Lp and fixed Hilbert-dual distribution error estimates",
    ],
}
path = Path(__file__).with_suffix(".json")
path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n")
print(json.dumps({"status": report["status"], "counts": counts}))
