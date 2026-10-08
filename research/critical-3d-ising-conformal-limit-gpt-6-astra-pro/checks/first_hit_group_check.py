#!/usr/bin/env python3
"""Exact proof calibration for first-hit positive-block current inequalities.

Run: uv run --no-project python first_hit_group_check.py
Only the standard library is used. The JSON written beside this script is
self-contained: graph, source, port, order and all rational results are kept.

Each edge has rational t=tanh(J)=a/b in [0,1). Summing the exact factorial
current counts into five parity/support states gives integer weights
    (b*b-a*a, a*a, a*a, a*b, a*b)
for (closed00, open00, open11, open10, open01), with one common positive
denominator b*b-a*a. No current occupation cutoff is used.

The current oracle enumerates those states and records entire components,
including isolated roots. A separate spin oracle enumerates induced-domain
spin configurations with edge factors b+a*sigma_u*sigma_v. The two oracles
independently check partitions, source correlations and HP clearing.

The checked theorem is finite, for nonnegative source coefficients:
    L >= r*(1-h)**2,
    e_b(A) <= H_b(A) <= V_b*(L+h) <= 2*V_b*h,
where r=Cov(X_a,X_b)**2/(V_a*V_b), with r=0 at a zero variance.
Every reached trial uses the actual remaining-domain Gram matrix. The
successful component is deleted before stopping the telescoping process.

This is proof calibration on explicit finite fixtures, not a proof of the
general theorem or of any positive critical three-dimensional amplitude.
"""

from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
from fractions import Fraction
from functools import cache
from itertools import product
from pathlib import Path
import json


F = Fraction
ZERO = F(0)
ONE = F(1)


def vertices(mask: int) -> tuple[int, ...]:
    return tuple(i for i in range(mask.bit_length()) if mask >> i & 1)


def solve(matrix, rhs):
    """Exact Gauss elimination of a positive definite spin Gram matrix."""
    n = len(rhs)
    rows = [list(row) + [value] for row, value in zip(matrix, rhs)]
    for i in range(n):
        pivot = rows[i][i]
        assert pivot > 0, ("nonpositive Gram pivot", matrix, i, pivot)
        for k in range(i, n + 1):
            rows[i][k] /= pivot
        for j in range(n):
            if i == j:
                continue
            coeff = rows[j][i]
            for k in range(i, n + 1):
                rows[j][k] -= coeff * rows[i][k]
    return tuple(rows[i][n] for i in range(n))


@dataclass(frozen=True)
class Graph:
    name: str
    n: int
    edges: tuple[tuple[int, int, Fraction], ...]

    @property
    def full(self):
        return (1 << self.n) - 1


