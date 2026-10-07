#!/usr/bin/env python3
"""Exact finite-spin / analytic Gaussian check of WT1-WT20.

Run with uv run --no-project python check/weak_noise_transfer.py.
All Gaussian moments are integrated as polynomials in the independent
microscopic noises. No Monte Carlo and no cutoff in a current expansion.
This checks finite algebra; it does not test a critical scaling limit.
"""
from fractions import Fraction as F
from itertools import product
from math import prod
from pathlib import Path
import hashlib
import json


def inverse(a):
    n = len(a)
    m = [list(row) + [F(int(i == j)) for j in range(n)]
         for i, row in enumerate(a)]
    for i in range(n):
        p = next(j for j in range(i, n) if m[j][i])
        m[i], m[p] = m[p], m[i]
        q = m[i][i]
        m[i] = [x / q for x in m[i]]
        for j in range(n):
            if j != i:
                q = m[j][i]
                m[j] = [x - q * y for x, y in zip(m[j], m[i])]
    return [row[n:] for row in m]


def mv(a, x):
    return [sum(ai * xi for ai, xi in zip(row, x)) for row in a]


def padd(p, q, factor=F(1)):
    r = dict(p)
    for k, v in q.items():
        r[k] = r.get(k, F(0)) + factor * v
        if not r[k]:
            del r[k]
    return r


def pscale(p, a):
    return {k: v * a for k, v in p.items() if v * a}


def pmul(p, q):
    r = {}
    for kp, vp in p.items():
        for kq, vq in q.items():
            k = tuple(x + y for x, y in zip(kp, kq))
            r[k] = r.get(k, F(0)) + vp * vq
    return {k: v for k, v in r.items() if v}


