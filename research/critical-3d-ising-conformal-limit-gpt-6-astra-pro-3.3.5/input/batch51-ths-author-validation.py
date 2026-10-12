"""Author normalization checks, not independent mathematical review.

Compare the explicit positive coefficient certificate with a direct physical
spin calculation of the original current-weighted curvature. Also compare the
constant mark with the separately known product of physical covariances.
Run only with uv run; write only in this directory.
"""
from __future__ import annotations

import json
import math
from pathlib import Path
import sys

sys.dont_write_bytecode = True
import numpy as np
from theta_hitting_probe import previous, positive_theta_current, paths_in_tree

HERE = Path(__file__).resolve().parent


def main():
    certificate = json.loads((HERE / "theta_uniform_hitting_certificate.json").read_text())
    edges = [tuple(e) for e in certificate["graph"]["edges"]]
    model = previous.FiniteModel(previous.graph(9, edges, math.asinh(0.5)), np.ones(9))
    current, _, _ = positive_theta_current(9, edges, 0)
    paths = {tuple((j, k)): sum(1 << v for v in path) for j, k, path in paths_in_tree(9, edges, 0)}
    results = []
    for H, hi in ((0.37, -0.29), (-0.41, 0.31)):
        h = np.r_[np.full(8, H), hi]
        partition = np.zeros(512)
        mean = np.zeros((512, 9))
        for D in model.masks:
            e = np.exp(model.sigma[D] @ h) * model.prior[D]
            normalization = e.sum()
            partition[D] = model.Z[D] * normalization
            mean[D] = e @ model.sigma[D] / normalization
        exterior = 511 ^ np.arange(512)
        delta = mean[511, 8] - mean[exterior, 8]
        indicator = (np.arange(512) & (1 << 8)) != 0
        base = (partition[exterior] / partition[511]) ** 2 * (indicator - delta ** 2)
        full_weights = np.exp(model.sigma[511] @ h) * model.prior[511]
        full_weights /= full_weights.sum()
        spin = model.sigma[511]
        covariance = np.einsum("s,si,sj->ij", full_weights, spin, spin) - np.outer(mean[511], mean[511])
        X, z = math.exp(2 * H), math.exp(2 * hi)
        Y = 4 * math.sinh(H) ** 2
        physical_polynomial = math.exp(8 * H + hi) * partition[511]
        worst = {"relative_error": 0.0}
        constant_error = 0.0
        for row in certificate["channel_mark_index"]:
            x = row["source_endpoint"]
            endpoints = row["path_endpoints"]
            if endpoints is None:
                mark = np.ones(512)
            else:
                pathmask = paths[tuple(endpoints)]
                mark = (np.arange(512) & pathmask) != 0
            direct = float(np.sum(current[x] * base * mark))
            coeff = certificate["coefficient_certificates"][row["coefficient_certificate_id"]]["coefficients_ascending_Y"]
            value = sum((int(a) + math.sqrt(5) * int(b)) * Y ** degree
                        for degree, (a, b) in enumerate(coeff))
            cleared = int(row["positive_integer_content"]) * X ** 16 * value
            L = math.sqrt(5) ** row["sqrt5_source_parity"] * cleared / 2 ** 58
            predicted = 4 * z ** 2 * L / physical_polynomial ** 4
            relative = abs(direct - predicted) / max(abs(direct), abs(predicted))
            if relative > worst["relative_error"]:
                worst = {"source": x, "mark": endpoints, "relative_error": relative,
                         "direct_original_curvature_times_G_xa": direct,
                         "certificate_value_times_G_xa": predicted}
            if endpoints is None:
                product = covariance[x, 8] * covariance[0, 8]
                constant_error = max(constant_error, abs(product - predicted) / max(abs(product), abs(predicted)))
        assert worst["relative_error"] < 1e-10
        assert constant_error < 1e-10
        results.append({"H": H, "h_i": hi, "checked_channel_marks": 333,
                        "worst_curvature_comparison": worst,
                        "max_relative_error_constant_covariance_identity": constant_error})
    report = {"status": "Author floating-point normalization cross-check only; no independent review vote.",
              "results": results}
    (HERE / "theta_uniform_hitting_validation.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report), flush=True)


if __name__ == "__main__":
    main()
