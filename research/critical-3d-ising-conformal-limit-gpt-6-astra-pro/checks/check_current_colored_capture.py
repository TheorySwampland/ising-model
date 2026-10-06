"""Exact finite checks for the source-tilted current/colored-FK capture bridge.

Run: uv run --offline python checks/check_current_colored_capture.py --output <path>
Two independent oracles: original spin pairs + conditional bonds, and exact
five-state edge sums of two untruncated currents + component colors + sprinkling.
Only standard-library integer/rational arithmetic. No critical-temperature fit.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction as F
import hashlib
from itertools import product
import json
from math import prod
from pathlib import Path


def need(ok: bool, why: str) -> None:
    if not ok:
        raise AssertionError(why)


def bits(mask: int):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def subsets(mask: int):
    sub = mask
    while True:
        yield sub
        if not sub:
            return
        sub = (sub - 1) & mask


class Model:
    def __init__(self, n, edges, tangents, source):
        need(n > 0 and len(edges) == len(tangents) and len(source) == n, 'dimensions')
        need(all(0 <= x < 1 for x in tangents), 'finite ferromagnetic tangents')
        need(all(x >= 0 for x in source) and any(source), 'nonzero nonnegative source')
        need(all(0 <= a < n and 0 <= b < n and a != b for a,b in edges), 'edge vertices')
        self.n, self.edges, self.t, self.w = n, edges, tangents, source
        self.full = (1 << len(edges)) - 1
        self.allv = (1 << n) - 1
        self.parts = {}
        self.conn = {}
        self.boundaries = {}
        for mask in range(self.full+1):
            parent = list(range(n))
            def root(a):
                while parent[a] != a:
                    a = parent[a]
                return a
            boundary = 0
            for i in bits(mask):
                a,b = edges[i]
                parent[root(a)] = root(b)
                boundary ^= (1 << a) | (1 << b)
            groups = defaultdict(int)
            for a in range(n):
                groups[root(a)] |= 1 << a
            blocks = tuple(sorted(groups.values()))
            self.parts[mask] = blocks
            self.conn[mask] = tuple(next(c for c in blocks if c >> a & 1) for a in range(n))
            self.boundaries[mask] = boundary
        self.spinrows = []
        self.z = self.v = self.m4 = F(0)
        for sig in product((-1,1), repeat=n):
            wt = prod((1+t*sig[a]*sig[b] for (a,b),t in zip(edges,tangents)), start=F(1))
            m = sum((w*s for w,s in zip(source,sig)), F(0))
            self.spinrows.append((sig,wt))
            self.z += wt
            self.v += wt*m*m
            self.m4 += wt*m**4
        self.v /= self.z
        self.m4 /= self.z
        self.ze = self.z / (1 << n)
        self.zcur_sq = self.ze**2 / prod((1-t*t for t in self.t), start=F(1))

    def connected(self, mask, a, b):
        return bool(self.conn[mask][a] >> b & 1)

    def marks(self, boundary):
        if not boundary:
            return [(a,a,self.w[a]**2) for a in range(self.n) if self.w[a]]
        if boundary.bit_count() == 2:
            a,b = list(bits(boundary))
            v = self.w[a]*self.w[b]
            return [(a,b,v),(b,a,v)] if v else []
        return []

    def edge_mask(self, domain):
        return sum(1 << i for i,(a,b) in enumerate(self.edges)
                   if domain >> a & 1 and domain >> b & 1)

    def colored_spin_law(self):
        """Original independent replicas followed by exactly 1-exp(-4K) bonds."""
        law = defaultdict(F)
        probabilities = [4*t/(1+t)**2 for t in self.t]
        bondcache = {}
        for sig,ws in self.spinrows:
            for tau,wt in self.spinrows:
                eta = sum(1 << a for a in range(self.n) if sig[a] == tau[a])
                eligible = sum(1 << i for i,(a,b) in enumerate(self.edges)
                               if sig[a] == sig[b] and tau[a] == tau[b])
                if eligible not in bondcache:
                    bondcache[eligible] = [
                        (om, prod((probabilities[i] if om >> i & 1 else 1-probabilities[i]
                                   for i in bits(eligible)), start=F(1)))
                        for om in subsets(eligible)]
                pspin = ws*wt/self.z**2
                for om,p in bondcache[eligible]:
                    if p:
                        law[(eta,om)] += pspin*p
        need(sum(law.values()) == 1, 'original colored normalization')
        return dict(law)

    def source_tilt(self, law):
        out = defaultdict(F)
        for (eta,om),p in law.items():
            for a in range(self.n):
                for b in range(self.n):
                    if self.w[a]*self.w[b] and self.connected(om,a,b):
                        out[(a,b,eta,om)] += p*self.w[a]*self.w[b]/self.v
        need(sum(out.values()) == 1, 'source-tilted colored normalization')
        return dict(out)

    def native_parity(self):
        """Single-current odd graph, independently from high-temperature spin expansion."""
        out = defaultdict(F)
        for mask in range(self.full+1):
            wt = prod((self.t[i] for i in bits(mask)), start=F(1))
            if not wt:
                continue
            for a,b,wab in self.marks(self.boundaries[mask]):
                out[(a,b,mask)] += wab*wt/(self.ze*self.v)
        need(sum(out.values()) == 1, 'native source normalization')
        return dict(out)

    def current_coupling(self, mode='correct'):
        """No integer-current truncation: the five states sum each multiplicity exactly.

        State fields are (odd in current 1, odd in current 2, total support, weight).
        Wrong modes are negative controls for the two essential coloring/sprinkling steps.
        """
        states = []
        for t in self.t:
            d = 1-t*t
            states.append([(0,0,0,F(1)), (0,0,1,t*t/d), (1,1,1,t*t/d),
                           (1,0,1,t/d), (0,1,1,t/d)])
        geo, native = defaultdict(F), defaultdict(F)
        conditional = {}
        accepted = inclusion = 0
        denominator = self.zcur_sq*self.v
        for row in product(*states):
            p1 = p2 = support = 0
            weight = F(1)
            for i,(a,b,op,wt) in enumerate(row):
                p1 |= a << i
                p2 |= b << i
                support |= op << i
                weight *= wt
            if not weight or self.boundaries[p2]:
                continue
            marks = self.marks(self.boundaries[p1])
            if not marks:
                continue
            accepted += 1
            if support not in conditional:
                records = []
                blocks = self.parts[support]
                for colorbits in range(1 << len(blocks)):
                    eta = 0
                    for k,block in enumerate(blocks):
                        if colorbits >> k & 1:
                            eta |= block
                    eligible = sum(1 << i for i,(a,b) in enumerate(self.edges)
                                   if not support >> i & 1 and
                                   (mode == 'unrestricted' or ((eta >> a & 1) == (eta >> b & 1))))
                    prob = [4*t/(1+t)**2 if mode == 'wrong_temperature' else 2*t/(1+t)
                            for t in self.t]
                    for new in subsets(eligible):
                        p = F(1,1 << len(blocks))
                        for i in bits(eligible):
                            p *= prob[i] if new >> i & 1 else 1-prob[i]
                        if p:
                            records.append((eta,support|new,p))
                need(sum(p for _,_,p in records) == 1, 'conditional sprinkling kernel')
                conditional[support] = records
            for a,b,wab in marks:
                mass = weight*wab/denominator
                native[(a,b,p1)] += mass
                for eta,om,p in conditional[support]:
                    need(p1 & ~support == 0 and support & ~om == 0, 'edgewise native inclusion')
                    need(self.connected(om,a,b), 'source connectivity including repeated marks')
                    if mode == 'correct':
                        need(all((eta >> x & 1) == (eta >> y & 1)
                                 for i,(x,y) in enumerate(self.edges) if om >> i & 1),
                             'one overlap sign on every open component')
                    inclusion += 1
                    geo[(a,b,eta,om)] += mass*p
        need(sum(geo.values()) == sum(native.values()) == 1, 'coupled marginal normalization')
        return dict(geo), dict(native), accepted, inclusion


def dfact(n):
    return prod(range(n,0,-2))


def test_model(name, model):
    direct = model.colored_spin_law()
    tilted = model.source_tilt(direct)
    coupled, native, accepted, inclusions = model.current_coupling()
    need(coupled == tilted, f'{name}: full endpoint/overlap/bond marginal disagrees')
    need(native == model.native_parity(), f'{name}: single original sourced parity marginal')
    allsub = domain_checks = bracket_checks = 0
    support = sum(1 << a for a,w in enumerate(model.w) if w)
    delta = (3*model.v**2-model.m4)/(2*model.v**2)
    max_gap = F(0)
    for query in range(model.full+1):
        captured = F(0)
        cross = F(0)
        for (eta,om),p in direct.items():
            qp = qm = F(0)
            for c in model.parts[om & query]:
                mass = sum((model.w[a] for a in bits(c)), F(0))
                if eta >> next(bits(c)) & 1:
                    qp += mass**2
                else:
                    qm += mass**2
            captured += p*(qp+qm)
            cross += p*qp*qm
        epsilon = 1-captured/model.v
        native_miss = sum((p for (a,b,parity),p in native.items()
                           if not model.connected(parity & query,a,b)), F(0))
        need(0 <= epsilon <= native_miss <= 1, f'{name}: queried connection/capture bound')
        allsub += 1
        upper = 1-4*cross/model.v**2
        gap = upper-delta
        need(0 <= delta <= upper <= 1, f'{name}: physical defect bracket')
        max_gap = max(max_gap, native_miss-epsilon)
        for k in (3,4,5):
            # U-delta <= 4 [(2k-1)!! epsilon^(k-2)]^(1/(k-1)).
            need((gap/4)**(k-1) <= dfact(2*k-1)*epsilon**(k-2),
                 f'{name}: original-variance bracket modulus')
            bracket_checks += 1
        for dom in range(model.allv+1):
            if support & ~dom or model.edge_mask(dom) != query:
                continue
            escaping = sum((p for (a,b,parity),p in native.items()
                            if model.conn[parity][a] & ~dom), F(0))
            need(epsilon <= native_miss <= escaping <= 1, f'{name}: domain escape bound')
            domain_checks += 1
    return {
        'name':name, 'vertices':model.n, 'edges':len(model.edges), 'variance':str(model.v),
        'fourth_defect':str(delta), 'unbiased_colored_states':len(direct),
        'source_tilted_states':len(tilted), 'exact_current_states':accepted,
        'edgewise_inclusion_checks':inclusions, 'query_edge_sets':allsub,
        'source_containing_domains':domain_checks, 'defect_bracket_checks':bracket_checks,
        'max_capture_vs_native_miss_slack':str(max_gap),
    }


def run():
    models = [
        ('singleton',Model(1,[],[],[F(1)])),
        ('edge_diffuse',Model(2,[(0,1)],[F(1,2)],[F(1),F(2)])),
        ('path_with_hidden_vertex',Model(3,[(0,1),(1,2)],[F(1,3),F(2,3)],[F(1),F(0),F(2)])),
        ('triangle',Model(3,[(0,1),(1,2),(2,0)],[F(1,2)]*3,[F(1)]*3)),
        ('square_opposite',Model(4,[(0,1),(1,2),(2,3),(3,0)],[F(1,2)]*4,[F(1),F(0),F(1),F(0)])),
        ('weighted_square_diagonal',Model(4,[(0,1),(1,2),(2,3),(3,0),(0,2)],
                                         [F(1,3),F(1,2),F(2,3),F(1,4),F(3,5)],
                                         [F(1),F(2),F(0),F(1,2)])),
        ('zero_coupling_disconnected',Model(4,[(0,1),(1,2),(2,3)],[F(1,2),F(0),F(1,3)],
                                           [F(1),F(0),F(2),F(0)])),
        ('single_mark_square',Model(4,[(0,1),(1,2),(2,3),(3,0)],[F(1,2)]*4,[F(1),F(0),F(0),F(0)])),
        ('tetrahedron_diffuse',Model(4,[(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)],
                                    [F(1,3)]*6,[F(1)]*4)),
    ]
    rows = [test_model(name,model) for name,model in models]
    guard = models[1][1]
    wanted = guard.source_tilt(guard.colored_spin_law())
    controls = []
    for mode in ('unrestricted','wrong_temperature'):
        got,_,_,_ = guard.current_coupling(mode)
        need(got != wanted, f'negative control {mode} was not rejected')
        controls.append(mode)
    # A size-biased colored geometry cannot be replaced by the unweighted one.
    direct = guard.colored_spin_law()
    marginal = defaultdict(F)
    for (a,b,eta,om),p in wanted.items():
        marginal[(eta,om)] += p
    need(dict(marginal) != direct, 'size-bias negative control')
    controls.append('omit_quadratic_source_size_bias')
    count_keys = ('unbiased_colored_states','source_tilted_states','exact_current_states',
                  'edgewise_inclusion_checks','query_edge_sets','source_containing_domains',
                  'defect_bracket_checks')
    return {
        'research_date':'2026-10-06',
        'baseline':'b9f89a746ec93a45897366370e86a1d2cbf63a2c',
        'scope':'Exact finite regressions; the growing-scale capture bound relies on the written proof and pinned localization theorem.',
        'models':rows, 'totals':{key:sum(row[key] for row in rows) for key in count_keys},
        'rejected_controls':controls,
        'guards':['All repeated source marks retained', 'Correct original source normalizer',
                  'Untruncated current multiplicities summed in five edge states',
                  'Sprinkling restricted to equal overlap colors at 1-exp(-2K)',
                  'No unweighted source-law substitution', 'No positive critical defect inferred'],
        'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path)
    args = parser.parse_args()
    result = run()
    text = json.dumps(result,indent=2,ensure_ascii=False)+'\n'
    if args.output:
        args.output.parent.mkdir(parents=True,exist_ok=True)
        args.output.write_text(text,encoding='utf-8')
    print(text)
