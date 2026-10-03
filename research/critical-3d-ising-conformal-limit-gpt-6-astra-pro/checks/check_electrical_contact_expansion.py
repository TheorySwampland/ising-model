"""Exact harmonic-cut expansion for frozen-parity currents.

Run with uv run --offline python checks/check_electrical_contact_expansion.py.
No current multiplicity cutoff, floating spectral test, or external computation.
"""
from __future__ import annotations
import argparse
import hashlib
import itertools
import json
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path

BASELINE = '2b2f569b13b0a804ce06b4d50893c8fb9e0fb477'
COUNTS = defaultdict(int)


def require(value, message):
    if not value:
        raise AssertionError(message)


def bits(mask, size):
    return [i for i in range(size) if mask >> i & 1]


def subsets(mask):
    s = mask
    while True:
        yield s
        if not s:
            break
        s = (s-1) & mask


def solve(matrix, rhs):
    n = len(rhs)
    rows = [list(matrix[i])+[rhs[i]] for i in range(n)]
    for k in range(n):
        require(rows[k][k] > 0, 'positive Dirichlet pivot')
        for i in range(k+1, n):
            ratio = rows[i][k]/rows[k][k]
            for j in range(k+1, n+1):
                rows[i][j] -= ratio*rows[k][j]
            rows[i][k] = Q(0)
    out = [Q(0)]*n
    for i in range(n-1, -1, -1):
        out[i] = (rows[i][-1]-sum(rows[i][j]*out[j] for j in range(i+1, n)))/rows[i][i]
    return out


