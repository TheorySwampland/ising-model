"""Exact finite Gaussian algebra for gaussian-loop-bridge.md.

The matrix geometry is a genuine free 2x2x2 NN cube with one oriented face.
The conditional Gaussian identities are checked for every spin configuration.
For the cumulant algebra an explicitly rational correlated spin mixture is used;
it is not asserted to be the HS joint Gibbs law for the chosen rational B.
The exact Ising conditional identity E[sigma|phi]=tanh(phi) is proved analytically.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product, combinations
from math import factorial
from pathlib import Path
import json

def transpose(a):
    return [list(x) for x in zip(*a)]
def mul(a,b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
def mv(a,v):
    return [sum(x*y for x,y in zip(row,v)) for row in a]
def dot(v,w):
    return sum(x*y for x,y in zip(v,w))
def inv(a):
    n=len(a)
    q=[list(row)+[F(i==j) for j in range(n)] for i,row in enumerate(a)]
    for j in range(n):
        pivot=next(i for i in range(j,n) if q[i][j])
        q[j],q[pivot]=q[pivot],q[j]
        c=q[j][j]
        q[j]=[x/c for x in q[j]]
        for i in range(n):
            if i!=j:
                c=q[i][j]
                q[i]=[x-c*y for x,y in zip(q[i],q[j])]
    return [row[n:] for row in q]
def partitions(items):
    if not items:
        yield []
        return
    first,*rest=items
    for p in partitions(rest):
        yield [(first,)]+p
        for i in range(len(p)):
            yield p[:i]+[(first,)+p[i]]+p[i+1:]
def subsets(items):
    return [tuple(c) for n in range(len(items)+1) for c in combinations(items,n)]
def normal_terms(labels,q):
    if not labels:
        return [(F(1),())]
    x,*rest=labels
    ans=[(c,(x,)+remain) for c,remain in normal_terms(rest,q)]
    for j,y in enumerate(rest):
        tail=rest[:j]+rest[j+1:]
        ans += [(-q[x][y]*c,remain) for c,remain in normal_terms(tail,q)]
    return ans

sites=list(product(range(2),repeat=3))
size=len(sites)
adj=[[F(sum(abs(x-y) for x,y in zip(u,v))==1) for v in sites] for u in sites]
B=[[adj[i][j]+7*F(i==j) for j in range(size)] for i in range(size)]
C=inv(B)
face=[sites.index(p) for p in [(0,0,0),(1,0,0),(1,1,0),(0,1,0)]]
M=[[F(0) for _ in sites] for _ in sites]
for k,x in enumerate(face):
    y=face[(k+1)%4]
    M[x][y]+=1
    M[y][x]-=1
MB=mul(M,B)
BM=mul(B,M)
H=[[MB[i][j]-BM[i][j] for j in range(size)] for i in range(size)]
CH=mul(C,H)
CHC=mul(CH,C)
CM=mul(C,M)
MC=mul(M,C)
assert all(sum(row)==0 for row in M)
assert H==transpose(H)
assert all(H[i][i]==0 for i in range(size))
assert sum(CH[i][i] for i in range(size))==0
assert all(CHC[i][j]==CM[i][j]-MC[i][j] for i in range(size) for j in range(size))
vectors=[[F(((i+2)*(r+3)+i*i+2*r)%11-5, r+2) for i in range(size)] for r in range(4)]
Cv=[mv(C,v) for v in vectors]
HCv=[mv(H,v) for v in Cv]
Mv=[mv(M,v) for v in vectors]
q=[[dot(vectors[r],Cv[s]) for s in range(4)] for r in range(4)]
contacts=[[dot(Cv[r],mv(H,Cv[s])) for s in range(4)] for r in range(4)]
all_sub=subsets(list(range(4)))
# Variables 0..7 are psi coordinates; 8..11 are their four linear smears.
lin=[[F(i==j) for i in range(size)] for j in range(size)]+vectors
cov=[[dot(u,mv(C,v)) for v in lin] for u in lin]
entries=[(i,j,H[i][j]/2) for i in range(size) for j in range(size) if H[i][j]]
tr=F(0)
for i in range(size):
    for j in range(size):
        tr+=C[i][j]*H[j][i]/2

Z=F(0)
sum_aux={s:F(0) for s in all_sub}
sum_aq={s:F(0) for s in all_sub}
sum_spin={s:F(0) for s in all_sub}
sum_sq={s:F(0) for s in all_sub}
sum_x=[{s:F(0) for s in all_sub} for _ in range(4)]
normal_checks=potential_checks=0
witness=None
for sig in product([-1,1],repeat=size):
    # A positive rational correlated calibration; no claim of matching B's Gibbs beta.
    aligned=sum(sig[i]==sig[j] for i in range(size) for j in range(i) if adj[i][j])
    w=F(2**aligned)
    Z+=w
    means=[dot(row,sig) for row in lin]
    @lru_cache(None)
    def moment(labels):
        if not labels:
            return F(1)
        first=labels[0]
        rest=labels[1:]
        ans=means[first]*moment(rest)
        for j,other in enumerate(rest):
            ans+=cov[first][other]*moment(rest[:j]+rest[j+1:])
        return ans
    mu=[dot(sig,v) for v in vectors]
    bare=dot(sig,mv(H,sig))/2
    X=[dot(sig,v) for v in HCv]
    drift=[dot(sig,v) for v in Mv]
    assert dot(sig,mv(MB,sig))==bare
    sm={}
    for s in all_sub:
        val=F(1)
        for r in s: val*=mu[r]
        sm[s]=val
    aux={s:moment(tuple(size+r for r in s)) for s in all_sub}
    aq={}
    vp={}
    row=mv(transpose(MB),sig)
    for s in all_sub:
        labs=tuple(size+r for r in s)
        aq[s]=sum(c*moment(tuple(sorted((i,j)+labs))) for i,j,c in entries)-tr*aux[s]
        vp[s]=sum(row[i]*moment(tuple(sorted((i,)+labs))) for i in range(size))
    for s in all_sub:
        norm=sum(c*aq[rem] for c,rem in normal_terms(list(s),q))
        right=bare*sm[s]
        for r in s:
            right+=X[r]*sm[tuple(x for x in s if x!=r)]
        for r,t in combinations(s,2):
            right+=contacts[r][t]*sm[tuple(x for x in s if x not in (r,t))]
        assert norm==right,(sig,s,norm,right)
        normal_checks+=1
        normv=sum(c*vp[rem] for c,rem in normal_terms(list(s),q))
        rightv=bare*sm[s]+sum(drift[r]*sm[tuple(x for x in s if x!=r)] for r in s)
        assert normv==rightv,(sig,s)
        potential_checks+=1
        sum_aux[s]+=w*aux[s]
        sum_aq[s]+=w*aq[s]
        sum_spin[s]+=w*sm[s]
        sum_sq[s]+=w*bare*sm[s]
        for r in range(4): sum_x[r][s]+=w*X[r]*sm[s]
    if witness is None and any(X):
        witness={"spins":sig,"quadratic":str(bare),"one_leg":[str(x) for x in X],"two_leg":str(contacts[0][1])}

def cumulant(s,base,insert):
    # Distinguished inserted variable is -1, and each source label is unique.
    ans=F(0)
    for p in partitions([-1]+list(s)):
        term=F((-1)**(len(p)-1)*factorial(len(p)-1))
        for block in p:
            key=tuple(sorted(x for x in block if x!=-1))
            term*= (insert if -1 in block else base)[key]/Z
        ans+=term
    return ans
connected_checks=0
nonzero_connected=[]
for s in all_sub:
    if not s: continue
    lhs=cumulant(s,sum_aux,sum_aq)-cumulant(s,sum_spin,sum_sq)
    rhs=F(0)
    for r in s:
        rhs+=cumulant(tuple(x for x in s if x!=r),sum_spin,sum_x[r])
    if len(s)==2: rhs+=contacts[s[0]][s[1]]
    assert lhs==rhs,(s,lhs,rhs)
    connected_checks+=1
    if lhs: nonzero_connected.append({"labels":s,"difference":str(lhs)})
result={
 "status":"passed",
 "scope":"Exact finite Gaussian algebra; original Ising HS conditional law established analytically, not inferred from this calibration.",
 "matrix_geometry":"Free 2x2x2 NN cube; one oriented elementary plaquette; B=7I+N.",
 "spin_configurations":256,
 "normal_product_checks":normal_checks,
 "potential_after_conditional_spin_replacement_checks":potential_checks,
 "connected_cumulant_checks":connected_checks,
 "commutator_matrix_entries_checked":size*size,
 "maximum_external_source_count":4,
 "nonzero_witness":witness,
 "nonzero_connected_examples":nonzero_connected[:3],
}
dest=Path(__file__).with_suffix(".json")
dest.write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n")
print(json.dumps({k:v for k,v in result.items() if k not in ("nonzero_witness","nonzero_connected_examples")},ensure_ascii=False))

