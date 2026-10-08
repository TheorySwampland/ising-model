"""Actual finite Ising-output quadrature; author exploration, not certified error.

Two Gauss-Hermite orders test numerical stability. This reuses the exact
calibration's finite law implementation and is not an independent check.
"""
from __future__ import annotations
import argparse
import importlib.util
import itertools
import json
from pathlib import Path
import numpy as np


HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("native_exact",HERE/"batch16_native_gain_exact.py")
exact=importlib.util.module_from_spec(spec)
spec.loader.exec_module(exact)


def integrate(states,prob,b,q,masks,t,order):
    n=len(b)
    nodes,weights=np.polynomial.hermite.hermgauss(order)
    indices=np.array(list(itertools.product(range(order),repeat=n)))
    z=np.sqrt(2)*nodes[indices]
    mass=np.prod(weights[indices]/np.sqrt(np.pi),axis=1)
    x=states@b
    raw=np.exp(np.sqrt(t)*(z*np.sqrt(q))@states.T-.5*t*np.sum(q))*prob
    ell=np.sum(raw,axis=1)
    p=raw/ell[:,None]
    mx=p@x; mi=p@states
    c=(p*x)@states-mx[:,None]*mi
    a=np.sum(q*c*c,axis=1)
    g=float(mass@(ell*mx*mx))
    per={}
    for mask in masks:
        selected=[i for i in range(n) if mask>>i&1]
        hard_energy=np.zeros(len(z)); hard_a=np.zeros(len(z))
        keys=[tuple(s[selected]) for s in states]
        for key in sorted(set(keys)):
            ids=np.array([k==key for k in keys])
            r=raw[:,ids]
            group=np.sum(r,axis=1)
            px=r/group[:,None]
            ax=px@x[ids]; ai=px@states[ids]
            ac=(px*x[ids])@states[ids]-ax[:,None]*ai
            hard_energy+=group*ax*ax
            hard_a+=group*np.sum(q*ac*ac,axis=1)
        per[mask]=(float(mass@(hard_energy-ell*mx*mx)),float(mass@(hard_a-ell*a)))
    return g,per


def run():
    fixtures=[x for x in exact.FIXTURES if x[0] in ("edge","chain3","triangle3")]
    rows=[]
    for name,n,edges,b in fixtures:
        exact_rows=[]
        for s in itertools.product((-1,1),repeat=n):
            exact_rows.append((s,sum(v*si for v,si in zip(b,s)),exact.prod(r for i,j,r in edges if s[i]==s[j])))
        base=exact.posterior(exact_rows,b)
        native,_,_=exact.native_masks(n,edges,b,base["cov"],base["varx"])
        states=np.array([s for s,x,w in exact_rows],dtype=float)
        prob=np.array([float(exact.F(w,base["total"])) for s,x,w in exact_rows])
        bf=np.array(b,dtype=float); f=np.array([float(v) for v in base["c"]])
        lam=max(f); rho=1.; q=bf/lam; variance=float(base["varx"])
        a0=float(np.sum(q*f*f))
        masks=sorted(set(native)|{0,(1<<n)-1}|{1<<i for i in range(n)})
        j0={}
        for mask in masks:
            groups={}
            for row in exact_rows:
                key=tuple(row[0][i] for i in range(n) if mask>>i&1)
                groups.setdefault(key,[]).append(row)
            j0[mask]=sum(float(exact.F(sum(r[2] for r in group),base["total"]))*float(exact.posterior(group,b)["mx"])**2 for group in groups.values())
        for t in (.1,.5,1.,2.):
            low=integrate(states,prob,bf,q,masks,t,15)
            high=integrate(states,prob,bf,q,masks,t,25)
            g=high[0]
            candidates=[("set_"+str(mask),j0[mask],high[1][mask],low[1][mask]) for mask in masks]
            nj0=sum(float(p)*j0[m] for m,p in native.items())
            nhi=tuple(sum(float(p)*high[1][m][k] for m,p in native.items()) for k in (0,1))
            nlo=tuple(sum(float(p)*low[1][m][k] for m,p in native.items()) for k in (0,1))
            candidates.append(("original_native",nj0,nhi,nlo))
            for label,start,(j,jp),(jlo,jplo) in candidates:
                err=max(abs(g-low[0]),abs(j-jlo),abs(jp-jplo))
                margins={"exponential_lower":j-np.exp(-2*rho*t)*start,"integrated_upper":start+variance*(rho*t-1+np.exp(-rho*t))-j,"quadratic_A0_upper":start+.5*rho*a0*t*t-j,"differential_lower":jp+2*rho*j,"differential_upper":rho*g-jp}
                assert min(margins.values())>=-(1e-8+50*err),(name,t,label,margins,err)
                rows.append({"graph":name,"record":label,"t":t,"J0":start,"J":j,"Jprime":jp,"g":g,"order15_to25_max_change":err,"margins":{k:float(v) for k,v in margins.items()}})
    return {"status":"PASS within empirical quadrature stability","scope":"Actual Gaussian output density of finite ferromagnetic Ising law; 15/25 Gauss-Hermite comparison is not a rigorous numerical error certificate or critical-scale proof.","implementation_relationship":"Imports the author's exact finite-law helper; not an independent implementation.","counts":{"graphs":3,"strengths_per_graph":4,"record_strength_checks":len(rows)},"max_order_change":max(r["order15_to25_max_change"] for r in rows),"min_margins":{k:min(r["margins"][k] for r in rows) for k in rows[0]["margins"]},"rows":rows}


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--output",type=Path,default=HERE/"batch16_native_gain_quadrature_result.json")
    args=parser.parse_args(); result=run()
    args.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({k:result[k] for k in ("status","counts","max_order_change","min_margins")}))
