"""Exact obstructions for calibrated partitions and double-current comparison.

Run: uv run --offline python checks/check_overlapping_cycle_obstructions.py
No optimization package is needed. The supplied separating vector is checked
against ALL 203 partitions of six vertices by two exact implementations.
"""
from __future__ import annotations
import argparse
from collections import Counter
from fractions import Fraction as Q
import hashlib
import itertools
import json
import math
from pathlib import Path
import check_terminal_compression as h

UNIT = Path(__file__).resolve().parents[1]
CERT = UNIT/'input/certificates/overlapping-square-separator.json'
LADDER = [(0, 1), (1, 2), (3, 4), (4, 5), (0, 3), (1, 4), (2, 5)]
COLORS = [(-1, -1), (-1, 1), (1, -1), (1, 1)]


def set_partitions(n: int):
    def walk(a):
        if len(a) == n:
            yield tuple(a)
            return
        for v in range(max(a, default=-1)+2):
            yield from walk(a+[v])
    return list(walk([]))


def canonical(a):
    labels = {}
    for v in a:
        if v not in labels:
            labels[v] = len(labels)
    return tuple(labels[v] for v in a)


def refines(a, b):
    return all(a[i] != a[j] or b[i] == b[j] for i in range(len(a)) for j in range(i))


def separator_on_partition(pi, coefficients):
    # L=4 sum c_rho P(c_rho); one canonical assignment for each equality pattern.
    return Q(4, 4**len(set(pi)))*sum((c for rho, c in coefficients.items() if refines(pi, rho)), 0)


def direct_coloring_separator(pi, coefficients):
    # Independently enumerate every actual assignment of four colors to blocks.
    value = 0
    for block_colors in itertools.product(range(4), repeat=len(set(pi))):
        state = tuple(block_colors[v] for v in pi)
        value += coefficients.get(state, 0)
    return Q(4*value, 4**len(set(pi)))


def three_replica_atom(mu, coloring):
    u = tuple(COLORS[v][0] for v in coloring)
    v = tuple(COLORS[w][1] for w in coloring)
    return sum((p*mu[tuple(a*b for a, b in zip(x, u))]*mu[tuple(a*b for a, b in zip(x, v))]
                for x, p in mu.items()), Q(0))


def connected_numerator():
    # Integer polynomial coefficient extraction from the general edge expansion.
    even = []
    for a in range(1 << len(LADDER)):
        bd = 0
        for j, (u, v) in enumerate(LADDER):
            if a >> j & 1:
                bd ^= (1 << u) | (1 << v)
        if bd == 0:
            even.append(a)
    polynomial = Counter()
    spanning = 0
    for a in range(1 << len(LADDER)):
        if len(set(h.component_labels(6, LADDER, a))) != 1:
            continue
        spanning += 1
        size = a.bit_count()
        for ell in even:
            sign = -1 if (ell & ~a).bit_count() % 2 else 1
            for j in range(len(LADDER)-size+1):
                degree = size+(a ^ ell).bit_count()+2*j
                polynomial[degree] += 4**(size-5)*sign*(-1)**j*math.comb(len(LADDER)-size, j)
    polynomial = {degree: value for degree, value in sorted(polynomial.items()) if value}
    assert polynomial == {6: -2, 8: 9, 10: 45, 12: 3, 14: 9}
    # A separately expanded product t^6(1+3t^2)(-2+15t^2+3t^6).
    factored = Counter()
    for i, ai in {6: 1, 8: 3}.items():
        for j, bj in {0: -2, 2: 15, 6: 3}.items():
            factored[i+j] += ai*bj
    assert polynomial == dict(sorted(factored.items()))
    return polynomial, spanning


def trace_partition_law(parts, selected):
    ans = {}
    for cs, p in parts.items():
        pi = canonical(tuple(cs[i] for i in selected))
        ans[pi] = ans.get(pi, Q(0))+p
    return ans


def information_on_selected(mu, weights, selected, parts):
    target = {x: sum((w*a for w, a in zip(weights, x)), Q(0))**2 for x in mu}
    prior = h.marginal(mu, target, selected)
    noise = {x: p for x, (p, _) in prior.items()}
    j = h.overlap_info(prior, noise)
    k = sum((p*h.parity_information(prior, selected, cs) for cs, p in parts.items()), Q(0))
    return j, k, prior, trace_partition_law(parts, selected)


