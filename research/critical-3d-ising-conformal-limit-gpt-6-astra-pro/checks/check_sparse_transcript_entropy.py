"""Exact finite tests for the sparse-transcript entropy inequalities.

Run: uv run --offline python checks/check_sparse_transcript_entropy.py
Logarithms have certified rational enclosures; no floating sign tests are used.
These tests do not certify the universal DSS theorem or the continuum passage.
"""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
import hashlib
import json
from math import prod
from pathlib import Path

UNIT = Path(__file__).resolve().parents[1]
COUNTS = Counter()
TERMS = 28


def require(ok: bool, message: str) -> None:
    if not ok:
        raise AssertionError(message)


def add(a, b):
    return (a[0]+b[0], a[1]+b[1])


def scale(a, q):
    return (q*a[0], q*a[1]) if q >= 0 else (q*a[1], q*a[0])


def minus(a, b):
    return add(a, scale(b, -1))


@lru_cache(None)
def unit_log(x: F):
    require(1 <= x <= 2, 'log range')
    u = (x-1)/(x+1)
    lo = 2*sum(u**(2*k+1)/F(2*k+1) for k in range(TERMS))
    error = 2*u**(2*TERMS+1)/(F(2*TERMS+1)*(1-u*u))
    return lo, lo+error


LOG2 = unit_log(F(2))
C4 = (LOG2[0]-F(1,2), LOG2[1]-F(1,2))


@lru_cache(None)
def log_interval(x: F):
    require(x > 0, 'positive log argument')
    k = 0
    while x >= 2:
        x /= 2
        k += 1
    while x < 1:
        x *= 2
        k -= 1
    return add(unit_log(x), scale(LOG2, k))


def binary_cost(m: F):
    total = (F(0), F(0))
    for u in (1+m, 1-m):
        if u:
            total = add(total, scale(log_interval(u), u/2))
    return total


class Law:
    def __init__(self, n: int, edges, ts):
        require(len(edges) == len(ts), 'edge count')
        require(all(0 <= t < 1 for t in ts), 'finite ferro couplings')
        self.n = n
        self.spins = list(product((-1, 1), repeat=n))
        self.weights = [prod(t.denominator+t.numerator*s[i]*s[j]
                             for (i,j), t in zip(edges, ts)) for s in self.spins]
        self.z = sum(self.weights)
        require(self.z > 0, 'positive partition function')
        self.G = [[F(sum(q*s[i]*s[j] for q,s in zip(self.weights,self.spins)),self.z)
                   for j in range(n)] for i in range(n)]
        require(all(F(sum(q*s[i] for q,s in zip(self.weights,self.spins)),self.z) == 0
                    for i in range(n)), 'zero means')
        self.cache = {}

    def marginal(self, S):
        S = tuple(S)
        if S not in self.cache:
            c = Counter()
            for q, s in zip(self.weights, self.spins):
                c[tuple(s[i] for i in S)] += q
            self.cache[S] = dict(c)
        return self.cache[S]

    def mean(self, i, A, pattern):
        z = num = 0
        for q, s in zip(self.weights, self.spins):
            if tuple(s[j] for j in A) == pattern:
                z += q
                num += q*s[i]
        require(z > 0, 'positive pattern mass')
        return F(num,z)

    def entropy(self, S):
        c = self.marginal(S)
        ans = (F(0),F(0))
        for q in c.values():
            ans = add(ans, scale(log_interval(F(q*2**len(S),self.z)), F(q,self.z)))
        COUNTS['complete_transcripts'] += len(c)
        return ans


def subsets(D):
    return [tuple(i for k,i in enumerate(D) if mask >> k & 1) for mask in range(1 << len(D))]


