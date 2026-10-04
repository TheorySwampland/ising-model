"""Exact tests for Schur pinning and the dilute-field covariance response.

Run: uv run --offline python checks/check_schur_pinning.py
No eigenvalue tolerances, critical simulation, or infinite-volume certification.
"""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
import hashlib
import json
from math import comb, gcd, lcm, prod
from pathlib import Path

UNIT = Path(__file__).resolve().parents[1]
COUNTS = Counter()


def require(ok, message):
    if not ok:
        raise AssertionError(message)


def mask(*indices):
    out = 0
    for i in indices:
        out ^= 1 << i
    return out


class Law:
    def __init__(self, n, edges, ts, rs=None):
        rs = [Q(0)]*n if rs is None else rs
        require(len(edges) == len(ts) and len(rs) == n, 'input lengths')
        require(all(0 <= t < 1 for t in ts), 'finite ferromagnetic couplings')
        require(all(-1 <= r <= 1 for r in rs), 'field tangents')
        spins = [tuple(1-2*((a >> i) & 1) for i in range(n)) for a in range(1 << n)]
        weights = [prod(t.denominator+t.numerator*s[i]*s[j] for (i,j),t in zip(edges,ts))
                   *prod(r.denominator+r.numerator*s[i] for i,r in enumerate(rs)) for s in spins]
        self.load(n, spins, weights)

    def load(self, n, spins, weights):
        self.n, self.spins, self.weights = n, spins, weights
        self.z = sum(weights)
        require(self.z > 0, 'positive partition sum')
        self.raw = {0: Q(1)}
        self.mean = [self.moment(i) for i in range(n)]
        self.C = [[self.moment(i,j)-self.mean[i]*self.mean[j] for j in range(n)] for i in range(n)]

    def moment(self, *indices):
        key = mask(*indices)
        if key not in self.raw:
            self.raw[key] = Q(sum(w*prod(s[i] for i in range(self.n) if key >> i & 1)
                                  for s,w in zip(self.spins,self.weights)), self.z)
        return self.raw[key]

    def conditional(self, pins):
        out = object.__new__(Law)
        weights = [w if all(s[i] == v for i,v in pins.items()) else 0
                   for s,w in zip(self.spins,self.weights)]
        out.load(self.n, self.spins, weights)
        return out

    def minus_third(self, b):
        m = self.mean
        return [[-self.moment(b,i,j)+m[b]*self.moment(i,j)+m[i]*self.moment(b,j)
                 +m[j]*self.moment(b,i)-2*m[b]*m[i]*m[j]
                 for j in range(self.n)] for i in range(self.n)]

    def source(self, w):
        xs = [sum(a*b for a,b in zip(w,s)) for s in self.spins]
        mu = Q(sum(p*x for p,x in zip(self.weights,xs)), self.z)
        var = Q(sum(p*x*x for p,x in zip(self.weights,xs)),self.z)-mu*mu
        return mu,var


def eye(n):
    return [[Q(int(i == j)) for j in range(n)] for i in range(n)]


def sub(a, b):
    return [[x-y for x,y in zip(ar,br)] for ar,br in zip(a,b)]