class Network:
    def __init__(self, n, edges, resistance=None):
        self.n, self.edges = n, tuple(edges)
        self.m = len(edges)
        self.resistance = tuple(resistance or [Q(1)]*self.m)
        require(all(r > 0 for r in self.resistance), 'positive resistances')

    @lru_cache(None)
    def components(self, mask):
        parent = list(range(self.n))
        def root(i):
            while parent[i] != i:
                parent[i] = parent[parent[i]]
                i = parent[i]
            return i
        for e in bits(mask, self.m):
            i, j = self.edges[e]
            parent[root(i)] = root(j)
        groups = defaultdict(int)
        for i in range(self.n):
            groups[root(i)] |= 1 << i
        return tuple(groups[root(i)] for i in range(self.n))

    @lru_cache(None)
    def voltage(self, forced, support, x, z):
        groups = self.components(forced)
        require(groups[x] != groups[z], 'different forced cores')
        region = self.components(support)[x]
        require(region >> z & 1, 'connected terminal cores')
        nodes = sorted({groups[i] for i in bits(region, self.n)})
        interior = [a for a in nodes if a not in (groups[x], groups[z])]
        ix = {a: i for i, a in enumerate(interior)}
        a = [[Q(0) for _ in interior] for _ in interior]
        rhs = [Q(0) for _ in interior]
        for e in bits(support & ~forced, self.m):
            i, j = self.edges[e]
            if not (region >> i & 1):
                continue
            u, v = groups[i], groups[j]
            if u == v:
                continue
            c = 1/self.resistance[e]
            for u0, v0 in ((u, v), (v, u)):
                if u0 in ix:
                    k = ix[u0]
                    a[k][k] += c
                    if v0 in ix:
                        a[k][ix[v0]] -= c
                    elif v0 == groups[z]:
                        rhs[k] += c
        ans = solve(a, rhs)
        vals = {groups[x]: Q(0), groups[z]: Q(1), **dict(zip(interior, ans))}
        v = tuple(vals.get(groups[i], Q(0)) for i in range(self.n))
        require(all(0 <= v[i] <= 1 for i in bits(region, self.n)), 'maximum principle')
        energy = sum(((v[i]-v[j])**2/self.resistance[e]
                      for e, (i, j) in enumerate(self.edges)
                      if support >> e & 1 and region >> i & 1), Q(0))
        require(energy > 0, 'positive terminal conductance')
        COUNTS['rational_voltage_solves'] += 1
        return v, 1/energy

    @lru_cache(None)
    def response(self, forced, x, z, probabilities):
        require(all(0 <= p < 1 for p in probabilities), 'finite Bernoulli probabilities')
        require(self.components(forced)[x] != self.components(forced)[z], 'unmerged base')
        optional = sum(1 << e for e, p in enumerate(probabilities) if p and not (forced >> e & 1))
        connected = [Q(0)]*(self.m+1)
        inserted = [Q(0)]*(self.m+1)
        disjoint = defaultdict(Q)
        connection = bridge_mean = Q(0)
        for omega in subsets(optional):
            prob = Q(1)
            for e in bits(optional, self.m):
                prob *= probabilities[e] if omega >> e & 1 else 1-probabilities[e]
            support = forced | omega
            components = self.components(support)
            s, t = components[x], components[z]
            COUNTS['bernoulli_support_states'] += 1
            if s == t:
                connection += prob
                v, resistance = self.voltage(forced, support, x, z)
                levels = sorted({v[i] for i in bits(s, self.n)})
                coarea = single = Q(0)
                for low, high in zip(levels, levels[1:]):
                    threshold = (low+high)/2
                    left = sum(1 << i for i in bits(s, self.n) if v[i] < threshold)
                    right = s ^ left
                    cut = sum(1 << e for e, (i, j) in enumerate(self.edges)
                              if support >> e & 1 and ((left >> i & 1 and right >> j & 1)
                                                       or (left >> j & 1 and right >> i & 1)))
                    require(cut and not (cut & forced), 'nonempty optional harmonic cut')
                    after = self.components(support & ~cut)
                    require(after[x] == left and after[z] == right, 'exactly two source sides')
                    gap = high-low
                    connected[cut.bit_count()] += prob*gap
                    coarea += gap
                    if cut.bit_count() == 1:
                        e = bits(cut, self.m)[0]
                        single += gap
                        require(gap == self.resistance[e]/resistance, 'single bridge voltage drop')
                    COUNTS['connected_harmonic_cuts'] += 1
                require(coarea == 1, 'unit harmonic coarea budget')
                direct = Q(0)
                for e in bits(omega, self.m):
                    if self.components(support & ~(1 << e))[x] != self.components(support & ~(1 << e))[z]:
                        direct += self.resistance[e]/resistance
                        bridge_mean += prob
                require(single == direct <= 1, 'bridge resistance fraction')
            else:
                disjoint[tuple(sorted((s, t)))] += prob
                interface = sum(1 << e for e in bits(optional & ~omega, self.m)
                                if ((s >> self.edges[e][0] & 1 and t >> self.edges[e][1] & 1)
                                    or (s >> self.edges[e][1] & 1 and t >> self.edges[e][0] & 1)))
                for cut in subsets(interface):
                    if not cut:
                        continue
                    v, resistance = self.voltage(forced, support | cut, x, z)
                    gap = max(Q(0), min(v[i] for i in bits(t, self.n))-max(v[i] for i in bits(s, self.n)))
                    odds = Q(1)
                    for e in bits(cut, self.m):
                        p = probabilities[e]
                        odds *= p/(1-p)
                    inserted[cut.bit_count()] += prob*odds*gap
                    if cut.bit_count() == 1:
                        e = bits(cut, self.m)[0]
                        i, j = self.edges[e]
                        if not (s >> i & 1):
                            i, j = j, i
                        core = self.components(forced)
                        access_s = Q(0) if core[x] == core[i] else self.voltage(forced, support, x, i)[1]
                        access_t = Q(0) if core[j] == core[z] else self.voltage(forced, support, j, z)[1]
                        require(access_s == resistance*v[i] and access_t == resistance*(1-v[j]), 'independent access solves')
                        require(access_s >= 0 and access_t >= 0, 'nonnegative access resistances')
                        require(resistance == access_s+self.resistance[e]+access_t, 'series access identity')
                        require(gap == self.resistance[e]/resistance, 'insertion resistance weight')
                    COUNTS['disconnected_cut_insertions'] += 1
        require(sum(connected) == connection == sum(inserted), 'complete positive contact expansion')
        require(connected == inserted, 'each cut order agrees')
        require(sum(disjoint.values())+connection == 1, 'support mass')
        COUNTS['complete_reliability_identities'] += 1
        return connection, tuple(inserted), bridge_mean, tuple(disjoint.items())


def spin_domain(n, edges, weights, domain):
    sites = bits(domain, n)
    total = v = fourth = Q(0)
    for signs in itertools.product((-1, 1), repeat=len(sites)):
        x = dict(zip(sites, signs))
        mass = Q(1)
        for i, j, t in edges:
            if i in x and j in x:
                mass *= 1+t*x[i]*x[j]
        m = sum(weights[i]*x[i] for i in sites)
        total += mass
        v += mass*m*m
        fourth += mass*m**4
    z2 = (total/(2**len(sites)))**2
    for i, j, t in edges:
        if domain >> i & 1 and domain >> j & 1:
            z2 /= 1-t*t
    return v/total, fourth/total, z2


