"""Exploration only: exact spin sums, random nonnegative probes, no current cutoff."""

import itertools
import json
from pathlib import Path

import numpy as np


def setup(vertices, beta):
    vertices = list(vertices)
    n = len(vertices)
    spins = np.array(list(itertools.product([-1., 1.], repeat=n)))
    energy = np.zeros(len(spins))
    for i in range(n):
        for j in range(i):
            if sum(abs(a-b) for a,b in zip(vertices[i],vertices[j])) == 1:
                energy += beta*spins[:,i]*spins[:,j]
    z = np.exp(energy-energy.max()).sum()
    weights = np.exp(energy-energy.max())/z
    logz = float(np.log(z)+energy.max())
    return spins, energy, weights, logz


def evaluate(model, f, ts):
    s,e,p,z=model
    x=s@f
    v=float(p@(x*x))
    k=float(p@(x**4)-3*v*v)
    ls=[]
    for t in ts:
        a=e+t*x
        ls.append(float(a.max()+np.log(np.exp(a-a.max()).sum())-z))
    return v,k,np.array(ls)


def run():
    rng=np.random.default_rng(88731)
    ts=np.array([.05,.15,.4,1.,2.,5.,10.,25.])
    graphs=[("square",list(itertools.product(range(2),range(2),[0]))),
            ("rectangle_2x3",list(itertools.product(range(2),range(3),[0]))),
            ("cube",list(itertools.product(range(2),range(2),range(2)))),
            ("square_3x3",list(itertools.product(range(3),range(3),[0])))]
    tested=0
    best=-float('inf')
    best_record=None
    for name,V in graphs:
        n=len(V)
        for root in [0,n//2]:
            D=[i for i in range(n) if i!=root]
            for beta in [.08,.22,.45,.9,1.8,3.]:
                MH=setup(V,beta);MD=setup([V[i] for i in D],beta)
                for trial in range(600):
                    f=np.exp(rng.uniform(-7,2,n))
                    f[rng.random(n)<.35]=0
                    if trial%2==0:f[root]=0
                    if f.max()==0:continue
                    f/=f.max()
                    vH,kH,lH=evaluate(MH,f,ts)
                    vD,kD,lD=evaluate(MD,f[D],ts)
                    delta=vH-vD
                    gaps=lH-lD-ts*ts*delta/2
                    tested+=len(ts)
                    a=int(gaps.argmax())
                    rec=dict(graph=name,vertices=V,root=root,beta=beta,
                             f=f.tolist(),delta=delta,k4_difference=kH-kD,
                             t=float(ts[a]),gap=float(gaps[a]))
                    if gaps[a]>best:
                        best=float(gaps[a]);best_record=rec
                    if gaps[a]>1e-9 or kH-kD>1e-8:
                        ans=dict(status="candidate",tested=tested,**rec)
                        print(json.dumps(ans,indent=2),flush=True)
                        return ans
        print(json.dumps(dict(completed=name,tested=tested,best=best_record)),flush=True)
    ans=dict(status="no_candidate",tested=tested,best=best_record)
    print(json.dumps(ans,indent=2),flush=True)
    return ans


if __name__=="__main__":
    result=run()
    Path(__file__).with_name("explore_laplace_random_probes_result.json").write_text(json.dumps(result,indent=2)+"\n")
