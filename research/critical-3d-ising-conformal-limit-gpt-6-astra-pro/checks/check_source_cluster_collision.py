"""Exact source-current occupation, collision and deletion checks.

Run with uv run --offline python checks/check_source_cluster_collision.py.
Current counts are summed into zero/positive-even/odd classes without a cutoff.
This does not certify an infinite-volume non-Gaussian or conformal limit.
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


def require(ok: bool, message: str) -> None:
    if not ok:
        raise AssertionError(message)


def vertices(mask: int, n: int) -> list[int]:
    return [i for i in range(n) if mask >> i & 1]


def spin_data(n: int, edges: list[tuple[int, int, Q]], weights: list[int], removed: int = 0):
    active = vertices(((1 << n)-1) ^ removed, n)
    raw = []
    for bits in itertools.product((-1, 1), repeat=len(active)):
        x = [0]*n
        for i, sign in zip(active, bits):
            x[i] = sign
        mass = 1
        for i, j, t in edges:
            if x[i] and x[j]:
                mass *= t.denominator+t.numerator*x[i]*x[j]
        m = sum(a*b for a, b in zip(weights, x))
        raw.append((tuple(x), mass, m))
    norm = sum(p for _, p, _ in raw)
    v = Q(sum(p*m*m for _, p, m in raw), norm)
    fourth = Q(sum(p*m**4 for _, p, m in raw), norm)
    f = [Q(sum(p*m*x[i] for x, p, m in raw), norm) for i in range(n)]
    g = [[Q(sum(p*x[i]*x[j] for x, p, _ in raw), norm)
          for j in range(n)] for i in range(n)]
    return v, fourth, f, g, raw, norm


def current_states(n: int, edges: list[tuple[int, int, Q]]):
    # Multiply each 2K-current edge weight by a common positive factor b^2-a^2.
    # For t=a/b the three exact weights are b^2-a^2, 2a^2, 2ab.
    for labels in itertools.product(range(3), repeat=len(edges)):
        parent = list(range(n))
        def find(i):
            while parent[i] != i:
                parent[i] = parent[parent[i]]
                i = parent[i]
            return i
        mass, boundary = 1, 0
        for label, (i, j, t) in zip(labels, edges):
            a, b = t.numerator, t.denominator
            mass *= (b*b-a*a, 2*a*a, 2*a*b)[label]
            if label:
                parent[find(i)] = find(j)
            if label == 2:
                boundary ^= (1 << i) | (1 << j)
        if not mass:
            continue
        groups = defaultdict(int)
        for i in range(n):
            groups[find(i)] |= 1 << i
        masks = tuple(sorted(groups.values()))
        mass *= 2**len(masks)
        containing = [next(mask for mask in masks if mask >> i & 1) for i in range(n)]
        yield boundary, mass, containing


def source_law(n, edges, weights, spin):
    v, _, f, g, _, _ = spin
    totals = defaultdict(int)
    hist = defaultdict(int)
    retained = []
    endpoint_hist = defaultdict(lambda: defaultdict(int))
    for boundary, mass, containing in current_states(n, edges):
        totals[boundary] += mass
        retained.append((boundary, mass, containing))
        if boundary == 0:
            for i, wi in enumerate(weights):
                hist[containing[i]] += wi*wi*mass
                endpoint_hist[(i, i)][containing[i]] += mass
        elif boundary.bit_count() == 2:
            i, j = vertices(boundary, n)
            require(containing[i] == containing[j], 'two sources connected')
            hist[containing[i]] += 2*weights[i]*weights[j]*mass
            endpoint_hist[(i, j)][containing[i]] += mass
    z0 = totals[0]
    for i in range(n):
        for j in range(i, n):
            require(Q(totals[(1 << i) ^ (1 << j)], z0) == g[i][j], 'current/spin normalizer')
    law = {mask: Q(mass, 1)/(v*z0) for mask, mass in hist.items() if mass}
    require(sum(law.values()) == 1, 'source law normalized')
    one = [sum((p for mask, p in law.items() if mask >> i & 1), Q(0)) for i in range(n)]
    two = [[sum((p for mask, p in law.items() if mask >> i & 1 and mask >> j & 1), Q(0))
            for j in range(n)] for i in range(n)]
    for i in range(n):
        require(one[i] == f[i]**2/v, 'source first occupation identity')
        for j in range(n):
            bound = 2*f[i]*f[j]*g[i][j]/v
            sharp = (2*f[i]*f[j]*g[i][j]-max(f[i]**2, f[j]**2)*g[i][j]**2)/v
            require(two[i][j] <= sharp <= bound, 'two-visit path bound with subtraction')
    path_checks = 0
    for (x, y), counts in endpoint_hist.items():
        normal = totals[(1 << x) ^ (1 << y)]
        if not normal:
            continue
        for i in range(n):
            for j in range(n):
                seen = Q(sum(m for mask, m in counts.items() if mask >> i & 1 and mask >> j & 1), normal)
                path = (g[x][i]*g[i][j]*g[j][y]+g[x][j]*g[j][i]*g[i][y])/g[x][y]
                corrected = path-g[x][i]*g[i][y]*g[i][j]**2/g[x][y]
                require(seen <= corrected, 'fixed-endpoint switched occupation bound')
                path_checks += 1
    return law, one, two, retained, z0, path_checks


def bare_interlacement(n, weights, retained, z0, variance):
    # Direct total-current allocation formula for two sourced currents.
    quads = defaultdict(list)
    support = [i for i, w in enumerate(weights) if w]
    for x, y, z, t in itertools.product(support, repeat=4):
        boundary = (1 << x) ^ (1 << y) ^ (1 << z) ^ (1 << t)
        quads[boundary].append((x, z, t, weights[x]*weights[y]*weights[z]*weights[t]))
    connected = normalization = 0
    for boundary, mass, containing in retained:
        for x, z, t, w in quads[boundary]:
            if containing[z] == containing[t]:
                normalization += mass*w
                if containing[x] == containing[z]:
                    connected += mass*w
    require(Q(normalization, z0) == variance**2, 'two-sourced-current mixture normalization')
    return Q(connected, z0)/variance**2


def check_case(name, n, edges, weights, observed):
    spin = spin_data(n, edges, weights)
    v, fourth, f, g, _, _ = spin
    law, one, two, retained, z0, path_checks = source_law(n, edges, weights, spin)
    dmask = sum(1 << i for i in observed)
    zlaw = defaultdict(Q)
    for c, pc in law.items():
        for d, pd in law.items():
            zlaw[(c & d & dmask).bit_count()] += pc*pd
    ez = sum((k*p for k, p in zlaw.items()), Q(0))
    ez2 = sum((k*k*p for k, p in zlaw.items()), Q(0))
    a = sum((f[i]**4 for i in observed), Q(0))
    diagram = sum((f[i]**2*g[i][j]**2*f[j]**2 for i in observed for j in observed), Q(0))
    require(ez == a/v**2 == sum((one[i]**2 for i in observed), Q(0)), 'intersection first moment')
    require(ez2 == sum((two[i][j]**2 for i in observed for j in observed), Q(0)), 'intersection second moment')
    require(ez2 <= 4*diagram/v**2, 'source-directed bubble second moment bound')
    collision = 1-zlaw[0]
    if ez:
        require(collision >= ez**2/ez2 >= a*a/(4*v*v*diagram), 'collision second moment lower bound')
    thinning = []
    for prob in (Q(1, 100), Q(1, 8), Q(1, 2), Q(1)):
        hit = sum((p*(1-(1-prob)**k) for k, p in zlaw.items()), Q(0))
        if ez:
            lower = prob*a*a/(v*v*((1-prob)*a+4*prob*diagram))
            require(hit >= lower, 'thinned collision bound')
        else:
            lower = Q(0)
            require(hit == 0, 'unseen source zero collision')
        thinning.append({'probability': str(prob), 'hit_probability': str(hit), 'lower': str(lower)})
    delta = (3*v*v-fourth)/(2*v*v)
    @lru_cache(None)
    def deleted(mask):
        return spin_data(n, edges, weights, mask)[0]
    loss = sum((p*(1-deleted(mask)/v) for mask, p in law.items()), Q(0))
    require(loss == delta, 'marked-component deletion identity')
    interlace = bare_interlacement(n, weights, retained, z0, v)
    require(interlace == delta, 'original sourced-current interlacement identity')
    transparent_checks = 0
    losses = {mask: 1-deleted(mask)/v for mask in law}
    for epsilon in (Q(1, 20), Q(1, 2), Q(1)):
        good = sum((pc*pd for c, pc in law.items() for d, pd in law.items()
                    if 2*((c & d & dmask).bit_count()) >= ez
                    and losses[c] <= epsilon and losses[d] <= epsilon), Q(0))
        if ez:
            lower = a*a/(16*v*v*diagram)-2*delta/epsilon
            require(good >= lower, 'many intersections with small deletion losses')
        transparent_checks += 1
    # A nonconstant positive occupation weight checks the variational form.
    h = {i: Q(i+1, n+1) for i in observed}
    zw = [(sum((h[i] for i in observed if (c & d) >> i & 1), Q(0)), pc*pd)
          for c, pc in law.items() for d, pd in law.items()]
    mean_w = sum((z*p for z, p in zw), Q(0))
    second_w = sum((z*z*p for z, p in zw), Q(0))
    norm_w = sum((h[i]*f[i]**4 for i in observed), Q(0))
    diagram_w = sum((h[i]*f[i]**2*g[i][j]**2*h[j]*f[j]**2
                     for i in observed for j in observed), Q(0))
    require(mean_w == norm_w/v**2, 'weighted collision mean')
    require(second_w <= 4*diagram_w/v**2, 'weighted collision second moment')
    if mean_w:
        require(collision >= norm_w*norm_w/(4*v*v*diagram_w), 'weighted capacity bound')
    total_collision = sum((pc*pd for c, pc in law.items() for d, pd in law.items() if c & d), Q(0))
    require(delta <= total_collision, 'independent-current inflation has the upper-bound direction')
    return {
        'name': name, 'vertices': n, 'edges': len(edges), 'observation_sites': observed,
        'current_states': len(retained), 'source_component_atoms': len(law),
        'fixed_endpoint_path_checks': path_checks, 'source_occupation_checks': n+n*n,
        'variance': str(v), 'normalized_fourth_defect_half': str(delta),
        'collision_probability': str(collision), 'intersection_mean': str(ez),
        'intersection_second_moment': str(ez2), 'second_moment_diagram': str(4*diagram/v**2),
        'full_collision_probability': str(total_collision),
        'thinning': thinning, 'deletion_masks_checked': len(law),
        'transparent_event_checks': transparent_checks, 'weighted_collision_checks': 3,
    }


def edge_guard():
    t = Q(1, 2)
    # M=sigma_0+sigma_1. Marked double-current component law has masses 1/4,1/4,1/2.
    law = {1: Q(1, 4), 2: Q(1, 4), 3: Q(1, 2)}
    pin_checks = []
    for p in (Q(1, 1000), Q(1, 100), Q(1, 8), Q(1, 2), Q(1)):
        geom = sum((pc*pd*(1-(1-p)**((c&d).bit_count()))
                    for c, pc in law.items() for d, pd in law.items()), Q(0))
        # Direct perfect-pin contrast: empty 0, each singleton 9/16, both 5/6.
        pin = 2*p*(1-p)*Q(9, 16)+p*p*Q(5, 6)
        require(geom == Q(9, 8)*p-Q(1, 4)*p*p, 'edge collision polynomial')
        require(pin == Q(9, 8)*p-Q(7, 24)*p*p, 'edge pin contrast polynomial')
        require(geom-pin == p*p/24 > 0, 'strict weak-density guard')
        pin_checks.append({'p': str(p), 'collision_hit': str(geom), 'pin_contrast_over_V_squared': str(pin), 'excess': str(geom-pin)})
    # Direct two-replica conditional expectations check every subset of the edge.
    v, fourth, f, g, atoms, norm = spin_data(2, [(0, 1, t)], [1, 1])
    for obs, expected in (([], Q(0)), ([0], Q(9,16)), ([1], Q(9,16)), ([0,1], Q(5,6))):
        table = defaultdict(lambda: [0, 0, 0])
        for x, px, mx in atoms:
            for y, py, my in atoms:
                key = tuple(x[i]*y[i] for i in obs)
                row = table[key]
                row[0] += px*py
                row[1] += px*py*(mx*mx-v)
                row[2] += px*py*mx*my
        contrast = sum((Q(o*o-e*e, mass*norm*norm) for mass, e, o in table.values()), Q(0))/v**2
        require(contrast == expected, 'edge pins by original replicas')
    return {'tanh_K': str(t), 'source': 'sigma_0+sigma_1', 'weak_pin_guard': pin_checks,
            'scope': 'Refutes coefficient-one transfer from independent augmented-cluster hits to physical contrast, at every positive pin density. Does not refute a smaller constant.'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write-results', type=Path)
    args = parser.parse_args()
    cases = [
        ('single', 1, [], [1], [0]),
        ('edge', 2, [(0,1,Q(1,2))], [1,1], [0,1]),
        ('path-hidden-source', 4, [(0,1,Q(1,3)),(1,2,Q(2,3)),(2,3,Q(1,2))], [2,0,1,3], [1,2]),
        ('star', 4, [(0,j,Q(1,2)) for j in (1,2,3)], [1,2,0,1], [1,2,3]),
        ('square', 4, [(0,1,Q(1,3)),(1,2,Q(1,3)),(2,3,Q(1,3)),(3,0,Q(1,3))], [1,1,1,1], [0,1,2,3]),
        ('shared-squares', 6, [(i,j,Q(1,3)) for i,j in [(0,1),(1,2),(2,3),(3,0),(2,4),(4,5),(5,3)]], [1,0,2,0,1,0], [0,2,4,5]),
        ('complete-four', 4, [(i,j,Q(2,3)) for i in range(4) for j in range(i)], [1,2,3,1], [0,1,2,3]),
        ('disconnected', 4, [(0,1,Q(1,2)),(2,3,Q(2,3))], [1,2,0,0], [1,2,3]),
        ('zero-coupling', 3, [(0,1,Q(0)),(1,2,Q(1,2))], [1,0,0], [1,2]),
    ]
    records = [check_case(*case) for case in cases]
    result = {
        'baseline': 'a384d2f26238e8cf571703f1fa3c60c52cf9ec44',
        'arithmetic': 'Integer parity-compressed total currents; independent exact spin sums; Fraction acceptance.',
        'models': len(records), 'current_states': sum(r['current_states'] for r in records),
        'fixed_endpoint_path_checks': sum(r['fixed_endpoint_path_checks'] for r in records),
        'source_occupation_checks': sum(r['source_occupation_checks'] for r in records),
        'deletion_identity_checks': len(records), 'direct_interlacement_checks': len(records),
        'thinning_bounds': 4*len(records),
        'transparent_event_checks': sum(r['transparent_event_checks'] for r in records),
        'weighted_collision_checks': sum(r['weighted_collision_checks'] for r in records),
        'records': records,
        'guard': edge_guard(), 'all_checks_passed': True,
        'scope': 'The two-visit inequality is an identified primary theorem. The consequences and exact finite checks do not give a reverse interlacement comparison or a critical non-Gaussian limit.',
        'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    text = json.dumps(result, indent=2)+'\n'
    print(text, end='')
    if args.write_results:
        args.write_results.parent.mkdir(parents=True, exist_ok=True)
        args.write_results.write_text(text, encoding='utf-8')


if __name__ == '__main__':
    main()
