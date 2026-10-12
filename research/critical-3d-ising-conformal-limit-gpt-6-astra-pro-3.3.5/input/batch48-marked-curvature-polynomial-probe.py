"""Exact rational polynomial diagnostic, not a general switching proof.

Every present coupling is J=log(2), so normalized finite spin weights are
rational. This program forms the cleared one-coordinate curvature numerator.
Negative coefficients are only obstructions to coefficientwise positivity;
they are not counterexamples to positivity at positive field variables.
"""
from fractions import Fraction as F
from itertools import product, combinations
from pathlib import Path
import json

BASE=Path('/workspace/scratch/d781838df207/actual_average_research')
def padd(a,b,mult=F(1)):
    out=dict(a)
    for k,v in b.items():
        out[k]=out.get(k,F(0))+mult*v
        if not out[k]: del out[k]
    return out
def pmul(a,b):
    out={}
    for k,v in a.items():
        for l,w in b.items():
            s=tuple(x+y for x,y in zip(k,l))
            out[s]=out.get(s,F(0))+v*w
    return {k:v for k,v in out.items() if v}
def pscale(a,s):
    return {k:s*v for k,v in a.items() if s*v}
def pshift(a,shift):
    return {tuple(x+y for x,y in zip(k,shift)):v for k,v in a.items()}
def spin_records(n,edges,mask):
    ids=[j for j in range(n) if mask & (1<<j)]
    out=[]
    for vals in product((-1,1),repeat=len(ids)):
        s=[0]*n
        for j,v in zip(ids,vals): s[j]=v
        weight=F(2)**sum(s[a]*s[b] for a,b in edges)/F(2)**len(ids)
        out.append((s,weight))
    return out
def analyze(n,edges):
    full=(1<<n)-1
    records={m:spin_records(n,edges,m) for m in range(full+1)}
    Z={m:sum((w for s,w in rec),F(0)) for m,rec in records.items()}
    N={m:[[sum((w*s[a]*s[b] for s,w in rec),F(0))
           for b in range(n)] for a in range(n)] for m,rec in records.items()}
    W={}
    for m in sorted(records,key=int.bit_count):
        mat=[[Z[m]*N[m][a][b] for b in range(n)] for a in range(n)]
        sub=(m-1)&m
        while sub:
            for a in range(n):
                for b in range(n): mat[a][b]-=W[sub][a][b]*Z[m^sub]**2
            sub=(sub-1)&m
        assert all(v>=0 for row in mat for v in row)
        W[m]=mat
    G={m:[[N[m][a][b]/Z[m] for b in range(n)] for a in range(n)] for m in records}
    report=dict(n=n,edges=edges,source=[1]*n,checked_B=0,checked_upsets=0,
                coefficient_obstruction=None)
    for i in range(n):
        other=[j for j in range(n) if j!=i]
        def polynomial(m, value=None):
            out={}
            for s,w in records[m]:
                if value is not None and s[i]!=value: continue
                e=tuple(int(s[j]==1) for j in other)
                out[e]=out.get(e,F(0))+w
            return out
        A=polynomial(full,-1); B=polynomial(full,1)
        AB=pmul(A,B)
        base={}
        for C in range(1,full+1):
            D=full^C
            shift=tuple(int(bool(C&(1<<j))) for j in other)
            if C&(1<<i):
                pd=polynomial(D)
                base[C]=pshift(pmul(pmul(pd,pd),AB),shift)
            else:
                a=polynomial(D,-1); b=polynomial(D,1)
                diff=padd(pmul(a,B),pmul(A,b),F(-1))
                base[C]=pscale(pshift(pmul(diff,diff),shift),F(-1))
        for k in range(n):
            polys={C:pscale(base[C],sum((W[C][x][k] for x in range(n)),F(0)))
                   for C in base if C&(1<<k)}
            for u in range(n):
                for v in range(u,n):
                    total={}
                    for C,p in polys.items():
                        phi=G[full][u][v]-G[full^C][u][v]
                        total=padd(total,p,phi)
                    report['checked_B']+=1
                    neg=[(e,a) for e,a in total.items() if a<0]
                    if neg and report['coefficient_obstruction'] is None:
                        e,a=min(neg,key=lambda x:x[1])
                        report['coefficient_obstruction']=dict(
                            kind='B_entry',root=k,update=i,entry=[u,v],
                            other_indices=other,exponents=list(e),coefficient=str(a))
            masks=list(polys)
            for bits in range(1<<len(masks)):
                upset=[m for z,m in enumerate(masks) if bits&(1<<z)]
                upset_set=set(upset)
                if not all((C|(1<<j)) in upset_set for C in upset for j in range(n)):
                    continue
                total={}
                for C in upset: total=padd(total,polys[C])
                report['checked_upsets']+=1
                neg=[(e,a) for e,a in total.items() if a<0]
                if neg and report['coefficient_obstruction'] is None:
                    e,a=min(neg,key=lambda x:x[1])
                    report['coefficient_obstruction']=dict(
                        kind='upset',root=k,update=i,upset=upset,
                        other_indices=other,exponents=list(e),coefficient=str(a))
    return report

def main():
    cases=[(3,[(0,1),(1,2),(2,0)]),
           (4,[(0,1),(1,2),(2,3),(3,0)]),
           (4,list(combinations(range(4),2)))]
    reports=[]
    for n,edges in cases:
        r=analyze(n,edges); reports.append(r)
        print(json.dumps(r),flush=True)
    (BASE/'marked-curvature-polynomial-diagnostic.json').write_text(
        json.dumps(dict(status='exact rational finite coefficient diagnostic, no general theorem',
                        reports=reports),indent=2)+'\n')
if __name__=='__main__': main()
