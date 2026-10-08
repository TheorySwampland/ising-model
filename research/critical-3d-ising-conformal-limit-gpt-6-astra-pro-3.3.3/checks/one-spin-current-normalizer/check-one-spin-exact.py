"""One exact two-state/current-generating-function calibration; no scan."""
from fractions import Fraction
import json
from pathlib import Path

base = Path(__file__).resolve().parent
if (base / "frozen.json").exists():
    raise SystemExit("Frozen directory: run a copy elsewhere for rechecking.")

a = Fraction(1, 2)
b = Fraction(1, 3)
spin_weights_plus = {1: 6, -1: 1}
spin_weights_minus = {1: 3, -1: 2}


def spin_mean(weights):
    return Fraction(sum(s * w for s, w in weights.items()), sum(weights.values()))


def enc(value):
    return {"numerator": value.numerator, "denominator": value.denominator,
            "fraction": str(value)}


m_plus = spin_mean(spin_weights_plus)
m_minus = spin_mean(spin_weights_minus)
partition_ratio = Fraction(sum(spin_weights_minus.values()),
                           sum(spin_weights_plus.values()))
sinh_h_cosh_h = a / (1 - a * a)
sinh_g_cosh_g = b / (1 - b * b)
z_tilde_squared = (1 + a * b) ** 2 / ((1 - a * a) * (1 - b * b))
ff_minus_numerator = sinh_h_cosh_h - sinh_g_cosh_g
c11_minus = ff_minus_numerator / z_tilde_squared
corrected_minus = ff_minus_numerator / (partition_ratio * z_tilde_squared)
c12_rhs = 2 * sinh_h_cosh_h / z_tilde_squared
c12_lhs = m_plus + m_minus
c13_sum = 2 * (a + b) / (1 + a * b)
c13_claimed_value = 2 * a

assert m_plus == Fraction(5, 7) and m_minus == Fraction(1, 5)
assert partition_ratio == Fraction(5, 7)
assert z_tilde_squared == Fraction(49, 24)
assert ff_minus_numerator == Fraction(7, 24)
assert c11_minus == Fraction(1, 7) != m_minus
assert corrected_minus == m_minus
assert c12_rhs == Fraction(32, 49) != c12_lhs == Fraction(32, 35)
assert c13_sum == Fraction(10, 7) != c13_claimed_value == 1
assert c12_lhs <= c13_claimed_value

output = {
    "scope": "one physical spin, two parallel ghost edges; h=log(3)/2, g=log(2)/2",
    "method": "exact Fraction arithmetic; two-state spin sums and full even/odd current sums",
    "spin_weights": {"plus": spin_weights_plus, "minus": spin_weights_minus},
    "parameters": {"tanh_h": enc(a), "tanh_g": enc(b)},
    "values": {name: enc(value) for name, value in {
        "spin_mean_plus": m_plus,
        "spin_mean_minus": m_minus,
        "Z_minus_over_Z_tilde": partition_ratio,
        "Z_tilde_squared": z_tilde_squared,
        "sinh_h_cosh_h": sinh_h_cosh_h,
        "sinh_g_cosh_g": sinh_g_cosh_g,
        "FF_minus_source_numerator": ff_minus_numerator,
        "printed_C11_minus": c11_minus,
        "correctly_normalized_minus": corrected_minus,
        "actual_C12_lhs": c12_lhs,
        "printed_C12_rhs": c12_rhs,
        "printed_C13_unrestricted_sum": c13_sum,
        "C13_claimed_final_value": c13_claimed_value,
    }.items()},
    "checks": {
        "C11_as_printed_fails": c11_minus != m_minus,
        "correct_normalizer_matches_actual_spin": corrected_minus == m_minus,
        "C12_as_printed_fails": c12_lhs != c12_rhs,
        "C13_final_equality_as_printed_fails": c13_sum != c13_claimed_value,
        "actual_DSS_inequality_holds": c12_lhs <= c13_claimed_value,
    },
}
text = json.dumps(output, ensure_ascii=False, indent=2) + "\n"
(base / "exact-output.json").write_text(text, encoding="utf-8")
print(text, end="")
