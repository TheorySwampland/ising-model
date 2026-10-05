"""Exact collective-current correction checks (no current cutoff or floats).

Run: uv run --offline python checks/check_collective_loop_compensation.py
The asymptotic theorem is the written proof, not finite-size extrapolation.
"""
from __future__ import annotations
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb
from pathlib import Path
import hashlib
import json

import check_source_averaged_current_transfer as oracle

UNIT = Path(__file__).resolve().parents[1]
COUNTS = Counter()


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def complete_data(n: int, t: Q):
    require(n >= 1 and 0 <= t < 1, 'finite ferromagnetic input')
    W, V, B = [Q(1)], [Q(0)], [Q(0)]
    p, q = t.numerator, t.denominator
    fourth = Q(0)
    for m in range(1, n+1):
        edges = m*(m-1)//2
        weights = [comb(m,j)*(q+p)**(edges-j*(m-j))*(q-p)**(j*(m-j))
                   for j in range(m+1)]
        z = sum(weights)
        W.append(Q(z*z, 4**m*(q*q-p*p)**edges))
        V.append(Q(sum(weights[j]*(2*j-m)**2 for j in range(m+1)), z))
        if m == n:
            fourth = Q(sum(weights[j]*(2*j-m)**4 for j in range(m+1)),z)
        B.append(W[m]*V[m]-sum(comb(m,j)*B[j]*W[m-j] for j in range(1,m)))
        require(B[-1] >= 0, 'connected weight positivity')
        COUNTS['connected_size_coefficients'] += 1
        COUNTS['integer_spin_count_classes'] += len(weights)
    law = [comb(n,j)*B[j]*W[n-j]/(W[n]*V[n]) for j in range(n+1)]
    require(sum(law) == 1 and min(law) >= 0, 'size distribution')
    disjoint = compensation = Q(0)
    for j in range(1,n+1):
        for k in range(1,n-j+1):
            dis = Q(comb(n-j,k),comb(n,k))
            R = W[n]*W[n-j-k]/(W[n-j]*W[n-k])
            require(R >= 1, 'induced partition ratio')
            disjoint += law[j]*law[k]*dis
            compensation += law[j]*law[k]*dis*(R-1)
            COUNTS['disjoint_size_partition_ratios'] += 1
    delta = (3*V[n]**2-fourth)/(2*V[n]**2)
    A = 1-disjoint
    require(0 < delta <= A <= 1, 'physical range')
    require(A-delta == compensation, 'exact correction identity')
    chi = V[n]/n
    require(sum(j*law[j] for j in range(n+1)) == chi, 'one-visit size identity')
    require(sum(j*j*law[j] for j in range(n+1)) <= 2*chi**2, 'two-visit size bound')
    require(sum(law[j] for j in range(n+1) if chi/2 <= j <= 8*chi) >= Q(3,32),
            'actual source-current size window')
    COUNTS['exact_model_checks'] += 1
    return W,V,B,law,delta,A


def envelope(x: Q, denominator: int = 10**6):
    floor = x.numerator*denominator//x.denominator
    lo, hi = Q(floor,denominator), Q(floor+1,denominator)
    require(lo <= x < hi, 'certified rational enclosure')
    return [str(lo),str(hi)]


def independent_oracles():
    for n in range(2,7):
        for t in (Q(1,n),Q(1,3)):
            W,V,B,law,delta,A = complete_data(n,t)
            edges = list(combinations(range(n),2))
            w = [Q(1)]*n
            Wfull,Vfull,G,D = oracle.induced_data(n,edges,[t]*len(edges),w)
            bfull,qfull = oracle.component_recurrence(n,Wfull,Vfull)
            for S in range(1<<n):
                m = S.bit_count()
                require(Wfull[S] == W[m] and Vfull[S] == V[m] and bfull[S] == B[m],
                        'full subset vs compressed induced data')
                COUNTS['independent_subset_comparisons'] += 1
            require([sum(qfull[S] for S in range(1<<n) if S.bit_count()==j)
                     for j in range(n+1)] == law, 'entire compressed cluster law')
            require(delta == D/(2*Vfull[-1]**2), 'independent fourth moment')
            if n <= 4:
                direct,Z = oracle.direct_current_law(n,edges,[t]*len(edges),w)
                require(direct == qfull, 'independent five-state current oracle')
                require(Z == W[-1]*V[-1], 'untruncated normalizer')
                COUNTS['independent_full_current_oracles'] += 1


