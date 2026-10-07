"""Exact finite calibration for SO3--SO9; no critical-scale claim.
Run with uv run --no-project python check/sparse_observation_equivalence.py.
The zero-field spin law is evaluated exactly via rational tanh couplings.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import hashlib
import json

def dot(x, y):
    return sum((a*b for a,b in zip(x,y)), F(0))

def mv(a, x):
    return [dot(r,x) for r in a]

def solve(a, b):
    if not b:
        return []
    n=len(b)
    a=[list(r)+[v] for r,v in zip(a,b)]
    for k in range(n):
        pivot=next(i for i in range(k,n) if a[i][k])
        a[k],a[pivot]=a[pivot],a[k]
        d=a[k][k]
        a[k]=[v/d for v in a[k]]
        for i in range(n):
            if i!=k:
                d=a[i][k]
                a[i]=[x-d*y for x,y in zip(a[i],a[k])]
    return [r[-1] for r in a]

def law(n, edges):
    raw=[]
    for s in product((-1,1),repeat=n):
        w=F(1)
        for i,j,t in edges:
            w*=1+t*s[i]*s[j]
        raw.append((s,w))
    z=sum(w for _,w in raw)
    return [(s,w/z) for s,w in raw]

def finite_eta(n, edges):
    # All chosen graphs are bipartite. Each conditional field is bounded
    # by the sum of its incident atanh(t); exp(2*sum atanh(t)) is rational.
    v=[]
    for i in range(n):
        r=F(1)
        for x,y,t in edges:
            if i in (x,y):
                r*=(1+t)/(1-t)
        v.append(4*r/(1+r)**2)
    return min(v)/2

GRAPHS=[
 ("independent",4,[],[0,1,2,3]),
 ("path",5,[(0,1,F(1,3)),(1,2,F(1,4)),(2,3,F(2,5)),(3,4,F(1,5))],[1,2,3]),
 ("cycle",6,[(0,1,F(1,4)),(1,2,F(1,3)),(2,5,F(1,5)),(5,4,F(2,7)),(4,3,F(1,4)),(3,0,F(1,6)),(1,4,F(1,5))],[0,2,3,5]),
]
MASKS=[
 [F(1,4),F(1,3),F(2,5),F(1,2)],
 [F(0),F(1,4),F(1),F(2,3)],
 [F(2,3),F(3,4),F(1,5),F(4,5)],
 [F(1),F(1),F(1),F(1)],
]
records=[]
assertions=0
mask_count=0
strict_count=0
for name,n,edges,observed in GRAPHS:
    spins=law(n,edges)
    fullg=[[sum(p*s[i]*s[j] for s,p in spins) for j in range(n)] for i in range(n)]
    eta=finite_eta(n,edges)
    for source_name,coef in [
        ("positive",[F(i+1,n) for i in range(n)]),
        ("signed",[F((-1)**i*(i+1),n) for i in range(n)]),
        ("zero",[F(0)]*n),
    ]:
        ff=mv(fullg,coef)
        varx=dot(coef,ff)
        for pindex,rawpi in enumerate(MASKS):
            origpi=rawpi[:len(observed)]
            active=[k for k,p in enumerate(origpi) if p]
            sites=[observed[k] for k in active]
            pi=[origpi[k] for k in active]
            m=len(sites)
            g=[[fullg[i][j] for j in sites] for i in sites]
            f=[ff[i] for i in sites]
            a=[[(F(i==j)*(1-pi[i])+g[i][j]*pi[j]) for j in range(m)] for i in range(m)]
            u=solve(a,f)
            q=dot(f,[p*x for p,x in zip(pi,u)])
            nu=sum(pi[i]*(1-pi[i])*u[i]**2 for i in range(m))
            gp=[[g[i][j]+(F(i==j)*(1-pi[i])/pi[i]) for j in range(m)] for i in range(m)]
            qgauss=dot(f,solve(gp,f))
            bet=max((sum(pi[i]*g[i][j]**2 for i in range(m) if i!=j) for j in range(m)),default=F(0))
            expected_r2=sum(pi[j]*(1-pi[j])*u[j]**2*sum(pi[i]*g[i][j]**2 for i in range(m) if i!=j) for j in range(m))
            totalq=F(0)
            totalgap=F(0)
            totalr2=F(0)
            trialcross=F(0)
            trialvar=F(0)
            for bits in product((0,1),repeat=m):
                probability=F(1)
                for p,b in zip(pi,bits):
                    probability*=p if b else 1-p
                if not probability:
                    continue
                mask_count+=1
                ids=[i for i,b in enumerate(bits) if b]
                gb=[[g[i][j] for j in ids] for i in ids]
                fb=[f[i] for i in ids]
                ub=[u[i] for i in ids]
                rb=[x-y for x,y in zip(fb,mv(gb,ub))]
                qb=dot(fb,solve(gb,fb))
                gap=dot(rb,solve(gb,rb))
                r2=dot(rb,rb)
                cross=dot(fb,ub)
                tv=dot(ub,mv(gb,ub))
                assert qb-(2*cross-tv)==gap
                assert gap>=0 and gap<=r2/eta
                assertions+=2
                totalq+=probability*qb
                totalgap+=probability*gap
                totalr2+=probability*r2
                trialcross+=probability*cross
                trialvar+=probability*tv
            checks=[
                q==qgauss,
                trialcross==q,
                trialvar==q,
                totalgap==totalq-q,
                totalr2==expected_r2,
                0<=nu<=q<=varx,
                0<=totalgap<=expected_r2/eta,
                expected_r2<=bet*nu,
                totalgap<=bet*q/eta,
            ]
            assert all(checks)
            assertions+=len(checks)
            if totalgap:
                strict_count+=1
            records.append({
                "graph":name,"source":source_name,"mask_profile":pindex,
                "active_sites":m,"eta":str(eta),"beta":str(bet),
                "deterministic_reveal_and_gaussian_q":str(q),
                "all_mask_linear_q":str(totalq),
                "exact_gap":str(totalgap),"exact_residual_square":str(totalr2),
                "sharper_bound":str(bet*nu/eta),
            })
report={
 "status":"PASS",
 "scope":"Exact finite zero-field rational spin law, all masks and full covariance inverses; not a proof of any critical exponent or positive macroscopic amplitude.",
 "graphs":len(GRAPHS),"source_profiles":3,"mask_profiles":len(MASKS),
 "records":len(records),"positive_probability_masks":mask_count,
 "strict_mask_optimization_gaps":strict_count,"exact_assertions":assertions,
 "identities":["SO3 normal equation","SO4 trial moments","SO5 residual square","SO6 complete mask gap","SO7 relative inequality","SO9 matched Gaussian complete energy"],
 "cases":records,
}
target=Path(__file__).with_name("sparse-observation-equivalence-result.json")
target.write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n")
print(json.dumps({k:v for k,v in report.items() if k!="cases"},ensure_ascii=False))

