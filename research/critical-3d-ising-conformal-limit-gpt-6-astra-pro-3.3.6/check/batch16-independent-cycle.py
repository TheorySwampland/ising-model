"""One exact check of the author-reported physical cycle counterexample.

Reviewer: root. This implementation does not import or run author code.
It computes derivatives from the closed finite-circle magnetization formula
and independently sums the actual two-point and squared two-point row.
The single parameter was reported by the author, so this is not a blind
search or an independent discovery of the counterexample.
"""
from fractions import Fraction as Q
from decimal import Decimal, localcontext
from pathlib import Path
import hashlib
import json

N = 256
T = Q(31, 32)
P = T ** N
KAPPA = (1 - P) / (1 + P)
CHI = (1 + T) / (1 - T)

# G(d) is the exact zero-field spin correlation, including G(0)=1.
g = [(T ** d + T ** (N - d)) / (1 + P) for d in range(N)]
row = sum(g)
overlap_row = sum(x * x for x in g)
assert row == CHI * KAPPA
assert overlap_row == ((1 + T * T) / (1 - T * T) * KAPPA
                       + Q(N, 2) * (1 - KAPPA * KAPPA))
C = N * row
# m_N(h) = sinh(h)/sqrt(sinh(h)^2+CHI^-2) times
# (1-r(h)^N)/(1+r(h)^N), with (log r)''(0)=-2 CHI.
kappa4 = (N * (CHI - 3 * CHI ** 3) * KAPPA
          + 3 * N * N * CHI * CHI * (1 - KAPPA * KAPPA))
deficit = -kappa4 / 2
moment4 = 3 * C * C + kappa4
D0 = N * row ** 3
E = N * row ** 4 / overlap_row
remainder = 2 * deficit - E - D0
assert C > 0 and deficit > 0 and moment4 > 0
assert remainder < 0
assert E < 2 * deficit
assert E + D0 < 3 * deficit
assert E + D0 > Q(20007, 10000) * deficit
assert E + D0 < Q(20008, 10000) * deficit

def dec(x):
    with localcontext() as ctx:
        ctx.prec = 55
        return str(Decimal(x.numerator) / Decimal(x.denominator))

def exact(x):
    return {"numerator": str(x.numerator), "denominator": str(x.denominator),
            "decimal": dec(x)}

script = Path(__file__)
out = {
    "unit": "Ising 3.3.6", "batch": 16, "reviewer": "root",
    "status": "PASS",
    "method": "One prescribed actual finite cycle; closed analytic magnetization derivatives and a separately summed correlation row. No author code was imported or rerun, no parameter scan or old checker replay.",
    "disclosure": "The author supplied the candidate N=256 and t=31/32 before its manuscript freeze. Root did not contribute to its derivation. These algebraic reviewer calculations precede complete manuscript review and do not alone certify the full theorem.",
    "script_sha256": hashlib.sha256(script.read_bytes()).hexdigest(),
    "N": N, "t": exact(T),
    "source": "w_i=1 at every vertex; all vertices observed",
    "probability_law": "Finite free zero-field ferromagnetic Ising law on the cycle, coupling J=atanh(t); this is not the fixed critical cubic-lattice field of the original problem.",
    "C": exact(C), "fourth_moment": exact(moment4),
    "minus_half_fourth_cumulant": exact(deficit),
    "single_site_retained_term_D0": exact(D0),
    "full_overlap_linear_projection_E": exact(E),
    "remainder_2K_minus_E_minus_D0": exact(remainder),
    "ratio_E_plus_D0_over_K": exact((E + D0) / deficit),
    "certified_rational_interval": ["20007/10000", "20008/10000"],
    "scope": "Numerical decimals are display only; every asserted sign and interval was checked using exact rational arithmetic."
}
target = script.with_suffix(".json")
assert not target.exists(), "Do not silently overwrite the one-run review record."
target.write_text(json.dumps(out, indent=2) + "\n")
print(json.dumps({"status": out["status"], "N": N, "t": str(T),
                  "ratio": dec((E + D0) / deficit),
                  "remainder": dec(remainder),
                  "exact_rational_interval": out["certified_rational_interval"],
                  "script_sha256": out["script_sha256"]}, indent=2))
