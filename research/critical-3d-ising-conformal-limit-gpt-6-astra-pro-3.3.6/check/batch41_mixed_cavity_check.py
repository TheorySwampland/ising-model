#!/usr/bin/env python3
"""Finite calibration of the B41 mixed-cumulant and marked-response argument.

Zero-field moment and Hankel tests use exact integer/Fraction arithmetic.
Positive-field and complex-field evaluations use mpmath and are diagnostics,
not interval certificates or a critical-scaling proof. No random sampling.
Run with: uv run --no-project python <this-file> --output <result.json>
"""
from __future__ import annotations

import argparse
import itertools
import json
import math
from dataclasses import dataclass
from fractions import Fraction as F
from pathlib import Path
from typing import Sequence

import mpmath as mp


@dataclass(frozen=True)
class Model:
    name: str
    n: int
    # Edge parameter is tanh(J)=p/q, not a claimed critical coupling.
    edge: tuple[tuple[int, int, int, int], ...]
    detector: tuple[int, ...]
    field: tuple[int, ...]


def cube_edge() -> tuple[tuple[int, int, int, int], ...]:
    return tuple((x, x ^ (1 << k), 1, 4)
                 for x in range(8) for k in range(3) if not (x & (1 << k)))


def state_table(model: Model) -> tuple[list[tuple[int, ...]], list[F]]:
    if model.n != len(model.detector) or model.n != len(model.field):
        raise ValueError('Source length must equal vertex count.')
    if any(x < 0 for x in model.detector + model.field):
        raise ValueError('The tested source must be nonnegative.')
    spin = list(itertools.product((-1, 1), repeat=model.n))
    weight: list[int] = []
    for s in spin:
        value = 1
        for i, j, p, q in model.edge:
            if not (0 <= i < j < model.n and 0 <= p < q):
                raise ValueError('Invalid finite ferromagnetic edge.')
            value *= q + p * s[i] * s[j]
        weight.append(value)
    z = sum(weight)
    return spin, [F(x, z) for x in weight]


def linear(spin: Sequence[tuple[int, ...]], a: Sequence[int]) -> list[int]:
    return [sum(x*y for x, y in zip(s, a, strict=True)) for s in spin]


def expectation(prob: Sequence[F], *value: Sequence[int | F]) -> F:
    return sum((p * math.prod(row) for p, row in
                zip(prob, zip(*value, strict=True), strict=True)), F(0))


def cumulant4(prob: Sequence[F], a: Sequence[int], b: Sequence[int],
              c: Sequence[int], d: Sequence[int]) -> F:
    return (expectation(prob, a, b, c, d)
            - expectation(prob, a, b) * expectation(prob, c, d)
            - expectation(prob, a, c) * expectation(prob, b, d)
            - expectation(prob, a, d) * expectation(prob, b, c))


def determinant(matrix: list[list[F]]) -> F:
    a = [row[:] for row in matrix]
    value = F(1)
    n = len(a)
    for k in range(n):
        pivot = next((i for i in range(k, n) if a[i][k]), None)
        if pivot is None:
            return F(0)
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            value = -value
        p = a[k][k]
        value *= p
        for i in range(k+1, n):
            r = a[i][k] / p
            for j in range(k+1, n):
                a[i][j] -= r * a[k][j]
    return value


def principal_minor_check(matrix: list[list[F]]) -> int:
    n = len(matrix)
    assert all(matrix[i][j] == matrix[j][i] for i in range(n) for j in range(n))
    count = 0
    for size in range(1, n+1):
        for idx in itertools.combinations(range(n), size):
            det = determinant([[matrix[i][j] for j in idx] for i in idx])
            assert det >= 0, f'Negative exact principal minor: {det}'
            count += 1
    return count


def mpf(q: int | F) -> mp.mpf:
    q = F(q)
    return mp.mpf(q.numerator) / q.denominator


