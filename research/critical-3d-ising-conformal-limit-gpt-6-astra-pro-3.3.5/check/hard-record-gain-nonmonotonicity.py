"""A finite certificate for the explicit three-spin hard-gain counterexample.

Only Python standard-library integers and Fraction are used. This is an author
calibration of a separately written analytic proof, not a numerical Gaussian
quadrature and not an independent nonauthor proof review.
"""
from fractions import Fraction as F
import itertools
import json
from pathlib import Path


def rational(value):
    value = F(value)
    return {"numerator": value.numerator, "denominator": value.denominator}


def weighted_moment(rows, fn):
    total = sum(w for state, w in rows)
    return sum(F(w, total) * fn(state) for state, w in rows)


def run():
    # State order: (central spin T, heavily weighted leaf A, hard leaf B).
    # Integer Gibbs atoms are original zero-field pair Ising weights up to
    # a common normalization, with exp(2 J_TA)=19 and exp(2 J_TB)=3.
    rows = []
    for state in itertools.product((-1, 1), repeat=3):
        t, a, b = state
        weight = 19 ** (t == a) * 3 ** (t == b)
        rows.append((state, weight))
    total = sum(w for state, w in rows)
    assert total == 160

    biased_records = []
    slopes = []
    for a in (-1, 1):
        group = [(state, w) for state, w in rows if state[1] == a]
        group_mass = sum(w for state, w in group)
        mean_t = weighted_moment(group, lambda state: state[0])
        var_t = 1 - mean_t ** 2
        conditional_square = F(0)
        atoms = []
        for b in (-1, 1):
            hard_group = [(state, w) for state, w in group if state[2] == b]
            hard_mass = sum(w for state, w in hard_group)
            prob = F(hard_mass, group_mass)
            mean_tb = weighted_moment(hard_group, lambda state: state[0])
            var_tb = 1 - mean_tb ** 2
            conditional_square += prob * var_tb ** 2
            atoms.append({"B": b, "probability": rational(prob),
                          "mean_T": rational(mean_tb),
                          "variance_T": rational(var_tb)})
        slope = conditional_square - var_t ** 2
        slopes.append(slope)
        biased_records.append({"A": a, "mass": group_mass,
                               "mean_T": rational(mean_t), "atoms": atoms,
                               "direct_filtering_slope": rational(slope)})

    r = F(9, 10)
    k_second_r = -2 + 18 * (4 + 3 * r*r) / (4 - r*r) ** 3
    rational_formula = (1-r*r) ** 2 * k_second_r / 2
    expected = F(9172375001, 324617590000)
    assert slopes == [expected, expected]
    assert rational_formula == expected
    assert expected > F(7, 250)

    # Arithmetic for the analytic derivative envelope. The bounds on the
    # rational functions over [-1,1] are proved in the manuscript; this
    # section verifies their exact combination, not interval sampling.
    k2_bound, k3_bound, k4_bound = F(8, 3), F(40, 3), F(488, 9)
    g2_bound = 4*k2_bound + 4*k3_bound + k4_bound/2
    j2_bound = g2_bound/2
    assert g2_bound == F(820, 9)
    assert j2_bound == F(410, 9) < 46
    tau1, tau2 = F(1, 20000), F(1, 10000)
    derivative_floor = F(7,250) - 46*tau2
    assert derivative_floor > F(1,50)
    limiting_gain_margin = F(1,50)*(tau2-tau1)
    assert limiting_gain_margin == F(1,10**6)

    M = 10**7
    lam = M+r
    responses = (1+M*r, M+r, F(1,2)*(1+M*r))
    assert max(responses) == lam
    assert M*tau1/2 == 250
    # e>2 implies exp(-250)<2^-250. No floating-point exponential is used.
    finite_error_upper = F(4*(M+1)**2, 2**250)
    assert finite_error_upper < F(1,10**60)
    certified_margin = limiting_gain_margin - 2*finite_error_upper
    assert certified_margin > 0

    return {
        "status": "PASS exact rational finite certificate",
        "scope": "Three-spin zero-field pair ferromagnet; deterministic hard leaf; proportional Gaussian query rates. No native-component or critical-scale inference.",
        "original_atom_count": len(rows), "integer_partition": total,
        "original_atoms": [{"T": state[0], "A": state[1], "B": state[2],
                            "weight": w} for state, w in rows],
        "biased_records": biased_records,
        "exact_initial_limiting_slope": rational(expected),
        "analytic_second_derivative_envelope": rational(j2_bound),
        "derivative_floor": rational(derivative_floor),
        "limiting_gain_margin": rational(limiting_gain_margin),
        "M": M, "lambda": rational(lam),
        "query_rates": [rational(F(1)/lam), rational(F(M)/lam), rational(0)],
        "rho": 1,
        "physical_times": [rational(lam*tau1), rational(lam*tau2)],
        "finite_error_upper_using_e_gt_2": rational(finite_error_upper),
        "certified_positive_margin": rational(certified_margin),
        "gaussian_quadrature_used": False,
        "critical_model_asserted": False,
    }


if __name__ == "__main__":
    result = run()
    output = Path(__file__).with_suffix(".json")
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({key: result[key] for key in (
        "status", "original_atom_count", "exact_initial_limiting_slope",
        "analytic_second_derivative_envelope", "M", "physical_times")}, indent=2))
