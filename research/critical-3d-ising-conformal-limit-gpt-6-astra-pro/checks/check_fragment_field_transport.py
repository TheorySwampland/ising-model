"""Exact fragment-recoloring field transport and mixed-moment checks.

Run: uv run --offline python checks/check_fragment_field_transport.py
All sign decisions use integers/rationals. Infinite-volume and all-order claims
are proved in the accompanying note, not certified by finite enumeration.
"""
from __future__ import annotations
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
from math import comb, prod
from pathlib import Path
import hashlib
import json

from check_adaptive_overlap_defect import Model, induced
from check_fk_fragment_variance import geometry, parts, independent_replica_check

UNIT = Path(__file__).resolve().parents[1]
COUNT = Counter()


def require(ok, message):
    if not ok:
        raise AssertionError(message)


def sign_moment(weights, degree):
    """Independent Rademacher moment via an exact binomial convolution."""
    m = [0]*(degree+1); m[0] = 1
    for a in weights:
        m = [sum(comb(j, k)*m[j-k]*a**k for k in range(0,j+1,2))
             for j in range(degree+1)]
    return m[degree]


def mixed(blocks, eta, probes):
    # A probe is (site coefficient tuple, use_tau). Missing sites stay zero.
    total = 0
    for signs in product((-1,1), repeat=len(blocks)):
        values = []
        for h, tau in probes:
            values.append(sum(sign*h[i]*((-1 if eta >> i & 1 else 1) if tau else 1)
                              for sign, C in zip(signs,blocks)
                              for i in range(len(h)) if C >> i & 1))
        total += prod(values)
    return Q(total, 2**len(blocks))


def quantile_cost(left, right):
    """Exact one-dimensional optimal quadratic transport by ordered masses."""
    a=[[x,p] for x,p in sorted(left.items()) if p]
    b=[[x,p] for x,p in sorted(right.items()) if p]
    i=j=0; value=Q(0)
    while i<len(a) and j<len(b):
        mass=min(a[i][1],b[j][1]);value+=mass*(a[i][0]-b[j][0])**2
        a[i][1]-=mass;b[j][1]-=mass
        if a[i][1]==0:i+=1
        if b[j][1]==0:j+=1
    require(i==len(a) and j==len(b),'all quantile transport mass used')
    return value


def masses(blocks, w):
    return [sum(w[i] for i in range(len(w)) if C >> i & 1) for C in blocks]


def error_matrix(full, fragments, w):
    n = len(w); E = [[Q(0) for _ in range(n)] for _ in range(n)]
    for C in full:
        a = sum(w[i] for i in range(n) if C >> i & 1)
        children = [D for D in fragments if D & C]
        require(all(D & ~C == 0 for D in children),'true fragment containment')
        pd = {D: Q(sum(w[i] for i in range(n) if D >> i & 1),a) if a else Q(0)
              for D in children}
        for i in range(n):
            if not C >> i & 1: continue
            di = next((D for D in children if D >> i & 1),None)
            for j in range(n):
                if not C >> j & 1: continue
                dj = next((D for D in children if D >> j & 1),None)
                E[i][j] = 1+int(di is not None and di == dj)-pd.get(di,0)-pd.get(dj,0)
                require(0 <= E[i][j] <= 2,'nonnegative error kernel including omissions')
    S = sum(a*a for a in masses(full,w)); q = sum(a*a for a in masses(fragments,w))
    require(sum(w[i]*E[i][j]*w[j] for i in range(n) for j in range(n)) == S-q,
            'conditional source variance gap')
    for signs in product((-1,1),repeat=n):
        h = [a*b for a,b in zip(w,signs)]
        require(sum(h[i]*E[i][j]*h[j] for i in range(n) for j in range(n)) <= S-q,
                'simultaneous signed source corner control')
        COUNT['signed_coupling_bounds'] += 1
    COUNT['conditional_error_matrices'] += 1
    return E


