"""Exact finite checks for uniform four-terminal source-fan lifting.

Run: uv run --offline python checks/check_source_fan_lifting.py --output <path>
All integer current multiplicities are summed in zero/positive-even/odd classes.
OR convolution uses exact integer subset transforms, independent of spin sums.
No finite check certifies a critical scaling limit or a general contact modulus.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache, reduce
import hashlib
import itertools
import json
import math
from pathlib import Path


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def prod(values):
    out = 1
    for x in values:
        out *= x
    return out


def tangent(r):
    """r=exp(K), a positive rational; return tanh(K), sech(K)."""
    return (r*r-1)/(r*r+1), 2*r/(r*r+1)


def or_convolution(a, b):
    n = len(a)
    require(n == len(b) and n & (n-1) == 0, 'OR array size')
    aa, bb = list(a), list(b)
    step = 1
    while step < n:
        for start in range(0, n, 2*step):
            for i in range(start, start+step):
                aa[i+step] += aa[i]
                bb[i+step] += bb[i]
        step *= 2
    out = [x*y for x,y in zip(aa,bb)]
    step = 1
    while step < n:
        for start in range(0, n, 2*step):
            for i in range(start, start+step):
                out[i+step] -= out[i]
        step *= 2
    require(all(x >= 0 for x in out), 'nonnegative OR convolution')
    return tuple(out)


class Oracle:
    def __init__(self, n, edges):
        # edge triples (u,v,r=exp(K)), r>=1 rational
        self.n, self.edges = n, tuple(edges)
        self.ts = tuple(tangent(r)[0] for _,_,r in self.edges)
        self.ss = tuple(tangent(r)[1] for _,_,r in self.edges)
        require(all(r >= 1 for _,_,r in self.edges), 'ferromagnetic finite coupling')
        self.weights = []
        self.scale = 1
        for t,s in zip(self.ts,self.ss):
            ws = (F(1), (1-s)/s, t/s)
            den = math.lcm(*(x.denominator for x in ws))
            self.weights.append(tuple(int(x*den) for x in ws))
            self.scale *= den

    @lru_cache(None)
    def spins(self):
        rows = []
        total = F(0)
        for sigma in itertools.product((-1,1), repeat=self.n):
            mass = prod(1+t*sigma[u]*sigma[v] for (u,v,_),t in zip(self.edges,self.ts))
            rows.append((sigma,mass))
            total += mass
        self.spin_z = total/F(2)**self.n/prod(self.ss)
        return tuple((s,p/total) for s,p in rows)

    def moment(self, labels):
        return sum((p*prod(s[i] for i in labels) for s,p in self.spins()), F(0))

    @lru_cache(None)
    def currents(self):
        arrays = defaultdict(lambda: [0]*(1 << len(self.edges)))
        self.class_rows = []
        for classes in itertools.product(range(3), repeat=len(self.edges)):
            mass = prod(ws[c] for ws,c in zip(self.weights,classes))
            if not mass:
                continue
            bd, support = 0, 0
            for j,(c,(u,v,_)) in enumerate(zip(classes,self.edges)):
                if c:
                    support |= 1 << j
                if c == 2:
                    bd ^= (1 << u) ^ (1 << v)
            arrays[bd][support] += mass
            self.class_rows.append((classes,bd,support,mass))
        self.arrays = {a:tuple(v) for a,v in arrays.items()}
        self.zs = {a:sum(v) for a,v in self.arrays.items()}
        self.spins()
        require(F(self.zs[0],self.scale) == self.spin_z, 'independent spin/current partition')
        for a,z in self.zs.items():
            labels = tuple(i for i in range(self.n) if a >> i & 1)
            require(F(z,self.zs[0]) == self.moment(labels), 'all source partitions versus spin moments')
        return self.arrays

    def boundary(self, labels):
        return reduce(lambda a,i:a^(1 << i), labels, 0)

    @lru_cache(None)
    def component(self, support, root):
        seen = 1 << root
        while True:
            old = seen
            for j,(u,v,_) in enumerate(self.edges):
                if support >> j & 1 and seen & ((1 << u)|(1 << v)):
                    seen |= (1 << u)|(1 << v)
            if seen == old:
                return seen

    @lru_cache(None)
    def double_support(self, a, b):
        self.currents()
        require(self.zs.get(a,0) > 0 and self.zs.get(b,0) > 0, 'feasible current sources')
        return or_convolution(self.arrays[a],self.arrays[b])

    def rootlaw(self, pair):
        a,b = pair
        bd = self.boundary(pair)
        array = self.double_support(bd,0)
        den = self.zs[bd]*self.zs[0]
        law = defaultdict(F)
        for mask,mass in enumerate(array):
            if mass:
                law[self.component(mask,a)] += F(mass,den)
        require(sum(law.values()) == 1, 'augmented root law')
        return dict(law)

    def fixed_contacts(self, labels):
        a,b,c,d = labels
        ab,cd = self.boundary((a,b)),self.boundary((c,d))
        array = self.double_support(ab,cd)
        num = sum(mass for mask,mass in enumerate(array) if mass and self.component(mask,a) >> c & 1)
        physical = F(num,self.zs[ab]*self.zs[cd])
        g1,g2 = self.moment((a,b)),self.moment((c,d))
        d4 = g1*g2+self.moment((a,c))*self.moment((b,d))+self.moment((a,d))*self.moment((b,c))-self.moment(labels)
        require(physical == d4/(2*g1*g2), 'fixed contact / fourth spin cumulant')
        l1,l2 = self.rootlaw((a,b)),self.rootlaw((c,d))
        augmented = sum((x*y for s,x in l1.items() for t,y in l2.items() if s&t),F(0))
        return physical,augmented

    def mixed(self, w, v):
        self.currents()
        def var(w):
            return sum((p*sum(a*b for a,b in zip(w,s))**2 for s,p in self.spins()), F(0))
        vw,vv = var(w),var(v)
        cov = sum((p*sum(a*b for a,b in zip(w,s))*sum(a*b for a,b in zip(v,s)) for s,p in self.spins()),F(0))
        fourth = sum((p*sum(a*b for a,b in zip(w,s))**2*sum(a*b for a,b in zip(v,s))**2 for s,p in self.spins()),F(0))
        delta = (vw*vv+2*cov*cov-fourth)/(2*vw*vv)
        def source(w,variance):
            rows = []
            law = defaultdict(F)
            for a,wa in enumerate(w):
                for b,wb in enumerate(w):
                    if not wa*wb:
                        continue
                    bd = self.boundary((a,b))
                    g = F(self.zs.get(bd,0),self.zs[0])
                    if not g:
                        continue
                    probability = wa*wb*g/variance
                    rows.append(((a,b),probability))
                    for vertices,p in self.rootlaw((a,b)).items():
                        law[vertices] += probability*p
            require(sum(p for _,p in rows) == 1, 'G-weighted original endpoint pairs')
            return rows,dict(law)
        rw,lw = source(w,vw)
        rv,lv = source(v,vv)
        theta = sum((p*q for s,p in lw.items() for t,q in lv.items() if s&t),F(0))
        direct = sum((p*q*self.fixed_contacts(a+b)[0] for a,p in rw for b,q in rv),F(0))
        require(direct == delta, 'independent original physical source average')
        return vw,vv,cov,delta,theta


def log_interval(r, terms=24):
    require(1 <= r <= 2, 'small rational fan strength')
    z = (r-1)/(r+1)
    lo = 2*sum((z**(2*j+1)/F(2*j+1) for j in range(terms)),F(0))
    tail = 2*z**(2*terms+1)/(F(2*terms+1)*(1-z*z))
    return lo,lo+tail


def verify_minimal_sector(core, source):
    """Unnormalized degree-one fan coefficient / its independently computed mass."""
    variance = sum((p*sum(w*x for w,x in zip(source,s))**2 for s,p in core.spins()),F(0))
    core.currents()
    direct, target = {}, {}
    total = F(0)
    for classes,bd,mask,raw in core.class_rows:
        for a,wa in enumerate(source):
            for b,wb in enumerate(source):
                if wa*wb and bd == core.boundary((a,b)):
                    value = F(raw,core.scale)*wa*wb
                    direct[a,b,classes] = value
                    total += value
                    target[a,b,classes] = F(raw,core.zs[0])*wa*wb/variance
    require(total == variance*core.spin_z, 'minimal fan coefficient = V Z_H')
    require({r:p/total for r,p in direct.items()} == target, 'full tagged minimal-sector reconstruction')
    return len(direct)


def run_model(name,n,edges,w,v,r):
    core = Oracle(n,edges)
    vw,vv,cov,delta,theta = core.mixed(w,v)
    fan_edges = list(edges)
    for terminal,source in ((n,w),(n+1,w),(n+2,v),(n+3,v)):
        for x,weight in enumerate(source):
            require(weight.denominator == 1 and weight >= 0, 'integer source for exact rational fan couplings')
            if weight:
                fan_edges.append((terminal,x,r**int(weight)))
    fan = Oracle(n+4,fan_edges)
    p_fan,t_fan = fan.fixed_contacts((n,n+1,n+2,n+3))
    # h=log(r); alpha=h sqrt(V_w), beta=h sqrt(V_v).
    zl=fan.zs[0]/F(fan.scale)/core.spin_z
    aw=fan.zs[fan.boundary((n,n+1))]/F(fan.scale)/core.spin_z
    av=fan.zs[fan.boundary((n+2,n+3))]/F(fan.scale)/core.spin_z
    # Exact spin hyperbolic identities, computed independently from the core rows.
    vacuum=source_w=source_v=cross=four=F(0)
    for sigma,prob in core.spins():
        x=sum(a*b for a,b in zip(w,sigma)); y=sum(a*b for a,b in zip(v,sigma))
        rx,ry=r**int(x),r**int(y)
        cx,sx=(rx+1/rx)/2,(rx-1/rx)/2
        cy,sy=(ry+1/ry)/2,(ry-1/ry)/2
        vacuum+=prob*cx*cx*cy*cy
        source_w+=prob*sx*sx*cy*cy
        source_v+=prob*cx*cx*sy*sy
        cross+=prob*sx*cx*sy*cy
        four+=prob*sx*sx*sy*sy
    require((zl,aw,av)==(vacuum,source_w,source_v), 'three exact fan source partition formulas')
    require(p_fan == (aw*av+2*cross*cross-vacuum*four)/(2*aw*av), 'full fan four-spin formula')
    require(fan.moment((n,n+2))==cross/vacuum, 'cross-terminal covariance formula')
    lo,hi=log_interval(r)
    # Exact minimal masses contain log(r)^4; bracket with rational intervals.
    g2lo=lo**4*vw*vv/(aw*av); g2hi=hi**4*vw*vv/(aw*av)
    g4lo,g4hi=g2lo/vacuum**2,g2hi/vacuum**2
    require(0<=g2lo<=g2hi<=1 and 0<=g4lo<=g4hi<=1,'nonvacuous good-event probability brackets')
    require(g2lo*delta <= p_fan <= 1-g2lo*(1-delta), 'physical mixture lower/upper bounds')
    require(g4lo*theta <= t_fan <= 1-g4lo*(1-theta), 'augmented mixture lower/upper bounds')
    require(abs(p_fan-delta) <= 16*hi**2*max(vw,vv), 'quadratic physical error bound')
    require(abs(t_fan-theta) <= 32*hi**2*max(vw,vv), 'quadratic augmented error bound')
    # Check opposite repeated root comparison is a genuinely different quantity.
    repeated_q,repeated_eta=fan.fixed_contacts((n,n,n+2,n+2))
    records=verify_minimal_sector(core,w)+verify_minimal_sector(core,v)
    return dict(name=name,core_vertices=n,fan_vertices=n+4,fan_edges=len(fan_edges),
                core_current_class_states=len(core.class_rows),fan_current_class_states=len(fan.class_rows),
                minimal_tagged_records=records,delta=str(delta),theta=str(theta),
                fan_physical=str(p_fan),fan_augmented=str(t_fan),
                repeated_root_physical=str(repeated_q),repeated_root_augmented=str(repeated_eta),
                # Rounded DOWN for readable output only; all checks above use the full rational intervals.
                good_physical_lower=str(F(int(g2lo*10**12),10**12)),
                good_augmented_lower=str(F(int(g4lo*10**12),10**12)),
                physical_error=str(abs(p_fan-delta)),augmented_error=str(abs(t_fan-theta)))


def main():
    parser=argparse.ArgumentParser(); parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    specs=[
        ('one-spin',1,[],[1],[1],F(17,16)),
        ('edge-common',2,[(0,1,F(2))],[1,1],[1,1],F(33,32)),
        ('edge-unequal-source',2,[(0,1,F(3,2))],[1,2],[2,1],F(65,64)),
        ('hidden-middle',3,[(0,1,F(2)),(1,2,F(3,2))],[1,0,1],[1,0,1],F(33,32)),
        ('different-positive-sources',3,[(0,1,F(3,2)),(1,2,F(4,3))],[1,1,0],[0,1,1],F(33,32)),
        ('disconnected-source-components',2,[],[1,0],[0,1],F(17,16)),
    ]
    rows=[run_model(name,n,edges,tuple(map(F,w)),tuple(map(F,v)),r) for name,n,edges,w,v,r in specs]
    one=rows[0]
    require(one['delta']=='1' and one['fan_physical']=='1' and one['fan_augmented']=='1','one-spin fixed four leaves always meet')
    require(F(one['repeated_root_physical'])<F(1,1000),'wrong repeated-root replacement fails')
    # Four rational substitutions y=e^(2 lambda^2); the general factorization is in the proof.
    gaussian=[]
    for y in (F(5,4),F(3,2),F(2),F(3)):
        a=(y**4-1)/8; c=(y**4+4*y+3)/8; t=(y**4-4*y+3)/8
        value=(3*a*a-c*t)/(2*a*a)
        require(value==1-4/(1+y*y)**2,'Gaussian fan defect closed form')
        gaussian.append(str(value))
    # Normalization/curvature leading coefficient formal moments.
    # A=lambda^2+(4/3)m4 lambda^4+..., C=1+2lambda^2+..., T=m4 lambda^4+...
    # Independent-spin fourth moments and defects are exact, all sizes.
    independent=[{'n':n,'fourth':str(F(3)-F(2,n)),'delta':str(F(1,n))}
                 for n in (1,2,5,20,1000)]
    report={'unit':'Ising 3.3.1','models':rows,
            'totals':{'minimal_tagged_records':sum(r['minimal_tagged_records'] for r in rows),
                      'fan_current_class_states':sum(r['fan_current_class_states'] for r in rows)},
            'gaussian_rational_identity_checks':len(gaussian),'independent_spin_formulas':independent,
            'negative_controls':['Opposite repeated-root channels are not the four distinct source-fan channel.',
                                 'Fixed nonzero fan strength creates a defect even on the independent-spin Gaussian branch.'],
            'guards':['All ghost terminals retained as distinct labels','Original G-weighted endpoint laws',
                      'Repeated core endpoints retained','Both sourceless currents included for augmentation',
                      'Exact integer OR convolution, no current count cutoff','No all-graph augmentation modulus claimed'],
            'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'models':len(rows),'totals':report['totals']}))


if __name__=='__main__':
    main()
