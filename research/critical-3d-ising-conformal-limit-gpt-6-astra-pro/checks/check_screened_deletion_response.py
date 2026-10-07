"""Exact finite screen, source-response and complete-prefix comparisons.

Run: uv run --offline python checks/check_screened_deletion_response.py --output <path>
Only standard-library rational arithmetic is used. Parity weights sum all
integer current multiplicities. Infinite-volume statements have written proofs.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, product
from math import prod
from pathlib import Path
import hashlib
import json


def require(ok: bool, message: str) -> None:
    if not ok:
        raise AssertionError(message)


def bits(mask: int, size: int):
    return [i for i in range(size) if mask >> i & 1]


def log_lower(q: Q, terms: int = 40) -> Q:
    """Positive partial sum BELOW log(q), q>=1; never use an upper bound here."""
    require(q >= 1, 'nonnegative coupling')
    h = (q - 1) / (q + 1)
    return 2 * sum((h ** (2*j+1) / (2*j+1) for j in range(terms)), Q(0))


class Model:
    def __init__(self, n, edges, name):
        self.n, self.edges, self.name = n, tuple(edges), name
        self.m = len(edges)
        self.full = (1 << self.m)-1
        self.t = tuple((q*q-1)/(q*q+1) for _,_,q in self.edges)
        self.cosh = tuple((q+1/q)/2 for _,_,q in self.edges)
        self.sinh = tuple((q-1/q)/2 for _,_,q in self.edges)
        self.loglo = tuple(log_lower(q) for _,_,q in self.edges)

    @lru_cache(None)
    def spin(self, deleted):
        """Independent full-spin enumeration. Stores EVERY spin parity moment."""
        weights = []
        for state in range(1 << self.n):
            mass = Q(1)
            for e,(i,j,q) in enumerate(self.edges):
                if not deleted >> e & 1:
                    same = ((state >> i) ^ (state >> j)) & 1 == 0
                    mass *= q if same else 1/q
            weights.append(mass)
        # Exact Walsh summation of the same independently enumerated spin weights.
        step = 1
        while step < len(weights):
            for first in range(0,len(weights),2*step):
                for j in range(first,first+step):
                    a,b = weights[j],weights[j+step]
                    weights[j],weights[j+step] = a+b,a-b
            step *= 2
        zspin = weights[0]
        moments = tuple((-1 if a.bit_count()%2 else 1)*mass/zspin
                        for a,mass in enumerate(weights))
        return zspin/(1 << self.n), moments

    def G(self, deleted, x, z):
        return self.spin(deleted)[1][(1 << x) ^ (1 << z)]

    def variance(self, deleted, w):
        return sum((w[x]*w[z]*self.G(deleted,x,z)
                    for x in range(self.n) for z in range(self.n)), Q(0))

    def potential(self, deleted, w, x):
        return sum((w[z]*self.G(deleted,x,z) for z in range(self.n)), Q(0))

    def internal(self, region):
        return sum(1 << e for e,(x,y,_) in enumerate(self.edges) if x in region and y in region)

    def cut(self, region):
        return sum(1 << e for e,(x,y,_) in enumerate(self.edges) if (x in region) != (y in region))

    def incident(self, region):
        return sum(1 << e for e,(x,y,_) in enumerate(self.edges) if x in region or y in region)

    def vertex_boundary(self, region, deleted=0):
        return {u if u in region else v for e,(u,v,q) in enumerate(self.edges)
                if q > 1 and not deleted >> e & 1 and (u in region) != (v in region)}

    def vertex_kernel(self, deleted, region, x, z):
        return sum((self.G(deleted,x,u)*self.G(deleted,u,z)
                    for u in self.vertex_boundary(region,deleted)),Q(0))

    @lru_cache(None)
    def double_table(self):
        """Sum total current at 2K, with its exact coloring factor 2^(components-n)."""
        table = defaultdict(list)
        edge_weights = [(Q(1),(q*q+1/(q*q))/2-1,(q*q-1/(q*q))/2)
                        for _,_,q in self.edges]
        for state in product(range(3),repeat=self.m):
            weight = Q(1); boundary = 0; parent=list(range(self.n))
            def root(i):
                while parent[i]!=i:
                    parent[i]=parent[parent[i]]; i=parent[i]
                return i
            for e,k in enumerate(state):
                weight *= edge_weights[e][k]
                if not weight:
                    break
                if k:
                    a,b,_=self.edges[e]; parent[root(a)]=root(b)
                    if k==2:
                        boundary ^= (1<<a)^(1<<b)
            if not weight:
                continue
            groups=defaultdict(set)
            for i in range(self.n): groups[root(i)].add(i)
            components=tuple(sorted(tuple(sorted(g)) for g in groups.values()))
            weight *= Q(2)**(len(components)-self.n)
            table[boundary].append((components,weight))
        for a,records in table.items():
            require(sum((p for _,p in records),Q(0)) == self.spin(0)[0]**2*self.spin(0)[1][a],
                    'independent total-current coloring and full-spin partition')
        return table

    def component_law(self, a, b):
        records=self.double_table().get((1<<a)^(1<<b),[])
        normalizer=sum((p for _,p in records),Q(0))
        if not normalizer: return None
        law=defaultdict(Q)
        for components,p in records:
            cluster=next(frozenset(c) for c in components if a in c)
            law[cluster]+=p/normalizer
        return dict(law)

    def screen_kernel(self, deleted, screen, x, z):
        return sum((self.loglo[e] * (self.G(deleted,x,u)*self.G(deleted,z,v)
                                    + self.G(deleted,x,v)*self.G(deleted,z,u))
                    for e,(u,v,_) in enumerate(self.edges)
                    if screen >> e & 1 and not deleted >> e & 1), Q(0))

    @lru_cache(None)
    def parity_table(self, deleted, source):
        """Exact all-even/all-odd hyperbolic sums, not a count cutoff."""
        result = {}
        active = bits(self.full ^ deleted, self.m)
        for choices in product((0,1), repeat=len(active)):
            mask = boundary = 0
            mass = Q(1)
            for e, odd in zip(active, choices):
                u,v,_ = self.edges[e]
                mass *= self.sinh[e] if odd else self.cosh[e]
                if odd:
                    mask |= 1 << e
                    boundary ^= (1 << u) ^ (1 << v)
            if boundary == source and mass:
                result[mask] = mass
        z = sum(result.values(), Q(0))
        require(z == self.spin(deleted)[0]*self.spin(deleted)[1][source],
                'independent full-spin and all-multiplicity parity partition')
        return result

    def prefix(self, parity, observation, root, deleted=0):
        here = root
        tested = traversed = 0
        trail = []
        while here in observation:
            advanced = False
            for e,(u,v,_) in enumerate(self.edges):
                if deleted >> e & 1 or tested >> e & 1 or here not in (u,v):
                    continue
                tested |= 1 << e
                if parity >> e & 1:
                    traversed |= 1 << e
                    trail.append(e)
                    here = v if here == u else u
                    advanced = True
                    break
            require(advanced, 'odd trail cannot terminate before outside target')
        return tuple(trail), tested, traversed, here

    def prefix_law(self, root, target, observation, deleted=0):
        table = self.parity_table(deleted,(1 << root) ^ (1 << target))
        z = sum(table.values(), Q(0))
        if not z:
            return None
        law = defaultdict(Q)
        for parity,mass in table.items():
            law[self.prefix(parity, observation, root, deleted)] += mass/z
        return dict(law)


def subsets(mask):
    s = mask
    while True:
        yield s
        if not s:
            break
        s = (s-1) & mask


def background_set(model):
    return sorted(set([0, model.full, model.full//3]
                      + [1 << e for e in range(model.m)]
                      + [sum(1 << j for j in range(e,model.m,3)) for e in range(3)]))


def screen_checks(model, regions):
    counts = defaultdict(int)
    strict = None
    for region in regions:
        interior,screen = model.internal(region),model.cut(region)
        outside = [x for x in range(model.n) if x not in region]
        for old in background_set(model):
            for new in subsets(interior):
                for x,z in combinations(outside,2):
                    g = model.G(old,x,z)
                    actual = g-model.G(old|new,x,z)
                    screened = g-model.G(old|screen,x,z)
                    require(model.G(old|screen,x,z) == model.G(old|screen|new,x,z),
                            'internal deletion invisible after full boundary cut')
                    require(0 <= actual <= screened,
                            'original-measure exterior screening sandwich')
                    kernel = model.screen_kernel(old,screen,x,z)
                    require(screened <= kernel, 'stronger rational-lower-log kernel check')
                    require(screened <= model.vertex_kernel(old,region,x,z),
                            'sharper same-vertex boundary screen')
                    require(kernel <= model.screen_kernel(0,screen,x,z),
                            'ordinary GKS reference-kernel domination')
                    counts['pair_screens'] += 1
                    if strict is None and 0 < actual < screened:
                        strict = {'region':sorted(region),'old':old,'new':new,'query':[x,z],
                                  'actual_loss':str(actual),'full_screen_loss':str(screened)}
                for w in [tuple(Q(1) for _ in range(model.n)),
                          tuple(Q(i%3) for i in range(model.n))]:
                    if not any(w):
                        continue
                    f = [model.potential(0,w,x) for x in range(model.n)]
                    cost = 2*sum((w[x]*f[x] for x in region),Q(0))
                    cost += 2*sum((model.loglo[e]*f[u]*f[v]
                                   for e,(u,v,_) in enumerate(model.edges)
                                   if screen >> e & 1 and not old >> e & 1),Q(0))
                    loss = model.variance(old,w)-model.variance(old|new,w)
                    wo = tuple(Q(0) if i in region else w[i] for i in range(model.n))
                    hole_loss = model.variance(old,w)-model.variance(old|screen,wo)
                    vertex_cost = sum((w[x]*f[x] for x in region),Q(0))
                    vertex_cost += sum((f[x]**2 for x in model.vertex_boundary(region,old)),Q(0))
                    require(hole_loss <= vertex_cost,'one-mark plus boundary-visit source budget')
                    require(0 <= loss <= hole_loss <= cost,
                            'screened source budget with original source inside region retained')
                    counts['source_budgets'] += 1
    if model.m <= 7:
        for a in range(model.n):
            for b in range(model.n):
                law=model.component_law(a,b)
                if law is None: continue
                for u in range(model.n):
                    visit=sum((p for c,p in law.items() if u in c),Q(0))
                    require(visit*model.G(0,a,b)==model.G(0,a,u)*model.G(0,u,b),
                            'all-multiplicity one-visit switching')
                    counts['current_one_visits']+=1
                for region in regions:
                    if a in region or b in region: continue
                    inside=model.internal(region); cut=model.cut(region)
                    boundary=model.vertex_boundary(region)
                    hit=sum((p for c,p in law.items() if c & region),Q(0))
                    bhit=sum((p for c,p in law.items() if c & boundary),Q(0))
                    require(hit==bhit,'external rooted connected component first enters vertex boundary')
                    require(1-hit <= model.G(cut,a,b)/model.G(0,a,b),
                            'internal complete-component mass versus free-source ratio')
                    counts['current_screen_records']+=1
    # Check Lebowitz at every edge in several already-deleted backgrounds.
    for old in background_set(model):
        for e,(u,v,_) in enumerate(model.edges):
            if old >> e & 1:
                continue
            m = model.spin(old)[1]
            for x,z in combinations(range(model.n),2):
                cov = m[(1<<x)^(1<<z)^(1<<u)^(1<<v)]-model.G(old,x,z)*model.G(old,u,v)
                cross = model.G(old,x,u)*model.G(old,z,v)+model.G(old,x,v)*model.G(old,z,u)
                require(0 <= cov <= cross, 'GKS/Lebowitz derivative, repeated labels included')
                drop = model.G(old,x,z)-model.G(old|(1<<e),x,z)
                require(drop*(1-model.t[e]*model.G(old,u,v)) == model.t[e]*cov,
                        'exact one-edge reweighting identity')
                counts['edge_response'] += 1
    return dict(counts), strict


def prefix_checks(model, root, target, observation, region):
    interior,screen = model.internal(region),model.cut(region)
    require(not (interior & model.incident(observation)), 'remote deletion avoids every possible test')
    require(root in observation and target not in observation and target not in region,
            'exterior target and observed root')
    target_law = model.prefix_law(root,target,observation)
    require(target_law is not None, 'feasible base target')
    family = set()
    for far in range(model.n):
        if far not in observation:
            possible = model.prefix_law(root,far,observation)
            if possible is not None:
                family.update(possible)
    law = {eta:target_law.get(eta,Q(0)) for eta in sorted(family)}
    z0 = model.spin(0)[0]
    g = model.G(0,root,target)
    r = {}
    for eta,p in law.items():
        _,tested,odd,end = eta
        require(end not in region, 'all retained exit endpoints outside screen interior')
        local = prod((model.sinh[e] if odd>>e&1 else model.cosh[e]
                      for e in bits(tested,model.m)),start=Q(1))
        r[eta] = local*model.spin(tested)[0]/z0
        require(p*g == r[eta]*model.G(tested,end,target), 'complete tested-parity prefix factorization')
    flux = Q(0)
    obsdelete = model.full ^ model.internal(observation)
    for e,(u,v,_) in enumerate(model.edges):
        if (u in observation) != (v in observation):
            inside = u if u in observation else v
            flux += model.t[e]*model.G(obsdelete,root,inside)
    require(sum(r.values()) <= flux, 'complete prefix weight bounded by true free-boundary flux')
    rows = []
    for new in subsets(interior):
        other = model.prefix_law(root,target,observation,new)
        if other is None:
            rows.append({'deleted':new,'zero_conditioning_mass':True})
            continue
        require(set(other) <= set(law), 'same possible prefix family after remote deletion')
        tv = sum((max(Q(0),p-other.get(eta,Q(0))) for eta,p in law.items()),Q(0))
        require(tv == sum((abs(p-other.get(eta,Q(0))) for eta,p in law.items()),Q(0))/2,
                'one-sided probability TV')
        potential = direct = vertex_potential = Q(0)
        dnew = model.spin(new)[0]/z0
        for eta,p in law.items():
            _,tested,_,end = eta
            require(not new&tested, 'tested and remote deleted edge sets disjoint')
            dtest = model.spin(tested)[0]/z0
            quotient = (model.spin(new|tested)[0]/z0)/(dnew*dtest)
            require(quotient >= 1, 'vacuum quotient favorable GKS sign')
            exact = r[eta]*quotient*model.G(new|tested,end,target)/model.G(new,root,target)
            require(exact == other.get(eta,Q(0)), 'actual changed prefix normalizer retained')
            deficit = r[eta]*(model.G(tested,end,target)-model.G(new|tested,end,target))/g
            require(max(Q(0),p-exact) <= deficit, 'one-sided density comparison')
            direct += deficit
            potential += r[eta]*model.screen_kernel(tested,screen,end,target)/g
            vertex_potential += r[eta]*model.vertex_kernel(tested,region,end,target)/g
        require(tv <= direct <= potential, 'complete prefix screened response without small denominator')
        require(tv <= direct <= vertex_potential,'same-vertex screen for entire prefix law')
        rows.append({'deleted':new,'tv':str(tv),'direct_bound':str(direct),
                     'vertex_screen_bound':str(vertex_potential),'edge_kernel_checked':True})
    return {'name':model.name,'prefix_states':len(law),'prefix_mass':str(sum(r.values())),
            'free_cut_flux':str(flux),'deleted_cases':rows}


def geometry_checks():
    rows=[]
    for n in range(5):
        cube=set(product(range(-n,n+1),repeat=3))
        cut=set()
        for x in cube:
            for axis in range(3):
                for sign in (-1,1):
                    y=list(x); y[axis]+=sign; y=tuple(y)
                    if y not in cube:
                        cut.add(tuple(sorted((x,y))))
        require(len(cut)==6*(2*n+1)**2,'exact cubic boundary edge count')
        for a,b in cut:
            require(max(map(abs,a))<=n+1 and max(map(abs,b))<=n+1,
                    'old first-exit histories enclosed by enlarged cube')
        vb={x for x in cube if any(x in e for e in cut)}
        require(len(vb)==(1 if n==0 else 24*n*n+2),'exact cubic internal vertex boundary')
        rows.append({'radius':n,'vertices':len(cube),'cut_edges':len(cut),'vertex_boundary':len(vb)})
    return rows


def run():
    def graph(n,pairs,name):
        values=(Q(2),Q(3,2),Q(5,4))
        return Model(n,[(a,b,values[i%3]) for i,(a,b) in enumerate(pairs)],name)
    path=graph(5,[(i,i+1) for i in range(4)],'unequal-path')
    square=graph(4,[(0,1),(1,2),(2,3),(3,0)],'unequal-square')
    ladder=graph(6,[(0,1),(2,3),(4,5),(0,2),(1,3),(2,4),(3,5)],'unequal-ladder')
    complete=graph(4,list(combinations(range(4),2)),'unequal-K4')
    cube=graph(8,[(i,i^(1<<j)) for i in range(8) for j in range(3) if i<i^(1<<j)],'unequal-cube')
    zero=Model(5,[(0,1,Q(2)),(1,2,Q(1)),(3,4,Q(3,2))],'zero-edge-disconnected')
    fixtures=[(path,[{1,2},{2,3}]),(square,[{1,2},{0,1}]),
              (ladder,[{2,3},{4,5}]),(complete,[{0,1},{1,2}]),
              (cube,[{6,7},{4,5,6,7}]),(zero,[{0,1},{3,4}])]
    out=[]; total=defaultdict(int); strict=[]
    for model,regions in fixtures:
        counts,example=screen_checks(model,regions)
        for k,v in counts.items(): total[k]+=v
        out.append({'name':model.name,'vertices':model.n,'edges':model.m,**counts})
        if example: strict.append({'model':model.name,**example})
    require(strict,'retain strict loss gap: screening is an inequality, not replacement of laws')
    # Internal source is indispensable even if the cut is empty.
    m=Model(3,[(0,1,Q(2))],'inside-source-guard')
    w=(Q(1),Q(1),Q(0)); loss=m.variance(0,w)-m.variance(1,w)
    require(loss>0 and m.cut({0,1})==0,'inside-source deletion defeats cut-only variance claim')
    long_ladder=graph(10,[(2*i,2*i+1) for i in range(5)]
                        +[(2*i+j,2*(i+1)+j) for i in range(4) for j in (0,1)],
                        'separated-cyclic-prefix')
    prefixes=[prefix_checks(long_ladder,0,6,{0,1,2,3},{8,9}),
              prefix_checks(ladder,0,1,{0},{4,5}),
              prefix_checks(cube,0,3,{0},{6,7}),
              prefix_checks(graph(6,[(i,i+1) for i in range(5)],'separated-path'),0,5,{0,1},{3,4})]
    return {'unit':'Ising 3.3.1','baseline':'e51eef63b1cb869c7d8d9c64b97d4762eaa749e9',
            'scope':'Finite exact spin, all-multiplicity parity and prefix checks. Native asymptotics are analytic, not simulated.',
            'fixture':out,'totals':dict(total),'strict_screen_examples':strict,'prefix':prefixes,
            'geometry':geometry_checks(),'negative_control':{'inside_source_loss_with_empty_cut':str(loss),
              'screen_is_not_equality':True,'conditioning_zero_mass_excluded':True,
              'integer_counts':'all counts summed by hyperbolic parity classes, not truncated'},
            'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    result=run()
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps({'ok':True,'totals':result['totals'],'prefix_records':sum(x['prefix_states'] for x in result['prefix'])}))


if __name__=='__main__':
    main()
