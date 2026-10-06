"""Exact finite checks for source-weighted cycle-cut contact stability.

Run: uv run --offline python checks/check_cycle_cut_contact.py --output <path>
The immutable oracle sums all integer-current multiplicities in three classes.
Spin, FK, and current calculations are independent. No critical extrapolation.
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

import check_source_fan_lifting as base

BASE_SHA256 = 'e7fa77a12fdc325e2965eb54a20fea9c97ef31f737eea0c69755e2e254d3855c'
require = base.require


def log_lower(x: F, terms: int = 12) -> F:
    require(x >= 1, 'positive logarithm argument')
    power = 0
    while x >= 2:
        x /= 2
        power += 1
    def series(y):
        z = (y - 1) / (y + 1)
        return 2 * sum((z ** (2*j+1) / (2*j+1) for j in range(terms)), F(0))
    return power * series(F(2)) + series(x)


@lru_cache(None)
def model(n, edges):
    obj = base.Oracle(n, edges)
    obj.currents()
    return obj


def source_law(obj, w):
    """Raw common-source sums before normalization; independent physical OR sum."""
    arrays = obj.currents()
    size = 1 << len(obj.edges)
    zero = (0,) * size
    raw = []
    for a, wa in enumerate(w):
        if not wa:
            continue
        ar = [0] * size
        for b, wb in enumerate(w):
            if not wb:
                continue
            for mask, value in enumerate(arrays.get((1 << a) ^ (1 << b), zero)):
                ar[mask] += wa * wb * value
        raw.append((a, tuple(ar)))
    z = obj.zs[0]
    norm = sum(sum(row) for _, row in raw)
    if norm == 0:
        return F(0), F(0), F(0), {}, []
    moments = [sum((p * sum(x*y for x,y in zip(w,s))**k for s,p in obj.spins()), F(0)) for k in (2,4,6,8)]
    variance = moments[0]
    require(F(norm,z) == variance, 'raw source partition / independent variance')
    physical_num = 0
    for a, ra in raw:
        for c, rc in raw:
            for mask, value in enumerate(base.or_convolution(ra,rc)):
                if value and obj.component(mask,a) >> c & 1:
                    physical_num += value
    delta = (3*variance**2 - moments[1]) / (2*variance**2)
    require(F(physical_num,norm**2) == delta, 'physical contact / independent fourth cumulant')
    counts = defaultdict(int)
    for a, ar in raw:
        for mask, value in enumerate(base.or_convolution(ar,arrays[0])):
            if value:
                counts[obj.component(mask,a)] += value
    law = {c:F(value,norm*z) for c,value in counts.items()}
    require(sum(law.values()) == 1, 'augmented source law')
    theta = sum((p*q for c,p in law.items() for d,q in law.items() if c&d),F(0))
    return variance, delta, theta, law, moments


def components(n, edges, mask):
    parent = list(range(n))
    def root(i):
        while parent[i] != i:
            i = parent[i]
        return i
    for j,(u,v,_) in enumerate(edges):
        if mask >> j & 1:
            parent[root(u)] = root(v)
    groups = defaultdict(list)
    for i in range(n):
        groups[root(i)].append(i)
    return tuple(tuple(g) for g in groups.values())


def is_forest(n, edges):
    parent = list(range(n))
    def root(i):
        while parent[i] != i:
            i = parent[i]
        return i
    for u,v,r in edges:
        if r == 1:
            continue
        x,y = root(u),root(v)
        if x == y:
            return False
        parent[x] = y
    return True


def fk_check(obj, w, spin_moments):
    rows, norm = [], F(0)
    for mask in range(1 << len(obj.edges)):
        parts = components(obj.n,obj.edges,mask)
        mass = F(2)**len(parts)
        for j,(_,_,r) in enumerate(obj.edges):
            if mask >> j & 1:
                mass *= r*r-1
        a = [sum(w[i] for i in part) for part in parts]
        q = sum(x*x for x in a)
        fourth = 3*q*q-2*sum(x**4 for x in a)
        rows.append((mass,q,fourth))
        norm += mass
    require(sum(m*q for m,q,_ in rows)/norm == spin_moments[0], 'FK variance / spin')
    require(sum(m*f for m,_,f in rows)/norm == spin_moments[1], 'FK fourth / spin')
    for k in range(1,5):
        lhs = sum(m*q**k for m,q,_ in rows)/norm
        require(lhs <= spin_moments[k-1], 'conditional Jensen FK moment')
    return len(rows)


def run_graph(name,n,edges,w):
    obj = model(n,tuple(edges))
    v,delta,theta,law,moments = source_law(obj,w)
    fk_states = fk_check(obj,w,moments)
    potentials = [sum((wi*obj.moment((i,z)) for i,wi in enumerate(w)),F(0)) for z in range(n)]
    for z,f in enumerate(potentials):
        visit = sum((p for c,p in law.items() if c>>z&1),F(0))
        require(visit == f*f/v, 'one-visit identity')
        require(f**4 <= delta*v*v, 'DSS/GHS hidden-site influence bound')
    cut_checks = record_checks = forest_checks = 0
    samples = []
    for cut in range(1 << n):
        dw = tuple(0 if cut>>i&1 else wi for i,wi in enumerate(w))
        de = tuple(e for e in edges if not (cut & ((1<<e[0])|(1<<e[1]))))
        dobj = model(n,de)
        vd,dd,td,dlaw,dmom = source_law(dobj,dw)
        s = vd/v
        ell = 1-s
        h = sum((p for c,p in law.items() if c&cut),F(0))
        influence = sum((potentials[z]**2/v for z in range(n) if cut>>z&1),F(0))
        require(ell <= h <= min(F(1),influence), 'loss / escape / union bound')
        for c,p in law.items():
            if not c&cut:
                require(p <= s*dlaw.get(c,F(0)), 'source-normalized inside-record submeasure')
                record_checks += 1
        tv = (sum(abs(law.get(c,F(0))-dlaw.get(c,F(0))) for c in law.keys()|dlaw.keys())/2 if vd else F(1))
        require(tv == h, 'TV equals escape, with cemetery at zero source')
        require(theta <= 2*h-h*h+s*s*td, 'two-record restricted contact transfer')
        loss4 = moments[1]-(dmom[1] if dmom else 0)
        require(loss4 >= 0, 'positive-source fourth moment deletion order')
        remainder = 24*ell*log_lower(3/ell) if ell else F(0)
        require(loss4/v**2 <= remainder, 'fourth-moment entropy deletion bound')
        require(s*s*dd <= delta+remainder/2, 'unnormalized fourth defect transfer')
        if is_forest(n,de):
            require(td <= 2*dd, 'unchanged common-source forest theorem')
            require(theta <= 2*delta+2*h-h*h+remainder, 'cycle-cut comparison')
            forest_checks += 1
        cut_checks += 1
        if cut in (0,1,(1<<n)-1):
            samples.append({'cut':cut,'survival':str(s),'escape':str(h),'source_cost':str(influence),'remaining_forest':is_forest(n,de)})
    return {'name':name,'vertices':n,'edges':len(edges),'V':str(v),'delta':str(delta),'Theta':str(theta),'cuts':cut_checks,'inside_records':record_checks,'forest_cuts':forest_checks,'FK_states':fk_states,'sample':samples}


def partitions(items):
    if not items:
        yield ()
        return
    x,*tail = items
    for p in partitions(tail):
        yield ((x,),)+p
        for j in range(len(p)):
            yield p[:j]+((x,)+p[j],)+p[j+1:]


def rademacher_fourth(parts,w):
    a = [sum(w[i] for i in part) for part in parts]
    exact = sum(sum(x*y for x,y in zip(a,sign))**4 for sign in itertools.product((-1,1),repeat=len(a))) / F(2)**len(a)
    q = sum(x*x for x in a)
    return q,exact


def partition_check():
    ps = list(partitions(list(range(5))))
    w = (1,0,2,3,1)
    count = 0
    for big in ps:
        qh,mh = rademacher_fourth(big,w)
        for small in ps:
            if not all(any(set(a)<=set(b) for b in big) for a in small):
                continue
            for cut in (0,1,3,9,31):
                wd = tuple(0 if cut>>i&1 else wi for i,wi in enumerate(w))
                qd,md = rademacher_fourth(small,wd)
                require(0 <= mh-md <= 3*(qh*qh-qd*qd) <= 6*qh*(qh-qd), 'partition-refinement fourth bound')
                count += 1
    return count


def star_check():
    out = []
    for m in (2,3,5,10):
        n = m**6
        t = F(1,m**4)
        v = n+n*(n-1)*t*t
        dnum = n+4*n*(n-1)*t*t+n*(n-1)*(n*n+n-3)*t**4
        delta = dnum/v**2
        visit = (n*t)**2/v
        require(visit**2 <= delta, 'star squared influence guard')
        out.append({'m':m,'leaf_count':n,'delta_formula':str(delta),'hub_visit_formula':str(visit),'visit_squared_over_delta':str(visit**2/delta),'scope':'Closed formulas, not large-graph enumeration'})
    return out


def geometric_guards():
    edge = model(2,((0,1,F(2)),))
    v,_,_,law,_ = source_law(edge,(1,1))
    actual = law[1]
    wrong = (1/v)**2
    require(actual > wrong, 'reject squared survival in a single record')
    plus = [(sp,p) for sp,p in edge.spins() if sp[1] == 1]
    mass = sum((p for _,p in plus),F(0))
    mean = sum((p*sp[0] for sp,p in plus),F(0))/mass
    conditioned = 1-mean*mean
    deleted = model(2,()).moment((0,0))
    require(deleted != conditioned, 'free deletion is not spin conditioning')
    packing = []
    for side in range(2,17):
        used = set()
        count = 0
        for z in range(side):
            for x in range(0,side-1,2):
                for y in range(0,side-1,2):
                    square = {(x,y,z),(x+1,y,z),(x+1,y+1,z),(x,y+1,z)}
                    require(not used & square, 'vertex-disjoint cubic plaquettes')
                    used |= square
                    count += 1
        require(count == side*(side//2)**2, 'all-size plaquette formula regression')
        packing.append({'side':side,'plaquettes':count,'used_vertices':len(used)})
    for n in (3,5):
        star = model(n+1,tuple((0,i,F(2)) for i in range(1,n+1)))
        v,d,_,law,_ = source_law(star,(0,)+(1,)*n)
        t = F(3,5)
        expected_v = n+n*(n-1)*t*t
        expected_d = (n+4*n*(n-1)*t*t+n*(n-1)*(n*n+n-3)*t**4)/v**2
        require(v == expected_v and d == expected_d, 'small star formula / independent spin and current')
        require(sum((p for c,p in law.items() if c&1),F(0)) == (n*t)**2/v, 'small star hub visit')
    return {'wrong_single_record_survival':str(actual)+' > '+str(wrong),
            'free_deleted_variance':str(deleted),'spin_conditioned_variance':str(conditioned)},packing


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--output',required=True)
    args = ap.parse_args()
    require(hashlib.sha256(Path(base.__file__).read_bytes()).hexdigest() == BASE_SHA256, 'immutable oracle hash')
    r = F(2)
    configs = [
        ('edge',2,[(0,1,r)],(1,1)),
        ('triangle',3,[(0,1,r),(1,2,F(3,2)),(2,0,F(4,3))],(1,2,1)),
        ('square-tail',5,[(0,1,r),(1,2,r),(2,3,r),(3,0,r),(3,4,F(3,2))],(1,0,2,1,1)),
        ('K4',4,[(i,j,F(3,2)) for i in range(4) for j in range(i+1,4)],(1,1,2,1)),
        ('three-pages',5,[(0,1,r)]+[(u,j,F(3,2)) for j in (2,3,4) for u in (0,1)],(0,1,1,2,1)),
        ('nonuniform-cycle',6,[(i,(i+1)%6,F(2) if i%2 else F(3,2)) for i in range(6)],(1,2,0,1,1,2)),
        ('disconnected-zero',5,[(0,1,F(2)),(1,2,F(1)),(2,3,F(3,2)),(3,4,F(2)),(4,2,F(2))],(1,0,1,2,0)),
    ]
    rows = []
    for config in configs:
        rows.append(run_graph(*config))
        print(config[0], 'passed',flush=True)
    guards,packing = geometric_guards()
    report = {'unit':'Ising 3.3.1','models':rows,'partition_refinements':partition_check(),'star_guard':star_check(),
              'negative_control':guards,'cubic_plaquette_packing':packing,'independent_small_star_checks':2,
              'scope':'Finite source/FK/current checks. Written proof, not enumeration, establishes general and critical assertions.',
              'immutable_oracle_sha256':BASE_SHA256,'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    Path(args.output).write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n')


if __name__ == '__main__':
    main()