def calibration(model: Model) -> dict:
    spin, prob = state_table(model)
    m = linear(spin, model.detector)
    t = linear(spin, model.field)
    source = [model.detector, model.field,
              tuple(1 for _ in range(model.n)),
              tuple((i % 3) + 1 for i in range(model.n))]
    value = [linear(spin, a) for a in source]
    kdiag = [-cumulant4(prob, a, a, a, a) for a in value]
    holder_count = 0
    for idx in itertools.product(range(len(value)), repeat=4):
        k = -cumulant4(prob, *(value[i] for i in idx))
        assert k >= 0
        assert k**4 <= math.prod(kdiag[i] for i in idx)
        holder_count += 1

    # Check slice matrices on the four listed source profiles. PSD tests
    # all signed combinations in this span, not the full vertex space
    # or an arbitrary pair-flattening of the fourth tensor.
    slice_count = 0
    for a, b in itertools.combinations_with_replacement(value, 2):
        matrix = [[-cumulant4(prob, a, b, c, d) for d in value] for c in value]
        slice_count += principal_minor_check(matrix)

    # Exact division of N(z)=E[M exp(zT)] by Z(z)=E[exp(zT)].
    order = 11
    numerator = [expectation(prob, m, [x**j for x in t]) / math.factorial(j)
                 for j in range(order+1)]
    denominator = [expectation(prob, [x**j for x in t]) / math.factorial(j)
                   for j in range(order+1)]
    coefficient: list[F] = []
    for j in range(order+1):
        coefficient.append(numerator[j] - sum(
            (denominator[k] * coefficient[j-k] for k in range(1, j+1)), F(0)))
    assert all(coefficient[j] == 0 for j in range(0, order+1, 2))
    moment = [(-1)**j * coefficient[2*j+1] for j in range(6)]
    assert all(x >= 0 for x in moment)
    hankel_count = 0
    for shift in (0, 1):
        hankel_count += principal_minor_check(
            [[moment[i+j+shift] for j in range(3)] for i in range(3)])
    b = expectation(prob, m, t)
    k13 = -cumulant4(prob, m, t, t, t)
    assert moment[0] == b and 6 * moment[1] == k13

    # Generic normalization is the full detector variance of this model.
    v = expectation(prob, m, m)
    q = expectation(prob, t, t)
    delta = kdiag[0] / (2*v*v) if v else F(0)
    exact_mixed_power_check = (k13**4 <= (2**4) * delta * v*v * q**6)
    assert exact_mixed_power_check

    real_result = []
    for s in (mp.mpf('0.0001'), mp.mpf('.1'), mp.mpf('.5'),
              mp.mpf('1'), mp.mpf('3'), mp.mpf('10')):
        if q == 0:
            z = s
        else:
            z = s / mp.sqrt(mpf(q))
        shift = max(z*x for x in t)
        w = [mpf(p) * mp.exp(z*x-shift) for p, x in zip(prob, t, strict=True)]
        response = mp.fsum(a*x for a, x in zip(w, m, strict=True)) / mp.fsum(w)
        tangent = z*mpf(b)
        lower = tangent / (1+z*z*mpf(k13)/(6*mpf(b))) if b else mp.mpf(0)
        error_ceiling = z**3*mpf(k13)/6
        tolerance = mp.mpf('1e-60') * max(1, abs(tangent), abs(response), abs(lower))
        assert response + tolerance >= lower
        assert tangent + tolerance >= response
        assert tangent-response <= error_ceiling+tolerance
        if v and q:
            normalized_error = (tangent-response) / mp.sqrt(mpf(v))
            uniform_ceiling = s**3 * mp.root(mpf(delta), 4) / 3
            assert normalized_error <= uniform_ceiling+tolerance
        else:
            normalized_error = uniform_ceiling = mp.mpf(0)
        real_result.append({
            's': mp.nstr(s, 10), 'field_z': mp.nstr(z, 30),
            'response': mp.nstr(response, 30),
            'stieltjes_lower': mp.nstr(lower, 30),
            'linear_upper': mp.nstr(tangent, 30),
            'normalized_error': mp.nstr(normalized_error, 30),
            'uniform_ceiling': mp.nstr(uniform_ceiling, 30),
        })
    complex_result = []
    for re, im in (('.03', '.5'), ('.03', '2'), ('.2', '4'), ('1', '8')):
        z = mp.mpc(re, im)
        w = [mpf(p)*mp.exp(z*x) for p, x in zip(prob, t, strict=True)]
        response = mp.fsum(a*x for a, x in zip(w, m, strict=True))/mp.fsum(w)
        assert mp.re(response) >= -mp.mpf('1e-60')
        complex_result.append({'z': str(z), 'real_part': mp.nstr(mp.re(response), 30)})
    return {
        'model': model.name, 'vertex_count': model.n, 'edge': model.edge,
        'detector': model.detector, 'field': model.field,
        'configuration_count': len(spin), 'B': str(b), 'K13': str(k13),
        'V': str(v), 'Q': str(q), 'delta': str(delta),
        'stieltjes_moment_0_to_5': [str(x) for x in moment],
        'exact_holder_checks': holder_count,
        'exact_slice_principal_minors': slice_count,
        'exact_hankel_principal_minors': hankel_count,
        'exact_original_unit_mixed_bound': exact_mixed_power_check,
        'real_field_diagnostic': real_result, 'complex_field_diagnostic': complex_result,
    }


