#!/usr/bin/env python3
"""Tiny exact diagnostics of the marked-union identity in RC2.

The inherited oracle sums all integer multiplicities through exact rational
five-class weights on each edge. This script independently enumerates the
original two-source endpoint/support law and checks induced-graph spin losses;
it does not define that law through RC2, a cumulant, or activity exchange.
Finite diagnostics are not the all-graph proof. The JSON result is written
beside this checker.
"""
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
import importlib.util
from itertools import product
import json
from pathlib import Path
import sys

ORACLE = Path(__file__).with_name('check_vacuum_clearing_resolvent.py')
spec = importlib.util.spec_from_file_location('ns_budget_raw_oracle', ORACLE)
oracle = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = oracle
spec.loader.exec_module(oracle)


def fine_current_records(model):
    """Retain each color's edge parity, needed for the actual NS algorithm."""
    by_boundary = defaultdict(list)
    edge_classes = []
    for _, _, r in model.spec.edges:
        r = F(r)
        c, s = (r + 1 / r) / 2, (r - 1 / r) / 2
        edge_classes.append(((0, 0, 0, F(1)), (1, 0, 0, c * c - 1),
                             (1, 1, 0, s * c), (1, 0, 1, s * c),
                             (1, 1, 1, s * s)))
    for row in product(*edge_classes):
        support = p1 = p2 = boundary1 = boundary2 = 0
        mass = F(1)
        for e, ((u, v, _), (positive, odd1, odd2, weight)) in enumerate(
                zip(model.spec.edges, row)):
            mass *= weight
            edge_boundary = (1 << u) | (1 << v)
            if positive:
                support |= 1 << e
            if odd1:
                p1 |= 1 << e
                boundary1 ^= edge_boundary
            if odd2:
                p2 |= 1 << e
                boundary2 ^= edge_boundary
        if mass:
            by_boundary[boundary1, boundary2].append((support, p1, p2, mass))
    return by_boundary


def ns_queries(model, boundary1, boundary2, parity1, parity2):
    """NS4: first residual charged vertex, then first unqueried incident edge."""
    q1, q2, queried = boundary1, boundary2, 0
    while q1 | q2:
        vertex = min(oracle.bits(q1 | q2))
        e = next(e for e, (u, v, _) in enumerate(model.spec.edges)
                 if vertex in (u, v) and not queried & (1 << e))
        queried |= 1 << e
        u, v, _ = model.spec.edges[e]
        edge_boundary = (1 << u) | (1 << v)
        if parity1 & (1 << e):
            q1 ^= edge_boundary
        if parity2 & (1 << e):
            q2 ^= edge_boundary
    return queried


def actual_ns_check(model, V, W, physical_loss):
    records = fine_current_records(model)
    n = model.n

    @lru_cache(None)
    def residual_variance(queried):
        partition = second = F(0)
        for spins in product((-1, 1), repeat=n):
            mass = F(1)
            for e, (u, v, r) in enumerate(model.spec.edges):
                if not queried & (1 << e):
                    mass *= r if spins[u] == spins[v] else 1 / r
            value = oracle.dot(model.w, spins)
            partition += mass
            second += mass * value * value
        return second / partition

    total = loss = F(0)
    checked = empty_queries = queried_double_zeros = 0
    for a, b, c, d in product(range(n), repeat=4):
        weight = model.w[a] * model.w[b] * model.w[c] * model.w[d]
        if not weight:
            continue
        b1, b2 = (1 << a) ^ (1 << b), (1 << c) ^ (1 << d)
        for support, p1, p2, mass in records.get((b1, b2), ()):
            probability = weight * mass / (V * V * W)
            queried = ns_queries(model, b1, b2, p1, p2)
            Kphys = (model.component(model.full, support, a)
                     | model.component(model.full, support, c))
            for e, (u, v, _) in enumerate(model.spec.edges):
                if queried & (1 << e):
                    assert Kphys & ((1 << u) | (1 << v))
            remainder = model.full ^ Kphys
            Vphysical = model.moments(remainder, model.w)['V']
            Vns = residual_variance(queried)
            assert Vphysical <= Vns <= V
            total += probability
            loss += probability * (1 - Vns / V)
            checked += 1
            empty_queries += not queried
            queried_double_zeros += (queried & ~(p1 | p2)).bit_count()
    assert total == 1
    assert loss <= physical_loss
    return {'fine_parity_support_records': checked,
            'empty_query_records': empty_queries,
            'queried_double_zero_incidences': queried_double_zeros,
            'mean_actual_NS_loss': str(loss),
            'all_pathwise_incidence_and_variance_bounds_exact': True}


