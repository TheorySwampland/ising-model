"""Exact finite Ising density algebra and actual-output cubic calibration.

Author execution, not an independent review or a critical simulation.
Run with uv run --offline python <this file>; requires NumPy only for
the separately labelled Gaussian quadrature. Output is written beside it.
"""
from fractions import Fraction as F
from itertools import product
from functools import lru_cache
from math import factorial, isqrt, prod
from pathlib import Path
import json
import numpy as np


def add(a, b):
    c = dict(a)
    for m, v in b.items():
        c[m] = c.get(m, F(0)) + v
        if not c[m]:
            del c[m]
    return c


def scale(a, c):
    return {m: v*c for m, v in a.items() if v*c}


def mul(a, b):
    c = {}
    for m, x in a.items():
        for n, y in b.items():
            z = tuple(i+j for i, j in zip(m, n))
            c[z] = c.get(z, F(0)) + x*y
    return {m: v for m, v in c.items() if v}


@lru_cache(None)
def hermite(n):
    if n == 0:
        return {0: F(1)}
    if n == 1:
        return {1: F(1)}
    d = {k+1: v for k, v in hermite(n-1).items()}
    for k, v in hermite(n-2).items():
        d[k] = d.get(k, F(0)) - (n-1)*v
    return {k: v for k, v in d.items() if v}


def tensor_hermite(m):
    d = {(): F(1)}
    for n in m:
        d = {a+(b,): x*y for a, x in d.items()
             for b, y in hermite(n).items()}
    return d


def indices(d, degree):
    if d == 1:
        yield (degree,)
    else:
        for i in range(degree+1):
            for tail in indices(d-1, degree-i):
                yield (i,) + tail


def gauss(a):
    total = F(0)
    for m, c in a.items():
        if any(k % 2 for k in m):
            continue
        total += c*prod(prod(range(1, k, 2)) for k in m)
    return total


def solve(a, b):
    n = len(b)
    a = [list(row)+[b[i]] for i, row in enumerate(a)]
    for j in range(n):
        pivot = next(i for i in range(j, n) if a[i][j])
        a[j], a[pivot] = a[pivot], a[j]
        z = a[j][j]
        a[j] = [v/z for v in a[j]]
        for i in range(n):
            if i != j:
                z = a[i][j]
                a[i] = [x-z*y for x, y in zip(a[i], a[j])]
    return [a[i][-1] for i in range(n)]


def dot(a, b):
    return sum((x*y for x, y in zip(a, b)), F(0))


def mv(a, x):
    return [dot(row, x) for row in a]


FIXTURES = [
    ("one_spin", 1, [], [0]),
    ("edge", 2, [(0, 1, F(1, 3))], [0, 1]),
    ("path3", 3, [(0, 1, F(1, 3)), (1, 2, F(1, 2))], [0, 1, 2]),
    ("triangle3", 3, [(0, 1, F(1, 3)), (1, 2, F(1, 2)),
                       (2, 0, F(1, 5))], [0, 1, 2]),
    ("square_hidden", 4, [(0, 1, F(1, 3)), (1, 2, F(1, 2)),
                           (2, 3, F(1, 4)), (3, 0, F(1, 3))], [0, 1, 2]),
    ("star_hidden", 4, [(0, 1, F(1, 3)), (0, 2, F(1, 2)),
                         (0, 3, F(2, 3))], [1, 2, 3]),
    ("diamond_tail", 5, [(0, 1, F(1, 3)), (1, 3, F(1, 2)),
                          (0, 2, F(1, 4)), (2, 3, F(1, 3)),
                          (3, 4, F(1, 2))], [0, 2, 4]),
    ("cube_three_observed", 8,
     [(i, i ^ (1 << k), F(1, 3)) for i in range(8)
      for k in range(3) if i < (i ^ (1 << k))], [0, 3, 7]),
]


def prepare(fixture):
    name, n, edges, observed = fixture
    weights = [F(1 if i % 2 == 0 else 4) for i in range(n)]
    states = list(product([-1, 1], repeat=n))
    masses = [prod((1+t*s[i]*s[j] for i, j, t in edges), start=F(1))
              for s in states]
    z = sum(masses, F(0))
    probabilities = [m/z for m in masses]
    xs = [dot(weights, s) for s in states]

    @lru_cache(None)
    def moment(mask):
        return sum((p*prod(s[i] for i in range(n) if mask & (1 << i))
                    for p, s in zip(probabilities, states)), F(0))

    @lru_cache(None)
    def xm(mask):
        return sum((w*moment(mask ^ (1 << i))
                    for i, w in enumerate(weights)), F(0))

    def cumulant_x(i, j, k):
        return (xm((1 << i) ^ (1 << j) ^ (1 << k))
                - xm(1 << i)*moment((1 << j) ^ (1 << k))
                - xm(1 << j)*moment((1 << i) ^ (1 << k))
                - xm(1 << k)*moment((1 << i) ^ (1 << j)))

    def cumulant_spin(x, i, j, k):
        return (moment((1 << x) ^ (1 << i) ^ (1 << j) ^ (1 << k))
                - moment((1 << x) ^ (1 << i))*moment((1 << j) ^ (1 << k))
                - moment((1 << x) ^ (1 << j))*moment((1 << i) ^ (1 << k))
                - moment((1 << x) ^ (1 << k))*moment((1 << i) ^ (1 << j)))

    # Finite normalization Lambda=64 bounds every F_i. It is explicitly
    # a finite calibration, not the infinite critical Gaussian lambda_R.
    p = [F(isqrt(int(weights[i])), 8) for i in observed]
    f = [xm(1 << i) for i in observed]
    a = [x*y for x, y in zip(p, f)]
    k = [[p[r]*p[s]*moment((1 << i) ^ (1 << j))
          for s, j in enumerate(observed)] for r, i in enumerate(observed)]
    variance = sum((w*xm(1 << i) for i, w in enumerate(weights)), F(0))
    return locals()