def elementary_checks():
    # Uniform-subset combinatorics, independent of a current law.
    for n in range(2,9):
        subsets = [set(i for i in range(n) if S>>i&1) for S in range(1<<n)]
        for k in range(1,n):
            left = set(range(k))
            for l in range(1,n-k+1):
                options = [s for s in subsets if len(s)==l]
                empirical = Q(sum(not s&left for s in options),len(options))
                require(empirical == Q(comb(n-k,l),comb(n,l)), 'disjoint subset formula')
                prod = Q(1)
                for j in range(l):prod *= 1-Q(k,n-j)
                require(empirical == prod, 'hypergeometric product')
                COUNTS['independent_disjoint_counts'] += 1
    require(Q(1,8)-Q(2,64) == Q(3,32), 'PZ minus Markov budget')
    # d/dz [log(1-z)+2z]=(1-2z)/(1-z)>=0 on [0,1/2].
    for i in range(51):
        z=Q(i,100)
        require((1-2*z)/(1-z)>=0, 'logarithm bound derivative sign')
        COUNTS['exact_log_bound_checks'] += 1
    # A nondegenerate finite analogue independently checks log-Laplace convexity.
    for a in (Q(1,5),Q(1,2),Q(4,5)):
        masses=[a,1-a];energy=[Q(0),Q(3)]
        first=sum(p*x for p,x in zip(masses,energy))
        second=sum(p*x*x for p,x in zip(masses,energy))
        require(second-first*first == 9*a*(1-a)>0,'strict log partition curvature')
        COUNTS['positive_variance_identities'] += 1


def main():
    independent_oracles()
    examples=[]
    for n in (4,6,8,10,12,16,20):
        for t in (Q(1,n),Q(1,2*n)):
            W,V,B,law,d,A=complete_data(n,t)
            examples.append({'vertices':n,'edge_tanh':str(t),
                             'delta_interval':envelope(d),'collision_interval':envelope(A),
                             'ratio_interval':envelope(A/d),
                             'violates_forest_coefficient':A>(1+t)*d})
    W,V,B,law,d,A=complete_data(10,Q(1,10))
    margin=A-Q(11,10)*d
    require(margin>Q(1,100),'strict all-positive-source forest-factor counterexample')
    require(Q(5821,10000)<d<Q(5822,10000),'delta display enclosure')
    require(Q(6557,10000)<A<Q(6558,10000),'collision display enclosure')
    # The frequently tempting retuning is explicitly detected.
    retuned=complete_data(8,Q(1,8))[0][8]
    require(retuned != W[8], 'retuning an induced graph changes its partition')
    elementary_checks()
    files=['work/collective-loop-compensation.md','checks/check_collective_loop_compensation.py',
           'checks/check_source_averaged_current_transfer.py']
    report={
        'all_exact_checks_passed':True,
        'arithmetic':'Integer binomial spin sums, exact rational induced partitions and complete current-size laws; no floating sign tests.',
        'counts':dict(sorted(COUNTS.items())),
        'independent_oracle_counts':dict(sorted(oracle.COUNTS.items())),
        'examples':examples,
        'ten_vertex_counterexample':{'edge_tanh':'1/10','forest_factor':'11/10',
                                    'proved_margin_lower':'1/100','margin_interval':envelope(margin),
                                    'source':'all ten weights equal to one; repeated source pairs retained'},
        'negative_controls':['general-graph forest factor 1+t_max',
                             'induced-graph coupling retuned from 1/10 to 1/8',
                             'floating subtractive-recursion outputs used as sign certificates'],
        'sha256':{f:hashlib.sha256((UNIT/f).read_bytes()).hexdigest() for f in files},
        'scope':'Listed finite identities and strict finite counterexample only. The nonvanishing complete-graph compensation family uses the written uniform Laplace and current-window argument. No target-Z3 lower defect, disproof of factor two, complete-history audit or independent/formal certification.'}
    print(json.dumps(report,indent=2,sort_keys=True))


if __name__=='__main__':main()
