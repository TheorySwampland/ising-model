"""Exact replica deletion identity and monotonicity-free iteration checks.

Run: uv run --offline python checks/check_replica_deletion_iteration.py --output <path>
Only rational arithmetic is used. The imported current oracle is immutable;
spin-pair laws and sequential remainder evolution are implemented here.
"""
from __future__ import annotations
import argparse
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from pathlib import Path
import hashlib
import importlib.util
import json

ORACLE_HASH = 'b5a6410041d5229b25a50eff1a87e9673f855a732871e58c455963b5e0362bcc'
BASELINE = '24ec79bc14b0d014a86616548f0d9550ccb45df8'


def require(ok, message):
    if not ok:
        raise AssertionError(message)


def load_oracle():
    p = Path(__file__).with_name('check_separator_contact_signature.py')
    require(hashlib.sha256(p.read_bytes()).hexdigest() == ORACLE_HASH, 'oracle hash before import')
    spec = importlib.util.spec_from_file_location('replica_current_oracle', p)
    require(spec is not None and spec.loader is not None, 'oracle import')
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def prod(xs):
    a = F(1)
    for x in xs:
        a *= x
    return a


def clean(d):
    return {x:p for x,p in d.items() if p}


class Model:
    def __init__(self, oracle, name, n, edges, source):
        self.oracle, self.name, self.n = oracle, name, n
        self.edges, self.w = tuple(edges), tuple(F(x) for x in source)
        self.full = (1 << n)-1

    def vertices(self, remain):
        return tuple(i for i in range(self.n) if remain >> i & 1)

    @lru_cache(None)
    def spins(self, remain):
        vertices = self.vertices(remain)
        raw = {}
        for signs in product((-1,1), repeat=len(vertices)):
            spin = [0]*self.n
            for x,a in zip(vertices,signs):
                spin[x] = a
            p = F(1)
            for x,y,a,b in self.edges:
                if spin[x] and spin[y]:
                    p *= F(a,b) if spin[x] == spin[y] else F(b,a)
            raw[tuple(spin)] = p
        z = sum(raw.values(), F(0))
        return {s:p/z for s,p in raw.items()}

    def magnetization(self, spin):
        return sum(w*x for w,x in zip(self.w,spin))

    @lru_cache(None)
    def moment(self, remain, k):
        return sum((p*self.magnetization(s)**k for s,p in self.spins(remain).items()), F(0))

    def variance(self, remain):
        return self.moment(remain,2)

    def defect(self, remain):
        v = self.variance(remain)
        return 3*v*v-self.moment(remain,4)

    def sixth(self, remain):
        v = self.variance(remain)
        return self.moment(remain,6)-15*self.moment(remain,4)*v+30*v**3

    @lru_cache(None)
    def clusters(self, remain):
        v = self.variance(remain)
        if not v:
            return {0:F(1)}
        vertices = self.vertices(remain)
        edges = tuple(e for e in self.edges if remain >> e[0] & 1 and remain >> e[1] & 1)
        table = self.oracle.current_table(vertices,edges)
        z = sum(table[0]); law = defaultdict(F)
        convolution = {}
        for a,b in product(vertices, repeat=2):
            if not self.w[a]*self.w[b]:
                continue
            parity = (1 << a) ^ (1 << b)
            if parity not in convolution:
                aa = table.get(parity, (0,)*(1 << len(edges)))
                convolution[parity] = self.oracle.or_convolve(aa,table[0])
                spin_g = sum((p*s[a]*s[b] for s,p in self.spins(remain).items()), F(0))
                require(F(sum(aa),z) == spin_g, 'independent spin/current correlation')
            for support,mass in enumerate(convolution[parity]):
                if not mass:
                    continue
                component = next(c for c in self.oracle.components(vertices,edges,support) if a in c)
                require(b in component, 'both ordered source marks retained')
                mask = sum(1 << x for x in component)
                law[mask] += self.w[a]*self.w[b]*F(mass,z*z)/v
        require(sum(law.values(),F(0)) == 1, 'full current source normalization')
        return clean(law)

    def difference_law(self, remain, biased=False):
        out = defaultdict(F); v = self.variance(remain)
        for s,ps in self.spins(remain).items():
            for t,pt in self.spins(remain).items():
                p = ps*pt
                if biased:
                    p *= (self.magnetization(s)+self.magnetization(t))**2/(2*v)
                out[tuple(x-y for x,y in zip(s,t))] += p
        return clean(out)

    def field_data(self, remain, expfield):
        weighted = {s:p*prod(F(z)**s[x] for x,z in enumerate(expfield))
                    for s,p in self.spins(remain).items()}
        mgf = sum(weighted.values(),F(0))
        mean = sum((p*self.magnetization(s) for s,p in weighted.items()),F(0))/mgf
        second = sum((p*self.magnetization(s)**2 for s,p in weighted.items()),F(0))/mgf
        return mgf, second-mean*mean


