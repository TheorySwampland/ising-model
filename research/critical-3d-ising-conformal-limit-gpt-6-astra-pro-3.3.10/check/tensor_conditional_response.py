#!/usr/bin/env python3
"""New exact checks for the projected Q0 tensor; no continuum inference."""
from fractions import Fraction as F
from itertools import product, combinations
from pathlib import Path
import json

zero=(0,0,0)
axes=[(1,0,0),(0,1,0),(0,0,1)]
steps=axes+[tuple(-z for z in e) for e in axes]
def add(x,y): return tuple(a+b for a,b in zip(x,y))
def neg(x): return tuple(-a for a in x)
def scale(n,x): return tuple(n*a for a in x)
def dot(x,y): return sum(a*b for a,b in zip(x,y))
def neighbors(x): return {add(x,e) for e in steps}
def key(u,v): return tuple(sorted((u,v)))
def mul(xs):
    out=F(1)
    for x in xs: out*=x
    return out

geometry=[]
for i,j in combinations(range(3),2):
    ei,ej=axes[i],axes[j]
    off={add(ei,ej):1,neg(add(ei,ej)):1,
         add(ei,neg(ej)):-1,add(neg(ei),ej):-1}
    diag={scale(2,ei):1,scale(-2,ei):1,scale(2,ej):-1,scale(-2,ej):-1}
    for kind,stencil in [("off",off),("diag",diag)]:
        support=neighbors(zero).union(*(neighbors(x) for x in stencil))
        widths=[]
        for direction in (i,j):
            if kind=="off":
                normal=axes[direction]
                def reflect(x,direction=direction):
                    y=list(x);y[direction]*=-1;return tuple(y)
                lag=4
                step=normal
                midpoint=lambda n:n/F(2)
            else:
                normal=add(ei,neg(ej)) if direction==i else add(ei,ej)
                def reflect(x,normal=normal):
                    return add(x,scale(-dot(normal,x),normal))
                lag=3
                step=normal
                midpoint=lambda n:F(n)
            transformed={reflect(x):c for x,c in stencil.items()}
            assert transformed=={x:-c for x,c in stencil.items()}
            assert {reflect(x) for x in support}==support
            width=max(abs(dot(normal,x)) for x in support)
            widths.append(width)
            assert min(dot(normal,add(scale(lag,step),x)) for x in support)>=midpoint(lag)
            assert min(dot(normal,add(scale(lag-1,step),x)) for x in support)<midpoint(lag-1)
        assert widths==([2,2] if kind=="off" else [3,3])
        geometry.append({"kind":kind,"axes":[i+1,j+1],"complete_spin_support":len(support),
                         "normal_widths":widths,"safe_first_negative_lag":lag})

# Tensor factors at true positions, after factoring out the common beta.
a=F(2,7)
def profile(z,i,j):
    if i>j:i,j=j,i
    if (i,j)==(0,0):return 1+z[0]+z[1]*z[2]
    if (i,j)==(1,1):return -2+2*z[1]-z[0]*z[0]
    if (i,j)==(2,2):return -profile(z,0,0)-profile(z,1,1)
    return F(i+j+1,3)+z[i]-2*z[j]+z[(j+1)%3]*z[i]

pair={}
def accumulate(u,v,c):
    p=key(u,v);pair[p]=pair.get(p,F(0))+c
for x in product(range(-3,4),repeat=3):
    for i,ei in enumerate(axes):
        accumulate(add(x,neg(ei)),add(x,ei),-profile(scale(a,x),i,i)/2)
    for i,j in combinations(range(3),2):
        ei,ej=axes[i],axes[j]
        mid=add(x,scale(F(1,2),add(ei,ej)))
        c=profile(scale(a,mid),i,j)
        accumulate(add(x,ei),add(x,ej),c)  # full symmetric tensor, beta factored out
        accumulate(x,add(x,add(ei,ej)),-c)
coefficient_checks=0
for u in product(range(-1,2),repeat=3):
    expected={}
    for i,ei in enumerate(axes):
        for sign in (-1,1):
            v=add(u,scale(2*sign,ei))
            expected[v]=-profile(scale(a,add(u,scale(sign,ei))),i,i)/2
    for i,j in combinations(range(3),2):
        ei,ej=axes[i],axes[j]
        for si,sj in product((-1,1),repeat=2):
            d=add(scale(si,ei),scale(sj,ej));v=add(u,d)
            expected[v]=-si*sj*profile(scale(a,add(u,scale(F(1,2),d))),i,j)
    actual={v if u==v0 else v0:c for (v0,v),c in pair.items() if u in (v0,v)}
    assert actual==expected
    coefficient_checks+=len(expected)
    assert sum(profile(scale(a,u),i,i) for i in range(3))==0

