"""Exact finite geometry audit for work/lattice-continuity.md.

Run with uv run python check/lattice_continuity.py from this unit.
No sampled Ising correlations or numerical critical estimates are used.
"""

from fractions import Fraction as F
from itertools import combinations, product
from math import lcm
from pathlib import Path
import json
import random


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def normals():
    out = [tuple(int(i == j) for i in range(3)) for j in range(3)]
    for i, j in combinations(range(3), 2):
        for sign in (1, -1):
            v = [0, 0, 0]
            v[i], v[j] = 1, sign
            out.append(tuple(v))
    return out


def sep(x):
    return min(max(abs(a - b) for a, b in zip(x[i], x[j]))
               for i, j in combinations(range(len(x)), 2))


def cuts(x, lower):
    out = []
    for v in normals():
        p = [dot(v, y) for y in x]
        levels = sorted(set(p))
        for lo, hi in zip(levels, levels[1:]):
            if hi - lo >= lower:
                b = tuple(j for j, value in enumerate(p) if value >= hi)
                q = tuple(v if j in b else (0, 0, 0) for j in range(len(x)))
                out.append((v, b, q))
    return out


def gap(x, v, b):
    return min(dot(v, x[j]) for j in b) - max(
        dot(v, x[j]) for j in range(len(x)) if j not in b)


def add(x, q, t):
    return tuple(tuple(u + t * v for u, v in zip(a, b)) for a, b in zip(x, q))


def norm(x):
    return max(abs(t) for row in x for t in row)


def diff(x, y):
    return tuple(tuple(a - b for a, b in zip(r, s)) for r, s in zip(x, y))


