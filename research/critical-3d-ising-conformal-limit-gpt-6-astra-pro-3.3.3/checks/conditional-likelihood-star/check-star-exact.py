"""One fixed 16-spin-state certificate; no parameter/graph search.

Run only with uv run. All arithmetic deciding signs is fractions.Fraction.
The spin enumeration is independent of the binary-regression calculation.
"""
from __future__ import annotations

import itertools
import json
from fractions import Fraction as F
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def spin_certificate():
    rows = []
    for sigma in itertools.product((-1, 1), repeat=4):
        w = 1
        for j, ratio in ((1, 19), (2, 3), (3, 3)):
            if sigma[0] == sigma[j]:
                w *= ratio
        rows.append((sigma, w))
    normalizer = sum(w for _, w in rows)
    assert normalizer == 640
    energies = {}
    atoms_by_set = {}
    for observed in ((1,), (1, 2), (1, 3), (1, 2, 3)):
        groups = {}
        for sigma, w in rows:
            eta = tuple(sigma[i] for i in observed)
            if eta not in groups:
                groups[eta] = [0, 0]
            groups[eta][0] += w
            groups[eta][1] += w * sigma[0]
        energy = sum((F(m * m, mass * normalizer) for mass, m in groups.values()), F())
        name = ",".join(map(str, observed))
        energies[name] = energy
        atoms_by_set[name] = [
            {"observation": list(eta), "mass_numerator": mass, "target_numerator": m}
            for eta, (mass, m) in sorted(groups.items())
        ]
    defect = energies["1,2,3"] - energies["1,2"] - energies["1,3"] + energies["1"]
    return rows, normalizer, energies, atoms_by_set, defect


def binary_certificate():
    r, t = F(9, 10), F(1, 2)
    u, v = r * r, t * t
    k = lambda m: v * (1 - m * m) ** 2 / (1 - v * m * m)
    mp, mm = (r + t) / (1 + r * t), (r - t) / (1 - r * t)
    pp, pm = (1 + r * t) / 2, (1 - r * t) / 2
    mean_k = pp * k(mp) + pm * k(mm)
    defect = mean_k - k(r)
    closed = 2 * v * v * (1 - u) ** 2 * ((3 - v) * u - (1 + v)) / ((1 - u * v) * ((1 + v) ** 2 - 4 * u * v))
    assert defect == closed == F(141151, 19203800) > 0
    return {
        "r": str(r), "t": str(t), "m_plus": str(mp), "m_minus": str(mm),
        "p_plus": str(pp), "p_minus": str(pm), "k_r": str(k(r)),
        "k_plus": str(k(mp)), "k_minus": str(k(mm)),
        "mean_k": str(mean_k), "defect": str(defect),
        "closed_ST7": str(closed),
    }, defect


def main():
    path = ROOT / "star-exact-output.json"
    assert not (ROOT / "frozen.json").exists(), "Frozen artifacts must not be overwritten."
    rows, normalizer, energies, atoms, defect = spin_certificate()
    binary, binary_defect = binary_certificate()
    expected = {"1": F(81, 100), "1,2": F(262, 319), "1,3": F(262, 319), "1,2,3": F(50567, 60200)}
    assert energies == expected
    assert defect == binary_defect
    gap = energies["1,2,3"] - energies["1"]
    hit = 1 - (1 - F(1, 2) ** 2) ** 2
    assert gap == F(361, 12040) < hit == F(7, 16)
    output = {
        "status": "EXACT_FIXED_4_VERTEX_COUNTEREXAMPLE_TO_P_SUBMODULARITY",
        "couplings_e2J": [[0, 1, 19], [0, 2, 3], [0, 3, 3]],
        "field": "zero", "boundary": "free", "target": "sigma_0",
        "common_hard_set": [1], "new_sites": [2, 3],
        "integer_weight_normalizer_not_current_partition": normalizer,
        "spin_rows": [{"sigma": list(sigma), "weight": w} for sigma, w in rows],
        "energy_atoms": atoms,
        "prediction_energies": {key: str(value) for key, value in energies.items()},
        "positive_submodularity_defect": str(defect),
        "independent_binary_regression": binary,
        "original_current_hit_for_T_2_3": str(hit),
        "actual_common_hard_gain": str(gap),
        "scope": "No counterexample to the weaker conditional-gain <= original-current-hit comparison; no statement at uniform beta_c or in the full critical infinite state.",
        "search_scope": "Single prescribed 4-vertex fixture only; no further parameter/graph search.",
    }
    path.write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": output["status"], "energies": output["prediction_energies"], "defect": str(defect), "actual_hard_gain": str(gap), "current_hit": str(hit), "states": len(rows)}))


if __name__ == "__main__":
    main()