def mul(a, b):
    return [[sum(a[i][k]*b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def transpose(a):
    return [list(x) for x in zip(*a)]


def take(a, rows, cols):
    return [[a[i][j] for j in cols] for i in rows]


def inverse(a):
    n = len(a)
    out = [[Q(x) for x in row]+e for row,e in zip(a,eye(n))]
    for i in range(n):
        k = next((k for k in range(i,n) if out[k][i]),None)
        require(k is not None, 'singular inverse')
        out[i],out[k] = out[k],out[i]
        p = out[i][i]
        out[i] = [x/p for x in out[i]]
        for j in range(n):
            if j != i:
                p = out[j][i]
                out[j] = [x-p*y for x,y in zip(out[j],out[i])]
    ans = [row[n:] for row in out]
    require(mul(a,ans) == eye(n), 'inverse identity')
    COUNTS['verified_rational_inverses'] += 1
    return ans


def psd(a, label):
    n = len(a)
    require(all(len(row) == n for row in a), 'square matrix')
    require(all(a[i][j] == a[j][i] for i in range(n) for j in range(n)), 'symmetric matrix')
    den = lcm(*(Q(x).denominator for row in a for x in row)) if n else 1
    a = [[int(Q(x)*den) for x in row] for row in a]
    while a:
        p = a[0][0]
        require(p >= 0, label+': negative Schur pivot')
        if p == 0:
            require(all(x == 0 for x in a[0]), label+': nonzero zero-pivot row')
            a = [row[1:] for row in a[1:]]
            COUNTS['zero_schur_rows'] += 1
        else:
            a = [[p*a[i][j]-a[i][0]*a[0][j] for j in range(1,len(a))] for i in range(1,len(a))]
            d = 0
            for row in a:
                for x in row:
                    d = gcd(d,abs(x))
            if d > 1:
                a = [[x//d for x in row] for row in a]
            COUNTS['positive_schur_pivots'] += 1
    COUNTS[label] += 1


def conditioned_matrix(C, S, noise=Q(0)):
    n = len(C)
    a = take(C,S,S)
    for i in range(len(S)):
        a[i][i] += noise
    return sub(C,mul(mul(take(C,range(n),S),inverse(a)),take(C,S,range(n))))


def quad(a, w):
    return sum(w[i]*a[i][j]*w[j] for i in range(len(w)) for j in range(len(w)))


def grid(shape):
    pts = list(product(*(range(k) for k in shape)))
    edges = [(i,j) for i,j in combinations(range(len(pts)),2)
             if sum(abs(x-y) for x,y in zip(pts[i],pts[j])) == 1]
    return len(pts),edges


def check_model(name, n, edges, ts):
    base = Law(n,edges,ts)
    G = base.C
    fields = [[Q(1,3)]*n, [Q(1,2) if i%2 == 0 else Q(0) for i in range(n)],
              [Q(1,4) if i in (0,n-1) else Q(0) for i in range(n)]]
    for rs in fields:
        law = Law(n,edges,ts,rs)
        ci = inverse(law.C)
        for b in range(n):
            a = law.minus_third(b)
            mb = law.mean[b]
            coeff = 2*mb/(1-mb*mb)
            rank = [[coeff*law.C[i][b]*law.C[b][j] for j in range(n)] for i in range(n)]
            R = sub(a,rank)
            psd(R,'strengthened_matrix_ghs')
            require(all(R[b][j] == 0 for j in range(n)), 'second-pivot null row')
            deriv = mul(mul(ci,a),ci)
            deriv[b][b] -= coeff
            psd(deriv,'precision_derivative')
            COUNTS['repeated_label_pivot_rows'] += 1
        I = sorted(set([0,n-1]+[i for i,r in enumerate(rs) if r]))
        for inds in [list(range(n)),I]:
            C0 = take(G,inds,inds)
            shift = inverse(C0)
            for j,i in enumerate(inds):
                shift[j][j] += rs[i]*rs[i]/(1-rs[i]*rs[i])
            bound = inverse(shift)
            psd(sub(bound,take(law.C,inds,inds)),'finite_field_resolvent')
        S = [i for i,r in enumerate(rs) if r]
        if len(set(rs[i] for i in S)) == 1:
            r = rs[S[0]]
            noise = (1-r*r)/(r*r)
            bound = conditioned_matrix(G,S,noise)
            psd(sub(bound,law.C),'woodbury_covariance')
            for w in [[1]*n, [(-1)**i*(i+1) for i in range(n)], [int(i == n-1) for i in range(n)]]:
                v = quad(G,w)
                F = [sum(G[i][j]*w[j] for j in range(n)) for i in S]
                B = take(G,S,S)
                for i in range(len(S)):
                    B[i][i] += noise
                loss = quad(inverse(B),F)
                trial = sum(F)**2/sum(sum(row) for row in B)
                require(0 <= trial <= loss <= v, 'energy/trial bounds')
                require(law.source(w)[1] <= v-loss, 'signed-source suppression')
                COUNTS['source_energy_checks'] += 1
    subsets = [list(s) for k in range(1,min(n,3)+1) for s in combinations(range(n),k)] if n <= 4 else [[0],[0,n-1],[0,1,n-1]]
    for rs in [[Q(0)]*n, [Q(1,3) if i%2 == 0 else Q(1,5) for i in range(n)]]:
        law = Law(n,edges,ts,rs)
        for S in subsets:
            cond = law.conditional({i:1 for i in S})
            pins = [Q(1) if i in S else rs[i] for i in range(n)]
            direct = Law(n,edges,ts,pins)
            require(cond.C == direct.C and cond.mean == direct.mean, 'pin versus filtered probabilities')
            bound = conditioned_matrix(law.C,S)
            psd(sub(bound,cond.C),'hard_plus_schur')
            # Sequential minimization is a matrix identity, distinct from scalar cumulant iteration.
            seq = [row.copy() for row in law.C]
            for b in reversed(S):
                seq = sub(seq,[[seq[i][b]*seq[b][j]/seq[b][b] for j in range(n)] for i in range(n)])
            require(seq == bound, 'order-independent Schur elimination')
            COUNTS['pin_probability_and_sequential_checks'] += 1
    if n <= 4:
        rs = [Q(1,3) if i%2 == 0 else Q(1,5) for i in range(n)]
        law = Law(n,edges,ts,rs)
        ghost = Law(n+1,edges+[(i,n) for i in range(n)],ts+rs)
        for b in range(n):
            gh = lambda i,j: ghost.moment(i,j)
            T = [[gh(n,b)*gh(i,j)+gh(n,i)*gh(b,j)+gh(n,j)*gh(b,i)-ghost.moment(n,b,i,j)
                  for j in range(n+1)] for i in range(n+1)]
            sch = conditioned_matrix(T,[n,b])
            mb = law.mean[b]
            R = sub(law.minus_third(b),[[2*mb/(1-mb*mb)*law.C[i][b]*law.C[b][j]
                                       for j in range(n)] for i in range(n)])
            require(take(sch,range(n),range(n)) == R, 'two ghost pivots versus direct field cumulants')
            COUNTS['direct_ghost_second_schur'] += 1
    COUNTS['finite_models'] += 1


def check_packing():
    for ell in range(1,10):
        for K in range(1,10):
            for cutoff in range(K*ell+1):
                # Decreasing step profiles are the extreme rays of the finite monotone cone.
                lhs = sum(k*k for k in range(1,K+1) if k*ell <= cutoff)
                rhs = sum((r+1)**2 for r in range(min(cutoff,K*ell-1)+1))
                require(ell**3*lhs <= 3*rhs, 'monotone radial packing')
                COUNTS['monotone_step_packing'] += 1
            for k in range(1,K+1):
                s = sum(j*j for j in range((k-1)*ell+1,k*ell+1))
                require(3*s >= ell**3*k*k, 'shell block coefficient')
                require(24*k*k+2 <= 26*k*k, 'max-norm shell count')
                require((k+1)**2 <= 4*k*k+2, 'l1-shell lower coefficient')
                COUNTS['integer_shell_coefficients'] += 1


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output',type=Path,default=UNIT/'output/schur-pinning-checks.json')
    args = p.parse_args()
    models = [('independent-three',3,[],[]),('single',1,[],[])]
    for shape in [(2,1,1),(3,1,1),(2,2,1),(3,2,1),(2,2,2)]:
        n,e = grid(shape)
        for t in (Q(1,3),Q(2,3)):
            models.append((f'grid-{shape}-t-{t}',n,e,[t]*len(e)))
    models.append(('disconnected-unequal',4,[(0,1),(2,3)],[Q(1,2),Q(1,5)]))
    n,e = grid((2,2,2))
    models.append(('inhomogeneous-cube',n,e,[Q(0) if i%4 == 0 else Q(1,4) if i%4 == 1 else Q(1,2) for i in range(len(e))]))
    for row in models:
        check_model(*row)
    check_packing()
    stars=[]
    t=Q(1,2)
    for m in (1,2,3,5,7):
        n=m+1; e=[(0,i) for i in range(1,n)]
        law=Law(n,e,[t]*m); cond=law.conditional({0:1})
        a=1+m*t; v=a*a+m*(1-t*t)
        require(law.source([1]*n) == (0,v), 'star original variance')
        require(cond.source([1]*n) == (a,m*(1-t*t)), 'star pinned variance')
        require(cond.C == conditioned_matrix(law.C,[0]), 'star Schur equality')
        M4=sum(Q(comb(m,j)) * ((1-t)/2)**j * ((1+t)/2)**(m-j) * (m+1-2*j)**4 for j in range(m+1))
        require(M4 == Q(sum(p*sum(s)**4 for s,p in zip(law.spins,law.weights)),law.z), 'independent binomial fourth moment')
        for k in (1,2,7,31):
            total4=k*M4+3*k*(k-1)*v*v
            delta=(3*(k*v)**2-total4)/(2*(k*v)**2)
            require(delta == (3*v*v-M4)/(2*k*v*v), 'independent-block fourth scaling')
            require(0 <= delta <= Q(1,k), 'vanishing-defect calibration')
            COUNTS['star_block_gaussian_guards'] += 1
        stars.append({'leaves_per_star':m,'single_star_variance':str(v),'pinned_variance_fraction':str(m*(1-t*t)/v),'schur_surplus':'0'})
    for m in range(1,256):
        require(t*t*(m+1)**2 <= (1+m*t)**2+m*(1-t*t), 'uniform Lindeberg block bound')
        COUNTS['uniform_block_bounds'] += 1
    path=Law(3,[(0,1),(1,2)],[Q(1,2)]*2)
    Gsc=conditioned_matrix(path.C,[0,2])
    plus=path.conditional({0:1,2:1}); mixed=path.conditional({0:1,2:-1})
    require(Gsc[1][1] == Q(3,5) and plus.C[1][1] == Q(9,25) and mixed.C[1][1] == 1, 'mixed-pin guard')
    mixed_soft=Law(3,[(0,1),(1,2)],[Q(1,2)]*2,[Q(1,2),Q(0),Q(-1,2)])
    noisy=conditioned_matrix(path.C,[0,2],Q(3))
    require(mixed_soft.C[1][1] == 1 and noisy[1][1] == Q(15,17), 'mixed-field guard')
    edge=Law(2,[(0,1)],[Q(1,2)]); removed=Law(1,[],[])
    require(conditioned_matrix(edge.C,[0])[1][1] == Q(3,4) < removed.C[0][0], 'deletion is not conditioning')
    report={'all_exact_checks_passed':True,'counts':dict(sorted(COUNTS.items())),
            'arithmetic':'Exact integer spin weights, rational covariances/inverses, and fraction-free Schur sign tests.',
            'negative_controls_rejected':['all-plus conditioning comparison extended to mixed-sign pins','finite-field resolvent extended to mixed-sign fields','free vertex deletion identified with Gaussian conditioning'],
            'mixed_sign_guards':{'path_middle_plus_variance':'9/25','path_gaussian_conditional_variance':'3/5','path_middle_opposite_pin_variance':'1','mixed_soft_middle_variance':'1','mixed_soft_false_upper':'15/17'},
            'star_calibration':stars,
            'proof_sha256':hashlib.sha256((UNIT/'work/schur-pinning-capacity.md').read_bytes()).hexdigest(),
            'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'scope':'Listed finite algebra, pin/noise comparisons, and monotone shell packing only. The critical all-scale response is the written theorem using DSS, MMS and sliding-scale susceptibility; no critical simulation, original fourth-defect lower bound, all-history audit or independent/formal certification.'}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
    print(json.dumps(report,indent=2,sort_keys=True))


if __name__ == '__main__':
    main()
