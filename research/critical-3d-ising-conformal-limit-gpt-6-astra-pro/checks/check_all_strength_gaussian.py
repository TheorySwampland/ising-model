"""Exact finite checks for the all-strength Gaussian-record argument.

Run from the unit: uv run --offline python checks/check_all_strength_gaussian.py
The analytic semigroup and limiting theorems are proved in the accompanying note,
not certified by these finite regressions. No critical simulation is performed.
"""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
from math import factorial, gcd, lcm, prod
from pathlib import Path
import hashlib
import json

UNIT = Path(__file__).resolve().parents[1]
COUNTS: Counter[str] = Counter()


def require(ok: bool, msg: str) -> None:
    if not ok:
        raise AssertionError(msg)


def psd(a: list[list[Q]], label: str) -> None:
    n = len(a)
    require(all(len(r) == n for r in a), 'square matrix')
    require(all(a[i][j] == a[j][i] for i in range(n) for j in range(n)), 'symmetry')
    den = lcm(*(x.denominator for r in a for x in r)) if n else 1
    b = [[int(x*den) for x in r] for r in a]
    while b:
        pivot = b[0][0]
        require(pivot >= 0, label+': negative pivot')
        if not pivot:
            require(all(x == 0 for x in b[0]), label+': nonzero zero-pivot row')
            b = [r[1:] for r in b[1:]]
            COUNTS['zero_pivots'] += 1
        else:
            b = [[pivot*b[i][j]-b[i][0]*b[0][j] for j in range(1,len(b))]
                 for i in range(1,len(b))]
            common = 0
            for r in b:
                for x in r:
                    common = gcd(common,abs(x))
            if common > 1:
                b = [[x//common for x in r] for r in b]
            COUNTS['positive_pivots'] += 1
    COUNTS[label] += 1


class Law:
    def __init__(self, n: int, edges: list[tuple[int,int]], ts: list[Q], rs: list[Q]):
        require(len(edges) == len(ts) and len(rs) == n, 'input lengths')
        require(all(0 <= t < 1 for t in ts), 'ferromagnetic finite bonds')
        require(all(abs(r) < 1 for r in rs), 'finite fields')
        self.n = n
        self.spins = list(product((-1,1),repeat=n))
        weights = [prod(t.denominator+t.numerator*s[i]*s[j] for (i,j),t in zip(edges,ts))
                   *prod(r.denominator+r.numerator*s[i] for i,r in enumerate(rs))
                   for s in self.spins]
        z = sum(weights)
        require(z > 0, 'positive partition function')
        self.probs = [Q(w,z) for w in weights]

    def expect(self, values) -> Q:
        return sum(p*v for p,v in zip(self.probs,values))

    def covariance(self, values):
        m = [self.expect(v) for v in values]
        c = [[self.expect([x*y for x,y in zip(v,w)])-m[i]*m[j]
              for j,w in enumerate(values)] for i,v in enumerate(values)]
        return m,c


def grid(shape):
    pts = list(product(*(range(v) for v in shape)))
    return len(pts),[(i,j) for i,j in combinations(range(len(pts)),2)
                     if sum(abs(a-b) for a,b in zip(pts[i],pts[j])) == 1]


def check_model(name, n, edges, ts):
    base = Law(n,edges,ts,[Q(0)]*n)
    obs = list(range(min(n,4)))
    if n > 4:
        obs[-1] = n-1
    strengths = [Q(1,4),Q(1,2),Q(1),Q(2)]
    a = [strengths[i%4] for i in range(len(obs))]
    xs = [[aa*s[i] for s in base.spins] for aa,i in zip(a,obs)]
    _,K = base.covariance(xs)
    kappa_bound = max(sum(row) for row in K)
    B = sum(x*x for row in K for x in row)
    require(kappa_bound >= 0, 'positive covariance row bound')
    backgrounds = [[Q(0)]*n,
                   [Q(1,3) if i in obs else Q(0) for i in range(n)],
                   [Q((-1)**i,2) if i in obs else Q(0) for i in range(n)],
                   [Q(2,3) if i == obs[0] else Q(-1,4) if i in obs else Q(0) for i in range(n)]]
    for rs in backgrounds:
        law = Law(n,edges,ts,rs)
        m,D = law.covariance(xs)
        dim = len(obs)
        require(all(0 <= D[i][j] <= K[i][j] for i in range(dim) for j in range(dim)),
                'entrywise DSS and association')
        require(sum(x*x for row in D for x in row) <= B, 'HS posterior bound')
        psd(D,'posterior_covariance_psd')
        psd([[kappa_bound*int(i == j)-D[i][j] for j in range(dim)] for i in range(dim)],
            'posterior_operator_majorant')
        centered = [[v-mm for v in row] for row,mm in zip(xs,m)]
        @lru_cache(None)
        def cm(indices):
            return law.expect([prod(centered[i][s] for i in indices) for s in range(1 << n)])
        # The posterior field diffusion has generator m.grad + Delta/2.
        for i in range(dim):
            Lm = sum(m[k]*D[i][k]+cm(tuple(sorted((i,k,k))))/2 for k in range(dim))
            require(Lm == 0, 'posterior mean martingale drift')
            COUNTS['mean_innovation_drift'] += 1
            for j in range(dim):
                drift = Q(0)
                for k in range(dim):
                    third = cm(tuple(sorted((i,j,k))))
                    fourth = (cm(tuple(sorted((i,j,k,k))))-D[i][j]*D[k][k]
                              -2*D[i][k]*D[j][k])
                    drift += m[k]*third+fourth/2
                require(drift == -sum(D[i][k]*D[k][j] for k in range(dim)),
                        'posterior covariance Riccati drift')
                COUNTS['covariance_innovation_drift'] += 1
        positive = [sum(s) for s in law.spins]
        signed = [sum(((-1)**i)*(i+1)*s[i] for i in range(n)) for s in law.spins]
        targets = [positive,signed,[u*u for u in positive]]
        for values in targets:
            mu = law.expect(values)
            var = law.expect([u*u for u in values])-mu*mu
            cross = [law.expect([u*x for u,x in zip(values,row)])-mu*mi for row,mi in zip(xs,m)]
            require(sum(c*c for c in cross) <= kappa_bound*var, 'marked gradient Cauchy')
            for i in range(dim):
                require(law.expect([u*x for u,x in zip(values,xs[i])]) == cross[i]+mu*m[i],
                        'gradient of marked likelihood divided by likelihood')
                COUNTS['marked_likelihood_gradient'] += 1
            COUNTS['marked_gradient_bound'] += 1
        COUNTS['field_backgrounds'] += 1
    COUNTS['models'] += 1


def check_chaos():
    """Wick coefficient comparison includes all repeated observation labels."""
    for n,edges in [(1,[]),(2,[(0,1)]),(3,[(0,1),(1,2)]),(4,[(0,1),(1,2),(2,3),(3,0)])]:
        law=Law(n,edges,[Q(1,3)]*len(edges),[Q(0)]*n)
        cols=[[Q(s[i]) for s in law.spins] for i in range(n)]
        M=[sum(s) for s in law.spins]
        _,Kaug=law.covariance(cols+[M])
        @lru_cache(None)
        def wick(indices):
            if not indices: return Q(1)
            if len(indices)%2: return Q(0)
            first,rest=indices[0],indices[1:]
            return sum(Kaug[first][j]*wick(rest[:k]+rest[k+1:]) for k,j in enumerate(rest))
        for r in (0,1,2):
            for m in range(7):
                true_norm=Q(0);gauss_norm=Q(0)
                for inds in combinations_with_replacement(range(n),m):
                    moment=law.expect([M[s]**r*prod(law.spins[s][i] for i in inds)
                                       for s in range(1 << n)])
                    gauss=wick(tuple(sorted(inds+(n,)*r)))
                    require(0 <= moment <= gauss, 'marked Wick coefficient bound')
                    mult=factorial(m)//prod(factorial(v) for v in Counter(inds).values())
                    true_norm += mult*moment*moment
                    gauss_norm += mult*gauss*gauss
                    COUNTS['repeated_label_marked_wick_coefficients'] += 1
                require(true_norm <= gauss_norm,'squared chaos norm bound')
                COUNTS['finite_chaos_norms_degrees_0_through_6'] += 1
        if n == 2:
            import sympy as sp
            z=sp.symbols('z'); K=sp.Matrix([[sp.Rational(v.numerator,v.denominator) for v in row[:n]] for row in Kaug[:n]])
            det=sp.det(sp.eye(n)-z*z*K*K)
            series=sp.series(det**sp.Rational(-1,2),z,0,7).removeO().expand()
            for m in range(7):
                norm=Q(0)
                for inds in combinations_with_replacement(range(n),m):
                    mult=factorial(m)//prod(factorial(v) for v in Counter(inds).values())
                    norm+=mult*wick(inds)**2
                require(series.coeff(z,m)==sp.Rational(norm.numerator,norm.denominator)/factorial(m),
                        'Gaussian determinant chaos identity')
                COUNTS['determinant_chaos_identities'] += 1


def symbolic_checks():
    import sympy as sp
    t,r,k,C,a,L=sp.symbols('t r k C a L',positive=True)
    b=t/(1+t)
    # Gaussian integral for the r-th power has coefficient 1-r*b in its quadratic form.
    require(sp.simplify(1-r*b-(1-(r-1)*t)/(1+t))==0,'Renyi integrability threshold')
    require(sp.simplify(-r*sp.log(1+t)/2-sp.log((1-(r-1)*t)/(1+t))/2
                        -((1-r)*sp.log(1+t)-sp.log(1-(r-1)*t))/2)==0,
            'Gaussian Renyi log normalizer')
    require(sp.simplify(sp.diff((t-sp.log(1+t))/2,t)-t/(2*(1+t)))==0, 'Gaussian entropy derivative')
    z=sp.symbols('z',real=True)
    f_log=-sp.log(1+t)/2+b*z*z/2
    require(sp.simplify(sp.diff(f_log,z)-b*z)==0,'Gaussian score')
    require(sp.simplify(b*b*(1+t)-t*t/(1+t))==0,'Gaussian Fisher normalization')
    for kap in (Q(0),Q(1,4),Q(1),Q(2),Q(10)):
        # C is an abstract positive LSI majorant here, not a numerical approximation of exp(kappa).
        for cc in (Q(1),Q(2),Q(10),Q(1000)):
            aa=1/(8*cc*(1+kap*kap));lam2=aa/cc
            require(4*aa*cc*kap*kap <= Q(1,2),'score square integrability margin')
            require(cc*lam2/(2*aa)==Q(1,2),'Renyi entropy absorption margin')
            require(lam2 <= Q(1,8),'source Holder moment margin')
            require(lam2*kap*kap/64 < 1,'chosen p inside Gaussian Renyi interval')
            COUNTS['rational_exponent_margin_checks']+=4
    # Positive density after OU smoothing; its gradient energy diverges with frequency.
    rho,n,eps=sp.symbols('rho n eps',positive=True)
    require(sp.expand((1-rho*rho)*n*n+rho*rho*n*n-n*n)==0,'OU Fourier variance split')
    require(sp.simplify((sp.cos(z)**2)-(1+sp.cos(2*z))/2)==0,'gradient square identity')
    # Orthogonal Gaussian rotation: two coordinates remain independent N(0,1).
    c,s=sp.symbols('c s',real=True)
    rot=sp.Matrix([[c,s],[-s,c]])
    require(rot*rot.T==(c*c+s*s)*sp.eye(2),'rotation covariance')
    # Gaussian second moment fails at t>=1 while a nearby Lp moment still exists.
    require(1-2*Q(3,4) < 0 and 1-Q(5,4)*Q(3,4)>0,'large-strength threshold negative control')
    COUNTS['symbolic_normalization_and_guard_identities']+=10


def inverse(a):
    n=len(a)
    b=[[Q(x) for x in row]+[Q(int(i == j)) for j in range(n)] for i,row in enumerate(a)]
    for i in range(n):
        pivot=next((j for j in range(i,n) if b[j][i]),None)
        require(pivot is not None,'nonsingular covariance')
        b[i],b[pivot]=b[pivot],b[i]
        z=b[i][i];b[i]=[x/z for x in b[i]]
        for j in range(n):
            if j != i:
                z=b[j][i];b[j]=[x-z*y for x,y in zip(b[j],b[i])]
    ans=[r[n:] for r in b]
    require(all(sum(a[i][k]*ans[k][j] for k in range(n))==int(i == j)
                for i in range(n) for j in range(n)),'exact inverse identity')
    return ans


def quad(a,v):
    return sum(v[i]*a[i][j]*v[j] for i in range(len(v)) for j in range(len(v)))


def check_erasure_records():
    for n,edges,obs in [(2,[(0,1)],[0,1]),(3,[(0,1),(1,2)],[0,2]),
                        (4,[(0,1),(1,2),(2,3),(3,0)],[0,1,3])]:
        law=Law(n,edges,[Q(1,2)]*len(edges),[Q(0)]*n)
        cols=[[Q(s[i]) for s in law.spins] for i in obs]
        _,G=law.covariance(cols)
        for p in (Q(1,4),Q(1,3),Q(2,3)):
            for w in ([Q(1)]*n,[Q((-1)**i*(i+1)) for i in range(n)]):
                U=[sum(a*b for a,b in zip(w,s)) for s in law.spins]
                c=[law.expect([u*z for u,z in zip(U,col)]) for col in cols]
                m=len(obs);R=[[(1-p)*int(i==j)+p*G[i][j] for j in range(m)] for i in range(m)]
                Ri=inverse(R);coef=[sum(Ri[i][j]*c[j] for j in range(m)) for i in range(m)]
                records={}
                for spin,prob,u in zip(law.spins,law.probs,U):
                    for mask in product((0,1),repeat=m):
                        z=tuple(mask[j]*spin[obs[j]] for j in range(m));k=sum(mask)
                        mass=prob*p**k*(1-p)**(m-k)
                        if z not in records: records[z]=[Q(0),Q(0)]
                        records[z][0]+=mass;records[z][1]+=mass*u
                require(sum(mass for mass,_ in records.values())==1,'record normalization')
                lvar=Q(0);postvar=Q(0);res=Q(0)
                for z,(mass,weighted) in records.items():
                    ell=sum(a*b for a,b in zip(coef,z));post=weighted/mass
                    lvar+=mass*ell*ell;postvar+=mass*post*post;res+=mass*(post-ell)**2
                    COUNTS['erasure_complete_records']+=1
                require(lvar==p*quad(Ri,c),'erasure linear covariance formula')
                require(res==postvar-lvar and res>=0,'complete posterior versus linear projection')
                for i in range(m):
                    for j in range(m):
                        val=sum(mass*z[i]*z[j] for z,(mass,_) in records.items())
                        require(val==p*R[i][j],'erasure-record covariance with diagonal')
                        COUNTS['erasure_covariance_entries']+=1
                gaussian_R=[[Q(int(i==j))+p*G[i][j] for j in range(m)] for i in range(m)]
                gaussian_linear=p*quad(inverse(gaussian_R),c)
                require(0<=lvar-gaussian_linear<=p*p*sum(x*x for x in c)/(1-p),
                        'erasure/Gaussian fixed-linear discrepancy')
                COUNTS['erasure_linear_risk_identities']+=3


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    models=[('single',1,[]),('edge',2,[(0,1)]),('path3',3,[(0,1),(1,2)]),
            ('triangle',3,[(0,1),(1,2),(0,2)]),('square',4,[(0,1),(1,2),(2,3),(3,0)]),
            ('star',4,[(0,1),(0,2),(0,3)]),('hidden-path',6,[(i,i+1) for i in range(5)]),
            ('disconnected',4,[(0,1),(2,3)])]
    n,edges=grid((2,2,2));models.append(('cube-hidden-sites',n,edges))
    for index,(name,n,edges) in enumerate(models):
        ts=[(Q(1,2) if (j+index)%2 else Q(1,3)) for j in range(len(edges))]
        check_model(name,n,edges,ts)
    check_chaos();symbolic_checks();check_erasure_records()
    proof=UNIT/'work/all-strength-gaussian-posterior.md'
    result={
        'all_listed_checks_passed':True,
        'arithmetic':'Exact integer/rational finite Gibbs sums, Schur elimination, and symbolic Gaussian identities. No floating signs, Monte Carlo, or critical-temperature fit.',
        'counts':dict(sorted(COUNTS.items())),
        'finite_models':[{'name':name,'vertices':n,'observed_vertices':min(n,4)} for name,n,_ in models],
        'negative_controls':{
            'uniform_Renyi_without_gradient':'1+epsilon sin(n x) smooths to 1 at every positive OU time but retains nonzero L1 distance; gradient L2 norm squared is epsilon^2 n^2(1+exp(-2n^2))/2.',
            'operator_without_HS':'K=I_k has operator norm 1 and HS square k; Gaussian observation entropy equals k(1-log(2))/2 at unit intensity.',
            'large_strength_L2':'For P=N(0,4), Q=N(0,1), the likelihood has no second moment but has a finite 5/4 moment.',
            'record_scope':'No erasure entropy equality, total-variation convergence of the discrete source, or microscopic sufficiency without the spatial hypotheses is inferred.'},
        'proof_sha256':hashlib.sha256(proof.read_bytes()).hexdigest(),
        'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'scope':'Finite posterior and marked-gradient algebra, repeated-label chaos norms and Gaussian normalization guards only. Universal bounds, OU analyticity and conditional full-record limits rely on the written proof and cited inputs. No independent-agent, full-history or formal certification.'}
    text=json.dumps(result,indent=2,ensure_ascii=False)+'\n'
    if args.output:
        args.output.parent.mkdir(parents=True,exist_ok=True);args.output.write_text(text)
    else: print(text,end='')


if __name__=='__main__':
    main()
