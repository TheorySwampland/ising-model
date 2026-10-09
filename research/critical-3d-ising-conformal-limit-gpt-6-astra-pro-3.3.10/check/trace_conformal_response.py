"""Exact new-risk checks for trace-conformal-response.md.

No critical simulation. The finite Gaussian checks evaluate the contracted
potential after the analytically justified HS conditional-spin replacement;
they do not infer E[sigma|phi]=tanh(phi) from an arbitrary Gaussian mixture.
"""
from fractions import Fraction as F
from collections import defaultdict
from functools import lru_cache
from itertools import product, combinations
from math import comb, factorial
from pathlib import Path
import json

zero=(0,0,0)
unit=[(1,0,0),(0,1,0),(0,0,1)]
def add(x,y): return tuple(a+b for a,b in zip(x,y))
def neg(x): return tuple(-a for a in x)
def neighbors(x):
    return [add(x,s) for e in unit for s in (e,neg(e))]
def clean(d): return {k:v for k,v in d.items() if v}
def spinpair(x,y): return () if x==y else tuple(sorted((x,y)))
def quadratic(H):
    out=defaultdict(F)
    for (x,y),h in H.items(): out[spinpair(x,y)]+=h/2
    return clean(out)

beta=F(3,7)
seeds=[
 [((0,0,0),0,F(1)),((1,0,0),1,F(-2,3)),((0,1,1),2,F(5,4))],
 [((-1,0,0),2,F(-3)),((0,-1,0),0,F(2,5)),((0,0,1),1,F(7,6)),
  ((1,1,0),2,F(-4,9)),((0,0,0),1,F(1,2))],
]
matrix_coefficients=0
trace_coefficients=0
for edges in seeds:
    ms={(x,i):w for x,i,w in edges}
    M={}
    for x,i,w in edges:
        y=add(x,unit[i])
        M[x,y]=w
        M[y,x]=-w
    H=defaultdict(F)
    for (x,z),w in M.items():
        for y in neighbors(z): H[x,y]+=beta*w
        for y in neighbors(x): H[y,z]-=beta*w
    H=clean(H)
    rows=defaultdict(F)
    for (x,y),w in M.items(): rows[x]+=w
    assert any(rows.values()),"new test must have a nonzero row sum"
    assert all(H.get((y,x),0)==w for (x,y),w in H.items())
    for x in {z for pair in H for z in pair}:
        assert H.get((x,x),0)==2*beta*rows[x]
    out=defaultdict(F)
    for x in product(range(-3,4),repeat=3):
        for i,e in enumerate(unit):
            eii=2*(ms.get((x,i),0)-ms.get((add(x,neg(e)),i),0))
            out[()]+=beta*eii/2
            out[spinpair(add(x,neg(e)),add(x,e))]-=beta*eii/2
        for i,j in combinations(range(3),2):
            ei,ej=unit[i],unit[j]
            eij=(ms.get((add(x,ei),j),0)-ms.get((x,j),0)
                 +ms.get((add(x,ej),i),0)-ms.get((x,i),0))
            out[spinpair(add(x,ei),add(x,ej))]+=beta*eij
            out[spinpair(x,add(add(x,ei),ej))]-=beta*eij
    assert quadratic(H)==clean(out)
    matrix_coefficients+=len(set(quadratic(H))|set(clean(out)))

for weights in [
 {zero:F(1),unit[0]:F(-2,3)},
 {zero:F(-5,7),unit[1]:F(3,2),neg(unit[2]):F(9,4)},
]:
    H=defaultdict(F)
    q=defaultdict(F)
    for x,w in weights.items():
        for e in unit:
            y,z=add(x,e),add(x,neg(e))
            for pair,s in [((y,y),1),((z,z),1),((y,z),-1),((z,y),-1)]:
                H[pair]+=beta*w*s/2
            q[()]+=beta*w/2
            q[spinpair(y,z)]-=beta*w/2
    H=clean(H)
    assert quadratic(H)==clean(q)
    rows=defaultdict(F)
    for (x,y),w in H.items(): rows[x]+=w
    assert all(w==0 for w in rows.values())
    trace_coefficients+=len(q)

# Polynomials in the mesh a with rational coefficients.
def pa(p,q):
    d=defaultdict(F,p)
    for k,v in q.items(): d[k]+=v
    return clean(d)
def ps(p,c): return clean({k:c*v for k,v in p.items()})
def pm(p,q):
    d=defaultdict(F)
    for i,x in p.items():
        for j,y in q.items(): d[i+j]+=x*y
    return clean(d)
