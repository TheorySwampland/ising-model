"""Exact source-variance budgets and finite colored-FK fragment brackets.

Run: uv run --offline python checks/check_fk_fragment_variance.py
Only integer/rational arithmetic decides signs. Large-family limits are proved
in the companion note, not extrapolated from the finite examples.
"""
from __future__ import annotations
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
from math import prod
from pathlib import Path
import hashlib
import json

from check_adaptive_overlap_defect import Model, submasks

UNIT = Path(__file__).resolve().parents[1]
COUNTS = Counter()


def need(ok: bool, message: str) -> None:
    if not ok:
        raise AssertionError(message)


def parts(n: int, edges: tuple, bonds: int, vertices: int):
    parent = list(range(n))
    def root(i):
        while parent[i] != i:
            i = parent[i]
        return i
    for e, (i, j, _) in enumerate(edges):
        if bonds >> e & 1:
            need((vertices >> i & 1) and (vertices >> j & 1), 'retained edge endpoints')
            parent[root(i)] = root(j)
    out = defaultdict(int)
    for i in range(n):
        if vertices >> i & 1:
            out[root(i)] |= 1 << i
    return tuple(sorted(out.values()))


def masses(h: Model, blocks: tuple, eta: int):
    plus = minus = 0
    for block in blocks:
        need(block & eta in (0, block), 'a colored fragment has constant eta')
        a = sum(h.w[i] for i in range(h.n) if block >> i & 1)
        if block & eta:
            minus += a*a
        else:
            plus += a*a
    return plus, minus


def geometry(h: Model):
    rows = []
    cache = {}
    for eta in range(h.size):
        active = sum(1 << e for e, (i, j, _) in enumerate(h.edges)
                     if ((eta >> i) ^ (eta >> j)) & 1 == 0)
        for bonds in submasks(active):
            blocks = cache.setdefault(bonds, parts(h.n, h.edges, bonds, h.full))
            weight = 1 << len(blocks)
            for e, (_, _, tangent) in enumerate(h.edges):
                a, b = tangent.numerator, tangent.denominator
                weight *= (4*a*b if bonds >> e & 1 else
                           (b-a)**2 if active >> e & 1 else b*b-a*a)
            if weight:
                plus, minus = masses(h, blocks, eta)
                rows.append((eta, bonds, weight, plus, minus, blocks))
    total = h.Z*h.Z
    need(sum(r[2] for r in rows) == total, 'colored-FK integer normalizer')
    need(Q(sum(m*(a+b) for _, _, m, a, b, _ in rows), total) == h.v, 'mean full quadratic mass')
    need(1-4*Q(sum(m*a*b for _, _, m, a, b, _ in rows), total)/(h.v*h.v) == h.delta,
         'original defect from opposite-color full masses')
    COUNTS['colored_states'] += len(rows)
    for k in range(1, 9):
        geometry_moment = Q(sum(m*(a+b)**k for _, _, m, a, b, _ in rows), total)
        spin_moment = Q(sum(m*x**(2*k) for m, x in zip(h.W, h.M)), h.Z)
        gaussian = prod(range(1, 2*k, 2))*h.v**k
        need(geometry_moment <= spin_moment <= gaussian, 'conditional Jensen and finite upper Wick')
        COUNTS['whole_geometry_moment_budgets'] += 1
    return rows


def independent_replica_check(h: Model, rows: list):
    oracle = defaultdict(lambda: [Q(0), Q(0), Q(0), Q(0)])
    for s in range(h.size):
        for t in range(h.size):
            eta = s ^ t
            eligible = sum(1 << e for e, (i, j, _) in enumerate(h.edges)
                           if ((s >> i) ^ (s >> j)) & 1 == 0
                           and ((t >> i) ^ (t >> j)) & 1 == 0)
            up = Q(h.M[s]+h.M[t], 2)**2
            down = Q(h.M[s]-h.M[t], 2)**2
            for bonds in submasks(eligible):
                mass = Q(h.W[s]*h.W[t])
                for e, (_, _, tangent) in enumerate(h.edges):
                    if eligible >> e & 1:
                        a, b = tangent.numerator, tangent.denominator
                        p = Q(4*a*b, (b+a)**2)
                        mass *= p if bonds >> e & 1 else 1-p
                if mass:
                    row = oracle[eta, bonds]
                    for k, value in enumerate((1, up, down, up*down)):
                        row[k] += mass*value
    need(len(oracle) == len(rows), 'independent replica support')
    for eta, bonds, m, a, b, _ in rows:
        need(oracle[eta, bonds] == [m, m*a, m*b, m*a*b], 'independent coloring and conditional products')
        COUNTS['independent_replica_equalities'] += 4


def plus_means(h: Model, B: int):
    sites = [i for i in range(h.n) if B >> i & 1]
    Z = 0
    nums = dict.fromkeys(sites, 0)
    for signs in product((-1, 1), repeat=len(sites)):
        spin = dict(zip(sites, signs))
        mass = prod(t.denominator+t.numerator*spin.get(i, 1)*spin.get(j, 1)
                    for i, j, t in h.edges if (B >> i & 1) or (B >> j & 1))
        Z += mass
        for i in sites:
            nums[i] += mass*spin[i]
    return {i: Q(x, Z) for i, x in nums.items()}


