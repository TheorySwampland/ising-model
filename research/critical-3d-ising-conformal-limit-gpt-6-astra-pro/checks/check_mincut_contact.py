"""Exact minimum-cut contact limits and the six-cycle source-benchmark witness.

Run: uv run --offline python checks/check_mincut_contact.py
No floating sign decisions, temperature fits, or current-multiplicity cutoffs.
"""
from __future__ import annotations
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import hashlib
import json
from check_source_averaged_current_transfer import induced_data, component_recurrence, direct_current_law

UNIT = Path(__file__).resolve().parents[1]
COUNTS = Counter()


def require(ok, label):
    if not ok:
        raise AssertionError(label)


def submasks(mask):
    sub = mask
    while sub:
        yield sub
        sub = (sub-1) & mask


def cut_data(n, edges, js, u, v):
    full=(1 << n)-1
    costs={s:sum(j for (a,b),j in zip(edges,js) if bool(s>>a&1)!=bool(s>>b&1))
           for s in range(1 << n) if s>>u&1 and not s>>v&1}
    lam=min(costs.values()); shores=sorted(s for s,c in costs.items() if c==lam)
    require(lam>0, 'connected positive-coupling graph')
    def connected(s):
        root=s & -s; reached=root
        while True:
            old=reached
            for a,b in edges:
                if s>>a&1 and s>>b&1 and (reached>>a&1 or reached>>b&1):
                    reached |= (1 << a) | (1 << b)
            if reached==old:return reached==s
    for s in shores:
        require(connected(s) and connected(full^s),'both minimum-cut shores connected')
    inclusions=sum(s&t==s for s in shores for t in shores)
    incomparable=sum(s&t!=s and s&t!=t for s in shores for t in shores)
    h=1-Q(inclusions,len(shores)**2)
    require(h==Q(1,2)*(1-Q(1,len(shores))+Q(incomparable,len(shores)**2)), 'inclusion/incomparability formula')
    for s in shores:
        for t in shores:
            require(s&t in shores and s|t in shores,'minimum-cut lattice closure')
    COUNTS['minimum_cut_shores']+=len(shores)
    COUNTS['cut_inclusion_pairs']+=len(shores)**2
    return lam,shores,h


def leading_current_oracle(n,edges,js,u,v):
    """Independent leading terms of all five exact scaled edge polynomials.

    With z=exp(-2 beta), closed00 has polynomial 4*z**J; the four
    open states have leading coefficient 1. Every multiplicity is included.
    """
    terms={}; ground=0
    for states in product(range(5),repeat=len(edges)):
        COUNTS['five_state_leading_assignments']+=1
        p1=p2=exponent=closed=0
        parent=list(range(n))
        def root(a):
            while parent[a]!=a:
                a=parent[a]
            return a
        for (a,b),j,s in zip(edges,js,states):
            if s==0:
                exponent+=j;closed+=1
            else:
                parent[root(a)]=root(b)
            if s in (2,4):p1^=(1 << a)|(1 << b)
            if s in (3,4):p2^=(1 << a)|(1 << b)
        if p1 or p2:continue
        weight=4**closed
        if exponent==0:ground+=weight
        if root(u)==root(v):continue
        S=sum(1 << a for a in range(n) if root(a)==root(u))
        key=(S,exponent);terms[key]=terms.get(key,0)+weight
    lam=min(e for _,e in terms)
    coeff={s:c for (s,e),c in terms.items() if e==lam}
    return lam,coeff,ground


def collision(law):
    return sum(p*q for s,p in enumerate(law) for t,q in enumerate(law) if s&t)


def finite_data(n,edges,ts,u,v,p=Q(1),q=Q(1),oracle=False):
    w=[Q(0)]*n;w[u]=p;w[v]=q
    W,V,G,D=induced_data(n,edges,ts,w)
    _,law=component_recurrence(n,W,V)
    A=collision(law);F=D-V[-1]**2*A;g=G[u][v]
    # A second component recursion, now for completely sourceless pairs.
    connected=[Q(0)]*(1 << n)
    full=(1 << n)-1
    for s in range(1,1 << n):
        r=s&-s
        connected[s]=W[s]-sum(connected[t]*W[s^t] for t in submasks(s) if t!=s and t&r)
        require(connected[s]>=0,'connected empty-pair weights')
    left=[connected[s]*W[full^s]/W[full] if s>>u&1 else Q(0) for s in range(1 << n)]
    right=[connected[s]*W[full^s]/W[full] if s>>v&1 else Q(0) for s in range(1 << n)]
    lu=[a if not(s>>v&1) else Q(0) for s,a in enumerate(left)]
    rv=[a if not(s>>u&1) else Q(0) for s,a in enumerate(right)]
    require(sum(lu)==sum(rv)==1-g*g,'two separation normalizers')
    h=sum(a*b for s,a in enumerate(lu) for t,b in enumerate(rv) if s&t)/(1-g*g)**2
    formula=p**4+q**4+4*p*q*(p*p+q*q)*g+p*p*q*q*(4*g*g+2*g**4-2*(1-g*g)**2*h)
    require(F==formula,'full two-source margin including hidden contact')
    L=sum(w[i]*sum(G[i][j]*w[j] for j in range(n))**3 for i in range(n))
    difference=p*q*(1-g*g)*(g*(p-q)**2+2*p*q*(1-g)*(g-(1+g)*h))
    require(F-L==difference,'source benchmark exact factorization')
    lower=(p*p-q*q)**2+4*p*q*(p*p+q*q)*g+8*p*p*q*q*g*g
    require(F>=lower>=0,'original factor-two not refuted')
    if oracle:
        other,normalizer=direct_current_law(n,edges,ts,w)
        require(other==law and normalizer==W[-1]*V[-1],'independent source-current law')
        for r,expected in [(u,left),(v,right)]:
            rw=[Q(int(i==r)) for i in range(n)]
            got,z=direct_current_law(n,edges,ts,rw)
            require(got==expected and z==W[-1],'independent empty-root law')
        COUNTS['independent_current_laws']+=3
    COUNTS['finite_temperature_profiles']+=1
    return {'g':str(g),'h':str(h),'v':str(V[-1]),'D':str(D),'A':str(A),
            'F':str(F),'L':str(L),'F_minus_L':str(F-L)},g,h,F,L


