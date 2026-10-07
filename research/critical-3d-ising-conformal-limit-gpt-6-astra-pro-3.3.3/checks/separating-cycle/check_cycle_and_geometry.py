"""Independent exact checks for EP, not a current-occupation truncation."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json

def kernel_cycle(n,t):
    """Sum every 0/positive-even/odd class, with exact color-count prefactor."""
    E=2*t*t/(1-t*t); O=2*t/(1-t*t)
    out={():F(0)}
    for states in product(range(3),repeat=n):
        if states.count(0)>1: continue
        bd=[0]*n; w=F(1,2**(n-1))
        for j,s in enumerate(states):
            if s==0: continue
            w*=E if s==1 else O
            if s==2: bd[j]^=1; bd[(j+1)%n]^=1
        key=tuple(i for i,b in enumerate(bd) if b)
        out[key]=out.get(key,F(0))+w
    return out

def closed(n,d,t):
    A=t*t/(1-t*t); r=1/t
    return A**(n-1)*((d+2*A)*r**(n-d)+(n-d+2*A)*r**d)

def geometric(R,comb):
    k=int(R**.25)
    while (k+1)**4<=R:k+=1
    while k**4>R:k-=1
    assert k>=3
    S={(0,x,y) for x in range(k+1) for y in range(k+1) if x in (0,k) or y in (0,k)}
    S|={(x,0,0) for x in range(-4*R,4*R+1)}
    ell=(4*R-1)//3
    if comb:S|={(s*3*j,1,0) for s in (-1,1) for j in range(1,ell+1)}
    edges=[]; degrees={}
    for v in S:
        degree=0
        for ax in range(3):
            for sign in (-1,1):
                w=list(v);w[ax]+=sign;w=tuple(w)
                if w in S:
                    degree+=1
                    if v<w:edges.append((v,w))
        degrees[v]=degree
    n=4*k;m=8*R+(2*ell if comb else 0)
    assert len(S)==len(edges)==m+n
    assert sum(v[0]==0 for v in S)==n
    assert sum(d>=3 for d in degrees.values())==(1+2*ell if comb else 1)
    assert sum(6-d for d in degrees.values())==4*(m+n)
    return {'R':R,'comb':comb,'cycle_edges':n,'tree_edges':m,'vertices':len(S),
            'branch_vertices':sum(d>=3 for d in degrees.values()),
            'crossing_edges':sum(6-d for d in degrees.values())}

checks=[]
for t in (F(1,7),F(2,5),F(7,8)):
    for n in range(4,9):
        out=kernel_cycle(n,t)
        for a in range(n):
            for b in range(n):
                key=() if a==b else tuple(sorted((a,b)))
                assert out[key]==closed(n,(b-a)%n,t)
        A=t*t/(1-t*t)
        row=sum(closed(n,d,t) for d in range(n))/closed(n,0,t)
        formula=1+2*sum((F(j)+2*A)*t**j for j in range(1,n))/(n*t**n+2*A*(1+t**n))
        assert row==formula
        assert 1<=row<=(1+t)**2/(t*(1-t))
        checks.append({'t':str(t),'cycle_length':n,'entries':n*n})
out={'exact_cycle_checks':checks,'total_entries':sum(x['entries'] for x in checks),
     'geometry':[geometric(R,c) for R in (81,100,256) for c in (False,True)]}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'exact_entries':out['total_entries'],'geometry_cases':len(out['geometry']),'result':'all exact assertions pass'}))
