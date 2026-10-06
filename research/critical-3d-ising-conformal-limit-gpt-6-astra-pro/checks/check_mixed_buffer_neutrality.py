"""Exact untruncated regressions for buffered mixed-current source neutrality.

Run with uv run --offline python checks/check_mixed_buffer_neutrality.py --output <path>.
Every edge is summed in the classes zero, positive even, and odd. Rational
Pythagorean tangents make the complete integer-current sums exact. Independent
spin sums supply all partition functions and source normalizers. This program
checks finite identities, not the critical-lattice asymptotic theorem.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
import hashlib
from itertools import product
import json
from pathlib import Path


def need(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def tv(p: dict, q: dict) -> F:
    return sum((abs(p.get(k, F(0)) - q.get(k, F(0)))
                for k in p.keys() | q.keys()), F(0)) / 2


class Model:
    def __init__(self, name, vertices, edges, tangents, sech, domain, source):
        self.name, self.n, self.edges = name, vertices, tuple(edges)
        self.all = (1 << vertices) - 1
        self.d = sum(1 << x for x in domain)
        self.w = tuple(F(x) for x in source)
        need(all(self.w[x] >= 0 for x in range(vertices)), 'positive source')
        need(all(not self.w[x] or self.d >> x & 1 for x in range(vertices)), 'source in D')
        self.c = tuple(1 / F(s) for s in sech)
        self.s = tuple(F(t) / F(z) for t, z in zip(tangents, sech))
        need(all(F(t)**2 + F(z)**2 == 1 for t, z in zip(tangents, sech)), 'Pythagorean inputs')
        self.edge_weights = tuple((F(1), c-1, s) for c, s in zip(self.c, self.s))
        self.e_masks = tuple((1 << a) | (1 << b) for a, b in edges)
        self.zero = (0,) * len(edges)

    @lru_cache(None)
    def indices(self, domain):
        return tuple(e for e, mask in enumerate(self.e_masks) if mask & domain == mask)

    def restrict(self, states, domain):
        ids = set(self.indices(domain))
        return tuple(value if e in ids else 0 for e, value in enumerate(states))

    def boundary(self, states):
        out = 0
        for e, value in enumerate(states):
            if value == 2:
                out ^= self.e_masks[e]
        return out

    def weight(self, states, domain):
        out = F(1)
        for e in self.indices(domain):
            out *= self.edge_weights[e][states[e]]
        return out

    @lru_cache(None)
    def spins(self, domain):
        """Independent spin oracle: Z_cur and every inserted source partition."""
        vertices = [x for x in range(self.n) if domain >> x & 1]
        result = defaultdict(F)
        second = F(0)
        subsets = [s for s in range(1 << self.n) if s & domain == s]
        for signs in product((-1, 1), repeat=len(vertices)):
            sig = dict(zip(vertices, signs))
            weight = F(1)
            for e in self.indices(domain):
                a, b = self.edges[e]
                weight *= self.c[e] + self.s[e] * sig[a] * sig[b]
            for subset in subsets:
                value = 1
                for x in vertices:
                    if subset >> x & 1:
                        value *= sig[x]
                result[subset] += weight * value
            m = sum((self.w[x]*sig[x] for x in vertices), F(0))
            second += weight * m*m
        factor = 1 << len(vertices)
        partitions = {a: b / factor for a, b in result.items()}
        return partitions, second / factor / partitions[0]

    @lru_cache(None)
    def edge_deleted_partitions(self, removed):
        out = defaultdict(F)
        for signs in product((-1, 1), repeat=self.n):
            weight = F(1)
            for e, (a, b) in enumerate(self.edges):
                if not removed >> e & 1:
                    weight *= self.c[e] + self.s[e] * signs[a] * signs[b]
            for source in range(1 << self.n):
                insertion = 1
                for x in range(self.n):
                    if source >> x & 1:
                        insertion *= signs[x]
                out[source] += weight * insertion
        return {source: mass / (1 << self.n) for source, mass in out.items()}

    @lru_cache(None)
    def currents(self, domain):
        ids = self.indices(domain)
        grouped = defaultdict(dict)
        for values in product((0, 1, 2), repeat=len(ids)):
            states = [0] * len(self.edges)
            weight = F(1)
            for e, value in zip(ids, values):
                states[e] = value
                weight *= self.edge_weights[e][value]
            if weight:
                row = tuple(states)
                grouped[self.boundary(row)][row] = weight
        partitions, _ = self.spins(domain)
        for sources in range(1 << self.n):
            mass = sum(grouped.get(sources, {}).values(), F(0))
            need(mass == partitions.get(sources, F(0)), self.name + ': current/spin partition')
        return dict(grouped)

    @lru_cache(None)
    def component(self, occupied, domain, root):
        found = 1 << root
        while True:
            nxt = found
            for e in self.indices(domain):
                mask = self.e_masks[e]
                if occupied >> e & 1 and mask & found:
                    nxt |= mask
            if nxt == found:
                return found
            found = nxt

    def pair_rows(self, first, second):
        z1, v1 = self.spins(first)
        z2, _ = self.spins(second)
        norm = v1 * z1[0] * z2[0]
        need(norm > 0, 'nonzero mixed normalizer')
        p1, p2 = self.currents(first), self.currents(second)
        for a in range(self.n):
            for b in range(self.n):
                source_weight = self.w[a] * self.w[b]
                if not source_weight:
                    continue
                sources = (1 << a) ^ (1 << b)
                for n, wn in p1.get(sources, {}).items():
                    for m, wm in p2[0].items():
                        occupied = sum(1 << e for e in range(len(n)) if n[e] or m[e])
                        yield a, b, n, m, occupied, source_weight * wn * wm / norm


def check(model: Model):
    h, d = model.all, model.d
    zh, vh = model.spins(h)
    zd, vd = model.spins(d)
    need(0 < vd <= vh, 'GKS source-variance comparison')
    distributions, exterior = {}, defaultdict(F)
    cylinders = defaultdict(F)
    queried_edges = (1 << min(2, len(model.edges))) - 1
    pair_count = 0
    for label, first, second in [('HH', h, h), ('DH', d, h), ('DD', d, d)]:
        records = defaultdict(F)
        for a, b, n, m, occupied, probability in model.pair_rows(first, second):
            pair_count += 1
            if label == 'HH':
                nf = tuple(v if queried_edges >> e & 1 else 0 for e, v in enumerate(n))
                mf = tuple(v if queried_edges >> e & 1 else 0 for e, v in enumerate(m))
                cylinders[(a, b, nf, mf)] += probability
            c = model.component(occupied, h, a)
            key = (a, b, c, model.restrict(n, c), model.restrict(m, c))
            records[key] += probability
            if label == 'DH':
                s = model.component(occupied, d, a)
                need(s >> b & 1, 'both marks in restricted component')
                record = (a, b, s)
                exterior[(record, model.restrict(n, d ^ s), model.restrict(m, h ^ s))] += probability
        need(sum(records.values()) == 1, label + ': normalization')
        distributions[label] = dict(records)
    hh, dh, dd = (distributions[k] for k in ('HH', 'DH', 'DD'))
    tilted = model.edge_deleted_partitions(queried_edges)
    for (a, b, nf, mf), probability in cylinders.items():
        expected = model.w[a] * model.w[b] / vh
        expected *= model.weight(nf, h) * model.weight(mf, h)
        expected *= tilted[(1 << a) ^ (1 << b) ^ model.boundary(nf)] / zh[0]
        expected *= tilted[model.boundary(mf)] / zh[0]
        need(probability == expected, 'local class-cylinder spin-tilt formula')
    e_h = sum((p for r, p in hh.items() if r[2] & d != r[2]), F(0))
    e_m = sum((p for r, p in dh.items() if r[2] & d != r[2]), F(0))
    loss = 1 - vd / vh
    comparisons = 0
    for r in hh.keys() | dh.keys() | dd.keys():
        a, b, c, n, m = r
        if c & d != c:
            continue
        base = model.w[a] * model.w[b] * model.weight(n, c) * model.weight(m, c)
        rh = model.spins(h ^ c)[0][0] / zh[0]
        rd = model.spins(d ^ c)[0][0] / zd[0]
        need(rh <= rd, 'current-partition induced-domain order')
        need(hh.get(r, 0) == base * rh**2 / vh, 'HH complete record factorization')
        need(dh.get(r, 0) == base * rd*rh / vd, 'DH complete record factorization')
        need(dd.get(r, 0) == base * rd**2 / vd, 'DD complete record factorization')
        need(vh/vd * hh.get(r, 0) <= dh.get(r, 0) <= dd.get(r, 0), 'three-law sandwich')
        comparisons += 1
    need(loss <= e_h, 'variance loss <= HH escape')
    need(0 <= e_m <= (e_h-loss)/(1-loss) <= e_h, 'sharpened mixed escape')
    need(tv(dh, dd) == e_m, 'exact mixed/same-domain TV')
    need(tv(hh, dd) == e_h, 'exact full/same-domain TV')
    need(tv(hh, dh) <= e_h, 'full/mixed TV inequality')

    record_law, sectors = defaultdict(F), defaultdict(lambda: defaultdict(F))
    for (record, n, m), probability in exterior.items():
        record_law[record] += probability
        boundary = model.boundary(m)
        need(boundary & (h ^ d) == boundary, 'induced sources only on omitted vertices')
        need(boundary.bit_count() % 2 == 0, 'even induced source set')
        sectors[record][boundary] += probability
    surrogate = defaultdict(F)
    for record, probability in record_law.items():
        s = record[2]
        u, t = d ^ s, h ^ s
        pu, pt = model.currents(u)[0], model.currents(t)[0]
        norm = model.spins(u)[0][0] * model.spins(t)[0][0]
        for n, wn in pu.items():
            for m, wm in pt.items():
                surrogate[(record, n, m)] += probability*wn*wm/norm
    need(sum(surrogate.values()) == 1, 'surrogate normalization with preserved record')
    mixture_checks = 0
    for (record, n, m), probability in exterior.items():
        s = record[2]
        u, t = d ^ s, h ^ s
        b = model.boundary(m)
        expected = sectors[record][b] * model.weight(n, u) / model.spins(u)[0][0]
        expected *= model.weight(m, t) / model.spins(t)[0][b]
        need(probability == expected, 'exact conditionally independent source mixture')
        mixture_checks += 1
    error = sum((p for (r, n, m), p in exterior.items() if model.boundary(m)), F(0))
    need(tv(dict(exterior), dict(surrogate)) == error, 'annealed exterior TV = nonempty source mass')
    need(error <= e_m, 'nonempty induced source implies full exit')
    conditional = {r: 1-sectors[r].get(0, F(0))/p for r, p in record_law.items()}
    for epsilon in (F(1,10), F(1,3), F(3,4), F(1)):
        bad = sum((record_law[r] for r, value in conditional.items() if value > epsilon), F(0))
        need(bad * epsilon <= error, 'annealed-to-most-histories bound')
    if model.name == 'square_marked_singleton':
        r = (0, 0, d)
        need(record_law[r] == F(153,353), 'square conditioning probability')
        need(conditional[r] == F(9,34), 'retained rare-history obstruction')
        need(error == F(81,706), 'square unconditioned source-sector mass')
    if h == d or (h ^ d).bit_count() <= 1:
        need(error == 0, 'whole-domain / one-omitted-vertex guard')
    return {
        'model': model.name, 'vertices': model.n, 'edges': len(model.edges),
        'V_H': str(vh), 'V_D': str(vd), 'variance_loss': str(loss),
        'full_escape': str(e_h), 'mixed_escape': str(e_m),
        'full_mixed_record_TV': str(tv(hh, dh)),
        'annealed_exterior_TV': str(error),
        'largest_conditional_exterior_TV': str(max(conditional.values())),
        'untruncated_pair_class_states': pair_count,
        'inside_record_comparisons': comparisons,
        'exterior_mixture_checks': mixture_checks,
        'conditioning_records': len(record_law),
        'local_cylinder_checks': len(cylinders),
    }


def run():
    t, s = F(3,5), F(4,5)
    specs = [
        ('isolated', 1, [], [], [], [0], [1]),
        ('edge_buffer', 2, [(0,1)], [t], [s], [0], [1,0]),
        ('square_marked_singleton', 4, [(0,1),(1,2),(2,3),(3,0)], [t]*4, [s]*4, [0,1], [1,0,0,0]),
        ('square_two_sources', 4, [(0,1),(1,2),(2,3),(3,0)], [t]*4, [s]*4, [0,1], [1,2,0,0]),
        ('square_one_omitted', 4, [(0,1),(1,2),(2,3),(3,0)], [t]*4, [s]*4, [0,1,2], [1,0,2,0]),
        ('square_whole_domain', 4, [(0,1),(1,2),(2,3),(3,0)], [t]*4, [s]*4, [0,1,2,3], [1,0,2,1]),
        ('unequal_path', 4, [(0,1),(1,2),(2,3)], [t,F(5,13),F(8,17)], [s,F(12,13),F(15,17)], [0,1,2], [1,0,2,0]),
        ('two_cycle_core', 5, [(0,1),(1,2),(2,0),(0,3),(3,4),(4,2)], [t]*6, [s]*6, [0,1,2], [1,2,1,0,0]),
        ('zero_and_disconnected', 5, [(0,1),(1,2),(3,4)], [t,F(0),F(5,13)], [s,F(1),F(12,13)], [0,1,3], [1,0,0,2,0]),
    ]
    rows = [check(Model(*spec)) for spec in specs]
    counts = ('untruncated_pair_class_states', 'inside_record_comparisons',
              'exterior_mixture_checks', 'conditioning_records', 'local_cylinder_checks')
    return {
        'scope': 'Exact finite identities only; no critical simulation, no proof-assistant or independent-agent certification.',
        'models': rows,
        'totals': {key: sum(row[key] for row in rows) for key in counts},
        'guards': ['Repeated source marks retained', 'Own V_D and V_H source normalizers',
                   'Full and restricted components distinguished', 'Zero coupling and disconnected graphs',
                   'Nonempty exterior-source sectors retained', 'No uniform per-history claim'],
        'checker_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    result = run()
    text = json.dumps(result, indent=2) + '\n'
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(text)
    else:
        print(text, end='')
