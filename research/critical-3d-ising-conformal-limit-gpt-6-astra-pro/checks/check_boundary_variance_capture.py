"""Exact finite checks for source-normalized boundary variance capture.

Run: uv run --offline python checks/check_boundary_variance_capture.py
Finite spin and colored-FK sums are rational; no critical simulation is used.
"""
from __future__ import annotations
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
from math import prod, factorial
from pathlib import Path
import hashlib
import json

from check_adaptive_overlap_defect import Model, induced, submasks, xor_convolve
from check_fk_fragment_variance import geometry, parts, masses, independent_replica_check

UNIT = Path(__file__).resolve().parents[1]
COUNTS = Counter()


def need(condition, message):
    if not condition:
        raise AssertionError(message)


def buffer_plus(h, B):
    """Original-temperature plus boundary; external-external edges cancel."""
    sites = [i for i in range(h.n) if B >> i & 1]
    weights = [0]*h.size
    for signs in product((-1, 1), repeat=len(sites)):
        spin = dict(zip(sites, signs))
        state = sum(1 << i for i in sites if spin[i] == -1)
        weights[state] = prod(t.denominator+t.numerator*spin.get(i, 1)*spin.get(j, 1)
                             for i,j,t in h.edges if (B >> i & 1) or (B >> j & 1))
    Z = sum(weights)
    mean = Q(sum(p*sum(h.w[i]*(1-2*(s >> i & 1)) for i in sites)
                 for s,p in enumerate(weights)), Z)
    return weights, Z, mean


def doubled_wired_source(h, B, A):
    """Free active domain A inside B; only edges leaving B give plus fields."""
    sites = [i for i in range(h.n) if A >> i & 1]
    Z = num = 0
    for signs in product((-1, 1), repeat=len(sites)):
        spin = dict(zip(sites, signs)); mass = 1
        for i,j,t in h.edges:
            internal = (A >> i & 1) and (A >> j & 1)
            crossing = ((A >> i & 1) and not (B >> j & 1)) or ((A >> j & 1) and not (B >> i & 1))
            if internal or crossing:
                a,b = t.numerator,t.denominator
                mass *= b*b+a*a+2*a*b*spin.get(i,1)*spin.get(j,1)
        Z += mass
        num += mass*sum(h.w[i]*spin[i] for i in sites)
    return Q(num,Z)


