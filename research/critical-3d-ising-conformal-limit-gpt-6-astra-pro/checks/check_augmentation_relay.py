"""Exact finite oracles for augmentation relay costs; no critical extrapolation.

Run: uv run --offline python checks/check_augmentation_relay.py --output <path>
The pinned current oracle sums all multiplicities in three exact parity classes.
"""
from __future__ import annotations

import argparse
from collections import defaultdict, deque
from fractions import Fraction as F
from functools import lru_cache
import hashlib
import itertools
import json
import math
from pathlib import Path

import check_defect_controlled_hole_neutrality as base

BASE_SHA256 = '44a765d846599cca5ad663df4f6f37945be4004c7eb6a2b0f4c494638cd32dc6'
require, product = base.require, base.product


def path_edges(model, a, b):
    """A positive-edge path; called as a unique path only after forest validation."""
    previous = {a: None}
    todo = deque([a])
    while todo:
        x = todo.popleft()
        if x == b:
            break
        for j, (u, v) in enumerate(model.edges):
            if model.t[j] == 0 or x not in (u, v):
                continue
            y = v if x == u else u
            if y not in previous:
                previous[y] = (x, j)
                todo.append(y)
    if b not in previous:
        return None
    vertices, edges = {b}, []
    x = b
    while previous[x] is not None:
        x, j = previous[x]
        vertices.add(x)
        edges.append(j)
    return vertices, tuple(reversed(edges))


def is_forest(model):
    parents = list(range(model.n))
    def root(x):
        while parents[x] != x:
            x = parents[x]
        return x
    for j, (x, y) in enumerate(model.edges):
        if not model.t[j]:
            continue
        x, y = root(x), root(y)
        if x == y:
            return False
        parents[x] = y
    return True


class Oracle:
    def __init__(self, model):
        self.m = model
        self.current_terms = 0

    @lru_cache(None)
    def single(self, a, b):
        m = self.m
        g = m.covariance(m.all, a, b)
        if not g:
            return {}
        law = defaultdict(F)
        for state, bd, sup, mass in m.currents(m.all):
            if bd == (1 << a) ^ (1 << b):
                law[sup] += mass / (m.zcur(m.all) * g)
        require(sum(law.values(), F(0)) == 1, 'fixed-current normalization')
        return dict(law)

    @lru_cache(None)
    def augmented(self, a, b):
        m, law = self.m, defaultdict(F)
        for sup, prob in self.single(a, b).items():
            for other, p0 in self.single(0, 0).items():
                self.current_terms += 1
                law[m.component(sup | other, a, m.all)] += prob * p0
        require(sum(law.values(), F(0)) == 1, 'augmented normalization')
        return dict(law)

    def physical(self, a, b, c, d):
        m = self.m
        return sum((p1 * p2 for s1, p1 in self.single(a, b).items()
                    for s2, p2 in self.single(c, d).items()
                    if m.component(s1 | s2, a, m.all) >> c & 1), F(0))

    def collision(self, a, b, c, d):
        return sum((p1 * p2 for s1, p1 in self.augmented(a, b).items()
                    for s2, p2 in self.augmented(c, d).items() if s1 & s2), F(0))

    def spin_defect(self, a, b, c, d):
        m = self.m
        g = lambda x, y: m.covariance(m.all, x, y)
        fourth = sum((p * sig[a] * sig[b] * sig[c] * sig[d]
                      for sig, p in m.spin(m.all)[0]), F(0))
        return (g(a, b)*g(c, d)+g(a, c)*g(b, d)+g(a, d)*g(b, c)-fourth)/(2*g(a, b)*g(c, d))


def log_lower(x, terms=24):
    """Rational lower bound for -log(x), by range reduction and atanh series."""
    require(0 < x <= 1, 'log domain')
    y, k = x, 0
    while y < F(1, 2):
        y *= 2
        k += 1
    def series(z):
        return 2*sum((z**(2*j+1)/F(2*j+1) for j in range(terms)), F(0))
    return k*series(F(1, 3))+series((1-y)/(1+y))


def certify_modulus(delta, theta):
    require(0 <= delta <= theta <= 1, 'probability order')
    if delta == 0:
        require(theta == 0, 'zero branch')
    elif delta == 1:
        require(theta == 1, 'unit branch')
    else:
        require(theta <= delta*(1+log_lower(delta)), 'rational log-modulus certificate')