def gaussian_expect(p, variances):
    answer = F(0)
    for exponent, coefficient in p.items():
        if any(e % 2 for e in exponent):
            continue
        factor = coefficient
        for e, variance in zip(exponent, variances):
            factor *= prod(range(1, e, 2)) * variance ** (e // 2)
        answer += factor
    return answer


def run_case(name, sites, edges, observed):
    states = list(product((-1, 1), repeat=sites))
    weights = [prod(F(1) + t * spin[i] * spin[j] for i, j, t in edges)
               for spin in states]
    norm = sum(weights)
    weights = [w / norm for w in weights]
    expectation = lambda f: sum(w * f(s) for s, w in zip(states, weights))
    nobs = len(observed)
    scale = F(2)
    b = F(1, 7)
    rho = [F(1) + F(i, 2) for i in range(nobs)]
    h = [F(1) + F(i, 3) for i in range(nobs)]
    inner = lambda x, y: sum(r * a * c for r, a, c in zip(rho, x, y)) / scale**2
    source = {i: F(i + 1, sites) for i in range(sites) if i not in observed}
    x = lambda s: sum(a * s[i] for i, a in source.items())
    trace = lambda g, s: b * sum(r * a * s[i] for i, r, a in zip(observed, rho, g))
    covariance = [[expectation(lambda s, i=i, j=j: s[i] * s[j])
                   for j in observed] for i in observed]
    c = [[b**2 * scale**2 * rho[j] * covariance[i][j]
          for j in range(nobs)] for i in range(nobs)]
    v = [b * scale**2 * expectation(lambda s, i=i: x(s) * s[i]) for i in observed]
    cv = mv(c, v)
    c2v = mv(c, cv)
    y = lambda s: trace(h, s)
    nu = expectation(lambda s: y(s)**2)
    m4 = expectation(lambda s: y(s)**4)
    m6 = expectation(lambda s: y(s)**6)
    n = inner(h, h)
    varx = expectation(lambda s: x(s)**2)
    defectx = 3 * varx**2 - expectation(lambda s: x(s)**4)
    defecty = 3 * nu**2 - m4
    mixed = lambda u: 3 * expectation(lambda s: u(s) * y(s)) * nu - expectation(lambda s: u(s) * y(s)**3)
    amplitude = mixed(x)
    a0 = mixed(lambda s: trace(v, s))
    a1 = mixed(lambda s: trace(cv, s))
    count = 0

    def check(condition, label):
        nonlocal count
        if not condition:
            raise AssertionError((name, label))
        count += 1

    check(max(sum(row) for row in c) <= 1, "C norm bounded by positive row sum")
    check(inner(v, v) <= varx, "cross-vector norm bound")
    check(nu <= n, "trace variance bound")
    check(amplitude > 0 and a0 > 0 and a1 > 0, "positive mixed defects")
    check(amplitude**4 <= defectx * defecty**3, "mixed fourth-root Holder")
    check(defectx >= amplitude**4 / (8 * n**6), "mixed-to-pure magnetic bound")
    check(m4 <= 3 * nu**2 and m6 <= 15 * nu**3, "valid fixed Wick envelope")
    certificate_alpha = amplitude / (64 * (varx + n**3 + 1) + amplitude)
    strengths = [F(1), F(1, 10), certificate_alpha]
    results = []
    zero = (0,) * nobs

    def record_polynomial(g, spin):
        p = {zero: trace(g, spin)}
        for j in range(nobs):
            exponent = tuple(int(k == j) for k in range(nobs))
            p[exponent] = b * rho[j] * g[j]
        return {k: v for k, v in p.items() if v}

    for alpha in strengths:
        resolvent = inverse([[F(int(i == j)) + alpha * c[i][j]
                              for j in range(nobs)] for i in range(nobs)])
        k = [alpha * t for t in mv(resolvent, v)]
        kt = [alpha * a - alpha**2 * d for a, d in zip(v, cv)]
        difference = [a - d for a, d in zip(k, kt)]
        q = inner(v, k)
        loss = alpha**5 * inner(c2v, mv(resolvent, c2v))
        variance_difference = inner(difference, mv(c, difference)) + inner(difference, difference) / alpha
        cubic_variance = (6 * (n / alpha)**3 + 18 * nu * (n / alpha)**2
                          + 9 * (m4 - nu**2) * n / alpha + m6 - 6 * nu * m4 + 9 * nu**3)
        signal = -amplitude + alpha * a0 - alpha**2 * a1
        coefficient = signal / cubic_variance
        noise_variances = [1 / (alpha * b**2 * scale**2 * r) for r in rho]
        total_score = F(0)
        linear_score = F(0)
        direct_s = F(0)
        direct_signal = F(0)
        direct_cross = F(0)
        for spin, weight in zip(states, weights):
            zy = record_polynomial(h, spin)
            zt = record_polynomial(kt, spin)
            zv = record_polynomial(v, spin)
            cubic = padd(pmul(pmul(zy, zy), zy), zy, -3 * (nu + n / alpha))
            predictor = padd(zt, cubic, coefficient)
            eg = lambda p: gaussian_expect(p, noise_variances)
            total_score += weight * (2 * x(spin) * eg(predictor) - eg(pmul(predictor, predictor)))
            linear_score += weight * (2 * x(spin) * eg(zt) - eg(pmul(zt, zt)))
            direct_s += weight * eg(pmul(cubic, cubic))
            direct_signal += weight * (x(spin) * eg(cubic) - eg(pmul(zt, cubic)))
            direct_cross += weight * eg(pmul(zv, cubic))

        check(variance_difference == loss, "exact two-term linear loss")
        check(direct_s == cubic_variance, "Gaussian primitive cubic variance")
        check(direct_signal == signal, "all correlated noise cancellation")
        check(direct_cross == -a0, "cubic is not linearly orthogonal")
        check(linear_score == q - loss, "complete microscopic linear benchmark")
        check(total_score - q == signal**2 / cubic_variance - loss, "full score identity")
        check(cubic_variance <= 60 * n**3 / alpha**3, "dimension-free cubic bound")
        check(loss <= varx * alpha**5, "dimension-free linear loss bound")
        is_certified = alpha**2 * 1024 * varx * n**3 <= amplitude**2
        if is_certified:
            check(total_score - q >= amplitude**2 * alpha**3 / (480 * n**3), "uniform positive score certificate")
        results.append({
            "alpha": str(alpha), "alpha_float": float(alpha),
            "complete_linear_score": float(q),
            "cubic_score_gain": float(total_score - q),
            "gain_over_alpha_cubed": float((total_score - q) / alpha**3),
            "certificate_condition": is_certified,
            "exact_residuals": "0",
        })
    return {"graph": name, "spin_states": len(states), "observed_sites": nobs,
            "checks": count, "mixed_defect": str(amplitude),
            "pure_defect": str(defectx), "strengths": results}


def main():
    cases = [
        ("path4", 4, [(0, 1, F(1, 3)), (1, 2, F(2, 5)), (2, 3, F(1, 4))], [1, 3]),
        ("cycle4", 4, [(0, 1, F(1, 4)), (1, 2, F(1, 3)), (2, 3, F(2, 5)), (3, 0, F(1, 5))], [2, 3]),
        ("diamond5", 5, [(0, 2, F(1, 3)), (0, 3, F(1, 4)), (1, 3, F(2, 5)), (1, 4, F(1, 6)), (2, 4, F(1, 5))], [2, 3, 4]),
    ]
    results = [run_case(*case) for case in cases]
    data = {"status": "PASS", "method": "Fraction spin enumeration and exact Gaussian polynomial integration",
            "scope": "WT finite identities and bounds only; no critical scaling estimate or posterior convergence test",
            "graphs": len(results), "strength_records": sum(len(r["strengths"]) for r in results),
            "checks": sum(r["checks"] for r in results),
            "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(), "results": results}
    destination = Path(__file__).with_name("weak-noise-transfer-result.json")
    destination.write_text(json.dumps(data, indent=2) + "\n")
    print(json.dumps({k: data[k] for k in ("status", "graphs", "strength_records", "checks", "script_sha256")}, indent=2))


if __name__ == "__main__":
    main()