def run():
    COUNTS.clear()
    for mask in range(1, 64):
        ss=list(submasks(mask))
        require(len(ss)==len(set(ss))==2**mask.bit_count()-1 and all(x&mask==x for x in ss), 'complete submask enumeration')
    COUNTS['submask_regressions']=63
    cases=[('edge',2,[(0,1)],[1],0,1),
           ('path',4,[(0,1),(1,2),(2,3)],[1,1,1],0,3),
           ('weighted-path',4,[(0,1),(1,2),(2,3)],[1,2,1],0,3),
           ('triangle',3,[(0,1),(1,2),(2,0)],[1]*3,0,1),
           ('square',4,[(0,1),(1,2),(2,3),(3,0)],[1]*4,0,2),
           ('six-cycle',6,[(i,(i+1)%6) for i in range(6)],[1]*6,0,3),
           ('complete-four',4,[(i,j) for i in range(4) for j in range(i+1,4)],[1]*6,0,1),
           ('unequal-path-cycle',5,[(i,(i+1)%5) for i in range(5)],[1]*5,0,2),
           ('three-two-edge-paths',5,[(a,b) for a in (0,1) for b in (2,3,4)],[1]*6,0,1),
           ('weighted-diamond',4,[(0,1),(0,2),(1,2),(1,3),(2,3)],[1,2,1,2,1],0,3)]
    limits=[]
    for name,n,e,j,u,v in cases:
        lam,shores,h=cut_data(n,e,j,u,v)
        lc,coeff,ground=leading_current_oracle(n,e,j,u,v)
        require(lc==lam and set(coeff)==set(shores),'leading separated current support equals minimum cuts')
        require(ground==4**(len(e)-n+1),'ground parity multiplicity')
        require(all(c==4*ground for c in coeff.values()),'uniform shore weights and exact coefficient four')
        require(sum(coeff.values())==4*len(shores)*ground,'separation asymptotic normalization')
        COUNTS['weighted_graphs']+=1
        limits.append({'graph':name,'lambda':lam,'shore_masks':shores,'h_limit':str(h),
                       'leading_separation_coefficient':4*len(shores)})
    require(next(x for x in limits if x['graph']=='six-cycle')['h_limit']=='5/9','cycle contact limit')
    for k,m in [(1,1),(1,3),(2,2),(2,3),(3,2)]:
        prefixes=list(product(range(m),repeat=k))
        count=sum(all(a<=b for a,b in zip(s,t)) for s in prefixes for t in prefixes)
        require(1-Q(count,len(prefixes)**2)==1-Q(m+1,2*m)**k,'product-order formula')
        COUNTS['parallel_path_order_formulas']+=1
    rows=[]
    for name,n,e,js,u,v in cases[:6]:
        ts=[(1-Q(1,7)**j)/(1+Q(1,7)**j) for j in js]
        row,*_=finite_data(n,e,ts,u,v,oracle=name in ('path','triangle'))
        row['graph']=name;rows.append(row)
    e=[(i,(i+1)%6) for i in range(6)];t=Q(24,25)
    witness,g,h,F,L=finite_data(6,e,[t]*6,0,3,oracle=True)
    branch=t**6*(t*t+2)/(1+t*t+t**4)**2
    require(g==2*t**3/(1+t**6) and h==2*branch-branch*branch,'cycle formula vs independent partitions')
    gap=h-g/(1+g)
    expected=Q(29166437345251435741541376,3295678959459647805373932001)
    require(gap==expected and gap>Q(1,120) and F<L,'exact physical integrated benchmark counterexample')
    require(-Q(1,250000)<F-L<-Q(3,1000000), 'rational negative-margin interval')
    witness.update({'t':'24/25','vertices':6,'edges':e,'source':[1,0,0,1,0,0],
                    'threshold_gap':str(gap),'factor_two_margin_positive':F>0})
    for p,q in [(Q(2),Q(1)),(Q(1),Q(0))]:
        finite_data(6,e,[t]*6,0,3,p,q)
    # All used nearest-neighbor edges are genuine cubic lattice edges.
    coords=[(0,0,0),(1,0,0),(2,0,0),(2,1,0),(1,1,0),(0,1,0)]
    require(all(sum(abs(coords[a][i]-coords[b][i]) for i in range(3))==1 for a,b in e),'cubic-lattice embedding')
    COUNTS['embedding_edges']=len(e)
    return {'all_exact_checks_passed':True,'arithmetic':'Integers, rational spin/current sums, and exact leading polynomial terms; no floating sign tests.',
            'counts':dict(sorted(COUNTS.items())),'minimum_cut_limits':limits,'finite_profiles':rows,'physical_counterexample':witness,
            'scope':'Fixed finite graph beta->infinity and exact stronger-benchmark counterexample. No critical scaling claim, no refutation of F>=0 or edge monotonicity.',
            'proof_sha256':hashlib.sha256((UNIT/'work/mincut-contact-and-source-benchmark.md').read_bytes()).hexdigest(),
            'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}

if __name__=='__main__':
    print(json.dumps(run(),indent=2,sort_keys=True))