def check_model(m):
    checked = defaultdict(int); extreme = F(0)
    for remain in range(m.full+1):
        v = m.variance(remain)
        if not v:
            require(m.defect(remain) == m.sixth(remain) == 0, 'extinct source')
            continue
        d, k6 = m.defect(remain), m.sixth(remain)
        require(0 <= d <= 2*v*v and k6 >= 0, 'scalar fourth/sixth signs')
        law = m.clusters(remain)
        loss = sum((p*(1-m.variance(remain^s)/v) for s,p in law.items()),F(0))
        loss2 = sum((p*(1-m.variance(remain^s)/v)**2 for s,p in law.items()),F(0))
        ed = sum((p*m.defect(remain^s) for s,p in law.items()),F(0))
        require(loss == d/(2*v*v), 'original switched first loss')
        require(ed == d+6*v*v*loss2-k6/(2*v), 'exact sixth-order deletion balance')
        require(0 <= ed <= 4*d, 'unconditional annealed fourth growth')
        v_initial = m.variance(m.full)
        compensated = ed-6*sum((p*(v_initial-m.variance(remain^a))**2 for a,p in law.items()),F(0))
        expected_compensated = d-6*(v_initial-v)**2-12*(v_initial-v)*v*loss-k6/(2*v)
        require(compensated == expected_compensated, 'exact compensated supermartingale drift')
        require(compensated <= d-6*(v_initial-v)**2, 'compensated drift sign')
        checked['compensated_drifts'] += 1
        extreme = max(extreme, ed/d if d else F(0))
        lhs = m.difference_law(remain,biased=True)
        rhs = defaultdict(F)
        for s,p in law.items():
            for x,q in m.difference_law(remain^s).items():
                rhs[x] += p*q
        require(lhs == clean(rhs), 'complete difference-field distribution')
        checked['difference_law_atoms'] += len(set(lhs)|set(rhs))
        for k in (0,2,4,6,8):
            a = sum((p*m.magnetization(x)**k for x,p in lhs.items()),F(0))
            b = sum((p*m.magnetization(x)**k for x,p in rhs.items()),F(0))
            require(a == b, 'all displayed scalar difference moments')
            checked['difference_moments'] += 1
        fields = [tuple(F(1) for _ in range(m.n)),
                  tuple(F(2) if i%2 else F(1,3) for i in range(m.n)),
                  tuple(F(3,2) if m.w[i] == 0 else F(4,3) for i in range(m.n))]
        for h in fields:
            fh,varh = m.field_data(remain,h)
            aa = sum((p*m.field_data(remain^s,h)[0]**2 for s,p in law.items()),F(0))
            require(aa*v == fh*fh*varh, 'real signed-field squared partition identity')
            checked['field_identities'] += 1
        checked['nonextinct_induced_models'] += 1

    # Independent evolution of the actual unweighted deletion process.
    v0,d0 = m.variance(m.full),m.defect(m.full)
    delta = d0/(2*v0*v0)
    state = {m.full:F(1)}; accepted = {m.full:F(1)}
    records = []
    for k in range(m.n+2):
        ed = sum((p*m.defect(a) for a,p in state.items()),F(0))
        loss = sum((p*(1-m.variance(a)/v0) for a,p in state.items()),F(0))
        loss_square = sum((p*(1-(m.variance(a)/v0)**2) for a,p in state.items()),F(0))
        budget = F(2,3)*(4**k-1)*delta
        require(ed <= 4**k*d0, 'iterated unnormalized defect')
        require(loss <= loss_square <= min(F(1),budget), 'actual squared-variance budget')
        for threshold in [F(1,4),F(1,2),F(3,4)]:
            hit = sum((p for a,p in state.items() if 1-m.variance(a)/v0 >= threshold),F(0))
            require(hit*(2*threshold-threshold**2) <= budget, 'monotone loss stopping bound')
            checked['stopping_bounds'] += 1
        pk = sum(accepted.values(),F(0))
        lk = sum((p*(1-m.variance(a)/v0) for a,p in accepted.items()),F(0))
        require(lk <= F(4**k-1,3)*delta, 'accepted loss budget')
        require(pk >= max(F(0),1-F(4**k-1-3*k,9)*delta), 'accepted success budget')
        if k == 2:
            require(pk == 1-delta, 'two accepted clusters normalization')
        if k == 3:
            initial_loss2 = sum((p*(1-m.variance(m.full^a)/v0)**2 for a,p in m.clusters(m.full).items()),F(0))
            require(pk == 1-3*delta-2*initial_loss2+m.sixth(m.full)/(4*v0**3), 'exact third accepted mass')
            require(pk >= 1-5*delta, 'improved third accepted budget')
        records.append({'step':k,'mean_loss':str(loss),'accepted_mass':str(pk)})
        ns = defaultdict(F); na = defaultdict(F)
        for a,p in state.items():
            for s,q in m.clusters(a).items():
                ns[a^s] += p*q
        for a,p in accepted.items():
            if not m.variance(a):
                continue
            for s,q in m.clusters(a).items():
                na[a^s] += p*q*m.variance(a)/v0
        require(sum(ns.values(),F(0)) == 1, 'unweighted process remains probability')
        require(sum(na.values(),F(0)) == pk-lk, 'exact accepted mass recurrence')
        state,accepted = clean(ns),clean(na)
        checked['iteration_steps'] += 1

    # Enumerate accepted histories and check actual permutation symmetry.
    histories = {(): (m.full,F(1))}
    for k in range(min(4,m.n)+1):
        for hist,(a,p) in histories.items():
            reverse = tuple(reversed(hist))
            if reverse in histories:
                require(histories[reverse][1] == p, 'accepted history reversal')
            for j in range(len(hist)-1):
                h = list(hist);h[j],h[j+1] = h[j+1],h[j]
                require(tuple(h) in histories and histories[tuple(h)][1] == p, 'accepted adjacent transposition')
                checked['history_permutations'] += 1
        nxt = {}
        for hist,(a,p) in histories.items():
            if m.variance(a):
                for s,q in m.clusters(a).items():
                    nxt[hist+(s,)] = (a^s,p*q*m.variance(a)/v0)
        histories = nxt
    return {'name':m.name,'vertices':m.n,'edges':len(m.edges),'source':[str(x) for x in m.w],
            'initial_delta':str(delta),'largest_tested_ED_ratio':str(extreme),
            'counts':dict(checked),'iteration':records}


