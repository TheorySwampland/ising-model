"""Exact sequential current-packing and singular intersection checks.

Run with uv run --offline python checks/check_sequential_source_packing.py.
All acceptance arithmetic is integer/Fraction. No critical limit is certified.
"""
from __future__ import annotations
import argparse
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
import hashlib
import json
from pathlib import Path

BASELINE = '96b36c1e3e4794149fd4059c4cee060f1b97f700'
COUNTS: dict[str, int] = defaultdict(int)
ZERO = (Q(0), Q(0))
ONE = (Q(1), Q(0))


def require(ok: bool, text: str) -> None:
    if not ok:
        raise AssertionError(text)


def add(x, y):
    return x[0]+y[0], x[1]+y[1]


def sub(x, y):
    return x[0]-y[0], x[1]-y[1]


def mul(x, y):
    return x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0]


def scale(a, x):
    return a*x[0], a*x[1]


def conjugate(x):
    return x[0], -x[1]


def norm2(x):
    return x[0]*x[0]+x[1]*x[1]


def csum(terms):
    ans = ZERO
    for term in terms:
        ans = add(ans, term)
    return ans


def members(mask, n):
    return [i for i in range(n) if mask >> i & 1]


class Model:
    def __init__(self, name, n, edges, weights, observed):
        self.name, self.n, self.edges = name, n, edges
        self.w, self.observed = list(map(Q, weights)), observed
        self.full = (1 << n)-1
        self.dmask = sum(1 << i for i in observed)

    @lru_cache(None)
    def spins(self, active):
        ix = members(active, self.n)
        edges = [(i, j, t) for i, j, t in self.edges if active >> i & 1 and active >> j & 1]
        rows = []
        for vals in product((-1, 1), repeat=len(ix)):
            x = [0]*self.n
            for i, value in zip(ix, vals):
                x[i] = value
            p = 1
            for i, j, t in edges:
                p *= t.denominator+t.numerator*x[i]*x[j]
            m = sum((wi*xi for wi, xi in zip(self.w, x)), Q(0))
            rows.append((tuple(x), p, m))
        z = sum(p for _, p, _ in rows)
        variance = sum((Q(p, z)*m*m for _, p, m in rows), Q(0))
        fourth = sum((Q(p, z)*m**4 for _, p, m in rows), Q(0))
        sixth = sum((Q(p, z)*m**6 for _, p, m in rows), Q(0))
        f = [sum((Q(p, z)*m*x[i] for x, p, m in rows), Q(0)) for i in range(self.n)]
        g = [[sum((Q(p, z)*x[i]*x[j] for x, p, _ in rows), Q(0))
              for j in range(self.n)] for i in range(self.n)]
        denominator = 1
        for _, _, t in edges:
            denominator *= t.denominator**2-t.numerator**2
        current_z_squared = Q(z, 2**len(ix))**2/denominator
        COUNTS['spin_configurations'] += len(rows)
        return variance, fourth, sixth, f, g, current_z_squared, rows, z

    @lru_cache(None)
    def clusters(self, active):
        v, _, _, _, g, zsq, _, _ = self.spins(active)
        if not v:
            return {}
        ix = members(active, self.n)
        edges = [(i, j, t) for i, j, t in self.edges if active >> i & 1 and active >> j & 1]
        hist = defaultdict(Q)
        totals = defaultdict(int)
        factor = 2**len(ix)
        for _, _, t in edges:
            factor *= t.denominator**2-t.numerator**2
        for kinds in product(range(3), repeat=len(edges)):
            parent = list(range(self.n))
            def root(i):
                while parent[i] != i:
                    parent[i] = parent[parent[i]]
                    i = parent[i]
                return i
            p, boundary = 1, 0
            for label, (i, j, t) in zip(kinds, edges):
                a, b = t.numerator, t.denominator
                p *= (b*b-a*a, 2*a*a, 2*a*b)[label]
                if label:
                    parent[root(i)] = root(j)
                if label == 2:
                    boundary ^= (1 << i) ^ (1 << j)
            if not p:
                continue
            groups = defaultdict(int)
            for i in ix:
                groups[root(i)] |= 1 << i
            p *= 2**len(groups)
            totals[boundary] += p
            if boundary == 0:
                for i in ix:
                    hist[groups[root(i)]] += self.w[i]**2*p
            elif boundary.bit_count() == 2:
                i, j = members(boundary, self.n)
                require(root(i) == root(j), 'source parity forces connection')
                hist[groups[root(i)]] += 2*self.w[i]*self.w[j]*p
            COUNTS['current_support_parity_states'] += 1
        require(Q(totals[0], factor) == zsq, 'spin vs doubled-current normalizer')
        for i in ix:
            for j in ix:
                require(Q(totals[(1 << i) ^ (1 << j)], totals[0]) == g[i][j], 'source correlation')
                COUNTS['current_spin_normalizers'] += 1
        law = {s: p/(v*totals[0]) for s, p in hist.items() if p}
        require(sum(law.values(), Q(0)) == 1, 'marked law normalized')
        return law

    def phase(self, mask, phases):
        ans = ONE
        for i in members(mask & self.dmask, self.n):
            ans = mul(ans, phases[i])
        return ans

    @lru_cache(None)
    def transforms(self, active, phases):
        v, _, _, _, _, _, rows, z = self.spins(active)
        bare, source = ZERO, ZERO
        for x, px, mx in rows:
            for y, py, my in rows:
                phase = ONE
                for i in self.observed:
                    if x[i]*y[i] == 1:
                        phase = mul(phase, phases[i])
                    elif x[i]*y[i] == -1:
                        phase = mul(phase, conjugate(phases[i]))
                mass = Q(px*py, z*z)
                bare = add(bare, scale(mass, phase))
                if v:
                    source = add(source, scale(mass*(mx+my)**2/(2*v), phase))
                COUNTS['replica_transform_terms'] += 1
        if v:
            reconstructed = csum(scale(p, mul(self.phase(s, phases), self.transforms(active ^ s, phases)[0]))
                                 for s, p in self.clusters(active).items())
            require(reconstructed == source, 'positive source/true deleted background factorization')
            COUNTS['full_transform_factorizations'] += 1
        return bare, source


