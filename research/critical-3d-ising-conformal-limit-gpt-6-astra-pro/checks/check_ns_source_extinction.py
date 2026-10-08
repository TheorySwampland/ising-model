#!/usr/bin/env python3
"""Exact finite diagnostics for P22 source-response extinction.

Direct spin sums independently supply moments. Rational parity enumeration
supplies original NS trajectories, zero branches and remaining-graph bridges.
This finite diagnostic does not prove the all-graph or critical-limit theorem.
"""
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
import json
from pathlib import Path
import sys


def bits(mask):
    return tuple(i for i in range(mask.bit_length()) if mask & (1 << i))


def run_fixture(name, n, edges, t, weights):
    edges = tuple(sorted(edges))
    t = Q(t)
    weights = tuple(map(Q, weights))
    full = (1 << len(edges)) - 1
    edge_boundary = tuple((1 << a) ^ (1 << b) for a, b in edges)
    counter = defaultdict(int)

    @lru_cache(None)
    def parity_table(h):
        table = defaultdict(list)
        sub = h
        while True:
            source = 0
            for e in bits(sub):
                source ^= edge_boundary[e]
            table[source].append((sub, t ** sub.bit_count()))
            if sub == 0:
                break
            sub = (sub - 1) & h
        return dict(table)

    @lru_cache(None)
    def z(h, source):
        return sum((p for _, p in parity_table(h).get(source, ())), Q(0))

    @lru_cache(None)
    def numerator(h, source):
        return sum((weights[x]*weights[y]*z(h, source ^ (1 << x) ^ (1 << y))
                    for x, y in product(range(n), repeat=2)), Q(0))

    @lru_cache(None)
    def response(h, source):
        assert z(h, source) > 0
        return numerator(h, source) / z(h, source)

    @lru_cache(None)
    def variance(h):
        return response(h, 0)

    @lru_cache(None)
    def component(h, root):
        seen = 1 << root
        while True:
            old = seen
            for e in bits(h):
                a, b = edges[e]
                if seen & ((1 << a) | (1 << b)):
                    seen |= (1 << a) | (1 << b)
            if seen == old:
                return seen

    def inside_edges(h, vertices):
        return sum(1 << e for e in bits(h)
                   if edge_boundary[e] & vertices == edge_boundary[e])

    @lru_cache(None)
    def potential(h, source, vertices, root):
        return sum((weights[x]*z(h, source ^ (1 << x) ^ (1 << root))
                    for x in bits(vertices)), Q(0)) / z(h, source)

    @lru_cache(None)
    def step(h, source, e):
        assert z(h, source) > 0 and h & (1 << e)
        hp = h ^ (1 << e)
        drift = Q(0)
        future = Q(0)
        probabilities = []
        for r in (0, 1):
            sp = source ^ (edge_boundary[e] if r else 0)
            branch = t**r * z(hp, sp) / z(h, source)
            probabilities.append(branch)
            if branch:
                future += branch * response(hp, sp)
            else:
                drift += t**r * numerator(hp, sp) / z(h, source)
                counter['zero_original_branches'] += 1
                counter['positive_extinct_branches'] += numerator(hp, sp) > 0
        assert sum(probabilities, Q(0)) == 1
        assert response(h, source) - future == drift >= 0
        counter['one_colour_prefix_edges'] += 1
        return drift

    # Exact independent spin oracle: the common exp(J*|E|) cancels, so
    # each disagreeing edge carries rational (1-t)/(1+t).
    @lru_cache(None)
    def spin_moments(h):
        zspin = second = fourth = Q(0)
        for spins in product((-1, 1), repeat=n):
            disagreements = sum(spins[a] != spins[b]
                                for e, (a, b) in enumerate(edges) if h & (1 << e))
            p = ((1-t)/(1+t)) ** disagreements
            m = sum(w*s for w, s in zip(weights, spins))
            zspin += p
            second += p*m*m
            fourth += p*m**4
        return second/zspin, fourth/zspin

    V, fourth = spin_moments(full)
    assert V == variance(full)
    delta = (3*V*V-fourth)/(2*V*V)
    totals = defaultdict(Q)
    records = set()
    seen_prefix = set()
    seen_bridge = set()
    for a, b in product(range(n), repeat=2):
        initial = (1 << a) ^ (1 << b)
        if not z(full, initial):
            counter['zero_initial_pairs'] += 1
            continue
        for (parity1, raw1), (parity2, raw2) in product(
                parity_table(full)[initial], parity_table(full)[0]):
            prob = weights[a]*weights[b]*raw1*raw2/(V*z(full, 0)**2)
            h, s1, s2 = full, initial, 0
            acc1 = acc2 = nonbridge_loss = bridge_excess = unmatched = Q(0)
            prefix = []
            while s1 or s2:
                vertex = min(bits(s1 | s2))
                e = next(e for e in bits(h) if edge_boundary[e] & (1 << vertex))
                hp = h ^ (1 << e)
                d1, d2 = step(h, s1, e), step(h, s2, e)
                ordinary = variance(h) - variance(hp)
                assert ordinary >= 0
                key = (h, s1, s2, e)
                seen_prefix.add(key)
                u, v = edges[e]
                U = component(hp, u)
                bridge = not bool(U & (1 << v))
                if bridge:
                    W = component(hp, v)
                    hU, hW = inside_edges(hp, U), inside_edges(hp, W)
                    anchor = []
                    for s, d in ((s1, d1), (s2, d2)):
                        r = (s & U).bit_count() % 2
                        assert r == (s & W).bit_count() % 2
                        BU = (s & U) ^ ((1 << u) if r else 0)
                        BW = (s & W) ^ ((1 << v) if r else 0)
                        exact = 2*t**(1-2*r)*potential(hU, BU, U, u)*potential(hW, BW, W, v)
                        assert d == exact
                        assert d >= t**(-2*r)*ordinary
                        anchor.append((BU, BW))
                    ordinary_exact = 2*t*potential(hU, 0, U, u)*potential(hW, 0, W, v)
                    assert ordinary == ordinary_exact
                    bridge_excess += d2-ordinary
                    if anchor[0] == anchor[1]:
                        assert d1 <= t**-2*d2
                    else:
                        unmatched += d1
                    seen_bridge.add(key)
                else:
                    assert d1 == d2 == 0
                    nonbridge_loss += ordinary
                acc1 += d1
                acc2 += d2
                r1, r2 = (parity1 >> e) & 1, (parity2 >> e) & 1
                s1 ^= edge_boundary[e] if r1 else 0
                s2 ^= edge_boundary[e] if r2 else 0
                h = hp
                prefix.append((e, r1, r2))
            assert response(h, s1) == response(h, s2) == variance(h)
            assert spin_moments(h)[0] == variance(h)
            records.add((a, b, tuple(prefix)))
            totals['mass'] += prob
            totals['first'] += prob*acc1/V
            totals['second'] += prob*acc2/V
            totals['ell'] += prob*(1-variance(h)/V)
            totals['nonbridge_loss'] += prob*nonbridge_loss/V
            totals['bridge_excess'] += prob*bridge_excess/V
            totals['unmatched'] += prob*unmatched/V
            counter['parity_trajectories'] += 1

    comps = sorted({component(full, x) for x in range(n)})
    component_variance = []
    for C in comps:
        component_variance.append(sum((weights[x]*weights[y]*z(full, (1 << x) ^ (1 << y))/z(full, 0)
                                       for x, y in product(bits(C), repeat=2)), Q(0)))
    missing = 2*(V*V-sum(c*c for c in component_variance))/(V*V)
    assert totals['mass'] == 1
    assert totals['first'] == 2-2*delta+totals['ell']-missing
    assert totals['second'] == totals['ell']
    assert 0 <= totals['ell'] <= delta
    assert totals['nonbridge_loss'] == totals['bridge_excess']
    assert totals['unmatched'] >= 2-(1+t**-2)*delta-missing
    if len(comps) > 1:
        assert missing > 0
        assert totals['first'] != 2-2*delta+totals['ell']
    counter['distinct_original_stopped_records'] = len(records)
    counter['distinct_live_prefix_states'] = len(seen_prefix)
    counter['distinct_bridge_prefix_states'] = len(seen_bridge)
    return dict(name=name, vertices=n, edges=edges, t=str(t), weights=list(map(str, weights)),
                components=len(comps), variance=str(V), delta=str(delta),
                missing_initial_mass_over_V=str(missing),
                totals={k:str(v) for k, v in totals.items()}, counts=dict(counter))