def forest_check(model):
    require(is_forest(model), 'forest guard')
    oracle, channels = Oracle(model), {}
    pairs = [(a, b) for a in range(model.n) for b in range(model.n)
             if model.covariance(model.all, a, b)]
    separated = 0
    for (a, b), (c, d) in itertools.product(pairs, repeat=2):
        A, _ = path_edges(model, a, b)
        B, _ = path_edges(model, c, d)
        if A & B:
            q, relay = F(1), F(0)
        else:
            candidates = [path_edges(model, x, y) for x in A for y in B]
            candidates = [r for r in candidates if r is not None]
            if not candidates:
                q, relay = F(0), F(0)
            else:
                _, corridor = min(candidates, key=lambda r: len(r[1]))
                q = product(model.t[j]**2 for j in corridor)
                relay = sum((1-model.t[j]**2 for j in corridor), F(0))
                separated += 1
        p, theta = oracle.physical(a, b, c, d), oracle.collision(a, b, c, d)
        require(p == oracle.spin_defect(a, b, c, d) == q, 'spin/current/corridor equality')
        require(theta == q*(1+relay), 'exact forest relay formula')
        native_mask = sum(1 << x for x in A)
        native_hit = sum((pr for C, pr in oracle.augmented(c, d).items() if C & native_mask), F(0))
        require(native_hit == q, 'one native versus one augmented is exact on a forest')
        certify_modulus(q, theta)
        channels[a, b, c, d] = (q, theta)
    Vw, Vv = model.variance(model.all, model.w), model.variance(model.all, model.v)
    delta, theta = F(0), F(0)
    for (a, b, c, d), (q, th) in channels.items():
        mass = (model.w[a]*model.w[b]*model.v[c]*model.v[d]
                *model.covariance(model.all, a, b)*model.covariance(model.all, c, d)/(Vw*Vv))
        delta += mass*q
        theta += mass*th
    cross = sum((pr*sum(w*x for w,x in zip(model.w,sig))*sum(v*x for v,x in zip(model.v,sig))
                 for sig,pr in model.spin(model.all)[0]), F(0))
    mixed_fourth = sum((pr*sum(w*x for w,x in zip(model.w,sig))**2*sum(v*x for v,x in zip(model.v,sig))**2
                        for sig,pr in model.spin(model.all)[0]), F(0))
    require(delta == (Vw*Vv+2*cross**2-mixed_fourth)/(2*Vw*Vv), 'original weighted fourth defect')
    certify_modulus(delta, theta)
    return {'name':model.name, 'fixed_channels':len(channels), 'nonempty_corridors':separated,
            'raw_augmented_support_pairs':oracle.current_terms, 'mixed_defect':str(delta),
            'weighted_augmented_collision':str(theta)}


def square_values(t):
    z = t*t
    q = 4*z*z/(1+z*z)**2
    R = (1-z)**2*(z+3)*(z**3-z*z+2*z+2)/(4*(1+z*z)**2)
    return q, q*(1+R)


def block_checks():
    spec = [(F(5,13),F(12,13)),(F(3,5),F(4,5)),(F(8,17),F(15,17))]
    reports, blocks = [], []
    for t,s in spec:
        m = base.Model('square',4,[(0,1),(1,2),(2,3),(3,0)],[t]*4,[s]*4,(1,0,0,0),(0,0,1,0))
        require(not is_forest(m), 'cycle rejected by forest routine')
        o = Oracle(m); q,eta = square_values(t)
        require(o.spin_defect(0,0,2,2) == o.physical(0,0,2,2) == q, 'square physical q')
        require(o.collision(0,0,2,2) == eta, 'square independent-current eta')
        require(eta <= q*(1+(1-q)+(1-q)**2/2), 'square quadratic log minorant')
        require(eta > 2*q-q*q, 'effective-edge geometry shortcut rejected')
        certify_modulus(q,eta)
        reports.append({'tangent':str(t),'q':str(q),'eta':str(eta),'false_edge_eta':str(2*q-q*q)})
        blocks.append((q,eta))
    t,s = spec[0]
    # A square and two bridges; no call to the series formula computes the oracle law.
    edges=[(0,1),(1,2),(2,3),(3,4),(4,1),(3,5)]
    tangents=[spec[1][0]]+[t]*4+[spec[2][0]]
    sech=[spec[1][1]]+[s]*4+[spec[2][1]]
    m=base.Model('edge-square-edge',6,edges,tangents,sech,(1,0,0,0,0,0),(0,0,0,0,0,1))
    o=Oracle(m)
    q1=spec[1][0]**2; q3=spec[2][0]**2
    qs=[q1,blocks[0][0],q3]; es=[2*q1-q1*q1,blocks[0][1],2*q3-q3*q3]
    Q=product(qs); Theta=Q*(1+sum((e/q-1 for q,e in zip(qs,es)),F(0)))
    require(o.physical(0,0,5,5)==o.spin_defect(0,0,5,5)==Q, 'block-chain physical')
    require(o.collision(0,0,5,5)==Theta, 'block-chain relay composition')
    certify_modulus(Q,Theta)
    # Two equal square blocks sharing exactly one articulation vertex.
    edges=[(0,1),(1,2),(2,3),(3,0),(2,4),(4,5),(5,6),(6,2)]
    m=base.Model('two-squares',7,edges,[t]*8,[s]*8,(1,0,0,0,0,0,0),(0,0,0,0,0,1,0))
    o=Oracle(m); q,e=blocks[0]; Q=q*q; Theta=Q*(1+2*(e/q-1))
    require(o.physical(0,0,5,5)==o.spin_defect(0,0,5,5)==Q, 'two-square physical')
    require(o.collision(0,0,5,5)==Theta, 'two-square raw composition')
    certify_modulus(Q,Theta)
    return {'squares':reports,'series_graphs':2,'series_current_terms':o.current_terms}



