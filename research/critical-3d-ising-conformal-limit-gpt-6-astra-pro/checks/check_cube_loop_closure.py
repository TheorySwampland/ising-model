"""Exact, all-source two-parameter certificate for closing a cube edge.

Run: uv run --offline python checks/check_cube_loop_closure.py
Optional: --certificate /absolute/path/cube-loop-certificate.json
Only integer polynomial and rational spin/current arithmetic is used.
"""
from __future__ import annotations
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations_with_replacement, permutations, product
from math import comb, factorial, prod
from pathlib import Path
import argparse
import hashlib
import json
from check_articulation_current_transfer import trim, add, mul, scale, one_minus, transform
from check_source_averaged_current_transfer import induced_data, component_recurrence, direct_current_law

UNIT = Path(__file__).resolve().parents[1]
COUNTS = Counter()
ZERO = (0,)
ONE = (1,)
FACTOR = (4, 0, -4, 0, -4, 0, 4)


def require(ok: bool, message: str) -> None:
    if not ok:
        raise AssertionError(message)


def value(p, t):
    ans = Q(0)
    for c in reversed(p):
        ans = ans*t+c
    return ans


def source_value(P, w):
    return sum(p*prod(w[i] for i in key) for key, p in P.items())


def build_at_edge(n, edges, distinguished, x):
    """Integer t-polynomials after algebraic specialization of the marked edge."""
    require(distinguished in edges and len(set(edges)) == len(edges), 'simple graph with marked edge')
    size = 1 << n; full = size-1
    z = [ONE]*size; h = [{} for _ in range(size)]
    nt = [0]*size; nx = [0]*size; fourth = {}
    for S in range(1, size):
        vertices = [i for i in range(n) if S >> i & 1]
        inside = [e for e in edges if all(S >> i & 1 for i in e)]
        nt[S] = sum(e != distinguished for e in inside)
        nx[S] = int(distinguished in inside)
        chars = defaultdict(lambda: [0]*(nt[S]+1))
        for mask in range(1 << len(inside)):
            parity = dt = 0; coefficient = 1
            for j, (a, b) in enumerate(inside):
                if mask >> j & 1:
                    parity ^= (1 << a) | (1 << b)
                    if (a, b) == distinguished:
                        coefficient *= x
                    else:
                        dt += 1
            chars[parity][dt] += coefficient
        z[S] = trim(chars[0])
        for i, j in combinations_with_replacement(vertices, 2):
            p = trim(chars[(1 << i) ^ (1 << j)])
            if any(p):
                h[S][i, j] = scale(p, 1 if i == j else 2)
        if S == full:
            for key in combinations_with_replacement(range(n), 4):
                parity = 0; multiplicity = 24
                for i in key:
                    parity ^= 1 << i
                for count in Counter(key).values():
                    multiplicity //= factorial(count)
                fourth[key] = scale(trim(chars[parity]), multiplicity)
    connected = [{} for _ in range(size)]; component = [{} for _ in range(size)]
    factors = {}
    def factor(S, T):
        key = (S ^ T, nt[S]-nt[T]-nt[S ^ T], nx[S]-nx[T]-nx[S ^ T])
        if key not in factors:
            rem, dt, dx = key
            factors[key] = scale(mul(mul(z[rem], z[rem]), one_minus(dt)), (1-x*x)**dx)
        return factors[key]
    for S in range(1, size):
        connected[S] = {key: mul(z[S], p) for key, p in h[S].items()}
        T = (S-1) & S
        while T:
            f = factor(S, T)
            for key, p in connected[T].items():
                connected[S][key] = add(connected[S].get(key, ZERO), mul(p, f), -1)
            T = (T-1) & S
        connected[S] = {key: p for key, p in connected[S].items() if any(p)}
        f = factor(full, S)
        component[S] = {key: mul(p, f) for key, p in connected[S].items()}
    disjoint = defaultdict(lambda: ZERO)
    for S in range(1, size):
        T = full ^ S
        while T:
            if S < T:
                for p, a in component[S].items():
                    for q, b in component[T].items():
                        key = tuple(sorted(p+q))
                        disjoint[key] = add(disjoint[key], mul(a, b), 2)
            T = (T-1) & (full ^ S)
    second_square = defaultdict(lambda: ZERO)
    for p, a in h[full].items():
        for q, b in h[full].items():
            key = tuple(sorted(p+q))
            second_square[key] = add(second_square[key], mul(a, b))
    z2 = mul(z[full], z[full]); z3 = mul(z2, z[full])
    P = {key: add(add(scale(mul(second_square[key], z2), 2),
                         mul(fourth[key], z3), -1), disjoint[key]) for key in fourth}
    return z[full], P


