"""Exact fixed-endpoint current/path checks; no asymptotic extrapolation.

Run: uv run --offline python checks/check_fixed_endpoint_path_defect.py --output <path>
The imported finite spin/current oracle is immutable and SHA-256 pinned below.
Three exact current classes sum all integer multiplicities without a cutoff.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
import hashlib
import itertools
import json
from pathlib import Path

import check_defect_controlled_hole_neutrality as base

BASE_SHA256 = '44a765d846599cca5ad663df4f6f37945be4004c7eb6a2b0f4c494638cd32dc6'
require = base.require
product = base.product


class EndpointOracle:
    def __init__(self, model: base.Model):
        self.m = model
        self.H = model.all

    @lru_cache(None)
    def fixed(self, domain: int, a: int, b: int):
        if not (domain >> a & 1 and domain >> b & 1):
            return ()
        g = self.m.covariance(domain, a, b)
        if not g:
            return ()
        norm = self.m.zcur(domain) * g
        rows = tuple((st, sup, mass / norm)
                     for st, bd, sup, mass in self.m.currents(domain)
                     if bd == ((1 << a) ^ (1 << b)))
        require(sum((r[-1] for r in rows), F(0)) == 1, 'fixed pair normalization')
        return rows

    @lru_cache(None)
    def native_support(self, a: int, b: int):
        out = defaultdict(F)
        for st, sup, mass in self.fixed(self.H, a, b):
            odd = sum(1 << j for j, value in enumerate(st) if value == 2)
            s = self.m.component(odd, a, self.H)
            require(s >> b & 1, 'native component retains both fixed marks')
            out[s, sup] += mass
        return dict(out)

    @lru_cache(None)
    def augmented(self, domain: int, c: int, d: int):
        out = defaultdict(F)
        for _, ns, np in self.fixed(domain, c, d):
            for _, ms, mp in self.m.empty(domain):
                out[self.m.component(ns | ms, c, domain)] += np * mp
        return dict(out)

    @lru_cache(None)
    def native_mass(self, a: int, b: int):
        out = defaultdict(F)
        for (s, _), mass in self.native_support(a, b).items():
            out[s] += mass
        return dict(out)

    def spin_defect(self, a: int, b: int, c: int, d: int):
        g = lambda x, y: self.m.covariance(self.H, x, y)
        moment = sum((mass * sigma[a] * sigma[b] * sigma[c] * sigma[d]
                      for sigma, mass in self.m.spin(self.H)[0]), F(0))
        return g(a, b) * g(c, d) + g(a, c) * g(b, d) + g(a, d) * g(b, c) - moment

    @lru_cache(None)
    def scalar_avoidance(self, s: int, c: int, d: int):
        m, H, D = self.m, self.H, self.H ^ s
        gcd = m.covariance(H, c, d)
        gd = m.covariance(D, c, d) if (D >> c & 1 and D >> d & 1) else F(0)
        if not gd:
            return F(0), F(0), F(0)
        gamma = gd / gcd
        avoid_fresh = avoid_physical = F(0)
        for k, mass in self.augmented(D, c, d).items():
            ratio = (m.zcur(H ^ k) / m.zcur(H)) / (m.zcur(D ^ k) / m.zcur(D))
            even_zero = product(m.s[j] for j, (x, y) in enumerate(m.edges)
                                if (k >> x & 1 and s >> y & 1) or
                                   (k >> y & 1 and s >> x & 1))
            avoid_fresh += mass * ratio**2
            avoid_physical += mass * ratio * even_zero
        return gamma * avoid_fresh, gamma * avoid_physical, gamma

    def check(self):
        m, H = self.m, self.H
        g = lambda x, y: m.covariance(H, x, y)
        pairs = [(a, b) for a, b in itertools.combinations_with_replacement(range(m.n), 2)
                 if g(a, b)]
        counts = dict(fixed_quartets=0, conditional_holes=0, spin_current_checks=0,
                      visit_checks=0, two_leg_trials=0, deterministic_path_checks=0,
                      physical_support_pairs=0)
        for c, d in pairs:
            law = self.augmented(H, c, d)
            for x in range(m.n):
                one = sum((p for k, p in law.items() if k >> x & 1), F(0))
                require(one == g(c, x) * g(x, d) / g(c, d), 'fixed one visit')
                for y in range(m.n):
                    two = sum((p for k, p in law.items() if k >> x & 1 and k >> y & 1), F(0))
                    chain = g(x, y) * (g(c, x) * g(y, d) + g(c, y) * g(x, d)) / g(c, d)
                    require(two <= chain, 'both oriented fixed two-visit chains')
                    counts['visit_checks'] += 1
        for a, b in pairs:
            native = self.native_mass(a, b)
            for c, d in pairs:
                counts['fixed_quartets'] += 1
                by_hole = defaultdict(F)
                for (s, ns), np in self.native_support(a, b).items():
                    for _, ms, mp in self.fixed(H, c, d):
                        counts['physical_support_pairs'] += 1
                        if m.component(ns | ms, a, H) >> c & 1:
                            by_hole[s] += np * mp
                physical = sum(by_hole.values(), F(0))
                defect = self.spin_defect(a, b, c, d)
                require(defect == 2 * g(a, b) * g(c, d) * physical, 'spin/current fixed four-point identity')
                counts['spin_current_checks'] += 1
                augmented = self.augmented(H, c, d)
                contact = F(0)
                averaged_trial = F(0)
                for s, sp in native.items():
                    counts['conditional_holes'] += 1
                    rho = by_hole[s] / sp
                    hit = sum((p for k, p in augmented.items() if k & s), F(0))
                    fresh_avoid, physical_avoid, gamma = self.scalar_avoidance(s, c, d)
                    require(fresh_avoid == 1 - hit, 'fixed-source squared ratio avoidance')
                    require(physical_avoid == 1 - rho, 'fixed-source even-crossing transfer')
                    require(hit <= 2 * rho - rho**2, 'fixed-endpoint native/augmented upper comparison')
                    if gamma:
                        require(hit <= 1 - (1 - rho)**2 / gamma, 'surviving fixed-pair factor')
                    contact += sp * hit
                    sites = [x for x in range(m.n) if s >> x & 1]
                    trials = [[F(1) for _ in sites], [F(x + 1) for x in sites]]
                    if sites:
                        trials.append([F(x == sites[0]) for x in sites])
                    best = F(0)
                    for h in trials:
                        numerator = sum((hx * g(c, x) * g(x, d) for x, hx in zip(sites, h)), F(0))**2
                        denominator = sum((hx * hy * g(x, y) * g(c, x) * g(y, d)
                                           for x, hx in zip(sites, h) for y, hy in zip(sites, h)), F(0))
                        value = numerator / denominator if denominator else F(0)
                        require(value / (2 * g(c, d)) <= hit, 'two-leg trial lower contact')
                        best = max(best, value)
                        counts['two_leg_trials'] += 1
                    averaged_trial += sp * best
                require(contact <= 2 * physical - physical**2, 'averaged fixed-endpoint comparison')
                require(defect >= g(a, b) * averaged_trial / 2, 'fixed four-point capacity bound')
                # On path graphs every first native set contains the same forced interval.
                if m.name.startswith('path') and a < b:
                    r = max(1, (b - a) // 2)
                    T = list(range(a, a + r + 1))
                    if all(g(c, x) and g(x, d) for x in T):
                        uc = [g(c, x) for x in T]; vd = [g(x, d) for x in T]
                        energy = sum((g(x, y) for x in T for y in T), F(0))
                        lower = g(a, b) * len(T)**2 * min(uc)**2 * min(vd)**2 / (2 * max(uc) * max(vd) * energy)
                        require(defect >= lower, 'deterministic forced path, exact energy')
                        counts['deterministic_path_checks'] += 1
        return {'model': m.name, 'counts': counts}


def build_models():
    fixtures = [
        ('edge', 2, [(0, 1)], [F(3, 5)]),
        ('path4', 4, [(0, 1), (1, 2), (2, 3)], [F(5, 13)] * 3),
        ('square', 4, [(0, 1), (1, 2), (2, 3), (3, 0)], [F(3, 5)] * 4),
        ('square_tail', 5, [(0, 1), (1, 2), (2, 3), (3, 0), (3, 4)], [F(3, 5)] * 4 + [F(5, 13)]),
        ('star5', 5, [(0, 1), (0, 2), (0, 3), (0, 4)], [F(3, 5), F(5, 13), F(8, 17), F(3, 5)]),
        ('disconnected', 4, [(0, 1), (1, 2), (2, 3)], [F(3, 5), F(0), F(5, 13)]),
    ]
    sech = {F(3, 5): F(4, 5), F(5, 13): F(12, 13), F(8, 17): F(15, 17), F(0): F(1)}
    return [base.Model(name, n, es, ts, [sech[t] for t in ts], (F(1),) * n, (F(1),) * n)
            for name, n, es, ts in fixtures]


def algebra_checks():
    checks = 0
    # Integer log-convex interpolation exponent used in the peer gradient proof.
    for kappa in [F(1, 10), F(1, 5), F(1, 4), F(3, 10), F(8, 25)]:
        lam = (1 - 3 * kappa) / 4
        a = 1 - (1 - 3 * kappa) / 4
        require(0 < lam < a < 1 and (a - lam) / (3 - lam) > kappa, 'fixed spectral parameter choice')
        checks += 1
        for n in (1000, 10000, 100000):
            lo, mid, hi = int(lam * n), int(a * n), 3 * n
            theta = F(mid - lo, hi - lo)
            require(theta > kappa and 0 < theta < 1, 'floor-safe interpolation')
            checks += 1
    for p in [F(11, 10), F(5, 4), F(7, 5)]:
        require(12 + (1 - 3 * p) - (12 - 2 * p) == 1 - p, 'macroscopic masked source exponent')
        checks += 1
    # A fixed cd-source on a tree forces the whole c-d path into its augmented cluster.
    m = build_models()[1]
    o = EndpointOracle(m)
    c, d, x, y = 0, 3, 1, 2
    actual = sum((q for k, q in o.augmented(m.all, c, d).items() if k >> x & 1 and k >> y & 1), F(0))
    false_balanced = 2 * F(5, 13)
    require(actual == 1 and false_balanced < actual, 'missing two-leg imbalance negative control')
    # A prescribed source pair is not the pair-mixture induced by delta_c+delta_d.
    v = (F(1), F(0), F(0), F(1))
    fv = sum((v[z] * m.covariance(m.all, x, z) for z in range(m.n)), F(0))
    mixture_one = fv**2 / m.variance(m.all, v)
    fixed_one = sum((q for k, q in o.augmented(m.all, c, d).items() if k >> x & 1), F(0))
    require(fixed_one == 1 and mixture_one != fixed_one, 'fixed pair cannot use rank-one source mixture')
    return {'algebra_checks': checks, 'negative_controls': {
        'four_distinct_vertices_fixed_path_two_visit': str(actual),
        'false_geometric_mean_two_visit_bound': str(false_balanced),
        'fixed_endpoint_one_visit': str(fixed_one),
        'rank_one_source_mixture_one_visit': str(mixture_one)}}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    require(hashlib.sha256(Path(base.__file__).read_bytes()).hexdigest() == BASE_SHA256, 'immutable base oracle hash')
    models = [EndpointOracle(m).check() for m in build_models()]
    totals = {k: sum(r['counts'][k] for r in models) for k in models[0]['counts']}
    report = {'unit': 'Ising 3.3.1', 'status': 'passed', 'models': models, 'totals': totals,
              **algebra_checks(), 'scope': 'Exact finite fixed-pair identities and trial inequalities; no infinite-volume certification.',
              'base_checker_sha256': BASE_SHA256,
              'checker_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps({'status': 'passed', 'totals': totals}))


if __name__ == '__main__':
    main()
