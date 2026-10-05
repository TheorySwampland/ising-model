"""Exact finite checks for the fixed-dilation boundary obstruction.

Run: uv run --offline python checks/check_fixed_dilation_boundary.py
The infinite critical limsup is a written theorem using MMS and bubble divergence.
No numerical critical correlation, fitted exponent or simulated scale is used.
"""
from __future__ import annotations

from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
from math import prod
from pathlib import Path
import hashlib
import json

UNIT = Path(__file__).resolve().parents[1]
COUNTS: Counter[str] = Counter()


def need(ok: bool, label: str) -> None:
    if not ok:
        raise AssertionError(label)


class Model:
    """Integer Gibbs oracle independent of the inherited colored-FK routines."""
    def __init__(self, name: str, n: int, edges: tuple):
        self.name, self.n, self.edges = name, n, edges
        self.full = (1 << n)-1
        for a, b, t in edges:
            need(0 <= a < n and 0 <= b < n and a != b and 0 <= t < 1,
                 'finite nonnegative edge tangent')
        self.spins = list(product((-1, 1), repeat=n))
        self.weights = [prod(t.denominator+t.numerator*s[a]*s[b]
                             for a,b,t in edges) for s in self.spins]
        self.Z = sum(self.weights)
        need(self.Z > 0, 'positive partition function')
        self.G = [[Q(sum(p*s[i]*s[j] for s,p in zip(self.spins,self.weights)), self.Z)
                   for j in range(n)] for i in range(n)]
        self.plus_cache: dict[int, dict[int, Q]] = {}

    def plus(self, U: int) -> dict[int, Q]:
        if U not in self.plus_cache:
            sites = [i for i in range(self.n) if U >> i & 1]
            numer = dict.fromkeys(sites, 0); total = 0
            for signs in product((-1, 1), repeat=len(sites)):
                s = dict(zip(sites, signs))
                p = prod(t.denominator+t.numerator*s.get(a,1)*s.get(b,1)
                         for a,b,t in self.edges if (U >> a & 1) or (U >> b & 1))
                total += p
                for i in sites: numer[i] += p*s[i]
            need(total > 0, 'positive plus partition function')
            self.plus_cache[U] = {i: Q(z,total) for i,z in numer.items()}
        return self.plus_cache[U]

    def no_cross(self, U: int, V: int) -> bool:
        return not any(t and (((U >> a & 1) and (V >> b & 1)) or
                              ((V >> a & 1) and (U >> b & 1)))
                       for a,b,t in self.edges)


