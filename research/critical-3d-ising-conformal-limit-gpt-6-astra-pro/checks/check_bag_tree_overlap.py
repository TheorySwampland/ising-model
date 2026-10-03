"""Exact checks for replica-sign quotients, separator covariance, and binary gaps.

Run: uv run --offline python checks/check_bag_tree_overlap.py
Finite enumerations supplement the written all-size proof; no numerical eigenvalues.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from collections import defaultdict, deque
from fractions import Fraction as Q
from pathlib import Path


def product(values):
    out = 1
    for value in values:
        out *= value
    return out


def signs(n):
    return list(itertools.product((-1, 1), repeat=n))


def psd(matrix):
    """Exact symmetric Schur elimination, including zero pivots."""
    a = [list(row) for row in matrix]
    while a:
        if any(a[i][i] < 0 for i in range(len(a))):
            return False
        if any(a[i][i] == 0 and any(a[i]) for i in range(len(a))):
            return False
        k = next((i for i in range(len(a)) if a[i][i] > 0), None)
        if k is None:
            return True
        keep = [i for i in range(len(a)) if i != k]
        a = [[a[i][j] - a[i][k]*a[k][j]/a[k][k] for j in keep] for i in keep]
    return True


def partition_edges(n, edges, bags):
    flat = [i for bag in bags for i in bag]
    if sorted(flat) != list(range(n)) or any(not bag for bag in bags):
        raise ValueError('Bags must be nonempty and partition the vertex set.')
    owner = {i: a for a, bag in enumerate(bags) for i in bag}
    internal, crossing = [], defaultdict(list)
    for i, j, t in edges:
        if not (0 <= t < 1) or i == j:
            raise ValueError('This checker uses finite nonnegative couplings.')
        if owner[i] == owner[j]:
            internal.append((i, j, t))
        else:
            crossing[tuple(sorted((owner[i], owner[j])))].append((i, j, t))
    roots = list(range(len(bags)))
    def root(a):
        while roots[a] != a:
            a = roots[a]
        return a
    for a, b in crossing:
        ra, rb = root(a), root(b)
        if ra == rb:
            raise ValueError('The graph on bags must be a forest.')
        roots[ra] = rb
    return owner, internal, dict(crossing)


def direct_overlap(n, edges):
    """Original TWO spin configurations; integer Boltzmann weights first."""
    states = signs(n)
    weights = [product(t.denominator+t.numerator*x[i]*x[j] for i, j, t in edges)
               for x in states]
    normalizer = sum(weights)**2
    masses = defaultdict(int)
    for x, wx in zip(states, weights):
        for y, wy in zip(states, weights):
            masses[tuple(xi*yi for xi, yi in zip(x, y))] += wx*wy
    assert sum(masses.values()) == normalizer
    return {x: Q(m, normalizer) for x, m in masses.items()}


def quotient_overlap(n, edges, bags):
    """Gauge fix one first-replica spin per bag; sum each cut orientation."""
    _, internal, crossing = partition_edges(n, edges, bags)
    states = signs(n)
    roots = [bag[0] for bag in bags]
    masses = defaultdict(int)
    for x in states:
        if any(x[i] != 1 for i in roots):
            continue
        for y in states:
            w = product((t.denominator+t.numerator*x[i]*x[j])
                        *(t.denominator+t.numerator*y[i]*y[j]) for i, j, t in internal)
            for cut in crossing.values():
                plus = product((t.denominator+t.numerator*x[i]*x[j])
                               *(t.denominator+t.numerator*y[i]*y[j]) for i, j, t in cut)
                minus = product((t.denominator-t.numerator*x[i]*x[j])
                                *(t.denominator-t.numerator*y[i]*y[j]) for i, j, t in cut)
                w *= plus+minus  # omitted factors 1/2 are state-independent
            masses[tuple(xi*yi for xi, yi in zip(x, y))] += w
    z = sum(masses.values())
    return {x: Q(m, z) for x, m in masses.items()}


def bag_kernel(n, edges, bags):
    owner, _, crossing = partition_edges(n, edges, bags)
    neighbors = defaultdict(list)
    gammas = {}
    for (a, b), cut in crossing.items():
        ttotal = Q(0)
        for _, _, t in cut:
            ttotal = (ttotal+t)/(1+ttotal*t)
        gamma = ttotal**2
        gammas[a, b] = gamma
        neighbors[a].append((b, gamma))
        neighbors[b].append((a, gamma))
    kernel = [[Q(0) for _ in bags] for _ in bags]
    for start in range(len(bags)):
        kernel[start][start] = Q(1)
        todo = deque([(start, -1, Q(1))])
        while todo:
            a, previous, value = todo.popleft()
            for b, gamma in neighbors[a]:
                if b != previous:
                    kernel[start][b] = value*gamma
                    todo.append((b, a, value*gamma))
    full = [[kernel[owner[i]][owner[j]] for j in range(n)] for i in range(n)]
    return owner, kernel, full, gammas


def tilt(law, field_tanh):
    masses = {x: p*product(1+h*x[i] for i, h in enumerate(field_tanh)) for x, p in law.items()}
    z = sum(masses.values(), Q(0))
    return {x: p/z for x, p in masses.items()}


def covariance(law):
    n = len(next(iter(law)))
    mean = [sum((p*x[i] for x, p in law.items()), Q(0)) for i in range(n)]
    return [[sum((p*x[i]*x[j] for x, p in law.items()), Q(0))-mean[i]*mean[j]
             for j in range(n)] for i in range(n)]


def binary_output(law, observed, theta):
    out = {}
    for u in signs(len(observed)):
        out[u] = sum((p*product((1+theta[k]*u[k]*x[i])/2 for k, i in enumerate(observed))
                      for x, p in law.items()), Q(0))
    assert sum(out.values(), Q(0)) == 1 and min(out.values()) > 0
    return out


def parity_matrices(law, parity):
    n = len(next(iter(law)))
    subsets = [tuple(i for i in range(n) if mask >> i & 1) for mask in range(1, 1 << n)
               if mask.bit_count() % 2 == parity]
    moments = {mask: sum((p*product(x[i] for i in range(n) if mask >> i & 1)
                         for x, p in law.items()), Q(0)) for mask in range(1 << n)}
    masks = [sum(1 << i for i in subset) for subset in subsets]
    cov = [[moments[a^b]-moments[a]*moments[b] for b in masks] for a in masks]
    form = [[(a & b).bit_count()*moments[a^b] for b in masks] for a in masks]
    return cov, form


def representative_states(bag):
    out = []
    for x in signs(len(bag)):
        if x[0] != 1:
            continue
        for y in signs(len(bag)):
            out.append((dict(zip(bag, x)), dict(zip(bag, y))))
    return out


def transfer_checks(n, edges, bags):
    _, _, crossing = partition_edges(n, edges, bags)
    atoms = contractions = 0
    for (a, b), cut in crossing.items():
        left, right = representative_states(bags[a]), representative_states(bags[b])
        denom = 2*product(t.denominator**2-t.numerator**2 for _, _, t in cut)
        total = Q(0)
        for _, _, t in cut:
            total = (total+t)/(1+total*t)
        gamma, cap = total**2, (1+total**2)/(1-total**2)
        matrix = []
        for x1, y1 in left:
            row = []
            for x2, y2 in right:
                x, y = x1 | x2, y1 | y2
                plus = product((t.denominator+t.numerator*x[i]*x[j])
                               *(t.denominator+t.numerator*y[i]*y[j]) for i, j, t in cut)
                minus = product((t.denominator-t.numerator*x[i]*x[j])
                                *(t.denominator-t.numerator*y[i]*y[j]) for i, j, t in cut)
                entry = Q(plus+minus, denom)
                assert 1 <= entry <= cap
                row.append(entry); atoms += 1
            matrix.append(row)
        # Positive, strongly nonuniform downstream messages; exact row-TV tests.
        selected = list(range(len(left))) if len(left) <= 8 else [0, 1, len(left)//2, len(left)-1]
        for mode in range(3):
            weight = [Q(1) if mode == 0 else Q((j+1)**(mode+1), 1+(j % 3)) for j in range(len(right))]
            rows = []
            for i in selected:
                row = [v*w for v, w in zip(matrix[i], weight)]
                z = sum(row, Q(0)); rows.append([v/z for v in row])
            for i in range(len(rows)):
                for j in range(i):
                    tv = sum((abs(v-w) for v, w in zip(rows[i], rows[j])), Q(0))/2
                    assert tv <= gamma
                    contractions += 1
    return atoms, contractions


def ladder(length, t=Q(1, 3), rung=None):
    n = 2*length
    bags = [(2*k, 2*k+1) for k in range(length)]
    edges = [(2*k, 2*k+1, t if rung is None else rung) for k in range(length)]
    edges += [(2*k+r, 2*k+2+r, t) for k in range(length-1) for r in (0, 1)]
    return n, edges, bags


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--write-results', type=Path)
    args = parser.parse_args()
    cube_edges = [(i, i^(1 << k), Q(1, 4)) for i in range(8) for k in range(3) if i < (i^(1 << k))]
    cases = [
        (1, [], [(0,)]),
        (2, [(0, 1, Q(1, 2))], [(0,), (1,)]),
        (4, [(0, 1, Q(1, 3)), (1, 2, Q(3, 4)), (1, 3, Q(0))], [(0,), (1,), (2,), (3,)]),
        (3, [(0, 1, Q(1, 3)), (1, 2, Q(1, 2)), (2, 0, Q(2, 3))], [(0, 1, 2)]),
        ladder(2), ladder(3), ladder(3, Q(1, 4), Q(99, 100)),
        (5, [(0, 1, Q(1, 3)), (1, 2, Q(1, 2)), (2, 0, Q(2, 3)),
             (0, 3, Q(3, 4)), (3, 4, Q(1, 2))], [(0, 1, 2), (3,), (4,)]),
        (8, cube_edges, [(0, 1, 2, 3), (4, 5, 6, 7)]),
        (4, [(0, 1, Q(1, 2)), (2, 3, Q(3, 4))], [(0, 1), (2, 3)]),
    ]
    atom_count = field_count = covariance_count = parity_count = transfer_atoms = contraction_count = 0
    examples = []
    compression_checks = 0
    for number, (n, edges, bags) in enumerate(cases):
        direct = direct_overlap(n, edges)
        quotient = quotient_overlap(n, edges, bags)
        assert direct == quotient
        atom_count += len(direct)
        owner, kernel, envelope, gammas = bag_kernel(n, edges, bags)
        assert psd(kernel) and psd(envelope)
        if all(len(bag) == 1 for bag in bags):
            assert covariance(direct) == envelope
        na, nc = transfer_checks(n, edges, bags)
        transfer_atoms += na; contraction_count += nc
        fields = [[Q(0)]*n, [Q(3, 4)]*n,
                  [Q((-1)**i*2, 3) for i in range(n)],
                  [Q(99, 100) if i % 3 == 0 else Q(-7, 8) if i % 3 == 1 else Q(0) for i in range(n)]]
        for h in fields:
            cov = covariance(tilt(direct, h))
            assert all(abs(cov[i][j]) <= envelope[i][j] for i in range(n) for j in range(n))
            field_count += 1; covariance_count += n*n
        observed = list(range(n)) if n <= 4 else [0, 1, n-2, n-1]
        # Proper marginals include hidden cyclic and source-capable vertices.
        for mode in range(2):
            theta = [Q(1, 8) if mode == 0 else (Q(1, 12), Q(1, 10), Q(1, 8))[k % 3]
                     for k in range(len(observed))]
            weighted = [[theta[i]*theta[j]*envelope[a][b] for j, b in enumerate(observed)]
                        for i, a in enumerate(observed)]
            # Compare traces without introducing irrational square roots of bag masses.
            rbag = [sum((theta[k]**2 for k, site in enumerate(observed) if owner[site] == a), Q(0))
                    for a in range(len(bags))]
            compact = [[kernel[a][b]*rbag[b] for b in range(len(bags))] for a in range(len(bags))]
            wp, cp = weighted, compact
            for power in (1, 2, 3):
                assert sum(wp[i][i] for i in range(len(wp))) == sum(cp[i][i] for i in range(len(cp)))
                compression_checks += 1
                wp = [[sum((wp[i][k]*weighted[k][j] for k in range(len(wp))), Q(0))
                       for j in range(len(wp))] for i in range(len(wp))]
                cp = [[sum((cp[i][k]*compact[k][j] for k in range(len(cp))), Q(0))
                       for j in range(len(cp))] for i in range(len(cp))]
            upper = max(sum(row, Q(0)) for row in weighted)
            epsilon = upper/(1-max(theta))**3
            assert epsilon < 1
            output = binary_output(direct, observed, theta)
            for parity in (0, 1):
                cov, form = parity_matrices(output, parity)
                gap = (2 if parity == 0 else 1)*(1-epsilon)
                assert psd([[form[i][j]-gap*cov[i][j] for j in range(len(cov))] for i in range(len(cov))])
                parity_count += 1
            if mode == 0:
                examples.append({'model': number, 'vertices': n, 'bags': [len(bag) for bag in bags],
                                 'observed': observed, 'q': '1/64', 'envelope_norm_upper': str(upper),
                                 'even_gap_lower': str(2*(1-epsilon))})
    # The acyclic quotient assumption is necessary for cosh-only factorization.
    try:
        partition_edges(3, [(0, 1, Q(1, 3)), (1, 2, Q(1, 3)), (0, 2, Q(1, 3))], [(0,), (1,), (2,)])
    except ValueError:
        rejected_cycle = True
    else:
        raise AssertionError('A cycle in the quotient graph was silently accepted.')
    # Exact all-length ladder constants and covariance kernel row sums.
    gamma = Q(9, 25)
    capacity = 2*(1+gamma)/(1-gamma)
    assert capacity == Q(17, 4)
    epsilon = Q(1, 64)*capacity/(1-Q(1, 8))**3
    assert 2*(1-epsilon) == Q(618, 343)
    for length in (1, 2, 3, 8, 31, 100):
        assert max(2*sum((gamma**abs(i-j) for j in range(length)), Q(0)) for i in range(length)) <= capacity
    locked = []
    for rung in (Q(1, 2), Q(9, 10), Q(99, 100), Q(999, 1000)):
        n, edges, bags = ladder(2, Q(1, 3), rung)
        cov = covariance(direct_overlap(n, edges))
        locked.append({'rung_tanh': str(rung), 'cross_bag_covariance': str(cov[0][2]),
                       'gap_to_envelope': str(Q(9, 25)-cov[0][2])})
    assert 0 < Q(locked[-1]['gap_to_envelope']) < Q(1, 1000)
    assert all(Q(locked[i+1]['gap_to_envelope']) < Q(locked[i]['gap_to_envelope']) for i in range(3))
    report = {
        'arithmetic': 'Exact integer two-replica enumeration and Fraction matrices; no eigenvalue tolerance.',
        'models': len(cases), 'complete_overlap_atom_identities': atom_count,
        'tilted_fields': field_count, 'individual_covariance_bounds': covariance_count,
        'transfer_kernel_range_checks': transfer_atoms, 'downstream_message_tv_checks': contraction_count,
        'full_even_and_odd_psd_certificates': parity_count,
        'weighted_bag_compression_trace_checks': compression_checks, 'locked_bag_limit_checks': locked,
        'invalid_cyclic_quotient_rejected': rejected_cycle,
        'ladder': {'tanh_K': '1/3', 'cut_tanh_sum_squared': str(gamma), 'all_length_envelope_norm': str(capacity),
                   'q': '1/64', 'even_gap_lower': '618/343', 'row_sum_lengths_checked': [1, 2, 3, 8, 31, 100]},
        'examples': examples, 'all_checks_passed': True,
        'scope': 'Finite regression tests supplement the bag-forest proof. No bulk critical-cube gap is certified.',
        'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    text = json.dumps(report, indent=2)+'\n'
    print(text, end='')
    if args.write_results:
        args.write_results.parent.mkdir(parents=True, exist_ok=True)
        args.write_results.write_text(text)


if __name__ == '__main__':
    main()
