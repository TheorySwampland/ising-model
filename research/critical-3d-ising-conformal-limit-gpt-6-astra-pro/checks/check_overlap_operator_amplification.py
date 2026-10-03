"""Exact overlap-covariance amplification and an induced cubic realization.

Run with uv run --offline python checks/check_overlap_operator_amplification.py.
All acceptance tests use integers/Fraction; no numerical eigensolver is used.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from fractions import Fraction as Q
from math import comb, factorial
from pathlib import Path

Point = tuple[int, int, int]
Edge = tuple[Point, Point]


def integer_digest(values: tuple[int, ...]) -> str:
    """Hash exact large integers without decimal-string conversion limits."""
    h = hashlib.sha256()
    for value in values:
        raw = abs(value).to_bytes(max(1, (abs(value).bit_length() + 7) // 8), 'big')
        h.update(bytes([value < 0]))
        h.update(len(raw).to_bytes(8, 'big'))
        h.update(raw)
    return h.hexdigest()


def mean_field(n: int, t: Q, u: Q) -> tuple[Q, Q, int, str]:
    """Exact occupancy enumeration; t=tanh J and u=tanh h."""
    if n < 2 or not (0 <= t < 1 and -1 < u < 1):
        raise ValueError('Require n>=2, 0<=t<1, |u|<1')
    p, q = t.denominator + t.numerator, t.denominator - t.numerator
    a, b = u.denominator + u.numerator, u.denominator - u.numerator
    half = n*n//4
    weights = [p**k*q**(half-k) for k in range(half+1)]
    z = s2 = 0
    for k in range(n+1):
        mass = comb(n, k)*weights[half-k*(n-k)]
        z += mass
        s2 += mass*(2*k-n)**2
    g = Q(s2-n*z, n*(n-1)*z)
    baseline = 1+(n-1)*g*g
    double_weights = [p**k*q**(2*half-k) for k in range(2*half+1)]
    field_weights = [a**k*b**(n-k) for k in range(n+1)]
    facts = [factorial(k) for k in range(n+1)]
    z0 = z1 = z2 = count = 0
    for aa in range(n+1):
        for bb in range(n-aa+1):
            for cc in range(n-aa-bb+1):
                dd = n-aa-bb-cc
                k1, k2, neq = aa+bb, aa+cc, aa+dd
                overlap_sum = 2*neq-n
                multinomial = facts[n]//(facts[aa]*facts[bb]*facts[cc]*facts[dd])
                index = 2*half-k1*(n-k1)-k2*(n-k2)
                mass = multinomial*double_weights[index]*field_weights[neq]
                z0 += mass
                z1 += mass*overlap_sum
                z2 += mass*overlap_sum**2
                count += 1
    assert count == comb(n+3, 3)
    tilted_rayleigh = Q(z2*z0-z1*z1, n*z0*z0)
    return baseline, tilted_rayleigh, count, integer_digest((z, s2, z0, z1, z2))


def direct(n: int, t: Q, u: Q) -> tuple[Q, Q]:
    """Independent direct spin-pair enumeration, with normalized finite weights."""
    states = list(itertools.product((-1, 1), repeat=n))
    weights = []
    for x in states:
        mass = Q(1)
        for i in range(n):
            for j in range(i+1, n):
                mass *= 1+t*x[i]*x[j]
        weights.append(mass)
    z = sum(weights, Q(0))
    g = sum((w*x[0]*x[1] for w, x in zip(weights, states)), Q(0))/z
    z0 = z1 = z2 = Q(0)
    for x, wx in zip(states, weights):
        for y, wy in zip(states, weights):
            rho = [xi*yi for xi, yi in zip(x, y)]
            mass = wx*wy
            for r in rho:
                mass *= 1+u*r
            total = sum(rho)
            z0 += mass
            z1 += mass*total
            z2 += mass*total*total
    return 1+(n-1)*g*g, (z2/z0-(z1/z0)**2)/n


def canonical(a: Point, b: Point) -> Edge:
    return (a, b) if a < b else (b, a)


def cubic_minor(n: int) -> dict[str, int]:
    """Explicit induced nearest-neighbor graph whose strong contraction is K_n."""
    complete_edges = list(itertools.combinations(range(n), 2))
    m = len(complete_edges)
    vertices: set[Point] = set()
    edges: set[Edge] = set()
    weak: dict[Edge, tuple[int, int]] = {}

    def insert_path(points: list[Point]) -> None:
        vertices.update(points)
        for a, b in zip(points, points[1:]):
            assert sum(abs(x-y) for x, y in zip(a, b)) == 1
            edges.add(canonical(a, b))

    for i in range(n):
        insert_path([(x, 3*i, 0) for x in range(3*m+1)])
    for e, (i, j) in enumerate(complete_edges, 1):
        x = 3*e
        path = [(x, 3*i, z) for z in range(4)]
        path += [(x, y, 3) for y in range(3*i+1, 3*j+1)]
        path += [(x, 3*j, z) for z in (2, 1, 0)]
        insert_path(path)
        weak[canonical((x, 3*i+1, 3), (x, 3*i+2, 3))] = (i, j)
    # This checks all geometric nearest-neighbor edges, not just intended wires.
    induced = set()
    for x, y, z in vertices:
        for neighbor in ((x+1, y, z), (x, y+1, z), (x, y, z+1)):
            if neighbor in vertices:
                induced.add(canonical((x, y, z), neighbor))
    assert induced == edges
    parent = {p: p for p in vertices}
    size = {p: 1 for p in vertices}

    def root(p: Point) -> Point:
        while parent[p] != p:
            parent[p] = parent[parent[p]]
            p = parent[p]
        return p

    for a, b in edges - weak.keys():
        ra, rb = root(a), root(b)
        assert ra != rb, 'The strong graph should be a forest'
        if size[ra] < size[rb]:
            ra, rb = rb, ra
        parent[rb] = ra
        size[ra] += size[rb]
    representative_roots = {root((0, 3*i, 0)): i for i in range(n)}
    assert len(representative_roots) == n
    assert set(root(p) for p in vertices) == set(representative_roots)
    for (a, b), (i, j) in weak.items():
        assert {representative_roots[root(a)], representative_roots[root(b)]} == {i, j}
    expected = n*(3*m+1)+5*m+3*sum(j-i for i, j in complete_edges)
    assert len(vertices) == expected
    assert len(edges)-m == expected-n
    strong_coupling = expected+2*m+n+20
    # log(2)<1, J<1, h<1 give a bad-pair probability < exp(-2n-40).
    exponent_bound = 2*(expected-n)-2*strong_coupling+4*m+2*n
    assert exponent_bound == -2*n-40
    # e^{-2n-40}<2^{-2n-40}<1/(1000n), entirely integer arithmetic.
    assert 2**(2*n+40) > 1000*n
    return {'n_terminals': n, 'vertices': expected, 'edges': len(edges),
            'strong_edges': expected-n, 'weak_edges': m,
            'strong_coupling': strong_coupling,
            'bad_probability_exponent_upper': exponent_bound}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('--write-results', type=Path)
    args = parser.parse_args()
    comparisons = 0
    for n in (2, 3, 4, 5):
        for t, u in ((Q(0), Q(1, 7)), (Q(1, 5), Q(0)),
                     (Q(1, 3), Q(2, 9)), (Q(1, 2), -Q(1, 4))):
            b, tilted, _, _ = mean_field(n, t, u)
            assert (b, tilted) == direct(n, t, u)
            if u == 0:
                assert tilted == b
            comparisons += 1
    baseline, tilted, count, digest = mean_field(40, Q(9, 400), Q(4, 25))
    assert Q(1420, 1000) < baseline < Q(1422, 1000)
    assert Q(1442, 1000) < tilted < Q(1444, 1000)
    assert tilted-baseline > Q(1, 50)
    geometries = [cubic_minor(n) for n in (3, 4, 6, 40)]
    assert geometries[-1]['vertices'] == 129520
    assert geometries[-1]['edges'] == 130260
    assert geometries[-1]['strong_coupling'] == 131140
    # Covariance perturbation: at most 4n epsilon at baseline and 5n epsilon tilted.
    assert Q(1, 50)-Q(9, 1000) == Q(11, 1000) > 0
    report = {
        'arithmetic': 'Integers/Fraction throughout; occupancy aggregation is exact, not Monte Carlo.',
        'direct_spin_pair_comparisons': comparisons,
        'complete_graph_vertices': 40,
        'tanh_coupling': '9/400', 'tanh_uniform_overlap_field': '4/25',
        'occupancy_states': count,
        'baseline_operator_norm_open_interval': ['1420/1000', '1422/1000'],
        'tilted_uniform_rayleigh_open_interval': ['1442/1000', '1444/1000'],
        'strict_rayleigh_minus_baseline_lower_bound': '1/50',
        'exact_aggregate_sha256': digest,
        'induced_cubic_geometries': geometries,
        'cubic_covariance_gap_strict_lower_bound': '11/1000',
        'all_checks_passed': True,
        'scope': 'Sharp constant-one operator domination is false for these specified finite models. No refutation of a larger constant or the homogeneous critical cubic criterion.',
        'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    text = json.dumps(report, indent=2)+'\n'
    print(text, end='')
    if args.write_results:
        args.write_results.parent.mkdir(parents=True, exist_ok=True)
        args.write_results.write_text(text)


if __name__ == '__main__':
    main()
