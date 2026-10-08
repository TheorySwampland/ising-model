#!/usr/bin/env python3
"""Exact finite calibration of the original NS parity tilt and score.

Record probabilities are obtained by enumerating complete pairs of parity
fields and actually replaying the stopping rule. Normalizers and thermal
responses are independently obtained from binary spin configurations. Neither
the stopping-cylinder formula nor the tilt identity defines the measured law.
This finite calibration does not prove any critical or capacity lower bound.
"""
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from pathlib import Path
import json


class Model:
    def __init__(self, n, edges, w, event):
        self.n = n
        self.edges = tuple((u, v, F(t)) for u, v, t in edges)
        self.w = tuple(map(F, w))
        self.event = tuple(tuple(x) for x in event)
        self.full = (1 << len(edges)) - 1
        self.parities = []
        self.by_boundary = defaultdict(list)
        for mask in range(self.full + 1):
            boundary, mass = 0, F(1)
            for e, (u, v, t) in enumerate(self.edges):
                if mask & (1 << e):
                    boundary ^= (1 << u) | (1 << v)
                    mass *= t
            self.parities.append((mask, boundary, mass))
            self.by_boundary[boundary].append((mask, mass))
        self.C, self.response = self.spin_values()

    @lru_cache(None)
    def Z(self, keep):
        return sum((mass for mask, boundary, mass in self.parities
                    if boundary == 0 and not mask & ~keep), F(0))

    @lru_cache(None)
    def occupancy(self, keep, e):
        return sum((mass for mask, boundary, mass in self.parities
                    if boundary == 0 and not mask & ~keep and mask & (1 << e)),
                   F(0)) / self.Z(keep)

    def spin_values(self):
        total = F(0)
        raw = [F(0), F(0)]
        edge_mean = [F(0)] * len(self.edges)
        raw_edge = [[F(0)] * len(self.edges) for _ in range(2)]
        for sigma in product((-1, 1), repeat=self.n):
            mass = F(1)
            edge_spin = [sigma[u] * sigma[v] for u, v, _ in self.edges]
            for (_, _, t), value in zip(self.edges, edge_spin):
                mass *= 1 + t * value
            fields = [sum((self.w[x] * sigma[x] for x in s), F(0))
                      for s in self.event]
            observed = (fields[0] * fields[1], fields[2] * fields[3])
            total += mass
            for e, value in enumerate(edge_spin):
                edge_mean[e] += mass * value
            for i in range(2):
                raw[i] += mass * observed[i]
                for e, value in enumerate(edge_spin):
                    raw_edge[i][e] += mass * observed[i] * value
        assert total / (1 << self.n) == self.Z(self.full)
        C = [v / total for v in raw]
        assert all(v > 0 for v in C)
        response = []
        for i in range(2):
            response.append([
                t / (1 - t * t) *
                (raw_edge[i][e] / total - C[i] * edge_mean[e] / total) / C[i]
                for e, (_, _, t) in enumerate(self.edges)])
        return C, response

    def query(self, b1, b2, p1, p2):
        q1, q2, queried = b1, b2, 0
        while q1 | q2:
            vertex = min(x for x in range(self.n) if (q1 | q2) & (1 << x))
            e = next(e for e, (u, v, _) in enumerate(self.edges)
                     if vertex in (u, v) and not queried & (1 << e))
            queried |= 1 << e
            u, v, _ = self.edges[e]
            edge_boundary = (1 << u) | (1 << v)
            if p1 & (1 << e):
                q1 ^= edge_boundary
            if p2 & (1 << e):
                q2 ^= edge_boundary
        return queried

    def records(self):
        records = defaultdict(F)
        denominator = self.Z(self.full) ** 2 * self.C[0] * self.C[1]
        raw_count = 0
        for a, b, c, d in product(*self.event):
            source = self.w[a] * self.w[b] * self.w[c] * self.w[d]
            if source == 0:
                continue
            b1, b2 = (1 << a) ^ (1 << b), (1 << c) ^ (1 << d)
            for p1, mass1 in self.by_boundary[b1]:
                for p2, mass2 in self.by_boundary[b2]:
                    queried = self.query(b1, b2, p1, p2)
                    key = (a, b, c, d, queried, p1 & queried, p2 & queried)
                    records[key] += source * mass1 * mass2 / denominator
                    raw_count += 1
        assert sum(records.values(), F(0)) == 1
        return dict(records), raw_count


