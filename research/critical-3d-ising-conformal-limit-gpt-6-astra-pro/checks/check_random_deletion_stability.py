"""Exact checks for source-loss operator estimates and current occupation energy.

Run with uv run --offline python checks/check_random_deletion_stability.py.
The analytic continuum/capacity limits are proved separately, not certified by
these finite tests. All acceptance arithmetic is integer or Fraction.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt
from pathlib import Path


def check(condition, message):
    if not condition:
        raise AssertionError(message)


def bits(mask, n):
    return [i for i in range(n) if mask & (1 << i)]


def psd(matrix):
    a = [list(row) for row in matrix]
    while a:
        check(all(a[i][i] >= 0 for i in range(len(a))), 'negative PSD pivot')
        for i in range(len(a)):
            if not a[i][i]:
                check(not any(a[i]), 'zero pivot with nonzero row')
        k = next((i for i in range(len(a)) if a[i][i]), None)
        if k is None:
            return
        other = [i for i in range(len(a)) if i != k]
        pivot = a[k][k]
        a = [[a[i][j]-a[i][k]*a[k][j]/pivot for j in other] for i in other]


def rational_sqrt_upper(x):
    if x == 0:
        return F(0)
    # ceil(sqrt(numerator*denominator))/denominator; no rounded eigenvalues.
    v = x.numerator*x.denominator
    r = isqrt(v)
    if r*r != v:
        r += 1
    return F(r, x.denominator)


def spin_table(n, edges, weights, removed=0):
    active = bits(((1 << n)-1)^removed, n)
    total = second = fourth = 0
    f = [0]*n
    g = [[0]*n for _ in range(n)]
    for signs in itertools.product((-1, 1), repeat=len(active)):
        x = [0]*n
        for i, s in zip(active, signs):
            x[i] = s
        mass = 1
        for i, j, t in edges:
            if x[i] and x[j]:
                mass *= t.denominator+t.numerator*x[i]*x[j]
        m = sum(weights[i]*x[i] for i in active)
        total += mass
        second += mass*m*m
        fourth += mass*m**4
        for i in active:
            f[i] += mass*m*x[i]
            for j in active:
                g[i][j] += mass*x[i]*x[j]
    return (F(second, total), F(fourth, total),
            [F(v, total) for v in f], [[F(v, total) for v in row] for row in g])


def marked_component_law(n, edges, weights, variance, spin_g):
    """Sum the full 2K-current counts by parity/support, using a bitset BFS.

    The three edge classes have weights b^2-a^2, 2a^2, 2ab for tanh K=a/b.
    This is exact summation over all counts, not a current cutoff.
    """
    source = defaultdict(int)
    normalizers = defaultdict(int)
    states = 0
    for labels in itertools.product(range(3), repeat=len(edges)):
        mass, boundary = 1, 0
        adjacency = [0]*n
        for kind, (i, j, t) in zip(labels, edges):
            a, b = t.numerator, t.denominator
            mass *= (b*b-a*a, 2*a*a, 2*a*b)[kind]
            if kind:
                adjacency[i] |= 1 << j
                adjacency[j] |= 1 << i
            if kind == 2:
                boundary ^= (1 << i) ^ (1 << j)
        if not mass:
            continue
        unseen = (1 << n)-1
        components = []
        while unseen:
            frontier = unseen & -unseen
            group = 0
            while frontier:
                group |= frontier
                neighbors = 0
                for i in bits(frontier, n):
                    neighbors |= adjacency[i]
                frontier = neighbors & ~group
            unseen &= ~group
            components.append(group)
        mass *= 2**len(components)
        normalizers[boundary] += mass
        states += 1
        if boundary == 0:
            for group in components:
                source[group] += mass*sum(weights[i]**2 for i in bits(group, n))
        elif boundary.bit_count() == 2:
            i, j = bits(boundary, n)
            group = next(c for c in components if c & (1 << i))
            check(group & (1 << j), 'source component connected')
            source[group] += mass*2*weights[i]*weights[j]
    z = normalizers[0]
    for i in range(n):
        for j in range(n):
            check(F(normalizers[(1 << i) ^ (1 << j)], z) == spin_g[i][j],
                  'independent spin/current normalizer')
    law = {s: F(mass, 1)/(variance*z) for s, mass in source.items() if mass}
    check(sum(law.values()) == 1, 'marked law total mass')
    return law, states


def norm_certificate(a, bound):
    n = len(a)
    for sign in (-1, 1):
        psd([[(bound if i == j else 0)+sign*a[i][j] for j in range(n)] for i in range(n)])


def deterministic_checks(coords, edges, weights, observed, counters):
    n = len(coords)
    base = spin_table(n, edges, weights)
    variance, _, _, g = base
    scale = max(2, 1+max(max(x) for x in coords))
    chi = max(map(sum, g))  # A finite test normalization, not a critical estimate.
    cell = F(1, scale**3)
    prefactor = F(scale**3, 1)/chi
    h = [[prefactor*g[i][j] for j in observed] for i in observed]
    plateau = min(weights[i] for i in observed)
    check(plateau > 0, 'test has positive source plateau')
    o = len(observed)
    for removed in range(1 << n):
        sub = spin_table(n, edges, weights, removed)
        vg, _, _, gr = sub
        e = (variance-vg)/F(scale**3, 1)/chi
        check(e >= 0, 'source variance monotonicity')
        hr = [[prefactor*gr[i][j] for j in observed] for i in observed]
        d = [[h[i][j]-hr[i][j] for j in range(o)] for i in range(o)]
        check(all(x >= 0 for row in d for x in row), 'entrywise GKS deletion comparison')
        mass = cell*cell*sum(map(sum, d))
        check(plateau*plateau*mass <= e, 'source loss controls complete kernel L1 mass')
        for power in (1, 2):
            gap = [[h[i][j]**power-hr[i][j]**power for j in range(o)] for i in range(o)]
            for radius in (0, 1, 2):
                near = [[max(abs(coords[observed[i]][k]-coords[observed[j]][k]) for k in range(3)) <= radius
                         for j in range(o)] for i in range(o)]
                near_row = max(sum((cell*gap[i][j] for j in range(o) if near[i][j]), F(0)) for i in range(o))
                far_hs2 = cell*cell*sum((gap[i][j]**2 for i in range(o) for j in range(o) if not near[i][j]), F(0))
                maximum = max((h[i][j] for i in range(o) for j in range(o) if not near[i][j]), default=F(0))
                check(far_hs2 <= power**2*maximum**(2*power-1)*mass, 'far-field Hilbert-Schmidt mass bound')
                for i in range(o):
                    for j in range(o):
                        check(gap[i][j]**2 <= power**2*h[i][j]**(2*power-1)*d[i][j], 'power difference inequality')
                norm_certificate([[cell*x for x in row] for row in gap], near_row+rational_sqrt_upper(far_hs2))
                counters['full_operator_PSD_certificates'] += 2
                counters['near_far_mass_checks'] += 1
        counters['all_deleted_domains'] += 1
        counters['dominated_kernel_entries'] += o*o
    return base


def occupation_checks(name, coords, edges, weights, observed, base, counters):
    n = len(coords)
    v, fourth, f, g = base
    law, states = marked_component_law(n, edges, weights, v, g)
    counters['parity_support_current_states'] += states
    scale = max(2, 1+max(max(x) for x in coords))
    chi = max(map(sum, g))
    kernel = [[F(scale, 1+max(abs(coords[i][k]-coords[j][k]) for k in range(3))) for j in observed] for i in observed]
    pair = [[sum((prob for s, prob in law.items() if s & (1 << i) and s & (1 << j)), F(0))
             for j in observed] for i in observed]
    mean_mass = sum((f[i]**2 for i in observed), F(0))/(chi*v)
    second_mass = sum(map(sum, pair))/(chi*chi)
    expected_energy = sum((kernel[i][j]*pair[i][j] for i in range(len(observed)) for j in range(len(observed))), F(0))/(chi*chi)
    bound_energy = sum((2*kernel[a][b]*g[i][j]*f[i]*f[j]/v for a, i in enumerate(observed) for b, j in enumerate(observed)), F(0))/(chi*chi)
    check(expected_energy <= bound_energy, 'source-weighted regularized Riesz energy')
    records = {}
    for s, prob in law.items():
        retained = [a for a, i in enumerate(observed) if s & (1 << i)]
        mass = F(len(retained), 1)/chi
        energy = sum((kernel[i][j] for i in retained for j in retained), F(0))/(chi*chi)
        deleted_v = spin_table(n, edges, weights, s)[0]
        loss = 1-deleted_v/v
        records[s] = (prob, mass, energy, loss)
    check(sum(prob*mass for prob, mass, energy, loss in records.values()) == mean_mass, 'occupation first moment')
    check(sum(prob*mass**2 for prob, mass, energy, loss in records.values()) == second_mass, 'occupation second moment')
    check(sum(prob*energy for prob, mass, energy, loss in records.values()) == expected_energy, 'occupation energy direct sum')
    delta = (3*v*v-fourth)/(2*v*v)
    check(sum(prob*loss for prob, mass, energy, loss in records.values()) == delta, 'current deletion identity')
    for a, i in enumerate(observed):
        check(pair[a][a] == f[i]**2/v, 'first visitation')
        for b, j in enumerate(observed):
            check(pair[a][b] <= 2*g[i][j]*f[i]*f[j]/v, 'second visitation')
            counters['visitation_bounds'] += 1
    if mean_mass:
        p0 = mean_mass**2/(4*second_mass)
        ceiling = 2*expected_energy/p0
        cap_lower = mean_mass**2*p0/(8*expected_energy)
        event = sum((prob for prob, mass, energy, loss in records.values()
                     if mass >= mean_mass/2 and energy <= ceiling), F(0))
        check(event >= p0/2, 'positive capacity-trial event probability')
        for prob, mass, energy, loss in records.values():
            if mass >= mean_mass/2 and energy <= ceiling:
                check(mass**2/energy >= cap_lower, 'capacity variational trial lower bound')
                counters['positive_capacity_trial_checks'] += 1
        for eps in (F(1, 10), F(1, 2), F(1)):
            joint = sum((prob for prob, mass, energy, loss in records.values()
                         if mass >= mean_mass/2 and energy <= ceiling and loss <= eps), F(0))
            check(joint >= p0/2-delta/eps, 'capacity and small-loss intersection bound')
            counters['joint_capacity_loss_checks'] += 1
        # E (mass^2/energy) >= (E mass)^2/E energy; zero masses contribute zero.
        average_trial = sum((prob*mass**2/energy for prob, mass, energy, loss in records.values() if mass), F(0))
        check(average_trial >= mean_mass**2/expected_energy, 'averaged capacity trial Cauchy-Schwarz')
    else:
        p0 = cap_lower = F(0)
    counters['current_deletion_identities'] += 1
    return {'model': name, 'source_mass_mean': str(mean_mass), 'source_mass_second_moment': str(second_mass),
            'regularized_energy_mean': str(expected_energy), 'energy_two_visit_bound': str(bound_energy),
            'defect': str(delta), 'positive_trial_probability_lower': str(p0/2), 'capacity_trial_lower': str(cap_lower)}


def exponent_checks():
    count = 0
    for a in (F(8, 5), F(7, 4), F(19, 10), F(39, 20), F(199, 100)):
        b = 3-a
        for power in (1, 2):
            beta = 3-power*b
            eta = beta/(a+3)
            check(beta > 0 and eta > 0, 'integrable power threshold')
            check(eta == F(1, 2)-(F(2*power-1, 2)*b)/(a+3), 'near/far optimized exponents')
            count += 1
        if a > F(15, 8):
            near = (8*a-15)/4
            exponent = (8*a-15)/(4*a+6)
            check(2*near/(2*a+3) == exponent, 'Schatten near exponent')
            check(F(1, 2)-3*(3-a)/(2*a+3) == exponent, 'Schatten far exponent')
            count += 2
    return count


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--write-results', type=Path)
    args = parser.parse_args()
    cases = [
        ('one_vertex', [(0,0,0)], [], [2], [0]),
        ('edge', [(0,0,0),(1,0,0)], [(0,1,F(1,2))], [1,2], [0,1]),
        ('path_hidden', [(0,0,0),(1,0,0),(2,0,0),(3,0,0)], [(0,1,F(1,3)),(1,2,F(1,2)),(2,3,F(2,3))], [1,3,2,1], [0,2,3]),
        ('square', [(0,0,0),(1,0,0),(1,1,0),(0,1,0)], [(0,1,F(1,3)),(1,2,F(1,3)),(2,3,F(1,3)),(3,0,F(1,3))], [1,1,1,1], [0,1,2,3]),
        ('square_leaf', [(0,0,0),(1,0,0),(1,1,0),(0,1,0),(0,2,0)], [(0,1,F(2,3)),(1,2,F(2,3)),(2,3,F(2,3)),(3,0,F(2,3)),(3,4,F(2,3))], [1,2,1,3,2], [0,2,4]),
        ('shared_squares', [(0,0,0),(1,0,0),(1,1,0),(0,1,0),(2,0,0),(2,1,0)], [(0,1,F(1,3)),(1,2,F(1,3)),(2,3,F(1,3)),(3,0,F(1,3)),(1,4,F(1,3)),(4,5,F(1,3)),(5,2,F(1,3))], [1,1,2,1,2,1], [0,2,4,5]),
        ('disconnected_zero', [(0,0,0),(1,0,0),(2,0,0)], [(0,1,F(0)),(1,2,F(1,2))], [2,1,3], [0,1,2]),
    ]
    counters = defaultdict(int)
    examples = []
    for name, coords, edges, weights, observed in cases:
        base = deterministic_checks(coords, edges, weights, observed, counters)
        examples.append(occupation_checks(name, coords, edges, weights, observed, base, counters))
    # A cubic-cell test includes all deterministic deletions but no expensive current enumeration.
    cube = list(itertools.product(range(2), repeat=3))
    edges = [(i,j,F(1,3)) for i,x in enumerate(cube) for j,y in enumerate(cube)
             if i < j and sum(abs(a-b) for a,b in zip(x,y)) == 1]
    deterministic_checks(cube, edges, [1]*8, [0,2,5,7], counters)
    # A deletion difference is not a positive-semidefinite matrix, and deletion
    # is not Gaussian conditioning even for a single surviving spin.
    _, _, _, g = spin_table(2, [(0,1,F(1,2))], [1,1])
    _, _, _, gr = spin_table(2, [(0,1,F(1,2))], [1,1], 1)
    difference = [[g[i][j]-gr[i][j] for j in range(2)] for i in range(2)]
    det = difference[0][0]*difference[1][1]-difference[0][1]**2
    check(det == -F(1,4), 'non-Loewner deletion guard')
    check(gr[1][1] == 1 and g[1][1]-g[0][1]**2/g[0][0] == F(3,4), 'not a Schur complement')
    # Finite scalar identities for continuum interpolation and singular charges.
    count = exponent_checks()
    for N in (2,3,5):
        for chi in (F(N), F(N*N), F(N*N+1,2)):
            for cardinality in (1,N,N*N):
                mass = F(cardinality)/chi
                density_l2 = F(N**3*cardinality)/(chi*chi)
                check(density_l2 == F(N**3)/chi*mass, 'occupation density L2 normalization')
                counters['singular_test_normalization_checks'] += 1
    report = {'baseline': 'a13695f868601bf82583e154f82753e3525d7f54',
              'arithmetic': 'Exact integer spin and current-support sums; Fraction PSD Schur certificates. No rounded spectral acceptance.',
              'models': len(cases)+1, **dict(counters), 'optimized_exponent_identities': count,
              'non_Loewner_guard_determinant': str(det), 'examples': examples,
              'all_checks_passed': True,
              'scope': 'Finite checks verify deletion mass, full signed operator bounds and occupation-energy identities. Analytic rates, limiting random measures and capacity statements rely on the written proofs; no critical exponent or non-Gaussian limit is certified.',
              'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    text = json.dumps(report, indent=2)+'\n'
    print(text, end='')
    if args.write_results:
        args.write_results.parent.mkdir(parents=True, exist_ok=True)
        args.write_results.write_text(text)


if __name__ == '__main__':
    main()