def main():
    parser=argparse.ArgumentParser(); parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args(); oracle=load_oracle()
    specs=[('single',1,[],[1]),
           ('independent-unequal',4,[],[1,2,1,0]),
           ('edge',2,[(0,1,2,1)],[1,1]),
           ('unequal-path',4,[(0,1,2,1),(1,2,3,2),(2,3,3,1)],[1,0,2,1]),
           ('hidden-square',4,[(0,1,2,1),(1,2,3,2),(2,3,2,1),(3,0,3,1)],[1,0,2,1]),
           ('five-cycle',5,[(0,1,2,1),(1,2,2,1),(2,3,3,2),(3,4,2,1),(4,0,3,2)],[1,1,0,1,2]),
           ('K4',4,[(i,j,2,1) for i in range(4) for j in range(i+1,4)],[1,1,1,1]),
           ('zero-edge',4,[(0,1,1,1),(1,2,3,2),(2,3,2,1)],[1,0,1,2])]
    results=[check_model(Model(oracle,*spec)) for spec in specs]
    totals=defaultdict(int)
    for item in results:
        for k,v in item['counts'].items(): totals[k]+=v
    # Fully explicit rejected variants, not probabilistic tolerance checks.
    m=Model(oracle,'guard',1,[],[1]); actual=m.difference_law(1,True)
    require(actual == {(0,):F(1)}, 'single source deletes the entire field')
    wrong=m.difference_law(1,False)
    require(actual != wrong, 'omitting the sum-square tilt is false')
    require(m.defect(1)+6*m.variance(1)**2 != 0, 'sixth-cumulant subtraction cannot be dropped')
    independent=[]
    for n in [1,2,5,9]:
        for k in range(n+2):
            loss=F(min(k,n),n); d_remaining=2*max(n-k,0)
            require(loss <= min(F(1),F(2,3)*(4**k-1)/n), 'independent sharp-order example')
            independent.append({'vertices':n,'step':k,'loss':str(loss),'remaining_D':d_remaining})
    report={'unit':'Ising 3.3.1','baseline':BASELINE,
            'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'oracle_sha256':ORACLE_HASH,'models':results,'totals':dict(totals),
            'negative_control':{'unweighted_difference_wrong':True,'sixth_subtraction_required':True,
                                'deterministic_cumulant_monotonicity_not_assumed':True},
            'independent_calibration':independent,
            'scope':'Exact finite laws and recurrences. No independent mathematical certification or positive critical limit.'}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
    print(json.dumps(dict(totals),sort_keys=True))


if __name__ == '__main__':
    main()
