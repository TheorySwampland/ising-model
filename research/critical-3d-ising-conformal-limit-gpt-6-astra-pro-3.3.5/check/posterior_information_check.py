"""Batch-13 finite calibrations; not an asymptotic proof.
Run with: uv run --offline python batch13-posterior-check.py
Rational erasure moments are exact. Gaussian integrals use two Simpson
meshes; their discrepancy is reported as a numerical check, not a certified
quadrature error bound. The manuscript separately proves every limit.
"""
from fractions import Fraction as F
from pathlib import Path
from collections import defaultdict
from math import exp, sqrt, pi, tanh, atanh
import hashlib
import json

rational_cases = []
for m in [F(-19,20), F(-3,5), F(0), F(2,5), F(9,10)]:
    for p in [F(1,100), F(1,10), F(1,3), F(1,2)]:
        law = [(F(0), 1-p), (1-m, p*(1+m)/2), (-1-m,p*(1-m)/2)]
        moments = [sum(prob*x**k for x,prob in law) for k in range(1,5)]
        v = 1-m*m
        assert moments == [F(0),p*v,-2*p*m*v,p*v*(1+3*m*m)]
        assert moments[3] <= 4*p
        rational_cases.append({"m":str(m),"pi":str(p),"moments_1_to_4":list(map(str,moments))})

def filter_integral(m,s,steps):
    left,right=-12.,12.
    dx=(right-left)/steps
    out=[0.,0.,0.,0.]
    start=atanh(m)
    for j in range(steps+1):
        z=left+j*dx
        factor=1 if j in (0,steps) else (4 if j%2 else 2)
        density=exp(-z*z/2)/sqrt(2*pi)
        for sign in (-1,1):
            prob=(1+sign*m)/2
            d=tanh(start+s*sign+sqrt(s)*z)-m
            term=d
            for k in range(4):
                out[k]+=factor*density*prob*term
                term*=d
    return [x*dx/3 for x in out]

binary=[]
for m in [-.95,-.6,0.,.4,.9]:
    for s in [.002,.02,.2,1.]:
        coarse=filter_integral(m,s,4000)
        fine=filter_integral(m,s,8000)
        gap=max(abs(a-b) for a,b in zip(coarse,fine))
        assert gap<1e-10
        assert abs(fine[0])<1e-10
        assert fine[1] <= s+1e-10
        assert abs(fine[2]) <= 6*s*s+1e-10
        assert fine[3] <= 3*s*s+1e-10
        p=s/(1+s)
        diff=p*(1-m*m)-fine[1]
        assert -p*s-1e-10 <= diff <= p*m*m+1e-10
        binary.append({"m":m,"s":s,"moments_1_to_4":fine,
                       "mesh_discrepancy":gap,"variance_difference":diff})

counterexample=[]
for n in [4,8,16,32,64,256,1024]:
    if n<=64:
        probs={0:F(1)}
        p=F(1,n)
        for _ in range(n):
            nxt=defaultdict(F)
            for state,mass in probs.items():
                nxt[state]+=mass*(1-p)
                nxt[state+1]+=mass*p/2
                nxt[state-1]+=mass*p/2
            probs=dict(nxt)
        erasure2=sum(mass*state**2 for state,mass in probs.items())
        erasure4=sum(mass*state**4 for state,mass in probs.items())
        assert sum(probs.values())==1 and erasure2==1
        assert erasure4==4-F(3,n)
        exact=True
    else:
        erasure2=F(1)
        erasure4=4-F(3,n)
        exact=False
    s=1/(n-1)
    mom=filter_integral(0.,s,8000)
    gm2=n*mom[1]
    gm4=n*mom[3]+3*n*(n-1)*mom[1]**2
    if n>=256:
        assert abs(gm2-1)<.001
        assert abs(gm4-3)<.001
        assert float(erasure4)-gm4>.98
    counterexample.append({"n":n,"tau":1,"erasure_variance":str(erasure2),
                           "erasure_fourth":str(erasure4),
                           "erasure_distribution_convolved_exactly":exact,
                           "gaussian_variance_approx":gm2,
                           "gaussian_fourth_approx":gm4,
                           "kappa_s":s,"T":n*s*s})

path=Path(__file__)
result={"status":"pass","author":"nonlinear_frontier; author calibration, nonauthor proof review separate",
        "rational_erasure_cases":len(rational_cases),"gaussian_binary_cases":len(binary),
        "scope":["PI8 exact binary erasure moments",
                 "PI9 and variance-difference finite numerical calibration",
                 "PI27-PI30 independent-spin rare-erasure family; tau=1",
                 "No numerical evidence substituted for critical or asymptotic proofs"],
        "quadrature":{"method":"Simpson on [-12,12] with 4000 and 8000 intervals",
                      "max_refinement_discrepancy":max(x["mesh_discrepancy"] for x in binary),
                      "rigorous_error_certificate":False},
        "rational_cases":rational_cases,"binary_filter":binary,"counterexample":counterexample,
        "script_sha256":hashlib.sha256(path.read_bytes()).hexdigest()}
out=path.with_suffix(".json")
out.write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps({k:result[k] for k in ("status","rational_erasure_cases","gaussian_binary_cases","quadrature","counterexample","script_sha256")},indent=2))