def check_fragment(h: Model, rows: list, vertices: int, edges_read: int):
    allowed = sum(1 << e for e, (i, j, _) in enumerate(h.edges)
                  if (vertices >> i & 1) and (vertices >> j & 1))
    need(edges_read & ~allowed == 0, 'all bond queries follow endpoint overlaps')
    z = h.Z*h.Z
    captured = product_mass = cross_mass = Q(0)
    tabs = {}
    cache = {}
    for eta, bonds, m, a, b, fullparts in rows:
        retained = bonds & edges_read
        key0 = (retained, vertices)
        if key0 not in cache:
            cache[key0] = parts(h.n, h.edges, retained, vertices)
        fragments = cache[key0]
        qa, qb = masses(h, fragments, eta)
        need(qa <= a and qb <= b, 'fragment mass is dominated in each color')
        full = a+b
        rem = full-qa-qb
        captured += m*(qa+qb)
        product_mass += m*qa*qb
        cross_mass += m*full*rem
        key = (eta & vertices, retained)
        if key not in tabs:
            tabs[key] = [0, 0, 0, qa, qb]
        row = tabs[key]
        need((qa, qb) == tuple(row[3:]), 'fragment observables measurable from transcript')
        row[0] += m; row[1] += m*a; row[2] += m*b
        # Directly count lost ordered source pairs, retaining repeated indices.
        same_full = {(i, j) for C in fullparts for i in range(h.n) if C >> i & 1
                     for j in range(h.n) if C >> j & 1}
        same_kept = {(i, j) for C in fragments for i in range(h.n) if C >> i & 1
                     for j in range(h.n) if C >> j & 1}
        lost = sum(h.w[i]*h.w[j] for i, j in same_full-same_kept)
        need(lost == rem, 'lost quadratic mass equals uncaptured ordered-pair connectivity')
    epsilon = 1-captured/(z*h.v)
    upper = 1-4*product_mass/(z*h.v*h.v)
    moment_cross = cross_mass/(z*h.v*h.v)
    posterior_product = sum(Q(a*b, m) for m, a, b, _, _ in tabs.values())/z
    lower = 1-4*posterior_product/(h.v*h.v)
    need(0 <= epsilon <= 1, 'true missing variance fraction')
    need(0 <= lower <= h.delta <= upper <= 1, 'safe lower, physical defect, geometric upper')
    need(upper-h.delta <= 4*moment_cross, 'pathwise full-minus-fragment product bound')
    Yq = sum(Q((a+b)*(a+b-m*(qa+qb)), m)
             for m, a, b, qa, qb in tabs.values())/(z*h.v*h.v)
    need(0 <= upper-lower <= 4*Yq, 'posterior-geometric gap without completion')
    for k in range(2, 9):
        factorial = prod(range(1, 2*k, 2))
        Ym = sum(Q((a+b)**k, m**(k-1)) for m, a, b, _, _ in tabs.values())/(z*h.v**k)
        need(Ym <= factorial, 'posterior conditional total mass moment')
        rhs = factorial*epsilon**(k-2)
        need(moment_cross**(k-1) <= rhs and Yq**(k-1) <= rhs, 'exact mixed Holder moment bound')
        need(((upper-lower)/4)**(k-1) <= rhs, 'integer-order interval certificate')
        COUNTS['rational_power_brackets'] += 1
    if epsilon == 0:
        need(lower == upper == h.delta, 'zero missing variance gives exact saturation')
        COUNTS['exact_saturations'] += 1
    source = sum(1 << i for i, a in enumerate(h.w) if a)
    if source & ~vertices == 0 and edges_read == allowed:
        mp = plus_means(h, vertices)
        bound = 2*sum(h.w)*sum(h.w[i]*mp[i] for i in mp)/h.v
        need(epsilon <= bound, 'original-temperature boundary control of missing variance')
        COUNTS['finite_boundary_budgets'] += 1
    COUNTS['fragment_selections'] += 1
    COUNTS['safe_transcript_leaves'] += len(tabs)
    return {'vertex_mask': vertices, 'edge_mask': edges_read, 'epsilon': str(epsilon),
            'posterior_value': str(lower), 'delta': str(h.delta), 'upper': str(upper)}


