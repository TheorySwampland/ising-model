"""Exact finite checks for quadratic overlap covariance and noisy prediction.

Run with uv run --offline python checks/check_quadratic_overlap_information.py.
Finite tests supplement the dimension-free proof; no full even-gap certification.
"""
from __future__ import annotations
import argparse
import hashlib
import itertools
import json
import math
import random
from fractions import Fraction as Q
from pathlib import Path


def ising(n, edges, t):
    result = {}
    for x in itertools.product((-1, 1), repeat=n):
        p = Q(1)
        for (i, j), a in zip(edges, t):
            p *= 1 + a*x[i]*x[j]
        result[x] = p
    z = sum(result.values(), Q(0))
    return {x: p/z for x, p in result.items()}


def moments(p):
    n = len(next(iter(p)))
    ans = {}
    for mask in range(1 << n):
        ans[mask] = sum((prob * product(x[i] for i in range(n) if mask >> i & 1)
                         for x, prob in p.items()), Q(0))
    return lambda *indices: ans[xor(indices)]


def xor(indices):
    ans = 0
    for i in indices:
        ans ^= 1 << i
    return ans


def product(seq):
    ans = Q(1)
    for x in seq:
        ans *= x
    return ans


def psd(a):
    """Exact symmetric Schur elimination, including singular pivots."""
    a = [list(row) for row in a]
    n = len(a)
    assert all(a[i][j] == a[j][i] for i in range(n) for j in range(n))
    for k in range(n):
        if a[k][k] < 0:
            return False
        if a[k][k] == 0:
            if any(a[k][j] != 0 for j in range(k+1, n)):
                return False
            continue
        pivot = a[k][k]
        for i in range(k+1, n):
            for j in range(i, n):
                a[i][j] -= a[i][k]*a[k][j]/pivot
                a[j][i] = a[i][j]
    return True


def solve(a, b):
    a = [list(row)+[v] for row, v in zip(a, b)]
    n = len(b)
    for k in range(n):
        row = next(i for i in range(k, n) if a[i][k])
        a[k], a[row] = a[row], a[k]
        pivot = a[k][k]
        a[k] = [v/pivot for v in a[k]]
        for i in range(n):
            if i != k:
                factor = a[i][k]
                a[i] = [v-factor*u for v, u in zip(a[i], a[k])]
    return [row[-1] for row in a]


def dot(x, y):
    return sum((a*b for a, b in zip(x, y)), Q(0))


def mv(a, x):
    return [dot(row, x) for row in a]


def quadratic(a, x):
    return dot(x, mv(a, x))


def rayleigh_lower(c):
    # A rational LOWER bound on ||C||. Tests with this RHS are stronger.
    x = [Q(1)]*len(c)
    for _ in range(3):
        x = mv(c, x)
    return dot(x, mv(c, x))/dot(x, x)


def poly_add(*terms):
    out = {}
    for poly, factor in terms:
        for key, value in poly.items():
            out[key] = out.get(key, Q(0))+factor*value
    return {key: value for key, value in out.items() if value}


def poly_mul(p, q):
    out = {}
    for a, x in p.items():
        for b, y in q.items():
            key = tuple(i+j for i,j in zip(a,b))
            out[key] = out.get(key, Q(0))+x*y
    return {key: value for key, value in out.items() if value}


def gaussian_integral(poly):
    def moment(k):
        return 0 if k % 2 else product(range(1,k,2))
    return sum((v*product(moment(k) for k in key) for key,v in poly.items()), Q(0))


def hermite_density(n, degree, value):
    # E[value-weighted X^alpha] He_alpha(y)/alpha!, summed at a fixed degree.
    univariate = ({0:1}, {1:1}, {2:1,0:-1}, {3:1,1:-3}, {4:1,2:-6,0:3})
    out = {}
    for indices in itertools.combinations_with_replacement(range(n), degree):
        alpha = [indices.count(i) for i in range(n)]
        coefficient = value(indices)/product(math.factorial(k) for k in alpha)
        for choices in itertools.product(*(univariate[k].items() for k in alpha)):
            key = tuple(j for j,_ in choices)
            weight = product(v for _,v in choices)
            out[key] = out.get(key,Q(0))+coefficient*weight
    return {key:v for key,v in out.items() if v}


