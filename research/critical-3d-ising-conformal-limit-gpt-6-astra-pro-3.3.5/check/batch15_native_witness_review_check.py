"""Independent NW review: exact compressed TWO-current support enumeration.
Does not import/read author's checker or recursively reconstruct W(C).
"""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json

def spins(n,edges,t,fields=None,mask=None):
    if mask is None:mask=(1<<n)-1
    inds=[i for i in range(n) if mask>>i&1]
    data=[]
    for vals in product((-1,1),repeat=len(inds)):
        s=[0]*n
        for i,v in zip(inds,vals):s[i]=v
        w=Q(1)
        for (i,j),tt in zip(edges,t):
            if s[i] and s[j]:w*=1+tt*s[i]*s[j]
        if fields:
            for i in inds:w*=fields[i]**s[i]
        data.append((s,w))
    norm=sum(w for s,w in data)
    return [(s,w/norm) for s,w in data],norm/Q(2)**len(inds)

def mean(law,fn):return sum(p*fn(s) for s,p in law)
def matrix(law,n):return [[mean(law,lambda s:s[i]*s[j]) for j in range(n)] for i in range(n)]
def comp(n,edges,opened,root):
    seen=1<<root
    while True:
        old=seen
        for (i,j),op in zip(edges,opened):
            if op and (seen>>i&1 or seen>>j&1):seen|=1<<i|1<<j
        if old==seen:return seen

def currents(n,edges,t,b):
    # Divide each current edge weight by cosh J. Sum even counts exactly.
    # Pair (parity1,parity2,union occupied) categories:
    # (0,0,0):1-t²; (0,0,1):t²; (1,0,1):t;
    # (0,1,1):t; (1,1,1):t².
    cats=[[(0,0,0,1-tt*tt),(0,0,1,tt*tt),(1,0,1,tt),
           (0,1,1,tt),(1,1,1,tt*tt)] for tt in t]
    mass={};enumerated=0;accepted=0
    for rec in product(*cats):
        enumerated+=1;p1=0;p2=0;ww=Q(1);opened=[]
        for (i,j),(a,bb,op,w) in zip(edges,rec):
            if a:p1^=(1<<i)|(1<<j)
            if bb:p2^=(1<<i)|(1<<j)
            ww*=w;opened.append(op)
        if p2 or not ww:continue
        marks=[i for i in range(n) if p1>>i&1]
        if len(marks)==2:
            i,j=marks;C=comp(n,edges,opened,i)
            assert C>>j&1
            mass[C]=mass.get(C,Q(0))+2*b[i]*b[j]*ww
            accepted+=1
        elif not marks:
            for i in range(n):
                C=comp(n,edges,opened,i)
                mass[C]=mass.get(C,Q(0))+b[i]**2*ww
            accepted+=1
    law,z=spins(n,edges,t)
    return {C:w/(z*z) for C,w in mass.items() if w},enumerated,accepted

fixtures=[
 ("single",1,[],[],[1]),
 ("edge",2,[(0,1)],[Q(1,3)],[1,2]),
 ("path_middle",3,[(0,1),(1,2)],[Q(1,3)]*2,[0,1,0]),
 ("triangle",3,[(0,1),(1,2),(2,0)],[Q(1,3),Q(1,2),Q(2,5)],[1,2,3]),
 ("four_cycle",4,[(0,1),(1,2),(2,3),(3,0)],[Q(1,3)]*4,[1,2,1,3]),
 ("three_star",4,[(0,1),(0,2),(0,3)],[Q(1,4),Q(1,3),Q(1,2)],[2,1,0,3]),
 ("disconnected",4,[(0,1),(2,3)],[Q(1,3),Q(2,5)],[1,2,3,1])
]
counts=dict(pair_support_configurations=0,admissible_pair_configurations=0,
            fourth_identity_entries=0,two_visit_entries=0,quadratic_sum_rules=0,
            signed_field_variance_identities=0,signed_field_generator_identities=0,
            hard_negative_square_identities=0)