def main():
    fixtures = [
        ('square_with_two_edge_tail', 6,
         [(0, 1), (1, 2), (2, 3), (0, 3), (3, 4), (4, 5)], '1/2', [1, 2, 1, 3, 2, 1]),
        ('square_with_diagonal', 4,
         [(0, 1), (1, 2), (2, 3), (0, 3), (0, 2)], '3/5', [1, 2, 3, 1]),
        ('two_disconnected_edges', 4,
         [(0, 1), (2, 3)], '1/2', [1, 2, 1, 3]),
    ]
    result = dict(status='passed', scope='exact finite diagnostics; no critical or all-size proof',
                  spin_oracle='independent exact rational spin sums',
                  current_scope='odd parity sufficient for unpadded source-extinction identity',
                  padding_scope='not a new test of full integer-current completion or SP padding',
                  fixtures=[run_fixture(*args) for args in fixtures])
    result['counts'] = dict(sum_counts={k:sum(f['counts'].get(k, 0) for f in result['fixtures'])
                                       for k in sorted({k for f in result['fixtures'] for k in f['counts']})})
    destination = Path(sys.argv[1]) if len(sys.argv) > 1 else Path('p22-source-extinction-result.json')
    destination.write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n')
    print(json.dumps(dict(status=result['status'], destination=str(destination.resolve()), **result['counts'])))


if __name__ == '__main__':
    main()
