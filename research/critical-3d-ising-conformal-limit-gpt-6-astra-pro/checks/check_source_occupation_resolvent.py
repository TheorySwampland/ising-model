"""Exact finite tests of colored-source factorization and the Gaussian resolvent.

Run with uv run --offline python checks/check_source_occupation_resolvent.py.
All acceptance calculations use integers/Fraction. Continuum statements are
conditional analytic theorems, not consequences of these finite regressions.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
from collections import defaultdict, deque
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path

BASELINE = '8abc022c79eab4309fd08ca8fe20f97de3aa03cf'
COUNTS: dict[str, int] = defaultdict(int)


def require(ok, label):
    if not ok:
        raise AssertionError(label)


def dot(x, y):
    return sum((a*b for a, b in zip(x, y)), Q(0))


def quad(g, a, b=None):
    return dot(a, [dot(row, a if b is None else b) for row in g])


def solve(a, b):
    a, b = [list(map(Q, row)) for row in a], list(map(Q, b))
    n = len(b)
    for k in range(n):
        require(a[k][k] > 0, 'positive elimination pivot')
        for i in range(k+1, n):
            rat = a[i][k]/a[k][k]
            for j in range(k+1, n):
                a[i][j] -= rat*a[k][j]
            b[i] -= rat*b[k]
            a[i][k] = Q(0)
    out = [Q(0)]*n
    for i in reversed(range(n)):
        out[i] = (b[i]-dot(a[i][i+1:], out[i+1:]))/a[i][i]
    return out


def components(n, edges, mask):
    parent = list(range(n))
    def find(i):
        while i != parent[i]:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i
    for k, (i, j, _) in enumerate(edges):
        if mask >> k & 1:
            parent[find(i)] = find(j)
    groups = defaultdict(int)
    for i in range(n):
        groups[find(i)] |= 1 << i
    comp = tuple(groups.values())
    return comp, [next(c for c in comp if c >> i & 1) for i in range(n)]


def spins(n, edges, w, removed=0):
    active = [i for i in range(n) if not (removed >> i & 1)]
    raw = []
    for bits in itertools.product((-1, 1), repeat=len(active)):
        x = [0]*n
        for i, bit in zip(active, bits):
            x[i] = bit
        mass = 1
        for i, j, t in edges:
            if x[i] and x[j]:
                mass *= t.denominator+t.numerator*x[i]*x[j]
        raw.append((tuple(x), mass, dot(w, x)))
    norm = sum(p for _, p, _ in raw)
    g = [[Q(sum(p*x[i]*x[j] for x, p, _ in raw), norm)
          for j in range(n)] for i in range(n)]
    v = Q(sum(p*m*m for _, p, m in raw), norm)
    return raw, norm, g, v


def source_components(n, edges, w, v, g):
    hist, normals = defaultdict(Q), defaultdict(int)
    for labels in itertools.product(range(3), repeat=len(edges)):
        mass, boundary, support = 1, 0, 0
        for k, (kind, (i, j, t)) in enumerate(zip(labels, edges)):
            a, b = t.numerator, t.denominator
            mass *= (b*b-a*a, 2*a*a, 2*a*b)[kind]
            if kind:
                support |= 1 << k
            if kind == 2:
                boundary ^= (1 << i) | (1 << j)
        if not mass:
            continue
        comp, contains = components(n, edges, support)
        mass *= 2**len(comp)
        normals[boundary] += mass
        if boundary == 0:
            for i in range(n):
                hist[contains[i]] += mass*w[i]**2
        elif boundary.bit_count() == 2:
            i, j = [i for i in range(n) if boundary >> i & 1]
            require(contains[i] == contains[j], 'source endpoints connected')
            hist[contains[i]] += 2*mass*w[i]*w[j]
        COUNTS['parity_compressed_current_states'] += 1
    for i in range(n):
        for j in range(n):
            require(Q(normals[(1 << i) ^ (1 << j)], normals[0]) == g[i][j], 'current/spin normalization')
            COUNTS['source_normalizers'] += 1
    law = {s: mass/(v*normals[0]) for s, mass in hist.items() if mass}
    require(sum(law.values()) == 1, 'source law normalized')
    return law


def overlap_transform(raw, norm, z, source_sign=None, v=None):
    total = Q(0)
    for x, p, m in raw:
        for y, r, mm in raw:
            factor = math.prod(zi**(xi*yi) for zi, xi, yi in zip(z, x, y))
            if source_sign is not None:
                factor *= (m+source_sign*mm)**2/(2*v)
            total += p*r*factor
            COUNTS['original_replica_transform_terms'] += 1
    return total/norm**2


def check_factorization(name, n, edges, w):
    raw, norm, g, v = spins(n, edges, w)
    law = source_components(n, edges, w, v, g)
    deleted = {s: spins(n, edges, w, s) for s in law}
    profiles = [tuple(Q(1) for _ in range(n)),
                tuple(Q(3, 2) if i % 2 == 0 else Q(2, 3) for i in range(n)),
                tuple(Q(5, 4) if i in (0, n-1) else Q(1) for i in range(n))]
    for z in profiles:
        for sign in (-1, 1):
            lhs = overlap_transform(raw, norm, z, sign, v)
            rhs = Q(0)
            for s, prob in law.items():
                dr, dz, _, _ = deleted[s]
                outside = overlap_transform(dr, dz, z)
                force = math.prod(z[i]**sign for i in range(n) if s >> i & 1)
                rhs += prob*force*outside
            require(lhs == rhs, 'exact forced-color/deleted-background factorization')
            COUNTS['full_factorization_identities'] += 1
    fourth = sum((Q(p, norm)*m**4 for _, p, m in raw), Q(0))
    delta = (3*v*v-fourth)/(2*v*v)
    loss = sum((prob*(1-deleted[s][3]/v) for s, prob in law.items()), Q(0))
    require(loss == delta, 'current deletion identity')
    COUNTS['deletion_identities'] += 1
    if name == 'edge':
        z = profiles[1]
        plus = overlap_transform(raw, norm, z, 1, v)
        original = overlap_transform(raw, norm, z)
        marked = sum((prob*math.prod(z[i] for i in range(n) if s >> i & 1)
                      for s, prob in law.items()), Q(0))
        require(plus != original*marked, 'finite background replacement is not an identity')
        return {'finite_background_replacement_gap': str(plus-original*marked)}
    return {}


def fk_masses(n, edges, removed=0):
    masses = {}
    for mask in range(1 << len(edges)):
        mass = 1
        for k, (i, j, t) in enumerate(edges):
            if removed & ((1 << i) | (1 << j)):
                if mask >> k & 1:
                    mass = 0
                    break
            else:
                mass *= 2*t.numerator if mask >> k & 1 else t.denominator-t.numerator
        if mass:
            mass *= 2**len(components(n, edges, mask)[0])
            masses[mask] = mass
    return masses


def monotone_flow(lower, upper):
    lo, hi = list(lower), list(upper)
    zl, zh = sum(lower.values()), sum(upper.values())
    n = len(lo)+len(hi)+2
    start, end = n-2, n-1
    cap = [[0]*n for _ in range(n)]
    adj = [[] for _ in range(n)]
    def edge(i, j, c):
        adj[i].append(j); adj[j].append(i); cap[i][j] = c
    for i, mask in enumerate(lo):
        edge(start, i, lower[mask]*zh)
    for j, mask in enumerate(hi):
        edge(len(lo)+j, end, upper[mask]*zl)
    for i, a in enumerate(lo):
        for j, b in enumerate(hi):
            if a & ~b == 0:
                edge(i, len(lo)+j, zl*zh)
    sent = 0
    while True:
        pred = [-1]*n; pred[start] = start; queue = deque([start])
        while queue and pred[end] < 0:
            i = queue.popleft()
            for j in adj[i]:
                if cap[i][j] and pred[j] < 0:
                    pred[j] = i; queue.append(j)
        if pred[end] < 0:
            break
        flow, j = zl*zh, end
        while j != start:
            flow = min(flow, cap[pred[j]][j]); j = pred[j]
        j = end
        while j != start:
            i = pred[j]; cap[i][j] -= flow; cap[j][i] += flow; j = i
        sent += flow
    require(sent == zl*zh, 'full monotone FK flow')
    out = []
    for i, a in enumerate(lo):
        for j, b in enumerate(hi):
            flow = cap[len(lo)+j][i]
            if flow:
                out.append((a, b, Q(flow, zl*zh)))
    return out


def check_product_transport(n, edges, w):
    _, _, g, v = spins(n, edges, w)
    upper = fk_masses(n, edges)
    for removed in range(1 << n):
        _, _, gs, vs = spins(n, edges, w, removed)
        cross = [[Q(0)]*n for _ in range(n)]
        coupled_g = [[Q(0)]*n for _ in range(n)]
        coupled_gs = [[Q(0)]*n for _ in range(n)]
        for lowmask, upmask, mass in monotone_flow(fk_masses(n, edges, removed), upper):
            _, ups = components(n, edges, upmask)
            _, lows = components(n, edges, lowmask)
            for i in range(n):
                total = sum(w[k] for k in range(n) if ups[i] >> k & 1)
                for j in range(n):
                    same = ups[i] == ups[j]
                    surv = not (removed >> j & 1)
                    cj = sum(w[k] for k in range(n) if lows[j] >> k & 1) if surv else Q(0)
                    cross[i][j] += mass*(cj/total if total and same and surv else 0)
                    coupled_g[i][j] += mass*same
                    coupled_gs[i][j] += mass*(lows[i] == lows[j] and not (removed & ((1 << i) | (1 << j))))
            COUNTS['nested_fk_coupling_atoms'] += 1
        require(g == coupled_g and gs == coupled_gs, 'exact FK covariance marginals')
        err = [[g[i][j]+gs[i][j]-cross[i][j]-cross[j][i] for j in range(n)] for i in range(n)]
        require(quad(err, w) == v-vs, 'exact single-source martingale cost')
        prod = [[g[i][j]**2+gs[i][j]**2-cross[i][j]**2-cross[j][i]**2 for j in range(n)] for i in range(n)]
        for i in range(n):
            for j in range(n):
                require(0 <= err[i][j] <= 2*g[i][j], 'positive error covariance')
        for h in itertools.product((-1, 1), repeat=n):
            actual = quad(prod, h)
            major = 4*sum((abs(h[i]*h[j])*err[i][j]*g[i][j] for i in range(n) for j in range(n)), Q(0))
            require(0 <= actual <= major, 'two-independent-coupling product bound')
            COUNTS['signed_product_transport_checks'] += 1
        COUNTS['product_transport_deleted_domains'] += 1


def gaussian_moment_factory(cov):
    @lru_cache(None)
    def moment(indices):
        if not indices:
            return Q(1)
        if len(indices) % 2:
            return Q(0)
        first, rest = indices[0], indices[1:]
        return sum((cov[first][j]*moment(rest[:k]+rest[k+1:])
                    for k, j in enumerate(rest)), Q(0))
    return lambda ix: moment(tuple(sorted(ix)))


def check_gaussian_resolvent(cov, f, potential, order=6):
    n = len(f); u = [dot(row, f) for row in cov]; v = dot(f, u)
    augmented = [list(row)+[u[i]] for i, row in enumerate(cov)]+[u+[v]]
    mom = gaussian_moment_factory(augmented)
    denominator, numerator = [], []
    for k in range(order+1):
        raw, tilted = Q(0), Q(0)
        for ix in itertools.product(range(n), repeat=k):
            weight = math.prod(potential[i] for i in ix)
            plain = mom(ix)
            raw += weight*plain**2
            tilted += weight*(mom(ix+(n, n))*plain+mom(ix+(n,))**2)/v
            COUNTS['gaussian_wick_contractions'] += 1
        denominator.append(raw/math.factorial(k))
        numerator.append(tilted/math.factorial(k))
    ratio = []
    for k in range(order+1):
        ratio.append(numerator[k]-sum(denominator[j]*ratio[k-j] for j in range(1, k+1)))
    vec = list(u)
    require(ratio[0] == 1, 'Gaussian source normalization')
    for k in range(1, order+1):
        expected = dot(u, [potential[i]*vec[i] for i in range(n)])/v
        require(ratio[k] == expected, 'Gaussian forced-source resolvent coefficient')
        require(expected >= 0, 'positive occupation moment coefficient')
        vec = [sum((cov[i][j]*potential[j]*vec[j] for j in range(n)), Q(0)) for i in range(n)]
        COUNTS['gaussian_resolvent_series_identities'] += 1
    # Check resolvent update without square roots or spectral rounding.
    inv = [[solve(cov, [int(k == j) for k in range(n)])[i] for j in range(n)] for i in range(n)]
    shifted = [[inv[i][j]+(potential[i] if i == j else 0) for j in range(n)] for i in range(n)]
    val = dot(f, solve(shifted, f))/v
    # Woodbury with a positive diagonal potential.
    active = [i for i in range(n) if potential[i] > 0]
    t = [[cov[i][j]+(1/potential[i] if i == j else 0) for j in active] for i in active]
    update = 1-dot([u[i] for i in active], solve(t, [u[i] for i in active]))/v if active else Q(1)
    require(val == update and 0 < val <= 1, 'Laplace resolvent identity')
    COUNTS['laplace_resolvent_checks'] += 1
    return {'dimension': n, 'laplace': str(val), 'first_moment': str(ratio[1]), 'second_moment': str(2*ratio[2])}


def check_killed_chain():
    # Symmetric conductances, positive killing; inverse is its Green matrix.
    a = [[Q(3), Q(-1), Q(-1)], [Q(-1), Q(4), Q(-1)], [Q(-1), Q(-1), Q(5)]]
    f = [Q(1), Q(2), Q(1)]; potential = [Q(1, 3), Q(0), Q(2)]
    u = solve(a, f); v = dot(f, u)
    ag = [[a[i][j]+(potential[i] if i == j else 0) for j in range(3)] for i in range(3)]
    r = solve(ag, f)
    for i in range(3):
        require(r[i] == (f[i]+sum((-a[i][j]*r[j] for j in range(3) if j != i), Q(0)))/(a[i][i]+potential[i]), 'first-step occupation renewal')
        COUNTS['killed_chain_renewal_checks'] += 1
    require(0 < dot(f, r)/v <= 1, 'killed-chain bridge Laplace')
    return str(dot(f, r)/v)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--write-results', type=Path)
    args = parser.parse_args()
    cases = [
        ('isolated', 1, [], [Q(1)]),
        ('edge', 2, [(0, 1, Q(1, 2))], [Q(1), Q(1)]),
        ('path', 3, [(0, 1, Q(1, 3)), (1, 2, Q(2, 3))], [Q(1), Q(0), Q(2)]),
        ('triangle', 3, [(0, 1, Q(1, 3)), (1, 2, Q(1, 2)), (2, 0, Q(2, 3))], [Q(1), Q(2), Q(1)]),
        ('star', 4, [(0, i, Q(1, 2)) for i in range(1, 4)], [Q(2), Q(0), Q(1), Q(1)]),
        ('square', 4, [(0, 1, Q(1, 3)), (1, 2, Q(1, 3)), (2, 3, Q(1, 3)), (3, 0, Q(1, 3))], [Q(1)]*4),
        ('square_leaf', 5, [(0, 1, Q(1, 2)), (1, 2, Q(1, 2)), (2, 3, Q(1, 2)), (3, 0, Q(1, 2)), (3, 4, Q(1, 2))], [Q(1), Q(0), Q(1), Q(0), Q(2)]),
        ('shared_squares', 6, [(i, j, Q(1, 3)) for i, j in ((0, 1), (1, 2), (2, 3), (3, 0), (2, 4), (4, 5), (5, 3))], [Q(1), Q(0), Q(2), Q(0), Q(1), Q(0)]),
        ('disconnected_zero', 4, [(0, 1, Q(1, 2)), (1, 2, Q(0)), (2, 3, Q(1, 4))], [Q(1), Q(2), Q(0), Q(1)]),
    ]
    guard = {}
    for name, n, edges, w in cases:
        guard.update(check_factorization(name, n, edges, w))
        if n <= 4:
            check_product_transport(n, edges, w)
        COUNTS['ising_models'] += 1
    gaussian = [
        check_gaussian_resolvent([[Q(2)]], [Q(3)], [Q(2, 3)]),
        check_gaussian_resolvent([[Q(1), Q(1, 2)], [Q(1, 2), Q(2)]], [Q(1), Q(2)], [Q(2), Q(1, 3)]),
        check_gaussian_resolvent([[Q(2), Q(1, 2), Q(1, 3)], [Q(1, 2), Q(1), Q(1, 4)], [Q(1, 3), Q(1, 4), Q(3)]], [Q(1), Q(0), Q(2)], [Q(1, 4), Q(3, 2), Q(0)])
    ]
    # Exact radial integral for the unit-ball reference source.
    l1, l3 = Q(1), Q(2, 3)
    radial = Q(7, 18)*l1-Q(1, 12)*l3
    require(radial == Q(1, 3) and 30*radial == 10, 'exact Coulomb trace constant')
    exponents = []
    for a in (Q(8, 5), Q(7, 4), Q(19, 10)):
        b = 3-a; eta = (2*a-3)/a
        require(eta > 0 and (3-2*b)/a == 1-b/a == eta, 'product transport cutoff balance')
        exponents.append({'a': str(a), 'squared_error_exponent': str(eta)})
    result = {'baseline': BASELINE, 'arithmetic': 'Integer/Fraction current, FK, Wick and resolvent calculations; no numerical eigenvalues or stochastic simulation.',
              'counts': dict(sorted(COUNTS.items())), 'gaussian_examples': gaussian, 'finite_guards': guard,
              'killed_chain_laplace': check_killed_chain(), 'product_transport_exponents': exponents,
              'unit_ball_trace_variance_coefficient_of_pi_squared_c_cubed': '10',
              'all_checks_passed': True,
              'scope': 'Exact finite tests support the analytic conditional occupation-law theorem. No Gaussian critical branch, Brownian path convergence of currents, or non-Gaussian/conformal limit is certified.',
              'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    result['counts'] = dict(sorted(COUNTS.items()))
    text = json.dumps(result, indent=2, sort_keys=True)+'\n'
    if args.write_results:
        args.write_results.parent.mkdir(parents=True, exist_ok=True)
        args.write_results.write_text(text)
    print(text)


if __name__ == '__main__':
    main()
