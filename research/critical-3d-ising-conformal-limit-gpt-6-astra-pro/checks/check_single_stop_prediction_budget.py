#!/usr/bin/env python3
"""Exact small-graph diagnostics for the P21 single-stop budget.

Independent raw five-class current sums retain positive even occupations.
Residual predictions and cone optimizers come from direct rational spin sums.
This checks the new stopping/completion interfaces, not the all-graph proof.
"""
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
import ast
import importlib.util
from itertools import combinations, product
import json
from pathlib import Path
import sys


OWN = Path(__file__).resolve().parent / 'ising-model/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro'
if Path(__file__).parent.name == 'checks':
    OWN = Path(__file__).resolve().parents[1]
BASE = OWN / 'checks/check_ns_residual_covariance_budget.py'
spec = importlib.util.spec_from_file_location('p21_inherited_ns_oracle', BASE)
ns = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = ns
# The inherited diagnostic has an unguarded fixture runner. Load only its
# imports and function definitions before that explicitly named runner.
parsed = ast.parse(BASE.read_text(), filename=str(BASE))
cut = next(i for i, node in enumerate(parsed.body)
           if isinstance(node, ast.Assign)
           and any(isinstance(t, ast.Name) and t.id == 'fixtures' for t in node.targets))
parsed.body = parsed.body[:cut]
exec(compile(parsed, str(BASE), 'exec'), ns.__dict__)
o = ns.oracle


def digest(path):
    b = path.read_bytes()
    return dict(bytes=len(b), LF=b.count(b'\n'), sha256=sha256(b).hexdigest())


def check_fixture(fixture):
    audit = o.Audit()
    g = o.Model(fixture, audit)
    n, full, w = g.n, g.full, g.w
    r = F(fixture.edges[0][2])
    assert all(F(e[2]) == r for e in fixture.edges)
    cosh = (r + 1/r)/2
    t = (r - 1/r)/(r + 1/r)
    pad = t*t
    V = g.moments(full, w)['V']
    delta = g.moments(full, w)['D']/(2*V*V)
    WG = g.states[full]['W']
    edges = tuple(fixture.edges)

    @lru_cache(None)
    def residual(queried):
        ef = tuple(e for j, e in enumerate(edges) if not queried & (1 << j))
        return o.Model(o.Fixture(fixture.name + '-H', n, ef, w, w), o.Audit())

    def vertices_of(edge_mask):
        ans = 0
        for j, (u, v, _) in enumerate(edges):
            if edge_mask & (1 << j):
                ans |= (1 << u) | (1 << v)
        return ans

    def active_mask(queried):
        return vertices_of(((1 << len(edges))-1) ^ queried)

    def clear_in_g(support, seed):
        seen = seed
        for z in o.bits(seed):
            seen |= g.component(full, support, z)
        return seen

    @lru_cache(None)
    def prediction(queried, observed):
        h = residual(queried)
        by = defaultdict(lambda: [F(0), F(0)])
        for spins, prob in h.states[full]['spins']:
            key = tuple(spins[z] for z in o.bits(observed))
            by[key][0] += prob
            by[key][1] += prob * o.dot(w, spins)
        return sum((m*m/p for p, m in by.values()), F(0))

    @lru_cache(None)
    def hit(queried, observed):
        h = residual(queried)
        state = h.states[full]
        retained = F(0)
        for support, raw in state['pair_sums'][0, 0].items():
            cleared = observed
            for z in o.bits(observed):
                cleared |= h.component(full, support, z)
            retained += raw/state['W'] * h.moments(full ^ cleared, w)['V']
        return h.moments(full, w)['V'] - retained

    @lru_cache(None)
    def cone_energy(queried, pool):
        h = residual(queried)
        G = h.states[full]['G']
        potential = h.moments(full, w)['F']
        vertices = o.bits(pool)
        feasible = []
        for k in range(len(vertices)+1):
            for active in combinations(vertices, k):
                a = [F(0)] * n
                if active:
                    sub = tuple(tuple(G[i][j] for j in active) for i in active)
                    sol = o.mv(o.inverse(sub), tuple(potential[i] for i in active))
                    if any(x < 0 for x in sol):
                        continue
                    for i, x in zip(active, sol):
                        a[i] = x
                Ga = o.mv(G, a)
                if any(Ga[i] < potential[i] for i in vertices if i not in active):
                    continue
                assert all(a[i] == 0 or Ga[i] == potential[i] for i in vertices)
                energy = o.dot(a, Ga)
                assert energy == o.dot(a, potential)
                feasible.append((tuple(a), energy))
        assert feasible and all(x == feasible[0] for x in feasible)
        assert 0 <= feasible[0][1] <= h.moments(full, w)['V']
        return feasible[0][1]

    records = defaultdict(F)
    padded = defaultdict(F)
    conditional_remaining = defaultdict(F)
    physical_loss = F(0)
    raw_count = repeated_count = double_even_count = 0
    all_current_records = ns.fine_current_records(g)
    for a, b in product(range(n), repeat=2):
        source = w[a]*w[b]
        if not source:
            continue
        bdy = (1 << a) ^ (1 << b)
        for support, p1, p2, mass in all_current_records.get((bdy, 0), ()):
            probability = source*mass/(V*WG)
            queried = ns.ns_queries(g, bdy, 0, p1, p2)
            key = (a, b, queried, p1 & queried, p2 & queried)
            marked = g.component(full, support, a)
            core = g.component(full, queried & (p1 | p2), a)
            T = g.component(full, queried & support, a)
            assert core & (1 << b) and T & (1 << b)
            assert core & ~T == 0 and T & ~marked == 0
            assert vertices_of(queried & (p1 | p2)) & ~core == 0
            for e, (u, v, _) in enumerate(edges):
                if queried & (1 << e):
                    assert core & ((1 << u) | (1 << v))
                    assert marked & ((1 << u) | (1 << v))
            assert clear_in_g(support & ~queried, T) == marked
            rem = full ^ marked
            Vrem = g.moments(rem, w)['V']
            assert residual(queried).moments(rem, w)['V'] == Vrem
            zeros = queried & ~(p1 | p2)
            opened_zeros = zeros & support
            records[key] += probability
            padded[key, opened_zeros] += probability
            conditional_remaining[key, opened_zeros] += probability * Vrem
            physical_loss += probability * (1 - Vrem/V)
            raw_count += 1
            repeated_count += a == b
            double_even_count += opened_zeros.bit_count()
    assert sum(records.values(), F(0)) == 1
    assert physical_loss == delta

    first_loss = full_pred = slack = active_capture = F(0)
    padded_records = isolated_observer_records = empty_traces = 0
    for key, prob in records.items():
        a, b, queried, p1q, p2q = key
        h = residual(queried)
        VH = h.moments(full, w)['V']
        parity_weight = t**(p1q.bit_count()+p2q.bit_count())
        theoretical = w[a]*w[b]/V * parity_weight * h.states[full]['W']/WG * cosh**(2*queried.bit_count())
        assert prob == theoretical
        core = g.component(full, p1q | p2q, a)
        active = active_mask(queried)
        pool = (core | vertices_of(queried)) & active
        q = cone_energy(queried, pool)/V
        assert 0 <= q <= VH/V <= 1
        first_loss += prob*(1-VH/V)
        active_capture += prob*q
        zeros = queried & ~(p1q | p2q)
        zero_indices = o.bits(zeros)
        conditional_pred = conditional_cone = F(0)
        for choices in product((0, 1), repeat=len(zero_indices)):
            opened = sum((c << e for e, c in zip(zero_indices, choices)), 0)
            pad_prob = pad**sum(choices) * (1-pad)**(len(choices)-sum(choices))
            assert padded[key, opened] == prob*pad_prob
            T = g.component(full, p1q | p2q | opened, a)
            actual_active = T & active
            P = prediction(queried, T)
            HH = hit(queried, T)
            assert 0 <= P <= HH <= VH
            assert conditional_remaining[key, opened]/(prob*pad_prob) == VH-HH
            isolated_part = sum((w[z]*w[z] for z in o.bits(T & ~active)), F(0))
            assert P == prediction(queried, actual_active) + isolated_part
            assert HH == hit(queried, actual_active) + isolated_part
            ce = cone_energy(queried, actual_active)
            assert 0 <= ce <= prediction(queried, actual_active)
            conditional_pred += pad_prob*P
            conditional_cone += pad_prob*ce
            full_pred += prob*pad_prob*P/V
            slack += prob*pad_prob*(HH-P)/V
            padded_records += 1
            isolated_observer_records += isolated_part > 0
        assert conditional_pred >= conditional_cone >= pad*q*V
        empty_traces += queried == 0

    assert delta == first_loss + full_pred + slack
    assert delta >= first_loss + pad*active_capture
    return dict(name=fixture.name, n=n, edges=edges, w=w, coupling_exp=r,
                pad=pad, V=V, delta=delta, mean_first_loss=first_loss,
                mean_full_prediction_over_original_V=full_pred,
                mean_HP_slack_over_original_V=slack,
                mean_active_cone_capture=active_capture,
                cone_budget_margin=delta-first_loss-pad*active_capture,
                raw_single_pair_current_records=raw_count,
                repeated_source_raw_records=repeated_count,
                occupied_queried_double_even_incidences=double_even_count,
                parity_records=len(records), padded_records=padded_records,
                empty_query_parity_records=empty_traces,
                nonzero_isolated_observer_contribution_records=isolated_observer_records,
                exact_completion_identity=True, exact_original_stopping_density=True,
                exact_conditional_padding_law=True, exact_three_part_budget=True,
                exact_isolated_observer_split=True, cone_padding_bound=True,
                inherited_model_normalizer_checks=dict(audit.counts))