def matmul(a, b):
    n = len(a)
    return [[sum((a[i][k]*b[k][j] for k in range(n)), Q(0)) for j in range(n)] for i in range(n)]


def trace(a):
    return sum((a[i][i] for i in range(len(a))), Q(0))


def run_case(model):
    h = model.full
    v, fourth, sixth, f, g, zh, _, _ = model.spins(h)
    delta = (3*v*v-fourth)/(2*v*v)
    require(0 <= delta <= 1 and sixth <= 15*v**3, 'Wick moment bounds')
    law = model.clusters(h)
    packing = {}
    lossavg = Q(0)
    nested_cost = Q(0)
    for s, ps in law.items():
        rem = h ^ s
        vs, fourths, _, _, _, zr, _, _ = model.spins(rem)
        ell = 1-vs/v
        lossavg += ps*ell
        defect_shift = max(Q(0), 3*vs*vs-fourths-(3*v*v-fourth))
        require(defect_shift**2 <= 240*v**4*ell, 'fourth defect continuity under source martingale')
        COUNTS['defect_continuity_checks'] += 1
        for t, pt in model.clusters(rem).items():
            mass = ps*(vs/v)*pt
            packing[(s, t)] = mass
            zht = model.spins(h ^ t)[5]
            zrest = model.spins(h ^ s ^ t)[5]
            interaction = zh*zrest/(zr*zht)
            require(interaction >= 1, 'domain log-supermodularity')
            require(mass == law[s]*law[t]*interaction, 'exact symmetric packing density')
            ks = model.clusters(s).get(s, Q(0))*model.spins(s)[0]*model.spins(s)[5]
            kt = model.clusters(t).get(t, Q(0))*model.spins(t)[0]*model.spins(t)[5]
            require(mass == ks*kt*zrest/(v*v*zh), 'ambient-independent connected component weights')
            nested_cost += mass*(1-model.spins(h ^ s ^ t)[0]/v)
            COUNTS['packing_density_identities'] += 1
    require(lossavg == delta, 'physical defect/deletion identity')
    require(sum(packing.values(), Q(0)) == 1-delta, 'physical total packing mass')
    for (s, t), mass in packing.items():
        require(packing.get((t, s), Q(0)) == mass, 'exact exchange symmetry')
        COUNTS['packing_exchange_checks'] += 1
    gap = nested_cost-2*delta
    require(gap <= 0 or gap*gap <= 60*delta, 'nested mean-loss budget')
    rhs_nested = sum((ps*((model.spins(h ^ s)[0]/v)*(1-model.spins(h ^ s)[0]/v)
                          +(3*model.spins(h ^ s)[0]**2-model.spins(h ^ s)[1])/(2*v*v))
                      for s, ps in law.items()), Q(0))
    require(nested_cost == rhs_nested, 'exact nested variance-loss decomposition')
    COUNTS['physical_mass_and_nested_loss_identities'] += 3
    p_hit = sum((ps*pt for s, ps in law.items() for t, pt in law.items() if s & t), Q(0))
    p_visible = sum((ps*pt for s, ps in law.items() for t, pt in law.items() if s & t & model.dmask), Q(0))
    excess = sum((mass-law[s]*law[t] for (s, t), mass in packing.items()), Q(0))
    require(excess == p_hit-delta >= 0, 'exact free-energy compensation')
    stationary = dict(packing)
    for s, ps in law.items():
        stationary[(s, s)] = ps*(1-model.spins(h ^ s)[0]/v)
    for s, ps in law.items():
        require(sum((p for (left, right), p in stationary.items() if left == s), Q(0)) == ps,
                'stationary cluster chain first marginal')
        require(sum((p for (left, right), p in stationary.items() if right == s), Q(0)) == ps,
                'stationary cluster chain second marginal')
        COUNTS['stationary_marginal_checks'] += 2
    require(sum((p for (s, t), p in stationary.items() if s & t), Q(0)) == delta,
            'physical defect equals stationary coupled-cluster meeting probability')
    if 0 < p_hit < 1:
        station_chi2 = sum(((stationary.get((s, t), Q(0))-ps*pt)**2/(ps*pt)
                           for s, ps in law.items() for t, pt in law.items()), Q(0))
        require(station_chi2 >= (p_hit-delta)**2/(p_hit*(1-p_hit)),
                'stationary joint chi-squared event bound')
        COUNTS['stationary_divergence_checks'] += 1
    if delta < 1:
        pi = {key: mass/(1-delta) for key, mass in packing.items()}
        tv = sum((abs(pi.get((s, t), Q(0))-ps*pt)
                  for s, ps in law.items() for t, pt in law.items()), Q(0))/2
        require(tv == p_hit, 'exact total variation equals independent collision')
        chi2 = sum(((pi.get((s, t), Q(0))-ps*pt)**2/(ps*pt)
                    for s, ps in law.items() for t, pt in law.items()), Q(0))
        require(chi2 >= p_hit/(1-p_hit), 'chi-squared noncollision lower bound')
        first = defaultdict(Q)
        for (s, t), p in pi.items():
            first[s] += p
        marginal_tv = sum((abs(first[s]-ps) for s, ps in law.items()), Q(0))/2
        require(marginal_tv <= delta, 'single-marginal acceptance bound')
        COUNTS['total_variation_and_divergence_checks'] += 3
    else:
        pi, tv, chi2 = {}, None, None
        require(not packing, 'zero-mass case not normalized')
    ix = model.observed
    n = len(ix)
    mean = [sum((p for s, p in law.items() if s >> i & 1), Q(0)) for i in ix]
    second = [[sum((p for s, p in law.items() if s >> i & 1 and s >> j & 1), Q(0)) for j in ix] for i in ix]
    for i, site in enumerate(ix):
        require(mean[i] == f[site]**2/v, 'first occupation moment')
        for j, other in enumerate(ix):
            require(second[i][j] <= 2*f[site]*g[site][other]*f[other]/v, 'second occupation bound')
            COUNTS['occupation_moment_checks'] += 1
    a = sum((f[i]**4 for i in ix), Q(0))
    brow = max(sum((g[i][j]**2 for j in ix), Q(0)) for i in ix)
    ratio = a/(brow*v*v)
    require(p_visible >= ratio/4, 'visible collision source/bubble lower bound')
    for q in (Q(0), Q(1, 4), Q(1)):
        smooth = [[(1-q)*Q(i == j)+q/Q(n) for j in range(n)] for i in range(n)]
        direct = Q(0)
        seq_smoothed = Q(0)
        independent_smoothed = packed_smoothed = Q(0)
        for s, ps in law.items():
            for t, pt in law.items():
                hit = Q((s & t & model.dmask).bit_count())
                smoothed = sum((smooth[i][j] for i, u in enumerate(ix) if s >> u & 1
                                for j, w in enumerate(ix) if t >> w & 1), Q(0))
                direct += ps*pt*(hit-smoothed)**2
                seq_smoothed += pi.get((s, t), Q(0))*smoothed
                independent_smoothed += ps*pt*smoothed
                packed_smoothed += packing.get((s, t), Q(0))*smoothed
        k2 = matmul(second, second)
        sk = matmul(smooth, second)
        algebra = trace(k2)-2*trace(matmul(smooth, k2))+trace(matmul(sk, sk))
        require(direct == algebra >= 0, 'independent intersection smoothing second moment')
        if q == 0:
            require(seq_smoothed == 0, 'sequential exact microscopic intersection is zero')
        deficit = sum((ps*smooth[i][j]*(f[xj]**2-model.spins(h ^ s)[3][xj]**2)/v
                       for s, ps in law.items() for i, xi in enumerate(ix) if s >> xi & 1
                       for j, xj in enumerate(ix)), Q(0))
        require(independent_smoothed-packed_smoothed == deficit >= 0,
                'positive smoothed-contact deficit with true deleted source potential')
        COUNTS['positive_contact_deficit_identities'] += 1
        COUNTS['intersection_smoothing_identities'] += 1
    for mask in range(1, 1 << n):
        weights_h = {site: Q(1+i % 3, 5) for i, site in enumerate(ix) if mask >> i & 1}
        ah = sum((wi*f[site]**2 for site, wi in weights_h.items()), Q(0))
        bh = sum((wi*wj*g[i][j]**2 for i, wi in weights_h.items() for j, wj in weights_h.items()), Q(0))
        for order in (1, 3, 5):
            double_factorial = 1
            for num in range(order, 0, -2):
                double_factorial *= num
            value = sum((ps*sum((wi for site, wi in weights_h.items() if s >> site & 1), Q(0))**order
                         for s, ps in law.items()), Q(0))
            bound = Q(double_factorial**2)*ah*bh**((order-1)//2)/v
            require(value <= bound, 'weighted odd occupation moment before dyadic supremum')
            if order == 1:
                require(value == bound, 'weighted occupation first moment exact')
            COUNTS['weighted_odd_occupation_checks'] += 1
    for j in (1, 2):
        phases = []
        for i in range(model.n):
            r = Q(j+i % 2, 5+j)
            phases.append(((1-r*r)/(1+r*r), 2*r/(1+r*r)))
        phases = tuple(phases)
        z, hh = model.transforms(h, phases)
        ph = csum(scale(ps, model.phase(s, phases)) for s, ps in law.items())
        source_error = csum(scale(ps, mul(model.phase(s, phases), sub(model.transforms(h ^ s, phases)[0], z)))
                            for s, ps in law.items())
        require(sub(hh, mul(z, ph)) == source_error, 'exact one-deletion background error')
        joint = csum(scale(p, mul(model.phase(s, phases), model.phase(t, phases))) for (s, t), p in packing.items())
        weighted_num_error = ZERO
        for s, ps in law.items():
            vs = model.spins(h ^ s)[0]
            hs = model.transforms(h ^ s, phases)[1]
            weighted_num_error = add(weighted_num_error,
                scale(ps, mul(model.phase(s, phases), sub(scale(vs/v, hs), hh))))
        background = csum(scale(p, mul(mul(model.phase(s, phases), model.phase(t, phases)),
                                       sub(z, model.transforms(h ^ s ^ t, phases)[0])))
                          for (s, t), p in packing.items())
        require(sub(mul(z, joint), mul(hh, ph)) == add(weighted_num_error, background),
                'exact two-deletion transform error decomposition')
        COUNTS['two_deletion_transform_identities'] += 1
    return {'model': model.name, 'defect_delta': str(delta), 'packing_mass': str(1-delta),
            'independent_collision': str(p_hit), 'visible_collision': str(p_visible),
            'row_bound_source_ratio': str(ratio), 'total_variation': None if tv is None else str(tv),
            'chi_squared': None if chi2 is None else str(chi2), 'interaction_excess': str(excess),
            'nested_unnormalized_loss': str(nested_cost), 'stationary_meeting_probability': str(delta)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--write-results', type=Path)
    args = parser.parse_args()
    definitions = [
        ('one_site', 1, [], [1], [0]),
        ('edge_guard', 2, [(0, 1, Q(1, 2))], [1, 1], [0, 1]),
        ('path_hidden', 3, [(0, 1, Q(1, 3)), (1, 2, Q(2, 3))], [1, 2, 3], [0, 2]),
        ('triangle', 3, [(0, 1, Q(1, 4)), (1, 2, Q(1, 2)), (0, 2, Q(2, 3))], [1, 0, 2], [0, 1, 2]),
        ('star', 4, [(0, i, Q(1, 2)) for i in (1, 2, 3)], [1, 2, 1, 3], [1, 2, 3]),
        ('square', 4, [(0, 1, Q(1, 3)), (1, 2, Q(1, 3)), (2, 3, Q(1, 3)), (3, 0, Q(1, 3))], [1, 1, 1, 1], [0, 1, 2, 3]),
        ('square_leaf', 5, [(0, 1, Q(2, 3)), (1, 2, Q(2, 3)), (2, 3, Q(2, 3)), (3, 0, Q(2, 3)), (3, 4, Q(2, 3))], [1, 2, 0, 3, 1], [0, 2, 4]),
        ('shared_squares', 6, [(0, 1, Q(1, 3)), (1, 2, Q(1, 3)), (2, 3, Q(1, 3)), (3, 0, Q(1, 3)), (1, 4, Q(1, 3)), (4, 5, Q(1, 3)), (5, 2, Q(1, 3))], [1, 1, 1, 1, 1, 1], [0, 1, 2, 3, 4, 5]),
        ('disconnected_zero', 4, [(0, 1, Q(1, 2)), (1, 2, Q(0)), (2, 3, Q(1, 4))], [1, 3, 2, 1], [0, 1, 2, 3]),
        ('independent_six', 6, [], [1]*6, list(range(6))),
    ]
    examples = [run_case(Model(*row)) for row in definitions]
    guard = examples[1]
    require(guard['packing_mass'] == '1/6' and guard['independent_collision'] == '7/8'
            and guard['interaction_excess'] == '1/24', 'one-edge guard constants')
    require(guard['total_variation'] == '7/8', 'one-edge exact joint distance')
    report = {'baseline': BASELINE, 'arithmetic': 'Exact integer/Fraction spin, current, partition, transform and matrix identities.',
              'models': len(examples), 'counts': dict(sorted(COUNTS.items())), 'examples': examples,
              'all_checks_passed': True,
              'scope': 'Finite checks complement proofs. No critical Gaussian branch, uniform singular-intersection transfer, or conformal limit is certified.',
              'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    rendered = json.dumps(report, indent=2, ensure_ascii=False, sort_keys=True)+'\n'
    if args.write_results:
        args.write_results.parent.mkdir(parents=True, exist_ok=True)
        args.write_results.write_text(rendered)
    print(rendered, end='')


if __name__ == '__main__':
    main()