def coupling_oracle(full, fragments, w):
    """Independently sum inheritance choices and all fair fragment signs."""
    n=len(w); E = error_matrix(full,fragments,w)
    upper=defaultdict(Q); lower=defaultdict(Q); matrix=[[Q(0) for _ in w] for _ in w]
    target=defaultdict(Q); lower_mass=defaultdict(Q)
    for signs in product((-1,1),repeat=len(fragments)):
        low=[0]*n
        for D,sign in zip(fragments,signs):
            for i in range(n):
                if D>>i&1:low[i]=sign
        options=[]
        for C in full:
            a=sum(w[i] for i in range(n) if C>>i&1); opts=[]; used=0
            for D,sign in zip(fragments,signs):
                if D&C:
                    b=sum(w[i] for i in range(n) if D>>i&1);used+=b
                    if a and b:opts.append((sign,Q(b,a)))
            fresh=Q(a-used,a) if a else Q(1)
            if fresh:opts.extend([(-1,fresh/2),(1,fresh/2)])
            options.append(opts)
        for choices in product(*options):
            mass=prod(p for _,p in choices)/2**len(fragments)
            up=[0]*n
            for C,(sign,_) in zip(full,choices):
                for i in range(n):
                    if C>>i&1:up[i]=sign
            upper[tuple(up)]+=mass;lower[tuple(low)]+=mass
            lower_mass[signs]+=mass;target[signs]+=mass*sum(a*b for a,b in zip(w,up))
            for i in range(n):
                for j in range(n):matrix[i][j]+=mass*(up[i]-low[i])*(up[j]-low[j])
            COUNT['inheritance_choice_states']+=1
        require(target[signs] == lower_mass[signs]*sum(a*b for a,b in zip(w,low)),
                'positive-source conditional martingale')
    require(len(upper)==2**len(full) and set(upper.values())=={Q(1,2**len(full))},
            'exact upper independent-sign marginal')
    require(len(lower)==2**len(fragments) and set(lower.values())=={Q(1,2**len(fragments))},
            'exact lower independent-fragment marginal')
    require(matrix==E,'independent enumeration reproduces error covariance')
    COUNT['complete_coupling_oracles']+=1


def check_case(h, vertices, edge_mask):
    rows=geometry(h); Z2=h.Z*h.Z
    moment_full=[Q(0)]*6;moment_frag=[Q(0)]*6;cross=[Q(0)]*6
    captured=Q(0);fourthpoly=Q(0);geometry_mom=[Q(0)]*9
    reconstructed=defaultdict(Q)
    signed=tuple((-1)**i*a for i,a in enumerate(h.w))
    probes=((tuple(h.w),False),(signed,False),(signed,True),(tuple(h.w),True))
    mixed_full=mixed_frag=Q(0)
    matrices={}; cache={}
    for eta,bonds,m,_,_,full in rows:
        key=(bonds&edge_mask,vertices)
        if key not in cache:cache[key]=parts(h.n,h.edges,*key)
        frag=cache[key]; fs=masses(full,h.w);ls=masses(frag,h.w)
        S=sum(a*a for a in fs);q=sum(a*a for a in ls);rem=S-q
        probability=Q(m,Z2);captured+=probability*q
        for signs in product((-1,1),repeat=len(ls)):
            reconstructed[sum(a*b for a,b in zip(signs,ls))]+=probability/2**len(ls)
        fourthpoly+=probability*(3*q*q-2*sum(a**4 for a in ls))
        mk=(full,frag)
        if mk not in matrices:matrices[mk]=error_matrix(full,frag,h.w)
        for j in range(1,9):geometry_mom[j]+=probability*S**j
        for k in range(1,6):
            hi=sign_moment(fs,2*k);lo=sign_moment(ls,2*k)
            bound=k*prod(range(1,2*k,2))*S**(k-1)*rem
            require(0<=hi-lo<=bound,'conditional positive moment merge/add bound')
            moment_full[k]+=probability*hi;moment_frag[k]+=probability*lo
            cross[k]+=probability*S**(k-1)*rem
            COUNT['conditional_even_moment_bounds']+=1
        mf=mixed(full,eta,probes);ml=mixed(frag,eta,probes)
        require(abs(mf-ml)<=sign_moment(fs,4)-sign_moment(ls,4),'signed cross-replica parity domination')
        require(mixed(full,eta,probes[:3])==mixed(frag,eta,probes[:3])==0,'odd joint moments vanish')
        mixed_full+=probability*mf;mixed_frag+=probability*ml
        COUNT['mixed_replica_moment_bounds']+=2
    epsilon=1-captured/h.v
    require(0<=epsilon<=1 and moment_frag[1]==captured,'captured variance normalization')
    require(moment_full[1]==h.v and moment_full[2]==h.fourth,'original source moment marginal')
    for k in range(1,6):
        spinmoment=Q(sum(p*x**(2*k) for p,x in zip(h.W,h.M)),h.Z)
        require(moment_full[k]==spinmoment,'independent original-spin moment')
        for p in range(max(2,k),9):
            Ap=prod(range(1,2*p,2))
            require(geometry_mom[p]<=Ap*h.v**p,'old full-geometry moment budget')
            require((cross[k]/h.v**k)**(p-1)<=Ap**(k-1)*epsilon**(p-k),
                    'mixed Holder bound with all rational powers cleared')
            COUNT['cleared_holder_bounds']+=1
    require(abs(mixed_full-mixed_frag)<=moment_full[2]-moment_frag[2],'averaged mixed replica error')
    require(moment_frag[2]==fourthpoly,'independent recoloring fourth polynomial')
    U=(3*h.v*h.v-fourthpoly)/(2*h.v*h.v)
    gap=U-h.delta
    require(0<=gap<=3*cross[2]/h.v**2,'original-normalization recoloring upper bracket')
    for p in range(2,9):
        require((gap/3)**(p-1)<=prod(range(1,2*p,2))*epsilon**(p-2),'uncolored defect error bracket')
        COUNT['uncolored_defect_bounds']+=1
    original=defaultdict(Q)
    for x,mass in zip(h.M,h.W):original[x]+=Q(mass,h.Z)
    cost=quantile_cost(original,reconstructed)
    require(cost<=epsilon*h.v,'optimal scalar W2 below inheritance cost')
    require((h.v+captured-cost)**2<=4*h.v*captured,'variance lower bound without square-root rounding')
    COUNT['exact_scalar_transport_brackets']+=1
    COUNT['fragment_experiments']+=1
    return {'model':h.name,'vertices':vertices,'edges':edge_mask,'epsilon':str(epsilon),
            'original_delta':str(h.delta),'recoloring_upper':str(U),
            'second_moment':str(captured),'fourth_moment':str(fourthpoly),'optimal_scalar_cost':str(cost)}