class Oracle:
    def __init__(self, graph):
        self.graph = graph
        self.current_states_visited = 0

    @cache
    def spins(self, domain):
        """Independent exact spin sum on the actual induced domain."""
        active = vertices(domain)
        edges = [(u, v, t) for u, v, t in self.graph.edges
                 if domain >> u & 1 and domain >> v & 1]
        data = []
        total = 0
        for signs in product((-1, 1), repeat=len(active)):
            sig = [0] * self.graph.n
            for i, value in zip(active, signs):
                sig[i] = value
            weight = 1
            for u, v, t in edges:
                weight *= t.denominator + t.numerator * sig[u] * sig[v]
            data.append((tuple(sig), weight))
            total += weight
        cov = tuple(tuple(F(sum(w * s[i] * s[j] for s, w in data), total)
                          for j in range(self.graph.n))
                    for i in range(self.graph.n))
        return tuple(data), total, cov

    @cache
    def currents(self, domain):
        """Exact five-state oracle; unnormalized common-denominator weights."""
        active = vertices(domain)
        edges = [(u, v, t) for u, v, t in self.graph.edges
                 if domain >> u & 1 and domain >> v & 1]
        parity0 = (0, 0, 1, 1, 0)
        parity1 = (0, 0, 1, 0, 1)
        edge_weight = [(t.denominator**2 - t.numerator**2,
                        t.numerator**2, t.numerator**2,
                        t.numerator * t.denominator,
                        t.numerator * t.denominator) for _, _, t in edges]
        partition_mass = defaultdict(int)
        source_component_mass = defaultdict(int)
        source_mass = defaultdict(int)
        for states in product(range(5), repeat=len(edges)):
            self.current_states_visited += 1
            first = second = 0
            weight = 1
            parent = list(range(self.graph.n))

            def root(i):
                while parent[i] != i:
                    i = parent[i]
                return i

            for (u, v, _), state, weights in zip(edges, states, edge_weight):
                weight *= weights[state]
                if state:
                    parent[root(u)] = root(v)
                if parity0[state]:
                    first ^= (1 << u) | (1 << v)
                if parity1[state]:
                    second ^= (1 << u) | (1 << v)
            if not weight or second or first.bit_count() not in (0, 2):
                continue
            component = defaultdict(int)
            for i in active:
                component[root(i)] |= 1 << i
            part = tuple(sorted(component.values()))
            source_mass[first] += weight
            if not first:
                partition_mass[part] += weight
                for comp in part:
                    for i in vertices(comp):
                        source_component_mass[(i, i, comp)] += weight
            else:
                i, j = vertices(first)
                comp = component[root(i)]
                assert comp >> j & 1
                source_component_mass[(i, j, comp)] += weight
                source_component_mass[(j, i, comp)] += weight

        total = sum(partition_mass.values())
        _, spin_total, cov = self.spins(domain)
        assert F(total) == F(spin_total**2, 4**len(active))
        for i in active:
            for j in active:
                assert F(source_mass[(1 << i) ^ (1 << j)], total) == cov[i][j]
        return dict(partition_mass), dict(source_component_mass), total

    def covariance(self, domain, a, b):
        cov = self.spins(domain)[2]
        return sum(a[i] * b[j] * cov[i][j]
                   for i in range(self.graph.n) for j in range(self.graph.n))

    def prediction(self, domain, observed, b):
        data, total, _ = self.spins(domain)
        ids = vertices(observed & domain)
        mass = defaultdict(int)
        first = defaultdict(Fraction)
        for sig, weight in data:
            record = tuple(sig[i] for i in ids)
            mass[record] += weight
            first[record] += weight * sum(b[i] * sig[i] for i in range(self.graph.n))
        return sum(first[record]**2 / (total * weight)
                   for record, weight in mass.items())

    @cache
    def q(self, domain, root, target):
        ids = vertices(target)
        assert target & ~domain == 0
        if not ids:
            return ZERO
        cov = self.spins(domain)[2]
        v = tuple(cov[root][i] for i in ids)
        coeff = solve(tuple(tuple(cov[i][j] for j in ids) for i in ids), v)
        return sum(x * y for x, y in zip(v, coeff))


