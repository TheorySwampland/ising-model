"""Exact checks for original-defect control of native-hole source neutrality.

Run: uv run --offline python checks/check_defect_controlled_hole_neutrality.py
Finite spin sums and three current classes are independent oracles. Classes
zero/positive-even/odd sum all integer current multiplicities, without cutoff.
The checker does not establish a growing-scale positive fourth defect.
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


def require(ok, label):
    if not ok:
        raise AssertionError(label)


def product(values):
    out = F(1)
    for value in values:
        out *= value
    return out


def tv(a, b):
    return sum((abs(a.get(k, F(0))-b.get(k, F(0))) for k in a.keys() | b.keys()), F(0))/2


class Model:
    def __init__(self, name, n, edges, tangents, sech, w, v):
        self.name, self.n, self.edges = name, n, tuple(edges)
        self.t, self.s, self.w, self.v = tuple(tangents), tuple(sech), tuple(w), tuple(v)
        self.all = (1 << n)-1
        for t, s in zip(self.t, self.s):
            require(t*t+s*s == 1 and 0 <= t < 1 and s > 0, 'finite rational coupling')
        self.zero = (0,)*len(edges)

    @lru_cache(None)
    def edge_ids(self, domain):
        return tuple(j for j,(a,b) in enumerate(self.edges) if domain >> a & 1 and domain >> b & 1)

    def restriction(self, state, domain):
        ids = set(self.edge_ids(domain))
        return tuple(c if j in ids else 0 for j,c in enumerate(state))

    def boundary(self, state):
        out = 0
        for c,(a,b) in zip(state,self.edges):
            if c == 2:
                out ^= (1 << a) | (1 << b)
        return out

    def support(self, state):
        return sum(1 << j for j,c in enumerate(state) if c)

    @lru_cache(None)
    def component(self, support, root, domain):
        out = 1 << root
        following = -1
        while following != out:
            following = out
            for j,(a,b) in enumerate(self.edges):
                if support >> j & 1 and domain >> a & 1 and domain >> b & 1:
                    if out & ((1 << a) | (1 << b)):
                        out |= (1 << a) | (1 << b)
        return out

    @lru_cache(None)
    def currents(self, domain):
        rows = []
        ids = self.edge_ids(domain)
        for values in itertools.product(range(3), repeat=len(ids)):
            state = list(self.zero)
            mass = F(1)
            for j,c in zip(ids,values):
                state[j] = c
                mass *= (F(1), (1-self.s[j])/self.s[j], self.t[j]/self.s[j])[c]
            if mass:
                state = tuple(state)
                rows.append((state, self.boundary(state), self.support(state), mass))
        return tuple(rows)

    @lru_cache(None)
    def spin(self, domain):
        sites = [a for a in range(self.n) if domain >> a & 1]
        rows, z = [], F(0)
        for signs in itertools.product((-1,1), repeat=len(sites)):
            sigma = [0]*self.n
            for a,s in zip(sites,signs):
                sigma[a] = s
            mass = product(1+self.t[j]*sigma[a]*sigma[b] for j,(a,b) in enumerate(self.edges)
                           if j in self.edge_ids(domain))
            z += mass
            rows.append((tuple(sigma),mass))
        return tuple((sigma,mass/z) for sigma,mass in rows), z

    @lru_cache(None)
    def zcur(self, domain):
        _, zspin = self.spin(domain)
        z = zspin/F(2)**domain.bit_count()*product(1/self.s[j] for j in self.edge_ids(domain))
        require(z == sum((mass for _,bd,_,mass in self.currents(domain) if not bd),F(0)),
                'spin/current partition')
        return z

    @lru_cache(None)
    def variance(self, domain, source):
        return sum((mass*sum(c*s for c,s in zip(source,sigma))**2
                    for sigma,mass in self.spin(domain)[0]), F(0))

    @lru_cache(None)
    def covariance(self, domain, a, b):
        return sum((mass*sigma[a]*sigma[b] for sigma,mass in self.spin(domain)[0]), F(0))

    @lru_cache(None)
    def empty(self, domain):
        return tuple((state,sup,mass/self.zcur(domain)) for state,bd,sup,mass in self.currents(domain) if not bd)

    @lru_cache(None)
    def sourced(self, domain, source):
        variance = self.variance(domain,source)
        if not variance:
            return ()
        rows = []
        for state,bd,sup,mass in self.currents(domain):
            for a in range(self.n):
                if not domain >> a & 1 or not source[a]:
                    continue
                for b in range(self.n):
                    if domain >> b & 1 and source[b] and bd == ((1 << a) ^ (1 << b)):
                        rows.append((a,b,state,sup,mass*source[a]*source[b]/(self.zcur(domain)*variance)))
        require(sum((row[-1] for row in rows),F(0)) == 1, 'source normalization')
        return tuple(rows)

    def full_law(self, domain, second_domain):
        law = defaultdict(F)
        for a,b,n,ns,np in self.sourced(domain,self.v):
            for m,ms,mp in self.empty(second_domain):
                c = self.component(ns|ms,a,self.all)
                law[a,b,c,self.restriction(n,c),self.restriction(m,c)] += np*mp
        return dict(law)

    def initial_native_and_meeting(self):
        native, meet = defaultdict(F), defaultdict(F)
        count = 0
        for a,b,n,ns,np in self.sourced(self.all,self.w):
            odd = sum(1 << j for j,c in enumerate(n) if c == 2)
            s = self.component(odd,a,self.all)
            record = (a,b,s,odd & sum(1 << j for j in self.edge_ids(s)))
            native[record] += np
            for c,d,m,ms,mp in self.sourced(self.all,self.v):
                count += 1
                if self.component(ns|ms,a,self.all) >> c & 1:
                    meet[record] += np*mp
        q, hit = defaultdict(F), defaultdict(F)
        for r,p in native.items():
            q[r[2]] += p
            hit[r[2]] += meet[r]
        for r,p in native.items():
            require(meet[r]/p == hit[r[2]]/q[r[2]], 'meeting conditional only on native vertex set')
        return dict(q), {s:hit[s]/q[s] for s in q}, sum(meet.values(),F(0)), count

    def hole_metrics(self, s):
        d = self.all ^ s
        vd = self.variance(d,self.v)
        vfull = self.variance(self.all,self.v)
        ell = 1-vd/vfull
        if not vd:
            return {'loss':F(1),'escape':F(0),'cross_escape':F(0),'neutral_error':F(0),
                    'rho':F(1),'state_checks':0,'probe_excess':F(0)}
        mixed, fresh = self.full_law(d,self.all), self.full_law(d,d)
        escape = sum((p for r,p in mixed.items() if r[2] & s),F(0))
        require(tv(mixed,fresh) == escape, 'full-record exact TV')
        for r,p in mixed.items():
            if not r[2] & s:
                require(p <= fresh[r], 'inside-record domination')
        cross_escape = F(0)
        joint, record_mass = defaultdict(F), defaultdict(F)
        restricted_second = F(0)
        sites = [x for x in range(self.n) if d >> x & 1]
        h = {x:F(1,len(sites)) for x in sites}
        for a,b,n,ns,np in self.sourced(d,self.v):
            for m,ms,mp in self.empty(self.all):
                p = np*mp
                k = self.component(ns|ms,a,self.all)
                if k & s:
                    cross_escape += p
                else:
                    avoid = product(self.s[j] for j,(x,y) in enumerate(self.edges)
                                    if (k >> x & 1 and s >> y & 1) or (k >> y & 1 and s >> x & 1))
                    cross_escape += p*(1-avoid)
                c = self.component(ns|ms,a,d)
                r = (a,b,c)
                record_mass[r] += p
                joint[r,self.restriction(n,d^c),self.restriction(m,self.all^c)] += p
                restricted_second += p*sum(h[x] for x in sites if c >> x & 1)**2
        surrogate = defaultdict(F)
        for r,p in record_mass.items():
            c = r[2]
            for n,_,pn in self.empty(d^c):
                for m,_,pm in self.empty(self.all^c):
                    surrogate[r,n,m] += p*pn*pm
        neutral = sum((p for (r,n,m),p in joint.items() if self.boundary(m)),F(0))
        require(tv(dict(joint),dict(surrogate)) == neutral, 'joint induced-source exact TV')
        require(neutral <= escape <= cross_escape, 'source sectors certify contact')
        # The complete-component no-contact density, independently of original pair enumeration.
        accepted = F(0)
        for r,p in fresh.items():
            k = r[2]
            ratio = (self.zcur(self.all^k)/self.zcur(self.all))/(self.zcur(d^k)/self.zcur(d))
            avoid_cut = product(self.s[j] for j,(x,y) in enumerate(self.edges)
                                if (k >> x & 1 and s >> y & 1) or (k >> y & 1 and s >> x & 1))
            a = ratio*avoid_cut
            require(0 <= a <= 1, 'acceptance probability')
            accepted += p*a
        require(accepted == 1-cross_escape, 'complete-component acceptance formula')
        source_potential = {x:sum((self.v[y]*self.covariance(d,x,y) for y in sites),F(0)) for x in sites}
        bound = 2/vd*sum((h[x]*h[y]*self.covariance(d,x,y)*source_potential[x]*source_potential[y]
                         for x in sites for y in sites),F(0))
        excess = max(F(0),restricted_second-bound)
        require(excess <= escape, 'source-averaged two-visit substitute')
        rho = ell+(1-ell)*cross_escape
        require(neutral <= escape <= rho, 'pointwise physical budget')
        return {'loss':ell,'escape':escape,'cross_escape':cross_escape,'neutral_error':neutral,
                'rho':rho,'state_checks':len(joint.keys()|surrogate.keys()),'probe_excess':excess}

    def check(self):
        vw, vv = self.variance(self.all,self.w), self.variance(self.all,self.v)
        mixed2, fourth = F(0),F(0)
        mw4 = F(0)
        for sigma,p in self.spin(self.all)[0]:
            x,y = sum(a*b for a,b in zip(self.w,sigma)),sum(a*b for a,b in zip(self.v,sigma))
            mixed2 += p*x*y
            fourth += p*x*x*y*y
            mw4 += p*x**4
        delta = (vw*vv+2*mixed2**2-fourth)/(2*vw*vv)
        delta_w = (3*vw**2-mw4)/(2*vw**2)
        require(0 <= delta <= 1, 'mixed fourth defect range')
        q,rho,physical,count = self.initial_native_and_meeting()
        require(physical == delta, 'independent spin/physical-current fourth identity')
        rows, avg = [], defaultdict(F)
        wrong_gap = F(0)
        for s,p in q.items():
            row = self.hole_metrics(s)
            require(row['rho'] == rho[s], 'exact source transfer at every hole')
            for key in ('loss','escape','cross_escape','neutral_error','probe_excess'):
                avg[key] += p*row[key]
            avg['weighted_escape'] += p*(1-row['loss'])*row['escape']
            wrong_gap += p*(1-row['loss'])*(row['cross_escape']-row['escape'])
            rows.append({'hole_mask':s,'probability':str(p),**{k:str(v) if isinstance(v,F) else v for k,v in row.items()}})
        require(avg['neutral_error'] <= avg['escape'] <= delta, 'original-defect joint TV control')
        require(avg['loss']+avg['weighted_escape'] <= delta, 'sharpened loss budget')
        require(avg['probe_excess'] <= delta, 'two-visit averaged budget')
        if all(not b or a for a,b in zip(self.w,self.v)):
            c = max((b/a for a,b in zip(self.w,self.v) if a),default=F(0))
            require(delta <= c*c*vw/vv*delta_w, 'dominated cross-source defect')
        product_budgets=[]
        for k in (1,2,3,4):
            error=sum((p*(1-(1-F(row['escape']))**k) for p,row in zip(q.values(),rows)),F(0))
            require(error <= k*delta, 'fixed-hole repeated sample budget')
            product_budgets.append(str(error))
        return {'name':self.name,'vertices':self.n,'edges':len(self.edges),
                'variance_w':str(vw),'variance_v':str(vv),'mixed_defect':str(delta),
                'averages':{k:str(v) for k,v in avg.items()},
                'omit_even_crossing_identity_gap':str(wrong_gap),
                'physical_current_pair_states':count,'exterior_state_comparisons':sum(r['state_checks'] for r in rows),
                'native_holes':len(rows),'fixed_hole_product_errors':product_budgets,
                'max_hole_neutral_error':str(max(F(r['neutral_error']) for r in rows)),
                'cemetery_holes':sum(F(r['loss']) == 1 for r in rows)}


def run():
    t,s=F(3,5),F(4,5)
    raw=[
        ('isolated_cemetery',1,[],[],[],[1],[1]),
        ('edge_same_source',2,[(0,1)],[t],[s],[1,1],[1,1]),
        ('path_cross_source',3,[(0,1),(1,2)],[t,F(5,13)],[s,F(12,13)],[1,2,1],[0,1,2]),
        ('square_hidden',4,[(0,1),(1,2),(2,3),(3,0)],[t]*4,[s]*4,[1,0,1,0],[1,1,0,0]),
        ('square_diffuse',4,[(0,1),(1,2),(2,3),(3,0)],[t]*4,[s]*4,[1,1,1,1],[1,2,1,0]),
        ('square_tail',5,[(0,1),(1,2),(2,3),(3,0),(3,4)],[t]*4+[F(5,13)],[s]*4+[F(12,13)],[1,1,1,1,1],[1,0,1,0,1]),
        ('disjoint_source_zero_defect',4,[(0,1),(2,3)],[t,t],[s,s],[1,1,0,0],[0,0,1,1]),
        ('zero_coupling',3,[(0,1),(1,2)],[t,F(0)],[s,F(1)],[1,1,1],[1,0,2]),
    ]
    reports=[]
    for name,n,edges,ts,ss,w,v in raw:
        reports.append(Model(name,n,edges,ts,ss,tuple(map(F,w)),tuple(map(F,v))).check())
    require(any(F(r['omit_even_crossing_identity_gap']) > 0 for r in reports), 'wrong crossing law negative control')
    return {'scope':'exact finite original-defect control; no critical positive lower bound',
            'models':reports,'totals':{k:sum(r[k] for r in reports) for k in
            ('physical_current_pair_states','exterior_state_comparisons','native_holes')},
            'guards':['all endpoint repetitions','own source normalizers','empty surviving source cemetery',
                      'nonempty exterior sources retained','independent even crossing counts retained',
                      'zero cross defect on disconnected source components','no arbitrary-root claim'],
            'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}


if __name__ == '__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    text=json.dumps(run(),indent=2,ensure_ascii=False)+'\n'
    if args.output:
        args.output.parent.mkdir(parents=True,exist_ok=True)
        args.output.write_text(text)
    else:
        print(text,end='')
