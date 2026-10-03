"""Exact source-defect channel comparisons; no critical-limit extrapolation.

Run: uv run --offline python checks/check_defect_channel_order.py
All acceptance tests use integers and fractions; no optimized Python assertions.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
from fractions import Fraction as Q
from pathlib import Path


def prod(values):
    out = Q(1)
    for value in values:
        out *= value
    return out


def fw(values):
    out = list(values)
    h = 1
    while h < len(out):
        for first in range(0, len(out), 2*h):
            for j in range(first, first+h):
                a, b = out[j], out[j+h]
                out[j], out[j+h] = a+b, a-b
        h *= 2
    return out


def spin_data(n, edges, weights, observed):
    raw, first, second, fourth = [], [], [], []
    magnetization = []
    for state in range(1 << n):
        x = [1-2*((state >> i) & 1) for i in range(n)]
        # Denominators cancel in every normalized spin expectation.
        mass = math.prod(t.denominator+t.numerator*x[i]*x[j] for i, j, t in edges)
        m = sum(w*v for w, v in zip(weights, x))
        magnetization.append(m)
        raw.append(mass); first.append(mass*m)
        second.append(mass*m*m); fourth.append(mass*m**4)
    z = sum(raw)
    ts, ls, es = [[Q(v, z) for v in fw(row)] for row in (raw, first, second)]
    v = es[0]
    d4 = 3*v*v-Q(sum(fourth), z)
    masks = [sum(1 << observed[i] for i in range(len(observed)) if (s >> i) & 1)
             for s in range(1 << len(observed))]
    moments = [ts[s]**2 for s in masks]
    even = [ts[s]*(es[s]-v*ts[s]) for s in masks]
    odd = [ls[s]**2 for s in masks]
    fs = [ls[1 << i] for i in observed]
    cs = [[ts[(1 << i) ^ (1 << j)]**2 for j in observed] for i in observed]
    dij = [[ts[(1 << i) ^ (1 << j)]*(es[(1 << i) ^ (1 << j)]
            -v*ts[(1 << i) ^ (1 << j)]) for j in observed] for i in observed]
    direct = 0
    if n <= 5:
        pp, ee, oo = [[Q(0)]*(1 << len(observed)) for _ in range(3)]
        for a, pa in enumerate(raw):
            for b, pb in enumerate(raw):
                s = sum((((a ^ b) >> site) & 1) << k for k, site in enumerate(observed))
                mass = Q(pa*pb, z*z)
                pp[s] += mass
                ee[s] += mass*(magnetization[a]**2-v)
                oo[s] += mass*magnetization[a]*magnetization[b]
        for empirical, coeff in ((pp, moments), (ee, even), (oo, odd)):
            assert empirical == [x/len(coeff) for x in fw(coeff)]
        direct = 1 << (2*n)
    assert 0 <= d4 <= 2*v*v
    return moments, even, odd, v, d4, fs, cs, dij, direct


def binary_output(coeffs, theta):
    factors = [prod(theta[i] for i in range(len(theta)) if (s >> i) & 1)
               for s in range(1 << len(theta))]
    return [fw([c*t for c, t in zip(row, factors)]) for row in coeffs]


def contrast_from_rows(rows):
    p, e, o = rows
    return sum((y*y-x*x)/mass for mass, x, y in zip(p, e, o))/len(p)


def channel_contrast(coeffs, channels):
    value = Q(0)
    for flags in itertools.product(*channels):
        mass = prod(a for a, t in flags)
        theta = [t for a, t in flags]
        value += mass*contrast_from_rows(binary_output(coeffs, theta))
    return value


def conditioned_fibers(coeffs, theta, index):
    n = len(theta)
    other = [i for i in range(n) if i != index]
    masks = [sum(1 << other[k] for k in range(n-1) if (s >> k) & 1)
             for s in range(1 << (n-1))]
    factors = [prod(theta[i] for i in other if (s >> i) & 1) for s in masks]
    rows = [fw([row[s]*a for s, a in zip(masks, factors)]) for row in coeffs]
    crossed = [fw([row[s ^ (1 << index)]*a for s, a in zip(masks, factors)]) for row in coeffs]
    for k, mass in enumerate(rows[0]):
        assert mass > 0
        m = crossed[0][k]/mass
        ce = crossed[1][k]/mass-(rows[1][k]/mass)*m
        co = crossed[2][k]/mass-(rows[2][k]/mass)*m
        yield mass/len(masks), m, ce, co


def polynomial_mul(a, b, order):
    c = [Q(0)]*(order+1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            if i+j <= order:
                c[i+j] += x*y
    return c


def origin_coefficients(coeffs, amplitudes, order=2):
    n = len(amplitudes)
    rows = []
    for which, coeff in enumerate(coeffs):
        parity = which == 2
        power_rows = []
        for k in range(order+1):
            arr = []
            for s, value in enumerate(coeff):
                selected = s.bit_count() == 2*k+parity
                a = prod(amplitudes[i] for i in range(n) if (s >> i) & 1)
                arr.append(value*a if selected else Q(0))
            power_rows.append(fw(arr))
        rows.append(power_rows)
    total = [Q(0)]*(order+1)
    for state in range(1 << n):
        p, e, o = [[r[k][state] for k in range(order+1)] for r in rows]
        ee, oo = polynomial_mul(e, e, order), polynomial_mul(o, o, order)
        numerator = [-ee[k]+(oo[k-1] if k else 0) for k in range(order+1)]
        quotient = [Q(0)]*(order+1)
        for k in range(order+1):
            quotient[k] = (numerator[k]-sum(p[j]*quotient[k-j] for j in range(1, k+1)))/p[0]
            total[k] += quotient[k]/(1 << n)
    return total


def rational_taylor(numerator, denominator, point, order):
    jets = [[sum((a*math.comb(k, j)*point**(k-j) for k, a in enumerate(poly) if k >= j), Q(0))
             for j in range(order+1)] for poly in (numerator, denominator)]
    out = [Q(0)]*(order+1)
    for j in range(order+1):
        out[j] = (jets[0][j]-sum(jets[1][k]*out[j-k] for k in range(1, j+1)))/jets[1][0]
    return out


def integral_step(cuts, heights, shift, upper):
    """Integral_0^upper F(max(0,x+shift)) dx for an increasing step function."""
    assert len(cuts) == len(heights) and cuts[0] == 0
    value = Q(0)
    for i, left in enumerate(cuts):
        right = cuts[i+1] if i+1 < len(cuts) else upper+abs(shift)+1
        a, b = max(Q(0), left-shift), min(upper, right-shift)
        if b > a:
            value += (b-a)*heights[i]
    if shift < 0:
        value += min(upper, -shift)*heights[0]
    return value


def main():
    if not __debug__:
        raise RuntimeError('Run without Python optimization flags.')
    parser = argparse.ArgumentParser()
    parser.add_argument('--write-results', type=Path)
    args = parser.parse_args()
    square = [(0, 1), (1, 2), (2, 3), (3, 0)]
    cube = [(i, i ^ (1 << k)) for i in range(8) for k in range(3) if not (i >> k) & 1]
    cases = [
        (1, [], [2], [0]),
        (2, [(0, 1, Q(1, 2))], [1, 2], [0, 1]),
        (3, [(0, 1, Q(1, 3)), (1, 2, Q(2, 3))], [1, 0, 2], [0, 1, 2]),
        (4, [(i, j, Q(1, 3)) for i, j in square], [1, 2, 1, 3], [0, 1, 2, 3]),
        (5, [(0, j, Q(1, 2)) for j in range(1, 5)], [1, 2, 0, 0, 0], [1, 2, 3, 4]),
        (6, [(i, j, Q(1, 3)) for i, j in square+[(2, 4), (4, 5), (5, 3)]],
         [1, 0, 2, 1, 0, 3], [0, 2, 3, 5]),
        (4, [(0, 1, Q(1, 2)), (2, 3, Q(3, 4))], [1, 1, 2, 1], [0, 1, 2, 3]),
        (3, [(0, 1, Q(0)), (1, 2, Q(1, 2))], [1, 2, 3], [0, 2]),
        (8, [(i, j, Q(1, 3)) for i, j in cube], [1]*8, [0, 2, 5, 7]),
        (8, [(i, j, Q(1, 3)) for i, j in cube], [1, 0, 2, 0, 1, 0, 2, 0], list(range(8))),
    ]
    mixture = [(Q(56, 81), Q(0)), (Q(25, 81), Q(3, 5))]
    # Both optimal universal BMS comparator amplitudes are rational here.
    assert sum(w*t*t for w, t in mixture) == Q(1, 9)
    j = sum(w*t*t/(1-t*t) for w, t in mixture)
    assert j/(1+j) == Q(25, 169)
    counts = dict(replica_pairs=0, complete_brackets=0, fibers=0, exact_gains=0,
                  coordinate_derivative_checks=0, coordinate_convexity_checks=0,
                  origin_coefficient_checks=0, source_pair_checks=0)
    examples = []
    for case in cases:
        data = spin_data(*case)
        moments, even, odd, v, d4, fs, cs, dij, direct = data
        coeffs = (moments, even, odd); n = len(fs)
        counts['replica_pairs'] += direct
        theta = [Q(1, 4) if i % 2 == 0 else Q(1, 3) for i in range(n)]
        if n <= 4:
            low = channel_contrast(coeffs, [[(Q(1), Q(1, 3))]]*n)
            mid = channel_contrast(coeffs, [mixture]*n)
            high = channel_contrast(coeffs, [[(Q(1), Q(5, 13))]]*n)
            assert 0 <= low <= mid <= high <= d4/2
            counts['complete_brackets'] += 1
            examples.append(dict(vertices=case[0], observed=n, lower=str(low),
                                 mixture=str(mid), upper=str(high), defect_cap=str(d4/2)))
            for index in range(n):
                outside = theta[:]; outside[index] = Q(0)
                base = contrast_from_rows(binary_output(coeffs, outside))
                fibers = list(conditioned_fibers(coeffs, theta, index))
                for mass, m, ce, co in fibers:
                    assert co >= abs(ce)
                    W = co*co-ce*ce
                    counts['fibers'] += 1
                    q0 = Q(1, 9)
                    # Check coefficients of the exact local rational function.
                    jets = rational_taylor([0, W], [1, -m*m], q0, 4)
                    for k in range(1, 5):
                        expected = W*m**(2*k-2)/(1-q0*m*m)**(k+1)
                        assert jets[k] == expected
                        counts['coordinate_derivative_checks'] += 1
                    qs = [Q(1, 16), Q(1, 9), Q(1, 4)]
                    gains = [W*q/(1-q*m*m) for q in qs]
                    assert (gains[2]-gains[1])/(qs[2]-qs[1]) >= (gains[1]-gains[0])/(qs[1]-qs[0])
                    counts['coordinate_convexity_checks'] += 1
                for chan in ([(Q(1), Q(1, 4))], mixture):
                    channels = [[(Q(1), t)] for t in theta]; channels[index] = chan
                    full = channel_contrast(coeffs, channels)
                    predicted = sum(mass*(co*co-ce*ce)*sum(w*t*t/(1-m*m*t*t) for w, t in chan)
                                    for mass, m, ce, co in fibers)
                    assert full-base == predicted
                    counts['exact_gains'] += 1
        for amplitudes in ([Q(1)]*n, [Q(1, 2) if i % 2 else Q(1) for i in range(n)]):
            strengths = [a*a for a in amplitudes]
            A = sum(a*f**4 for a, f in zip(strengths, fs))
            S = sum(strengths[i]*strengths[j]*(2*cs[i][j]*fs[i]**2*fs[j]**2+dij[i][j]**2)
                    for i in range(n) for j in range(i))
            assert origin_coefficients(coeffs, amplitudes) == [0, A, -S]
            row_bound = max(sum(amplitudes[i]*cs[i][j]*amplitudes[j] for j in range(n)) for i in range(n))
            assert 0 <= S <= 3*row_bound*A
            counts['origin_coefficient_checks'] += 1
        for i in range(n):
            for j in range(i):
                assert 0 <= dij[i][j] <= 2*fs[i]*fs[j]  # G_ij <= 1; check its sharper square below.
                # Four-spin bound is d_ij <= 2 G_ij F_i F_j; square avoids irrational sqrt(C).
                assert dij[i][j]**2 <= 4*cs[i][j]*fs[i]**2*fs[j]**2
                counts['source_pair_checks'] += 1
        assert contrast_from_rows(binary_output(coeffs, [Q(0)]*n)) == 0
        perfect = contrast_from_rows(binary_output(coeffs, [Q(1)]*n))
        assert 0 <= perfect <= d4/2
        if len(case[3]) == case[0]:
            assert perfect == d4/2
    # Third derivative along a simultaneous-strength ray need not be nonnegative.
    t = Q(4, 5); c = t*t; r = (1+t)**2; d = 2*t*(1-t*t)
    q0 = Q(4, 5)
    third = 6*rational_taylor([0, 2*r*r, -(2*c*r*r+d*d)], [1, 0, -c*c], q0, 3)[3]
    assert third == -Q(90003762560000, 72704331095067)
    # Rational algebra and discontinuous monotone test functions for shift-L1 control.
    scales = 0
    shifts = 0
    for B in (Q(1), Q(3), Q(10), Q(50)):
        for T in (B/12, B/8, B/7):
            dm, dp = T*T/(B+T), 3*T*T/(B-3*T)
            assert dm+dp <= 7*T*T/B and T+dp < B
            for k in range(21):
                a = T*k/20
                am, ap = B*a/(B+a), B*a/(B-3*a)
                assert max(0, a-dm) <= am <= a <= ap <= a+dp
                scales += 1
            for cuts, heights in [([Q(0), T/3, T/2, 3*T/4], [Q(0), Q(1, 5), Q(4, 5), Q(1)]),
                                  ([Q(0), T/100, T/99], [Q(0), Q(1, 2), Q(1)])]:
                integral = integral_step(cuts, heights, dp, T)-integral_step(cuts, heights, -dm, T)
                assert 0 <= integral <= dm+dp
                shifts += 1
    # A generic subtraction of information comparisons has no such order.
    assert -Q(1, 9) > -Q(25, 169)  # H_even=X, H_odd=0 on one fair sign.
    report = dict(arithmetic='Exact integer spin enumeration and Fraction channel, jet and integral calculations.',
                  baseline='1a30029050db5831c5200b34fb7ec8aedd4dd3f2',
                  graphs=len(cases), **counts, scale_endpoint_checks=scales,
                  discontinuous_shift_integral_checks=shifts,
                  simultaneous_third_derivative_guard=dict(tanh_K=str(t), q=str(q0), third_derivative=str(third)),
                  examples=examples, all_checks_passed=True,
                  scope='Finite checks supplement the signed-gain theorem and analytic L1 shift proof. No uniform critical response remainder or non-Gaussian limit is certified.',
                  script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    text = json.dumps(report, indent=2)+'\n'
    print(text, end='')
    if args.write_results:
        args.write_results.parent.mkdir(parents=True, exist_ok=True)
        args.write_results.write_text(text)


if __name__ == '__main__':
    main()
