"""Exact finite checks for the overlap determinant/stability theorem.

Run with uv run --offline python checks/check_overlap_determinant.py.
These checks supplement the analytic proof; no numerical eigensolver is used.
"""
from __future__ import annotations
import argparse
import hashlib
import itertools
import json
import random
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path


def eye(n):
    return [[Q(i == j) for j in range(n)] for i in range(n)]


def add(a, b, scale=Q(1)):
    return [[x + scale*y for x, y in zip(r, s)] for r, s in zip(a, b)]


def mul(a, b):
    return [[sum((a[i][k]*b[k][j] for k in range(len(b))), Q(0))
             for j in range(len(b[0]))] for i in range(len(a))]


def scale(a, x):
    return [[x*y for y in r] for r in a]


def schur(a, b):
    return [[x*y for x, y in zip(r, s)] for r, s in zip(a, b)]


def quad(a, v):
    return sum((v[i]*a[i][j]*v[j] for i in range(len(v))
                for j in range(len(v))), Q(0))


def inverse(a):
    n = len(a)
    b = [list(row)+e for row, e in zip(a, eye(n))]
    for i in range(n):
        p = next((j for j in range(i, n) if b[j][i]), None)
        if p is None:
            raise ValueError('Singular matrix')
        b[i], b[p] = b[p], b[i]
        t = b[i][i]
        b[i] = [x/t for x in b[i]]
        for j in range(n):
            if j != i:
                t = b[j][i]
                b[j] = [x-t*y for x, y in zip(b[j], b[i])]
    return [row[n:] for row in b]


def determinant(a):
    a = [list(r) for r in a]
    result = Q(1)
    for i in range(len(a)):
        p = next((j for j in range(i, len(a)) if a[j][i]), None)
        if p is None:
            return Q(0)
        if i != p:
            a[i], a[p] = a[p], a[i]
            result = -result
        d = a[i][i]
        result *= d
        for j in range(i+1, len(a)):
            r = a[j][i]/d
            for k in range(i+1, len(a)):
                a[j][k] -= r*a[i][k]
    return result


def assert_psd(a):
    a = [list(r) for r in a]
    n = len(a)
    assert all(a[i][j] == a[j][i] for i in range(n) for j in range(n))
    for i in range(n):
        assert a[i][i] >= 0
        if not a[i][i]:
            assert all(a[i][j] == 0 for j in range(i+1, n))
            continue
        for j in range(i+1, n):
            for k in range(j, n):
                a[j][k] -= a[i][j]*a[i][k]/a[i][i]
                a[k][j] = a[j][k]


def fwht(a):
    a = list(a)
    h = 1
    while h < len(a):
        for i in range(0, len(a), 2*h):
            for j in range(i, i+h):
                x, y = a[j], a[j+h]
                a[j], a[j+h] = x+y, x-y
        h *= 2
    return a


def spins(n):
    return [tuple(1-2*((x >> i) & 1) for i in range(n)) for x in range(1 << n)]


def ising(n, edges, t):
    states = spins(n)
    weights = []
    for s in states:
        mass = Q(1)
        for (i, j), te in zip(edges, t):
            mass *= 1+te*s[i]*s[j]
        weights.append(mass)
    z = sum(weights, Q(0))
    return states, [w/z for w in weights]


def covariance(states, weights):
    n = len(states[0])
    z = sum(weights, Q(0))
    p = [w/z for w in weights]
    m = [sum((w*s[i] for s, w in zip(states, p)), Q(0)) for i in range(n)]
    return [[sum((w*s[i]*s[j] for s, w in zip(states, p)), Q(0))-m[i]*m[j]
             for j in range(n)] for i in range(n)]


