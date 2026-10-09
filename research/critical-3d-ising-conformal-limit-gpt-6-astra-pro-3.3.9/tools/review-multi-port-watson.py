"""Independent exact review of the frozen batch-11 Watson certificate.

The author program is read only for its byte identity; it is neither imported
nor executed.  Returning walks are reconstructed by adding one coordinate axis:
C_d(m) = sum_k binom(2m,2k) binom(2k,k) C_{d-1}(m-k).
This is a different counting recurrence from the author's binomial-sum formula.
Run once with: uv run python tools/review-multi-port-watson.py
The infinite analytic tail and the FSS normalization are reviewed in prose.
"""

from fractions import Fraction
from hashlib import sha256, sha1
from math import comb
from pathlib import Path
import json


ROOT = Path(__file__).resolve().parents[1]
FROZEN = {
    "work/multi-port-budget.md": (
        33114, "a1e51ad40c4f5eb395ae550f9336ddf2685a62d9194877bca6431d6835461779"
    ),
    "msg/multi-port-budget.md": (
        11111, "32004cdcfe4600b10a17c390e4f42bb15f3ed5d8435361252582a2dcda7603f4"
    ),
    "tools/multi-port-watson.py": (
        4335, "090e1385971942ab2bfe35c4dba96911e1463a866b3ec0a8b1fae7b80f04f90f"
    ),
    "output/multi-port-watson.json": (
        53312, "0cee51b730865a28ab08ed6e46b8f7bdd2e00a69b4c128efc959248854d0dc99"
    ),
}


def require(condition, description):
    if not condition:
        raise ValueError(description)


def identity(data):
    return {
        "bytes": len(data),
        "LF": data.count(b"\n"),
        "sha256": sha256(data).hexdigest(),
        "git_blob": sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest(),
    }


def rational(value):
    value = Fraction(value)
    return {"numerator": str(value.numerator), "denominator": str(value.denominator)}


identities = {}
for name, (length, digest) in FROZEN.items():
    data = (ROOT / name).read_bytes()
    require(len(data) == length and sha256(data).hexdigest() == digest, name + " freeze")
    identities[name] = identity(data)

record = json.loads((ROOT / "output/multi-port-watson.json").read_text())
M = 100
previous = [1] + [0] * M
for dimension in range(1, 4):
    current = []
    for m in range(M + 1):
        current.append(sum(
            comb(2 * m, 2 * k) * comb(2 * k, k) * previous[m - k]
            for k in range(m + 1)
        ))
    previous = current
counts = previous
require(counts[:4] == [1, 6, 90, 1860], "first four return counts")

require(type(record.get("M")) is int and record["M"] == M, "M")
require(type(record.get("terms")) is list and len(record["terms"]) == M + 1, "terms")
probabilities = []
for m, (count, row) in enumerate(zip(counts, record["terms"])):
    require(set(row) == {
        "half_time_n", "closed_walk_count", "step_sequence_count", "return_probability"
    }, "term schema " + str(m))
    require(type(row["half_time_n"]) is int and row["half_time_n"] == m, "term index")
    require(row["closed_walk_count"] == str(count), "independent count " + str(m))
    total = 6 ** (2 * m)
    require(row["step_sequence_count"] == str(total), "sequence count " + str(m))
    probability = Fraction(count, total)
    probabilities.append(probability)
    require(row["return_probability"] == rational(probability), "reduced probability " + str(m))