def ashift(p,n): return {k+n:v for k,v in p.items()}
def mono_shift(n,z,h):
    if n<0: return {}
    return {k:F(comb(n,k))*z**(n-k)*h**k for k in range(n+1)}
def corrected_shift(n,z,h):
    p=mono_shift(n,z,h)
    if n>=2:
        p=pa(p,ps(ashift(mono_shift(n-2,z,h),2),-F(n*(n-1),24)))
    return p

stencil_checks=0
for n in range(8):
    z=F(3,5)
    d=ashift(pa(corrected_shift(n,z,F(1,2)),
                ps(corrected_shift(n,z,-F(1,2)),-1)),-1)
    assert not any(k<0 and v for k,v in d.items())
    assert d.get(0,0)==(n*z**(n-1) if n else 0)
    assert d.get(1,0)==d.get(2,0)==d.get(3,0)==0
    if n==5: assert d[4]==-F(7,48)
    stencil_checks+=1
    for m in range(5):
        pplus=pm(corrected_shift(n,z,F(1,2)),mono_shift(m,z,F(1)))
        pminus=pm(corrected_shift(n,z,-F(1,2)),mono_shift(m,z,F(-1)))
        src=ps(ashift(pa(pplus,ps(pminus,-1)),-1),F(1,2))
        expected=(m*z**(n+m-1) if m else 0)+(F(n,2)*z**(n+m-1) if n else 0)
        assert src.get(0,0)==expected
        assert not any(k<0 and v for k,v in src.items())
        assert src.get(1,0)==0
        if m==0: assert src.get(2,0)==0
        stencil_checks+=1

# Ten polynomial conformal generators, checked at their actual component centers.
def vf(kind,z):
    typ,b=kind
    if typ=="translation": return b
    if typ=="rotation":
        i,j=b
        out=[F(0)]*3
        out[i]=-z[j];out[j]=z[i]
        return out
    if typ=="dilation": return list(z)
    bz=sum(b[k]*z[k] for k in range(3))
    zz=sum(t*t for t in z)
    return [2*bz*z[i]-zz*b[i] for i in range(3)]
def omega(kind,z):
    typ,b=kind
    return F(1) if typ=="dilation" else (2*sum(b[i]*z[i] for i in range(3)) if typ=="sct" else F(0))
def mvalue(kind,a,x,i):
    z=[a*(F(x[k])+F(k==i,2)) for k in range(3)]
    value=vf(kind,z)[i]
    if kind[0]=="sct": value-=a*a*kind[1][i]/12
    return value/(2*a)
generators=[("translation",e) for e in unit]+[
 ("rotation",(i,j)) for i,j in combinations(range(3),2)]+[
 ("dilation",None)]+[("sct",e) for e in unit]
ckf_checks=0
for kind in generators:
    for a in [F(1,2),F(2,3),F(3,7)]:
        for x in [zero,(1,-2,3),(-2,1,0),(3,2,-1)]:
            z=[a*t for t in x]
            for i,e in enumerate(unit):
                val=2*(mvalue(kind,a,x,i)-mvalue(kind,a,add(x,neg(e)),i))
                assert val==omega(kind,z)
                ckf_checks+=1
            for i,j in combinations(range(3),2):
                val=(mvalue(kind,a,add(x,unit[i]),j)-mvalue(kind,a,x,j)
                     +mvalue(kind,a,add(x,unit[j]),i)-mvalue(kind,a,x,i))
                assert val==0
                ckf_checks+=1