def cmul(a, b):
    return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--write-results', type=Path)
    args = parser.parse_args()
    rng = random.Random(20261003)
    cube = [(i, j) for i in range(8) for j in range(i+1, 8) if (i ^ j) in (1, 2, 4)]
    graphs = [(1, [], []), (2, [(0, 1)], [Q(1, 2)]),
              (4, [(0, 1), (1, 2), (2, 3)], [Q(0), Q(4, 5), Q(1, 3)]),
              (5, [(0, i) for i in range(1, 5)], [Q(1, 2)]*4),
              (4, [(0, 1), (1, 2), (2, 3), (3, 0)], [Q(1, 3)]*4),
              (6, [(0, 1), (1, 2), (3, 4), (4, 5), (0, 3), (1, 4), (2, 5)], [Q(1, 5)]*7),
              (8, cube, [Q(1, 5)]*len(cube))]
    counts = dict(overlap_tables=0, direct_replica_tables=0, repeated_wick_lists=0,
                  rational_field_covariances=0, gaussian_block_certificates=0,
                  raw_moment_comparisons=0, complex_zero_free_tests=0)
    for n, edges, t in graphs:
        xs, p = ising(n, edges, t)
        moments = fwht(p)
        rho = [x/Q(len(p)) for x in fwht([m*m for m in moments])]
        assert min(rho) >= 0 and sum(rho, Q(0)) == 1
        G = [[moments[(1 << i) ^ (1 << j)] for j in range(n)] for i in range(n)]
        C = schur(G, G)
        assert covariance(xs, rho) == C
        counts['overlap_tables'] += 1
        if n <= 5:
            direct = [Q(0)]*len(p)
            for i, a in enumerate(p):
                for j, b in enumerate(p):
                    direct[i ^ j] += a*b
            assert direct == rho
            counts['direct_replica_tables'] += 1
        @lru_cache(None)
        def wick(labels):
            if not labels:
                return Q(1)
            i, rest = labels[0], labels[1:]
            return sum((G[i][j]*wick(rest[:k]+rest[k+1:]) for k, j in enumerate(rest)), Q(0))
        for size in [2, 4, 6, 8]:
            for _ in range(8):
                labels = tuple(sorted(rng.randrange(n) for _ in range(size)))
                mask = 0
                for i in labels:
                    mask ^= 1 << i
                assert 0 <= moments[mask] <= wick(labels)
                assert moments[mask]**2 <= wick(labels)**2
                counts['repeated_wick_lists'] += 1
        b = max(sum(row, Q(0)) for row in C)
        invG = inverse(G)
        for k in range(6):
            u = [Q(rng.choice([-2, -1, 0, 1, 2]), 20*n) for _ in range(n)]
            if k == 0:
                u = [Q(1, 10*n)]*n
            a = [abs(x)/(1-x*x) for x in u]  # rigorous upper bound on |atanh u|
            T = quad(C, a)
            assert T <= Q(1, 4)
            H = [[a[i] if i == j else Q(0) for j in range(n)] for i in range(n)]
            plus = inverse(add(invG, H, Q(-1)))
            minus = inverse(add(invG, H))
            P = scale(add(plus, minus), Q(1, 2))
            R = scale(add(plus, minus, Q(-1)), Q(1, 2))
            assert mul(add(invG, H, Q(-1)), add(P, R)) == eye(n)
            assert mul(add(invG, H), add(P, R, Q(-1))) == eye(n)
            c = 1/(1-T)
            assert_psd(add(scale(G, c), P, Q(-1)))
            assert_psd(add(scale(mul(mul(G, H), G), c), R, Q(-1)))
            assert_psd(add(scale(C, c*c), schur(P, P), Q(-1)))
            assert_psd(add(scale(C, T*c*c), schur(R, R), Q(-1)))
            d = [R[i][i] for i in range(n)]
            raw = add(add(schur(P, P), schur(R, R)), [[x*y for y in d] for x in d])
            assert_psd(add(scale(eye(n), b*c*c*(1+2*T)), raw, Q(-1)))
            GH = mul(G, H)
            det = determinant(add(eye(n), mul(GH, GH), Q(-1)))
            assert det >= 1-T > 0
            counts['gaussian_block_certificates'] += 1
            weighted = []
            cosine_square = Q(1)
            for x in u:
                cosine_square *= 1-x*x
            for s, prob in zip(xs, rho):
                mass = prob
                for si, ui in zip(s, u):
                    mass *= 1+si*ui
                weighted.append(mass)
            z = sum(weighted, Q(0))
            assert z*z/cosine_square <= 1/det
            covh = covariance(xs, weighted)
            assert_psd(add(scale(eye(n), 4*b), covh, Q(-1)))
            rational_factor = (1+2*T)/(1-T)**3
            assert_psd(add(scale(eye(n), b*rational_factor), covh, Q(-1)))
            counts['rational_field_covariances'] += 1
            for _ in range(4):
                v = [Q(rng.randrange(-3, 4)) for _ in range(n)]
                raw_ising = sum((mass*sum((vi*si for vi, si in zip(v, s)), Q(0))**2
                                 for s, mass in zip(xs, weighted)), Q(0))
                upper = quad(raw, list(map(abs, v)))
                assert raw_ising**2/cosine_square <= upper**2/det
                counts['raw_moment_comparisons'] += 1
        for sign in [-1, 1]:
            q = [Q(sign if i % 2 else 1, n+3) for i in range(n)]
            assert quad(C, list(map(abs, q))) < Q(3, 4)
            value = (Q(0), Q(0))
            for s, prob in zip(xs, rho):
                w = (prob, Q(0))
                for qi, si in zip(q, s):
                    w = cmul(w, (Q(1), qi*si))
                value = value[0]+w[0], value[1]+w[1]
            assert value[1] == 0 and value[0] > 0
            counts['complex_zero_free_tests'] += 1
    # Signed Wick-polynomial domination is false; absolute coefficients are necessary.
    xs, p = ising(2, [(0, 1)], [Q(1, 2)])
    var = sum((mass*(s[0]-s[1])**2 for s, mass in zip(xs, p)), Q(0))
    fourth = sum((mass*(s[0]-s[1])**4 for s, mass in zip(xs, p)), Q(0))
    assert fourth == 4 and var == 1 and fourth > 3*var*var
    report = {'arithmetic': 'Exact Fraction and integer arithmetic; no numerical eigenvalues or Gaussian quadrature.',
              **counts, 'signed_polynomial_guard': {'fourth': str(fourth), 'Wick_value': str(3*var*var)},
              'all_checks_passed': True,
              'scope': 'Finite regression certificates only; the universal real/complex field statements rest on the written moment and Gaussian-majorant proof.',
              'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    text = json.dumps(report, indent=2)+'\n'
    print(text, end='')
    if args.write_results:
        args.write_results.parent.mkdir(parents=True, exist_ok=True)
        args.write_results.write_text(text)


if __name__ == '__main__':
    main()
