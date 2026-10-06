"""Exact serial/parallel current-contact checks; no critical extrapolation.

Run with uv run --offline python checks/check_parallel_augmentation.py --output <path>.
The immutable prior oracle supplies finite spin sums and zero/even-positive/odd
current classes, summing all integer multiplicities without a cutoff.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
import hashlib
import itertools
import json
from pathlib import Path

import check_defect_controlled_hole_neutrality as base

BASE_SHA256 = '44a765d846599cca5ad663df4f6f37945be4004c7eb6a2b0f4c494638cd32dc6'
require = base.require


def series(a, b):
    x, u = a
    y, v = b
    return x*y, x*x*v+y*y*u-x*x*y*y


def parallel(a, b):
    x, u = a
    y, v = b
    return (x+y)/(1+x*y), 1-(1-u)*(1-v)/(1+x*y)**4


def leaf(t, s):
    return ('edge', F(t), F(s))


def join(op, a, b):
    require(op in ('series', 'parallel'), 'operation')
    return (op, a, b)


def build(expr):
    """Make a graph independently of current probabilities; merge only the ports."""
    if expr[0] == 'edge':
        t, s = expr[1:]
        return 2, [(0, 1)], [t], [s], (t, 2*t*t-t**4)
    A, B = build(expr[1]), build(expr[2])
    na, ea, ta, sa, va = A
    nb, eb, tb, sb, vb = B
    ma = {j: j for j in range(na)}
    mb = {}
    if expr[0] == 'series':
        mb[0] = 1
        mb[1] = na
        k = na+1
    else:
        mb[0], mb[1], k = 0, 1, na
    for j in range(2, nb):
        mb[j] = k
        k += 1
    new_edges = [(ma[a], ma[b]) for a, b in ea]+[(mb[a], mb[b]) for a,b in eb]
    # Keep ports 0,1 in each returned graph.
    right = mb[1]
    order = [0, right]+[j for j in range(k) if j not in (0, right)]
    remap = {old: new for new, old in enumerate(order)}
    new_edges = [(remap[a], remap[b]) for a,b in new_edges]
    value = series(va, vb) if expr[0] == 'series' else parallel(va, vb)
    return k, new_edges, ta+tb, sa+sb, value


class CurrentOracle:
    def __init__(self, model):
        self.m = model
        self.pair_terms = 0

    @lru_cache(None)
    def fixed(self, a, b):
        m = self.m
        g = m.covariance(m.all, a, b)
        if not g:
            return {}
        law = defaultdict(F)
        for _, bd, sup, mass in m.currents(m.all):
            if bd == (1 << a) ^ (1 << b):
                law[sup] += mass/(m.zcur(m.all)*g)
        require(sum(law.values(), F(0)) == 1, 'fixed current normalization')
        return dict(law)

    @lru_cache(None)
    def aug(self, a, b):
        m, law = self.m, defaultdict(F)
        for s, p in self.fixed(a,b).items():
            for t, r in self.fixed(0,0).items():
                self.pair_terms += 1
                law[m.component(s|t, a, m.all)] += p*r
        require(sum(law.values(), F(0)) == 1, 'augmented normalization')
        return dict(law)

    def collision(self, a,b,c,d):
        return sum((p*r for S,p in self.aug(a,b).items()
                    for T,r in self.aug(c,d).items() if S&T), F(0))

    def physical(self,a,b,c,d):
        return sum((p*r for S,p in self.fixed(a,b).items()
                    for T,r in self.fixed(c,d).items()
                    if self.m.component(S|T,a,self.m.all) >> c & 1), F(0))

    def spin_defect(self,a,b,c,d):
        m = self.m
        g = lambda x,y: m.covariance(m.all,x,y)
        fourth = sum((p*s[a]*s[b]*s[c]*s[d] for s,p in m.spin(m.all)[0]), F(0))
        return (g(a,b)*g(c,d)+g(a,c)*g(b,d)+g(a,d)*g(b,c)-fourth)/(2*g(a,b)*g(c,d))


def log_lower(q):
    """Exact lower bound for -log q, used only to certify an upper envelope."""
    require(0 < q <= 1, 'log domain')
    k = 0
    while q < F(1,2):
        q *= 2
        k += 1
    def part(x):
        return 2*sum((x**(2*j+1)/F(2*j+1) for j in range(32)),F(0))
    return k*part(F(1,3))+part((1-q)/(1+q))


def envelope_checks(t, eta):
    q = t*t
    require(0 <= q <= eta <= 1, 'rooted probability range')
    require(eta <= 2*t-2*t**3+t**4, 'polynomial envelope')
    if q:
        require(eta <= q*(1+6*log_lower(q)), 'six-log rational envelope')
    else:
        require(eta == 0, 'zero channel')


def small_checks():
    a = leaf(F(3,5),F(4,5))
    b = leaf(F(5,13),F(12,13))
    c = leaf(F(8,17),F(15,17))
    h = leaf(F(24,25),F(7,25))
    z = leaf(F(0),F(1))
    S = lambda x,y: join('series',x,y)
    P = lambda x,y: join('parallel',x,y)
    path3 = S(h,S(h,h))
    examples = [
        ('hexagon', P(path3,path3)),
        ('unequal-cycle', P(S(a,b),S(c,S(b,a)))),
        ('three-parallel-paths', P(P(S(a,b),S(b,c)),S(c,a))),
        ('nested-cycle', P(S(a,b),S(c,P(S(b,a),S(c,b))))),
        ('zero-parallel-branch', P(S(z,a),S(b,c))),
        ('disconnected-serial-branch', S(P(a,b),z)),
    ]
    reports = []
    for name, expr in examples:
        n,edges,tt,ss,(t,eta)=build(expr)
        w=tuple(int(j==0) for j in range(n));v=tuple(int(j==1) for j in range(n))
        m=base.Model(name,n,edges,tt,ss,w,v);o=CurrentOracle(m)
        actual_t=m.covariance(m.all,0,1)
        actual_eta=o.collision(0,0,1,1)
        require(actual_t==t, 'independent spin port composition')
        require(actual_eta==eta, 'independent raw four-current composition')
        require(o.physical(0,0,1,1)==o.spin_defect(0,0,1,1)==t*t,'rooted physical identity')
        envelope_checks(t,eta)
        reports.append({'name':name,'vertices':n,'edges':len(edges),'t':str(t),'q':str(t*t),
                        'eta':str(eta),'raw_augmented_support_pairs':o.pair_terms})
    # Four distinct marked endpoints: add two pendant source edges to the hexagon.
    n,edges,tt,ss,(t,eta)=build(P(path3,path3))
    edges += [(0,n),(1,n+1)];tt += [F(3,5),F(5,13)];ss += [F(4,5),F(12,13)]
    m=base.Model('hexagon-distinct-pendants',n+2,edges,tt,ss,(F(1),)*(n+2),(F(1),)*(n+2))
    o=CurrentOracle(m)
    require(o.physical(n,0,1,n+1)==o.spin_defect(n,0,1,n+1)==t*t,'four distinct physical channel')
    require(o.collision(n,0,1,n+1)==eta,'four distinct augmented channel')
    return reports, {'vertices':n+2,'edges':len(edges),'q':str(t*t),'eta':str(eta)}


def sharp_counterexamples():
    t=F(24,25);p=t*t
    q0=p**3;eta0=q0*(1+3*(1-p))
    g,eta=parallel((t**3,eta0),(t**3,eta0));q=g*g
    # phi(q) <= 1-(1-q)^2/2, so this is stronger than a log countercheck.
    gap=eta-(1-(1-q)**2/2)
    require(gap>0,'exact hexagon refutes unit log coefficient')
    require(gap==F(110461888905875669460134953151,71772748036239814986457405621468802),
            'fixed independent rational witness')
    relay=eta/q-1
    log_upper=(1-q)+(1-q)**2/(2*q)
    require(relay>log_upper, 'strict relay surplus over a log upper bound')
    serial=[]
    for n in (1, 8, 64, 512):
        Q=q**n; E=Q*(1+n*relay)
        require(E>Q*(1+n*log_upper) and E<=1, 'small-probability serial violation')
        serial.append({'blocks':n,'q_numerator_bits':Q.numerator.bit_length(),
                       'q_denominator_bits':Q.denominator.bit_length(),
                       'strict_log_upper_violation':True})
    wrong=1-(1-eta0)**2 # discards all induced pair-source sectors
    require(wrong!=eta,'discarding parallel source sectors fails')
    require(1-(1-eta0)**2/(1+q0)**2!=eta,'two rather than four denominator powers fails')
    # Common source on a genuinely interacting five-branch graph.
    t=F(2499,2501);p=t*t;m=12;k=5
    u=t**m;q1=u*u;eta1=q1*(1+m*(1-p));h=(1-eta1)/(1-q1)**2
    require(1-p<F(1,594),'analytic small-edge-failure budget')
    require(h<=F(m+1,2*m)/(1-2*(m-1)*(1-p))<F(9,16),'explicit branch failure bound')
    T,E=(u,eta1)
    for _ in range(k-1):T,E=parallel((T,E),(u,eta1))
    require((1-E)/(1-T*T)**2==h**k,'multiplicative normalized parallel failure')
    delta=(1+3*T)/(2*(1+T));theta=1-(1-E)/(2*(1+T)**2)
    require(4*h**k*(1+T)**2<16*F(9,16)**5<1,'common-source unit-log countercertificate')
    require(theta>1-(1-delta)**2/2,'common-source exact log-upper witness')
    return {'hexagon':{'q':str(q),'eta':str(eta),'eta_minus_quadratic_upper':str(gap),
                      'wrong_no_source_sectors':str(wrong),'serial_violations':serial},
            'common_source':{'vertices':57,'edges':60,'maximum_degree':5,'branches':k,'branch_length':m,
              'edge_tanh':str(t),'branch_failure_bound':'9/16',
              'failure_ratio_upper':str(16*F(9,16)**5),
              'delta':str(delta),'theta':str(theta),
              'verification':'exact proven block composition and analytic branch bound, not raw 57-site enumeration'}}


def algebra_checks():
    count=0
    for x,y in itertools.product([F(0),F(1,10),F(1,3),F(3,5),F(9,10),F(1)],repeat=2):
        f=lambda z:2*z-2*z**3+z**4
        t,e=series((x,f(x)),(y,f(y)))
        require(f(t)-e==x*y*(1-x)*(1-y)*(x*x*y*y+x*x*y+x*y*y-x*y+2),'series polynomial gap')
        t,e=parallel((x,f(x)),(y,f(y)))
        require(e==f(t),'parallel polynomial identity')
        count+=2
    require(2*(F(47,81)+F(47,81)**3/3)>F(5,4),'positive log-series margin')
    require(F(8)-9*F(17,64)>4,'parallel six-log surplus')
    # Fixed symbolic expression identities below are also derived in the proof;
    # these evaluations are regressions, not an all-variable polynomial certificate.
    for m in (1,2,5,10):
        edges=set()
        for j in range(m):
            v=[(2*j,j,0),(2*j+1,j,0),(2*j+2,j,0),(2*j+2,j+1,0),
               (2*j+1,j+1,0),(2*j,j+1,0)]
            edges.update(tuple(sorted((v[i],v[(i+1)%6]))) for i in range(6))
        tips=[]
        for x,y,z in [(0,0,0),(2*m,m,0)]:
            for sign in (-1,1):
                for j in range(m):
                    edges.add(tuple(sorted(((x,y,sign*j),(x,y,sign*(j+1))))))
                tips.append((x,y,sign*m))
        degree=defaultdict(int)
        for a,b in edges:
            require(sum(abs(x-y) for x,y in zip(a,b))==1,'nearest-neighbor subgraph edge')
            degree[a]+=1;degree[b]+=1
        require(len(edges)==10*m and max(degree.values())==4,'serial cubic geometry')
        require(min(max(abs(x-y) for x,y in zip(a,b)) for a,b in itertools.combinations(tips,2))==2*m,
                'four distinct labels uniformly separated')
        count+=3
    return count+2


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    old=Path(base.__file__).read_bytes()
    require(hashlib.sha256(old).hexdigest()==BASE_SHA256,'immutable oracle hash')
    rows,pendants=small_checks()
    report={'unit':'Ising 3.3.1','models':rows,'four_distinct_pendants':pendants,
            'counterexamples':sharp_counterexamples(),'algebra_checks':algebra_checks(),
            'scope':'Finite exact source-sector composition and analytic moduli; no critical-lattice extrapolation.',
            'base_checker_sha256':BASE_SHA256,'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    text=json.dumps(report,indent=2,ensure_ascii=False)+'\n'
    if args.output:args.output.parent.mkdir(parents=True,exist_ok=True);args.output.write_text(text)
    else:print(text,end='')

if __name__=='__main__':main()