def exact_check(d):
    obs, p = d["observed"], d["p"]
    size = len(obs)
    one = {(0,)*size: F(1)}
    ell, numerator = [], []
    cubic_original = {}
    # These are direct finite-spin density coefficients in z=sqrt(alpha).
    for degree in range(7):
        lp, npoly = {}, {}
        for m in indices(size, degree):
            mask = 0
            factor = F(1)
            for i, power, rootq in zip(obs, m, p):
                if power % 2:
                    mask ^= 1 << i
                factor *= rootq**power / factorial(power)
            hp = tensor_hermite(m)
            lp = add(lp, scale(hp, factor*d["moment"](mask)))
            npoly = add(npoly, scale(hp, factor*d["xm"](mask)))
        ell.append(lp)
        numerator.append(npoly)
    assert ell[0] == one and not numerator[0]
    assert all(not ell[j] for j in [1, 3, 5])
    assert all(not numerator[j] for j in [0, 2, 4, 6])
    inverse = [one]
    for degree in range(1, 7):
        v = {}
        for j in range(1, degree+1):
            v = add(v, mul(ell[j], inverse[degree-j]))
        inverse.append(scale(v, F(-1)))
    gain_coefficients = []
    for degree in range(7):
        poly = {}
        for i in range(degree+1):
            for j in range(degree-i+1):
                poly = add(poly, mul(mul(numerator[i], numerator[j]),
                                     inverse[degree-i-j]))
        gain_coefficients.append(gauss(poly))
    a, k = d["a"], d["k"]
    chain1, chain2, chain3 = dot(a, a), dot(a, mv(k, a)), dot(mv(k, a), mv(k, a))
    tensor_norm = F(0)
    entries = 0
    for ii, jj, kk in product(range(size), repeat=3):
        i, j, z = obs[ii], obs[jj], obs[kk]
        kap = d["cumulant_x"](i, j, z)*p[ii]*p[jj]*p[kk]
        tensor_norm += kap*kap/6
        m = tuple(int(r == ii)+int(r == jj)+int(r == kk) for r in range(size))
        cubic_original = add(cubic_original, scale(tensor_hermite(m), kap/6))
        entries += 1
    assert gauss(mul(cubic_original, cubic_original)) == tensor_norm
    assert gain_coefficients[2] == chain1
    assert gain_coefficients[4] == -chain2
    assert gain_coefficients[6] == chain3 + tensor_norm
    assert all(gain_coefficients[j] == 0 for j in [0, 1, 3, 5])

    residual_checks = 0
    for alpha in [F(1, 16), F(1, 9), F(1, 4)]:
        root_alpha = F(isqrt(alpha.numerator), isqrt(alpha.denominator))
        assert root_alpha*root_alpha == alpha
        v = [root_alpha*x for x in a]
        A = [[alpha*x for x in row] for row in k]
        b = solve([[A[i][j]+int(i == j) for j in range(size)] for i in range(size)], v)
        ds = [root_alpha*p[i]*b[i] for i in range(size)]
        assert all(v[i] == b[i]+dot(A[i], b) for i in range(size))
        ralpha = alpha/(1-alpha)
        for r, i in enumerate(obs):
            assert abs(ds[r]) <= ralpha*d["weights"][i]
        a0, a3, difference = F(0), F(0), F(0)
        for ii, jj, kk in product(range(size), repeat=3):
            i, j, z = obs[ii], obs[jj], obs[kk]
            original = d["cumulant_x"](i, j, z)
            corrected = original - sum((ds[r]*d["cumulant_spin"](x, i, j, z)
                                        for r, x in enumerate(obs)), F(0))
            assert abs(corrected-original) <= ralpha*(-original)
            qu = alpha**3*p[ii]**2*p[jj]**2*p[kk]**2/6
            a0 += qu*original**2
            a3 += qu*corrected**2
            difference += qu*(corrected-original)**2
            residual_checks += 1
        assert abs(a3-a0) <= (2*ralpha+ralpha**2)*a0
        assert difference <= ralpha**2*a0
    d["cubic_original"] = cubic_original
    d["tensor_norm"] = tensor_norm
    return {"name": d["name"], "spins": d["n"], "observed": obs,
            "spin_configurations": len(d["states"]), "Lambda": 64,
            "posterior_coeff_alpha_1": str(chain1),
            "posterior_coeff_alpha_2": str(-chain2),
            "posterior_coeff_alpha_3": str(gain_coefficients[6]),
            "cubic_square_coefficient": str(tensor_norm),
            "V": str(d["variance"]), "J_finite": str(tensor_norm/d["variance"]),
            "ordered_cubic_entries": entries,
            "relative_source_checks": residual_checks,
            "exact_status": "PASS"}


