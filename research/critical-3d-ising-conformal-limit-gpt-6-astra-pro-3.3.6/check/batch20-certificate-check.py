"""Exact finite-law calibration of the B20 certificate-boundary manuscript.

No random search, current truncation, numerical differentiation, or large graph
enumeration is used.  The dimer is summed over all four states; large product
models are evaluated using independence and exact multinomial moment counting.
The all-field inequality remains an analytic proof in the frozen manuscript.
"""

from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import comb
from pathlib import Path
import json


ROOT = Path(__file__).resolve().parent
MANUSCRIPT = ROOT.parent / "work" / "batch20-certificate-sharpness.md"
OUT = ROOT / "batch20-certificate-check.json"
checks = []


def verify(label, condition):
    if not condition:
        raise AssertionError(label)
    checks.append(label)


def exact(value):
    if isinstance(value, F):
        return str(value)
    if isinstance(value, dict):
        return {str(k): exact(v) for k, v in value.items()}
    if isinstance(value, (tuple, list)):
        return [exact(v) for v in value]
    return value


body = MANUSCRIPT.read_bytes()

# Four-state exact Ising laws, with weight proportional to 1+t*sigma1*sigma2.
dimer = []
for t in (F(0), F(1, 2)):
    rows = [(s1 + s2, 1 + t * s1 * s2) for s1, s2 in product((-1, 1), repeat=2)]
    partition = sum(w for x, w in rows)
    moments = {k: sum(w * F(x) ** k for x, w in rows) / partition for k in (1, 2, 3, 4)}
    c = moments[2]
    raw_k = (3 * c**2 - moments[4]) / 2
    verify(f"dimer t={t} zero-field partition", partition == 4)
    verify(f"dimer t={t} spin-flip moment", moments[1] == moments[3] == 0)
    verify(f"dimer t={t} variance", c == 2 + 2 * t)
    verify(f"dimer t={t} fourth moment", moments[4] == 8 + 8 * t)
    verify(f"dimer t={t} raw fourth deficit", raw_k == 2 + 8 * t + 6 * t**2)
    dimer.append({"tangent": t, "partition": partition, "moment": moments, "raw_deficit": raw_k})

verify("fixed-coupling dimer deficit", dimer[1]["raw_deficit"] == F(15, 2))
verify("replacing two independent spins adds 11/2", dimer[1]["raw_deficit"] - dimer[0]["raw_deficit"] == F(11, 2))

# One finite exact positive field: z=e^(2*a*h)=2, so tanh(a*h)=1/3.
t, z = F(1, 2), F(2)
q = (z - 1) / (z + 1)
tilted = []
for s1, s2 in product((-1, 1), repeat=2):
    tilted.append((s1 + s2, (1 + t * s1 * s2) * z ** ((s1 + s2 + 2) // 2)))
response = sum(x * w for x, w in tilted) / sum(w for x, w in tilted)
verify("dimer exact positive-field response formula", response == 2 * (1 + t) * q / (1 + t * q**2))
verify("dimer exact positive-field calibration", response == F(18, 19))

example = []
for n in (4, 10):
    N = 2 * n**4
    d = F(1, n)
    a2 = (1 - d) / N
    m = -(-N // (n - 1))
    ns = N - 2 * m
    epsilon = (1 - d) * m / N

    # Full original source moments from the independent-spin expansion.
    c0 = d + N * a2
    moment4_0 = d**2 + N * a2**2 + 6 * d * N * a2 + 6 * comb(N, 2) * a2**2
    k0 = (3 * c0**2 - moment4_0) / 2
    delta = d**2 + (1 - d)**2 / N

    # Exact upper bath fourth moment from independent singleton/dimer blocks.
    c_bath = ns * a2 + m * (3 * a2)
    moment4_bath = (
        ns * a2**2
        + m * (12 * a2**2)
        + 6 * comb(ns, 2) * a2**2
        + 6 * ns * m * a2 * (3 * a2)
        + 6 * comb(m, 2) * (3 * a2)**2
    )
    k_bath = (3 * c_bath**2 - moment4_bath) / 2
    k_bound = F(15, 4 * N)
    h0_square = F(2 * N, 5)

    verify(f"n={n} exact ceiling lower side", F(m) >= F(N, n - 1))
    verify(f"n={n} exact ceiling upper side", F(m) < F(N, n - 1) + 1)
    verify(f"n={n} available disjoint pair count", 0 <= 2 * m <= N)
    verify(f"n={n} all original source weights positive", 0 < d < 1 and a2 > 0)
    verify(f"n={n} original variance one", c0 == 1)
    verify(f"n={n} original raw deficit formula", k0 == delta)
    verify(f"n={n} variance excess formula", d + c_bath == 1 + epsilon)
    verify(f"n={n} rounding gives bath variance at least one", c_bath >= 1)
    verify(f"n={n} epsilon rounding range", d <= epsilon < d + F(1, N))
    verify(f"n={n} upper bath raw deficit exact formula", k_bath == a2**2 * (N + F(11, 2) * m))
    verify(f"n={n} upper bath raw deficit bound", k_bath <= k_bound)
    verify(f"n={n} low-field loss coefficient", k_bound * h0_square / 3 == F(1, 2))
    verify(f"n={n} low-field certificate constant", 2 * k_bound == F(15, 2 * N))
    verify(f"n={n} high-field certificate constant", 6 / h0_square == F(15, N))
    verify(f"n={n} relative certificate bound", F(15, N) / delta <= F(15, 2 * n**2))

    example.append({
        "n": n, "bath_spin_count": N, "pair_count": m,
        "d": d, "bath_weight_square": a2,
        "original_variance": c0, "original_fourth_moment": moment4_0,
        "original_deficit": delta, "variance_excess": epsilon,
        "upper_bath_variance": c_bath, "upper_bath_fourth_moment": moment4_bath,
        "upper_bath_raw_deficit": k_bath, "upper_bath_raw_deficit_bound": k_bound,
        "split_field_square": h0_square,
        "uniform_certificate_bound": F(15, N),
        "exact_relative_bound": F(15, N) / delta,
        "simpler_relative_bound": F(15, 2 * n**2),
    })

verify("n=10 printed pair count", example[1]["pair_count"] == 2223)
verify("n=10 printed epsilon", example[1]["variance_excess"] == F(20007, 200000))
verify("n=10 printed delta", example[1]["original_deficit"] == F(20081, 2000000))
verify("n=10 printed uniform certificate bound", example[1]["uniform_certificate_bound"] == F(3, 4000))

result = {
    "status": "PASS",
    "arithmetic": "exact Python Fraction, no floating-point theorem check",
    "manuscript_sha256": sha256(body).hexdigest(),
    "manuscript_byte_count": len(body),
    "checker_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
    "check_count": len(checks), "check": checks,
    "dimer": dimer,
    "positive_field_dimer": {"z": z, "tangent": t, "tanh_source_field": q, "response": response},
    "example": example,
    "scope": "Finite exact calibration. General rounding and all-field statements are proved analytically in the frozen manuscript; two examples are not a proof for all n.",
    "execution": "Deterministic exact computation; no random scan or large-system state enumeration.",
}
OUT.write_text(json.dumps(exact(result), indent=2) + "\n")
print(json.dumps({"status": result["status"], "check_count": len(checks), "result": str(OUT), "manuscript_sha256": sha256(body).hexdigest()}))