def nonnegative_current_guard():
    # Three internally disjoint paths between vertices 0 and 2, lengths 2,2,6.
    # Coordinates give an INDUCED nearest-neighbor cubic-lattice subgraph.
    coords = [(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0),
              (0, 0, 1), (0, 0, 2), (1, 0, 2), (1, 1, 2), (1, 1, 1)]
    edges = [(i, j) for i in range(len(coords)) for j in range(i+1, len(coords))
             if sum(abs(a-b) for a, b in zip(coords[i], coords[j])) == 1]
    intended = [(0, 1), (1, 2), (0, 3), (2, 3), (0, 4), (4, 5), (5, 6), (6, 7), (7, 8), (2, 8)]
    assert set(edges) == set(intended)
    t = Q(1, 5)
    weights = [Q(1), Q(1), Q(0), Q(0), Q(0), Q(0), Q(10), Q(0), Q(0)]
    selected = (0, 2, 6)
    mu = h.ising(9, edges, [t]*len(edges))
    parts = h.double_current_support(9, edges, [t]*len(edges))
    j, k, original_table, traced = information_on_selected(mu, weights, selected, parts)
    assert j > k > 0 and j-k > Q(1, 20000)
    # Independent series-reduced graph: labels old 0=physical 6, old 1=physical 0,
    # old 2=physical 1, old 3=physical 2. Both the target-mass table and partition
    # trace are compared, not merely the final scalar difference.
    reduced_edges = [(1, 0), (2, 1), (3, 1), (2, 3), (0, 3)]
    reduced_t = [t**3, t, t**2, t, t**3]
    reduced_mu = h.ising(4, reduced_edges, reduced_t)
    reduced_parts = h.double_current_support(4, reduced_edges, reduced_t)
    j2, k2, reduced_table, traced2 = information_on_selected(
        reduced_mu, [Q(10), Q(1), Q(1), Q(0)], (1, 3, 0), reduced_parts)
    assert original_table == reduced_table
    assert traced == traced2 and (j, k) == (j2, k2)
    for u, v in itertools.combinations(range(9), 2):
        connection = sum((p for cs, p in parts.items() if cs[u] == cs[v]), Q(0))
        assert connection == h.moment(mu, (u, v))**2
    # The exact latent-star comparator on these same three selected sites passes.
    noise = {x: p for x, (p, _) in original_table.items()}
    star_edges, opening = h.terminal_forest(noise, selected, 9)
    star_parts = h.partitions(10, star_edges, opening)
    k_star = sum((p*h.parity_information(original_table, selected, cs) for cs, p in star_parts.items()), Q(0))
    assert j <= k_star
    return {'vertices': coords, 'edges': edges, 'tanh_coupling': str(t),
            'probe_weights': [str(w) for w in weights], 'selected_vertices': selected,
            'J': str(j), 'K_double_current': str(k), 'J_minus_K': str(j-k),
            'K_terminal_star': str(k_star), 'pair_connectivity_checks': 36,
            'series_reduced_probability_and_target_mass_table_identity': True,
            'series_reduced_full_selected_partition_law_identity': True,
            'scope': 'A coefficient-one double-current comparator fails for a nonnegative probe on this finite homogeneous induced graph; not a critical-lattice or prefactor comparison counterexample.'}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--write-results', type=Path)
    args = parser.parse_args()
    certificate = json.loads(CERT.read_text())
    assert certificate['vertices'] == 6 and [tuple(e) for e in certificate['edges']] == LADDER
    coefficients = {tuple(item['coloring']): item['coefficient'] for item in certificate['coefficients']}
    assert len(coefficients) == len(certificate['coefficients']) == 84
    assert all(c == canonical(c) and max(c) <= 3 and isinstance(v, int) for c, v in coefficients.items())
    partitions = set_partitions(6)
    assert len(partitions) == 203
    values = {}
    for pi in partitions:
        value = separator_on_partition(pi, coefficients)
        assert value == direct_coloring_separator(pi, coefficients)
        assert value >= 0
        values[pi] = value
    connected = {canonical(h.component_labels(6, LADDER, a)) for a in range(1 << len(LADDER))}
    assert len(connected) == 74
    assert all(values[pi] == (1 if len(set(pi)) == 1 else 0) for pi in connected)
    polynomial, spanning = connected_numerator()
    checks = []
    for t in [Q(1,100), Q(1,10), Q(1,5), Q(1,4), Q(1,3), Q(1,2), Q(7,10), Q(9,10)]:
        mu = h.ising(6, LADDER, [t]*len(LADDER))
        actual = 4*sum((c*three_replica_atom(mu, rho) for rho, c in coefficients.items()), Q(0))
        formula = t**6*(1+3*t*t)*(3*t**6+15*t*t-2)/(1+2*t**4+t**6)**3
        assert actual == formula
        if 0 < t <= Q(1,3):
            assert actual < 0
        checks.append({'t': str(t), 'separator_value': str(actual)})
    # This is the endpoint inequality used in the analytic all-parameter argument.
    assert 3*Q(1,3)**6+15*Q(1,3)**2-2 == -Q(80,243)
    guard = nonnegative_current_guard()
    report = {'arithmetic': 'exact Fraction and integer polynomial coefficients; no optimization solver needed',
              'separating_functional_nonzero_coefficients': len(coefficients),
              'all_partition_positivity_checks': len(partitions),
              'independent_direct_coloring_checks': len(partitions),
              'connected_partition_isolation_checks': len(connected),
              'connected_edge_subsets': spanning,
              'connected_coefficient_numerator': polynomial,
              'direct_three_replica_separator_checks': checks,
              'uniform_negative_interval': '0 < tanh(K) <= 1/3 on the six-vertex two-square ladder',
              'nonnegative_probe_double_current_counterexample': guard,
              'all_checks_passed': True,
              'scope': 'Exact finite certificates plus the stated analytic interval; no CFT-limit negation and no claim against a comparison with a larger prefactor.',
              'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              'helper_sha256': hashlib.sha256(Path(h.__file__).read_bytes()).hexdigest(),
              'separator_sha256': hashlib.sha256(CERT.read_bytes()).hexdigest()}
    text = json.dumps(report, indent=2)+'\n'
    print(text, end='')
    if args.write_results:
        args.write_results.parent.mkdir(parents=True, exist_ok=True)
        args.write_results.write_text(text)

if __name__ == '__main__':
    main()