results=[]
for name,n,edges,t,b0 in fixtures:
    b=list(map(Q,b0));allmask=(1<<n)-1
    law,z=spins(n,edges,t);X=lambda s:sum(b[i]*s[i] for i in range(n))
    V=mean(law,lambda s:X(s)**2);EX4=mean(law,lambda s:X(s)**4)
    delta=(3*V*V-EX4)/(2*V*V)
    G=matrix(law,n);F=[mean(law,lambda s:X(s)*s[i]) for i in range(n)]
    wc,en,ac=currents(n,edges,t,b)
    assert sum(wc.values())==V
    counts["pair_support_configurations"]+=en;counts["admissible_pair_configurations"]+=ac
    Bs={}
    for C in wc:
        dl,_=spins(n,edges,t,mask=allmask^C);GC=matrix(dl,n)
        Bs[C]=[[G[i][j]-GC[i][j] for j in range(n)] for i in range(n)]
    for i in range(n):
        for j in range(n):
            avg=sum(wc[C]*Bs[C][i][j] for C in wc)/V
            cum=mean(law,lambda s:X(s)**2*s[i]*s[j])-V*G[i][j]-2*F[i]*F[j]
            assert avg==-cum/(2*V)
            hit=sum(w for C,w in wc.items() if C>>i&1 and C>>j&1)/V
            sq=sum(wc[C]*Bs[C][i][j]**2 for C in wc)/V
            assert hit+sq==2*F[i]*G[i][j]*F[j]/V
            counts["fourth_identity_entries"]+=1;counts["two_visit_entries"]+=1
    q=[Q(i+1,n+1) for i in range(n)]
    lhs=sum(w*(
        sum(q[i] for i in range(n) if C>>i&1)**2+
        sum(q[i]*q[j]*Bs[C][i][j]**2 for i in range(n) for j in range(n))
        ) for C,w in wc.items())/V
    rhs=2*sum(F[i]*q[i]*G[i][j]*q[j]*F[j] for i in range(n) for j in range(n))/V
    assert lhs==rhs;counts["quadratic_sum_rules"]+=1
    for fields in [[Q(1)]*n,[Q(2) if i%2==0 else Q(1,3) for i in range(n)],
                   [Q(3,2) if i%2 else Q(2,5) for i in range(n)]]:
        hl,zh=spins(n,edges,t,fields)
        EX=mean(hl,X);var=mean(hl,lambda s:X(s)**2)-EX*EX
        m=[mean(hl,lambda s:s[i]) for i in range(n)]
        cv=[mean(hl,lambda s:X(s)*s[i])-EX*m[i] for i in range(n)]
        rho={};diff={}
        for C,w in wc.items():
            dl0,zd0=spins(n,edges,t,mask=allmask^C)
            dl,zd=spins(n,edges,t,fields,mask=allmask^C)
            ratio=(zd/zd0)/(zh/z)
            rho[C]=w*ratio**2
            diff[C]=[mean(dl,lambda s:s[i])-m[i] for i in range(n)]
        assert sum(rho.values())==var
        counts["signed_field_variance_identities"]+=1
        for i in range(n):
            gen=sum(rho[C]*(diff[C][i]**2-Q(bool(C>>i&1))) for C in wc)
            assert gen==-cv[i]**2
            counts["signed_field_generator_identities"]+=1
    # Every deterministic hard set at t=0: exact subtractive square.
    special=None
    for I in range(1<<n):
        obs=[i for i in range(n) if I>>i&1]
        ps={};xs={}
        for s,p in law:
            key=tuple(s[i] for i in obs);ps[key]=ps.get(key,Q(0))+p
            xs[key]=xs.get(key,Q(0))+p*X(s)
        PH=sum(xs[k]**2/ps[k] for k in ps)
        hit=sum(w for C,w in wc.items() if C&I)
        neg=Q(0)
        for C,w in wc.items():
            if C&I:continue
            dl,_=spins(n,edges,t,mask=allmask^C);pd={}
            for s,p in dl:
                key=tuple(s[i] for i in obs);pd[key]=pd.get(key,Q(0))+p
            chi2=sum(pd[k]**2/ps[k] for k in ps)-1
            neg+=w*chi2
        assert PH==hit-neg
        counts["hard_negative_square_identities"]+=1
        if name=="path_middle" and I==5:
            assert (PH,hit,neg)==(Q(1,5),Q(17,81),Q(4,405))
            special=dict(PH=str(PH),hit=str(hit),negative_square=str(neg))
    results.append(dict(name=name,V=str(V),delta=str(delta),
        component_masses={str(C):str(w/V) for C,w in sorted(wc.items())},
        special_path=special))
output=dict(status="PASS",method="Exact independent 5-category current-pair support enumeration and rational spin sums. No author code imported or run.",
    counts=counts,fixtures=results,
    scope="Finite original source-plus-vacuum laws, signed fields, all hard sets. No general restricted curvature sign, critical model asymptotic, native third mass or actual Gaussian-output chi-square estimate asserted.")
Path(__file__).with_name("batch15-native-witness-review-check.json").write_text(json.dumps(output,indent=2)+"\n")
print(json.dumps({"status":output["status"],"counts":counts},indent=2))
