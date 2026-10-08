from pathlib import Path
from itertools import product
from fractions import Fraction as F
import json, hashlib

BASE=Path(__file__).resolve().parent
checks=[]
for w, minL in [(1,2),(3,4)]:
    for L in range(minL,9):
        for m in range(2,5):
            M=m*L
            C=set(product(range(w,M),repeat=3))
            fine={x for x in C if all(z%L>=w for z in x)}
            T=C-fine
            inner=set(product(range(w+1,M-1),repeat=3))
            if w==1:
                centers={x for x in inner if sum(z%L==0 for z in x)>=2}
                a,b=M-3,m-1
                expected=3*b*b*(a-b)+b**3
            else:
                centers={x for x in inner if any(z%L==1 for z in x)}
                a,b=M-5,m-1
                expected=a**3-(a-b)**3
            assert len(centers)==expected
            for x in centers:
                assert x in T
                for i,d in product(range(3),[-1,1]):
                    y=list(x); y[i]+=d
                    assert tuple(y) in T
            parity=[{x for x in centers if sum(x)%2==p} for p in [0,1]]
            D=max(parity,key=len)
            assert 2*len(D)>=expected
            assert all(sum(abs(x[i]-y[i]) for i in range(3))!=1
                       for x in D for y in D if x!=y)
            # beta=0 mean conditional innovation; |u|_2=1.
            def v(r): return r*r*(r+1)
            gain=v(M-w)-m**3*v(L-w)
            assert gain>=expected
            checks.append(dict(w=w,L=L,m=m,centers=expected,
                               largest_parity=len(D),beta0_mean_gain=gain))
for L in range(2,100):
    thin=F(1,L**2)-F(11,7*L**3)
    d=F(3,4*L**2)-F(11,8*L**3)
    assert thin-(F(1,(2*L)**2)-F(11,7*(2*L)**3))==d
    assert F((L-1)**2,L**2)+thin<=1
    assert thin>0
for L in range(4,100):
    thick=F(3,L)-F(11,L**2)+F(13,L**3)
    d=F(3,2*L)-F(33,4*L**2)+F(91,8*L**3)
    assert thick-(F(3,2*L)-F(11,(2*L)**2)+F(13,(2*L)**3))==d
    assert F((L-3)**2*(L-2),L**3)+thick<=1
    assert thick>0
out={"scope":"Exact geometry and rational arithmetic; no critical simulation, no spin enumeration.",
     "geometry_cases":len(checks),"thin_tail_cases":98,"thick_tail_cases":96,
     "checks":checks,"passed":True}
path=BASE/"boundary_recovery_check.json"
path.write_text(json.dumps(out,ensure_ascii=False,indent=2)+"\n")
print(json.dumps({k:v for k,v in out.items() if k!="checks"}))