def inverse_vandermonde():
    a = [[Q(i)**j for j in range(5)]+[Q(i == j) for j in range(5)] for i in range(5)]
    for j in range(5):
        k = next(k for k in range(j, 5) if a[k][j])
        a[j], a[k] = a[k], a[j]
        d = a[j][j]; a[j] = [v/d for v in a[j]]
        for k in range(5):
            if k != j:
                d = a[k][j]; a[k] = [v-d*u for v, u in zip(a[k], a[j])]
    return [r[5:] for r in a]


def exact_divide(p, divisor):
    out = [0]*max(1, len(p)-len(divisor)+1); rem = list(p)
    while len(rem) >= len(divisor) and any(rem):
        k = len(rem)-len(divisor)
        require(rem[-1] % divisor[-1] == 0, 'integral polynomial division')
        c = rem[-1] // divisor[-1]; out[k] += c
        for j, d in enumerate(divisor):
            rem[k+j] -= c*d
        rem = list(trim(rem))
    require(not any(rem), 'zero polynomial remainder')
    return trim(out)


def rational_coefficients(n, edges, ts):
    """Independent integer Gibbs sums and rational connected-component recursion."""
    size = 1 << n; full = size-1
    W = [Q(1)]*size; second = [{} for _ in range(size)]; fourth = {}
    for S in range(1, size):
        vertices = [i for i in range(n) if S >> i & 1]
        pairs = list(combinations_with_replacement(vertices, 2))
        inside = [(i, j, t) for (i, j), t in zip(edges, ts) if (S >> i & 1) and (S >> j & 1)]
        z = 0; numerators = dict.fromkeys(pairs, 0); spin_weights = []
        for signs in product((-1, 1), repeat=len(vertices)):
            spin = dict(zip(vertices, signs))
            p = prod(t.denominator+t.numerator*spin[i]*spin[j] for i, j, t in inside)
            z += p
            for i, j in pairs:
                numerators[i, j] += p*spin[i]*spin[j]
            if S == full:
                spin_weights.append((spin, p))
        W[S] = Q(z*z, 4**len(vertices)*prod(t.denominator**2-t.numerator**2 for _, _, t in inside))
        second[S] = {key: Q(v*(1 if key[0] == key[1] else 2), z) for key, v in numerators.items()}
        if S == full:
            for key in combinations_with_replacement(range(n), 4):
                fac = 24
                for count in Counter(key).values():
                    fac //= factorial(count)
                fourth[key] = Q(fac*sum(p*prod(spin[i] for i in key) for spin, p in spin_weights), z)
    connected = [{} for _ in range(size)]; mu = [{} for _ in range(size)]
    for S in range(1, size):
        row = {key: W[S]*p for key, p in second[S].items()}
        T = (S-1) & S
        while T:
            for key, p in connected[T].items():
                row[key] -= p*W[S ^ T]
            T = (T-1) & S
        connected[S] = {key: p for key, p in row.items() if p}
        require(all(p >= 0 for p in row.values()), 'nonnegative physical component coefficients')
        mu[S] = {key: p*W[full ^ S]/W[full] for key, p in connected[S].items()}
    dis = defaultdict(Q); vsq = defaultdict(Q)
    for S in range(1, size):
        T = full ^ S
        while T:
            if S < T:
                for p, a in mu[S].items():
                    for q, b in mu[T].items():
                        dis[tuple(sorted(p+q))] += 2*a*b
            T = (T-1) & (full ^ S)
    for p, a in second[full].items():
        for q, b in second[full].items():
            vsq[tuple(sorted(p+q))] += a*b
    return {key: 2*vsq[key]-fourth[key]+dis[key] for key in fourth}


def exact_scalar(n, edges, ts, weights, oracle=False):
    W, V, _, D = induced_data(n, edges, ts, weights)
    _, law = component_recurrence(n, W, V)
    if oracle:
        other, normalizer = direct_current_law(n, edges, ts, weights)
        require(other == law and normalizer == W[-1]*V[-1], 'independent full-current law and normalization')
        COUNTS['independent_current_oracles'] += 1
    collision = sum(p*q for S, p in enumerate(law) for T, q in enumerate(law) if S & T)
    return D-V[-1]**2*collision


