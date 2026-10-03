"""Exact source-pairing and optimal-cut checks; no current-count truncation.

Run with: uv run --offline python checks/check_parity_core_and_min_cuts.py
The finite tests complement the written all-size arguments.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
from collections import Counter, defaultdict, deque
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path

BASELINE = '8f945715910d29656dbd33a5b10218582fdba9b7'
COUNTS: dict[str, int] = defaultdict(int)
PAIRINGS = ((0, 1, 2, 3), (0, 2, 1, 3), (0, 3, 1, 2))


def require(value: bool, message: str) -> None:
    if not value:
        raise AssertionError(message)


def bits(mask: int):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def subsets(mask: int):
    part = mask
    while True:
        yield part
        if not part:
            return
        part = (part - 1) & mask


def xor_marks(labels):
    result = 0
    for i in labels:
        result ^= 1 << i
    return result


def solve(a, b):
    """Rational Gauss-Jordan solve, distinct from the previous Schur solver."""
    n = len(b)
    rows = [list(row) + [rhs] for row, rhs in zip(a, b)]
    for j in range(n):
        pivot = next((i for i in range(j, n) if rows[i][j]), None)
        require(pivot is not None, 'nonsingular voltage matrix')
        rows[j], rows[pivot] = rows[pivot], rows[j]
        den = rows[j][j]
        rows[j] = [x / den for x in rows[j]]
        for i in range(n):
            if i != j:
                ratio = rows[i][j]
                rows[i] = [x-ratio*y for x, y in zip(rows[i], rows[j])]
    return [row[-1] for row in rows]


class Graph:
    def __init__(self, n, edges, resistances=None):
        self.n = n
        self.edges = tuple(edges)
        self.m = len(self.edges)
        self.resistances = tuple(resistances or [Q(1)]*self.m)
        require(len(self.resistances) == self.m and
                all(r > 0 for r in self.resistances), 'positive metric')

    @lru_cache(None)
    def components(self, support):
        roots = list(range(self.n))
        def root(v):
            while roots[v] != v:
                roots[v] = roots[roots[v]]
                v = roots[v]
            return v
        for e in bits(support):
            a, b = self.edges[e]
            roots[root(a)] = root(b)
        sets = defaultdict(int)
        for v in range(self.n):
            sets[root(v)] |= 1 << v
        return tuple(sets[root(v)] for v in range(self.n))

    @lru_cache(None)
    def boundary(self, mask):
        result = 0
        for e in bits(mask):
            a, b = self.edges[e]
            result ^= (1 << a) ^ (1 << b)
        return result

    @lru_cache(None)
    def parity_fibers(self, support):
        result = defaultdict(list)
        for red in subsets(support):
            result[self.boundary(red)].append(red)
        return {a: tuple(v) for a, v in result.items()}

    @lru_cache(None)
    def bonds(self, forced, support, x, z):
        """Enumerate cuts by VERTEX sides, not by optional-edge deletion."""
        regions = self.components(support)
        region = regions[x]
        require(region == regions[z], 'connected support')
        cores = self.components(forced)
        require(cores[x] != cores[z], 'distinct terminal cores')
        interior = sorted(set(cores[v] for v in bits(region)) - {cores[x], cores[z]})
        out = []
        for flags in range(1 << len(interior)):
            left = cores[x]
            for j, item in enumerate(interior):
                if flags >> j & 1:
                    left |= item
            right = region ^ left
            cut = 0
            for e in bits(support & ~forced):
                a, b = self.edges[e]
                if ((left >> a & 1 and right >> b & 1) or
                        (left >> b & 1 and right >> a & 1)):
                    cut |= 1 << e
            after = self.components(support & ~cut)
            if cut and after[x] == left and after[z] == right:
                out.append(cut)
        require(bool(out), 'at least one terminal bond')
        require(len(out) == len(set(out)), 'one orientation per bond')
        return tuple(out)

    @lru_cache(None)
    def min_policy(self, forced, support, x, z):
        choices = self.bonds(forced, support, x, z)
        size = min(cut.bit_count() for cut in choices)
        least = [cut for cut in choices if cut.bit_count() == size]
        masses = [math.prod(self.resistances[e] for e in bits(cut)) for cut in least]
        norm = sum(masses, Q(0))
        return size, dict(zip(least, [a/norm for a in masses]))

    def maxflow(self, forced, support, x, z):
        """Independent integer augmenting-path certificate on the quotient."""
        cores = self.components(forced)
        nodes = sorted(set(cores))
        ix = {a: i for i, a in enumerate(nodes)}
        cap = [[0]*len(nodes) for _ in nodes]
        for e in bits(support & ~forced):
            a, b = self.edges[e]
            a, b = ix[cores[a]], ix[cores[b]]
            if a != b:
                cap[a][b] += 1
                cap[b][a] += 1
        source, sink = ix[cores[x]], ix[cores[z]]
        flow = 0
        while True:
            prev = {source: -1}
            todo = deque([source])
            while todo and sink not in prev:
                a = todo.popleft()
                for b, value in enumerate(cap[a]):
                    if value and b not in prev:
                        prev[b] = a
                        todo.append(b)
            if sink not in prev:
                return flow
            amount = min(cap[prev[b]][b] for b in self._backtrack(prev, source, sink))
            for b in self._backtrack(prev, source, sink):
                a = prev[b]
                cap[a][b] -= amount
                cap[b][a] += amount
            flow += amount

    @staticmethod
    def _backtrack(prev, source, sink):
        b = sink
        while b != source:
            yield b
            b = prev[b]

    @lru_cache(None)
    def voltage(self, forced, support, x, z):
        region = self.components(support)[x]
        cores = self.components(forced)
        require(region == self.components(support)[z], 'voltage connectivity')
        interior = sorted(set(cores[v] for v in bits(region)) - {cores[x], cores[z]})
        ix = {a: j for j, a in enumerate(interior)}
        mat = [[Q(0) for _ in interior] for _ in interior]
        rhs = [Q(0) for _ in interior]
        for e in bits(support & ~forced):
            a, b = self.edges[e]
            if not (region >> a & 1):
                continue
            a, b = cores[a], cores[b]
            if a == b:
                continue
            c = 1/self.resistances[e]
            for i, j in ((a, b), (b, a)):
                if i in ix:
                    mat[ix[i]][ix[i]] += c
                    if j in ix:
                        mat[ix[i]][ix[j]] -= c
                    elif j == cores[z]:
                        rhs[ix[i]] += c
        vals = {cores[x]: Q(0), cores[z]: Q(1), **dict(zip(interior, solve(mat, rhs)))}
        voltage = tuple(vals.get(cores[i], Q(0)) for i in range(self.n))
        energy = sum(((voltage[a]-voltage[b])**2/self.resistances[e]
                      for e, (a, b) in enumerate(self.edges) if support >> e & 1), Q(0))
        require(energy > 0, 'positive electrical energy')
        return voltage, 1/energy

    def access_bridges(self, forced, support, x, y):
        if x == y:
            return Q(0)
        require(self.components(support)[x] == self.components(support)[y], 'access connectivity')
        result = Q(0)
        for e in bits(support & ~forced):
            c = self.components(support & ~(1 << e))
            if c[x] != c[y]:
                result += self.resistances[e]
        return result

    @lru_cache(None)
    def reliability(self, forced, x, z, probabilities, compare_harmonic=True):
        if self.components(forced)[x] == self.components(forced)[z]:
            return Q(1), tuple([Q(0)]*(self.m+1)), Q(0)
        active = sum(1 << e for e, p in enumerate(probabilities) if p and not (forced >> e & 1))
        require(all(0 <= p < 1 for p in probabilities), 'Bernoulli range')
        connected = [Q(0)]*(self.m+1)
        inserted = [Q(0)]*(self.m+1)
        harmonic = [Q(0)]*(self.m+1)
        theta = Q(0)
        for optional in subsets(active):
            mass = math.prod(probabilities[e] if optional >> e & 1 else 1-probabilities[e]
                             for e in bits(active))
            support = forced | optional
            c = self.components(support)
            COUNTS['optional_supports'] += 1
            if c[x] == c[z]:
                theta += mass
                size, policy = self.min_policy(forced, support, x, z)
                require(sum(policy.values()) == 1, 'unit cut allocation')
                require(self.maxflow(forced, support, x, z) == size, 'integer flow/min-cut agreement')
                COUNTS['flow_min_cut_checks'] += 1
                connected[size] += mass
                if compare_harmonic:
                    voltage, reff = self.voltage(forced, support, x, z)
                    levels = sorted(set(voltage[i] for i in bits(c[x])))
                    for low, high in zip(levels, levels[1:]):
                        cut = 0
                        h = (low+high)/2
                        for e in bits(support & ~forced):
                            a, b = self.edges[e]
                            if (voltage[a] < h) != (voltage[b] < h):
                                cut |= 1 << e
                        require(cut in self.bonds(forced, support, x, z), 'legal harmonic cut')
                        harmonic[cut.bit_count()] += mass*(high-low)
                    raw = sum((self.resistances[e] for e in bits(support & ~forced)
                               if self.components(support & ~(1 << e))[x] !=
                               self.components(support & ~(1 << e))[z]), Q(0))
                    require(raw/reff <= (1 if size == 1 else 0), 'bridge allocation dominates voltage')
            else:
                interface = 0
                for e in bits(active & ~optional):
                    a, b = self.edges[e]
                    if ((c[x] >> a & 1 and c[z] >> b & 1) or
                            (c[x] >> b & 1 and c[z] >> a & 1)):
                        interface |= 1 << e
                for cut in subsets(interface):
                    if not cut:
                        continue
                    size, policy = self.min_policy(forced, support | cut, x, z)
                    weight = policy.get(cut, Q(0))
                    odds = math.prod(probabilities[e]/(1-probabilities[e]) for e in bits(cut))
                    inserted[cut.bit_count()] += mass*odds*weight
                    COUNTS['disconnected_insertions'] += 1
                    if cut.bit_count() == 1:
                        e = next(bits(cut))
                        a, b = self.edges[e]
                        if not (c[x] >> a & 1):
                            a, b = b, a
                        den = self.resistances[e] + self.access_bridges(forced, support, x, a) + self.access_bridges(forced, support, b, z)
                        require(weight == self.resistances[e]/den, 'closed bridge-tree formula')
                        COUNTS['bridge_tree_formula_checks'] += 1
        require(connected == inserted, 'orderwise insertion equality')
        require(sum(connected) == theta, 'whole optimal expansion')
        for order in range(1, self.m+1):
            tail = sum(connected[order+1:])
            require(tail <= theta**(order+1), 'conditional product BK tail')
            if compare_harmonic:
                require(sum(harmonic[:order+1]) <= sum(connected[:order+1]), 'optimality against harmonic policy')
            COUNTS['truncation_and_tail_checks'] += 1
        COUNTS['complete_cut_identities'] += 1
        return theta, tuple(inserted), harmonic[1]


def spin_data(n, edges, w):
    rows = []
    z = variance = fourth = Q(0)
    for signs in itertools.product((-1, 1), repeat=n):
        mass = math.prod(1+t*signs[a]*signs[b] for a, b, t in edges)
        magnet = sum(v*s for v, s in zip(w, signs))
        rows.append((signs, mass))
        z += mass
        variance += mass*magnet**2
        fourth += mass*magnet**4
    variance /= z
    fourth /= z
    moments = {mask: sum((mass*math.prod(signs[i] for i in bits(mask))
                         for signs, mass in rows), Q(0))/z for mask in range(1 << n)}
    return z/(2**n), variance, (3*variance**2-fourth)/(2*variance**2), moments


def parity_data(g, couplings):
    table = defaultdict(list)
    for parity in range(1 << g.m):
        mass = math.prod(couplings[e] for e in bits(parity))
        if mass:
            table[g.boundary(parity)].append((parity, mass))
    return table


def mark_count(labels):
    return math.factorial(4)//math.prod(math.factorial(k) for k in Counter(labels).values())


def conditional_core(g, support, odd, labels):
    fibers = g.parity_fibers(support)
    all_counts, core_counts = [], []
    groups = g.components(odd)
    allocation = Counter(groups[v] for v in labels)
    require(sorted(allocation.values()) in ([4], [2, 2]), 'even source counts in total-odd cores')
    for a, b, c, d in PAIRINGS:
        red_options = fibers[xor_marks((labels[a], labels[b]))]
        hit = 0
        for red in red_options:
            core = g.components(red | odd)
            meeting = len({core[v] for v in labels}) == 1
            hit += meeting
            if groups[labels[a]] != groups[labels[b]] or len(allocation) == 1:
                require(meeting, 'cross-pair forcing of odd-union connection')
            COUNTS['conditional_red_parity_checks'] += 1
        all_counts.append(len(red_options))
        core_counts.append(hit)
    require(len(set(all_counts)) == 1, 'equal pairing allocation counts')
    require(sum(core_counts) >= 2*all_counts[0], 'two-thirds conditional source-pairing bound')
    COUNTS['conditional_pairing_cells'] += 1
    return Q(sum(core_counts), 3*all_counts[0])


def physical_model(name, n, edges, w, total_check=True):
    g = Graph(n, [(a, b) for a, b, _ in edges])
    ts = tuple(t for _, _, t in edges)
    zht, variance, delta, moments = spin_data(n, edges, w)
    table = parity_data(g, ts)
    require(sum(m for _, m in table[0]) == zht, 'spin/high-temperature partition agreement')
    pair_states = []
    for boundary, entries in table.items():
        labels = list(bits(boundary))
        endpoints = []
        if not labels:
            endpoints = [(i, w[i]**2) for i in range(n) if w[i]]
        elif len(labels) == 2:
            i, j = labels
            if w[i]*w[j]:
                endpoints = [(i, 2*w[i]*w[j])]
        for parity, mass in entries:
            for root, source in endpoints:
                pair_states.append((parity, root, mass*source/(variance*zht)))
    require(sum(p for _, _, p in pair_states) == 1, 'marked single-source parity law')
    frozen = defaultdict(Q)
    for a, x, p in pair_states:
        for b, z, q in pair_states:
            forced = a | b
            cores = g.components(forced)
            x0, z0 = min(bits(cores[x])), min(bits(cores[z]))
            frozen[(forced, min(x0, z0), max(x0, z0))] += p*q
    theta0 = connection = harmonic1 = Q(0)
    optimal = [Q(0)]*(g.m+1)
    half = Q(0)
    for (forced, x, z), mass in frozen.items():
        COUNTS['physical_frozen_bases'] += 1
        if x == z:
            theta0 += mass
            connection += mass
            half += mass
            continue
        theta, cuts, harmonic = g.reliability(forced, x, z, tuple(t*t for t in ts))
        half += mass*g.reliability(forced, x, z, tuple(t*t/2 for t in ts), False)[0]
        connection += mass*theta
        harmonic1 += mass*harmonic
        for k, value in enumerate(cuts):
            optimal[k] += mass*value
    require(connection == delta, 'physical switching versus independent spin fourth moment')
    require(2*delta <= 3*theta0 <= 3*delta, 'physical core sandwich')
    require(2*delta <= 3*half and half <= delta, 'whole frozen-flow sandwich')
    for k in range(1, g.m+1):
        c = sum(optimal[:k+1])/(1-delta) if delta < 1 else Q(0)
        require(delta >= 3*c/(1+3*c), 'strengthened threefold cut lower comparator')
        COUNTS['source_cut_comparators'] += 1
    # Check the FOUR-LABEL, THREE-PAIRING statement without source averaging.
    for labels in itertools.combinations_with_replacement(range(n), 4):
        d4 = -moments[xor_marks(labels)] + sum(moments[xor_marks((labels[a], labels[b]))]*moments[xor_marks((labels[c], labels[d]))]
                  for a, b, c, d in PAIRINGS)
        raw_core = Q(0)
        for a, b, c, d in PAIRINGS:
            red_list = table.get(xor_marks((labels[a], labels[b])), ())
            blue_list = table.get(xor_marks((labels[c], labels[d])), ())
            for red, r in red_list:
                for blue, s in blue_list:
                    cc = g.components(red | blue)
                    if cc[labels[a]] == cc[labels[c]]:
                        raw_core += r*s/(zht*zht)
        require(d4 <= raw_core <= 3*d4/2, 'pointwise symmetrized four-label comparison')
        COUNTS['four_label_inequalities'] += 1
    if total_check:
        total_meet = total_core = Q(0)
        labels_by_boundary = defaultdict(list)
        for labels in itertools.combinations_with_replacement(range(n), 4):
            sw = math.prod(w[i] for i in labels)
            if sw:
                labels_by_boundary[xor_marks(labels)].append((labels, sw*mark_count(labels)))
        for state in itertools.product(range(3), repeat=g.m):
            support = sum(1 << e for e, kind in enumerate(state) if kind)
            odd = sum(1 << e for e, kind in enumerate(state) if kind == 2)
            edge_mass = math.prod((1-t*t, 2*t*t, 2*t)[kind] for t, kind in zip(ts, state))
            if not edge_mass:
                continue
            components = g.components(support)
            ncomp = len(set(components))
            mass = edge_mass*Q(2)**(ncomp-n)/(variance**2*zht**2)
            for labels, sw in labels_by_boundary[g.boundary(odd)]:
                if len({components[i] for i in labels}) != 1:
                    continue
                conditional = conditional_core(g, support, odd, labels)
                total_meet += mass*sw
                total_core += mass*sw*conditional
            COUNTS['untruncated_total_current_classes'] += 1
        require(total_meet == delta and total_core == theta0, 'separate total-current reconstruction')
    COUNTS['physical_models'] += 1
    return {'model': name, 'variance': str(variance), 'delta': str(delta), 'odd_core_meeting': str(theta0),
            'core_fraction': str(theta0/delta), 'harmonic_single_mass': str(harmonic1),
            'optimal_cut_masses': [str(x) for x in optimal[1:]],
            'bridge_tree_single_lower_bound': str(3*optimal[1]/(1-delta+3*optimal[1])) if g.m and delta < 1 else None}


def labeled_link_checks():
    # Directly enumerate colors of distinguishable copies; NOT parity fibers.
    g = Graph(3, [(0, 1), (1, 2), (0, 2)])
    for counts in itertools.product(range(4), repeat=3):
        copies = [e for e, count in enumerate(counts) for _ in range(count)]
        support = sum(1 << e for e, count in enumerate(counts) if count)
        odd = sum(1 << e for e, count in enumerate(counts) if count % 2)
        raw = Counter()
        for coloring in range(1 << len(copies)):
            red = 0
            for j, e in enumerate(copies):
                if coloring >> j & 1:
                    red ^= 1 << e
            raw[(g.boundary(red), red)] += 1
        fibers = g.parity_fibers(support)
        factor = 2**(sum(counts)-support.bit_count())
        for boundary, parities in fibers.items():
            require(all(raw[(boundary, red)] == factor for red in parities), 'equal distinguishable-link multiplicity')
            require(sum(raw[(boundary, red)] for red in parities) == 2**(sum(counts)-g.n+len(set(g.components(support)))), 'incidence-rank dimension')
            COUNTS['labeled_link_fiber_checks'] += 1
        for labels in itertools.combinations_with_replacement(range(3), 4):
            if xor_marks(labels) == g.boundary(odd) and len({g.components(support)[i] for i in labels}) == 1:
                conditional_core(g, support, odd, labels)
    path = Graph(5, [(i, i+1) for i in range(4)])
    value = conditional_core(path, (1 << 4)-1, 0, (0, 0, 4, 4))
    require(value == Q(2, 3), 'conditional sharp two-thirds example')
    return {'conditioned_even_path_pairing_average': str(value),
            'fixed_aligned_repeated_pair_core_probability': '0'}


def network_checks():
    specs = [
        ('path', 5, [(i, i+1) for i in range(4)], 0, 0, 4, Q(1, 4)),
        ('square', 4, [(0, 1), (1, 2), (2, 3), (3, 0)], 0, 0, 2, Q(1, 4)),
        ('square_tail', 5, [(0, 1), (1, 2), (2, 3), (3, 0), (2, 4)], 0, 0, 4, Q(1, 4)),
        ('forced_cycle', 5, [(0, 1), (1, 2), (2, 0), (2, 3), (3, 4), (1, 4)], 7, 0, 4, Q(1, 5)),
        ('parallel', 2, [(0, 1)]*4, 0, 0, 1, Q(1, 3)),
        ('unequal_metric', 5, [(0, 1), (1, 2), (2, 3), (3, 0), (2, 4)], 0, 0, 4, Q(1, 4)),
    ]
    result = []
    for name, n, edges, forced, x, z, p in specs:
        rs = [Q(i+1) for i in range(len(edges))] if name == 'unequal_metric' else None
        graph = Graph(n, edges, rs)
        theta, terms, harmonic = graph.reliability(forced, x, z, tuple([p]*len(edges)))
        result.append({'network': name, 'connection': str(theta), 'optimal_order_masses': [str(a) for a in terms[1:]], 'harmonic_first_mass': str(harmonic)})
    cube = [(a, b) for a in range(8) for b in range(a+1, 8) if (a ^ b).bit_count() == 1]
    g = Graph(8, cube)
    theta, terms, harmonic = g.reliability(0, 0, 7, tuple([Q(1, 9)]*len(cube)))
    result.append({'network': 'cubic_Bernoulli_only', 'connection': str(theta), 'optimal_order_masses': [str(a) for a in terms[1:]], 'harmonic_first_mass': str(harmonic)})
    require(not any(terms[4:]), 'degree-three terminal makes optimized order three exact')
    return result


def bundle_chain_checks():
    # Exact polynomial/binomial quantities; the written proof supplies the limit.
    result = []
    for length, width in ((2, 3), (3, 2), (4, 2)):
        p = Q(1, 4)
        edges = [(j, j+1) for j in range(length) for _ in range(width)] + [(length, length+1)]
        net = Graph(length+2, edges)
        theta, orders, harmonic = net.reliability(0, 0, length+1, tuple([p]*len(edges)))
        independent_harmonic = Q(0)
        independent_connection = Q(0)
        for ks in itertools.product(range(1, width+1), repeat=length):
            mass = p*math.prod(math.comb(width, k)*p**k*(1-p)**(width-k) for k in ks)
            independent_connection += mass
            independent_harmonic += mass*(1+sum(k == 1 for k in ks))/(1+sum(Q(1, k) for k in ks))
        require(theta == independent_connection == p*(1-(1-p)**width)**length, 'independent bundle reliability')
        require(orders[1] == theta and not any(orders[2:]), 'mandatory-tail optimality')
        require(harmonic == independent_harmonic, 'independent binomial harmonic average')
        require(harmonic <= p*(length*width*p*(1-p)**(width-1)+Q(width, length+width)), 'bundle upper bound')
        COUNTS['independent_bundle_binomial_checks'] += 1
    for length, width in ((2, 3), (8, 12), (32, 24), (128, 48)):
        p = Q(1, 4)
        q = 1-p
        theta = p*(1-q**width)**length
        harm_bound = p*(length*width*p*q**(width-1)+Q(width, length+width))
        scale = 10**8
        lower = Q((theta*scale).numerator//(theta*scale).denominator, scale)
        upper = Q(-((-harm_bound*scale).numerator//(-harm_bound*scale).denominator), scale)
        require(lower <= theta and harm_bound <= upper, 'exact directed rational enclosure')
        result.append({'layers': length, 'parallel_width': width, 'connection_lower': str(lower), 'harmonic_single_upper': str(upper), 'optimized_first_term_is_exact': True})
        COUNTS['bundle_chain_algebra_checks'] += 1
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--write-results', type=Path)
    args = parser.parse_args()
    examples = []
    models = [
        ('isolated', 1, [], [Q(1)]),
        ('edge', 2, [(0, 1, Q(1, 2))], [Q(1), Q(1)]),
        ('path_hidden', 3, [(0, 1, Q(1, 2)), (1, 2, Q(1, 3))], [Q(1), Q(0), Q(2)]),
        ('triangle', 3, [(0, 1, Q(1, 3)), (1, 2, Q(1, 2)), (2, 0, Q(1, 4))], [Q(1), Q(2), Q(1)]),
        ('star', 4, [(0, i, Q(1, 2)) for i in (1, 2, 3)], [Q(1)]*4),
        ('square', 4, [(0, 1, Q(1, 3)), (1, 2, Q(1, 3)), (2, 3, Q(1, 3)), (3, 0, Q(1, 3))], [Q(1)]*4),
        ('square_leaf', 5, [(0, 1, Q(1, 3)), (1, 2, Q(1, 3)), (2, 3, Q(1, 3)), (3, 0, Q(1, 3)), (3, 4, Q(1, 2))], [Q(1), Q(0), Q(2), Q(0), Q(1)]),
        ('shared_squares', 6, [(0, 1, Q(1, 3)), (1, 2, Q(1, 3)), (2, 3, Q(1, 3)), (3, 0, Q(1, 3)), (2, 4, Q(1, 3)), (4, 5, Q(1, 3)), (5, 3, Q(1, 3))], [Q(1)]*6),
        ('zero_disconnected', 4, [(0, 1, Q(1, 2)), (1, 2, Q(0)), (2, 3, Q(1, 3))], [Q(1), Q(0), Q(2), Q(1)]),
    ]
    for spec in models:
        examples.append(physical_model(*spec))
    guards = labeled_link_checks()
    networks = network_checks()
    # A physical source mixture: disjoint copies invalidate unconditioned BK powers.
    square = next(x for x in examples if x['model'] == 'square')
    ds, th = Q(square['delta']), Q(square['odd_core_meeting'])
    tail = sum(Q(a) for a in square['optimal_cut_masses'][1:])
    require(tail > 0, 'nonzero actual-source higher-cut sector')
    copies = 1 + (ds*ds/tail).numerator//(ds*ds/tail).denominator
    require(tail/copies > (ds/copies)**2, 'BK cannot be averaged into global defect powers')
    guards['disjoint_square_copies'] = copies
    guards['mixture_defect'] = str(ds/copies)
    guards['mixture_two_path_mass'] = str(tail/copies)
    guards['incorrect_global_square'] = str((ds/copies)**2)
    report = {'all_checks_passed': True, 'baseline': BASELINE,
              'arithmetic': 'Integer/Fraction. Parity fibers are summed exactly; total-current positive even/odd classes aggregate all multiplicities.',
              'counts': dict(sorted(COUNTS.items())), 'physical_examples': examples,
              'network_examples': networks, 'guards': guards,
              'bundle_chain_examples': bundle_chain_checks(),
              'scope': 'Finite regression of source-pairing comparison and minimum-cut allocation. BK is an identified primary input; no critical positive meeting estimate or conformal limit is certified.',
              'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    report['counts'] = dict(sorted(COUNTS.items()))
    text = json.dumps(report, indent=2, sort_keys=True) + '\n'
    if args.write_results:
        args.write_results.parent.mkdir(parents=True, exist_ok=True)
        args.write_results.write_text(text)
    print(text, end='')


if __name__ == '__main__':
    main()
