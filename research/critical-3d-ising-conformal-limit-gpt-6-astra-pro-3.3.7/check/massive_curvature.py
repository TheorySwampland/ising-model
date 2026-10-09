"""One exact calibration for MC7, MC9, MC27 and MC33--MC34.

The analytic proof supplies the lattice bounds and all limit exchanges.
This file deliberately contains no finite-volume sampling or beta_c estimate.
Only Python standard-library exact rational arithmetic is used.
"""
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import datetime
import hashlib
import json
import platform

counts = {
    "radial_moment_vs_closed_form_coefficients": 0,
    "radial_moment_vs_stieltjes_coefficients": 0,
    "partial_fraction_polynomial_coefficients": 0,
    "partial_fraction_integrals": 0,
    "coincident_pole_integral": 0,
    "continuum_normalizations": 0,
}


def equal(category, left, right):
    if left != right:
        raise AssertionError((category, str(left), str(right)))
    counts[category] += 1


coefficients = []
for n in range(1, 21):
    # Taylor of (1 - sinc(u r)) followed by its Gamma radial integral.
    radial = F((-1) ** (n + 1) * factorial(2 * n - 1),
               factorial(2 * n + 1) * 3 ** (2 * n))
    # Independently expand (1/2) log(1 + s/9) + 3/sqrt(s) atan(sqrt(s)/3) - 1.
    closed = (F((-1) ** (n + 1), 2 * n * 9 ** n)
              + F((-1) ** n, (2 * n + 1) * 9 ** n))
    # Integrate t^{-n} against (1 - 3/sqrt(t))/(2t), t from 9 to infinity.
    first_tail = F(1, n * 9 ** n)
    second_tail = F(1, 9 ** n) / (F(n) + F(1, 2))
    spectral = F((-1) ** (n + 1), 2) * (first_tail - second_tail)
    equal("radial_moment_vs_closed_form_coefficients", radial, closed)
    equal("radial_moment_vs_stieltjes_coefficients", radial, spectral)
    if n <= 5:
        coefficients.append({"power": n, "coefficient": str(radial)})

partial_fraction_cases = []
for b in [F(1, 3), F(1, 2), F(2, 3), F(3, 2),
          F(2), F(3), F(4), F(5), F(7)]:
    b2 = b * b
    aa = (1 - 2 * b2) / (b2 - 1) ** 2
    bb = 1 / (b2 - 1)
    cc = b2 ** 2 / (b2 - 1) ** 2
    # Numerator of A/(x+1) + B/(x+1)^2 + C/(x+b^2).
    equal("partial_fraction_polynomial_coefficients", aa + cc, F(1))
    equal("partial_fraction_polynomial_coefficients",
          aa * (1 + b2) + bb + 2 * cc, F(0))
    equal("partial_fraction_polynomial_coefficients",
          aa * b2 + bb * b2 + cc, F(0))
    # Integrating each pole gives pi times A/2 + B/4 + C/(2b).
    integrated = aa / 2 + bb / 4 + cc / (2 * b)
    expected = (2 * b + 1) / (4 * (b + 1) ** 2)
    equal("partial_fraction_integrals", integrated, expected)
    partial_fraction_cases.append({"b": str(b), "integral_over_pi": str(integrated)})

# At b=1 the rational decomposition has coincident poles.  The beta integral
# supplies its exact value independently of taking that decomposition's limit.
a, nn = 2, 3
beta_integral_over_pi = F(
    factorial(2 * a) * factorial(2 * (nn - a - 1)),
    2 * 4 ** (nn - 1) * factorial(a) * factorial(nn - a - 1) * factorial(nn - 1))
equal("coincident_pole_integral",
      beta_integral_over_pi, F(3, 16))

# Compare rational coefficients after factoring the stated powers of pi,
# beta and g. These record the new cubic angular and double-resolvent factors.
equal("continuum_normalizations", F(4, 3) * F(1, 4) ** 3, F(1, 48))
equal("continuum_normalizations", F(1, 48) * 4, F(1, 12))
equal("continuum_normalizations", F(1, 2) * F(1, 4), F(1, 8))
equal("continuum_normalizations", F(1, 12) * F(1, 8), F(1, 96))

script = Path(__file__).resolve()
raw = script.read_bytes()
report = {
    "unit": "Ising 3.3.7",
    "batch": "008",
    "branch": "massive_curvature008",
    "status": "PASS",
    "arithmetic": "fractions.Fraction; exact",
    "executed_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "python": platform.python_version(),
    "script_sha256": hashlib.sha256(raw).hexdigest(),
    "script_bytes": len(raw),
    "execution_policy": "one new author execution; no old checker rerun",
    "counts": counts,
    "total_equalities": sum(counts.values()),
    "first_five_F_coefficients": coefficients,
    "partial_fraction_cases": partial_fraction_cases,
    "scope": [
        "20 radial Gamma moment coefficients compared with independent log/atan expansions",
        "20 radial Gamma moment coefficients compared with explicit spectral-density integrals",
        "nine distinct rational b values: polynomial partial fractions and integrated coefficients",
        "one coincident-pole beta integral",
        "four continuum prefactors after factoring powers of pi, beta and g",
    ],
    "not_checked_by_computation": [
        "uniform lattice Green error",
        "finite-volume derivative limits",
        "thermodynamic or mass-to-zero estimates",
        "existence of any positive-parameter interacting infinite-volume state",
        "any original Ising non-Gaussian or conformal scaling-limit claim",
    ],
}
out = script.with_suffix(".json")
if out.exists():
    raise RuntimeError("Stored output already exists; this checker is intended to run once.")
out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"status": "PASS", "total_equalities": report["total_equalities"],
                  "counts": counts, "output": str(out),
                  "executed_at_utc": report["executed_at_utc"]}, ensure_ascii=False))

