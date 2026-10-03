"""Exact checks of binary symmetric-output channel bracketing and resummation.

Run with uv run --offline python checks/check_binary_channel_bracketing.py.
All accepted comparisons use Fraction arithmetic. Gaussian integrals in the
proof are analytic; this finite checker does not discretize them.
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

Table = dict[tuple, tuple[Q, Q]]


def product(xs):
    result = Q(1)
    for x in xs:
        result *= x
    return result


def signs(n):
    return itertools.product((-1, 1), repeat=n)


def subsets(n):
    return [tuple(i for i in range(n) if mask >> i & 1) for mask in range(1 << n)]


def add(table, key, p, h):
    a, b = table.get(key, (Q(0), Q(0)))
    table[key] = (a + p, b + h)


def information(table):
    mass = sum((p for p, _ in table.values()), Q(0))
    assert mass == 1
    mean = sum((h for _, h in table.values()), Q(0))
    value = sum((h*h/p for p, h in table.values() if p), Q(0)) - mean*mean
    assert value >= 0
    return value


def solve(matrix, rhs):
    n = len(rhs)
    a = [list(row) + [rhs[i]] for i, row in enumerate(matrix)]
    for j in range(n):
        pivot = next((i for i in range(j, n) if a[i][j]), None)
        if pivot is None:
            raise ValueError('Singular matrix in a full-support test')
        a[j], a[pivot] = a[pivot], a[j]
        v = a[j][j]
        a[j] = [x / v for x in a[j]]
        for i in range(n):
            if i != j and a[i][j]:
                v = a[i][j]
                a[i] = [x-v*y for x, y in zip(a[i], a[j])]
    return [row[-1] for row in a]


def project(gram, source):
    coeff = solve(gram, source)
    return sum((a*b for a, b in zip(coeff, source)), Q(0))


def centered_input(n, rng):
    states = list(signs(n))
    weights = [rng.randrange(1, 9) for _ in states]
    p = [Q(x, sum(weights)) for x in weights]
    h = [Q(rng.randrange(-9, 10), 3) for _ in states]
    mean = sum((a*b for a, b in zip(p, h)), Q(0))
    return {x: (px, px*(hx-mean)) for x, px, hx in zip(states, p, h)}


def channel_table(inputs, channels):
    """A channel is a mixture (probability, nonnegative reliability)."""
    outputs = {}
    local = [[(r*e, p/2, r*e) for p, r in ch for e in (-1, 1)]
             for ch in channels]
    for x, (px, hx) in inputs.items():
        for out in itertools.product(*local):
            key = tuple(t[0] for t in out)
            kernel = product(t[1]*(1+xi*t[2]) for xi, t in zip(x, out))
            add(outputs, key, px*kernel, hx*kernel)
    return outputs


def q_and_upper(ch):
    q = sum((p*r*r for p, r in ch), Q(0))
    if any(p and r == 1 for p, r in ch):
        return q, Q(1)
    j = sum((p*r*r/(1-r*r) for p, r in ch), Q(0))
    return q, j/(1+j)


def gain_profile(ch, u):
    return sum((p*r*r/(1-u*r*r) for p, r in ch), Q(0))


def rational_sqrt_upper(x, denominator=1000):
    k = math.isqrt(x.numerator*denominator**2 // x.denominator)
    while Q(k, denominator)**2 < x:
        k += 1
    return Q(k, denominator)


def channel_with_square_mean(theta, lo, hi):
    assert 0 <= lo <= theta <= hi < 1 and lo < hi
    p = (theta*theta-lo*lo)/(hi*hi-lo*lo)
    return [(1-p, lo), (p, hi)]


def squarefree_projection(inputs, outputs, channels):
    n = len(channels)
    sets = subsets(n)
    q = [q_and_upper(ch)[0] for ch in channels]
    moments = {s: sum((p*product(x[i] for i in s) for x, (p, h) in inputs.items()), Q(0))
               for s in sets}
    target = {s: sum((h*product(x[i] for i in s) for x, (p, h) in inputs.items()), Q(0))
              for s in sets}
    analytic = [[product(q[i] for i in set(a) | set(b))*moments[tuple(sorted(set(a)^set(b)))]
                 for b in sets] for a in sets]
    source = [product(q[i] for i in a)*target[a] for a in sets]
    empirical = [[Q(0) for _ in sets] for _ in sets]
    empirical_source = [Q(0) for _ in sets]
    for y, (p, h) in outputs.items():
        v = [product(y[i] for i in a) for a in sets]
        for i in range(len(sets)):
            empirical_source[i] += h*v[i]
            for j in range(len(sets)):
                empirical[i][j] += p*v[i]*v[j]
    assert analytic == empirical and source == empirical_source
    assert source[0] == 0
    return project(analytic, source), len(sets)**2, len(sets)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--write-results', type=Path)
    args = parser.parse_args()
    rng = random.Random(20261003)
    channels = [
        [(Q(1), Q(0))], [(Q(1), Q(1, 2))],
        [(Q(1, 3), Q(0)), (Q(2, 3), Q(3, 4))],
        [(Q(1, 2), Q(1, 5)), (Q(1, 2), Q(4, 5))],
        [(Q(3, 5), Q(1, 3)), (Q(2, 5), Q(99, 100))],
        [(Q(3, 4), Q(0)), (Q(1, 4), Q(1))],
    ]
    scalar = derivative = optimality = 0
    for ch in channels:
        q, upper = q_and_upper(ch)
        for m in [Q(0), Q(1, 5), Q(-1, 3), Q(3, 4), Q(99, 100), Q(999, 1000)]:
            u = m*m
            f = gain_profile(ch, u)
            assert q/(1-u*q) <= f <= upper/(1-u*upper)
            # Direct one-site prediction, with nonuniform prior and target X.
            inp = {(x,): ((1+m*x)/2, (1+m*x)/2*(x-m)) for x in (-1, 1)}
            assert information(channel_table(inp, [ch])) == (1-m*m)**2*f
            scalar += 1
            fprime = sum((p*r**4/(1-u*r*r)**2 for p, r in ch), Q(0))
            assert fprime >= f*f
            derivative += 1
        # Any strictly smaller upper coefficient fails sufficiently near a point prior.
        if upper > q:
            bad = (q+upper)/2
            for denominator in (10, 100, 1000, 10000, 100000, 1000000):
                m = 1-Q(1, denominator)
                if gain_profile(ch, m*m) > bad/(1-m*m*bad):
                    optimality += 1
                    break
            else:
                raise AssertionError('Missing sharp-upper witness')
        # The uniform prior forces the sharp lower coefficient q.
        assert gain_profile(ch, Q(0)) == q
    projection_cases = vector_orders = entries = masses = 0
    for n, repeats in ((1, 8), (2, 8), (3, 5), (4, 2)):
        for _ in range(repeats):
            inp = centered_input(n, rng)
            theta = [rng.choice([Q(1, 4), Q(1, 2), Q(3, 4)]) for _ in range(n)]
            chs = [channel_with_square_mean(th, Q(0), (1+th)/2) for th in theta]
            out = channel_table(inp, chs)
            low = channel_table(inp, [[(Q(1), th)] for th in theta])
            ups = [rational_sqrt_upper(q_and_upper(ch)[1]) for ch in chs]
            high = channel_table(inp, [[(Q(1), th)] for th in ups])
            p, ne, nm = squarefree_projection(inp, out, chs)
            assert p == information(low)
            assert p <= information(out) <= information(high)
            projection_cases += 1; vector_orders += 1; entries += ne; masses += nm
    # A correlated two-sign prior with an even target: amplitudes genuinely add information.
    c, d = Q(1, 4), Q(3, 4)
    inp = {x: ((1+c*x[0]*x[1])/4, d*x[0]*x[1]/4) for x in signs(2)}
    ch = [(Q(11, 36), Q(0)), (Q(25, 36), Q(3, 5))]
    out = channel_table(inp, [ch, ch])
    projection, _, _ = squarefree_projection(inp, out, [ch, ch])
    full = information(out)
    assert projection == Q(3, 85) and full > projection
    assert full == Q(5625, 158704)
    # Gaussian endpoint integral: set E=exp(4s); formal algebra leaves j=(E-1)/4.
    gaussian_symbolic = 0
    for e in (Q(1), Q(3, 2), Q(2), Q(3), Q(7), Q(100)):
        j = (e-1)/4
        r = (e-1)/(e+3)
        assert r == j/(1+j) and 4*r/(1-r) == e-1
        gaussian_symbolic += 1
    report = {
        'arithmetic': 'Exact fractions; no Monte Carlo or Gaussian quadrature.',
        'scalar_prior_checks': scalar, 'gain_monotonicity_checks': derivative,
        'sharp_upper_failure_witnesses': optimality,
        'correlated_vector_channel_brackets': vector_orders,
        'complete_squarefree_projection_identities': projection_cases,
        'empirical_gram_entries': entries, 'empirical_source_entries': masses,
        'gaussian_closed_form_algebra_checks': gaussian_symbolic,
        'amplitude_guard': {'full_information': str(full), 'squarefree_information': str(projection),
                            'positive_gap': str(full-projection)},
        'all_checks_passed': True,
        'scope': 'Finite regression tests. Universal channel comparisons and Gaussian integration follow from the written proof.',
        'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    text = json.dumps(report, indent=2)+'\n'
    print(text, end='')
    if args.write_results:
        args.write_results.parent.mkdir(parents=True, exist_ok=True)
        args.write_results.write_text(text)


if __name__ == '__main__':
    main()