def check_fixture(name, n, edges, source, event, softened, factor):
    factor = F(factor)
    t = Model(n, edges, source, event)
    s = Model(n, [(u, v, F(c) * (factor if e in softened else 1))
                  for e, (u, v, c) in enumerate(edges)], source, event)
    qt, raw_t = t.records()
    qs, raw_s = s.records()
    assert qt.keys() == qs.keys()
    K = s.C[0] * s.C[1] / (t.C[0] * t.C[1])
    bound = F(1)
    for e in softened:
        bound *= (1 + t.edges[e][2]) / (1 + s.edges[e][2])
    laplace = weighted = mean_activity = mean_gap = F(0)
    masses = defaultdict(F)
    zeros = empty = doubled = 0
    for key, probability in qt.items():
        *marks, queried, p1, p2 = key
        keep = t.full ^ queried
        activity = sum(bool(p1 & (1 << e)) + bool(p2 & (1 << e))
                       for e in softened)
        Lambda = factor ** activity
        rho = (s.Z(keep) / s.Z(s.full)) / (t.Z(keep) / t.Z(t.full))
        assert 1 <= rho <= bound
        assert qs[key] == probability * Lambda * rho * rho / K
        full_factor = F(1)
        for e, (_, _, coupling) in enumerate(t.edges):
            full_factor *= coupling ** (bool(p1 & (1 << e)) + bool(p2 & (1 << e)))
        cylinder = (F(1) / (t.C[0] * t.C[1]) * full_factor *
                    (t.Z(keep) / t.Z(t.full)) ** 2)
        for mark in marks:
            cylinder *= t.w[mark]
        assert cylinder == probability
        gap = sum((t.occupancy(t.full, e) - t.occupancy(keep, e)
                   for e in softened), F(0))
        assert gap >= 0
        laplace += probability * Lambda
        weighted += probability * Lambda * rho * rho
        mean_activity += probability * activity
        mean_gap += probability * gap
        masses[activity] += probability
        empty += queried == 0
        zeros += (queried & ~(p1 | p2)).bit_count()
        doubled += (p1 & p2).bit_count()
    assert weighted == K
    assert laplace <= K <= 1
    thermal_score = sum((t.response[i][e] for i in range(2)
                         for e in softened), F(0))
    assert thermal_score >= 0
    assert mean_activity == thermal_score + 2 * mean_gap
    tails = []
    for q in range(max(masses) + 1):
        mass = sum((v for k, v in masses.items() if k <= q), F(0))
        upper = min(F(1), K / factor ** q)
        assert mass <= upper
        tails.append({'q': q, 'actual': str(mass), 'upper': str(upper)})
    return {'fixture': name, 'vertices': n, 'edges': len(edges),
            'conditioned_source_sets': [list(x) for x in event],
            'raw_complete_parity_pairs': raw_t, 'same_raw_count_after_softening': raw_s == raw_t,
            'aggregated_stopping_records': len(qt), 'empty_query_records': empty,
            'queried_double_zero_incidences': zeros, 'queried_double_odd_incidences': doubled,
            'normalizer_ratio': str(K), 'mean_Lambda': str(laplace),
            'mean_Lambda_rho_squared': str(weighted), 'mean_activity': str(mean_activity),
            'spin_thermal_score': str(thermal_score), 'mean_parity_gap': str(mean_gap),
            'low_activity_tails': tails, 'all_exact': True}


def main():
    fixtures = [
        ('edge_all_original_marks', 2, ((0, 1, F(3, 5)),), (1, 2),
         (tuple(range(2)),) * 4, {0}, F(1, 2)),
        ('unequal_cycle_all_original_marks', 4,
         ((0, 1, F(3, 5)), (1, 2, F(2, 5)), (2, 3, F(3, 5)), (3, 0, F(1, 5))),
         (1, 2, F(3, 2), 1), (tuple(range(4)),) * 4, {0, 2}, F(1, 2)),
        ('cycle_chord_separated_ordered_marks', 4,
         ((0, 1, F(3, 5)), (1, 2, F(2, 5)), (2, 3, F(1, 3)),
          (3, 0, F(1, 5)), (0, 2, F(2, 7))),
         (1, 2, 1, 3), ((0,), (2,), (1,), (3,)), {0, 1, 4}, F(2, 3))
    ]
    result = {'scope': 'Exact finite parity/spin calibration; no infinite-volume or capacity theorem is numerically certified.',
              'law': 'Original ordered pair-pair source law, conditioned only on the specified four source sets; padding is marginalized.',
              'construction': 'Complete parity fields are independently enumerated and the actual fixed-order NS algorithm is replayed; spin normalizers and thermal responses are independently summed.',
              'fixtures': [check_fixture(*f) for f in fixtures]}
    out = Path(__file__).with_name('ns-parity-activity-tilt-exact.json')
    out.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({'result': str(out), 'fixtures': len(fixtures),
                      'records': sum(x['aggregated_stopping_records'] for x in result['fixtures']),
                      'raw_complete_pairs': sum(x['raw_complete_parity_pairs'] for x in result['fixtures']),
                      'all_exact': True}, indent=2))


if __name__ == '__main__':
    main()