def polynomial_values(poly, points):
    result = np.zeros(len(points))
    for m, c in poly.items():
        result += float(c)*np.prod(points**np.array(m), axis=1)
    return result


def quadrature(d, order):
    size = len(d["observed"])
    nodes, weights = np.polynomial.hermite.hermgauss(order)
    nodes, weights = np.sqrt(2)*nodes, weights/np.sqrt(np.pi)
    ids = np.array(list(product(range(order), repeat=size)))
    points = nodes[ids]
    qw = np.prod(weights[ids], axis=1)
    states = np.array(d["states"], dtype=float)[:, d["observed"]]
    probabilities = np.array([float(x) for x in d["probabilities"]])
    target = np.array([float(x) for x in d["xs"]])
    rootq = np.array([float(x) for x in d["p"]])
    K = np.array([[float(x) for x in row] for row in d["k"]])
    a = np.array([float(x) for x in d["a"]])
    V, J = float(d["variance"]), float(d["tensor_norm"]/d["variance"])
    rows = []
    for alpha in [0.5, 0.25, 0.125, 0.0625]:
        b = np.sqrt(alpha)*np.linalg.solve(np.eye(size)+alpha*K, a)
        sums = np.zeros(3)
        for start in range(0, len(points), 2048):
            y, wt = points[start:start+2048], qw[start:start+2048]
            likelihood = np.exp(np.sqrt(alpha)*(y*rootq)@states.T
                                -alpha*np.sum(rootq**2)/2)
            ell = likelihood@probabilities
            numerator = likelihood@(probabilities*target)
            residual = numerator/ell-y@b
            cubic = alpha**1.5*polynomial_values(d["cubic_original"], y)
            sums += [np.dot(wt, ell*residual**2),
                     np.dot(wt, ell*(residual-cubic)**2),
                     np.dot(wt, ell)]
        rows.append({"alpha": alpha,
                     "advantage_over_alpha3_V": sums[0]/(alpha**3*V),
                     "J_finite_exact_as_float": J,
                     "signed_energy_error": sums[0]/(alpha**3*V)-J,
                     "posterior_cubic_L2_error_over_alpha3_V": sums[1]/(alpha**3*V),
                     "output_mass_error": sums[2]-1})
    return rows


def main():
    exact, prepared = [], []
    for fixture in FIXTURES:
        d = prepare(fixture)
        exact.append(exact_check(d))
        prepared.append(d)
    floating = []
    comparison_error = 0.0
    for name in ["one_spin", "path3", "star_hidden"]:
        d = next(x for x in prepared if x["name"] == name)
        low, high = quadrature(d, 28), quadrature(d, 40)
        for a, b in zip(low, high):
            comparison_error = max(comparison_error,
                abs(a["advantage_over_alpha3_V"]-b["advantage_over_alpha3_V"]),
                abs(a["posterior_cubic_L2_error_over_alpha3_V"]
                    -b["posterior_cubic_L2_error_over_alpha3_V"]))
        assert abs(high[-1]["signed_energy_error"]) < abs(high[0]["signed_energy_error"])
        assert high[-1]["posterior_cubic_L2_error_over_alpha3_V"] < high[0]["posterior_cubic_L2_error_over_alpha3_V"]
        floating.append({"name": name, "orders_compared": [28, 40], "rows_order40": high})
    assert comparison_error < 1e-11
    output = {"status": "PASS", "scope": "finite original Ising priors; no critical or interval certification",
              "author_execution": 1, "exact_fixtures": exact,
              "summary": {"graphs": len(exact),
                          "spin_configurations": sum(x["spin_configurations"] for x in exact),
                          "posterior_series_checks": 3*len(exact),
                          "ordered_cubic_entries": sum(x["ordered_cubic_entries"] for x in exact),
                          "relative_source_checks": sum(x["relative_source_checks"] for x in exact),
                          "floating_models": len(floating),
                          "floating_strengths_per_model": 4,
                          "floating_quadrature_orders": [28, 40],
                          "maximum_quadrature_order_difference": comparison_error},
              "floating": floating,
              "limitations": ["Finite Lambda=64 is not the critical Gaussian lambda_R.",
                              "Quadrature differences are floating checks, not certified integration bounds.",
                              "Asymptotic SQ and countable-record estimates are proved analytically in PE."]}
    path = Path(__file__).with_suffix(".json")
    path.write_text(json.dumps(output, indent=2)+"\n")
    print(json.dumps({"status": output["status"], "summary": output["summary"], "output": str(path)}))


if __name__ == "__main__":
    main()
