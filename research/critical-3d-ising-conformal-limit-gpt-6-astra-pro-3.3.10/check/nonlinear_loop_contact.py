"""Exact NEW checks for nonlinear-loop-contact; no Gibbs sampling.

The beta dependence of S - Z D is represented as a polynomial of degree
one in beta.  Conditional weights at exp(2 beta)=2 are exact rationals.
The manuscript proves the identities for every finite beta > 0.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json


def add(x, y):
    return tuple(a + b for a, b in zip(x, y))


def sub(x, y):
    return tuple(a - b for a, b in zip(x, y))


def rotate(s):
    return (s[-1],) + s[:-1]


def orbit(s):
    ans = []
    while s not in ans:
        ans.append(s)
        s = rotate(s)
    return tuple(ans)


def average(values, weights):
    return sum((v * w for v, w in zip(values, weights)), F(0))


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def check_witness():
    defects = {(0, 0, 0), (0, 1, 0), (1, 0, 1)}
    ring = ((0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0))
    es = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    neighbors = es + tuple(tuple(-q for q in e) for e in es)
    anchors = sorted({sub(y, r) for y in defects for r in ring})
    spin = lambda x: -1 if x in defects else 1
    polynomial = Counter()
    rows = []
    sum_d_over_2beta = 0
    for x in anchors:
        ps = [add(x, r) for r in ring]
        ss = [spin(p) for p in ps]
        aa = [sum(spin(add(p, e)) for e in neighbors if add(p, e) not in ps)
              for p in ps]
        exponents = [sum(aa[k] * (ss[(k + shift) % 4] - ss[k])
                         for k in range(4)) // 2 for shift in (1, -1)]
        plus, minus = exponents
        polynomial[plus] += 1
        polynomial[minus] -= 1
        sum_d_over_2beta += plus - minus
        rows.append({"anchor": x, "core": ss, "exterior_sums": aa,
                     "delta_plus_over_2beta": plus,
                     "delta_minus_over_2beta": minus})
    result = {str(k): v for k, v in sorted(polynomial.items()) if v}
    assert result == {"-2": -1, "0": 2, "2": -1}
    assert sum_d_over_2beta == 0
    return {"defects": sorted(defects), "rows": rows,
            "sum_S_as_Laurent_polynomial_in_exp_2beta": result,
            "sum_D_over_2beta": sum_d_over_2beta}


def check_orbits():
    reps = {}
    for s in product((-1, 1), repeat=4):
        oo = orbit(s)
        reps.setdefault(min(oo), orbit(min(oo)))
    assert sorted(map(len, reps.values())) == [1, 1, 2, 4, 4, 4]
    laws = zero_mean = first_jet = conserved = product_expansions = 0
    active = []
    z_values = (F(-2), F(1), F(3, 2))
    for oo in reps.values():
        active.append({"representative": oo[0], "size": len(oo),
                       "magnetization": sum(oo[0])})
        for aa in product((-4, -2, 0, 2, 4), repeat=4):
            ww = [F(2) ** (dot(aa, s) // 2) for s in oo]
            zz = sum(ww)
            ww = [w / zz for w in ww]
            mean = [average([s[k] for s in oo], ww) for k in range(4)]
            dd = [sum(aa[k] * (s[(k + 1) % 4] - s[(k - 1) % 4])
                      for k in range(4)) for s in oo]
            cc = average(dd, ww)  # C / beta.
            ss = []
            for s in oo:
                kp = sum(aa[k] * (s[(k + 1) % 4] - s[k]) for k in range(4)) // 2
                km = sum(aa[k] * (s[(k - 1) % 4] - s[k]) for k in range(4)) // 2
                ss.append(F(2) ** kp - F(2) ** km)
            assert average(ss, ww) == 0
            laws += 1
            ell = [mean[(k - 1) % 4] - mean[(k + 1) % 4] for k in range(4)]
            cov = [average([d * s[k] for d, s in zip(dd, oo)], ww) - cc * mean[k]
                   for k in range(4)]
            # (partial_A C)/beta = -ell + beta * cov, computed from the
            # derivative of d itself and the derivative of Gibbs weights.
            grad_constant = [average([s[(k + 1) % 4] - s[(k - 1) % 4]
                                      for s in oo], ww) for k in range(4)]
            assert grad_constant == [-v for v in ell]
            assert sum(grad_constant) == sum(cov) == 0
            conserved += 1
            for z in z_values:
                k_constant = ss
                k_linear = [-z * (d - cc) for d in dd]
                assert average(k_constant, ww) == average(k_linear, ww) == 0
                zero_mean += 1
                for k in range(4):
                    lhs = (average([q * s[k] for q, s in zip(k_constant, oo)], ww),
                           average([q * s[k] for q, s in zip(k_linear, oo)], ww))
                    rhs = (ell[k], -z * cov[k])
                    grad_rhs = ((1 - z) * ell[k] - z * grad_constant[k], -z * cov[k])
                    assert lhs == rhs == grad_rhs
                    first_jet += 1
            # New full product expansion, including all higher contacts,
            # on three nonconstant artificial source profiles.
            if aa[0] == -4 and aa[1] == -2:
                profiles = ((1, 2, -1, 3), (2, -1, 4, 0), (0, 3, 1, -2))
                bases = (2, -3, 5)
                variations = [[dot(f, s) for s in oo] for f in profiles]
                for coefficients in (ss, [-(d - cc) for d in dd]):
                    direct = average([coefficients[j] *
                                      product_numbers(bases[r] + variations[r][j]
                                                      for r in range(3))
                                      for j in range(len(oo))], ww)
                    expansion = F(0)
                    for mask in range(1, 8):
                        selected = [r for r in range(3) if mask & (1 << r)]
                        other = [r for r in range(3) if r not in selected]
                        expansion += product_numbers(bases[r] for r in other) * average(
                            [coefficients[j] * product_numbers(variations[r][j] for r in selected)
                             for j in range(len(oo))], ww)
                    assert direct == expansion
                    product_expansions += 1
    return {"orbits": active, "conditional_laws": laws,
            "zero_mean_contact_checks": zero_mean,
            "first_jet_polynomial_checks": first_jet,
            "constant_field_derivative_checks": conserved,
            "full_three_source_expansions": product_expansions,
            "q": 2, "amplitudes_Z": [str(v) for v in z_values]}


def product_numbers(xs):
    ans = 1
    for x in xs:
        ans *= x
    return ans


def check_amplitude_witness():
    oo = orbit((-1, 1, 1, 1))
    records = []
    for m in (2, 4):
        aa = (m, 0, 0, 0)
        ww = [F(2) ** (dot(aa, s) // 2) for s in oo]
        zz = sum(ww)
        ww = [w / zz for w in ww]
        mean = [average([s[k] for s in oo], ww) for k in range(4)]
        dd = [sum(aa[k] * (s[(k + 1) % 4] - s[(k - 1) % 4])
                  for k in range(4)) for s in oo]
        assert average(dd, ww) == 0
        ell = [mean[(k - 1) % 4] - mean[(k + 1) % 4] for k in range(4)]
        cov = [average([d * s[k] for d, s in zip(dd, oo)], ww) for k in range(4)]
        u = F(2) ** (-m)
        expected_l = 2 * (1 - u) / (3 + u)
        expected_c = 4 * m / (3 + u)
        assert ell == [0, expected_l, 0, -expected_l]
        assert cov == [0, expected_c, 0, -expected_c]
        records.append({"m": m, "ell_1": str(expected_l),
                        "Cov_D_sigma1_over_beta": str(expected_c),
                        "required_Z_times_beta": str((1 - u) / (2 * m))})
    gap = F(records[0]["required_Z_times_beta"]) - F(records[1]["required_Z_times_beta"])
    assert gap == F(9, 128)
    return {"q": 2, "records": records, "amplitude_gap_times_beta": str(gap)}


result = {"status": "all new checks passed",
          "scope": "Three-defect translation quotient and conservative orbit contacts only; no old checks rerun.",
          "witness": check_witness(), "orbit_contact": check_orbits(),
          "amplitude_witness": check_amplitude_witness()}
Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({"status": result["status"], "orbit_contact": result["orbit_contact"]}, indent=2))