head = sum(probabilities, Fraction(0))
head_upper = Fraction(147, 100)
gaussian_tail = Fraction(12, 209)
ratio = Fraction(36, 47)
exponential_tail = Fraction(94, 11) * ratio ** 101
exponential_upper = Fraction(1, 10**9)
watson_upper = head + gaussian_tail + exponential_tail
coarse_upper = head_upper + gaussian_tail + exponential_upper
target = Fraction(153, 100)
beta_upper = Fraction(51, 200)
transmission = Fraction(2499, 10000)
atanh_lower = transmission + transmission ** 3 / 3
row_upper = 1 + 5 * transmission / (1 - 4 * transmission)
expected_rationals = {
    "partial_sum": head,
    "partial_sum_upper": head_upper,
    "partial_sum_margin": head_upper - head,
    "gaussian_tail_upper": gaussian_tail,
    "exponential_tail_upper": exponential_tail,
    "exponential_tail_display_upper": exponential_upper,
    "watson_rational_upper": watson_upper,
    "coarse_rational_upper": coarse_upper,
    "watson_target": target,
    "coarse_target_margin": target - coarse_upper,
    "IR_beta_upper": beta_upper,
    "transmission_upper": transmission,
    "atanh_lower_two_terms": atanh_lower,
    "atanh_beta_margin": atanh_lower - beta_upper,
    "max_degree_five_row_sum_upper": row_upper,
}
for name, value in expected_rationals.items():
    require(record.get(name) == rational(value), "rational metadata " + name)

expected_text = {
    "kind": "fixed_exact_return_sum_with_analytic_tail",
    "return_count_formula": "binom(2n,n) * sum_{k=0}^n binom(n,k)^2 binom(2k,k)",
    "return_denominator": "6^(2n)",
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
require(set(record) == set(expected_rationals) | set(expected_text) | {"M", "terms"}, "root schema")
for name, value in expected_text.items():
    require(record.get(name) == value, "text metadata " + name)

inequalities = {
    "partial_sum_lt_147_over_100": head < head_upper,
    "exponential_tail_lt_1e_minus_9": exponential_tail < exponential_upper,
    "exact_watson_lt_coarse_lt_153_over_100": watson_upper < coarse_upper < target,
    "watson_target_over_six_eq_51_over_200": target / 6 == beta_upper,
    "51_over_200_lt_two_term_atanh_lower": beta_upper < atanh_lower,
    "transmission_lt_one_quarter": transmission < Fraction(1, 4),
    "row_upper_eq_12499_over_4_lt_3125": row_upper == Fraction(12499, 4) < 3125,
}
for name, holds in inequalities.items():
    require(holds, name)

checker_name = "tools/review-multi-port-watson.py"
output = {
    "kind": "independent_exact_axis_addition_review",
    "frozen_inputs": identities,
    "checker": {"path": checker_name, **identity((ROOT / checker_name).read_bytes())},
    "recurrence": "C_d(m)=sum_{k=0}^m binom(2m,2k)binom(2k,k)C_{d-1}(m-k)",
    "initial_condition": "C_0(0)=1; C_0(m)=0 for 1<=m<=100",
    "dimension_passes": 3,
    "half_times_checked": [0, M],
    "integer_return_counts_checked": len(counts),
    "sequence_counts_and_reduced_probabilities_checked": len(probabilities),
    "rational_metadata_fields_checked": len(expected_rationals),
    "complete_json_schema_and_text_metadata_checked": True,
    "all_independent_counts_sha256": sha256(("\n".join(map(str, counts)) + "\n").encode()).hexdigest(),
    "first_four_counts": list(map(str, counts[:4])),
    "last_count": str(counts[-1]),
    "verified_rational_metadata": {name: rational(value) for name, value in expected_rationals.items()},
    "exact_checks": inequalities,
    "analytic_review_separate": (
        "This computation checks the finite integer and rational data only. "
        "The Fourier identity, analytic infinite tail, original FSS normalization, "
        "mixed-field SAW recursion and lattice arguments are proved/reviewed in prose."
    ),
    "execution_scope": (
        "One new deterministic exact verification. No author program or old checker "
        "is imported or executed; no quadrature, sampling, floating-point sign test "
        "or simulation is used. Author-program bytes are read only for freeze identity."
    ),
    "status": "PASS",
}
destination = ROOT / "output/review-multi-port-watson.json"
destination.write_text(json.dumps(output, indent=2) + "\n")
print(json.dumps({
    "output": str(destination),
    "integer_return_counts_checked": len(counts),
    "rational_metadata_fields_checked": len(expected_rationals),
    "exact_checks": inequalities,
    "status": "PASS",
}))
