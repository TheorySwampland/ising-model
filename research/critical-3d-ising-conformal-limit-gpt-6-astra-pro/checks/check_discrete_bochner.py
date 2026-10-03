"""Exact finite checks of the two-fiber identity and the even-gap transfer.

Run with uv run --offline python checks/check_discrete_bochner.py.
These checks supplement the analytic proof; they do not certify a critical gap.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import random
from fractions import Fraction as Q
from pathlib import Path


def states(n):
    return list(itertools.product((-1, 1), repeat=n))


def mul(xs):
    result = Q(1)
    for x in xs:
        result *= x
    return result


def flipped(x, i):
    return x[:i] + (-x[i],) + x[i + 1:]


def average(p, f):
    return sum((p[x] * f[x] for x in p), Q(0))


def derivative(f, i):
    return {x: x[i] * (f[x] - f[flipped(x, i)]) / 2 for x in f}


def psd(a):
    """Rational symmetric Schur elimination, with zero-pivot guards."""
    a = [row[:] for row in a]
    assert all(a[i][j] == a[j][i] for i in range(len(a)) for j in range(len(a)))
    while a:
        if any(a[i][i] < 0 for i in range(len(a))):
            return False
        if any(a[i][i] == 0 and any(a[i]) for i in range(len(a))):
            return False
        k = next((i for i in range(len(a)) if a[i][i]), None)
        if k is None:
            return True
        ids = [i for i in range(len(a)) if i != k]
        a = [[a[i][j] - a[i][k] * a[k][j] / a[k][k] for j in ids] for i in ids]
    return True


def pair_fibers(p, i, j):
    n = len(next(iter(p)))
    rest = [k for k in range(n) if k not in (i, j)]
    groups = {}
    for x, weight in p.items():
        key = tuple(x[k] for k in rest)
        groups.setdefault(key, {})[(x[i], x[j])] = (x, weight)
    for rows in groups.values():
        mass = sum((w for x, w in rows.values()), Q(0))
        law = {uv: w / mass for uv, (x, w) in rows.items()}
        yield mass, law, {uv: x for uv, (x, w) in rows.items()}


def conditional_envelope(p):
    n = len(next(iter(p)))
    out = [[Q(0) for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            for mass, law, xs in pair_fibers(p, i, j):
                m = sum((v[0] * w for v, w in law.items()), Q(0))
                z = sum((v[1] * w for v, w in law.items()), Q(0))
                r = sum((v[0] * v[1] * w for v, w in law.items()), Q(0))
                out[i][j] = max(out[i][j], abs(r - m * z))
            out[j][i] = out[i][j]
    return out


def gram(p, parity):
    n = len(next(iter(p)))
    subsets = [tuple(i for i in range(n) if mask >> i & 1)
               for mask in range(1, 1 << n)
               if parity is None or mask.bit_count() % 2 == parity]
    moments = {}
    for mask in range(1 << n):
        sub = tuple(i for i in range(n) if mask >> i & 1)
        moments[frozenset(sub)] = sum((w * mul(x[i] for i in sub) for x, w in p.items()), Q(0))
    sets = [frozenset(s) for s in subsets]
    cov = [[moments[s ^ t] - moments[s] * moments[t] for t in sets] for s in sets]
    energy = [[len(s & t) * moments[s ^ t] for t in sets] for s in sets]
    return cov, energy


def gap_certificate(p, epsilon, parity):
    cov, energy = gram(p, parity)
    factor = 2 if parity == 0 else 1
    lam = factor * (1 - epsilon)
    assert psd([[energy[i][j] - lam * cov[i][j] for j in range(len(cov))]
                for i in range(len(cov))])
    return len(cov)


def spin_law(n, edges):
    raw = {x: mul(1 + t * x[i] * x[j] for i, j, t in edges) for x in states(n)}
    z = sum(raw.values(), Q(0))
    return {x: w / z for x, w in raw.items()}


def noised(prior, theta):
    out = prior.copy()
    for i, a in enumerate(theta):
        out = {x: ((1 + a) * out[x] + (1 - a) * out[flipped(x, i)]) / 2 for x in out}
    return out


def marginal(prior, selected):
    out = {}
    for x, w in prior.items():
        y = tuple(x[i] for i in selected)
        out[y] = out.get(y, Q(0)) + w
    return out


def replica_law(prior):
    out = {x: Q(0) for x in prior}
    for x, p in prior.items():
        for y, q in prior.items():
            out[tuple(a * b for a, b in zip(x, y))] += p * q
    return out


def check_fibers_and_bochner(p, f, theta_max):
    n = len(next(iter(p)))
    diffs = [derivative(f, i) for i in range(n)]
    ai = [{x: (p[x] + p[flipped(x, i)]) * (f[x] - f[flipped(x, i)]) / (4 * p[x])
           for x in p} for i in range(n)]
    af = {x: sum((row[x] for row in ai), Q(0)) for x in p}
    energy = sum((average(p, {x: row[x] ** 2 for x in p}) for row in diffs), Q(0))
    diag = sum((average(p, {x: row[x] ** 2 for x in p}) for row in ai), Q(0))
    assert diag >= energy
    cross = Q(0)
    second = Q(0)
    count = 0
    for i in range(n):
        for j in range(i + 1, n):
            direct = average(p, {x: ai[i][x] * ai[j][x] for x in p})
            computed = Q(0)
            for mass, law, xs in pair_fibers(p, i, j):
                m = sum((u * w for (u, v), w in law.items()), Q(0))
                z = sum((v * w for (u, v), w in law.items()), Q(0))
                r = sum((u * v * w for (u, v), w in law.items()), Q(0))
                b = sum((u * f[x] for (u, v), x in xs.items()), Q(0)) / 4
                c = sum((v * f[x] for (u, v), x in xs.items()), Q(0)) / 4
                d = sum((u * v * f[x] for (u, v), x in xs.items()), Q(0)) / 4
                correction = (r - m * z) * sum(((b + d * v) * (c + d * u) / law[u, v]
                                              for u, v in law), Q(0)) / 16
                computed += mass * (d * d - correction)
                assert min(law.values()) >= (1 - theta_max) ** 2 / 4
                count += 1
            assert computed == direct
            cross += 2 * direct
            dij = derivative(diffs[i], j)
            second += 2 * average(p, {x: dij[x] ** 2 for x in p})
    norm = average(p, {x: af[x] ** 2 for x in p})
    assert norm == diag + cross
    env = conditional_envelope(p)
    epsilon = max((sum(row) for row in env), default=Q(0)) / (1 - theta_max) ** 3
    assert norm >= (1 - epsilon) * energy + second
    return count, epsilon


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--write-results', type=Path)
    args = ap.parse_args()
    rng = random.Random(20261003)
    counts = dict(arbitrary_priors=0, two_fiber_identities=0, bochner_checks=0,
                  full_gap_certificates=0, even_gap_certificates=0,
                  tree_overlap_identities=0, tree_conditional_covariance_entries=0,
                  tree_parity_certificates=0)
    for n in range(1, 6):
        for symmetric in (False, True):
            raw = {x: Q(rng.randrange(1, 20)) for x in states(n)}
            if symmetric:
                raw = {x: raw[x] + raw[tuple(-v for v in x)] for x in raw}
            total = sum(raw.values(), Q(0))
            theta = [Q(1, 5) if i % 2 else Q(1, 6) for i in range(n)]
            p = noised({x: w / total for x, w in raw.items()}, theta)
            for trial in range(3):
                f = {x: Q(rng.randrange(-8, 9), 3) for x in p}
                if symmetric and trial == 0:
                    f = {x: f[x] + f[tuple(-v for v in x)] for x in f}
                    assert all(average(p, derivative(f, i)) == 0 for i in range(n))
                ncheck, epsilon = check_fibers_and_bochner(p, f, max(theta))
                counts['two_fiber_identities'] += ncheck
                counts['bochner_checks'] += 1
            assert epsilon < 1
            gap_certificate(p, epsilon, None)
            counts['full_gap_certificates'] += 1
            if symmetric:
                gap_certificate(p, epsilon, 0)
                counts['even_gap_certificates'] += 1
            counts['arbitrary_priors'] += 1
    cases = [
        (1, []),
        (2, [(0, 1, Q(99, 100))]),
        (4, [(i, i+1, Q(2, 3)) for i in range(3)]),
        (5, [(0, 1, Q(1, 2)), (0, 2, Q(3, 4)), (1, 3, Q(4, 5)), (1, 4, Q(1, 3))]),
        (6, [(0, 1, Q(3, 4)), (0, 2, Q(1, 2)), (0, 3, Q(1, 3)),
             (1, 4, Q(2, 3)), (1, 5, Q(4, 5))]),
        (6, [(0, 1, Q(0)), (1, 2, Q(1, 2)), (2, 3, Q(99, 100)),
             (3, 4, Q(1, 10)), (3, 5, Q(2, 3))]),
    ]
    records = []
    for n, edges in cases:
        spin = spin_law(n, edges)
        overlap = spin_law(n, [(i, j, t*t) for i, j, t in edges])
        assert overlap == replica_law(spin)
        counts['tree_overlap_identities'] += 1
        selected_sets = [tuple(range(n))]
        if n >= 4:
            selected_sets.append(tuple(range(0, n, 2)))
        for selected in selected_sets:
            latent = marginal(overlap, selected)
            k = len(selected)
            theta = [Q(1, 9) if i % 2 else Q(1, 8) for i in range(k)]
            p = noised(latent, theta)
            corr = [[sum((w*x[i]*x[j] for x, w in latent.items()), Q(0)) for j in range(k)] for i in range(k)]
            env = conditional_envelope(p)
            for i in range(k):
                for j in range(k):
                    if i != j:
                        assert env[i][j] <= theta[i]*theta[j]*corr[i][j]
                        counts['tree_conditional_covariance_entries'] += 1
            lam_upper = max((sum(theta[i]*theta[j]*corr[i][j] for j in range(k))
                             for i in range(k)), default=Q(0))
            eps = lam_upper/(1-max(theta))**3
            assert lam_upper <= Q(1, 9)
            gap_certificate(p, eps, 0)
            gap_certificate(p, eps, 1)
            counts['tree_parity_certificates'] += 2
            records.append({'vertices': n, 'observed': k, 'Lambda_upper': str(lam_upper),
                            'even_gap_lower': str(2*(1-eps))})
    # An all-depth binary tree with degree <= 3 and tanh edge coupling <= 1/2.
    b_upper = 1 + Q(3, 4)/(1-Q(1, 2))
    q = Q(1, 64)
    gap = 2*(1-q*b_upper/(1-Q(1, 8))**3)
    assert b_upper == Q(5, 2) and gap == Q(646, 343)
    report = {'arithmetic': 'fractions.Fraction; full parity matrices and Schur PSD certificates',
              **counts, 'tree_examples': records,
              'all_depth_tree': {'bubble_row_upper': str(b_upper), 'q': str(q), 'even_gap_lower': str(gap)},
              'all_checks_passed': True,
              'scope': 'Finite regression checks of the proof. No critical cubic overlap-gap estimate is certified.',
              'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    text = json.dumps(report, indent=2) + '\n'
    print(text, end='')
    if args.write_results:
        args.write_results.parent.mkdir(parents=True, exist_ok=True)
        args.write_results.write_text(text)


if __name__ == '__main__':
    main()