def taylor_certificate(n, p, mom, M, V, c, pairs, k, d):
    def source(indices):
        return sum((pr*(M[x]**2-V)*product(x[i] for i in indices) for x,pr in p.items()),Q(0))*mom(*indices)
    n2 = hermite_density(n,2,source)
    n4 = hermite_density(n,4,source)
    p2 = hermite_density(n,2,lambda ii:mom(*ii)**2)
    p4 = hermite_density(n,4,lambda ii:mom(*ii)**2)
    # N^2/P integrated against a standard Gaussian, retaining s^4.
    # The absent 2<N2,N6> term is zero by Hermite orthogonality.
    c4_full = gaussian_integral(poly_add(
        (poly_mul(n4,n4),Q(1)),
        (poly_mul(poly_mul(n2,n4),p2),Q(-2)),
        (poly_mul(poly_mul(n2,n2),poly_add((poly_mul(p2,p2),Q(1)),(p4,Q(-1)))),Q(1))))
    gram0 = [Q(2) if i==j else Q(1) for i,j in pairs]
    gram1 = [[(i==a)*c[j][b]+(i==b)*c[j][a]+(j==a)*c[i][b]+(j==b)*c[i][a]
              for a,b in pairs] for i,j in pairs]
    x = [v/z for v,z in zip(d,gram0)]
    z = mv(gram1,x)
    c4_quadratic = sum((v*v/a for v,a in zip(z,gram0)),Q(0))-quadratic(k,x)
    c3_full = -gaussian_integral(poly_mul(poly_mul(n2,n2),p2))
    assert c3_full == -quadratic(gram1,x)
    assert gaussian_integral(poly_mul(n2,n2)) == dot(d,x)
    # Independent tensor expression for the genuine fourth-Hermite remainder.
    dn = [[source((i,j)) for j in range(n)] for i in range(n)]
    norm2 = Q(0)
    for i,j,a,b in itertools.product(range(n), repeat=4):
        gamma = source((i,j,a,b))-(dn[i][j]*c[a][b]+dn[i][a]*c[j][b]+dn[i][b]*c[j][a]
                                   +dn[j][a]*c[i][b]+dn[j][b]*c[i][a]+dn[a][b]*c[i][j])
        norm2 += gamma*gamma
    assert c4_full-c4_quadratic == norm2/24
    return norm2/24


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--write-results', type=Path)
    args = parser.parse_args()
    rng = random.Random(20261003)
    graphs = [
        (1, [], [], [Q(1)]),
        (2, [(0, 1)], [Q(1, 2)], [Q(1), Q(2)]),
        (3, [(0, 1), (1, 2)], [Q(0), Q(3, 4)], [Q(1), Q(0), Q(2)]),
        (4, [(0, 1), (1, 2), (2, 3), (3, 0)], [Q(1, 3)]*4, [Q(1), Q(2), Q(1), Q(0)]),
        (5, [(0, i) for i in range(1, 5)], [Q(1, 2), Q(1, 5), Q(4, 5), Q(2, 3)], [Q(2), Q(1), Q(0), Q(1), Q(3)]),
        (6, [(0, 1), (1, 2), (3, 4), (4, 5), (0, 3), (1, 4), (2, 5)], [Q(1, 4)]*7, [Q(1), Q(0), Q(2), Q(1), Q(0), Q(3)]),
        (4, list(itertools.combinations(range(4), 2)), [Q(2, 3)]*6, [Q(1)]*4),
        (4, [(0, 1), (2, 3)], [Q(1, 3), Q(2, 3)], [Q(1), Q(2), Q(3), Q(1)])]
    counts = dict(models=0, all_index_pairing_checks=0, full_replica_covariance_tables=0,
                  covariance_operator_psd_checks=0, signed_quadratic_forms=0,
                  quadratic_gap_psd_checks=0, exact_quadratic_regressions=0,
                  heterogeneous_psd_checks=0, gaussian_noise_moment_checks=0,
                  proper_marginal_regressions=0,
                  nonquadratic_taylor_certificates=0)
    records = []
    for n, edges, t, w in graphs:
        p = ising(n, edges, t)
        mom = moments(p)
        g = [[mom(i, j) for j in range(n)] for i in range(n)]
        c = [[v*v for v in row] for row in g]
        lo, hi = rayleigh_lower(c), max(map(sum, c))
        pairs = list(itertools.combinations_with_replacement(range(n), 2))
        m = len(pairs)
        k = [[mom(i, j, a, b)**2-c[i][j]*c[a][b] for a, b in pairs] for i, j in pairs]
        metric = [Q(1) if i == j else Q(1, 2) for i, j in pairs]
        for i, j, a, b in itertools.product(range(n), repeat=4):
            x, y, z = g[i][j]*g[a][b], g[i][a]*g[j][b], g[i][b]*g[j][a]
            assert x <= mom(i, j, a, b) <= x+y+z
            assert 0 <= mom(i, j, a, b)**2-x*x <= y*y+z*z+2*y*z+2*x*y+2*x*z
            counts['all_index_pairing_checks'] += 1
        if n <= 4:
            direct = [[Q(0) for _ in pairs] for _ in pairs]
            for x, px in p.items():
                for y, py in p.items():
                    r = [xx*yy for xx, yy in zip(x, y)]
                    a = [r[i]*r[j]-c[i][j] for i, j in pairs]
                    for u in range(m):
                        for v in range(m):
                            direct[u][v] += px*py*a[u]*a[v]
            assert direct == k
            counts['full_replica_covariance_tables'] += 1
        assert psd([[8*lo*lo*metric[i]*(i == j)-k[i][j] for j in range(m)] for i in range(m)])
        counts['covariance_operator_psd_checks'] += 1
        M = {x: dot(w, x) for x in p}
        V = sum((p[x]*M[x]**2 for x in p), Q(0))
        F = [sum((p[x]*M[x]*x[i] for x in p), Q(0)) for i in range(n)]
        A = sum((v**4 for v in F), Q(0))
        d = []
        for i, j in pairs:
            kk = sum((p[x]*M[x]**2*x[i]*x[j] for x in p), Q(0))-V*g[i][j]
            assert 0 <= kk <= 2*F[i]*F[j]
            d.append(g[i][j]*kk)
        assert sum((d[u]**2/metric[u] for u in range(m)), Q(0)) <= 4*lo*A
        if n <= 4:
            assert taylor_certificate(n,p,mom,M,V,c,pairs,k,d) >= 0
            counts['nonquadratic_taylor_certificates'] += 1
        for _ in range(8):
            a = [Q(rng.randrange(-4, 5), 3) for _ in pairs]
            assert quadratic(k, a) <= 8*lo*lo*sum((metric[i]*a[i]**2 for i in range(m)), Q(0))
            counts['signed_quadratic_forms'] += 1
        for alpha in (Q(0), Q(1, 16), Q(1, 4), Q(1, 2)):
            s = alpha/hi
            S, E = [], []
            for u, (i, j) in enumerate(pairs):
                sr, er = [], []
                for v, (a, b) in enumerate(pairs):
                    base = Q((i == a)*(j == b)+(i == b)*(j == a))
                    cross = (i == a)*c[j][b]+(i == b)*c[j][a]+(j == a)*c[i][b]+(j == b)*c[i][a]
                    sr.append(base+s*cross+s*s*k[u][v])
                    er.append(2*base+s*cross)
                S.append(sr); E.append(er)
            q = s*lo
            gamma = 2*(1+q)/(1+2*q+4*q*q)
            assert psd([[E[i][j]-gamma*S[i][j] for j in range(m)] for i in range(m)])
            counts['quadratic_gap_psd_checks'] += 1
            b = [s*v for v in d]
            info = dot(b, solve(S, b))
            assert 0 <= info <= 2*s*s*lo*A
            counts['exact_quadratic_regressions'] += 1
            if alpha == Q(1, 4):
                records.append(dict(vertices=n, s=str(s), B_lower=str(lo), B_upper=str(hi),
                                    quadratic_information=str(info), certified_upper=str(2*s*s*lo*A)))
            # Compare indexed Wick contractions with independent matrix trace formulas.
            for _ in range(2):
                aa = [[Q(0) for _ in range(n)] for _ in range(n)]
                for u, (i,j) in enumerate(pairs):
                    value = Q(rng.randrange(-3,4),2)
                    aa[i][j] = aa[j][i] = value
                v = [aa[i][j] if i==j else 2*aa[i][j] for i,j in pairs]
                a2 = sum((value*value for row in aa for value in row), Q(0))
                tr = sum((aa[i][j]*aa[j][a]*c[a][i] for i,j,a in itertools.product(range(n), repeat=3)), Q(0))
                assert quadratic(S,v)==2*a2+4*s*tr+s*s*quadratic(k,v)
                assert quadratic(E,v)==4*a2+4*s*tr
                counts['gaussian_noise_moment_checks'] += 1
        # Restrict observations without removing source-bearing vertices from the model.
        if n >= 3:
            for selected in (tuple(range(0, n, 2)), (0, n-1)):
                cp = [[c[i][j] for j in selected] for i in selected]
                lower, upper = rayleigh_lower(cp), max(map(sum, cp))
                sp = Q(1, 4)/upper
                pp = list(itertools.combinations_with_replacement(selected, 2))
                ap = sum((F[i]**4 for i in selected), Q(0))
                covariance = []
                gram = []
                for i,j in pp:
                    li = sum((p[x]*M[x]**2*x[i]*x[j] for x in p), Q(0))-V*g[i][j]
                    covariance.append(sp*g[i][j]*li)
                    row = []
                    for a,b in pp:
                        base = Q((i==a)*(j==b)+(i==b)*(j==a))
                        cross = (i==a)*c[j][b]+(i==b)*c[j][a]+(j==a)*c[i][b]+(j==b)*c[i][a]
                        higher = mom(i,j,a,b)**2-c[i][j]*c[a][b]
                        row.append(base+sp*cross+sp*sp*higher)
                    gram.append(row)
                exact_info = dot(covariance, solve(gram, covariance))
                assert 0 <= exact_info <= 2*sp*sp*lower*ap
                counts['proper_marginal_regressions'] += 1
        # Nonnegative heterogeneous amplitudes, including absent observations.
        amplitudes = [Q(0) if i==0 and n>1 else Q(i+1, n) for i in range(n)]
        cw = [[amplitudes[i]*amplitudes[j]*c[i][j] for j in range(n)] for i in range(n)]
        bl = rayleigh_lower(cw)
        scale = [amplitudes[i]*amplitudes[j] for i,j in pairs]
        kw = [[scale[i]*scale[j]*k[i][j] for j in range(m)] for i in range(m)]
        assert psd([[8*bl*bl*metric[i]*(i==j)-kw[i][j] for j in range(m)] for i in range(m)])
        counts['heterogeneous_psd_checks'] += 1
        counts['models'] += 1
    # Exact alpha=1/4 residual coefficient and source-free edge cases.
    assert Q(1,4)/(1+Q(1,4))-2*Q(1,4)**2==Q(3,40)
    assert 2*(1+Q(1,4))/(1+2*Q(1,4)+4*Q(1,4)**2)==Q(10,7)
    report = dict(arithmetic='Exact Fraction enumeration, Schur elimination and regression; no numerical eigenvalue tolerance.',
                  **counts, regression_examples=records, all_checks_passed=True,
                  scope='Universal conclusions rest on the written matrix proof. The full even spectral gap and the critical continuum target are not certified.',
                  script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    text=json.dumps(report,indent=2)+'\n';print(text,end='')
    if args.write_results:
        args.write_results.parent.mkdir(parents=True,exist_ok=True)
        args.write_results.write_text(text)

if __name__=='__main__':
    main()
