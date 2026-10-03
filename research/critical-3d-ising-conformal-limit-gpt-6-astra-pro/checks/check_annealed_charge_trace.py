"""Exact finite checks for annealed source-charge traces and deletion smoothing.

Run: uv run --offline python checks/check_annealed_charge_trace.py
The continuum cutoff and double-limit theorems are proved in the companion notes.
No numerical Gaussian integration or eigenvalue tolerance is used here.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
from collections import defaultdict
from fractions import Fraction as Q
from pathlib import Path

BASELINE = 'e6f928606433b02049b3e206b21fd8870a512697'
COUNTS: dict[str, int] = defaultdict(int)


def require(ok: bool, label: str) -> None:
    if not ok:
        raise AssertionError(label)


def dot(x, y):
    return sum((a*b for a, b in zip(x, y)), Q(0))


def quad(g, a, b=None):
    b = a if b is None else b
    return sum((a[i]*g[i][j]*b[j] for i in range(len(a))
                for j in range(len(b))), Q(0))


def spin_table(n, edges, source, removed=0):
    active = [i for i in range(n) if not (removed >> i & 1)]
    raw = []
    for signs in itertools.product((-1, 1), repeat=len(active)):
        x = [0]*n
        for i, sign in zip(active, signs):
            x[i] = sign
        weight = 1
        for i, j, t in edges:
            if x[i] and x[j]:
                weight *= t.denominator + t.numerator*x[i]*x[j]
        raw.append((tuple(x), weight))
    norm = sum(weight for _, weight in raw)
    g = [[Q(sum(weight*x[i]*x[j] for x, weight in raw), norm)
          for j in range(n)] for i in range(n)]
    v = quad(g, source)
    f = [dot(row, source) for row in g]
    fourth = Q(sum(weight*dot(source, x)**4 for x, weight in raw), norm)
    return raw, norm, g, v, f, fourth


def current_source_law(n, edges, source, variance, g):
    # Sum ALL current multiplicities into zero, positive-even and odd states.
    # For tanh(K)=a/b their 2K weights have the common factor b^2-a^2 removed.
    hist = defaultdict(int)
    normalizers = defaultdict(int)
    states = 0
    for labels in itertools.product(range(3), repeat=len(edges)):
        parent = list(range(n))
        def find(i):
            while parent[i] != i:
                parent[i] = parent[parent[i]]
                i = parent[i]
            return i
        boundary, mass = 0, 1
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
        mass *= 2**len(groups)
        normalizers[boundary] += mass
        states += 1
        if boundary == 0:
            for i, wi in enumerate(source):
                hist[groups[find(i)]] += wi*wi*mass
        elif boundary.bit_count() == 2:
            i, j = [i for i in range(n) if boundary >> i & 1]
            require(find(i) == find(j), 'two parity sources connected')
            hist[groups[find(i)]] += 2*source[i]*source[j]*mass
    z0 = normalizers[0]
    for i in range(n):
        for j in range(n):
            require(Q(normalizers[(1 << i) ^ (1 << j)], z0) == g[i][j],
                    'independent current/spin normalizers')
            COUNTS['current_spin_normalizers'] += 1
    law = {mask: Q(mass)/(variance*z0) for mask, mass in hist.items() if mass}
    require(sum(law.values()) == 1, 'marked source law normalized')
    COUNTS['parity_current_states'] += states
    return law


def distribution(raw, norm, coeff):
    result = defaultdict(Q)
    for x, mass in raw:
        result[dot(coeff, x)] += Q(mass, norm)
    require(sum(result.values()) == 1, 'trace distribution normalized')
    return dict(sorted(result.items()))


def w2_squared(a, b):
    # Exact monotone one-dimensional optimal coupling of rational laws.
    aa, bb = list(a.items()), list(b.items())
    i = j = 0
    x, pa = aa[0]
    y, pb = bb[0]
    cost = Q(0)
    while i < len(aa) and j < len(bb):
        take = min(pa, pb)
        cost += take*(x-y)**2
        pa -= take
        pb -= take
        if pa == 0:
            i += 1
            if i < len(aa):
                x, pa = aa[i]
        if pb == 0:
            j += 1
            if j < len(bb):
                y, pb = bb[j]
    require(i == len(aa) and j == len(bb), 'quantile coupling consumes marginals')
    return cost


def stochastic_smoother(n, edges):
    neighbors = [set() for _ in range(n)]
    for i, j, _ in edges:
        neighbors[i].add(j)
        neighbors[j].add(i)
    degree = max(map(len, neighbors), default=0)
    step = Q(1, 2*max(1, degree))
    p = [[Q(0) for _ in range(n)] for _ in range(n)]
    for i in range(n):
        p[i][i] = 1-step*len(neighbors[i])
        for j in neighbors[i]:
            p[i][j] = step
    require(all(sum(row) == 1 for row in p), 'smoother row masses')
    require(all(sum(p[i][j] for i in range(n)) == 1 for j in range(n)),
            'smoother column masses')
    return p


def check_case(name, n, edges, source, observed):
    require(all(w > 0 for w in source), 'positive reference source on halo')
    raw, norm, g, v, f, fourth = spin_table(n, edges, source)
    law = current_source_law(n, edges, source, v, g)
    chi = Q(max(1, n))
    h = [Q(int(i in observed), chi) for i in range(n)]
    occupation_one = [sum((p for mask, p in law.items() if mask >> i & 1), Q(0))
                      for i in range(n)]
    occupation_two = [[sum((p for mask, p in law.items()
                           if mask >> i & 1 and mask >> j & 1), Q(0))
                       for j in range(n)] for i in range(n)]
    for i in range(n):
        require(occupation_one[i] == f[i]**2/v, 'one visit')
        for j in range(n):
            require(occupation_two[i][j] <= 2*g[i][j]*f[i]*f[j]/v, 'two visits')
            COUNTS['occupation_density_entries'] += 1
    masses = {mask: sum((h[i] for i in range(n) if mask >> i & 1), Q(0))
              for mask in law}
    bh = sum((h[i]*h[j]*g[i][j]**2 for i in range(n) for j in range(n)), Q(0))
    ah = sum((h[i]*f[i]**2 for i in range(n)), Q(0))
    require(ah*ah <= v*v*bh, 'overlap Cauchy normalization')
    for k in (1, 3, 5):
        actual = sum((p*masses[mask]**k for mask, p in law.items()), Q(0))
        df = math.prod(range(1, k+1, 2))
        upper = df*df*ah*bh**((k-1)//2)/v
        require(actual <= upper, 'all-multiplicity occupation Wick moment')
        # Original TWO replicas supply a separately computed forced-color moment.
        mixed = Q(0)
        for x, px in raw:
            mx = dot(source, x)
            for y, py in raw:
                my = dot(source, y)
                sh = sum((h[i]*x[i]*y[i] for i in range(n)), Q(0))
                mixed += Q(px*py, norm*norm)*mx*my*sh**k/v
                COUNTS['original_replica_moment_terms'] += 1
        require(actual <= mixed <= upper, 'forced source-color moment bridge')
        if k == 1:
            require(actual == mixed == ah/v, 'first moment equality')
        COUNTS['occupation_moment_checks'] += 1
    pmat = stochastic_smoother(n, edges)
    mean_charge = [h[i]*occupation_one[i] for i in range(n)]
    trace_second = trace_fourth = mean_loss = weighted_loss = Q(0)
    mass_fourth = sum((p*masses[mask]**4 for mask, p in law.items()), Q(0))
    smoothed = {t: Q(0) for t in (Q(0), Q(1, 8), Q(1, 2), Q(1))}
    for mask, prob in law.items():
        a = [h[i]*int(mask >> i & 1) for i in range(n)]
        da = distribution(raw, norm, a)
        direct_second = sum((p*x*x for x, p in da.items()), Q(0))
        direct_fourth = sum((p*x**4 for x, p in da.items()), Q(0))
        energy = quad(g, a)
        require(direct_second == energy, 'independent trace is covariance energy')
        require(direct_fourth <= 3*energy*energy, 'finite trace fourth moment Wick')
        trace_second += prob*energy
        trace_fourth += prob*direct_fourth
        deleted_raw, deleted_norm, gs, vs, _, _ = spin_table(n, edges, source, mask)
        ell = 1-vs/v
        require(0 <= ell <= 1, 'actual induced deletion variance order')
        require(quad(gs, a) == 0, 'microscopic deleted trace exactly zero')
        mean_loss += prob*ell
        weighted_loss += prob*masses[mask]**2*ell
        b = [dot(row, a) for row in pmat]
        for t in smoothed:
            at = [(1-t)*a[i]+t*b[i] for i in range(n)]
            old_dist = distribution(raw, norm, at)
            new_dist = distribution(deleted_raw, deleted_norm, at)
            oldvar = sum((p*x*x for x, p in old_dist.items()), Q(0))
            newvar = sum((p*x*x for x, p in new_dist.items()), Q(0))
            require(oldvar == quad(g, at) and newvar == quad(gs, at), 'smoothed trace marginals')
            require(newvar == t*t*quad(gs, b), 'fixed mesh smoothing starts quadratically')
            diff = [a[i]-at[i] for i in range(n)]
            direct_error = Q(sum(m*dot(diff, x)**2 for x, m in raw), norm)
            require(direct_error == quad(g, diff) == t*t*quad(g, [a[i]-b[i] for i in range(n)]),
                    'independent mollification error')
            ratio = max((at[i]/source[i] for i in range(n)), default=Q(0))
            cost = w2_squared(old_dist, new_dist)
            require(cost <= ratio*ratio*(v-vs), 'dominated-source scalar transport consequence')
            # The l-infinity bound keeps the random charge mass explicit.
            amp = max(at, default=Q(0))
            require(amp <= ((1-t)+t*max(max(row) for row in pmat))*masses[mask],
                    'finite smoothing amplitude majorant')
            smoothed[t] += prob*newvar
            COUNTS['smoothed_trace_identities'] += 5
            COUNTS['scalar_transport_bounds'] += 1
        COUNTS['marked_deleted_domains'] += 1
    density_energy = sum((h[i]*h[j]*g[i][j]*occupation_two[i][j]
                          for i in range(n) for j in range(n)), Q(0))
    upper_energy = 2*sum((h[i]*h[j]*g[i][j]**2*f[i]*f[j]
                          for i in range(n) for j in range(n)), Q(0))/v
    require(trace_second == density_energy, 'annealed independent trace identity')
    require(quad(g, mean_charge) <= trace_second <= upper_energy, 'mean-charge lower/two-visit upper')
    delta = (3*v*v-fourth)/(2*v*v)
    require(mean_loss == delta, 'current mean deletion identity retained')
    require(weighted_loss**2 <= mass_fourth*delta, 'random mass weighted loss Holder bound')
    for cutoff in (Q(1, 8), Q(1, 2), Q(1), Q(2)):
        tail = sum((p*masses[mask]**2 for mask, p in law.items() if masses[mask] > cutoff), Q(0))
        require(weighted_loss <= cutoff*cutoff*delta+tail, 'weighted loss cutoff behind logarithmic estimate')
        COUNTS['weighted_loss_cutoffs'] += 1
    COUNTS['annealed_trace_energy_bounds'] += 2
    COUNTS['current_deletion_identities'] += 1
    return {'name': name, 'vertices': n, 'source_clusters': len(law), 'independent_trace_variance': str(trace_second),
            'mean_charge_energy_lower': str(quad(g, mean_charge)), 'two_visit_upper': str(upper_energy),
            'trace_fourth_moment': str(trace_fourth), 'defect_delta': str(delta),
            'deleted_trace_at_zero': str(smoothed[Q(0)]),
            'deleted_trace_at_smoothing_half': str(smoothed[Q(1, 2)])}


def polynomial_mul(a, b):
    out = defaultdict(Q)
    for i, ai in a.items():
        for j, bj in b.items():
            out[i+j] += ai*bj
    return dict(out)


def polynomial_integral_at_one(p):
    return sum((v/Q(k+1) for k, v in p.items()), Q(0))


def analytic_constants():
    # Entrywise domain monotonicity does not order signed smoothing errors.
    _, _, original_g, _, _, _ = spin_table(2, [(0, 1, Q(3, 4))], [1, 1])
    _, _, deleted_g, _, _, _ = spin_table(2, [(0, 1, Q(3, 4))], [1, 1], 1)
    signed = [Q(1), Q(-1)]
    guard = quad(deleted_g, signed)-quad(original_g, signed)
    require(guard == Q(1, 2), 'actual deletion signed regularity substitution guard')
    # rho_bar(r)=(15c/8)(1-r^2/3)^2 for the reference unit-ball source.
    shape = {0: Q(1), 2: Q(-2, 3), 4: Q(1, 9)}
    qrad = {k+3: val/Q(k+3) for k, val in shape.items()}
    integrand = {k+1: v for k, v in polynomial_mul(shape, qrad).items()}
    radial = polynomial_integral_at_one(integrand)
    energy = 32*Q(15, 8)**2*radial
    mass = 4*Q(15, 8)*polynomial_integral_at_one({k+2: v for k, v in shape.items()})
    require(radial == Q(35824, 1216215), 'radial double integral')
    require(energy == Q(89560, 27027), 'mean-charge energy coefficient of pi^2 c^3')
    require(mass == Q(34, 21), 'mean charge mass coefficient of pi c')
    for m in range(12):
        k = 2*m+1
        lhs = Q(math.prod(range(1, k+1, 2))**2, math.factorial(k))
        rhs = Q((2*m+1)*math.comb(2*m, m), 4**m)
        require(lhs == rhs, 'positive exponential series coefficient')
        COUNTS['exponential_series_coefficients'] += 1
    for a in (Q(8, 5), Q(7, 4), Q(19, 10)):
        require(2*a-3 > 0, 'joint trace ultraviolet exponent')
        COUNTS['trace_exponent_checks'] += 1
    for gamma in (Q(1, 24), Q(1, 12), Q(1, 8)):
        require(1-6*gamma > 0, 'mesoscopic loss exponent')
        COUNTS['trace_exponent_checks'] += 1
    return {'actual_deletion_signed_guard_excess': str(guard),
            'ball_reference_mass_pi_c': str(mass), 'ball_reference_energy_pi2_c3': str(energy),
            'scope': 'Exact radial reference integral; fixed smooth-source approximation is justified analytically.'}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--write-results', type=Path)
    args = parser.parse_args()
    examples = []
    def case(name, n, pairs, t, source, obs=None):
        edges = [(i, j, t if not isinstance(t, list) else t[k]) for k, (i, j) in enumerate(pairs)]
        examples.append(check_case(name, n, edges, source, list(range(n)) if obs is None else obs))
    case('isolated', 1, [], Q(0), [2])
    case('edge', 2, [(0,1)], Q(1,2), [1,2])
    case('path_hidden', 3, [(0,1),(1,2)], [Q(1,3),Q(1,2)], [2,1,3], [0,2])
    case('triangle', 3, [(0,1),(1,2),(2,0)], Q(1,3), [1,2,1])
    case('star', 4, [(0,1),(0,2),(0,3)], Q(1,2), [3,1,2,1], [1,2,3])
    case('square', 4, [(0,1),(1,2),(2,3),(3,0)], Q(1,3), [1,1,1,1])
    case('square_leaf', 5, [(0,1),(1,2),(2,3),(3,0),(3,4)], Q(2,3), [1,2,1,3,1], [0,2,4])
    case('shared_squares', 6, [(0,1),(1,2),(2,3),(3,0),(2,4),(4,5),(5,3)], Q(1,3), [1,1,2,1,1,2], [0,1,4,5])
    case('disconnected_zero', 4, [(0,1),(1,2),(2,3)], [Q(1,2),Q(0),Q(1,3)], [1,2,1,3])
    constants = analytic_constants()
    result = {'baseline': BASELINE, 'arithmetic': 'Exact integer spin/current sums, rational scalar optimal transport and polynomial integration.',
              'models': len(examples), **dict(COUNTS), 'examples': examples, 'analytic_constants': constants,
              'all_checks_passed': True,
              'scope': 'Finite trace, charge-moment and transport identities. Continuum trace laws and double limits use the written proof, not these finite checks.',
              'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    text = json.dumps(result, indent=2, sort_keys=True)+'\n'
    if args.write_results:
        args.write_results.parent.mkdir(parents=True, exist_ok=True)
        args.write_results.write_text(text)
    print(text, end='')

if __name__ == '__main__':
    main()
