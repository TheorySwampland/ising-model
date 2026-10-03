"""Exact all-coordinate Ising/BSC and locally resummed prediction checks.

Run with uv run --offline python checks/check_binary_ising_information.py.
The imported helper is part of this continuation and is hashed in the report.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from fractions import Fraction as Q
from pathlib import Path

from check_binary_channel_bracketing import (
    add, channel_table, channel_with_square_mean, information, product, project,
    signs, solve, subsets,
)


def psd(a):
    a = [list(row) for row in a]
    while a:
        if any(a[i][i] < 0 for i in range(len(a))):
            return False
        for i in range(len(a)):
            if not a[i][i] and any(a[i]):
                return False
        k = next((i for i in range(len(a)) if a[i][i]), None)
        if k is None:
            return True
        rem = [i for i in range(len(a)) if i != k]
        a = [[a[i][j]-a[i][k]*a[k][j]/a[k][k] for j in rem] for i in rem]
    return True


def spin_atoms(n, edges, w):
    raw = []
    for x in signs(n):
        p = product(1+t*x[i]*x[j] for i, j, t in edges)
        m = sum((wi*xi for wi, xi in zip(w, x)), Q(0))
        raw.append((x, p, m))
    z = sum((p for x, p, m in raw), Q(0))
    return [(x, p/z, m) for x, p, m in raw]


def replica_tables(atoms, observed):
    v = sum((p*m*m for x, p, m in atoms), Q(0))
    even, odd = {}, {}
    for x, p, m in atoms:
        for y, r, m2 in atoms:
            z = tuple(x[i]*y[i] for i in observed)
            add(even, z, p*r, p*r*(m*m-v))
            add(odd, z, p*r, p*r*m*m2)
    return even, odd


def feature_data(out, family):
    means = [Q(0) for _ in family]
    source = [Q(0) for _ in family]
    gram = [[Q(0) for _ in family] for _ in family]
    for y, (p, h) in out.items():
        f = [product(y[i] for i in a) for a in family]
        for i in range(len(f)):
            means[i] += p*f[i]
            source[i] += h*f[i]
            for j in range(len(f)):
                gram[i][j] += p*f[i]*f[j]
    return means, source, gram


def output_signs(out, theta):
    return {tuple(y[i]/theta[i] for i in range(len(theta))): value for y, value in out.items()}


def exact_walsh(atoms, observed, theta, binary_even):
    family = [a for a in subsets(len(observed)) if len(a) % 2 == 0]
    v = sum((p*m*m for x, p, m in atoms), Q(0))
    moments = {}
    targets = {}
    for a in family:
        t = sum((p*product(x[observed[i]] for i in a) for x, p, m in atoms), Q(0))
        u = sum((p*m*m*product(x[observed[i]] for i in a) for x, p, m in atoms), Q(0))
        moments[a] = t*t
        targets[a] = t*(u-v*t)
    matrix = [[product(theta[i] for i in set(a)^set(b))
               *moments[tuple(sorted(set(a)^set(b)))] for b in family] for a in family]
    source = [product(theta[i] for i in a)*targets[a] for a in family]
    mean, empirical_source, empirical_matrix = feature_data(output_signs(binary_even, theta), family)
    assert matrix == empirical_matrix and source == empirical_source
    assert project(matrix, source) == information(binary_even)
    assert source[0] == 0
    return len(family)**2


def check_model(n, edges, w, observed, theta):
    atoms = spin_atoms(n, edges, w)
    even, odd = replica_tables(atoms, observed)
    bsc = [[(Q(1), t)] for t in theta]
    binary_even, binary_odd = channel_table(even, bsc), channel_table(odd, bsc)
    gram_entries = exact_walsh(atoms, observed, theta, binary_even)
    q = [t*t for t in theta]
    mixtures = [channel_with_square_mean(t, Q(0), (1+t)/2) for t in theta]
    mix_even, mix_odd = channel_table(even, mixtures), channel_table(odd, mixtures)
    v = sum((p*m*m for x, p, m in atoms), Q(0))
    d4 = 3*v*v-sum((p*m**4 for x, p, m in atoms), Q(0))
    f = [sum((p*m*x[i] for x, p, m in atoms), Q(0)) for i in observed]
    g = [[sum((p*x[i]*x[j] for x, p, m in atoms), Q(0)) for j in observed] for i in observed]
    pair_family = [a for a in subsets(len(observed)) if len(a) == 2]
    rhs = Q(0)
    if pair_family:
        mean, source, gram = feature_data(mix_even, pair_family)
        cov = [[gram[i][j]-mean[i]*mean[j] for j in range(len(pair_family))]
               for i in range(len(pair_family))]
        diagonal = [q[i]*q[j]*(1-q[i])*(1-q[j]) for i, j in pair_family]
        assert psd([[cov[i][j]-(diagonal[i] if i == j else 0)
                     for j in range(len(pair_family))] for i in range(len(pair_family))])
        i2 = project(cov, source)
        for (i, j), b in zip(pair_family, source):
            k = sum((p*(m*m-v)*x[observed[i]]*x[observed[j]] for x, p, m in atoms), Q(0))
            d = g[i][j]*k
            assert 0 <= k <= 2*f[i]*f[j] and b == q[i]*q[j]*d
            rhs += q[i]*q[j]*d*d/((1-q[i])*(1-q[j]))
        assert i2 <= rhs
        mb, sb, gb = feature_data(binary_even, pair_family)
        cb = [[gb[i][j]-mb[i]*mb[j] for j in range(len(pair_family))]
              for i in range(len(pair_family))]
        assert i2 == project(cb, sb)
    else:
        i2 = Q(0)
    assert information(mix_even) >= information(binary_even) >= i2
    assert d4 >= 2*(information(mix_odd)-information(mix_even))
    assert d4 >= 2*(information(binary_odd)-information(binary_even))
    singleton = [(i,) for i in range(len(observed))]
    mo, bo, go = feature_data(mix_odd, singleton)
    expected_bo = [q[i]*f[i]*f[i] for i in range(len(observed))]
    expected_go = [[q[i]*(1-q[i])*(i == j)+q[i]*q[j]*g[i][j]**2
                    for j in range(len(observed))] for i in range(len(observed))]
    assert bo == expected_bo and go == expected_go and all(m == 0 for m in mo)
    linear = project(go, bo)
    assert information(mix_even)-i2 >= linear-rhs-d4/2
    return gram_entries, len(pair_family), {
        'vertices': n, 'observed': len(observed), 'binary_information': str(information(binary_even)),
        'mixture_information': str(information(mix_even)), 'likelihood_pair_information': str(i2),
        'pair_bound': str(rhs),
    }


def spectator_checks():
    t, theta = Q(1, 2), Q(1, 3)
    c, q, d = t*t, theta*theta, 2*t*(1-t*t)
    expected = d*d*q*q/(1-c*c*q*q)
    records = []
    for m in (1, 2, 3):
        inp = {}
        for x in signs(2*m):
            z = [x[2*j]*x[2*j+1] for j in range(m)]
            p = product((1+c*v)/4 for v in z)
            inp[x] = (p, p*d*z[0]/(1+c*z[0]))
        out = channel_table(inp, [[(Q(1), theta)] for _ in range(2*m)])
        densities = [p*2**(2*m) for p, h in out.values()]
        assert min(densities) == (1-c*q)**m
        assert max(densities) == (1+c*q)**m
        assert information(out) == expected
        records.append({'edge_blocks': m, 'min_density': str(min(densities)),
                        'max_density': str(max(densities)), 'information': str(expected)})
    return records


def leaf_checks():
    records = []
    for n, edges, w, observed in [
        (2, [(0, 1, Q(1, 2))], [Q(1), Q(2)], [0, 1]),
        (3, [(0, 1, Q(1, 3)), (1, 2, Q(2, 3))], [Q(1), Q(0), Q(3)], [0, 2]),
    ]:
        atoms = spin_atoms(n, edges, w)
        even, odd = replica_tables(atoms, observed)
        leaf_t = [Q(1, 2), Q(2, 3)]
        theta = [x*x for x in leaf_t]
        bsc = [[(Q(1), x)] for x in theta]
        target = output_signs(channel_table(even, bsc), theta)
        odd_target = output_signs(channel_table(odd, bsc), theta)
        decorated = edges + [(i, n+k, leaf_t[k]) for k, i in enumerate(observed)]
        decorated_atoms = spin_atoms(n+len(observed), decorated, w+[Q(0)]*len(observed))
        dec_even, dec_odd = replica_tables(decorated_atoms, list(range(n, n+len(observed))))
        assert dec_even == target and dec_odd == odd_target
        records.append(n+len(observed))
    return records


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--write-results', type=Path)
    args = parser.parse_args()
    cases = [
        (1, [], [Q(2)], [0]),
        (2, [(0, 1, Q(1, 2))], [Q(1), Q(1)], [0, 1]),
        (3, [(0, 1, Q(1, 3)), (1, 2, Q(2, 3))], [Q(1), Q(0), Q(2)], [0, 1, 2]),
        (4, [(0, j, Q(1, 2)) for j in (1, 2, 3)], [Q(0), Q(1), Q(2), Q(3)], [0, 1, 2, 3]),
        (4, [(0, 1, Q(1, 3)), (1, 2, Q(1, 3)), (2, 3, Q(1, 3)), (3, 0, Q(1, 3))],
         [Q(1)]*4, [0, 1, 2, 3]),
        (6, [(i, j, Q(1, 3)) for i, j in [(0, 1), (1, 2), (2, 3), (3, 0), (2, 4), (4, 5), (5, 3)]],
         [Q(1), Q(0), Q(2), Q(1), Q(0), Q(3)], [0, 2, 3, 5]),
        (4, [(0, 1, Q(1, 2)), (2, 3, Q(3, 4))], [Q(1), Q(1), Q(0), Q(0)], [0, 1, 2, 3]),
        (3, [(0, 1, Q(0)), (1, 2, Q(1, 2))], [Q(1), Q(0), Q(3)], [0, 2]),
    ]
    entries = pairs = 0
    examples = []
    for case in cases:
        n, edges, w, observed = case
        for mode in (0, 1):
            theta = [Q(1, 3) if mode == 0 else [Q(1, 4), Q(1, 2), Q(2, 3)][i % 3]
                     for i in range(len(observed))]
            ne, np, ex = check_model(n, edges, w, observed, theta)
            entries += ne; pairs += np
            examples.append(ex)
    report = {
        'arithmetic': 'Exact Fraction spin enumeration, feature matrices, inverses and PSD elimination.',
        'ising_graphs': len(cases), 'full_even_walsh_identities': len(examples),
        'walsh_gram_entries': entries, 'likelihood_pair_source_checks': pairs,
        'likelihood_pair_psd_and_regression_checks': 2*(len(cases)-1),
        'full_channel_fourth_defect_checks': 2*len(examples),
        'odd_linear_prediction_and_remainder_checks': len(examples),
        'spectator_blocks': spectator_checks(), 'decorated_leaf_graph_sizes': leaf_checks(),
        'examples': examples,
        'all_checks_passed': True,
        'scope': 'Finite checks supplement written all-graph pair bounds and exact binary reduction. No uniform full inverse-form bound or critical limit is certified.',
        'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'helper_sha256': hashlib.sha256(Path(__file__).with_name('check_binary_channel_bracketing.py').read_bytes()).hexdigest(),
    }
    text = json.dumps(report, indent=2)+'\n'
    print(text, end='')
    if args.write_results:
        args.write_results.parent.mkdir(parents=True, exist_ok=True)
        args.write_results.write_text(text)


if __name__ == '__main__':
    main()
