"""One exact rational certificate for the three-dimensional Watson bound.

This computes a fixed finite return-probability sum, not a graph search or a
numerical quadrature. The analytic tail proof is in work/multi-port-budget.md.
All decisions use integers and Fraction. Run with uv run python.
"""

from fractions import Fraction
from math import comb
from pathlib import Path
import json


def rational(value):
    value = Fraction(value)
    return {"numerator": str(value.numerator), "denominator": str(value.denominator)}


M = 100
terms = []
head = Fraction(0)
for n in range(M + 1):
    count = comb(2 * n, n) * sum(
        comb(n, k) ** 2 * comb(2 * k, k) for k in range(n + 1)
    )
    probability = Fraction(count, 6 ** (2 * n))
    head += probability
    terms.append({
        "half_time_n": n,
        "closed_walk_count": str(count),
        "step_sequence_count": str(6 ** (2 * n)),
        "return_probability": rational(probability),
    })

# For every n>=1 the analytic proof gives
# p_{2n}(0,0) < (60/209)n^{-3/2} + 2(36/47)^n.
# At M=100 the Gaussian-tail sum is < 12/209.
gaussian_tail_upper = Fraction(12, 209)
exponential_ratio = Fraction(36, 47)
exponential_tail_upper = (
    2 * exponential_ratio ** (M + 1) / (1 - exponential_ratio)
)
watson_upper = head + gaussian_tail_upper + exponential_tail_upper
head_display_upper = Fraction(147, 100)
exponential_display_upper = Fraction(1, 10**9)
coarse_upper = (
    head_display_upper + gaussian_tail_upper + exponential_display_upper
)
watson_target = Fraction(153, 100)
beta_upper = Fraction(51, 200)
transmission_upper = Fraction(2499, 10000)
atanh_lower = transmission_upper + transmission_upper**3 / 3
row_sum_upper = 1 + 5 * transmission_upper / (1 - 4 * transmission_upper)

assert head < head_display_upper
assert exponential_tail_upper < exponential_display_upper
assert watson_upper < coarse_upper < watson_target
assert watson_target / 6 == beta_upper
assert beta_upper < atanh_lower
assert transmission_upper < Fraction(1, 4)
assert row_sum_upper == Fraction(12499, 4)

record = {
    "kind": "fixed_exact_return_sum_with_analytic_tail",
    "M": M,
    "return_count_formula": (
        "binom(2n,n) * sum_{k=0}^n binom(n,k)^2 binom(2k,k)"
    ),
    "return_denominator": "6^(2n)",
    "terms": terms,
    "partial_sum": rational(head),
    "partial_sum_upper": rational(head_display_upper),
    "partial_sum_margin": rational(head_display_upper - head),
    "gaussian_tail_upper": rational(gaussian_tail_upper),
    "exponential_tail_upper": rational(exponential_tail_upper),
    "exponential_tail_display_upper": rational(exponential_display_upper),
    "watson_rational_upper": rational(watson_upper),
    "coarse_rational_upper": rational(coarse_upper),
    "watson_target": rational(watson_target),
    "coarse_target_margin": rational(watson_target - coarse_upper),
    "IR_beta_upper": rational(beta_upper),
    "transmission_upper": rational(transmission_upper),
    "atanh_lower_two_terms": rational(atanh_lower),
    "atanh_beta_margin": rational(atanh_lower - beta_upper),
    "max_degree_five_row_sum_upper": rational(row_sum_upper),
    "analytic_dependencies": [
        "FSS 1976 Theorem 3.1: beta_c <= I(3)/2 = Watson/6.",
        "Fourier return integral, plus/minus symmetry of the cubic walk.",
        "1-cos(theta) >= 11 theta^2/24 for |theta|<=1.",
        "Outside [-1,1]^3, 1-hat_p(theta) >= 11/72 on hat_p>=0.",
        "Gaussian integral and pi>3, sqrt(33)>57/10.",
        "exp(-11/36) < 36/47 and integral tail sum n^(-3/2).",
        "atanh(x) > x+x^3/3 for 0<x<1.",
    ],
    "status": "PASS: Watson < 153/100 and tanh(beta_c) < 2499/10000 < 1/4",
    "execution_scope": (
        "One fixed exact calculation; no floating-point sign decision, "
        "quadrature, graph sampling, or old checker."
    ),
}

output = Path(__file__).resolve().parents[1] / "output/multi-port-watson.json"
output.write_text(json.dumps(record, indent=2) + "\n")
print(json.dumps({
    "output": str(output),
    "M": M,
    "partial_sum_below_147_over_100": True,
    "coarse_watson_upper": rational(coarse_upper),
    "watson_below_153_over_100": True,
    "beta_upper": rational(beta_upper),
    "transmission_upper": rational(transmission_upper),
    "row_sum_upper": rational(row_sum_upper),
    "status": record["status"],
}))
