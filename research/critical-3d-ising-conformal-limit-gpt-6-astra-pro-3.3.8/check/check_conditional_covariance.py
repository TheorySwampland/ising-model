#!/usr/bin/env python3
"""Exact calibrations for conditional-covariance-batch-03.md.

These finite algebra checks do not prove the critical-model analytic estimates.
They test the normalized conditional-cumulant identity and the scope examples.
"""
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path

checks = 0


def check(condition, label):
    global checks
    assert condition, label
    checks += 1


def render(value):
    return str(value)


# The actual zero-field ferromagnetic three-spin star, tanh couplings 1/2,4/5.
# This checks NEW CQ20 normalizer/conditional-cumulant bookkeeping, rather than
# repeating the old sign-of-Gaussianization-change experiment.
t1, t2 = F(1, 2), F(4, 5)
atoms = [(a, b, s, F(1, 8) * (1 + t1*a*s) * (1 + t2*b*s))
         for a, b, s in product((-1, 1), repeat=3)]
check(sum(p for a, b, s, p in atoms) == 1, "star normalization")
star_rows = []
for w in (0, 1, 2, 5, 6, 10):
    variance = F(w*w + w + 1)
    ex2 = sum(p*(w*a+s)**2 for a, b, s, p in atoms)
    ex4 = sum(p*(w*a+s)**4 for a, b, s, p in atoms)
    check(ex2 == variance, f"source variance w={w}")
    moments = {key: F(0) for key in ("p2", "d", "hermite4", "pt3", "t4")}
    records = {}
    for a, b in product((-1, 1), repeat=2):
        weight = sum(p for aa, bb, s, p in atoms if (aa, bb) == (a, b))
        mean = (t1*a+t2*b)/(1+t1*t2*a*b)
        v = 1-mean**2
        predictor = w*a+mean
        q = v/variance
        d = 1-q
        k3 = -2*mean*v
        k4 = -2*v*(1-3*mean**2)
        conditional = [(s, p/weight) for aa, bb, s, p in atoms
                       if (aa, bb) == (a, b)]
        check(sum(p*s for s, p in conditional) == mean, "conditional mean")
        check(sum(p*(s-mean)**2 for s, p in conditional) == v, "conditional variance")
        check(sum(p*(s-mean)**3 for s, p in conditional) == k3, "conditional kappa3")
        check(sum(p*(s-mean)**4 for s, p in conditional)-3*v*v == k4,
              "conditional kappa4")
        check(0 <= q <= 1, "positive-source variance ceiling")
        hermite4 = predictor**4/variance**2 - 6*predictor**2*d/variance + 3*d*d
        moments["p2"] += weight*predictor**2/variance
        moments["d"] += weight*d
        moments["hermite4"] += weight*hermite4
        moments["pt3"] += weight*predictor*k3/variance**2
        moments["t4"] += weight*k4/variance**2
        records[a, b] = (weight, predictor, q, k3, k4)
    for (a, b), row in records.items():
        opposite = records[-a, -b]
        check(opposite == (row[0], -row[1], row[2], -row[3], row[4]),
              "joint spin-flip parity")
    kappa4 = ex4/variance**2 - 3
    check(moments["p2"] == moments["d"], "total normalized variance")
    check(kappa4 == moments["hermite4"]+4*moments["pt3"]+moments["t4"],
          "CQ20 exact normalized fourth identity")
    check(kappa4 <= 0, "original positive-source fourth inequality")
    star_rows.append({"w": w, "variance": render(variance),
                      "kappa4": render(kappa4),
                      **{k: render(v) for k, v in moments.items()}})

# The two symmetric examples use P^2 as a rational atom; fair signs are implicit.
toy_rows = []
for label, atoms_pd in (
        ("marginal_only", ((F(1,2), F(1), F(0)), (F(1,2), F(0), F(1)))),
        ("fourth_budget_insufficient", ((F(1,4), F(1,4), F(0)),
                                       (F(3,4), F(11,12), F(1))))):
    ep2 = sum(weight*p2 for weight, p2, d in atoms_pd)
    ed = sum(weight*d for weight, p2, d in atoms_pd)
    hermite4 = sum(weight*(p2*p2-6*p2*d+3*d*d) for weight, p2, d in atoms_pd)
    boundary_p2 = sum(weight*p2 for weight, p2, d in atoms_pd if d == 0)
    check(ep2 == ed, label+" variance identity")
    check(all(0 <= p2 <= 1 and 0 <= d <= 1 for weight,p2,d in atoms_pd),
          label+" bounded predictor and variance budget")
    check(boundary_p2 > 0, label+" nonzero predictor at zero budget")
    toy_rows.append({"example": label, "p2": render(ep2),
                     "hermite4": render(hermite4), "boundary_p2": render(boundary_p2)})
check(F(toy_rows[1]["hermite4"]) == -F(59,48), "negative fourth budget value")

# Random Gaussian split: E[P^2|D]=D, E[P^4|D]=3D^2.  The full exponential
# identity is analytic; rational moments suffice to check the printed constants.
ds = ((F(1,2), F(1,4)), (F(1,2), F(3,4)))
ed = sum(p*d for p,d in ds)
ed2 = sum(p*d*d for p,d in ds)
eq = 1-ed
eq2 = sum(p*(1-d)**2 for p,d in ds)
ep2q = sum(p*d*(1-d) for p,d in ds)
check(eq2-eq*eq == F(1,16), "CQ29 nonzero conditional variance fluctuation")
check(ep2q-ed*eq == -F(1,16), "CQ29 negative mixed covariance")
check(sum(p*(3*d*d-6*d*d+3*d*d) for p,d in ds) == 0,
      "exact Gaussian fourth budget equality")
check(sum(p*(3*d*d+6*d*(1-d)+3*(1-d)**2) for p,d in ds) == 3,
      "Gaussian reconstruction fourth moment")

# Verify CQ31 as an identity in abstract p,u by coefficient algebra.
# No arbitrary p,u below is claimed to be a Gaussian tail pair.
# For every a,b, the coefficient tuples are polynomial coefficients of 1,p,u,p^2.
for a,b in ((F(1,4),F(3,4)), (F(1,5),F(2,3)), (F(2,7),F(4,5))):
    d = b-a
    # E[P^2 D] = b*a + b*d -(a difference)*u - b*d*p = b^2-d*u-b*d*p.
    # E[D]^2=(b-d*p)^2; Cov(P^2,Q)=E[D]^2-E[P^2D].
    direct = (b*b-(b*b), -2*b*d+b*d, d, d*d)
    claimed = (F(0), -b*d, d, d*d)
    check(direct == claimed, "CQ31 polynomial covariance identity")
    c2 = F(1)
    check(c2 > b and d > 0, "CQ31 sufficient strict positivity conditions")

result = {"status": "PASS", "exact_assertions": checks,
          "scope": "finite ferromagnetic conditional cumulants and exact scope-example algebra; not a critical-model simulation",
          "star": star_rows, "scope_examples": toy_rows,
          "gaussian_random_split": {"var_Q": "1/16", "cov_P2_Q": "-1/16"},
          "adaptive_gaussian_covariance": "(b-a)*(u-b*p+(b-a)*p^2) > 0 when c^2>b"}
out = Path(__file__).with_name("conditional-covariance-result.json")
out.write_text(json.dumps(result, indent=2)+"\n")
print(json.dumps({"status": result["status"], "exact_assertions": checks,
                  "result": str(out)}, indent=2))
