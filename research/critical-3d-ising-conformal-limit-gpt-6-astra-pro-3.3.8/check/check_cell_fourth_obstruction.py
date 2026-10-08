"""Exact finite check for the direction of conditional cell Gaussianization."""

from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json


count = 0


def check(condition, label):
    global count
    count += 1
    if not condition:
        raise AssertionError(label)


state = [(a, s, b, (1 + F(1, 2) * a * s) * (1 + F(4, 5) * b * s))
         for a, s, b in product((-1, 1), repeat=3)]
partition = sum(weight for _, _, _, weight in state)
state = [(a, s, b, weight / partition) for a, s, b, weight in state]
check(sum(prob for _, _, _, prob in state) == 1, "spin-law normalization")
check(sum(a * s * prob for a, s, _, prob in state) == F(1, 2), "edge correlation")

records = []
for a, b in product((-1, 1), repeat=2):
    probability = sum(prob for aa, _, bb, prob in state if aa == a and bb == b)
    conditional = [(s, prob / probability) for aa, s, bb, prob in state
                   if aa == a and bb == b]
    mean = sum(s * prob for s, prob in conditional)
    variance = sum((s - mean) ** 2 * prob for s, prob in conditional)
    third = sum((s - mean) ** 3 * prob for s, prob in conditional)
    fourth_cumulant = sum((s - mean) ** 4 * prob for s, prob in conditional) - 3 * variance ** 2
    check(probability == F(1, 4) * (1 + F(2, 5) * a * b), "observed marginal")
    check(mean == (F(1, 2) * a + F(4, 5) * b) / (1 + F(2, 5) * a * b),
          "conditional source mean")
    check(variance == 1 - mean ** 2, "conditional residual variance")
    check(third == -2 * mean * variance, "conditional third cumulant")
    check(fourth_cumulant == -2 * variance * (1 - 3 * mean ** 2),
          "conditional fourth cumulant")
    records.append((a, b, probability, mean, variance))

check(sum(prob * a * mean * variance for a, _, prob, mean, variance in records)
      == -F(9, 392), "negative predictor-skewness coefficient")
check(sum(2 * prob * (1 - mean ** 4) for _, _, prob, mean, _ in records)
      == F(2529, 2744), "source-independent fourth difference")

results = []
for weight in (F(0), F(1), F(2), F(5), F(6), F(10)):
    original_second = sum(prob * (weight * a + s) ** 2 for a, s, _, prob in state)
    original_fourth = sum(prob * (weight * a + s) ** 4 for a, s, _, prob in state)
    gaussian_second = sum(prob * ((weight * a + mean) ** 2 + variance)
                          for a, _, prob, mean, variance in records)
    gaussian_fourth = sum(prob * ((weight * a + mean) ** 4
                                 + 6 * (weight * a + mean) ** 2 * variance
                                 + 3 * variance ** 2)
                          for a, _, prob, mean, variance in records)
    difference = gaussian_fourth - original_fourth
    check(original_second == gaussian_second, "exact unconditional covariance preservation")
    check(original_second == weight ** 2 + weight + 1, "same-law variance formula")
    check(difference == F(2529, 2744) - F(9, 49) * weight, "exact two-sided fourth change")
    if weight == 1:
        check(difference == F(2025, 2744) > 0, "positive fourth change")
    if weight == 6:
        check(difference == -F(495, 2744) < 0, "negative fourth change")
        check(original_second == 43 and original_fourth == 1957, "explicit source-six calibration")
    results.append({"source_weight": str(weight), "common_variance": str(original_second),
                    "original_fourth": str(original_fourth),
                    "hybrid_minus_original_fourth": str(difference),
                    "normalized_fourth_change": str(difference / original_second ** 2)})

result = {"status": "passed", "assertion_count": count, "arithmetic": "exact fractions",
          "scope": "unequal-coupling finite ferromagnet method obstruction; not the critical cubic state",
          "result": results}
Path(__file__).with_name("cell-fourth-obstruction-result.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
