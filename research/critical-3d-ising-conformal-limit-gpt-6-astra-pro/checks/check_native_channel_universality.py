"""Exact finite checks for native single-spin channel universality.
Run from the unit: uv run --offline python checks/check_native_channel_universality.py --write
No Monte Carlo, floating sign decisions, or universal theorem certification.
"""
from __future__ import annotations
import argparse
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
import hashlib
from itertools import combinations, product
import json
from math import prod
from pathlib import Path

UNIT = Path(__file__).resolve().parents[1]
COUNT = Counter()


def require(ok: bool, message: str) -> None:
    if not ok:
        raise AssertionError(message)


class Law:
    def __init__(self, n, edges=(), ts=(), custom=None):
        self.n = n
        self.spins = list(product((-1, 1), repeat=n))
        if custom is None:
            require(len(edges) == len(ts), 'edge/coupling lengths')
            require(all(0 <= t < 1 for t in ts), 'finite ferromagnetic couplings')
            self.weights = [prod(t.denominator+t.numerator*s[i]*s[j]
                                 for (i,j),t in zip(edges,ts)) for s in self.spins]
        else:
            self.weights = [Q(custom(s)) for s in self.spins]
        require(min(self.weights) > 0, 'positive finite atoms')
        self.z = sum(self.weights)
        self.probs = [Q(w, self.z) for w in self.weights]
        self.G = [[self.mean([s[i]*s[j] for s in self.spins]) for j in range(n)] for i in range(n)]
        require(all(self.mean([s[i] for s in self.spins]) == 0 for i in range(n)), 'centered spins')

    def mean(self, values):
        return sum(p*x for p,x in zip(self.probs,values))


@lru_cache(None)
def monomials(z):
    out = [Q(1)]
    for x in z:
        out += [x*a for a in out]
    return tuple(out)


class Experiment:
    def __init__(self, law, D, targets):
        self.law, self.D, self.targets = law, tuple(D), targets
        self.m = len(D)
        mons = [monomials(tuple(s[i] for i in D)) for s in law.spins]
        self.mom = [sum(p*v[k] for p,v in zip(law.probs,mons)) for k in range(1 << self.m)]
        self.marked = [[sum(p*u*v[k] for p,u,v in zip(law.probs,target,mons))
                        for k in range(1 << self.m)] for target in targets]
        self.mean = [v[0] for v in self.marked]

    def evaluate(self, channels, coefficients=None):
        info = [Q(0)]*len(self.targets)
        residual = [Q(0)]*len(self.targets)
        probs = Q(0)
        table = []
        for row in product(*channels):
            z = tuple(v[0] for v in row)
            nu = prod(v[1] for v in row)
            mz = monomials(z)
            L = sum(a*b for a,b in zip(self.mom,mz))
            require(L > 0, 'true output likelihood positive')
            prob = nu*L
            ps = [sum(a*b for a,b in zip(v,mz))/L for v in self.marked]
            for k,pred in enumerate(ps):
                info[k] += prob*(pred-self.mean[k])**2
                if coefficients is not None:
                    lift = sum(a*b for a,b in zip(coefficients[k],mz))
                    residual[k] += prob*(pred-lift)**2
            table.append((z,prob,tuple(ps)))
            probs += prob
            COUNT['complete_outputs'] += 1
        require(probs == 1, 'normalized complete transcript')
        return info,residual,table

    def binary_coefficients(self, rs):
        info,_,table = self.evaluate([binary(r) for r in rs])
        coeffs = []
        for target in range(len(self.targets)):
            a = []
            for k in range(1 << self.m):
                denom = prod(rs[i] for i in range(self.m) if k >> i & 1)
                c = sum(pred[target]*prod(int(z[i]/rs[i]) for i in range(self.m) if k >> i & 1)
                        for z,prob,pred in table)/Q(1 << self.m)/denom
                a.append(c)
            coeffs.append(a)
        return info,coeffs


def binary(r):
    r=Q(r)
    return ((-r,Q(1,2)),(r,Q(1,2)))