def guards():
    h=Model('guard_independent2',2,(),(1,1))
    vhat=h.v/2;m4hat=h.fourth/2
    require(vhat==1 and m4hat==4 and (3*vhat*vhat-m4hat)/(2*vhat*vhat)==-Q(1,2),
            'independent fair retain-all coin gives a negative self-normalized defect')
    require(Q(3*4-4,8)==1,'original normalization still gives a valid upper bound')
    # Free doubled-domain opposite-site connectivity on a square.
    ed=((0,1,Q(1,2)),(1,2,Q(1,2)),(2,3,Q(1,2)),(3,0,Q(1,2)))
    vals=[]
    for eta in range(16):
        if (eta&1)!=(eta>>2&1):vals.append(Q(0));continue
        S=eta if eta&1 else 15^eta
        _,v=induced(4,ed,(1,0,1,0),S,doubled=True);vals.append((v-2)/2)
    negatives={str(A):str(sum(f*(-1)**((A&e).bit_count()) for e,f in enumerate(vals))/16)
               for A in (10,15)}
    require(set(negatives.values())=={'-1024/22025'},'physical negative overlap Fourier coefficients')
    return {'negative_self_normalized_defect':'-1/2','valid_original_upper':'1',
            'negative_free_domain_fourier':negatives}


def run():
    cases=[Model('independent3',3,(),(1,2,1)),
           Model('edge',2,((0,1,Q(1,2)),),(1,1)),
           Model('path4',4,tuple((i,i+1,Q(1,3)) for i in range(3)),(1,0,2,1)),
           Model('triangle',3,((0,1,Q(1,3)),(1,2,Q(1,2)),(2,0,Q(1,4))),(1,2,1)),
           Model('cycle4',4,((0,1,Q(1,3)),(1,2,Q(1,2)),(2,3,Q(1,4)),(3,0,Q(1,2))),(1,0,2,1)),
           Model('hidden_star5',5,tuple((0,i,Q(1,2)) for i in range(1,5)),(0,1,1,1,1)),
           Model('parallel4',4,((0,1,Q(1,3)),(0,1,Q(1,2)),(1,2,Q(1,4)),(2,3,Q(1,3))),(1,1,0,2)),
           Model('disconnected4',4,((0,1,Q(1,2)),),(1,0,2,1))]
    reports=[]
    for h in cases:
        all_edges=(1<<len(h.edges))-1
        choices={(h.full,all_edges),(h.full,0),(h.full^1,0)}
        if h.edges:choices.add((h.full,all_edges^1))
        for V,E in sorted(choices):reports.append(check_case(h,V,E))
        if h.n<=4:independent_replica_check(h,geometry(h));COUNT['independent_geometry_oracles']+=1
    for full,frag,w in [((3,12),(1,2,4),(1,2,1,0)),((15,),(1,2,4,8),(1,1,1,1)),
                        ((7,8),(1,6),(1,2,0,3)),((3,12),(),(1,0,2,1)),
                        ((3,12),(3,4,8),(0,0,1,2)),((1,2,4),(1,4),(1,2,1))]:
        coupling_oracle(full,frag,w)
    out={'all_exact_checks_passed':True,'arithmetic':'Exact integer geometry, rational sign inheritance and cleared moment powers.',
         'counts':dict(sorted(COUNT.items())),'experiments':reports,'guards':guards(),
         'scope':'Finite exact transport and moment checks through degree ten; general all-order and critical-local claims use the written proof. No critical rate or positive defect is certified.',
         'proof_sha256':hashlib.sha256((UNIT/'work/fragment-field-transport.md').read_bytes()).hexdigest(),
         'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    return out


if __name__=='__main__':
    print(json.dumps(run(),indent=2,sort_keys=True))