def run():
    edges = [(i, i ^ (1 << b)) for i in range(8) for b in range(3) if i < (i ^ (1 << b))]
    edge0 = (0, 1)
    samples = [build_at_edge(8, edges, edge0, x) for x in range(5)]
    a = samples[0][0]; b = add(samples[1][0], a, -1)
    require(a == (1,0,0,0,4,0,8,0,3) and b == (0,0,0,2,0,8,0,6), 'two-terminal partition polynomial')
    inv = inverse_vandermonde(); P = {}; derivative = {}; reduced = {}
    for key in samples[0][1]:
        d = max(len(row[1][key]) for row in samples)
        cp = []
        for j in range(5):
            p = [sum(inv[j][i]*(samples[i][1][key][l] if l < len(samples[i][1][key]) else 0)
                     for i in range(5)) for l in range(d)]
            require(all(c.denominator == 1 for c in p), 'integer bivariate coefficients')
            cp.append(trim([int(c) for c in p]))
        P[key] = cp
        derivative[key] = [add(scale(mul(a, cp[j+1]), j+1), mul(b, cp[j]), j-4) for j in range(4)]
        reduced[key] = [exact_divide(p, FACTOR) for p in derivative[key]]
        require(max(map(len, cp)) <= 45 and max(map(len, reduced[key])) <= 47, 'bivariate degree budgets')
    check_z, check_P = build_at_edge(8, edges, edge0, 5)
    require(check_z == add(a, b, 5), 'sixth partition specialization')
    for key, cp in P.items():
        recovered = ZERO
        for j, p in enumerate(cp):
            recovered = add(recovered, p, 5**j)
        require(recovered == check_P[key], 'unused sixth integer specialization')
        COUNTS['sixth_specialization_checks'] += 1
    group = []
    for axes in permutations(range(3)):
        for flip in range(8):
            pm = tuple(sum(((i >> axes[j]) & 1) << j for j in range(3)) ^ flip for i in range(8))
            if {pm[0], pm[1]} == {0, 1}:
                group.append(pm)
    require(len(group) == 4, 'edge stabilizer size')
    a4 = mul(mul(a, a), mul(a, a)); seen = set(); rows = []
    for key in sorted(P):
        if key in seen:
            continue
        orbit = sorted({tuple(sorted(pm[i] for i in key)) for pm in group}); seen.update(orbit)
        require(all(P[k] == P[key] and reduced[k] == reduced[key] for k in orbit), 'all orbit members')
        p0 = add(P[key][0], a4, -1) if len(set(key)) == 1 else P[key][0]
        base = transform(p0, 44)
        require(all(c >= 0 for c in base), 'deleted-edge all-source margin')
        mat = [[0]*4 for _ in range(47)]
        for j, p in enumerate(reduced[key]):
            for l, c in enumerate(transform(p, 46)):
                for k in range(j, 4):
                    mat[l][k] += c*comb(3-j, k-j)
        require(all(c >= 0 for row in mat for c in row), 'two-parameter derivative certificate')
        COUNTS['source_orbit_members'] += len(orbit)
        COUNTS['deletion_nonnegative_integers'] += len(base)
        COUNTS['derivative_nonnegative_integers'] += 4*len(mat)
        for u, y in [(Q(0),Q(0)), (Q(1,2),Q(2)), (Q(2),Q(1,3))]:
            tx, xx = u/(1+u), y/(1+y)
            lhs = sum(value(row, y)*u**i for i, row in enumerate(mat))
            rhs = (1+u)**46*(1+y)**3*sum(value(p, tx)*xx**j for j, p in enumerate(reduced[key]))
            require(lhs == rhs, 'independent two-variable Bernstein coordinate identity')
            COUNTS['coordinate_identity_checks'] += 1
        rows.append({'representative':key, 'orbit':orbit, 'P':P[key], 'Q_divided_by_factor':reduced[key],
                     'deletion_halfline':base, 'derivative_halfline':mat})
    require(len(seen) == 330 and len(rows) == 102, 'all source monomials and edge orbits')
    # The specified coefficient has an independent elementary spin interpretation.
    aa_bb = add(mul(a,a), mul(b,b), -1)
    z3 = [scale(mul(mul(a,a),a),1), scale(mul(mul(a,a),b),3),
          scale(mul(a,mul(b,b)),3), mul(mul(b,b),b)]
    expected = [scale(mul(aa_bb,p),4) for p in z3]
    require(derivative[(0,0,0,1)] == expected and derivative[(0,1,1,1)] == expected,
            'quantitative endpoint-source derivative bound')
    for i in range(8):
        require(all(not any(p) for p in derivative[(i,i,i,i)]), 'single-source margin constant')
    checks = []
    for t, x in [(Q(1,4),Q(2,3)), (Q(2,3),Q(1,5))]:
        ts = [x if e == edge0 else t for e in edges]
        independent = rational_coefficients(8, edges, ts)
        denominator = (value(a,t)+x*value(b,t))**4
        for key, cp in P.items():
            require(sum(value(p,t)*x**j for j,p in enumerate(cp)) == denominator*independent[key],
                    'independent rational spin/current quartic coefficient')
            COUNTS['independent_source_coefficients'] += 1
        checks.append({'t':str(t), 'x':str(x), 'all_source_coefficients':len(independent)})
    # Genuine nonbridge smaller graphs: complete current-law enumeration is separate.
    for n, es in [(3,[(0,1),(0,2),(1,2)]), (4,[(0,1),(1,2),(2,3),(0,3)])]:
        for x in [Q(0),Q(1,3),Q(3,4)]:
            t = Q(1,2); _, PP = build_at_edge(n, es, (0,1), x)
            zz, _ = build_at_edge(n, es, (0,1), x)
            weights = [Q(i % 3) for i in range(n)]; weights[0] = Q(1)
            computed = sum(value(p,t)*prod(weights[i] for i in key) for key,p in PP.items())/value(zz,t)**4
            actual = exact_scalar(n, es, [x if e == (0,1) else t for e in es], weights, True)
            require(computed == actual, 'mixed-edge polynomial vs independent current oracle')
    # Strong-edge contraction is computed as a separate seven-vertex graph.
    mapping = {0:0,1:0,**{i:i-1 for i in range(2,8)}}
    contracted = [(mapping[i],mapping[j]) for i,j in edges if (i,j) != edge0]
    for t in [Q(0),Q(1,4),Q(2,3)]:
        w = [Q(1),Q(2),Q(0),Q(3),Q(1),Q(0),Q(2),Q(1)]
        cw = [w[0]+w[1]]+w[2:]
        pred = sum(sum(value(p,t) for p in cp)*prod(w[i] for i in key) for key,cp in P.items())/(value(a,t)+value(b,t))**4
        require(pred == exact_scalar(7,contracted,[t]*11,cw), 'locked-edge contraction with merged source')
        COUNTS['locked_edge_checks'] += 1
    # This physical negative mixed coefficient prevents a graph-uniform coefficient argument.
    x = Q(1,4); mixed_derivative = -x/Q(64)+x**3/Q(8)
    require(mixed_derivative == -Q(1,512), 'negative seven-site path mixed derivative')
    path = [(i,i+1) for i in range(6)]; sample_mixed = []
    for node in range(5):
        xx = Q(node,5)
        ff = rational_coefficients(7,path,[xx if e == (1,2) else Q(1,2) for e in path])
        sample_mixed.append(ff[0,1,5,6])
        require(sample_mixed[-1] == -xx**2/Q(128)+xx**4/Q(32), 'independent physical path coefficient')
        COUNTS['independent_path_coefficients'] += 1
    # The deleted edge is a bridge: the previously derived denominator is one.
    # Five physical evaluations determine this degree-four source coefficient.
    yc = [sum(inv[j][i]*sample_mixed[i] for i in range(5)) for j in range(5)]
    require(5*sum(j*yc[j]*(5*x)**(j-1) for j in range(1,5)) == mixed_derivative,
            'physical interpolation confirms negative mixed derivative')
    certificate = {'date':'2026-10-06','variables':'t=u/(1+u), x=y/(1+y)',
                   'a':a,'b':b,'factor':FACTOR,'degree_t_P':44,'degree_t_reduced_Q':46,'degree_x_Q':3,
                   'stabilizer':group,'rows':rows,
                   'scope':'Free eight-vertex cube; eleven equal edge tangents t and distinguished edge x; all nonnegative sources. Not arbitrary exterior data.'}
    data = (json.dumps(certificate,indent=2,sort_keys=True)+'\n').encode()
    report = {'all_exact_checks_passed':True,'arithmetic':'Integer polynomial reconstruction and Bernstein coefficients; independent rational spin/current checks. No floating sign tests.',
              'counts':dict(sorted(COUNTS.items())), 'physical_coefficient_checks':checks,
              'negative_mixed_path_coefficient_at_1_4':str(mixed_derivative),
              'certificate_sha256':hashlib.sha256(data).hexdigest(),'certificate_bytes':len(data),
              'proof_sha256':hashlib.sha256((UNIT/'work/cube-loop-closure.md').read_bytes()).hexdigest(),
              'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              'scope':'All-source/all-(t,x) nonbridge edge response and diagonal margin for one distinguished cube edge. No arbitrary background edge monotonicity, exterior gluing, or completed CFT obligation.'}
    return report, data


if __name__ == '__main__':
    parser = argparse.ArgumentParser(); parser.add_argument('--certificate', type=Path); args = parser.parse_args()
    report, certificate = run()
    if args.certificate:
        args.certificate.write_bytes(certificate)
    print(json.dumps(report,indent=2,sort_keys=True))
