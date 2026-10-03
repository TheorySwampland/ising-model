"""Exact finite checks for selected bubble/source scaling and step operators.

Run with: uv run --offline python checks/check_selected_bubble_scales.py
These checks do not determine critical susceptibilities or certify a continuum limit.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path
from typing import Sequence


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def box(lo: int, hi: int) -> list[tuple[int, int, int]]:
    return list(itertools.product(range(lo, hi), repeat=3))


def sub(x: Sequence[int], y: Sequence[int]) -> tuple[int, ...]:
    return tuple(a-b for a, b in zip(x, y))


@lru_cache(maxsize=None)
def kernel(z: tuple[int, ...]) -> Q:
    # A positive-definite rational reference kernel: integral_0^1 t^|z|_1 dt.
    # It is not identified with the critical Ising correlation.
    return Q(1, 1+sum(abs(v) for v in z))


@lru_cache(maxsize=None)
def chi(n: int) -> Q:
    return sum((kernel(z) for z in box(-n, n+1)), Q(0))


def matmul(a: list[list[Q]], b: list[list[Q]]) -> list[list[Q]]:
    bt = list(zip(*b))
    return [[sum((x*y for x, y in zip(row, col)), Q(0)) for col in bt] for row in a]


def trace4(a: list[list[Q]]) -> Q:
    aa = matmul(a, a)
    return sum((x*x for row in aa for x in row), Q(0))


def quadratic(a: list[list[Q]], v: list[Q]) -> Q:
    return sum((v[i]*a[i][j]*v[j] for i in range(len(v)) for j in range(len(v))), Q(0))


def geometry_checks() -> dict:
    counts = windows = local = 0
    for n in (1, 2, 3):
        sites = box(-n, n)
        displacements = Counter(sub(x, y) for x in sites for y in sites)
        for z, count in displacements.items():
            expected = 1
            for coordinate in z:
                expected *= max(0, 2*n-abs(coordinate))
            require(count == expected, 'ordered-pair displacement multiplicity')
            if max(map(abs, z)) <= n:
                require(Q(count, (2*n)**3) >= Q(1, 8), 'inner Rayleigh weight')
            counts += 1
        lhs = sum((Q(c, len(sites))*kernel(z)**2 for z, c in displacements.items()), Q(0))
        rhs = Q(0)
        for z in box(-2*n+1, 2*n):
            weight = Q(1)
            for coordinate in z:
                weight *= max(Q(0), 1-Q(abs(coordinate), 2*n))
            rhs += weight*kernel(z)**2
        require(lhs == rhs, 'window Rayleigh identity')
        m = chi(n)**2/n**3
        inner = sum((kernel(z)**2 for z in box(-n, n+1)), Q(0))
        require(lhs >= inner/8 >= m/216, 'bubble lower bound')
        for radius in (0, 1, n):
            row = [kernel(sub(sites[0], y))**2/m for y in sites
                   if max(map(abs, sub(sites[0], y))) <= radius]
            point_sum = sum(row, Q(0))
            # Independently integrate the step kernel on whole retained cells.
            integral = sum((Q(1, n**3)*(n**3*kernel(sub(sites[0], y))/chi(n))**2
                            for y in sites if max(map(abs, sub(sites[0], y))) <= radius), Q(0))
            require(point_sum == integral, 'near-diagonal step normalization')
            if radius == 0:
                require(integral == 1/m, 'included diagonal cell mass')
            local += 1
        windows += 1
    return {'windows': windows, 'displacement_checks': counts, 'cutoff_cell_identities': local}


def source_and_operator_case(n: int) -> dict:
    observed, source = box(-n, n), box(-2*n, 2*n)
    ch = chi(n)
    m = ch*ch/n**3
    # A plateau indicator is used for exact arithmetic only; the analytic theorem
    # chooses a smooth fixed plateau with a slightly larger support.
    raw_f = [sum((kernel(sub(x, y)) for y in source), Q(0)) for x in observed]
    potential = [x/ch for x in raw_f]
    source_variance_numerator = Q(0)
    for z in box(-4*n+1, 4*n):
        multiplicity = 1
        for coordinate in z:
            multiplicity *= max(0, 4*n-abs(coordinate))
        source_variance_numerator += multiplicity*kernel(z)
    if n == 1:
        direct = sum((kernel(sub(x, y)) for x in source for y in source), Q(0))
        require(direct == source_variance_numerator, 'source variance by direct pairs')
    v = source_variance_numerator/(n**3*ch)
    z = [x*x/(n**3*ch) for x in raw_f]  # F_i^2, avoiding square roots.
    a = sum((x*x for x in z), Q(0))
    require(a/m == sum((x**4 for x in potential), Q(0))/n**3, 'source A/m identity')
    require(all(x >= ch for x in raw_f), 'translated plateau covers the inner cube')
    require(a >= 8*m and v >= 8, 'source nondegeneracy')
    require(v <= 343*chi(6*n)/ch, 'source fixed-radius upper bound')
    c = [[kernel(sub(x, y))**2 for y in observed] for x in observed]
    b_row = max(map(sum, c))
    b_rayleigh = sum(map(sum, c))/len(c)
    require(b_rayleigh >= m/216, 'matrix lower bound')
    source_rayleigh = quadratic(c, z)/a
    require(a <= v*v*source_rayleigh, 'source/overlap covariance Cauchy--Schwarz')
    r_lower = a/(b_row*v*v)
    r_upper = a/(max(b_rayleigh, source_rayleigh)*v*v)
    require(0 < r_lower <= r_upper <= 1, 'certified source-ratio interval')
    t = [[entry/m for entry in row] for row in c]
    fourth = trace4(c)
    require(trace4(t) == fourth/m**4, 'full normalized fourth trace')
    if n == 1:
        repeated = [[t[i//2][j//2]/2 for j in range(2*len(t))] for i in range(2*len(t))]
        require(trace4(repeated) == trace4(t), 'step refinement preserves nonzero spectrum trace')
    return {
        'N': n, 'observed_sites': len(observed), 'source_sites': len(source),
        'reference_kernel': '1/(1+ell1_distance); not the critical Ising kernel',
        'chi_N': str(ch), 'm_N': str(m),
        'B_over_m_lower': str(b_rayleigh/m), 'B_over_m_upper': str(b_row/m),
        'V': str(v), 'A_over_m': str(a/m),
        'source_ratio_lower': str(r_lower), 'source_ratio_upper': str(r_upper),
        'normalized_fourth_trace': str(fourth/m**4),
    }


def selector_checks() -> dict:
    # n=t^4, a=7/4, b=5/2, chi_n=n^2: all maximizer comparisons are rational.
    # This tests finite maximizer algebra, not actual critical scale selection.
    checks = 0
    for s in range(1, 9):
        scores = {t: Q(t**8, t**7+Q(t**10, s**3)) for t in range(1, 41)}
        best = max(scores, key=scores.get)
        mix = Q(best, s)**3
        for t in scores:
            ratio = Q(t, best)
            exact = (ratio**7+mix*ratio**10)/(1+mix)
            require(ratio**8 <= exact, 'maximizer inequality')
            require(exact <= (ratio**7 if t <= best else ratio**10), 'inner/outer powers')
            checks += 1
    thresholds = 0
    for a in (Q(7, 4), Q(15, 8), Q(31, 16), Q(2)):
        p = 6-2*a
        require(3-p == 2*a-3, 'Schur exponent')
        require(9-4*p == 8*a-15, 'fourth Schatten exponent')
        require((9-4*p > 0) == (a > Q(15, 8)), 'strict fourth Schatten threshold')
        thresholds += 3
    return {'finite_maximizer_comparisons': checks, 'exact_exponent_checks': thresholds}


def independent_ising_check() -> dict:
    coordinates = list(itertools.product((0, 1), repeat=3))
    edges = [(i, j) for i in range(8) for j in range(i)
             if sum(abs(coordinates[i][k]-coordinates[j][k]) for k in range(3)) == 1]
    source = (1, 2, 0, 1, 0, 0, 3, 1)
    atoms = []
    for bits in range(256):
        spin = tuple(1-2*((bits >> j)&1) for j in range(8))
        weight = 2**sum(spin[i] == spin[j] for i, j in edges)  # tanh K=1/3.
        magnet = sum(w*x for w, x in zip(source, spin))
        atoms.append((spin, weight, magnet))
    normal = sum(w for x, w, magnet in atoms)
    g = [[Q(sum(w*x[i]*x[j] for x, w, magnet in atoms), normal) for j in range(8)] for i in range(8)]
    f = [Q(sum(w*magnet*x[i] for x, w, magnet in atoms), normal) for i in range(8)]
    variance = Q(sum(w*magnet*magnet for x, w, magnet in atoms), normal)
    pair_sources = [0]*8
    pair_covariances = [[0]*8 for _ in range(8)]
    for x, px, mx in atoms:
        for y, py, my in atoms:
            overlaps = [a*b for a, b in zip(x, y)]
            product_weight = px*py
            for i in range(8):
                pair_sources[i] += product_weight*mx*my*overlaps[i]
                for j in range(8):
                    pair_covariances[i][j] += product_weight*overlaps[i]*overlaps[j]
    for i in range(8):
        require(Q(pair_sources[i], normal**2) == f[i]**2, 'original source overlap covariance')
        for j in range(8):
            require(Q(pair_covariances[i][j], normal**2) == g[i][j]**2, 'original replica covariance')
    c = [[entry*entry for entry in row] for row in g]
    z = [entry*entry for entry in f]
    a = sum((entry*entry for entry in z), Q(0))
    require(a*a <= variance*variance*quadratic(c, z), 'actual Ising source ratio inequality')
    return {'vertices': 8, 'edges': len(edges), 'tanh_K': '1/3',
            'original_replica_pairs': 256**2, 'replica_covariance_checks': 64,
            'source_covariance_checks': 8, 'source_ratio_cauchy_checks': 1}


def coulomb_ball_check() -> dict:
    # Integrate r^2(1-r^2/3)^4 exactly, with pi/amplitude powers cancelled.
    integral = sum((Q(math.comb(4, k)*(-1)**k, 3**k*(3+2*k))
                    for k in range(5)), Q(0))
    require(integral == Q(13712, 93555), 'Coulomb ball polynomial integral')
    v_coefficient = Q(32, 15)
    a_coefficient = 64*integral
    lower = a_coefficient/(4*v_coefficient**2)
    require(lower == Q(4285, 8316), 'Coulomb ball source-ratio lower bound')
    require(lower-Q(1, 2) == Q(127, 8316), 'strict smoothing margin')
    return {'polynomial_integral': str(integral), 'ratio_lower_bound': str(lower),
            'margin_above_one_half': str(lower-Q(1, 2)),
            'scope': 'Exact continuum reference integral; critical Coulomb tangent is an explicit hypothesis.'}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write-results', type=Path)
    args = parser.parse_args()
    report = {
        'baseline': 'a14d131f7cc5692bd24357bd6f047c1e80862481',
        'arithmetic': 'Integers and Fraction; no approximate eigenvalue acceptance.',
        'geometry': geometry_checks(),
        'reference_operator_source_cases': [source_and_operator_case(n) for n in (1, 2)],
        'selector': selector_checks(),
        'original_ising': independent_ising_check(),
        'coulomb_ball': coulomb_ball_check(),
        'all_checks_passed': True,
        'scope': ('Analytic proofs establish the all-size implications. Finite checks do not establish '
                  'rho>3/2, the critical covariance-tangent hypothesis, a positive contrast area, '
                  'or any conformal scaling limit.'),
        'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    text = json.dumps(report, indent=2)+'\n'
    print(text, end='')
    if args.write_results:
        args.write_results.parent.mkdir(parents=True, exist_ok=True)
        args.write_results.write_text(text, encoding='utf-8')


if __name__ == '__main__':
    main()
