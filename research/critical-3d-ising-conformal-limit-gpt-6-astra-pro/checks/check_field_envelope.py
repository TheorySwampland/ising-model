"""Exact regression checks for field envelopes and full-posterior slack.

Run from this research unit: uv run --offline python checks/check_field_envelope.py
Finite regression is not a proof of the universal DSS/GKS inputs or a scaling limit.
"""
from __future__ import annotations

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
import hashlib
import json
from math import gcd, lcm, prod
from pathlib import Path

UNIT = Path(__file__).resolve().parents[1]
COUNTS: Counter = Counter()


def require(ok: bool, message: str) -> None:
    if not ok:
        raise AssertionError(message)


def subset(*indices: int) -> int:
    out = 0
    for i in indices:
        out ^= 1 << i
    return out


class Law:
    """All multiplicities are summed through exact finite spin weights."""
    def __init__(self, n: int, edges: list, ts: list, rs: list | None = None):
        rs = [Q(0)] * n if rs is None else rs
        require(n >= 1 and len(edges) == len(ts) and len(rs) == n, 'input sizes')
        require(all(0 <= t < 1 for t in ts), 'finite ferromagnetic bonds')
        require(all(-1 <= r <= 1 for r in rs), 'real fields or pins')
        spins = [tuple(1 - 2 * ((a >> i) & 1) for i in range(n)) for a in range(1 << n)]
        weights = [prod(t.denominator + t.numerator * s[i] * s[j] for (i, j), t in zip(edges, ts))
                   * prod(r.denominator + r.numerator * s[i] for i, r in enumerate(rs)) for s in spins]
        self.load(n, spins, weights)

    def load(self, n: int, spins: list, weights: list) -> None:
        self.n, self.spins, self.weights = n, spins, weights
        self.z = sum(weights)
        require(self.z > 0, 'positive partition sum')
        raw = list(weights)
        step = 1
        while step < len(raw):
            for start in range(0, len(raw), 2 * step):
                for k in range(step):
                    a, b = raw[start+k], raw[start+k+step]
                    raw[start+k], raw[start+k+step] = a+b, a-b
            step *= 2
        self.raw = [Q(x, self.z) for x in raw]
        self.mean = [self.moment(i) for i in range(n)]
        self.C = [[self.moment(i, j) - self.mean[i] * self.mean[j] for j in range(n)] for i in range(n)]

    def moment(self, *indices: int) -> Q:
        return self.raw[subset(*indices)]

    def conditional(self, pins: dict) -> Law:
        require(all(0 <= i < self.n and v in (-1, 1) for i, v in pins.items()), 'pin domain')
        out = object.__new__(Law)
        weights = [w if all(s[i] == v for i, v in pins.items()) else 0 for s, w in zip(self.spins, self.weights)]
        out.load(self.n, self.spins, weights)
        return out


def matadd(a: list, b: list, scale: Q = Q(1)) -> list:
    return [[x + scale*y for x, y in zip(ar, br)] for ar, br in zip(a, b)]


def take(a: list, rows, cols) -> list:
    return [[a[i][j] for j in cols] for i in rows]


def outer(a: list, b: list) -> list:
    return [[x*y for y in b] for x in a]