def check_model(name, n, edges, ts, D=None):
    law = Law(n,edges,ts)
    D = list(range(n)) if D is None else list(D)
    entropies = {}
    for S in subsets(D):
        ent = law.entropy(S)
        entropies[S] = ent
        chain = (F(0),F(0))
        for k,i in enumerate(S):
            A = S[:k]
            v = sum(law.G[i][j]**2 for j in A)
            m2 = m4 = F(0)
            step = (F(0),F(0))
            for pattern,q in law.marginal(A).items():
                m = law.mean(i,A,pattern)
                m2 += F(q,law.z)*m*m
                m4 += F(q,law.z)*m**4
                step = add(step,scale(binary_cost(m),F(q,law.z)))
            require(m2 <= v, name+': reveal variance')
            require(m4 <= 16*v*v, name+': fourth martingale moment')
            chain = add(chain,step)
            COUNTS['martingale_moment_bounds'] += 1
        require(ent[0] <= chain[1] and chain[0] <= ent[1], name+': entropy chain')
        E2 = sum(law.G[i][j]**2 for i,j in combinations(S,2))
        R4 = sum(sum(law.G[i][j]**2 for j in S[:k])**2 for k,i in enumerate(S))
        if E2:
            require(ent[1] <= LOG2[0]*E2, name+': deterministic budget')
            require(ent[1] <= E2/2+16*C4[0]*R4, name+': refined deterministic budget')
        else:
            require(ent == (0,0), name+': empty correlation entropy')
        COUNTS['deterministic_masks'] += 1
    # Independently check all one-step slopes, not merely the entropy formula.
    for i in D:
        other = [j for j in D if j != i]
        for A in subsets(other):
            for j in other:
                if j in A:
                    continue
                for pattern in law.marginal(A):
                    a = (law.mean(i,A+(j,),pattern+(1,))-law.mean(i,A+(j,),pattern+(-1,)))/2
                    require(0 <= a <= law.G[i][j], name+': DSS reveal slope')
                    COUNTS['conditional_influence_checks'] += 1
    density_vectors = [[F(1,5)]*len(D), [F(1,2)]*len(D),
                       [F(k+1,len(D)+3) for k in range(len(D))]]
    for pp in density_vectors:
        p = dict(zip(D,pp))
        ent = (F(0),F(0)); mass = F(0); direct_R4 = F(0)
        for S, value in entropies.items():
            q = prod(p[i] if i in S else 1-p[i] for i in D)
            mass += q
            ent = add(ent,scale(value,q))
            direct_R4 += q*sum(sum(law.G[i][j]**2 for j in S[:k])**2
                               for k,i in enumerate(S))
        require(mass == 1, 'mask normalization')
        E2 = sum(p[i]*p[j]*law.G[i][j]**2 for i,j in combinations(D,2))
        R4 = sum(p[i]*(sum(p[j]*law.G[i][j]**2 for j in D[:k])**2
                           +sum(p[j]*(1-p[j])*law.G[i][j]**4 for j in D[:k]))
                 for k,i in enumerate(D))
        E4 = sum(p[i]*p[j]*law.G[i][j]**4 for i,j in combinations(D,2))
        eta = max((sum(p[j]*law.G[i][j]**2 for j in D if j != i) for i in D),default=F(0))
        require(R4 == direct_R4, 'Bernoulli square expectation')
        require(R4 <= eta*E2+E4, 'dilute R4 bound')
        if E2:
            require(ent[1] <= LOG2[0]*E2, name+': random budget')
            require(ent[1] <= E2/2+16*C4[0]*R4, name+': refined random budget')
        else:
            require(ent == (0,0), 'independent entropy')
        COUNTS['independent_mask_budgets'] += 1
    COUNTS['models'] += 1
    return {'name':name,'vertices':n,'candidate_sites':len(D),'spin_configurations':2**n}