def rank(rows):
    a = [list(map(F, row)) for row in rows]
    if not a:
        return 0
    r = 0
    for c in range(len(a[0])):
        pivot = next((j for j in range(r, len(a)) if a[j][c]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        p = a[r][c]
        a[r] = [t / p for t in a[r]]
        for j in range(len(a)):
            if j != r and a[j][c]:
                p = a[j][c]
                a[j] = [u - p * v for u, v in zip(a[j], a[r])]
        r += 1
        if r == len(a):
            break
    return r


def native_rank(x):
    rows = [tuple(t for p in q for t in p) for _, _, q in cuts(x, F(0))]
    for i in range(3):
        rows.append(tuple(int(j % 3 == i) for j in range(3 * len(x))))
    return rank(rows)


def audit(x, name):
    x = tuple(tuple(F(a) for a in row) for row in x)
    n = len(x)
    count = 3 * n * (n - 1) // 2
    rho = min(F(1), sep(x)) / 2
    gstar = rho / (4 * (n - 1))
    strong = cuts(x, gstar)
    m = len(strong)
    assert 0 < m <= 9 * (n - 1)
    small = [(i, j, k) for j, k in combinations(range(n), 2) for i in range(3)
             if abs(x[j][i] - x[k][i]) < rho / 4]
    forms = [[q[j][i] - q[k][i] for _, _, q in strong] for i, j, k in small]
    assert all(any(row) for row in forms)
    last = [max(j for j, a in enumerate(row) if a) for row in forms]
    coeff = []
    for ell in range(m):
        forbidden = set()
        for row, final in zip(forms, last):
            if final == ell:
                forbidden.add(-F(dot(row[:ell], coeff), row[ell]))
        coeff.append(next(c for c in range(count + 1) if c not in forbidden))
    assert all(dot(row, coeff) != 0 for row in forms)
    w = tuple(tuple(sum(c * q[j][i] for c, (_, _, q) in zip(coeff, strong))
                    for i in range(3)) for j in range(n))
    assert norm(w) <= m * count
    eps = rho / (4096 * max(1, m * count) * max(1, n - 1))
    beta = F(1, 4 * (count + 1))
    t = next(eps * (1 + F(k, count + 1)) for k in range(count + 1)
             if all(abs(z[j][i] - z[k2][i]) >= beta * eps
                    for z in [add(x, w, eps * (1 + F(k, count + 1)))]
                    for j, k2 in combinations(range(n), 2) for i in range(3)))
    den = lcm(*(a.denominator for row in x for a in row))
    need = F(256 * max(1, m) * (count + 1), 1) / (den * eps)
    fine = (need.numerator + need.denominator - 1) // need.denominator
    a = F(1, den * max(1, fine))
    assert all((u / a).denominator == 1 for row in x for u in row)
    y = tuple(tuple(u + a * ((j + i) % 3 - 1) for i, u in enumerate(row))
              for j, row in enumerate(x))
    assert sep(y) >= rho
    delta = norm(diff(x, y))
    xx, yy = x, y
    for c, (_, _, q) in zip(coeff, strong):
        steps = (t * c / a).__floor__()
        xx, yy = add(xx, q, a * steps), add(yy, q, a * steps)
        assert norm(diff(xx, x)) < rho / 8
        assert norm(diff(yy, y)) < rho / 8
        for v, b, _ in strong:
            assert gap(xx, v, b) >= gstar / 2
            assert gap(yy, v, b) >= gstar / 2
    # Every segment is affine, so its cut gaps are bounded by endpoint minima.
    # The uniform displacement ball controls all intermediate pair distances.
    assert diff(xx, yy) == diff(x, y)
    minproj = min(abs(z[j][i] - z[k][i]) for z in (xx, yy)
                  for j, k in combinations(range(n), 2) for i in range(3))
    assert minproj >= beta * eps / 2
    assert delta + a <= beta * eps / 16
    for i in range(3):
        order = sorted(range(n), key=lambda j: xx[j][i])
        assert order == sorted(range(n), key=lambda j: yy[j][i])
        suffix = []
        for k in range(n - 1):
            suffix.append(tuple(tuple(int(axis == i and j in order[k + 1:])
                                      for axis in range(3)) for j in range(n)))
        total = tuple(tuple(int(axis == i) for axis in range(3)) for _ in range(n))
        zero = tuple((0, 0, 0) for _ in range(n))
        for k, label in enumerate(order):
            left = total if k == 0 else suffix[k - 1]
            right = zero if k == n - 1 else suffix[k]
            unit = tuple(tuple(int(j == label and axis == i) for axis in range(3))
                         for j in range(n))
            assert diff(left, right) == unit
    return {'name': name, 'n': n, 'original_native_rank': native_rank(x),
            'strong_cuts': m, 'small_projection_conditions': len(small),
            'max_coefficient': max(coeff), 'max_allowed_coefficient': count,
            'endpoint_native_rank': native_rank(xx),
            'all_exact_assertions': True}


def main():
    cases = [('rectangle', [(2 * s, t, 0) for s, t in product((-1, 1), repeat=2)]),
             ('square', [(s, t, 0) for s, t in product((-1, 1), repeat=2)]),
             ('near_tie', [(0, 0, 0), (F(1, 1000000), 1, 0),
                           (2, 0, F(1, 1000000)), (2, 1, F(-1, 1000000))]),
             ('six_planar', [(s, t, 0) for s in (-1, 0, 1) for t in (-1, 1)]),
             ('eight_cube', list(product((0, 1), repeat=3)))]
    cube = list(product((0, 1), repeat=3))
    cases.extend((f'cube_four_{i}', x) for i, x in enumerate(combinations(cube, 4)))
    rng = random.Random(20261007)
    grid = list(product(range(-3, 4), repeat=3))
    for i in range(24):
        n = (4, 6)[i % 2]
        pts = rng.sample(grid, n)
        if i % 3:
            pts = [tuple(F(v) + F(rng.randrange(-2, 3), 100) for v in p) for p in pts]
        cases.append((f'rational_{i}', pts))
    results = [audit(x, name) for name, x in cases]
    assert results[0]['original_native_rank'] == 11
    assert all(r['endpoint_native_rank'] == 3 * r['n'] for r in results)
    output = {'date': '2026-10-07', 'scope': 'Exact finite geometry only; no critical Ising estimate',
              'seed': 20261007, 'case_count': len(results),
              'checks': ['strong cuts detect every small projection condition',
                         'bounded greedy integer coefficients',
                         'finite candidate times avoid all small endpoint gaps',
                         'shared rounded paths preserve old strong gaps',
                         'two endpoints stay in the same coordinate chamber',
                         'coordinate suffix decomposition is an integer identity'],
              'cases': results}
    path = Path(__file__).with_suffix('.json')
    path.write_text(json.dumps(output, indent=2, ensure_ascii=False) + '\n')
    print(json.dumps({'case_count': len(results), 'all_exact_assertions': True,
                      'output': str(path)}, ensure_ascii=False))


if __name__ == '__main__':
    main()