def mul(a: list, b: list) -> list:
    return [[sum(a[i][k]*b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]


def transpose(a: list) -> list:
    return [list(x) for x in zip(*a)]


def eye(n: int) -> list:
    return [[Q(i == j) for j in range(n)] for i in range(n)]


def inverse(a: list) -> list:
    n = len(a)
    out = [[Q(x) for x in row]+e for row, e in zip(a, eye(n))]
    for i in range(n):
        k = next((j for j in range(i, n) if out[j][i]), None)
        require(k is not None, 'positive marginal unexpectedly singular')
        out[i], out[k] = out[k], out[i]
        p = out[i][i]
        out[i] = [x/p for x in out[i]]
        for j in range(n):
            if j != i:
                p = out[j][i]
                out[j] = [x-p*y for x, y in zip(out[j], out[i])]
    ans = [r[n:] for r in out]
    require(mul(a, ans) == eye(n), 'inverse identity')
    COUNTS['exact_marginal_inverses'] += 1
    return ans


def psd(a: list, label: str) -> None:
    n = len(a)
    require(all(len(r) == n for r in a), 'square')
    require(all(a[i][j] == a[j][i] for i in range(n) for j in range(n)), 'symmetric')
    den = lcm(*(Q(x).denominator for row in a for x in row)) if n else 1
    b = [[int(x*den) for x in row] for row in a]
    while b:
        p = b[0][0]
        require(p >= 0, label+': negative Schur pivot')
        if p == 0:
            require(all(x == 0 for x in b[0]), label+': zero pivot with nonzero row')
            b = [r[1:] for r in b[1:]]
            COUNTS['zero_schur_rows'] += 1
        else:
            b = [[p*b[i][j]-b[i][0]*b[0][j] for j in range(1, len(b))] for i in range(1, len(b))]
            divisor = 0
            for row in b:
                for x in row:
                    divisor = gcd(divisor, abs(x))
            if divisor > 1:
                b = [[x//divisor for x in row] for row in b]
            COUNTS['positive_schur_pivots'] += 1
    COUNTS[label] += 1


def spin_char(law: Law, D: list, trig: list, signs: tuple) -> tuple:
    """Direct spin sum, deliberately independent of the moment/Walsh formula."""
    real, imag = Q(0), Q(0)
    for s, weight in zip(law.spins, law.weights):
        a, b = Q(1), Q(0)
        for i, (c, sn), eps in zip(D, trig, signs):
            d = sn * eps * s[i]
            a, b = a*c-b*d, a*d+b*c
        real += weight*a
        imag += weight*b
    return real/law.z, imag/law.z


def averaged_phases(lo: Law, hi: Law, case: int) -> None:
    D = list(range(min(lo.n, 4)))
    table = [(Q(3, 5), Q(4, 5)), (Q(0), Q(1)), (Q(-5, 13), Q(12, 13)), (Q(1), Q(0)),
             (Q(5, 13), Q(-12, 13))]
    trig = [table[(i+case) % len(table)] for i in D]
    sums = []
    for law in (lo, hi):
        direct = Q(0)
        for eps in product((-1, 1), repeat=len(D)):
            a, b = spin_char(law, D, trig, eps)
            direct += (a*a+b*b) / (1 << len(D))
            COUNTS['direct_signed_characteristic_sums'] += 1
        diag = Q(0)
        for mask in range(1 << len(D)):
            full = sum(1 << D[i] for i in range(len(D)) if mask >> i & 1)
            coeff = prod((sn if mask >> i & 1 else c)**2 for i, (c, sn) in enumerate(trig))
            diag += law.raw[full]**2 * coeff
        require(direct == diag, 'Walsh sign-average identity')
        COUNTS['walsh_phase_identities'] += 1
        sums.append(direct)
        marg = Counter()
        for s, w in zip(law.spins, law.weights):
            marg[tuple(s[i] for i in D)] += w
        collision = sum(Q(w, law.z)**2 for w in marg.values())
        parseval = sum(law.raw[sum(1 << D[i] for i in range(len(D)) if mask >> i & 1)]**2
                       for mask in range(1 << len(D))) / (1 << len(D))
        require(collision == parseval, 'collision Parseval identity')
        COUNTS['collision_parseval_identities'] += 1
    require(sums[1] >= sums[0], 'sign-averaged envelope order')
    COUNTS['averaged_phase_orders'] += 1


def envelopes(n: int, edges: list, ts: list) -> None:
    for case in range(4):
        u = [Q((i+case) % 3, 4) for i in range(n)]
        v = [Q((2*i+case) % 3, 5) for i in range(n)]
        if case == 0:
            u = v = [Q(0)]*n
        if case == 1:
            u = [Q(1, 3)]*n
            v = [Q(0)]*n
        hs = [(a-b)/(1-a*b) for a, b in zip(u, v)]
        Hs = [(a+b)/(1+a*b) for a, b in zip(u, v)]
        lo, hi = Law(n, edges, ts, hs), Law(n, edges, ts, Hs)
        x, y = n, n+1
        ghost_edges = edges+[(x, i) for i in range(n)]+[(y, i) for i in range(n)]+[(x, y)]
        gh = Law(n+2, ghost_edges, ts+u+v+[Q(1, 3)])
        plus, opp = gh.conditional({x: 1, y: 1}), gh.conditional({x: 1, y: -1})
        require(plus.raw[:1 << n] == hi.raw and opp.raw[:1 << n] == lo.raw, 'two-ghost normalized laws')
        COUNTS['two_ghost_sector_laws'] += 2
        g = gh.moment(x, y)
        p = [gh.moment(x, i) for i in range(n)]
        q = [gh.moment(y, i) for i in range(n)]
        T = [[g*gh.moment(i, j)+p[i]*q[j]+q[i]*p[j]-gh.moment(x, y, i, j)
              for j in range(n)] for i in range(n)]
        S = [[T[i][j]-2*g/(1-g*g)*(p[i]*p[j]+q[i]*q[j]-g*(p[i]*q[j]+q[i]*p[j]))
              for j in range(n)] for i in range(n)]
        psd(S, 'ghost_schur_remainders')
        diff = matadd(lo.C, hi.C, Q(-1))
        require(diff == [[2*a/(1-g*g) for a in row] for row in S], 'envelope Schur exact identity')
        psd(diff, 'field_envelope_covariance_orders')
        for A in range(1 << n):
            require(hi.raw[A] >= abs(lo.raw[A]), 'absolute spin-product envelope')
            if A.bit_count() % 2 == 0:
                r, d = gh.raw[A], gh.raw[A ^ (1 << x) ^ (1 << y)]
                factors = d-g*r, r-g*d
            else:
                pA, qA = gh.raw[A ^ (1 << x)], gh.raw[A ^ (1 << y)]
                factors = pA-g*qA, qA-g*pA
            require(min(factors) >= 0, 'GKS factors')
            require(hi.raw[A]**2-lo.raw[A]**2 == 4*prod(factors)/(1-g*g)**2, 'product squared gap')
            COUNTS['all_subset_product_gaps'] += 1
        averaged_phases(lo, hi, case)


def posterior(law: Law, S: list) -> dict:
    I = [i for i in range(law.n) if i not in S]
    require(S and I, 'nonempty observation and target')
    Gii = take(law.C, I, I)
    coef = mul(take(law.C, I, S), inverse(take(law.C, S, S)))
    L = mul(coef, take(law.C, S, I))
    cp = take(law.conditional(dict.fromkeys(S, 1)).C, I, I)
    size = len(I)
    avg = [[Q(0)]*size for _ in I]
    P = [[Q(0)]*size for _ in I]
    err = [[Q(0)]*size for _ in I]
    mass = Q(0)
    for vals in product((-1, 1), repeat=len(S)):
        cond = law.conditional(dict(zip(S, vals)))
        prob = Q(cond.z, law.z)
        mass += prob
        cv = take(cond.C, I, I)
        psd(matadd(cv, cp, Q(-1)), 'all_pattern_minimum_covariances')
        avg = matadd(avg, cv, prob)
        centered = [cond.mean[i]-law.mean[i] for i in I]
        pred = [sum(coef[j][k]*(vals[k]-law.mean[s]) for k, s in enumerate(S)) for j in range(size)]
        residual = [a-b for a, b in zip(centered, pred)]
        P = matadd(P, outer(centered, centered), prob)
        err = matadd(err, outer(residual, residual), prob)
        COUNTS['true_posterior_patterns'] += 1
    require(mass == 1 and matadd(P, avg) == Gii, 'total covariance and probability normalization')
    R = matadd(P, L, Q(-1))
    slack = matadd(matadd(Gii, L, Q(-1)), cp, Q(-1))
    require(R == err, 'full posterior vs affine regression error')
    require(matadd(slack, R, Q(-1)) == matadd(avg, cp, Q(-1)), 'slack difference identity')
    psd(R, 'nonlinear_advantage_psd')
    psd(matadd(slack, R, Q(-1)), 'slack_upper_gap_psd')
    psd(slack, 'all_plus_schur_slack_psd')
    COUNTS['complete_posterior_sandwiches'] += 1
    return {'P': P, 'L': L, 'R': R, 'slack': slack, 'plus_covariance': cp,
            'schur_residual': matadd(Gii, L, Q(-1))}


def grid(shape: tuple) -> tuple:
    pts = list(product(*(range(k) for k in shape)))
    edges = [(i, j) for i, j in combinations(range(len(pts)), 2)
             if sum(abs(a-b) for a, b in zip(pts[i], pts[j])) == 1]
    return len(pts), edges


def main() -> None:
    require(__debug__, 'Debug checks must not be disabled.')
    models = [('single', 1, [], []), ('edge', 2, [(0, 1)], [Q(1, 2)]),
              ('disconnected', 4, [(0, 1), (2, 3)], [Q(1, 3), Q(0)]),
              ('triangle', 3, list(combinations(range(3), 2)), [Q(1, 2), Q(1, 3), Q(2, 5)]),
              ('four-star', 4, [(0, i) for i in (1, 2, 3)], [Q(1, 2)]*3),
              ('complete-five', 5, list(combinations(range(5), 2)), [Q(1, 4)]*10)]
    for shape in [(3, 1, 1), (2, 2, 1), (3, 2, 1), (2, 2, 2)]:
        n, edges = grid(shape)
        models.append(('grid-'+str(shape), n, edges, [Q(1, 3)]*len(edges)))
    n, edges = grid((2, 2, 2))
    models.append(('inhomogeneous-cube', n, edges, [Q(1+(i % 3), 5) for i in range(len(edges))]))
    for name, n, edges, ts in models:
        envelopes(n, edges, ts)
        if n > 1:
            sets = sorted({tuple(range(k)) for k in range(1, min(4, n-1)+1)}
                          | {tuple(range(0, n, 2))})
            for rs in [[Q(0)]*n, [Q(1, 4) if i % 2 else Q(1, 3) for i in range(n)]]:
                law = Law(n, edges, ts, rs)
                for S in sets:
                    posterior(law, list(S))
        COUNTS['models'] += 1
    path = Law(3, [(0, 1), (1, 2)], [Q(1, 2)]*2)
    pg = posterior(path, [0, 2])
    require(pg['R'] == [[Q(0)]] and pg['slack'] == [[Q(6, 25)]], 'no reverse slack bound')
    require(pg['schur_residual'] == [[Q(3, 5)]] and pg['plus_covariance'] == [[Q(9, 25)]], 'path values')
    require(path.conditional({0: 1, 2: -1}).C[1][1] == 1, 'mixed pins exceed Schur residual')
    star = posterior(Law(4, [(0, i) for i in (1, 2, 3)], [Q(1, 2)]*3), [1, 2, 3])
    require(star['R'][0][0] > 0, 'nontrivial nonlinear advantage example')
    lo = Law(2, [(0, 1)], [Q(1, 3)])
    hi = Law(2, [(0, 1)], [Q(1, 3)], [Q(1, 3)]*2)
    pl, ph = Q(lo.weights[0], lo.z), Q(hi.weights[0], hi.z)
    require((pl, ph) == (Q(1, 3), Q(4, 7)), 'nonlinear observable probabilities')
    require(ph*(1-ph) > pl*(1-pl), 'nonlinear variance counterexample')
    mix = Law(2, [(0, 1)], [Q(1, 2)], [Q(1, 2), Q(-1, 2)])
    contrast = mix.C[0][0]+mix.C[1][1]-2*mix.C[0][1]
    require(contrast == Q(54, 49), 'mixed-sign upper Loewner guard')
    report = {'all_exact_checks_passed': True,
              'arithmetic': 'Integer spin sums and Walsh transforms, exact rational conditional laws, Schur elimination and complex phase sums. No spectral tolerance or fitted critical parameter.',
              'counts': dict(sorted(COUNTS.items())),
              'no_reverse_slack_example': {k: str(v[0][0]) for k, v in pg.items()},
              'strict_nonlinear_star_example': {k: str(v[0][0]) for k, v in star.items()},
              'nonlinear_variance_guard': {'base_probability': str(pl), 'envelope_probability': str(ph),
                                           'base_variance': str(pl*(1-pl)), 'envelope_variance': str(ph*(1-ph))},
              'signed_field_contrast_guard': {'variance_tilted': str(contrast), 'variance_zero': '1'},
              'negative_controls_rejected': ['positive all-plus Schur slack used as a lower bound on nonlinear information',
                                            'Gaussian Schur upper bound asserted for each arbitrary pin pattern',
                                            'field-envelope matrix order extended to arbitrary nonlinear probes',
                                            'signed-field entrywise DSS promoted directly to C_h <= C_0 in Loewner order'],
              'proof_sha256': hashlib.sha256((UNIT/'work/field-envelope-posterior-slack.md').read_bytes()).hexdigest(),
              'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              'scope': 'The listed finite identities and guards only. The universal theorem rests on the written proof and primary DSS/GKS inputs. No critical slack rate, deterministic all-phase theorem, CFT completion, independent-agent or formal certification.'}
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