def run():
    require(__debug__, 'do not disable debug checks')
    models = []
    for t in (F(1,10),F(1,3),F(1,2),F(9,10),F(99,100)):
        models.append(check_model('edge-'+str(t),2,[(0,1)],[t]))
    models.append(check_model('independent-four',4,[],[]))
    models.append(check_model('disconnected-pairs',4,[(0,1),(2,3)],[F(1,2)]*2))
    models.append(check_model('path-three',3,[(0,1),(1,2)],[F(1,2)]*2))
    models.append(check_model('star-four',4,[(0,1),(0,2),(0,3)],[F(1,2)]*3))
    models.append(check_model('square',4,[(0,1),(1,2),(2,3),(3,0)],[F(1,3)]*4))
    models.append(check_model('complete-four',4,list(combinations(range(4),2)),[F(1,4)]*6))
    models.append(check_model('cycle-five-inhomogeneous',5,[(i,(i+1)%5) for i in range(5)],
                              [F(1,3),F(1,5),F(1,2),F(2,3),F(0)]))
    points = list(product(range(2),range(3)))
    edges = [(i,j) for i,j in combinations(range(6),2)
             if sum(abs(a-b) for a,b in zip(points[i],points[j])) == 1]
    models.append(check_model('grid-six',6,edges,[F(1,3)]*len(edges)))
    points = list(product(range(2),repeat=3))
    edges = [(i,j) for i,j in combinations(range(8),2)
             if sum(abs(a-b) for a,b in zip(points[i],points[j])) == 1]
    models.append(check_model('cube-hidden-vertices',8,edges,[F(1,4)]*len(edges),[0,1,2,4,7]))
    for k in range(-20,21):
        m = F(k,20); d = binary_cost(m)
        if m in (-1,0,1):
            if not m:
                require(d == (0,0), 'fair entropy')
            else:
                require(d == LOG2, 'deterministic entropy')
        else:
            require(d[1] <= LOG2[0]*m*m, 'binary coefficient')
            require(d[1] <= m*m/2+C4[0]*m**4, 'binary refined coefficient')
        COUNTS['binary_cost_bounds'] += 1
    # Dependent mask: both sites are present with probability p, otherwise neither.
    t,p = F(1,2),F(1,5)
    actual = scale(binary_cost(t),p)
    incorrect = scale(LOG2,p*p*t*t)
    require(actual[0] > incorrect[1], 'dependent-mask guard must reject p_i p_j')
    require(actual[1] <= LOG2[0]*p*t*t, 'correct pair inclusion budget')
    # Scalar regularized-determinant bounds, including strengths above the L2 threshold.
    for x in (F(1,100),F(1,10),F(1,2),F(1),F(2),F(5),F(20)):
        f = minus((x,x),log_interval(1+x))
        require(f[0] >= 0 and f[1] <= x*x/2, 'spectral entropy quadratic bound')
        gap = minus((x*x/2,x*x/2),f)
        require(gap[0] >= 0 and gap[1] <= x**3/3, 'spectral entropy cubic gap')
        exponent = F(-1,2)+x/(1+x)
        require((exponent < 0) == (x < 1), 'Gaussian second-moment threshold')
        if x < 1:
            require((1+x)**2*(-2*exponent) == 1-x*x, 'Gaussian squared-L2 integral')
        COUNTS['gaussian_spectral_checks'] += 1
    # Rational logarithm sanity identities have intersecting enclosures.
    for x in (F(1,97),F(2,5),F(7,3),F(99),F(1024)):
        zero = add(log_interval(x),log_interval(1/x))
        require(zero[0] <= 0 <= zero[1], 'log reciprocal')
        twice = minus(log_interval(x*x),scale(log_interval(x),2))
        require(twice[0] <= 0 <= twice[1], 'log square')
    sharp = binary_cost(F(999,1000))
    ratio = scale(sharp,F(1000000,998001))
    require(ratio[0] > LOG2[1]-F(1,100), 'near-sharp log2 coefficient')
    proof = UNIT/'work/sparse-transcript-entropy.md'
    return {
        'all_listed_checks_passed':True,
        'arithmetic':'Integer Gibbs weights and exact rationals; every logarithm enclosed by a positive atanh series with a rigorous rational tail.',
        'log_series_terms':TERMS,
        'log2_interval':[str(x) for x in LOG2],
        'counts':dict(sorted(COUNTS.items())),
        'models':models,
        'dependent_mask_counterexample':{
            'edge_tanh':str(t),'mask_pair_inclusion':str(p),
            'incorrect_product_inclusion':str(p*p),
            'actual_entropy_interval':[str(x) for x in actual],
            'false_bound_interval':[str(x) for x in incorrect]},
        'negative_controls_rejected':['internally dependent mask pair probability replaced by p_i p_j',
                                     'Gaussian likelihood L2 asserted finite at strength at least one'],
        'proof_sha256':hashlib.sha256(proof.read_bytes()).hexdigest(),
        'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'scope':'Finite full-record entropy, chain, influence and moment inequalities plus scalar Gaussian formulas only. General DSS, native critical bounds and conditional continuum entropy bracket rely on the written proof and explicit sources. No independent-agent, formal or full-history certification.'}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write',type=Path)
    args = parser.parse_args()
    text = json.dumps(run(),indent=2,sort_keys=True)+'\n'
    if args.write:
        args.write.parent.mkdir(parents=True,exist_ok=True)
        args.write.write_text(text)
    else:
        print(text,end='')