def fixture_check(fixture):
    audit = oracle.Audit()
    model = oracle.Model(fixture, audit)
    full = model.full
    state = model.states[full]
    moments = model.moments(full, model.w)
    V, D, W = moments['V'], moments['D'], state['W']
    delta = D / (2 * V * V)
    aug = model.source_kernel(full)
    ell = {rem: 1 - model.moments(rem, model.w)['V'] / V for rem in aug}
    mean_ell = sum((p * ell[rem] for rem, p in aug.items()), F(0))
    s2 = sum((p * ell[rem] ** 2 for rem, p in aug.items()), F(0))
    e1 = sum((p * model.moments(rem, model.w)['D'] / (2 * V * V)
              for rem, p in aug.items()), F(0))

    physical = defaultdict(F)
    meeting_probability = physical_loss = nonmeeting_loss = meeting_retained = F(0)
    nonmeeting_pairs = defaultdict(F)
    records = 0
    for a, b, c, d in product(range(model.n), repeat=4):
        source_weight = model.w[a] * model.w[b] * model.w[c] * model.w[d]
        if not source_weight:
            continue
        boundaries = ((1 << a) ^ (1 << b), (1 << c) ^ (1 << d))
        for support, raw_mass in state['pair_sums'].get(boundaries, {}).items():
            p = source_weight * raw_mass / (V * V * W)
            if not p:
                continue
            records += 1
            K = model.component(full, support, a)
            L = model.component(full, support, c)
            assert K & (1 << b) and L & (1 << d)
            rem = full ^ (K | L)
            retained = model.moments(rem, model.w)['V'] / V
            physical[rem] += p
            physical_loss += p * (1 - retained)
            if K & L:
                assert K == L
                meeting_probability += p
                meeting_retained += p * retained
            else:
                nonmeeting_pairs[K, L] += p
                nonmeeting_loss += p * (1 - retained)

    packing = defaultdict(F)
    for rem, p in aug.items():
        retained = model.moments(rem, model.w)['V'] / V
        if not retained:
            continue
        for second_rem, conditional_p in model.source_kernel(rem).items():
            K, L = full ^ rem, rem ^ second_rem
            assert K and L and not K & L
            packing[K, L] += p * retained * conditional_p

    checks = {
        'original_pair_pair_mass': (sum(physical.values(), F(0)), F(1)),
        'physical_meeting_switching': (meeting_probability, delta),
        'augmented_one_loss': (mean_ell, delta),
        'nonmeeting_packing_mass': (sum(packing.values(), F(0)), 1 - delta),
        'nonmeeting_loss_RC8': (nonmeeting_loss, delta - s2 + e1),
        'meeting_retained_RC10': (meeting_retained, e1),
        'physical_union_loss_RC2': (physical_loss, 2 * delta - s2),
        'retained_square_RC3': (
            sum((p * model.moments(rem, model.w)['V'] / V
                 for rem, p in physical.items()), F(0)),
            sum((p * (1 - ell[rem]) ** 2 for rem, p in aug.items()), F(0))),
    }
    assert dict(nonmeeting_pairs) == dict(packing)
    for name, (actual, expected) in checks.items():
        assert actual == expected, (fixture.name, name, actual, expected)
    assert delta ** 2 <= s2 <= delta
    assert physical_loss <= 2 * delta - delta ** 2
    return {
        'fixture': fixture.name,
        'vertices': model.n,
        'edges': len(fixture.edges),
        'physical_marked_support_records': records,
        'V': str(V), 'delta': str(delta), 's2': str(s2),
        'physical_union_loss': str(physical_loss),
        'meeting_retained': str(meeting_retained),
        'nonmeeting_loss': str(nonmeeting_loss),
        'identities_checked': list(checks),
        'nonmeeting_full_component_law_checked': True,
        'actual_NS_classification': actual_ns_check(model, V, W, physical_loss),
        'all_exact': True,
    }


def dimer_check(t, N):
    # Conditional on the two physical pairs selecting the same dimer.
    # No current mass is truncated: the NS parity stopping statistic is 1
    # when a sourced edge is queried or the repeated marks coincide, and
    # equals the untouched singleton squared correlation otherwise.
    total = F(0)
    for a, b, c, d in product(range(2), repeat=4):
        qab = (F(1) if a == b else t) / (2 * (1 + t))
        qcd = (F(1) if c == d else t) / (2 * (1 + t))
        joined = (a != b or c != d or a == c)
        statistic = F(1) if joined else t * t
        total += qab * qcd * statistic
    total /= N  # Different dimers give exactly zero.
    delta = (1 + 3 * t) / (2 * N * (1 + t))
    assert total == delta
    return {'t': str(t), 'N': N, 'mean_each_port_statistic': str(total),
            'delta': str(delta), 'all_exact': True}


fixtures = (
    oracle.Fixture('singleton_repeated_marks', 1, (), (F(3, 2),), (1,)),
    oracle.Fixture('unequal_source_edge', 2, ((0, 1, F(2)),), (1, 2), (1, 1)),
    oracle.Fixture('unequal_cycle_hidden_zero_source', 4,
                   ((0, 1, F(2)), (1, 2, F(3, 2)),
                    (2, 3, F(4, 3)), (3, 0, F(5, 4))),
                   (1, 2, 0, F(3, 2)), (1, 1, 1, 1)),
)
result = {
    'scope': 'tiny exact normalization diagnostic; not a general proof',
    'read_snapshot': '82493f8bc3a68db1e1cbff2ad6d7195f9ac1cb04',
    'oracle_path': 'checks/check_vacuum_clearing_resolvent.py',
    'oracle_sha256': sha256(ORACLE.read_bytes()).hexdigest(),
    'fixtures': [fixture_check(f) for f in fixtures],
    'dimer_stopping_checks': [dimer_check(F(3, 5), n) for n in (1, 2, 7)],
}
out = Path(__file__).with_name('ns-residual-covariance-budget-exact.json')
out.write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps({'result': str(out), 'fixtures': len(fixtures),
                  'dimer_checks': 3, 'all_exact': True}, indent=2))
