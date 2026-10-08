"""Exact calibration of an actual conditional-boundary magnetic tilt.

Run with:
    uv run --no-project python check/conditional_response.py

This is one declared finite Ising example, not a critical-lattice simulation.
Only rational arithmetic is used.  The dimer replication formula then disproves
one proposed universal substitution of the boundary predictor's variance for
the worst-boundary squared amplitude.
"""

from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path


def main():
    q = F(3)  # exp(2 J), hence tanh J = 1/2
    r = F(3)  # exp(2 h); every source value is even
    configuration = list(product((-1, 1), repeat=2))
    raw = {z: q if z[0] == z[1] else F(1) for z in configuration}
    partition = sum(raw.values())
    law = {z: p / partition for z, p in raw.items()}
    source = {z: z[0] + z[1] for z in configuration}
    tilt = {z: r ** (source[z] // 2) for z in configuration}
    checks = []

    def equal(label, value, expected):
        assert value == expected, (label, value, expected)
        checks.append(label)

    mean = sum(law[z] * source[z] for z in configuration)
    variance = sum(law[z] * source[z] ** 2 for z in configuration)
    fourth = sum(law[z] * source[z] ** 4 for z in configuration)
    defect = 3 * variance**2 - fourth
    generating = sum(law[z] * tilt[z] for z in configuration)
    field_law = {z: law[z] * tilt[z] / generating for z in configuration}
    magnetic_response = sum(field_law[z] * source[z] for z in configuration)

    equal("zero source mean", mean, 0)
    equal("variance", variance, 3)
    equal("fourth moment", fourth, 12)
    equal("fourth defect", defect, 15)
    equal("source generating function", generating, F(3, 2))
    equal("actual source response", magnetic_response, F(4, 3))

    boundary_law = {}
    tilted_boundary = {}
    conditional_generating = {}
    predictor = {}
    conditional_response = {}
    residual_variance = {}
    for tau in (-1, 1):
        states = [z for z in configuration if z[1] == tau]
        boundary_law[tau] = sum(law[z] for z in states)
        tilted_boundary[tau] = sum(field_law[z] for z in states)
        conditional_generating[tau] = (
            sum(law[z] * tilt[z] for z in states) / boundary_law[tau]
        )
        predictor[tau] = (
            sum(law[z] * source[z] for z in states) / boundary_law[tau]
        )
        conditional_response[tau] = (
            sum(law[z] * tilt[z] * source[z] for z in states)
            / (boundary_law[tau] * conditional_generating[tau])
        )
        residual_variance[tau] = (
            sum(law[z] * (source[z] - predictor[tau]) ** 2 for z in states)
            / boundary_law[tau]
        )
        equal(f"zero boundary marginal {tau}", boundary_law[tau], F(1, 2))
        equal(f"conditional predictor {tau}", predictor[tau], F(3 * tau, 2))
        equal(f"conditional residual variance {tau}", residual_variance[tau], F(3, 4))
        equal(
            f"actual likelihood ratio {tau}",
            tilted_boundary[tau] / boundary_law[tau],
            conditional_generating[tau] / generating,
        )

    equal("positive conditional generating", conditional_generating[1], F(5, 2))
    equal("negative conditional generating", conditional_generating[-1], F(1, 2))
    equal("positive tilted boundary marginal", tilted_boundary[1], F(5, 6))
    equal("negative tilted boundary marginal", tilted_boundary[-1], F(1, 6))
    equal("positive conditional response", conditional_response[1], F(9, 5))
    equal("negative conditional response", conditional_response[-1], -1)
    frozen_response = sum(boundary_law[t] * conditional_response[t] for t in (-1, 1))
    actual_average = sum(tilted_boundary[t] * conditional_response[t] for t in (-1, 1))
    tilted_predictor = sum(tilted_boundary[t] * predictor[t] for t in (-1, 1))
    predictor_variance = sum(boundary_law[t] * predictor[t] ** 2 for t in (-1, 1))
    mean_residual_variance = sum(
        boundary_law[t] * residual_variance[t] for t in (-1, 1)
    )
    equal("frozen conditional response", frozen_response, F(2, 5))
    equal("actual conditional average", actual_average, magnetic_response)
    equal("tilted conditional predictor", tilted_predictor, 1)
    equal("predictor variance", predictor_variance, F(9, 4))
    equal("total variance decomposition", predictor_variance + mean_residual_variance, variance)

    # Reverse entropy H = (1/2) log(1/(4 p_plus p_minus)).
    # Quenched pressure Psi = (1/2) log(F_plus F_minus).
    # Check the exact multiplicative identity without evaluating logarithms.
    exp_twice_entropy = 1 / (4 * tilted_boundary[1] * tilted_boundary[-1])
    exp_twice_quenched = conditional_generating[1] * conditional_generating[-1]
    equal("exponential reverse entropy", exp_twice_entropy, F(9, 5))
    equal("exponential frozen pressure", exp_twice_quenched, F(5, 4))
    equal(
        "exact annealed entropy decomposition",
        exp_twice_entropy * exp_twice_quenched,
        generating**2,
    )

    number = 10
    total_variance = number * variance
    total_defect = number * defect
    total_predictor_variance = number * predictor_variance
    deleted_free_variance = F(number)
    actual_normalized_defect = total_defect / total_variance**2
    false_substitution = 2 * total_variance / (15 * total_predictor_variance)
    equal("replicated half-slope ratio", deleted_free_variance / total_variance, F(1, 3))
    equal("replicated predictor ratio", total_predictor_variance / total_variance, F(3, 4))
    equal("replicated normalized defect", actual_normalized_defect, F(1, 6))
    equal("proposed variance substitution", false_substitution, F(8, 45))
    assert actual_normalized_defect < false_substitution
    checks.append("proposed variance substitution is rigorously false")

    record = {
        "status": "PASS",
        "scope": "One exact finite Ising dimer and its independent replication; not beta_c.",
        "convention": {
            "exp_2J": str(q),
            "exp_2h": str(r),
            "source": "sigma + tau",
            "observed_boundary": "tau",
            "tilted_boundary_density": "E[exp(h M)|tau] / E[exp(h M)]",
        },
        "one_dimer": {
            "variance": str(variance),
            "fourth_moment": str(fourth),
            "fourth_defect": str(defect),
            "predictor_variance": str(predictor_variance),
            "residual_variance": str(mean_residual_variance),
            "source_generating": str(generating),
            "boundary_generating": {str(k): str(v) for k, v in conditional_generating.items()},
            "tilted_boundary": {str(k): str(v) for k, v in tilted_boundary.items()},
            "conditional_response": {str(k): str(v) for k, v in conditional_response.items()},
            "frozen_response": str(frozen_response),
            "actual_response": str(magnetic_response),
            "tilted_predictor": str(tilted_predictor),
            "exp_twice_reverse_entropy": str(exp_twice_entropy),
            "exp_twice_frozen_pressure": str(exp_twice_quenched),
        },
        "replication": {
            "number": number,
            "free_slope_over_variance": str(deleted_free_variance / total_variance),
            "predictor_variance_over_variance": str(total_predictor_variance / total_variance),
            "actual_normalized_defect": str(actual_normalized_defect),
            "false_substitution_bound": str(false_substitution),
            "substitution_refuted": True,
            "general_normalized_defect": "5/(3 n)",
        },
        "assertion_count": len(checks),
        "assertion": checks,
    }
    target = Path(__file__).resolve().parents[1] / "output" / "conditional-response-check.json"
    target.write_text(json.dumps(record, indent=2) + "\n")
    print(json.dumps({"status": record["status"], "assertion_count": len(checks), "output": str(target)}))


if __name__ == "__main__":
    main()