def transpose(a): return [list(x) for x in zip(*a)]
def mul(a,b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
def mv(a,v): return [sum(x*y for x,y in zip(row,v)) for row in a]
def dot(x,y): return sum(a*b for a,b in zip(x,y))
def inv(a):
    n=len(a);q=[list(row)+[F(i==j) for j in range(n)] for i,row in enumerate(a)]
    for j in range(n):
        pivot=next(i for i in range(j,n) if q[i][j])
        q[j],q[pivot]=q[pivot],q[j]
        c=q[j][j];q[j]=[x/c for x in q[j]]
        for i in range(n):
            if i!=j:
                c=q[i][j];q[i]=[x-c*y for x,y in zip(q[i],q[j])]
    return [r[n:] for r in q]
def normal_terms(labels,q):
    if not labels: return [(F(1),())]
    x,*rest=labels
    ans=[(c,(x,)+remain) for c,remain in normal_terms(rest,q)]
    for j,y in enumerate(rest):
        ans.extend([(-q[x][y]*c,remain) for c,remain in normal_terms(rest[:j]+rest[j+1:],q)])
    return ans

# A finite NN square; all rational Gaussian contractions are tested for each spin.
B=[[F(5*(i==j))+F(((i-j)%4 in [1,3]),2) for j in range(4)] for i in range(4)]
C=inv(B)
M=[[F(0) for j in range(4)] for i in range(4)]
M[0][1]=F(2,3);M[1][0]=-F(2,3)
M[1][2]=-F(1,4);M[2][1]=F(1,4)
weights=[F(2),F(-1),F(0),F(1,3)]
D=[[weights[i]*F(i==j) for j in range(4)] for i in range(4)]
Ks=[M,D,[[M[i][j]-F(2,5)*D[i][j] for j in range(4)] for i in range(4)]]
vectors=[[F((i+1)*(r+2)%7-3,r+1) for i in range(4)] for r in range(4)]
lin=[[F(i==j) for i in range(4)] for j in range(4)]+vectors
cov=[[dot(u,mv(C,v)) for v in lin] for u in lin]
q=[[dot(v,mv(C,w)) for w in vectors] for v in vectors]
subs=[tuple(s) for n in range(5) for s in combinations(range(4),n)]
gaussian_checks=0
for K in Ks:
    KB=mul(K,B);BKt=mul(B,transpose(K))
    L=[[KB[i][j]+BKt[i][j] for j in range(4)] for i in range(4)]
    trK=sum(K[i][i] for i in range(4))
    CK=mul(C,K);KtC=mul(transpose(K),C)
    pairmat=[[CK[i][j]+KtC[i][j] for j in range(4)] for i in range(4)]
    g=[mv(mul(BKt,C),v) for v in vectors]
    pair=[[dot(v,mv(pairmat,w)) for w in vectors] for v in vectors]
    for sig in product([-1,1],repeat=4):
        means=[dot(row,sig) for row in lin]
        @lru_cache(None)
        def moment(labels):
            if not labels: return F(1)
            first,*rest=labels
            ans=means[first]*moment(tuple(rest))
            for j,other in enumerate(rest):
                ans+=cov[first][other]*moment(tuple(rest[:j]+rest[j+1:]))
            return ans
        ss={s:__import__("functools").reduce(lambda x,r:x*dot(vectors[r],sig),s,F(1)) for s in subs}
        vrow=mv(transpose(KB),sig)
        raw={}
        for s in subs:
            labs=tuple(4+r for r in s)
            quadratic_part=sum(L[i][j]*moment(tuple(sorted((i,j)+labs)))/2
                               for i in range(4) for j in range(4))
            potential_part=sum(vrow[i]*moment(tuple(sorted((i,)+labs))) for i in range(4))
            raw[s]=quadratic_part-trK*moment(labs)-potential_part
        for s in subs:
            lhs=sum(c*raw[rem] for c,rem in normal_terms(list(s),q))
            rhs=sum(dot(sig,g[r])*ss[tuple(x for x in s if x!=r)] for r in s)
            rhs+=sum(pair[r][t]*ss[tuple(x for x in s if x not in (r,t))]
                     for r,t in combinations(s,2))
            assert lhs==rhs,(K,sig,s,lhs,rhs)
            gaussian_checks+=1
assert sum(weights)!=0

result={
 "status":"passed",
 "scope":"Exact finite matrices, polynomial stencils and conditional Gaussian contractions; no critical scaling inference.",
 "nonconservative_NN_matrix_cases":len(seeds),
 "exact_spin_polynomial_coefficients":matrix_coefficients,
 "trace_squared_difference_coefficients":trace_coefficients,
 "corrected_scalar_and_half_density_polynomial_checks":stencil_checks,
 "actual_center_conformal_stencil_checks":ckf_checks,
 "gaussian_score_normal_product_checks":gaussian_checks,
 "gaussian_matrix_cases":"Non-row-zero M, nonzero-trace D, and K=M-(2/5)D on a finite NN square.",
 "external_label_count":4,
 "missing_trace_constant_witness":str(sum(weights)),
 "fourth_order_diagonal_error_witness":"v(z)=z^5: coefficient -7/48 of a^4",
}
dest=Path(__file__).with_suffix(".json")
dest.write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n")
print(json.dumps(result,ensure_ascii=False))

