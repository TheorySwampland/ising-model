"""Exact finite-law calibration for TE8--TE15 and TE22.

Use rational tanh couplings and integer configuration weights; no floating
arithmetic enters an assertion. This does not test SQ asymptotics or prove a
universal sign of the cubic half-jump contrast.
"""
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path
import hashlib
import json

def solve(a,b):
    m=[list(row)+[v] for row,v in zip(a,b)]
    n=len(b)
    for j in range(n):
        p=next(i for i in range(j,n) if m[i][j])
        m[j],m[p]=m[p],m[j]
        z=m[j][j]
        m[j]=[v/z for v in m[j]]
        for i in range(n):
            if i!=j:
                z=m[i][j]
                m[i]=[v-z*w for v,w in zip(m[i],m[j])]
    return [m[i][-1] for i in range(n)]

def law(n,edges,removed=frozenset()):
    spins=list(product((-1,1),repeat=n))
    weights=[]
    for sig in spins:
        v=1
        for i,j,t in edges:
            if i not in removed and j not in removed:
                v*=t.denominator+t.numerator*sig[i]*sig[j]
        weights.append(v)
    z=sum(weights)
    moments=[]
    for mask in range(1<<n):
        numer=0
        for sig,v in zip(spins,weights):
            sign=1
            for i in range(n):
                if mask>>i&1:
                    sign*=sig[i]
            numer+=v*sign
        moments.append(Q(numer,z))
    return spins,weights,z,moments

def moment(mm,*labels):
    mask=0
    for i in labels:
        mask^=1<<i
    return mm[mask]

def fourth(mm,x,i,j,k):
    return (moment(mm,x,i)*moment(mm,j,k)
            +moment(mm,x,j)*moment(mm,i,k)
            +moment(mm,x,k)*moment(mm,i,j)
            -moment(mm,x,i,j,k))

models=[]
models.append(("independent4",4,[]))
models.append(("star4_uniform",4,[(0,i,Q(1,3)) for i in range(1,4)]))
models.append(("star4_varied",4,[(0,1,Q(1,5)),(0,2,Q(1,2)),(0,3,Q(2,3))]))
models.append(("chain5",5,[(i,i+1,Q(i+1,i+3)) for i in range(4)]))
models.append(("cycle4",4,[(i,(i+1)%4,Q(1,3)) for i in range(4)]))
models.append(("complete5",5,[(i,j,Q((i+j)%3+1,5)) for i,j in combinations(range(5),2)]))
cube=[(i,j) for i,j in combinations(range(8),2) if (i^j).bit_count()==1]
models.append(("cube8",8,[(i,j,Q(1,3)) for i,j in cube]))
models.append(("cube8_varied",8,[(i,j,Q(1+(i+j)%3,5)) for i,j in cube]))
models.append(("bipartite6",6,[(i,j,Q(1+(i+j)%2,4)) for i in range(3) for j in range(3,6)]))

counts=dict(models=0,source_choices=0,distinct_triples=0,oriented_backgrounds=0,
            repeated_fourth_identities=0,weighted_energy_identities=0)