def erasure(q):
    q=Q(q)
    return tuple((z,p) for z,p in ((Q(0),1-q),(Q(-1),q/2),(Q(1),q/2)) if p)


def mixture(r):
    low,high=Q(r)/2,(1+Q(r))/2
    q=Q(r)**2
    weight=(high**2-q)/(high**2-low**2)
    require(0 < weight < 1, 'nondegenerate mixture')
    return ((-low,weight/2),(low,weight/2),(-high,(1-weight)/2),(high,(1-weight)/2))


def channel_q(ch):
    require(sum(p for z,p in ch) == 1, 'reference channel probability')
    require(sum(z*p for z,p in ch) == 0, 'symmetric channel mean')
    require(all(abs(z)<=1 and p>0 for z,p in ch), 'channel support')
    return sum(p*z*z for z,p in ch)


def local_checks(law, D, channels, target, envelope):
    for i in D:
        A=[j for j in D if j!=i]
        rest=[channels[D.index(j)] for j in A]
        spin_i=[s[i] for s in law.spins]
        Uspin=[a*b for a,b in zip(target,spin_i)]
        ex=Experiment(law,A,[spin_i,target,Uspin])
        _,_,table=ex.evaluate(rest)
        F=sum(envelope[x]*law.G[x][i] for x in range(law.n))
        eta=sum(channel_q(rest[k])*law.G[i][j]**2 for k,j in enumerate(A))
        mean_square=Q(0)
        for z,p,(m,u,us) in table:
            cov=us-m*u
            require(abs(m)<1, 'unobserved finite-energy spin')
            slope=cov/(1-m*m)
            require(abs(slope)<=F, 'DSS conditional slope bound')
            mean_square+=p*m*m
            COUNT['hybrid_conditional_slopes'] += 1
        require(mean_square<=eta, 'hybrid posterior-bias budget')
        COUNT['hybrid_bias_budgets'] += 1