def ceil_sqrt_rational(x, denominator=10**8):
    from math import isqrt
    k = isqrt((x.numerator*denominator*denominator)//x.denominator)
    if Q(k*k,denominator*denominator) < x:
        k += 1
    need(Q((k-1)**2,denominator**2) < x <= Q(k*k,denominator**2) or x == 0,
         'rational square-root enclosure')
    return Q(k,denominator)


def exp_minus_upper(x):
    # e^x >= its finite Taylor sum, so its reciprocal is an upper bound.
    need(x >= 0, 'nonnegative exponential argument')
    return 1/sum((x**k/Q(factorial(k)) for k in range(45)), Q(0))


def check_buffer(h, rows, B):
    need(all(not w or B >> i & 1 for i,w in enumerate(h.w)), 'buffer contains source')
    z2 = h.Z*h.Z
    pw,zp,mp = buffer_plus(h,B)
    plus_overlap = xor_convolve(pw,pw)
    Rs = {A:doubled_wired_source(h,B,A) for A in submasks(B)}
    fs = {A:induced(h.n,h.edges,h.w,A,doubled=True)[1] for A in submasks(B)}
    free_second = induced(h.n,h.edges,h.w,B)[1]
    need(0 <= h.v-free_second <= mp*mp, 'ordinary spin variance loss <= plus mean squared')
    COUNTS['ordinary_spin_boundary_bounds'] += 1
    pp_mom = {k:sum((Q(p,zp*zp)*Rs[B ^ (eta & B)]**k
                     for eta,p in enumerate(plus_overlap)), Q(0)) for k in range(1,7)}
    need(pp_mom[1] == mp, 'plus-pair conditional source mean identity')
    # Every increasing power inherits the genuine color-selective domination.
    for k in range(1,7):
        ann = sum((Q(p,z2)*Rs[B ^ (eta & B)]**k for eta,p in enumerate(h.P)),Q(0))
        need(0 <= ann <= pp_mom[k], 'annealed wired-source moment domination')
        COUNTS['boundary_moment_comparisons'] += 1
    for A in submasks(B):
        for D in submasks(B):
            if A & ~D == 0:
                need(Rs[A] <= Rs[D], 'wired positive source is increasing in active domain')
                COUNTS['active_domain_monotonicity'] += 1
    cond_capture = defaultdict(int)
    keep = sum(1 << e for e,(i,j,_) in enumerate(h.edges) if (B>>i&1) and (B>>j&1))
    captured = 0
    for eta,bonds,m,_,_,_ in rows:
        a,b = masses(h,parts(h.n,h.edges,bonds & keep,B),eta)
        captured += m*(a+b); cond_capture[eta] += m*(a+b)
    epsilon = 1-Q(captured,z2*h.v)
    difference = Q(0)
    for eta,p in enumerate(h.P):
        A=B ^ (eta & B); D=B & eta
        fh,kh=h.means(h.full,eta)
        dp,dm=fh-fs[A],kh-fs[D]
        need(0 <= dp <= Rs[A]**2 and 0 <= dm <= Rs[D]**2,
             'pointwise doubled-domain variance loss <= squared wired source')
        need(Q(cond_capture[eta],p) >= fs[A]+fs[D],
             'conditional inside FK dominates free induced domain')
        difference += Q(p,z2)*(dp+dm)
        COUNTS['pointwise_capture_comparisons'] += 3
    need(0 <= epsilon*h.v <= difference <= 2*pp_mom[2], 'variance capture chain')
    gap=h.delta-h.certs[B]
    need(0 <= gap <= 4*pp_mom[4]/h.v**2, 'coordinate posterior boundary fourth-moment bound')
    # General sharp tail formula is proved analytically, not inferred from these checks.
    bup=ceil_sqrt_rational(mp*mp/h.v)
    for u in (Q(1),Q(2),Q(3),Q(4)):
        if u < bup:
            continue
        Eexp=exp_minus_upper(u*u)
        two=bup*(bup+u)+Eexp
        need(pp_mom[2]/h.v <= two, 'rational upper envelope of Gaussian-tail second-moment bound')
        if u >= 1:
            four=bup*(bup+u)**3+16*(u*u+1)*Eexp
            need(pp_mom[4]/h.v**2 <= four, 'rational upper envelope of fourth-moment bound')
        COUNTS['cleared_tail_bounds'] += 1
    COUNTS['buffers'] += 1
    return {'model':h.name,'buffer':B,'v':str(h.v),'free_buffer_v':str(free_second),'ordinary_variance_loss':str((h.v-free_second)/h.v),
            'plus_mean':str(mp),'b_squared':str(mp*mp/h.v),'missing_variance':str(epsilon),
            'boundary_second_budget':str(2*pp_mom[2]/h.v),
            'posterior_gap':str(gap),'boundary_fourth_budget':str(4*pp_mom[4]/h.v**2)}


def run():
    cases=[
      Model('independent3',3,(),(1,2,1)),
      Model('one_source_edge',2,((0,1,Q(1,2)),),(1,0)),
      Model('hidden_middle',3,((0,1,Q(1,2)),(1,2,Q(1,3))),(1,0,1)),
      Model('path5',5,tuple((i,i+1,Q(1,3)) for i in range(4)),(0,1,0,1,0)),
      Model('cycle4',4,((0,1,Q(1,2)),(1,2,Q(1,3)),(2,3,Q(1,4)),(3,0,Q(1,2))),(1,0,2,0)),
      Model('hidden_star5',5,tuple((0,i,Q(1,2)) for i in range(1,5)),(0,1,1,1,1)),
      Model('parallel4',4,((0,1,Q(1,2)),(0,1,Q(1,3)),(1,2,Q(1,4)),(2,3,Q(2,5))),(1,0,1,0)),
      Model('overlapping_cycles5',5,((0,1,Q(1,3)),(1,2,Q(1,2)),(2,0,Q(1,4)),(2,3,Q(1,3)),(3,4,Q(1,2)),(4,2,Q(1,4))),(1,0,0,0,2)),
      Model('disconnected5',5,((0,1,Q(1,3)),(2,3,Q(1,2))),(1,0,1,0,0)),
      Model('cube8',8,tuple((i,j,Q(1,3)) for i in range(8) for j in range(i+1,8) if (i^j) in (1,2,4)),(1,0,0,0,0,0,0,1))]
    profiles=[]
    for h in cases:
        rows=geometry(h)
        if h.n <= 4:
            independent_replica_check(h,rows)
            COUNTS['independent_replica_models'] += 1
        support=sum(1<<i for i,w in enumerate(h.w) if w)
        buffers=[support|extra for extra in submasks(h.full ^ support)] if h.n <= 5 else [support,h.full ^ 2,h.full]
        for B in buffers:
            profiles.append(check_buffer(h,rows,B))
        COUNTS['models']+=1
    family=[]
    for m in (2,3,4,8,16,32):
        n=m**4;t=Q(1,m**3);v=2*n*(1+t*t);mean=2*n*t
        epsilon=t*t/(1+t*t);old=4*n*t/(1+t*t);b2=mean*mean/v
        need(epsilon == Q(1,m**6+1) and b2 == Q(2*m**4,m**6+1),'large-family exact simplification')
        need(old > 1 and b2 < 1,'old l1 bound is vacuous while normalized boundary ratio is small')
        family.append({'m':m,'paths':n,'epsilon':str(epsilon),'b_squared':str(b2),'old_budget':str(old)})
        COUNTS['family_identities']+=2
    # Raw moments, not centered variances, are used in the doubled wired comparison.
    guard=next(p for p in profiles if p['model']=='one_source_edge' and p['buffer']==1)
    need(guard['missing_variance']=='0' and guard['b_squared']=='1/4','small boundary ratio is sufficient, not necessary')
    return {'all_exact_checks_passed':True,'arithmetic':'Exact rational finite spin and colored-FK calculations; no fitted critical parameter or floating sign decisions.',
            'counts':dict(sorted(COUNTS.items())),
            'all_profile_sha256':hashlib.sha256(json.dumps(profiles,sort_keys=True).encode()).hexdigest(),
            'selected_profiles':[next(p for p in profiles if p['model']==name and p['buffer']==B)
                                 for name,B in [('one_source_edge',1),('hidden_middle',5),('hidden_star5',30),('cube8',129)]],
            'large_family':family,
            'not_proved':['fixed-dilation b_N tends to zero','positive critical fourth defect','general colored-to-free capture comparison','any completed original CFT obligation'],
            'proof_sha256':hashlib.sha256((UNIT/'work/boundary-normalized-variance-capture.md').read_bytes()).hexdigest(),
            'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}

if __name__=='__main__':
    print(json.dumps(run(),indent=2,sort_keys=True))