def elementary_families():
    examples = []
    for n in range(1, 13):
        for k in range(n+1):
            # Independent exact binomial distribution of revealed eta signs.
            from math import comb
            expected = Q(sum(comb(k, j)*j*(k-j) for j in range(k+1)), 2**k)
            need(expected == Q(k*(k-1), 4), 'binomial opposite-color singleton product')
            upper = 1-4*expected/n**2
            lower = Q(k, n*n)
            need(upper-lower == 1-Q(k*k, n*n), 'independent exact posterior bracket gap')
            COUNTS['independent_family_identities'] += 2
    for m in (2, 4, 8, 16, 32):
        n = m**4; unseen = m**3; k = n-unseen
        examples.append({'m': m, 'n': n, 'epsilon': str(Q(1,m)),
                         'old_l1_fourth_error': str(Q(unseen**4,n*n)),
                         'geometric_upper_error': str(1-Q(k*(k-1),n*n)-Q(1,n)),
                         'posterior_gap': str(1-Q(k*k,n*n))})
        need(Q(unseen**4, n*n) == m**4, 'old mass budget remains vacuous')
        v = 2*m*m
        delta = Q(m**4+m*m, v*v)
        upper = 1-Q(m*m*(m*m-1),v*v)
        need(upper-delta == Q(1,2), 'many observed sites do not imply captured variance')
        COUNTS['large_family_exact_algebra'] += 2
    # Necessary source positivity, checked from the actual two-spin geometry.
    signed = Model('signed_guard', 2, ((0,1,Q(3,4)),), (1,-1))
    need(signed.v == Q(1,2), 'signed source variance')
    second_geometry = 4*(1-Q(3,4))
    need(second_geometry == 1 > 3*signed.v**2, 'signed source violates Gaussian moment budget')
    # An invalid same-color-only merge of independent vertices overcounts mass.
    fake_mass = Q(4+4+2+2,4)
    need(fake_mass == 3 > 2, 'same overlap color is not open connectivity')
    return examples


def run():
    models = [
        Model('independent3',3,(),(1,2,1)),
        Model('edge',2,((0,1,Q(1,2)),),(1,1)),
        Model('path4',4,tuple((i,i+1,Q(1,3)) for i in range(3)),(1,0,0,2)),
        Model('cycle4',4,((0,1,Q(1,3)),(1,2,Q(1,2)),(2,3,Q(1,4)),(3,0,Q(2,5))),(1,1,1,1)),
        Model('star5',5,tuple((i,4,Q(1,2)) for i in range(4)),(1,1,1,1,0)),
        Model('starloop5',5,tuple((i,4,Q(1,2)) for i in range(4))+((0,1,Q(1,2)),),(1,1,1,1,0)),
        Model('parallel4',4,((0,1,Q(1,3)),(0,1,Q(1,2)),(1,2,Q(2,5)),(2,3,Q(1,4))),(1,0,2,1)),
        Model('disconnected5',5,((0,1,Q(1,2)),(2,3,Q(1,3))),(1,0,2,0,0)),
        Model('two_loops6',6,((0,1,Q(1,3)),(1,2,Q(1,2)),(2,0,Q(1,4)),(2,3,Q(1,3)),(3,4,Q(1,2)),(4,5,Q(1,4)),(5,3,Q(1,3))),(1,0,1,1,0,2)),
    ]
    selected = []
    for h in models:
        rows = geometry(h)
        if h.n <= 4 or h.name == 'star5':
            independent_replica_check(h, rows)
        choices = set()
        vertex_sets = range(h.size) if h.n <= 5 else [0,1,3,7,15,31,h.full]
        for vertices in vertex_sets:
            allowed = sum(1 << e for e, (i,j,_) in enumerate(h.edges)
                          if (vertices >> i & 1) and (vertices >> j & 1))
            choices.add((vertices,allowed))
            if h.n <= 4:
                choices.update((vertices,e) for e in submasks(allowed))
        results = {}
        for vertices, edge_set in sorted(choices):
            results[vertices,edge_set] = check_fragment(h,rows,vertices,edge_set)
        previous = None
        for k in range(h.n+1):
            vertices = (1 << k)-1
            allowed = sum(1 << e for e,(i,j,_) in enumerate(h.edges)
                          if (vertices >> i & 1) and (vertices >> j & 1))
            current = results[vertices,allowed]
            if previous:
                need(Q(current['upper']) <= Q(previous['upper']) and
                     Q(current['epsilon']) <= Q(previous['epsilon']) and
                     Q(current['posterior_value']) >= Q(previous['posterior_value']), 'nested geometric and posterior brackets')
                COUNTS['nested_refinements'] += 1
            previous = current
        selected.append({'model':h.name,'profiles':[results[key] for key in sorted(results)
                                                  if key[0] == h.full >> 1][:1] + [results[max(results)]]})
        COUNTS['finite_models'] += 1
    families = elementary_families()
    return {'all_exact_checks_passed':True,
            'arithmetic':'Integer colored-FK states, independent replica/Bernoulli sums, rational moments and cleared rational-power inequalities.',
            'counts':dict(sorted(COUNTS.items())), 'selected_profiles':selected,
            'independent_size_family':families,
            'scope':'Finite variance/moment budgets, geometric intervals, conditional-moment gaps and boundary controls. Positive c is additionally checked for the specified safe finite histories, not asserted for arbitrary filtrations. Infinite claims use the written proof and pinned inputs.',
            'not_proved':['fixed-dilation variance capture at criticality','positive critical geometric deficit','any original CFT obligation'],
            'proof_sha256':hashlib.sha256((UNIT/'work/fk-fragment-variance-brackets.md').read_bytes()).hexdigest(),
            'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}


if __name__ == '__main__':
    print(json.dumps(run(),indent=2,sort_keys=True))
