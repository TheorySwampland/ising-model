"""Exact supplementary checks for radial-curvature.md; no numerical scan.

The bivariate Wick moments below are evaluated from cross-pair counts,
independently of the marked-leg formula used for comparison.  This checks
finite polynomial coefficients, not any thermodynamic or path limit.
"""

from datetime import datetime, timezone
from fractions import Fraction as F
from hashlib import sha256
from math import comb, factorial
from pathlib import Path
import json


COUNTS = {}


def same(label, lhs, rhs):
    assert lhs == rhs, (label, lhs, rhs)
    COUNTS[label] = COUNTS.get(label, 0) + 1


def dfact(n):
    if n <= 0:
        return 1
    ans = 1
    for k in range(n, 0, -2):
        ans *= k
    return ans


def hermite(n):
    return {
        n - 2 * j: F((-1) ** j * factorial(n),
                     2 ** j * factorial(j) * factorial(n - 2 * j))
        for j in range(n // 2 + 1)
    }


def moment(a, b, rho):
    ans = F(0)
    for k in range(min(a, b) + 1):
        if (a - k) % 2 or (b - k) % 2:
            continue
        ans += (comb(a, k) * comb(b, k) * factorial(k)
                * dfact(a - k - 1) * dfact(b - k - 1) * rho ** k)
    return ans


def marked_expectation(m, n, mark, rho):
    ans = F(0)
    for a, ca in hermite(m).items():
        for b, cb in hermite(n).items():
            if mark == "xx":
                marked = moment(a + 2, b, rho) - moment(a, b, rho)
            elif mark == "yy":
                marked = moment(a, b + 2, rho) - moment(a, b, rho)
            else:
                marked = moment(a + 1, b + 1, rho) - rho * moment(a, b, rho)
            ans += ca * cb * marked
    return ans


def marked_formula(m, n, mark, rho):
    if mark == "xx":
        ax, ay, cross = F(1), rho ** 2, 2 * rho
    elif mark == "yy":
        ax, ay, cross = rho ** 2, F(1), 2 * rho
    else:
        ax, ay, cross = rho, rho, 1 + rho ** 2
    ans = F(0)
    if m == n + 2:
        ans += ax * factorial(m) * rho ** n
    if n == m + 2:
        ans += ay * factorial(n) * rho ** m
    if m == n:
        ans += cross * m * factorial(m) * rho ** (m - 1)
    return ans


def coeff(k):
    assert k % 2 == 0 and k >= 4
    n = k // 2
    return F((-1) ** (n - 1) * 2 ** (n - 1) * factorial(n - 1), factorial(k))


def matmul(a, b):
    return [[sum((a[i][k] * b[k][j] for k in range(len(b))), F(0))
             for j in range(len(b[0]))] for i in range(len(a))]


def minus_diag(a, eta):
    return [[a[i][j] - (eta[i] if i == j else 0)
             for j in range(len(a))] for i in range(len(a))]


def run():
    for rho in (F(-1, 4), F(0), F(1, 3), F(2, 5)):
        for m in (4, 6, 8, 10, 12):
            for n in (4, 6, 8, 10, 12):
                for mark in ("xx", "xy", "yy"):
                    same("marked_bivariate_pairings",
                         marked_expectation(m, n, mark, rho),
                         marked_formula(m, n, mark, rho))

    for n in range(2, 21):
        k = 2 * n
        same("adjacent_log_hermite_coefficients", coeff(k + 2),
             -F(k, (k + 2) * (k + 1)) * coeff(k))

    # Independently multiply the arcsine series by the inverse-square-root
    # binomial series and compare each coefficient to the Wick series for B.
    for n in range(1, 21):
        degree = n - 1
        direct = sum((F(comb(2 * j, j), 4 ** j * (2 * j + 1))
                      * F(comb(2 * (degree - j), degree - j), 4 ** (degree - j))
                      for j in range(degree + 1)), F(0))
        if n == 1:
            direct -= 1
            wick = F(0)
        else:
            wick = 2 * n * factorial(2 * n) * coeff(2 * n) ** 2
        same("arcsine_kernel_series", direct, wick)

    # Half-normal log moments: E[Z^(2k) log|Z|] and its square follow by
    # differentiating A(a+2k)=A(a) product_j(a+2j+1).  The constants m and v
    # cancel.  Two distinct values of each check the displayed polynomial.
    for mean_log in (F(0), F(7, 3)):
        for var_log in (F(0), F(11, 5)):
            def lm(k, power):
                s1 = sum((F(1, 2 * j + 1) for j in range(k)), F(0))
                s2 = sum((F(1, (2 * j + 1) ** 2) for j in range(k)), F(0))
                base = dfact(2 * k - 1)
                if power == 1:
                    return base * (mean_log + s1)
                return base * ((mean_log + s1) ** 2 + var_log - s2)
            c = mean_log - F(1, 2)
            value = (lm(1, 2) - lm(0, 2)
                     - lm(2, 1) + lm(1, 1)
                     - 2 * c * (lm(1, 1) - lm(0, 1))
                     + F(1, 4) * (dfact(5) - dfact(3))
                     + c * (dfact(3) - dfact(1)))
            same("coincident_site_log_cancellation", value, F(0))

    # B is treated as an independent scalar here: this is exact matrix
    # algebra, with no transcendental value or approximation substituted.
    for rho in (F(1, 3), F(2, 5)):
        b = F(7, 11)
        g = [[F(1), rho], [rho, F(1)]]
        m = [[-2 * rho * b, 2 * b], [2 * b, -2 * rho * b]]
        raw = matmul(matmul(g, m), g)
        same("two_site_raw_covariance_diagonal", raw[0][0], 2 * rho * b * (1 - rho ** 2))
        same("two_site_raw_covariance_offdiagonal", raw[0][1], 2 * b * (1 - rho ** 2))
        eta = 2 * rho * b * (1 - rho ** 2) / (1 + rho ** 2)
        tuned = matmul(matmul(g, minus_diag(m, [eta, eta])), g)
        same("two_site_matched_variance", tuned[0][0], F(0))
        same("two_site_surviving_covariance", tuned[0][1],
             2 * b * (1 - rho ** 2) ** 2 / (1 + rho ** 2))

    script = Path(__file__)
    result = {
        "status": "PASS",
        "unit": "Ising 3.3.7",
        "batch": "007",
        "script": script.name,
        "script_sha256": sha256(script.read_bytes()).hexdigest(),
        "run_utc": datetime.now(timezone.utc).isoformat(),
        "arithmetic": "Python standard-library Fraction; exact integers and rational numbers only",
        "checks": COUNTS,
        "total_equalities": sum(COUNTS.values()),
        "scope": "Finite Hermite-pair multiplicities, logarithmic coefficient recurrence, arcsine power-series coefficients, coincident-site cancellation, and two-site covariance-tuning matrix algebra.",
        "not_checked": "No numerical beta_c, no thermodynamic estimate, no positive-time critical interpolation, no original-Ising deficit gap, no continuum limit. Analytic proofs carry those stated scopes.",
        "run_policy": "One author execution of this new checker; no old checker executed."
    }
    script.with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    run()