# Genuine 12-vertex NN graph: two complete even stars at distance (1,1,0).
u=zero;v=(1,1,0)
odd=sorted(neighbors(u)|neighbors(v))
assert len(odd)==10
baseq=F(2)  # exp(2 beta); not beta_c.
states=list(product((-1,1),repeat=2))
b=F(1,7)
projection_checks=0
decomposition_checks=0
double_ibp_checks=0
subset_checks=0
first_order_zero_checks=0
for number,values in enumerate(product((-1,1),repeat=len(odd))):
    outside=dict(zip(odd,values))
    hu=sum(outside[y] for y in neighbors(u))
    hv=sum(outside[y] for y in neighbors(v))
    zu,zv=baseq**(hu//2),baseq**(hv//2)
    mu,mv=(zu*zu-1)/(zu*zu+1),(zv*zv-1)/(zv*zv+1)
    vu,vv=1-mu*mu,1-mv*mv
    probs={(su,sv):(1+su*mu)*(1+sv*mv)/4 for su,sv in states}
    assert sum(probs[s]*s[0]*s[1] for s in states)==mu*mv
    projection_checks+=1
    for su,sv in states:
        eta_u,eta_v=su-mu,sv-mv
        assert su*sv-mu*mv==mv*eta_u+mu*eta_v+eta_u*eta_v
        decomposition_checks+=1
    if number%32:
        continue
    for n in range(1,5):
        ff=[F((2,-1,3,-2)[r],r+1) for r in range(n)]
        gg=[F((-1,3,2,-2)[r],r+2) for r in range(n)]
        alpha=[F(r+1,5)+F(values[r],7) for r in range(n)]
        phis={(su,sv):[alpha[r]+b*(ff[r]*su+gg[r]*sv) for r in range(n)]
              for su,sv in states}
        fvals={s:mul(phis[s]) for s in states}
        lhs=sum(probs[(su,sv)]*(su-mu)*(sv-mv)*fvals[(su,sv)] for su,sv in states)
        half=(fvals[(1,1)]-fvals[(1,-1)]-fvals[(-1,1)]+fvals[(-1,-1)])/4
        assert lhs==vu*vv*half
        double_ibp_checks+=1
        rhs=F(0)
        for assignment in product((0,1,2),repeat=n):
            jj=[r for r in range(n) if assignment[r]==1]
            kk=[r for r in range(n) if assignment[r]==2]
            if not jj or not kk:continue
            degree=len(jj)+len(kk)
            coefficient=(-1)**degree*2**(degree-2)*b**degree
            coefficient*=mul(ff[r] for r in jj)*mul(gg[r] for r in kk)
            expectation=sum(probs[(su,sv)]*vu*vv*su**(len(jj)+1)*sv**(len(kk)+1)*
                            mul(phis[(su,sv)][r] for r in range(n) if assignment[r]==0)
                            for su,sv in states)
            rhs+=coefficient*expectation
        assert rhs==lhs
        subset_checks+=1
        if n==1:
            assert lhs==0
            first_order_zero_checks+=1
        # The linear innovation still uses the full field product in its flip.
        lhs_linear=sum(probs[(su,sv)]*(mv*(su-mu)+mu*(sv-mv))*fvals[(su,sv)]
                       for su,sv in states)
        rhs_linear=sum(probs[(su,sv)]*(
            mv*vu*su*(fvals[(su,sv)]-fvals[(-su,sv)])/2+
            mu*vv*sv*(fvals[(su,sv)]-fvals[(su,-sv)])/2)
            for su,sv in states)
        assert lhs_linear==rhs_linear
        assert lhs_linear+lhs==sum(probs[(su,sv)]*(su*sv-mu*mv)*fvals[(su,sv)]
                                  for su,sv in states)

out={
    "status":"PASS",
    "scope":"Exact finite factor/support/contact checks only; reflection covariance and continuum estimates are analytic.",
    "arithmetic":"Fraction throughout; common tensor beta factored out; conditional exp(2 beta)=2.",
    "fixed_stencil_geometry":geometry,
    "true_position_unordered_pair_coefficients":coefficient_checks,
    "finite_NN_graph":{"vertices":12,"even_sites":2,"odd_sites":10,"edges":12},
    "conditional_pair_projection_identities":projection_checks,
    "pointwise_linear_plus_quadratic_decompositions":decomposition_checks,
    "double_Bernoulli_IBP_identities":double_ibp_checks,
    "disjoint_source_subset_expansions":subset_checks,
    "quadratic_innovation_one_field_zero":first_order_zero_checks,
    "single_contact_and_complete_pair_response_checks":subset_checks,
}
Path(__file__).with_suffix(".json").write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps(out,indent=2))

