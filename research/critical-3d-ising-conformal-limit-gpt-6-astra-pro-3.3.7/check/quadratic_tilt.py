#!/usr/bin/env python3
"""Exact finite-Ising moment check plus direct quadratic-exponential evaluation.

All graph activities are rational e^(2K)>=1; moments are exact Fractions.
No test activity is asserted to equal the 3D critical coupling.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json
import math
from scipy.integrate import quad
from scipy.special import gamma

LOWER = gamma(0.25) * 24**0.25 / (2*math.sqrt(2*math.pi))
UPPER = 1.5 * 3**0.25

def evaluate(name, vertices, edges, coefficients):
    configurations = []
    partition = F(0)
    second = F(0)
    fourth = F(0)
    for spin in product((-1,1), repeat=vertices):
        weight = F(1)
        for a,b,activity in edges:
            if spin[a] == spin[b]:
                weight *= activity
        source = sum((coefficients[i]*spin[i] for i in range(vertices)), F(0))
        configurations.append((weight,source))
        partition += weight
        second += weight*source**2
        fourth += weight*source**4
    variance = second / partition
    deficit = F(3) - fourth / partition / variance**2
    assert deficit > 0 and deficit <= 2
    d = float(deficit)
    cases = []
    for strength in (0.0,0.3,0.8,1.0):
        exact_expectation = math.fsum(float(w/partition) *
            math.exp(strength*float(source**2/(2*variance)))
            for w,source in configurations)
        r = math.sqrt(d/3)
        q = 1-strength+strength*r
        upper = (1-strength+1.5*strength*r)/q**1.5
        lower = quad(lambda t: math.exp(-(1-strength)*t*t/2-d*strength*strength*t**4/24),
                     0, math.inf, epsabs=2e-11)[0] * math.sqrt(2/math.pi)
        assert lower - 1e-10 <= exact_expectation <= upper + 1e-10
        cases.append({"strength":strength,"lower":lower,"actual":exact_expectation,"upper":upper})
    endpoint = cases[-1]["actual"]
    assert LOWER - 1e-10 <= endpoint*d**0.25 <= UPPER + 1e-10
    return {"name":name,"vertices":vertices,"edges":len(edges),
            "variance_exact":str(variance),"deficit_exact":str(deficit),
            "deficit":d,"endpoint_scaled":endpoint*d**0.25,"case":cases}

cube = [(i,j,F(2+(i+j)%3)) for i in range(8) for j in range(i+1,8)
        if (i^j) in (1,2,4)]
case = [
    evaluate("single_spin",1,[],[F(1)]),
    evaluate("independent_weighted",6,[],[F(1),F(2),F(1,2),F(3,2),F(1),F(1,3)]),
    evaluate("path",5,[(i,i+1,F(i+2)) for i in range(4)],[F(1)]*5),
    evaluate("weighted_cube",8,cube,[F(i+1,8) for i in range(8)]),
]
result={"scope":"exact finite-graph moments; floating exponential integration; no scaling claim",
        "sharp_constant":{"lower":LOWER,"upper":UPPER},"case":case}
destination=Path(__file__).with_suffix(".json")
destination.write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps({"graphs":len(case),"quadratic_strength_cases":4*len(case),
                  "status":"passed","output":str(destination)}))

