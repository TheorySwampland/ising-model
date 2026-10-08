"""Exact finite calibration for PT4, PT20, PT26 and PT31.

Run with uv run --offline python <this file>.  No critical simulation,
quadrature or empirical validation of an infinite-volume theorem is used.
"""
from fractions import Fraction as F
from itertools import product
from math import factorial
from pathlib import Path
import json


def gaussian_moment(k):
    if k % 2:
        return F(0)
    return F(factorial(k), 2 ** (k // 2) * factorial(k // 2))


def multiply(a, b, degree):
    out = [F(0)] * (degree + 1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            if i + j <= degree:
                out[i + j] += ai * bj
    return out


def inverse(a, degree):
    assert a[0] != 0
    out = [1 / a[0]]
    for k in range(1, degree + 1):
        out.append(-sum(a[j] * out[k-j]
                        for j in range(1, min(k, len(a)-1) + 1)) / a[0])
    return out


def shifted_even_moment(k, s):
    # E(Z + sqrt(s) sigma)^k, with sigma unbiased and k even.
    return sum(F(factorial(k), factorial(j)*factorial(k-j))
               * s ** (j // 2) * gaussian_moment(k-j)
               for j in range(0, k + 1, 2))


def inverse_two(a, b, c):
    det = a*c-b*b
    assert det > 0
    return ((c/det, -b/det), (-b/det, a/det))


def quadratic(vector, matrix):
    return sum(vector[i]*matrix[i][j]*vector[j]
               for i in range(2) for j in range(2))


def two_spin_covariance(rho, target):
    # The actual two-spin ferromagnetic law:
    # P(sigma) = (1 + rho sigma1 sigma2)/4, rho=tanh(J).
    spins = list(product((-1, 1), repeat=2))
    weights = [F(1, 4)*(1+rho*u*v) for u, v in spins]
    assert sum(weights) == 1
    values = [target[0]*u + target[1]*v for u, v in spins]
    d = [sum(p*x*spin[i] for p, x, spin in zip(weights, values, spins))
         for i in range(2)]
    variance = sum(p*x*x for p, x in zip(weights, values))
    return d, variance


def main():
    degree = 11
    sinh = [F(1, factorial(k)) if k % 2 else F(0)
            for k in range(degree+1)]
    cosh = [F(1, factorial(k)) if k % 2 == 0 else F(0)
            for k in range(degree+1)]
    tanh = multiply(sinh, inverse(cosh, degree), degree)
    assert tanh[1] == 1 and tanh[3] == -F(1, 3)
    assert tanh[5] == F(2, 15)
    # Derive the cancellation P3 from n1, n3, ell2 in powers
    # of z=sqrt(s)y; the two extra linear terms cancel exactly.
    cubic_extra_linear = -F(3, 6) + F(1, 2)
    cubic_coefficient = F(1, 6) - F(1, 2)
    assert cubic_extra_linear == 0 and cubic_coefficient == -F(1, 3)
    tail_constant = tanh[5]**2 * gaussian_moment(10)
    assert tail_constant == F(84, 5)

    hermite_rows = []
    rising_half = rising_three_halves = F(1)
    for r in range(11):
        if r:
            rising_half *= F(2*r-1, 2)
            rising_three_halves *= F(2*r+1, 2)
        # Factor out T^r (and Q for the numerator) in one spin.
        ell_exact = F(1, factorial(2*r))
        numerator_exact = F(1, factorial(2*r+1))
        ell_bound = rising_half / factorial(r)
        numerator_bound = rising_three_halves / factorial(r)
        assert ell_exact <= ell_bound and numerator_exact <= numerator_bound
        hermite_rows.append({
            "r": r, "ell_exact_coefficient": str(ell_exact),
            "ell_bound_coefficient": str(ell_bound),
            "n_exact_coefficient": str(numerator_exact),
            "n_bound_coefficient": str(numerator_bound),
        })

    cubic_rows = []
    for s in [F(1, 10000), F(1, 100), F(1, 10), F(1, 2), F(1), F(4)]:
        moment2 = shifted_even_moment(2, s)
        moment4 = shifted_even_moment(4, s)
        moment6 = shifted_even_moment(6, s)
        schur = moment6 - moment4**2/moment2
        assert schur >= 6
        # Residual correlation squared after the COMPLETE linear Y space.
        residual_square = 4*s**3/(1+s)**2
        exact_gain = residual_square / schur
        noise_bound = residual_square / 6
        assert 0 <= exact_gain <= noise_bound
        cubic_rows.append({
            "s": str(s), "cubic_schur": str(schur),
            "cubic_gain": str(exact_gain),
            "top_noise_bound": str(noise_bound),
        })

    order_rows = []
    for rho, target, s1, s2 in product(
        [F(0), F(1, 5), F(1, 2), F(4, 5)],
        [(F(1), F(1)), (F(1), F(-2))],
        [F(1, 100), F(1, 10), F(1)],
        [F(1, 50), F(1, 5), F(2)],
    ):
        d, variance = two_spin_covariance(rho, target)
        pi1, pi2 = s1/(1+s1), s2/(1+s2)
        q_erasure = (pi1*(1-pi2)*d[0]**2
                     + pi2*(1-pi1)*d[1]**2 + pi1*pi2*variance)
        gaussian_inverse = inverse_two(1+1/s1, rho, 1+1/s2)
        q_gaussian = quadratic(d, gaussian_inverse)
        assert 0 <= q_gaussian <= q_erasure <= variance
        if rho == 0:
            assert q_erasure == q_gaussian
        order_rows.append({
            "rho": str(rho), "target": [str(z) for z in target],
            "s": [str(s1), str(s2)], "variance": str(variance),
            "linear_erasure": str(q_erasure),
            "linear_gaussian": str(q_gaussian),
            "difference": str(q_erasure-q_gaussian),
        })
    result = {
        "status": "pass",
        "arithmetic": "exact fractions throughout",
        "proof_scope": "finite calibration only; no critical simulation or quadrature",
        "tanh_coefficients_to_degree_11": [str(z) for z in tanh],
        "one_spin_tail_constant": str(tail_constant),
        "one_spin_hermite_coefficient_cases": len(hermite_rows),
        "one_spin_cubic_schur_cases": len(cubic_rows),
        "two_spin_linear_order_cases": len(order_rows),
        "hermite": hermite_rows,
        "cubic_schur": cubic_rows,
        "linear_order": order_rows,
    }
    destination = Path(__file__).with_suffix(".json")
    destination.write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps({k: result[k] for k in [
        "status", "arithmetic", "one_spin_tail_constant",
        "one_spin_hermite_coefficient_cases", "one_spin_cubic_schur_cases",
        "two_spin_linear_order_cases",
    ]}))


if __name__ == "__main__":
    main()
