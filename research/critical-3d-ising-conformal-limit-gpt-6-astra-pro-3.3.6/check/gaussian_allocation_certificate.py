"""One exact original-Ising certificate; no graph or parameter scan.

K_64, tanh(J)=1/64. All proof comparisons use Fraction/integer arithmetic.
Run with: uv run --no-project python check/gaussian_allocation_certificate.py
"""
from fractions import Fraction
from math import comb
import json


def main():
    n = 64
    falling4 = n * (n - 1) * (n - 2) * (n - 3)
    weights = [
        comb(n, k) * 65 ** ((k - 32) ** 2)
        * 63 ** (1024 - (k - 32) ** 2)
        for k in range(n + 1)
    ]
    partition = sum(weights)
    t2 = sum(weight * (2 * k - n) ** 2 for k, weight in enumerate(weights))
    t4 = sum(weight * (2 * k - n) ** 4 for k, weight in enumerate(weights))
    g_numerator = t2 - n * partition
    h_numerator = t4 - (6 * n - 8) * t2 + 3 * n * (n - 2) * partition
    g_denominator = n * (n - 1) * partition
    h_denominator = falling4 * partition

    # These are the two finite integer comparisons used in the manuscript.
    assert g_numerator >= 0
    assert 100 * g_numerator < 13 * g_denominator
    assert 125 * h_numerator > 4 * h_denominator
    g = Fraction(g_numerator, g_denominator)
    h = Fraction(h_numerator, h_denominator)
    cumulant = (
        -2 * n - 8 * n * (n - 1) * g ** 2 + falling4 * h ** 2
        - 3 * n ** 2 * (n - 1) ** 2 * g ** 4
    )
    bound = (
        -2 * n - 8 * n * (n - 1) * Fraction(13, 100) ** 2
        + falling4 * Fraction(4, 125) ** 2
        - 3 * n ** 2 * (n - 1) ** 2 * Fraction(13, 100) ** 4
    )
    assert bound == Fraction(395456368, 390625)
    assert cumulant > bound > 0
    assert Fraction(1793) < cumulant < Fraction(1794)
    print(json.dumps({
        "status": "PASS",
        "graph": "complete graph K_64",
        "original_tanh_J": "1/64",
        "exact_weight_terms": len(weights),
        "proof_arithmetic": "integer and Fraction only",
        "g_exact_interval": ["0", "13/100"],
        "h_exact_lower_bound": "4/125",
        "overlap_kappa4_exact_lower_bound": str(bound),
        "overlap_kappa4_exact_interval": [1793, 1794],
        "display_only": {"g": float(g), "h": float(h), "overlap_kappa4": float(cumulant)},
        "scope": "Rejects pathwise zero-field posterior covariance domination; not an even-mode bound counterexample or a cubic-critical example."
    }, indent=2))


if __name__ == "__main__":
    main()