out=[]
min_b_gap=None
max_deleted_gap=None
max_h=None
nonzero_contrasts=0
for name,n,edges in models:
    spins,weights,norm,mm=law(n,edges)
    G=[[moment(mm,i,j) for j in range(n)] for i in range(n)]
    deleted={}
    for S in combinations(range(n),2):
        deleted[S]=law(n,edges,frozenset(S))[3]
    for x,i,j,k in product(range(n),repeat=4):
        uu=fourth(mm,x,i,j,k)
        assert uu>=0
        if x==i:
            assert uu==2*G[i][j]*G[i][k]
            counts["repeated_fourth_identities"]+=1
    for source_id in range(2):
        w=([Q(1)]+[Q(0)]*(n-1) if source_id==0
           else [Q(i+1,n+1) for i in range(n)])
        F=[sum(w[x]*G[x][i] for x in range(n)) for i in range(n)]
        V=sum(w[i]*F[i] for i in range(n))
        W=sum(w)
        lam=max(F)
        assert V>0 and W>0 and lam>0
        X=[sum(w[i]*sig[i] for i in range(n)) for sig in spins]
        K=Q(0)
        right=Q(0)
        source_count=0
        for T in combinations(range(n),3):
            GT=[[G[i][j] for j in T] for i in T]
            b=solve(GT,[F[i] for i in T])
            t=[G[T[1]][T[2]],G[T[0]][T[2]],G[T[0]][T[1]]]
            c=solve(GT,t)
            rho=1-sum(t[i]*c[i] for i in range(3))
            assert rho>0
            U=sum(w[x]*fourth(mm,x,*T) for x in range(n))
            corr=2*sum(b[a]*G[T[a]][T[(a+1)%3]]*G[T[a]][T[(a+2)%3]]
                       for a in range(3))
            h=-U+corr
            h_direct=sum(Q(v,norm)*xx*
                         (sig[T[0]]*sig[T[1]]*sig[T[2]]
                          -sum(c[a]*sig[T[a]] for a in range(3)))
                         for sig,v,xx in zip(spins,weights,X))
            assert h==h_direct
            assert corr>=0
            full={}
            for sig,v,xx in zip(spins,weights,X):
                key=tuple(sig[i] for i in T)
                z,m=full.get(key,(0,Q(0)))
                full[key]=(z+v,m+v*xx)
            gain=Q(0)
            for key,(z,m) in full.items():
                residual=m/z-sum(b[a]*key[a] for a in range(3))
                gain+=Q(z,norm)*residual*residual
            assert gain==h*h/rho
            for a,i in enumerate(T):
                j,k=sorted(set(T)-{i})
                cond={}
                for sig,v,xx in zip(spins,weights,X):
                    key=(sig[j],sig[k])
                    entry=cond.setdefault(key,dict(z=0,x=Q(0),i=0,xi=Q(0),
                                                   zp=0,xp=Q(0),zm=0,xm=Q(0)))
                    entry["z"]+=v
                    entry["x"]+=v*xx
                    entry["i"]+=v*sig[i]
                    entry["xi"]+=v*xx*sig[i]
                    sign="p" if sig[i]==1 else "m"
                    entry["z"+sign]+=v
                    entry["x"+sign]+=v*xx
                var_mean=Q(0)
                cov_mean=Q(0)
                dd={1:Q(0),-1:Q(0)}
                aa={}
                gd=deleted[(j,k)]
                Fdel=sum(w[x]*moment(gd,x,i) for x in range(n) if x not in (j,k))
                for key,e in cond.items():
                    prob=Q(e["z"],norm)
                    mi=Q(e["i"],e["z"])
                    vx=1-mi*mi
                    cov=e["xi"]/e["z"]-(e["x"]/e["z"])*mi
                    slope=(e["xp"]/e["zp"]-e["xm"]/e["zm"])/2
                    assert cov==vx*slope
                    assert w[i]<=slope<=Fdel<=F[i]
                    tau=key[0]*key[1]
                    if tau in aa:
                        assert aa[tau]==slope
                    aa[tau]=slope
                    dd[tau]+=prob*vx
                    var_mean+=prob*vx
                    cov_mean+=prob*cov
                assert b[a]==cov_mean/var_mean
                assert w[i]<=b[a]<=Fdel<=F[i]
                p,q,s=G[i][j],G[i][k],G[j][k]
                for tau in (1,-1):
                    m=(p+tau*q)/(1+tau*s)
                    assert dd[tau]==(1+tau*s)*(1-m*m)/2
                dp,dm=dd[1],dd[-1]
                d=dp+dm
                difference=aa[1]-aa[-1]
                assert rho==4*dp*dm/d
                assert h==rho*difference/2
                assert gain==dp*dm/d*difference*difference
                if difference:
                    nonzero_contrasts+=1
                counts["oriented_backgrounds"]+=1
                bgap=b[a]-w[i]
                dgap=b[a]-Fdel
                min_b_gap=bgap if min_b_gap is None else min(min_b_gap,bgap)
                max_deleted_gap=dgap if max_deleted_gap is None else max(max_deleted_gap,dgap)
            max_h=h if max_h is None else max(max_h,h)
            wp=w[T[0]]*w[T[1]]*w[T[2]]
            K+=wp*gain/(lam**3*V)
            Z=W*U/lam**2
            C=W*corr/lam**2
            right+=6*wp/W**3*(Z-C)**2/rho
            counts["distinct_triples"]+=1
            source_count+=1
        assert 6*(V/(lam*W))*K==right
        counts["weighted_energy_identities"]+=1
        counts["source_choices"]+=1
        out.append(dict(model=name,source=source_id,triples=source_count,
                        K3=str(K),exact_all_ordered_relation=True))
    counts["models"]+=1
result=dict(status="PASS",arithmetic="fractions.Fraction with integer spin weights",
            counts=counts,nonzero_oriented_contrasts=nonzero_contrasts,
            minimum_b_minus_source=str(min_b_gap),
            maximum_b_minus_deleted_response=str(max_deleted_gap),
            maximum_h_in_examples=str(max_h),records=out,
            boundary="No universal h sign is asserted; no SQ estimate or critical amplitude is numerically proved.")
result["script_sha256"]=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
dest=Path(__file__).with_name("batch15-three-pin-check.json")
dest.write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps({k:v for k,v in result.items() if k!="records"},indent=2))