def main():
    fixtures = [
        o.Fixture('square_nonuniform_source', 4,
                  ((0, 1, F(2)), (1, 2, F(2)), (2, 3, F(2)), (0, 3, F(2))),
                  (F(1), F(2), F(0), F(1)), (F(1),)*4),
        o.Fixture('three_leaf_star', 4,
                  ((0, 1, F(2)), (1, 2, F(2)), (1, 3, F(2))),
                  (F(1), F(2), F(1), F(3)), (F(1),)*4),
    ]
    result = dict(unit='Ising 3.3.1', batch='P21',
                  scope='Two finite uniform-coupling fixtures, not beta_c and not an asymptotic proof. All arithmetic exact rational; raw currents independently sum all integer multiplicities via five edge classes.',
                  primary_code_input={'path': 'checks/check_ns_residual_covariance_budget.py', **digest(BASE)},
                  raw_oracle_input={'path': 'checks/check_vacuum_clearing_resolvent.py', **digest(ns.ORACLE)},
                  fixtures=[check_fixture(f) for f in fixtures],
                  result='PASS')
    outfile = Path(__file__).with_name('single-stop-prediction-budget-exact.json')
    outfile.write_text(json.dumps(o.encode(result), ensure_ascii=False, indent=2)+'\n')
    print(json.dumps(dict(result='PASS', output=str(outfile),
                         fixtures=[dict(name=f['name'], parity_records=f['parity_records'],
                                        raw_records=f['raw_single_pair_current_records'])
                                   for f in result['fixtures']]), ensure_ascii=False))


if __name__ == '__main__':
    main()