def calibrate(oracle, name, A, B, order, a, b):
    graph = oracle.graph
    assert not A & B
    assert set(order) == set(vertices(A)) and len(order) == len(set(order))
    assert all(v >= 0 for v in a + b)
    assert all(not a[i] or A >> i & 1 for i in range(graph.n))
    assert all(not b[i] or B >> i & 1 for i in range(graph.n))
    full = graph.full
    Va = oracle.covariance(full, a, a)
    Vb = oracle.covariance(full, b, b)
    cross = oracle.covariance(full, a, b)
    r = cross**2 / (Va * Vb) if Va and Vb else ZERO
    assert ZERO <= r <= ONE
    partitions, source_components, total = oracle.currents(full)
    h = L = c2 = c3 = ZERO
    sum_ab = sum_aa = sum_bb = ZERO
    final_cross = final_va = final_vb = allcleared_vb = ZERO
    mean_tail = ZERO
    max_reached = 0
    failed_positive_cost = 0
    for part, mass in partitions.items():
        prob = F(mass, total)
        domain = full
        reached = []
        cost = sab = saa = sbb = ZERO
        success = False
        for root in order:
            if not domain >> root & 1:
                continue
            assert B & ~domain == 0
            q = oracle.q(domain, root, B)
            cov = oracle.spins(domain)[2]
            fa = sum(a[j] * cov[root][j] for j in range(graph.n))
            fb = sum(b[j] * cov[root][j] for j in range(graph.n))
            assert fb**2 <= oracle.covariance(domain, b, b) * q <= Vb * q
            sab += fa * fb
            saa += fa**2
            sbb += fb**2
            cost += q
            comp = next(c for c in part if c >> root & 1)
            assert comp & ~domain == 0
            reached.append((root, domain, comp, q))
            domain &= ~comp  # The successful component is also deleted.
            if comp & B:
                success = True
                break
        expected_hit = any(comp & A and comp & B for comp in part)
        assert success == expected_hit
        if not success:
            assert not domain & A
            if cost:
                failed_positive_cost += 1
        if reached and success:
            assert not domain & reached[-1][2]
        cleared = full
        for comp in part:
            if comp & A:
                cleared &= ~comp
        pfin = oracle.covariance(domain, a, b)
        afin = oracle.covariance(domain, a, a)
        bfin = oracle.covariance(domain, b, b)
        ball = oracle.covariance(cleared, b, b)
        assert ZERO <= pfin <= cross
        assert success or pfin == 0
        tail = bfin - ball
        assert ZERO <= tail <= (Vb if success else ZERO)
        h += prob * success
        L += prob * cost
        c2 += prob * cost**2
        c3 += prob * cost**3
        sum_ab += prob * sab
        sum_aa += prob * saa
        sum_bb += prob * sbb
        final_cross += prob * pfin
        final_va += prob * afin
        final_vb += prob * bfin
        allcleared_vb += prob * ball
        mean_tail += prob * tail
        max_reached = max(max_reached, len(reached))

    H = Vb - allcleared_vb
    H_direct = sum(b[i] * b[j] * F(mass, total)
                   for (i, j, comp), mass in source_components.items() if comp & A)
    e = oracle.prediction(full, A, b)
    assert H == H_direct
    assert sum_ab == cross - final_cross
    assert sum_aa == Va - final_va
    assert sum_bb == Vb - final_vb
    assert H == sum_bb + mean_tail
    assert (1 - h) * cross <= sum_ab
    assert sum_aa <= Va and sum_bb <= Vb * L
    assert ZERO <= L <= h
    assert c2 <= 2 * h and c3 <= 6 * h
    assert L >= r * (1 - h)**2
    assert ZERO <= e <= H <= Vb * (L + h) <= 2 * Vb * h
    assert e >= r * Vb
    assert h >= r / 2
    return {
        'name': name, 'graph': graph.name,
        'A': list(vertices(A)), 'B': list(vertices(B)), 'order': list(order),
        'a': list(map(str, a)), 'b': list(map(str, b)),
        'V_a': str(Va), 'V_b': str(Vb), 'cross': str(cross),
        'r_rho_squared': str(r), 'h': str(h), 'L': str(L),
        'e_b': str(e), 'H_b': str(H), 'H_b_direct_source_oracle': str(H_direct),
        'mean_pre_hit_variance_loss': str(sum_bb),
        'mean_post_success_tail': str(mean_tail),
        'mean_cross_loss': str(sum_ab), 'mean_a_variance_loss': str(sum_aa),
        'mean_terminal_cross': str(final_cross),
        'mean_terminal_a_variance': str(final_va),
        'mean_terminal_b_variance': str(final_vb),
        'mean_fully_cleared_b_variance': str(allcleared_vb),
        'E_cost_squared': str(c2), 'E_cost_cubed': str(c3),
        'vacuum_partition_atoms': len(partitions), 'max_reached_trials': max_reached,
        'failed_partition_atoms_with_positive_cost': failed_positive_cost,
        'checked': ['source / spin partition and two-point normalization',
                    'actual induced-domain first-hit linear prediction',
                    'successful component deleted before terminal covariance',
                    'three exact covariance telescope identities',
                    'direct-source H equals complete-clearing H',
                    'H equals pre-hit variance loss plus post-success tail',
                    'L >= r*(1-h)^2', 'e_b <= H_b <= V_b*(L+h) <= 2*V_b*h',
                    'h >= r/2', 'retained FH second and third cost moment bounds']
    }