def run_model(name, law, D, rs):
    n=law.n
    pos=[Q(1+(i%2),2) for i in range(n)]
    signed=[Q((-1)**i*(1+i%3),3) for i in range(n)]
    tpos=[sum(a*b for a,b in zip(pos,s)) for s in law.spins]
    tsigned=[sum(a*b for a,b in zip(signed,s)) for s in law.spins]
    tabs=[abs(x) for x in tsigned]
    targets=[tpos,tsigned,tabs]
    envelopes=[pos,list(map(abs,signed)),list(map(abs,signed))]
    ex=Experiment(law,D,targets)
    IB,coefs=ex.binary_coefficients(rs)
    qs=[r*r for r in rs]
    CE=[erasure(q) for q in qs]
    CM=[mixture(r) for r in rs]
    CH=[CE[k] if k%2==0 else CM[k] for k in range(len(D))]
    for ch,q in zip(CM,qs):
        require(channel_q(ch)==q, 'matched mean squared reliability')
    IE,RE,table=ex.evaluate(CE,coefs)
    IM,RM,_=ex.evaluate(CM,coefs)
    IH,RH,_=ex.evaluate(CH,coefs)
    for k,a in enumerate(envelopes):
        F={i:sum(a[x]*law.G[x][i] for x in range(n)) for i in D}
        xi=sum(qs[l]*F[i]**2*sum(qs[h]*law.G[i][j]**2 for h,j in enumerate(D) if i!=j)
               for l,i in enumerate(D))
        require(IB[k]<=IM[k]<=IE[k], 'complete mixture information order')
        require(IB[k]<=IH[k]<=IE[k], 'complete hybrid information order')
        require(IE[k]-IB[k]<=xi, 'erasure/binary quantitative gap')
        require(RE[k]==IE[k]-IB[k] and RM[k]==IM[k]-IB[k] and RH[k]==IH[k]-IB[k],
                'lifted square-free projection residual identity')
        for res in (RE[k],RM[k],RH[k]): require(0<=res<=xi, 'full amplitude remainder')
        COUNT['source_gap_bounds'] += 1
        COUNT['lifted_projection_identities'] += 3
    # Test full nonlinear slope bounds in a mixed experiment, not only erasures.
    local_checks(law,D,CH,tabs,envelopes[2])
    # Coordinate reliability continuity: these do not require matching q.
    small_rs=[r/2 for r in rs]
    I_small,_,_=ex.evaluate([binary(r) for r in small_rs])
    for k,a in enumerate(envelopes):
        budget=sum((r*r-(r/2)**2)*(sum(a[x]*law.G[x][i] for x in range(n)))**2 for i,r in zip(D,rs))
        require(0<=IB[k]-I_small[k]<=budget, 'binary reliability continuity')
        COUNT['reliability_continuity_bounds'] += 1
    # Independently recompute selected output probabilities and posterior means
    # from full spin sums, rather than the multilinear moment expansion.
    for z,prob,pred in table[::max(1,len(table)//12)]:
        nu=prod(dict(ch)[zi] for ch,zi in zip(CE,z))
        ws=[p*prod(1+zi*s[i] for i,zi in zip(D,z)) for p,s in zip(law.probs,law.spins)]
        mass=sum(ws)
        require(nu*mass==prob, 'direct spin-sum output normalization')
        for k,U in enumerate(targets):
            require(sum(w*u for w,u in zip(ws,U))/mass==pred[k], 'direct spin-sum Bayes posterior')
            COUNT['independent_direct_bayes_checks'] += 1
    COUNT['models'] += 1
    return {'model':name,'vertices':n,'observed':len(D),'spin_configurations':1<<n}


def grids(shape):
    pts=list(product(*(range(a) for a in shape)))
    edges=[(i,j) for i,j in combinations(range(len(pts)),2) if sum(abs(x-y) for x,y in zip(pts[i],pts[j]))==1]
    return len(pts),edges


def scalar_checks():
    for r in (Q(1,8),Q(1,3),Q(1,2),Q(3,4)):
        q=r*r
        C=mixture(r)
        for m in (Q(0),Q(1,10),Q(1,2),Q(9,10),Q(99,100)):
            u=m*m
            f=sum(p*z*z/(1-u*z*z) for z,p in C)
            b=q/(1-u*q);e=q/(1-u)
            require(b<=f<=e, 'scalar convex/chord channel order')
            gap=(1-u)**2*(e-b)
            exact=q*u*(1-q)*(1-u)/(1-q*u)
            require(gap==exact and 0<=gap<=q*u, 'posterior gap factor and bound')
            require((1-u)**2/(1-u*q)**2<=1, 'reliability derivative bound')
            COUNT['scalar_regression_checks'] += 1
    # Rational endpoint checks for the Gaussian proof's algebra only, not quadrature.
    for j in range(1,101):
        s=Q(j,100)
        lo=s/(1+s)
        require(s-lo==s*s/(1+s)<=s*s, 'Gaussian reliability shift algebra')
        COUNT['gaussian_shift_algebra_checks'] += 1


def examples_and_guards():
    law=Law(2,[(0,1)],[Q(1,2)])
    U=[s[0]+s[1] for s in law.spins]
    ex=Experiment(law,[0,1],[U])
    ib,c=ex.binary_coefficients([Q(1,2)]*2)
    ie,re,_=ex.evaluate([erasure(Q(1,4))]*2,c)
    xi=Q(9,128)
    require(ib[0]==1 and ie[0]==Q(33,32) and re[0]==Q(1,32), 'two-spin exact calibration')
    require(c[0]==[0,Q(4,3),Q(4,3),0], 'common lifted estimator')
    independent=Law(2)
    parity=[s[0]*s[1] for s in independent.spins]
    inp=Experiment(independent,[0,1],[parity])
    ib2,_,_=inp.evaluate([binary(Q(1,2))]*2)
    all_or_none=Q(1,4)*independent.mean([x*x for x in parity])
    require(ib2[0]==Q(1,16)<all_or_none, 'dependent mask must be rejected')
    four=Law(4,custom=lambda s:1+Q(1,2)*prod(s))
    require(all(four.G[i][j]==0 for i in range(4) for j in range(4) if i!=j),'four-body zero pair covariances')
    fx=Experiment(four,range(4),[[s[0] for s in four.spins]])
    ib4,_,_=fx.evaluate([binary(Q(1,2))]*4)
    ie4,_,_=fx.evaluate([erasure(Q(1,4))]*4)
    require(ie4[0]>ib4[0], 'four-body non-Ising countercontrol must fail Xi=0')
    # Zero-reliability observations carry no information; exact reveals are
    # the same experiment at the perfect endpoint, including mixed profiles.
    for rs in ((Q(0),Q(0)),(Q(0),Q(1)),(Q(1),Q(1))):
        i_b,_,_=ex.evaluate([binary(r) for r in rs])
        i_e,_,_=ex.evaluate([erasure(r*r) for r in rs])
        require(i_b==i_e, 'zero/perfect channel endpoint identity')
        COUNT['zero_perfect_endpoint_checks'] += 1
    return {
        'edge_calibration':{'erasure_information':str(ie[0]),'binary_information':str(ib[0]),
                            'projection_residual':str(re[0]),'upper_budget':str(xi),
                            'lift_coefficients':[str(x) for x in c[0]]},
        'dependent_mask_guard':{'all_or_none_information':str(all_or_none),'independent_binary_information':str(ib2[0]),
                                'false_diagonal_free_budget':'0','target':'product of two independent spins'},
        'four_body_guard':{'erasure_information':str(ie4[0]),'binary_information':str(ib4[0]),
                           'gap':str(ie4[0]-ib4[0]),'false_pair_Ising_budget':'0',
                           'law':'2^-4*(1+(1/2)*sigma_0*sigma_1*sigma_2*sigma_3)'}
    }


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--write',action='store_true');args=parser.parse_args()
    scalar_checks();examples=examples_and_guards();models=[]
    for t in (Q(0),Q(1,4),Q(1,2),Q(3,4)):
        models.append(run_model('edge-'+str(t),Law(2,[(0,1)],[t]),[0,1],[Q(1,2),Q(1,3)]))
    for shape in ((3,1,1),(4,1,1),(2,2,1),(2,3,1),(2,2,2)):
        n,e=grids(shape)
        ts=[Q(1,3) if k%2==0 else Q(1,2) for k in range(len(e))]
        D=list(range(min(n,4)))
        models.append(run_model('grid-'+str(shape),Law(n,e,ts),D,[Q(1,2) if k%2 else Q(2,3) for k in range(len(D))]))
    models.append(run_model('hidden-center-star',Law(5,[(0,i) for i in range(1,5)],[Q(1,2)]*4),[1,2,3,4],[Q(1,2)]*4))
    models.append(run_model('complete-five-hidden-vertex',Law(5,list(combinations(range(5),2)),[Q(1,4)]*10),[0,1,3,4],[Q(1,3)]*4))
    models.append(run_model('disconnected-six',Law(6,[(0,1),(2,3),(4,5)],[Q(1,2)]*3),[0,1,2,4],[Q(1,2)]*4))
    report={'all_exact_checks_passed':True,'arithmetic':'Integer Gibbs weights and exact rationals only; full finite outputs and posterior projections.',
            'counts':dict(sorted(COUNT.items())),'models':models,**examples,
            'negative_controls_rejected':['dependent coordinate masks treated as independent channels',
                                          'four-body spin law treated as pair-ferromagnetic Ising',
                                          'finite-scale reliability amplitudes discarded without their remainder'],
            'scope':'Listed finite channel/Ising identities and inequalities only. Gaussian reliability bounds and critical-scale rate use the written proof and primary DSS/ADC/DCP inputs. No simulation, whole-repository, independent-agent or formal certification.',
            'proof_sha256':hashlib.sha256((UNIT/'work/native-channel-universality.md').read_bytes()).hexdigest(),
            'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    text=json.dumps(report,indent=2,sort_keys=True)+'\n'
    if args.write:
        p=UNIT/'output/native-channel-universality-checks.json';p.write_text(text)
    print(text, end="")


if __name__=='__main__': main()