def polynomial_checks():
    """Clear denominators and compare exact coefficients, not values of t."""
    def add(a, b):
        return [((a[i] if i < len(a) else 0)+(b[i] if i < len(b) else 0))
                for i in range(max(len(a),len(b)))]
    def scale(a, c):
        return [c*x for x in a]
    def mul(a, b):
        out=[0]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b): out[i+j]+=x*y
        return out
    def power(a, k):
        out=[1]
        for _ in range(k): out=mul(out,a)
        return out
    def eq(a,b,label):
        require(all(x==0 for x in add(a,scale(b,-1))),label)
    # Enumerate two Bernoulli edge masks symbolically on the square.
    edges=[(0,1),(1,2),(2,3),(3,0)]
    def comp(mask,root):
        seen={root}
        for _ in range(4):
            for j,(a,b) in enumerate(edges):
                if mask>>j&1 and (a in seen or b in seen):seen.update([a,b])
        return seen
    T=[0]*9
    for a,b in itertools.product(range(16),repeat=2):
        if comp(a,0)&comp(b,2):
            k=a.bit_count()+b.bit_count()
            for j in range(9-k):T[k+j]+=(-1)**j*math.comb(8-k,j)
    eq(T,mul([0,0,1],mul([3,-2],[2,0,-3,2])),'Bernoulli square polynomial')
    D=[1,0,1];D2=power(D,2);D4=power(D,4);qn=[0,0,4]
    eta_num=add(add(D4,[-1]),T)
    Rnum=mul(power([1,-1],2),mul([3,1],[2,2,-1,1]));Rden=scale(D2,4)
    eq(mul(mul(eta_num,Rden),D2),mul(mul(D4,qn),add(Rden,Rnum)),'square relay rational identity')
    E=add(D2,scale(qn,-1))
    lhs=add(add(scale(mul(E,D2),4),scale(power(E,2),2)),scale(mul(Rnum,D2),-1))
    rhs=mul([0,1],mul(power([1,-1],4),[4,7,0,-2,-4,-1]))
    eq(lhs,rhs,'square positive log-minorant factorization')
    lhs=add(add(eta_num,scale(mul(qn,D2),-2)),power(qn,2))
    rhs=mul([0,0,1],mul(power([1,-1],4),[2,4,1]))
    eq(lhs,rhs,'effective-edge failure polynomial')
    return 4


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    base_hash=hashlib.sha256(Path(base.__file__).read_bytes()).hexdigest()
    require(base_hash==BASE_SHA256,'immutable base oracle')
    t,s=F(3,5),F(4,5);u,v=F(5,13),F(12,13)
    cases=[
        base.Model('edge',2,[(0,1)],[t],[s],(1,1),(1,1)),
        base.Model('unequal-path',4,[(0,1),(1,2),(2,3)],[t,u,F(8,17)],[s,v,F(15,17)],(1,2,0,1),(0,1,2,1)),
        base.Model('branched-tree',5,[(0,1),(1,2),(1,3),(3,4)],[u,t,u,t],[v,s,v,s],(1,1,1,1,1),(1,1,1,1,1)),
        base.Model('zero-edge-forest',5,[(0,1),(1,2),(2,3),(3,4)],[t,F(0),u,t],[s,F(1),v,s],(1,1,0,0,0),(0,0,1,1,1)),
    ]
    forest=[forest_check(m) for m in cases]
    blocks=block_checks()
    # Exact growing path algebra, including four distinct labels 0,m,2m,3m.
    p=t*t
    lengths=[1,2,4,8,16,32,64]
    long_paths=[]
    for length in lengths:
        q=p**length; theta=q*(1+length*(1-p));D4=2*t**(4*length)
        require(D4/(2*t**(2*length))==q,'four distinct collinear labels')
        certify_modulus(q,theta)
        long_paths.append({'length':length,'physical':str(q),'augmentation_ratio':str(theta/q)})
    report={'unit':'Ising 3.3.1','scope':'Exact finite forest and serial-block theorems only; no cubic critical comparison certified.',
            'forest_models':forest,'block_tests':blocks,'growing_path_algebra':long_paths,
            'fixed_channel_total':sum(r['fixed_channels'] for r in forest),
            'formal_polynomial_identities':polynomial_checks(),
            'negative_controls':['A uniform fixed-pair linear augmentation bound fails on long paths.',
                                 'A cycle cannot be replaced by one edge preserving only its two-point correlation.',
                                 'Disconnected zero-source-correlation channels are omitted, not divided by zero.'],
            'base_checker_sha256':base_hash,'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    text=json.dumps(report,ensure_ascii=False,indent=2)+'\n'
    if args.output:
        args.output.parent.mkdir(parents=True,exist_ok=True);args.output.write_text(text)
    else:print(text,end='')


if __name__=='__main__':main()