def main():
    graphs = [
        Graph('three_vertex_path', 3, ((0,1,F(1,3)), (1,2,F(1,3)))),
        Graph('inhomogeneous_four_cycle', 4,
              ((0,1,F(1,3)), (1,2,F(1,2)), (2,3,F(2,5)), (3,0,F(1,4)))),
        Graph('cycle_with_latent_junction_and_tail', 5,
              ((0,1,F(1,3)), (1,2,F(2,5)), (2,3,F(1,4)),
               (3,0,F(1,2)), (3,4,F(1,3)))),
        Graph('inhomogeneous_two_square_ladder', 6,
              ((0,1,F(1,3)), (1,2,F(2,5)), (3,4,F(1,4)),
               (4,5,F(1,3)), (0,3,F(1,2)), (1,4,F(1,3)), (2,5,F(2,5)))),
        Graph('disconnected_with_explicit_zero_edge', 5,
              ((0,1,F(1,3)), (2,3,F(1,2)), (1,2,F(0)))),
    ]
    oracles = {g.name: Oracle(g) for g in graphs}
    rows = []

    def add(graph, name, A, B, order, a, b):
        oracle = oracles[graph]
        av = tuple(F(a.get(i,0)) for i in range(oracle.graph.n))
        bv = tuple(F(b.get(i,0)) for i in range(oracle.graph.n))
        rows.append(calibrate(oracle, name, sum(1<<i for i in A),
                              sum(1<<i for i in B), tuple(order), av, bv))

    add(graphs[0].name, 'path_two_target_correlation', [1], [0,2], [1],
        {1:1}, {0:1,2:1})
    add(graphs[1].name, 'cycle_forward_nonuniform_sources', [0,2], [1,3], [0,2],
        {0:F(1,2),2:F(3,2)}, {1:2,3:F(1,3)})
    add(graphs[1].name, 'cycle_reverse_order_same_sources', [0,2], [1,3], [2,0],
        {0:F(1,2),2:F(3,2)}, {1:2,3:F(1,3)})
    add(graphs[2].name, 'cycle_latent_vertex', [0,4], [1,2], [4,0],
        {0:F(2,3),4:1}, {1:F(3,2),2:F(1,5)})
    add(graphs[3].name, 'ladder_two_latent_vertices', [0,5], [2,3], [0,5],
        {0:1,5:F(1,4)}, {2:F(2,3),3:F(5,4)})
    add(graphs[3].name, 'ladder_reverse_order', [0,5], [2,3], [5,0],
        {0:1,5:F(1,4)}, {2:F(2,3),3:F(5,4)})
    add(graphs[4].name, 'zero_cross_correlation_disconnected', [0,4], [2,3], [4,0],
        {0:1,4:F(1,2)}, {2:1,3:F(2,3)})
    add(graphs[1].name, 'zero_a_source_retained_ports', [0,2], [1,3], [0,2],
        {}, {1:1,3:F(1,2)})
    add(graphs[1].name, 'zero_b_source_retained_ports', [0,2], [1,3], [2,0],
        {0:1,2:1}, {})
    add(graphs[1].name, 'zero_coefficient_at_one_seed', [0,2], [1,3], [0,2],
        {2:1}, {1:F(3,4)})
    add(graphs[1].name, 'empty_seed_set', [], [1,3], [], {}, {1:1,3:2})
    add(graphs[1].name, 'empty_target_set', [0,2], [], [0,2], {0:1,2:2}, {})

    # Exact failure of a stronger entrywise statement on u-a-v.
    path = oracles[graphs[0].name]
    _, pair_mass, total = path.currents(path.graph.full)
    A = 1 << 1
    Huv = sum(F(mass,total) for (u,v,comp),mass in pair_mass.items()
              if u == 0 and v == 2 and comp & A)
    G_uv = path.spins(path.graph.full)[2][0][2]
    h = F(rows[0]['h'])
    assert G_uv == Huv == F(1,9)
    assert h == F(17,81)
    assert Huv - h*G_uv == F(64,729) > 0
    entrywise_failure = {
        'graph': graphs[0].name, 'A': [1], 'B': [0,2], 'u':0, 'v':2,
        'tanh_J': '1/3', 'G_uv':'1/9', 'H_uv':'1/9', 'h':'17/81',
        'h_times_G_uv':'17/729', 'strict_excess':'64/729',
        'rejected_shortcut':'H_uv(A) <= h(A,B)*G_uv',
        'scope':'Exact finite nearest-neighbor path. Full positive quadratic statement is not refuted.'
    }
    result = {
        'label':'Exact finite proof calibration, not a critical amplitude theorem',
        'current_count_truncation':False,
        'oracle':'Independent spin sums and all five exact parity/support edge states',
        'source_scope':'Finite zero-field free pair ferromagnets; nonnegative a,b; original double vacuum',
        'successful_component_deleted':True,
        'graph':[{'name':g.name,'vertices':g.n,
                  'edges':[{'u':u,'v':v,'tanh_J':str(t)} for u,v,t in g.edges]}
                 for g in graphs],
        'case':rows,
        'entrywise_failure':entrywise_failure,
        'current_state_enumeration_count':{name:o.current_states_visited for name,o in oracles.items()},
        'case_count':len(rows), 'all_checks_passed':True,
        'not_inferred':['A scale-uniform positive original NS average',
                        'ordinary-fold Gamma positivity', 'native odd-component lower energy',
                        'universal factor-one group comparison', 'full non-Gaussian conformal scaling limit']
    }
    output = Path(__file__).with_name('first_hit_group_check_result.json')
    output.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'all_checks_passed':True,'case_count':len(rows),
                      'output':str(output),'entrywise_excess':'64/729'}))


if __name__ == '__main__':
    main()
