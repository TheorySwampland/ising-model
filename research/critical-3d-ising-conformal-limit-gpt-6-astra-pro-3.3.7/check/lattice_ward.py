"""Exact new algebra checks for lattice-ward.md; no stochastic simulation."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path
import json

ZERO = (0, 0, 0)
N3 = tuple(tuple(s if k == j else 0 for k in range(3))
           for j in range(3) for s in (-1, 1))


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def tanh_multiple(q, n):
    if n < 0:
        return -tanh_multiple(q, -n)
    t = Q(0)
    for _ in range(n):
        t = (t + q) / (1 + t * q)
    return t


def multiply(p, r):
    out = defaultdict(Q)
    for a, c in p.items():
        for b, d in r.items():
            out[a ^ b] += c * d
    return {a: c for a, c in out.items() if c}


def score_poly(q):
    C = (1 + q*q) / (1 - q*q)
    t = 2*q / (1 + q*q)
    out = defaultdict(Q)
    out[frozenset([ZERO])] = Q(1, 2)
    for n in range(7):
        for B in combinations(N3, n):
            S = frozenset(B)
            if n % 2 == 0:
                S = S | {ZERO}
            out[S] += C**6 * (-t)**n / 2
    return {a: c for a, c in out.items() if c}


def evaluate(p, sigma):
    return sum(c * prod_spin(B, sigma) for B, c in p.items())


def prod_spin(B, sigma):
    v = 1
    for x in B:
        v *= sigma[x]
    return v


def orbit(B):
    if not B:
        return ()
    a = min(B)
    return tuple(sorted(tuple(x[k] - a[k] for k in range(3)) for x in B))


def orbit_sum(p):
    out = defaultdict(Q)
    for B, c in p.items():
        out[orbit(B)] += c
    return {B: c for B, c in out.items() if c}


def rank(rows):
    rows = [list(row) for row in rows]
    if not rows:
        return 0
    r = 0
    for j in range(len(rows[0])):
        pivot = next((i for i in range(r, len(rows)) if rows[i][j]), None)
        if pivot is None:
            continue
        rows[r], rows[pivot] = rows[pivot], rows[r]
        d = rows[r][j]
        rows[r] = [x/d for x in rows[r]]
        for i in range(r+1, len(rows)):
            if rows[i][j]:
                d = rows[i][j]
                rows[i] = [x-d*y for x, y in zip(rows[i], rows[r])]
        r += 1
    return r


def torus_witness(q, L):
    spins = {x: 1 for x in product(range(L), repeat=3)}
    for x in [(1, 0, 0), (0, 1, 0), (0, L-1, 0)]:
        spins[x] = -1
    score = Q(0)
    raw = Q(0)
    count = Counter()
    for x, sx in spins.items():
        n = [spins[tuple((x[k] + z[k]) % L for k in range(3))] for z in N3]
        A = Q(n[1] - n[0], 2)
        if A:
            count[(sx, sum(n[2:]))] += A
        m = tanh_multiple(q, sum(n))
        score += A * (sx-m) / (1-m*m)
        raw += A * (sx-m)
    return score, raw, {str(k): str(v) for k, v in count.items() if v}


def main():
    params = [Q(1, 3), Q(1, 2), Q(2, 3)]
    score_cases = 0
    rho_cases = 0
    witness = []
    for q in params:
        poly = score_poly(q)
        C = (1+q*q)/(1-q*q)
        t = 2*q/(1+q*q)
        for signs in product((-1, 1), repeat=7):
            sigma = dict(zip((ZERO,) + N3, signs))
            m = tanh_multiple(q, sum(sigma[x] for x in N3))
            exact = (sigma[ZERO]-m)/(1-m*m)
            assert evaluate(poly, sigma) == exact
            score_cases += 1
            for j in range(3):
                minus, plus = N3[2*j:2*j+2]
                A = Q(sigma[plus]-sigma[minus], 2)
                transverse = [x for x in N3 if x not in (minus, plus)]
                v = tanh_multiple(q, sum(sigma[x] for x in transverse))
                rhs = A * (sigma[ZERO]-v)/(1-v*v)
                assert A*exact == rhs
                rho_cases += 1
        S = frozenset([ZERO] + list(N3))
        assert poly[S] == C**6*t**6/2
        for L in (6, 8):
            sc, raw, counts = torus_witness(q, L)
            e4 = ((1-q)/(1+q))**2
            a3 = (tanh_multiple(q, 4)-2*tanh_multiple(q, 2))/8
            assert sc == -(1-e4)**2/2
            assert raw == 8*a3
            assert counts == {"(1, 0)": "-1", "(1, 2)": "2", "(1, 4)": "-1"}
            witness.append({"tanh_beta": str(q), "side": L, "score_sum": str(sc),
                            "raw_sum": str(raw), "signed_count": counts})
    q = Q(1, 2)
    p = score_poly(q)
    support = sorted(x for x in product(range(-2, 3), repeat=3) if sum(map(abs, x)) <= 2)
    bases = [frozenset()] + [frozenset([x]) for x in support]
    columns = [orbit_sum(multiply(p, {B: Q(1)})) for B in bases]
    keys = sorted(set().union(*(c.keys() for c in columns)))
    affine_rank = rank([[c.get(k, Q(0)) for c in columns] for k in keys])
    assert affine_rank == len(bases) == 26
    N2 = tuple(x for x in N3 if x[2] == 0)
    m2 = defaultdict(Q)
    for n in range(5):
        for B in combinations(N2, n):
            coeff = Q(0)
            for signs in product((-1, 1), repeat=4):
                sigma = dict(zip(N2, signs))
                coeff += tanh_multiple(q, sum(signs)) * prod_spin(B, sigma) / 16
            if coeff:
                m2[frozenset(B)] = coeff
    f2 = defaultdict(Q, {frozenset([ZERO]): Q(1)})
    for B, c in m2.items():
        f2[B] -= c
    A1 = {frozenset([(1, 0, 0)]): Q(1, 2),
          frozenset([(-1, 0, 0)]): -Q(1, 2)}
    assert orbit_sum(multiply(f2, A1)) == {}
    result = {
        "status": "PASS",
        "scope": "Exact new score expansion, rho transverse reduction, orbit-rank sample, periodic witness; not the general proof or an asymptotic test.",
        "score_configurations": score_cases,
        "rho_direction_configurations": rho_cases,
        "finite_affine_source_basis": len(bases),
        "orbit_rows": len(keys),
        "exact_orbit_rank": affine_rank,
        "two_dimensional_uncorrected_orbit_cancellation": True,
        "periodic_witness": witness,
    }
    destination = Path(__file__).with_suffix(".json")
    destination.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({k: v for k, v in result.items() if k != "periodic_witness"}, ensure_ascii=False))


if __name__ == "__main__":
    main()