def check_model(h: Model) -> dict:
    COUNTS['finite_models'] += 1
    for labels in product(range(3), repeat=h.n):
        U = sum(1 << i for i,a in enumerate(labels) if a == 1)
        V = sum(1 << i for i,a in enumerate(labels) if a == 2)
        if not U or not V or not h.no_cross(U,V): continue
        # Exhaust all region pairs on n<=5. Larger graphs use a specified subset.
        if h.n > 5 and (U.bit_count() > 2 or V.bit_count() > 2): continue
        pu,pv=h.plus(U),h.plus(V)
        for i in pu:
            for j in pv:
                need(0 <= h.G[i][j] <= pu[i]*pv[j], 'separated-domain product bound')
                COUNTS['separated_product_bounds'] += 1
        COUNTS['region_pairs'] += 1
        # An independent grouping of GLOBAL configurations verifies conditional
        # independence, including arbitrary exterior signs and shared neighbors.
        if h.n <= 5 or (U.bit_count() == V.bit_count() == 1):
            ext=[i for i in range(h.n) if not ((U|V) >> i & 1)]
            tabs=defaultdict(list)
            for s,p in zip(h.spins,h.weights): tabs[tuple(s[i] for i in ext)].append((s,p))
            for states in tabs.values():
                mass=sum(p for _,p in states)
                for i in pu:
                    ni=sum(p*s[i] for s,p in states)
                    need(abs(Q(ni,mass)) <= pu[i], 'conditional mean bounded by plus mean')
                    for j in pv:
                        nj=sum(p*s[j] for s,p in states)
                        nij=sum(p*s[i]*s[j] for s,p in states)
                        need(nij*mass == ni*nj, 'conditional factorization without cross edges')
                        need(abs(Q(nj,mass)) <= pv[j], 'second conditional mean bound')
                        COUNTS['conditional_factorizations'] += 1
    # All nested domains, checking monotonicity at every retained vertex.
    for labels in product(range(3), repeat=h.n):
        small=sum(1<<i for i,a in enumerate(labels) if a == 2)
        large=sum(1<<i for i,a in enumerate(labels) if a != 0)
        if not small: continue
        psmall,plarge=h.plus(small),h.plus(large)
        for i in psmall:
            need(psmall[i] >= plarge[i], 'plus magnetization decreases with domain')
            COUNTS['nested_boundary_comparisons'] += 1
    for w in (tuple(1 for _ in range(h.n)),
              tuple(1+(i%3) for i in range(h.n)),
              tuple(Q(i%2,2) for i in range(h.n)),
              tuple(int(i == 0) for i in range(h.n))):
        if not any(w): continue
        support=[i for i in range(h.n) if w[i]]
        A=max(w); W=sum(w)
        v=Q(sum(p*sum(a*s[i] for i,a in enumerate(w))**2
                for s,p in zip(h.spins,h.weights)),h.Z)
        row=max(sum(h.G[i][j] for j in support) for i in support)
        need(v <= A*W*row, 'positive source variance row bound')
        need(v == sum(w[i]*w[j]*h.G[i][j] for i in range(h.n) for j in range(h.n)),
             'source second moment includes all repeated indices')
        COUNTS['source_variance_bounds'] += 1
    return {'name':h.name,'vertices':h.n,'edges':len(h.edges)}


