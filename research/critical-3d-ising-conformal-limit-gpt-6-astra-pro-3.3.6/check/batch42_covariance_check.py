#!/usr/bin/env python3
"""Finite author calibration of B42; no critical-model or independent-review claim.

Exact rational checks use fields q*log(2)*T with integer T and q in {1,2}.
A rational atanh-series enclosure for log(2) certifies the needed constants.
The separate centered log-MGF test uses 80-digit non-interval diagnostics.
Run: uv run --no-project python <this-file> --output <result.json>
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from fractions import Fraction as F
from pathlib import Path

import mpmath as mp
from batch41_mixed_cavity_check import (
    Model, cumulant4, cube_edge, expectation, linear, mpf, state_table,
)


def covariance(prob: list[F], a: list[int], b: list[int]) -> F:
    return expectation(prob, a, b)-expectation(prob, a)*expectation(prob, b)


def third(prob: list[F], a: list[int], b: list[int], c: list[int]) -> F:
    ma, mb, mc = (expectation(prob, x) for x in (a, b, c))
    return (expectation(prob, a, b, c)-ma*expectation(prob, b, c)
            -mb*expectation(prob, a, c)-mc*expectation(prob, a, b)+2*ma*mb*mc)


def tilt(prob: list[F], exponent: list[int]) -> list[F]:
    weight = [p*F(2)**n for p, n in zip(prob, exponent, strict=True)]
    z = sum(weight, F(0))
    return [p/z for p in weight]


def log_two_interval(n: int = 24) -> tuple[F, F]:
    if n < 1:
        raise ValueError('At least one atanh-series term is required.')
    x = F(1, 3)
    lo = 2*sum((x**(2*k+1)/(2*k+1) for k in range(n)), F(0))
    hi = lo+2*x**(2*n+1)/((2*n+1)*(1-x*x))
    return lo, hi


def finite_check(model: Model, log_lo: F) -> dict:
    spin, prob = state_table(model)
    profile = [model.detector, tuple(1 for _ in range(model.n)),
               tuple(1 if i == 0 else 0 for i in range(model.n)),
               tuple((i % 3)+1 for i in range(model.n))]
    value = [linear(spin, a) for a in profile]
    defect = [-cumulant4(prob, a, a, a, a) for a in value]
    count = ghs_count = signed_count = 0
    for source in (model.field, tuple(0 for _ in range(model.n))):
        tval = linear(spin, source)
        kt = -cumulant4(prob, tval, tval, tval, tval)
        assert kt >= 0
        for q in (1, 2):
            tilted = tilt(prob, [q*x for x in tval])
            for i, j in itertools.product(range(4), repeat=2):
                a, b = value[i], value[j]
                d = covariance(prob, a, b)-covariance(tilted, a, b)
                assert d >= 0
                # This is stronger than CS2 because q*log_lo <= q*log(2).
                assert (8*d)**4 <= (9*(q*log_lo)**2)**4*defect[i]*defect[j]*kt**2
                count += 1
                # A positive auxiliary field one log(2) step along B.
                auxiliary = tilt(prob, [q*x+y for x, y in zip(tval, b, strict=True)])
                assert third(auxiliary, a, b, b) <= 0
                assert covariance(auxiliary, a, b) <= covariance(tilted, a, b)
                ghs_count += 1
            signed = [tuple((-1)**i*x for i, x in enumerate(profile[k])) for k in (0, 3)]
            aa, bb = (linear(spin, x) for x in signed)
            abs_a, abs_b = (linear(spin, tuple(abs(x) for x in z)) for z in signed)
            ds = covariance(prob, aa, bb)-covariance(tilted, aa, bb)
            da = covariance(prob, abs_a, abs_b)-covariance(tilted, abs_a, abs_b)
            assert abs(ds) <= da
            signed_count += 1
    return {'name': model.name, 'vertices': model.n, 'states': len(spin),
            'exact_covariance_bound': count, 'exact_ghs_auxiliary_check': ghs_count,
            'exact_signed_domination': signed_count}


def hole_check(log_lo: F) -> dict:
    full = Model('cube_full_reference', 8, cube_edge(), (1,2,3,4,2,1,4,3), (1,)*8)
    removed = {0, 1, 3}
    keep = tuple(i for i in range(8) if i not in removed)
    index = {x: i for i, x in enumerate(keep)}
    mult = {x: 0 for x in keep}
    edge = []
    for x, y, p, q in full.edge:
        if x in index and y in index:
            edge.append((index[x], index[y], p, q))
        elif (x in index) != (y in index):
            mult[x if x in index else y] += 1
    hole = Model('cube_true_hole', len(keep), tuple(edge),
                 tuple(full.detector[x] for x in keep), tuple(mult[x] for x in keep))
    sf, pf = state_table(full)
    sh, ph = state_table(hole)
    mf = linear(sf, full.detector)
    mh, th = linear(sh, hole.detector), linear(sh, hole.field)
    v = expectation(pf, mf, mf)
    delta = -cumulant4(pf, mf, mf, mf, mf)/(2*v*v)
    qh = expectation(ph, th, th)
    exact_count = 0
    for q in (1, 2, 3):
        pt = tilt(ph, [q*x for x in th])
        d = covariance(ph, mh, mh)-covariance(pt, mh, mh)
        assert d >= 0
        assert 16*d*d <= 81*(q*log_lo)**4*delta*v*v*qh*qh
        exact_count += 1
    # Two distinct detector profiles, one full-source-normalized covariance matrix.
    x = [[mp.mpf(a)/mp.sqrt(mpf(v)) for a in mh],
         [mp.mpf(a)/mp.sqrt(mpf(v)) for a in linear(sh, (1,1,2,1,1))]]
    z = [mp.mpf(a)/mp.sqrt(mpf(qh)) for a in th]
    p0 = [mpf(a) for a in ph]
    def ev(p, seq):
        return mp.fsum(a*b for a,b in zip(p, seq, strict=True))
    sigma = [[ev(p0, [a*b for a,b in zip(xi,xj,strict=True)]) for xj in x] for xi in x]
    numeric_count = 0
    for s in (mp.mpf('0'), mp.mpf('.5'), mp.mpf('2')):
        pw = [p*mp.exp(s*a) for p,a in zip(p0,z,strict=True)]
        ps = [p/mp.fsum(pw) for p in pw]
        means = [ev(ps, xi) for xi in x]
        for u in ((mp.mpf('.2'),mp.mpf('.7')), (mp.mpf('1'),mp.mpf('.5'))):
            yy = [sum(u[i]*(x[i][k]-means[i]) for i in range(2)) for k in range(len(sh))]
            psi = mp.log(ev(ps, [mp.exp(a) for a in yy]))
            gauss = sum(u[i]*u[j]*sigma[i][j] for i in range(2) for j in range(2))/2
            c = sum(u)
            dr = mpf(delta)
            ceiling = mp.mpf(9)/4*mp.sqrt(dr)*(s*s*c*c/2+s*mp.root(dr,4)*c**3/3+mp.sqrt(dr)*c**4/12)
            assert -mp.mpf('1e-60') <= gauss-psi <= ceiling+mp.mpf('1e-60')
            numeric_count += 1
        for u in ((mp.mpf('-2'),mp.mpf('.5')), (mp.mpf('-1'),mp.mpf('-1'))):
            yy = [sum(u[i]*(x[i][k]-means[i]) for i in range(2)) for k in range(len(sh))]
            psi = mp.log(ev(ps, [mp.exp(a) for a in yy]))
            assert 0 <= psi <= sum(abs(a) for a in u)**2/2+mp.mpf('1e-60')
            numeric_count += 1
    return {'true_cut_multiplicity': hole.field, 'V_original': str(v),
            'delta_original': str(delta), 'Q_hole': str(qh),
            'exact_original_unit_bound': exact_count,
            'log_mgf_80_digit_noninterval_diagnostic': numeric_count}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    mp.mp.dps = 80
    lo, hi = log_two_interval()
    models = (
        Model('disjoint_independent', 2, (), (1,0), (0,2)),
        Model('single_spin', 1, (), (3,), (2,)),
        Model('edge_zero_field_coordinate', 2, ((0,1,2,5),), (1,3), (2,0)),
        Model('inhomogeneous_path', 4, ((0,1,1,5),(1,2,2,7),(2,3,1,3)), (1,2,4,3), (1,0,2,0)),
        Model('four_cycle', 4, ((0,1,1,4),(1,2,1,4),(2,3,1,4),(0,3,1,4)), (1,2,3,1), (2,1,0,3)),
        Model('cube', 8, cube_edge(), (1,2,3,4,2,1,4,3), (1,0,2,0,0,3,0,1)),
    )
    result = [finite_check(m, lo) for m in models]
    hole = hole_check(lo)
    report = {
        'status': 'all finite checks passed',
        'review_status': 'author calibration; independent nonauthor review pending',
        'critical_model_claim': False,
        'exact_arithmetic': 'Fraction; rational Boltzmann weights and rigorous log(2) lower bound',
        'log_two_lower': str(lo), 'log_two_upper': str(hi),
        'log_two_interval_width': str(hi-lo),
        'model': result,
        'total_exact_covariance_bound': sum(r['exact_covariance_bound'] for r in result),
        'total_exact_ghs_auxiliary_check': sum(r['exact_ghs_auxiliary_check'] for r in result),
        'total_exact_signed_domination': sum(r['exact_signed_domination'] for r in result),
        'hole': hole,
        'checker_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'dependency_sha256': hashlib.sha256(Path(__file__).with_name('batch41_mixed_cavity_check.py').read_bytes()).hexdigest(),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2)+'\n', encoding='utf-8')
    print(json.dumps({k:v for k,v in report.items() if k.startswith('total_') or k=='status'}))


if __name__ == '__main__':
    main()
