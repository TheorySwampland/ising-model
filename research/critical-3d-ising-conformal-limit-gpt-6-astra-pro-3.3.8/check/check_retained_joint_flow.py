#!/usr/bin/env python3
"""Exact finite algebra calibration for the batch-04 positive transform.

No critical-temperature approximation or infinite-volume inference is made.
"""
from fractions import Fraction as F
from itertools import product
from collections import Counter, defaultdict
from pathlib import Path
import json

checks = 0


def check(statement, label):
    global checks
    assert statement, label
    checks += 1


# Four-site free nearest-neighbor chain, one common tanh coupling 1/2.
# Integer squared positions turn a Gaussian sampled source into powers of q.
sites = range(4)
positions2 = (0, 1, 4, 9)
atoms = []
for spins in product((-1, 1), repeat=4):
    weight = F(1, 16)
    for i in range(3):
        weight *= 1 + F(1, 2)*spins[i]*spins[i+1]
    atoms.append((spins, weight))
check(sum(weight for spins,weight in atoms) == 1, "finite chain normalization")


def moment(labels):
    out = F(0)
    for spins, weight in atoms:
        value = 1
        for i in labels:
            value *= spins[i]
        out += weight*value
    return out


g = {(i,j): moment((i,j)) for i,j in product(sites, repeat=2)}
coeff = defaultdict(F)
for i,j,k,l in product(sites, repeat=4):
    w = g[i,j]*g[k,l]+g[i,k]*g[j,l]+g[i,l]*g[j,k]-moment((i,j,k,l))
    check(w >= 0, "entrywise four-point measure, repetitions included")
    power = positions2[i]+positions2[j]+positions2[k]+positions2[l]
    coeff[power] += w
check(coeff[0] == 2, "origin diagonal mass")


def transform(q, derivative_order=0):
    return sum(c*F(k)**derivative_order*q**k for k,c in coeff.items())


rows = []
for q in (F(1,4), F(1,2), F(3,4)):
    weights = [q**p for p in positions2]
    v = F(0)
    m4 = F(0)
    for spins, probability in atoms:
        m = sum(w*s for w,s in zip(weights, spins))
        v += probability*m*m
        m4 += probability*m**4
    k = transform(q)
    check(k == 3*v*v-m4, "source cumulant equals positive transform")
    check(transform(q**2)**2 <= transform(q**3)*transform(q),
          "exact three-inverse-scales logarithmic convexity")
    check(transform(q**3) <= transform(q**2) <= transform(q),
          "unnormalized physical-scale monotonicity")
    determinant = transform(q,2)*k-transform(q,1)**2
    pair_sum = sum(ci*cj*(i-j)**2*q**(i+j)
                   for i,ci in coeff.items() for j,cj in coeff.items() if i<j)
    check(determinant == pair_sum >= 0, "positive transform variance determinant")
    for order in range(7):
        check(transform(q, order) >= 0, "complete monotonicity moment coefficient")
    rows.append({"q": str(q), "K": str(k), "variance": str(v),
                 "log_convexity_determinant": str(determinant)})

# Check the physical-log-scale derivative polynomials independently against
# the Stirling-number expansion of repeated application of -2a*d/da.
stirling = [[0]*8 for _ in range(8)]
stirling[0][0] = 1
for n in range(1,8):
    for k in range(1,n+1):
        stirling[n][k] = k*stirling[n-1][k]+stirling[n-1][k-1]
polynomial = {0: 1}
polynomials = [polynomial.copy()]
for n in range(1,8):
    following = Counter()
    for power,c in polynomial.items():
        following[power+1] += 2*c
        if power:
            following[power] -= 2*power*c
    polynomial = {k:v for k,v in following.items() if v}
    expected = {k:2**n*(-1)**(n+k)*stirling[n][k] for k in range(1,n+1)}
    check(polynomial == expected, "RF17 derivative polynomial")
    polynomials.append(polynomial.copy())

# Actual finite star from RF30: a positive-cone covariance bound does not
# entail a pathwise matrix Loewner bound.
matrix = ((F(1),F(2,5),F(1,2)),
          (F(2,5),F(1),F(4,5)),
          (F(1,2),F(4,5),F(1,4)))
direction = (F(-3,14),F(-5,7),F(1))
form = sum(direction[i]*matrix[i][j]*direction[j]
           for i,j in product(range(3), repeat=2))
check(form == -F(3,7), "RF30 negative Loewner quadratic form")
check(F(1,4)-F(19,28) == form, "RF30 Schur complement agreement")

# Two independent spins explicitly refute normalization of raw monotonicity.
q1,q2 = F(1,4),F(3,4)
raw1,raw2 = 2*(1+q1**4),2*(1+q2**4)
delta1,delta2 = raw1/(1+q1*q1)**2,raw2/(1+q2*q2)**2
check(raw1 < raw2 and delta1 > delta2,
      "raw defect increase can accompany normalized defect decrease")

result = {"status":"PASS", "exact_assertions": checks,
          "scope":"finite equal-coupling chain four-point transform, derivative polynomials, and finite covariance obstruction; no critical-model asymptotic check",
          "chain_transform_coefficients": {str(k):str(v) for k,v in sorted(coeff.items())},
          "chain_calibrations":rows,
          "derivative_polynomials": [{str(k):v for k,v in sorted(p.items())}
                                     for p in polynomials],
          "loewner_quadratic_form":str(form),
          "independent_spins_normalized_defects":[str(delta1),str(delta2)]}
path = Path(__file__).with_name("retained-joint-flow-result.json")
path.write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps({"status":"PASS", "exact_assertions":checks, "result":str(path)}))