def geometric_arithmetic() -> None:
    for r in range(1,401):
        need((2*r+1)**3-(2*r-1)**3 == 24*r*r+2, 'exact cubic shell cardinality')
        need((2*(r//3)+1)**3 >= Q(r,3)**3, 'inner cube cardinality for axial estimate')
        need((2*r+1)**3 <=27*r**3, 'annulus cardinality regularizer')
        need((4*r+1)**3 <=125*r**3, 'doubled annulus cardinality')
        COUNTS['shell_cardinality_checks'] += 4
    for L in (2,3,4,7,16,63):
        K=8*(L+1)
        for m in range(2*K,2*K+3*K+1):
            N=m//K
            need(Q(m,2*K) <=N<= Q(m,K), 'floor scale comparison')
            s=2*(L+1)*N+2
            need(s<=m//2 and 2*N<=m, 'record annulus covers numerator radius')
            need(Q(N,m)>=Q(1,16*(L+1)), 'constant in lower bound')
            COUNTS['floor_scale_checks'] += 3
        for N in (1,2,3,11):
            R=(L+1)*N; z=2*R+2
            need(z-R-R == 2, 'translated boxes have no cross edge')
            for x in range(-N,N+1):
                need(x-R <=-L*N and x+R>=L*N, 'shifted large cube contains buffer')
                COUNTS['box_containment_checks'] += 1
    a=Q(1)
    need(27*2*2*16**2 == 27648, 'a=1 denominator constant')
    for a in (Q(1,2), Q(1), Q(7,5), Q(149,100)):
        need(2*a-4 < -1 and 3-a>0, 'strict subcritical summability exponent')
        COUNTS['exact_exponent_checks'] += 2
    need(2*Q(3,2)-4 == -1, 'excluded bubble endpoint is harmonic')
    COUNTS['exact_exponent_checks'] += 1


def synthetic_selector() -> dict:
    """Arithmetic-only radial sequence, expressly NOT a physical correlation."""
    upto=420
    chi=[Q(1)]
    for r in range(1,upto+1): chi.append(chi[-1]+Q(24*r*r+2,r+1))
    out={}
    for a in (Q(1),Q(7,5)):
        num,den=a.numerator,a.denominator
        best=0; records=[]
        for m in range(1,upto+1):
            if not best or chi[m]**den * best**num >=chi[best]**den *m**num:
                best=m; records.append(m)
                for r in (1,max(1,m//2),m):
                    need(chi[r]**den*m**num<=chi[m]**den*r**num, 'record inner-scale powers')
                    COUNTS['synthetic_record_checks'] += 1
                if m>=2:
                    need(chi[m//2]**den*2**num<=chi[m]**den,
                         'dyadic mass at record without floating powers')
                    COUNTS['synthetic_record_checks'] += 1
        out[str(a)]={'record_count':len(records),'last_record':records[-1]}
    for N,L in ((2,3),(5,13),(100,1000)):
        b=Q(N,N+L)
        need(Q(N,N+L+1)<b<Q(N+1,N+1+L), 'opposite directions in limit-order guard')
        COUNTS['limit_order_guards'] += 1
    return {'label':'Synthetic radial kernel 1/(1+r) on maximum-norm shells; not an Ising law.',
            'max_radius':upto,'records':out}


def guards() -> dict:
    h=Model('adjacent_edge_guard',2,((0,1,Q(1,2)),))
    left,right=h.plus(1)[0],h.plus(2)[1]
    need(h.G[0][1] ==Q(1,2)>left*right==Q(1,4), 'adjacent boxes are an invalid use')
    # The signed anti-symmetric source has zero mean in a symmetric positive boundary,
    # while its variance is positive. Positivity of weights is not removable.
    path=Model('signed_guard',4,((0,1,Q(1,2)),(1,2,Q(1,2)),(2,3,Q(1,2))))
    pm=path.plus(6)
    need(pm[1]-pm[2] ==0 and 2-2*path.G[1][2] ==1, 'signed source guard')
    return {'adjacent_correlation':'1/2','invalid_product':'1/4',
            'signed_source_plus_mean':'0','signed_source_free_variance':'1',
            'critical_claim_scope':'No finite test proves the infinite limsup. See analytic proof.',
            'not_claimed':['all-scale liminf bound','positive critical defect','failure of actual variance capture',
                           'proved iterated-limit upper estimate','fixed pure power or conformal covariance']}


def run() -> dict:
    COUNTS.clear()
    cube=tuple((i,j,Q(1,4)) for i in range(8) for j in range(i+1,8) if (i^j) in (1,2,4))
    models=[
        Model('independent4',4,()),
        Model('path3',3,((0,1,Q(1,2)),(1,2,Q(1,3)))),
        Model('path5',5,tuple((i,i+1,Q(i+1,i+3)) for i in range(4))),
        Model('cycle4',4,((0,1,Q(1,3)),(1,2,Q(1,2)),(2,3,Q(1,4)),(3,0,Q(2,5)))),
        Model('hidden_star5',5,tuple((0,i,Q(1,2)) for i in range(1,5))),
        Model('disconnected5',5,((0,1,Q(1,3)),(2,3,Q(2,3)))),
        Model('parallel4',4,((0,1,Q(1,3)),(0,1,Q(1,2)),(1,2,Q(1,4)),(2,3,Q(1,5)))),
        Model('hidden_loop6',6,((0,1,Q(1,2)),(1,2,Q(1,3)),(2,0,Q(1,4)),
                              (2,3,Q(2,5)),(3,4,Q(1,3)),(4,5,Q(1,4)),(5,0,Q(1,5)))),
        Model('cube8',8,cube)]
    cases=[check_model(h) for h in models]
    geometric_arithmetic(); synthetic=synthetic_selector(); control=guards()
    return {'all_exact_checks_passed':True,
            'arithmetic':'Integer Gibbs weights, exact rational conditioning and integer power comparisons.',
            'counts':dict(sorted(COUNTS.items())), 'models':cases,'controls':control,
            'synthetic_selector':synthetic,
            'proof_sha256':hashlib.sha256((UNIT/'work/fixed-dilation-boundary-obstruction.md').read_bytes()).hexdigest(),
            'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}


if __name__=='__main__':
    print(json.dumps(run(),indent=2,sort_keys=True))
