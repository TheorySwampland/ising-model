#!/usr/bin/env python3
"""Exact rational certificate for the induced-path likelihood budget.

The analytic tail estimate is proved in induced-path-likelihood-budget.md.
This program checks its finite combinatorial sum and all rational margins.
It is not a floating-point quadrature or an estimate of Ising beta_c.
"""
from fractions import Fraction as F
from hashlib import sha256
import json
from pathlib import Path


def main():
    n_max = 1024
    numerator = 0
    central = 1
    for n in range(n_max + 1):
        # a_n = sum_j binom(n,j)^2 binom(2j,j), evaluated directly.
        choose_n_j = 1
        choose_2j_j = 1
        a_n = 0
        for j in range(n + 1):
            a_n += choose_n_j**2 * choose_2j_j
            if j < n:
                choose_n_j = choose_n_j * (n - j) // (j + 1)
                choose_2j_j = choose_2j_j * 2 * (2 * j + 1) // (j + 1)
        numerator = 36 * numerator + central * a_n
        central = central * 2 * (2 * n + 1) // (n + 1)
    denominator = 36**n_max
    partial = F(numerator, denominator)
    partial_upper = F(751, 500)
    # pi < 22/7 and sqrt(3*pi) < 31/10.
    assert F(66, 7) < F(31, 10)**2
    tail_upper = F(66, 7) * F(31, 10) / (16 * 32)
    assert tail_upper == F(1023, 17920)
    assert partial < partial_upper
    watson_upper = partial_upper + tail_upper
    assert watson_upper == F(698471, 448000)
    assert watson_upper < F(39, 25)
    beta_upper = F(13, 50)
    assert F(39, 25) / 6 == beta_upper
    q_upper = F(101, 100)
    derivative_margin = (2 - q_upper) - (10 - q_upper) * beta_upper**2
    assert derivative_margin == F(95569, 250000) > 0
    lambda_one_upper = 5 * beta_upper * (1 - beta_upper**2)**4
    lambda_q_upper_power_100 = 5**100 * beta_upper**99 * (1-beta_upper**2)**400
    assert lambda_one_upper < 1
    assert lambda_q_upper_power_100 < 1
    result = {
        "status": "PASS",
        "arithmetic": "exact integer and Fraction; no float used",
        "N": n_max,
        "partial_sum_formula": "sum_{n=0}^N binom(2n,n)/36^n * sum_{j=0}^n binom(n,j)^2 binom(2j,j)",
        "partial_sum_upper": str(partial_upper),
        "partial_sum_raw_numerator_sha256": sha256(str(numerator).encode()).hexdigest(),
        "partial_sum_raw_denominator_sha256": sha256(str(denominator).encode()).hexdigest(),
        "partial_sum_upper_margin": str(partial_upper-partial),
        "analytic_tail_upper": str(tail_upper),
        "watson_upper": str(watson_upper),
        "beta_c_strict_upper": str(beta_upper),
        "q_upper": str(q_upper),
        "lambda_t_derivative_numerator_lower": str(derivative_margin),
        "lambda_1_upper": str(lambda_one_upper),
        "lambda_q_upper_power_100_less_than_1": True,
        "lambda_q_upper_power_100_margin": str(1-lambda_q_upper_power_100),
        "scope": "Checks a finite exact certificate; analytic tail and IR normalization are separate proofs."
    }
    output = Path(__file__).resolve().parents[1] / "output" / "induced-path-ir-constants.json"
    output.write_text(json.dumps(result, indent=2, sort_keys=True)+"\n")
    print("PASS: exact 1024-term return sum, analytic-tail rational margin, q=101/100 contraction.")
    print(output)


if __name__ == "__main__":
    main()