def hole_calibration() -> dict:
    """Keep the full cube normalization while deleting a connected 3-site hole."""
    full = Model('cube_full_reference', 8, cube_edge(),
                 (1, 2, 3, 4, 2, 1, 4, 3), (1,)*8)
    removed = {0, 1, 3}
    keep = tuple(i for i in range(8) if i not in removed)
    index = {x: i for i, x in enumerate(keep)}
    multiplicity = {x: 0 for x in keep}
    edge = []
    for x, y, p, q in full.edge:
        if x in index and y in index:
            edge.append((index[x], index[y], p, q))
        elif (x in index) != (y in index):
            multiplicity[x if x in index else y] += 1
    hole = Model('cube_connected_hole_with_true_cut_multiplicity', len(keep),
                 tuple(edge), tuple(full.detector[x] for x in keep),
                 tuple(multiplicity[x] for x in keep))
    sf, pf = state_table(full)
    sh, ph = state_table(hole)
    mf = linear(sf, full.detector)
    mh, th = linear(sh, hole.detector), linear(sh, hole.field)
    v = expectation(pf, mf, mf)
    kh = -cumulant4(ph, mh, mh, mh, mh)
    kfull = -cumulant4(pf, mf, mf, mf, mf)
    q = expectation(ph, th, th)
    b = expectation(ph, mh, th)
    k13 = -cumulant4(ph, mh, th, th, th)
    delta = kfull/(2*v*v)
    assert 0 <= kh <= kfull
    assert 0 <= b*b <= v*q
    assert k13**4 <= 16*delta*v*v*q**6
    output = []
    for s in (mp.mpf('.1'), mp.mpf('1'), mp.mpf('5')):
        z = s/mp.sqrt(mpf(q))
        weight = [mpf(p)*mp.exp(z*t) for p, t in zip(ph, th, strict=True)]
        zsum = mp.fsum(weight)
        mean_m = mp.fsum(x*m for x, m in zip(weight, mh, strict=True))/zsum
        mean_t = mp.fsum(x*t for x, t in zip(weight, th, strict=True))/zsum
        mean_mt = mp.fsum(x*m*t for x, m, t in zip(weight, mh, th, strict=True))/zsum
        r = mpf(b)/mp.sqrt(mpf(v*q))
        gap = s*r-mean_m/mp.sqrt(mpf(v))
        kernel_gap = r-(mean_mt-mean_m*mean_t)/mp.sqrt(mpf(v*q))
        ceiling = s**3*mp.root(mpf(delta), 4)/3
        kernel_ceiling = s**2*mp.root(mpf(delta), 4)
        assert -mp.mpf('1e-60') <= gap <= ceiling+mp.mpf('1e-60')
        assert -mp.mpf('1e-60') <= kernel_gap <= kernel_ceiling+mp.mpf('1e-60')
        output.append({'s': str(s), 'mean_gap': mp.nstr(gap, 30),
                       'mean_ceiling': mp.nstr(ceiling, 30),
                       'covariance_gap': mp.nstr(kernel_gap, 30),
                       'covariance_ceiling': mp.nstr(kernel_ceiling, 30)})
    signed = Model('signed_direction_boundary', 2, ((0, 1, 9, 10),), (1, 1), (1, 1))
    ss, ps = state_table(signed)
    d = linear(ss, (1, -1))
    signed_kappa = cumulant4(ps, d, d, d, d)
    assert signed_kappa == F(17, 25) > 0
    return {'removed_original_vertices': sorted(removed), 'retained_original_vertices': keep,
            'true_cut_multiplicity': hole.field, 'V_original': str(v), 'Q_hole': str(q),
            'K4_original': str(kfull), 'K4_hole': str(kh), 'K13_hole': str(k13),
            'raw_order_and_original_unit_checks': True,
            'normalized_field_diagnostic': output,
            'signed_direction_counterexample_kappa4': str(signed_kappa)}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    mp.mp.dps = 80
    models = (
        Model('independent_disjoint_zero_response', 2, (), (1, 0), (0, 2)),
        Model('single_spin', 1, (), (3,), (2,)),
        Model('unequal_edge_and_zero_field_coordinate', 2,
              ((0, 1, 2, 5),), (1, 3), (2, 0)),
        Model('inhomogeneous_four_path', 4,
              ((0, 1, 1, 5), (1, 2, 2, 7), (2, 3, 1, 3)),
              (1, 2, 4, 3), (1, 0, 2, 0)),
        Model('four_cycle_boundary_multiplicity', 4,
              ((0, 1, 1, 4), (1, 2, 1, 4), (2, 3, 1, 4), (0, 3, 1, 4)),
              (1, 2, 3, 1), (2, 1, 0, 3)),
        Model('cubic_eight_vertex_nonconstant_detector', 8,
              cube_edge(), (1, 2, 3, 4, 2, 1, 4, 3), (1, 0, 2, 0, 0, 3, 0, 1)),
    )
    result = [calibration(model) for model in models]
    report = {
        'status': 'all finite calibration checks passed',
        'proof_status': 'author calibration only; no independent review',
        'critical_scaling_claim': False,
        'arithmetic': {'moments': 'exact Fraction', 'field_evaluations': '80-digit mpmath, non-interval'},
        'model_count': len(result),
        'exact_holder_checks': sum(x['exact_holder_checks'] for x in result),
        'exact_slice_principal_minors': sum(x['exact_slice_principal_minors'] for x in result),
        'exact_hankel_principal_minors': sum(x['exact_hankel_principal_minors'] for x in result),
        'model': result,
        'hole_and_signed_scope': hole_calibration(),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False)+'\n', encoding='utf-8')
    print(json.dumps({k: v for k, v in report.items() if k not in ('model', 'hole_and_signed_scope')}, ensure_ascii=False))


if __name__ == '__main__':
    main()