def physical_case(name, n, edges, weights):
    net = Network(n, [(i, j) for i, j, _ in edges])
    full = (1 << n)-1
    variance, fourth, z2 = spin_domain(n, edges, weights, full)
    delta = (3*variance**2-fourth)/(2*variance**2)
    states = []
    for parity in range(1 << len(edges)):
        boundary, mass = 0, Q(1)
        for e in bits(parity, len(edges)):
            i, j, t = edges[e]
            boundary ^= (1 << i) | (1 << j)
            mass *= t
        if not mass:
            continue
        if boundary == 0:
            states.extend((parity, i, mass*w*w) for i, w in enumerate(weights) if w)
        elif boundary.bit_count() == 2:
            i, j = bits(boundary, n)
            if weights[i]*weights[j]:
                states.append((parity, i, 2*mass*weights[i]*weights[j]))
    norm = sum(row[2] for row in states)
    base = defaultdict(Q)
    core = Q(0)
    for p1, x, m1 in states:
        for p2, z, m2 in states:
            force = p1 | p2
            comps = net.components(force)
            mass = m1*m2/norm**2
            if comps[x] == comps[z]:
                core += mass
            else:
                a, b = sorted((min(bits(comps[x], n)), min(bits(comps[z], n))))
                base[(force, a, b)] += mass
            COUNTS['source_parity_pairs'] += 1
    coeffs = [Q(0)]*(len(edges)+1)
    disjoint = defaultdict(Q)
    total = core
    bridge = Q(0)
    probabilities = tuple(t*t for _, _, t in edges)
    for (force, x, z), mass in base.items():
        conn, terms, bridges, dis = net.response(force, x, z, probabilities)
        total += mass*conn
        bridge += mass*bridges
        for k, term in enumerate(terms):
            coeffs[k] += mass*term
        for pair, prob in dis:
            disjoint[pair] += mass*prob
    require(total == delta == core+sum(coeffs), 'physical fourth-defect identity')
    zsq, vsub, intrinsic = {}, {}, {}
    for domain in sorted(range(1 << n), key=int.bit_count):
        vsub[domain], _, zsq[domain] = spin_domain(n, edges, weights, domain)
        intrinsic[domain] = vsub[domain]*zsq[domain]-sum(
            intrinsic[s]*zsq[domain ^ s] for s in subsets(domain) if s != domain and s)
        require(intrinsic[domain] >= 0, 'positive intrinsic source weight')
    expected = {}
    for s in range(1, 1 << n):
        for t in range(s+1, 1 << n):
            if not (s & t):
                mass = 2*intrinsic[s]*intrinsic[t]*zsq[full ^ (s | t)]/(variance**2*z2)
                if mass:
                    expected[s, t] = mass
    require(dict(disjoint) == expected, 'entire disjoint law equals sequential packing')
    for k in range(1, len(edges)+1):
        c = sum(coeffs[:k+1])/(1-delta) if delta < 1 else Q(0)
        require((core+c)/(1+c) <= delta, 'conditional truncated lower bound')
    COUNTS['physical_models'] += 1
    COUNTS['packing_atoms'] += len(expected)
    return {'model': name, 'delta': str(delta), 'parity_core_meeting': str(core),
            'contact_masses_by_order': [str(v) for v in coeffs[1:]],
            'raw_bridge_mean': str(bridge), 'singleton_lower_bound': str(core+coeffs[1]) if len(coeffs)>1 else str(core)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--write-results', type=Path)
    args = parser.parse_args()
    cases = [
        ('isolated', 1, [], [1]),
        ('edge', 2, [(0, 1, Q(1, 2))], [1, 1]),
        ('path_hidden', 3, [(0, 1, Q(1, 2)), (1, 2, Q(1, 3))], [1, 0, 2]),
        ('star', 4, [(0, i, Q(1, 2)) for i in range(1, 4)], [1, 2, 1, 1]),
        ('triangle', 3, [(0, 1, Q(1, 3)), (1, 2, Q(1, 2)), (0, 2, Q(1, 4))], [1, 2, 1]),
        ('square', 4, [(0, 1, Q(1, 3)), (1, 2, Q(1, 3)), (2, 3, Q(1, 3)), (3, 0, Q(1, 3))], [1, 1, 1, 1]),
        ('square_leaf', 5, [(0, 1, Q(1, 3)), (1, 2, Q(1, 3)), (2, 3, Q(1, 3)), (3, 0, Q(1, 3)), (0, 4, Q(1, 2))], [1, 0, 2, 1, 1]),
        ('shared_squares', 6, [(0, 1, Q(1, 3)), (1, 2, Q(1, 3)), (2, 3, Q(1, 3)), (3, 0, Q(1, 3)), (1, 4, Q(1, 3)), (4, 5, Q(1, 3)), (5, 2, Q(1, 3))], [1, 1, 0, 1, 2, 1]),
        ('disconnected_zero', 4, [(0, 1, Q(1, 2)), (1, 2, Q(0)), (2, 3, Q(1, 3))], [1, 2, 1, 0]),
    ]
    examples = [physical_case(*case) for case in cases]
    square = Network(4, [(0, 1), (1, 2), (2, 3), (3, 0)])
    for p in (Q(1, 16), Q(1, 4), Q(1, 2)):
        conn, terms, _, _ = square.response(0, 0, 2, (p,)*4)
        require(conn == 2*p*p-p**4, 'square reliability')
        require(terms[1] == 2*p*p-2*p**4 and terms[2] == p**4, 'positive cyclic correction')
    for resistance in ((Q(1), Q(2), Q(3)), (Q(3), Q(1), Q(1, 2))):
        path = Network(4, [(0, 1), (1, 2), (2, 3)], resistance)
        for scale in (Q(1, 4), Q(1, 2), Q(1)):
            p = tuple(scale*Q(1, (i+2)**2) for i in range(3))
            conn, terms, _, _ = path.response(0, 0, 3, p)
            require(conn == terms[1] and sum(terms[2:]) == 0, 'forest equality with unequal resistances')
    for force in (1, 3, 5):
        square.response(force, 0, 3, (Q(1, 5), Q(1, 4), Q(1, 3), Q(1, 2)))
    cube_edges = [(i, i ^ (1 << k)) for i in range(8) for k in range(3) if not (i >> k & 1)]
    cube = Network(8, cube_edges)
    cube_conn, cube_terms, _, _ = cube.response(0, 0, 7, (Q(1, 9),)*12)
    require(sum(cube_terms[2:]) > 0, 'genuine cubic multiedge correction')
    weighted_examples = []
    tail_edges = [(0, 1), (1, 2), (2, 0), (2, 3)]
    tail_connection = None
    for tail_r in (Q(1, 2), Q(1), Q(4)):
        tail = Network(4, tail_edges, [Q(1), Q(1), Q(1), tail_r])
        conn, terms, _, _ = tail.response(0, 0, 3, (Q(1, 4),)*4)
        if tail_connection is not None:
            require(conn == tail_connection, 'full expansion independent of electrical metric')
        tail_connection = conn
        weighted_examples.append({'tail_resistance': str(tail_r), 'connection': str(conn), 'single_contact': str(terms[1]), 'higher_contacts': str(sum(terms[2:]))})
    require(len({x['single_contact'] for x in weighted_examples}) > 1, 'truncated bound can depend on metric')
    guard = []
    for length in (1, 2, 4, 8, 16, 32):
        p = Q(1, 4)
        mass = length*(1-p)*p**(length-1)*(p/(1-p))/length
        require(mass == p**length, 'arbitrarily long path normalization')
        guard.append({'length': length, 'raw_conditional_bridge_count': length,
                      'electrically_normalized_connection_mass': str(mass)})
    result = {'baseline': BASELINE, 'all_checks_passed': True,
              'arithmetic': 'Exact Fraction harmonic Dirichlet solves, Bernoulli change of measure, source-parity sums, and independent induced-spin partition recursion.',
              'counts': dict(sorted(COUNTS.items())), 'examples': examples, 'path_guard': guard,
              'cubic_bernoulli_check': {'p': '1/9', 'connection': str(cube_conn), 'contact_masses_by_order': [str(x) for x in cube_terms[1:]]},
              'metric_comparisons': weighted_examples,
              'scope': 'Finite positive cut expansion and lower bounds, not a critical lower bound or a conformal-limit proof.',
              'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    text = json.dumps(result, indent=2, sort_keys=True)+'\n'
    if args.write_results:
        args.write_results.parent.mkdir(parents=True, exist_ok=True)
        args.write_results.write_text(text)
    print(text, end='')


if __name__ == '__main__':
    main()
