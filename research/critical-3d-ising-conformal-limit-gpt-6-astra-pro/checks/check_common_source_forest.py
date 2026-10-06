"""Exact finite checks for the common-source forest contact comparison.

Run: uv run --offline python checks/check_common_source_forest.py --output <path>
The imported immutable oracle independently sums spins and integer currents.
No critical-lattice or cyclic comparison is certified by this script.
"""
from __future__ import annotations

import argparse
from collections import deque
from fractions import Fraction as F
from functools import lru_cache
import hashlib
import json
import math
from pathlib import Path

import check_source_fan_lifting as base

BASE_SHA256 = 'e7fa77a12fdc325e2965eb54a20fea9c97ef31f737eea0c69755e2e254d3855c'
require = base.require


class Oracle(base.Oracle):
    """Memoize results only; do not change the inherited finite formulas."""
    @lru_cache(None)
    def rootlaw(self, pair):
        return super().rootlaw(pair)

    @lru_cache(None)
    def fixed_contacts(self, labels):
        if not hasattr(self, "verified_channels"):
            self.verified_channels = set()
        self.verified_channels.add(labels)
        return super().fixed_contacts(labels)


def walk(adj, start, finish=None, excluded=None):
    previous = {start: None}
    todo = deque([start])
    while todo:
        u = todo.popleft()
        if u == finish:
            break
        for v, e in adj[u]:
            if e != excluded and v not in previous:
                previous[v] = (u, e)
                todo.append(v)
    if finish is None:
        return set(previous)
    if finish not in previous:
        return None
    vertices, edges = [finish], []
    while previous[vertices[-1]] is not None:
        u, e = previous[vertices[-1]]
        vertices.append(u)
        edges.append(e)
    return vertices[::-1], edges[::-1]


def forest_data(o, w):
    n = o.n
    adj = [[] for _ in range(n)]
    positive = []
    for e, ((u, v, _), t) in enumerate(zip(o.edges, o.ts)):
        if t:
            require(walk(adj, u, v) is None, 'positive graph is a forest')
            adj[u].append((v, e)); adj[v].append((u, e))
            positive.append(e)
    rows = [(s, p, sum(a*b for a, b in zip(w, s))) for s, p in o.spins()]
    variance = sum((p*m*m for _, p, m in rows), F(0))
    fourth = sum((p*m**4 for _, p, m in rows), F(0))
    potentials = [sum((p*m*s[i] for s, p, m in rows), F(0)) for i in range(n)]
    g = [[o.moment((i, j)) for j in range(n)] for i in range(n)]
    cavity = {}
    for e in positive:
        u, v, _ = o.edges[e]; t = o.ts[e]
        left, right = walk(adj, u, excluded=e), walk(adj, v, excluded=e)
        cut = Oracle(n, [edge for j, edge in enumerate(o.edges) if j != e])
        a = sum((w[i]*cut.moment((i, u)) for i in left), F(0))
        b = sum((w[j]*cut.moment((v, j)) for j in right), F(0))
        require(potentials[u] == a+t*b and potentials[v] == b+t*a, 'true cut potentials')
        require(sum(w[i]*w[j]*g[i][j] for i in left for j in right) == t*a*b,
                'ordered cross-edge source contraction')
        cavity[e] = (a, b)
    vertex = sum((w[i]*potentials[i]**3 for i in range(n)), F(0))
    curvature = sum((o.ts[e]*(1-o.ts[e]**2)*a*b*(a*a+b*b)
                     for e, (a, b) in cavity.items()), F(0))
    relay = sum((o.ts[e]**2*(1-o.ts[e]**2)*a*a*b*b
                 for e, (a, b) in cavity.items()), F(0))
    defect = (3*variance**2-fourth)/2
    require(defect == vertex+curvature, 'positive fourth-cumulant decomposition')
    count = 0
    for i in range(n):
        for j in range(n):
            path = walk(adj, i, j)
            direct = g[i][j]*variance+2*potentials[i]*potentials[j] - sum(
                (p*s[i]*s[j]*m*m for s, p, m in rows), F(0))
            if path is None:
                require(direct == 0, 'disconnected covariance curvature')
            else:
                energy = sum(((1-o.ts[e]**2)*(cavity[e][0]**2+cavity[e][1]**2)
                              for e in path[1]), F(0))
                require(direct == g[i][j]*(potentials[i]**2+potentials[j]**2+energy),
                        'every pair curvature, including diagonal')
            count += 1
    # Finite signed fields, computed directly: no differentiation or cavity approximation.
    field_exp = [F(2), F(3, 2), F(4, 3), F(3, 4), F(5, 4), F(2, 3), F(6, 5)]
    tilted = [(s, p*base.prod(field_exp[i % len(field_exp)]**s[i] for i in range(n)))
              for s, p in o.spins()]
    z = sum(p for _, p in tilted)
    means = [sum(p*s[i] for s, p in tilted)/z for i in range(n)]
    cov = [[sum(p*s[i]*s[j] for s, p in tilted)/z-means[i]*means[j]
            for j in range(n)] for i in range(n)]
    for i in range(n):
        for j in range(n):
            path = walk(adj, i, j)
            if path is None:
                require(cov[i][j] == 0, 'finite-field disconnected components')
            elif i == j:
                require(cov[i][j] == 1-means[i]**2, 'finite-field variance')
            else:
                vv, _ = path
                require(cov[i][j]*base.prod(cov[k][k] for k in vv[1:-1]) ==
                        base.prod(cov[a][b] for a, b in zip(vv, vv[1:])),
                        'finite-field binary Markov covariance product')
    return variance, defect, vertex, curvature, relay, count, len(cavity)


def run_model(name, n, edges, weights):
    w = tuple(F(x) for x in weights)
    o = Oracle(n, edges)
    variance, raw_defect, vertex, curvature, relay, pair_checks, edge_checks = forest_data(o, w)
    vw, vv, _, delta, theta = o.mixed(w, w)
    require(vw == vv == variance and delta*variance**2 == raw_defect, 'independent physical contact')
    require((theta-delta)*variance**2 == 2*relay, 'exact source-averaged augmentation relay')
    tau = max(o.ts, default=F(0))
    require(delta <= theta <= min(F(1), (1+tau)*delta), 'common-source linear comparator')
    # The algebraic remainder is checked against the independent spin/current discrepancy.
    adj = [[] for _ in range(n)]
    for e, ((u, v, _), t) in enumerate(zip(o.edges, o.ts)):
        if t:
            adj[u].append((v, e)); adj[v].append((u, e))
    remainder = tau*vertex
    for e, ((u, v, _), t) in enumerate(zip(o.edges, o.ts)):
        if not t:
            continue
        left, right = walk(adj, u, excluded=e), walk(adj, v, excluded=e)
        a = sum(w[i]*o.moment((i, u)) for i in left)
        b = sum(w[i]*o.moment((v, i)) for i in right)
        remainder += t*(1-t*t)*a*b*(tau*(a-b)**2+2*(tau-t)*a*b)
    require(((1+tau)*delta-theta)*variance**2 == remainder >= 0, 'nonnegative exact remainder')
    v = tuple(wi*F(2+(i % 3), 2) for i, wi in enumerate(w))
    ratios = [v[i]/w[i] for i in range(n) if w[i]]
    ratio = max(ratios)/min(ratios)
    _, _, _, mixed_delta, mixed_theta = o.mixed(w, v)
    require(mixed_theta <= min(F(1), (1+tau)*(ratio+1/ratio)*mixed_delta/2),
            'two comparable positive profiles with their own variances')
    o.currents()
    return {'name': name, 'vertices': n, 'edges': len(edges), 'V': str(variance),
            'delta': str(delta), 'Theta': str(theta), 'ratio': str(theta/delta),
            'tau': str(tau), 'vertex_term': str(vertex), 'edge_curvature': str(curvature),
            'relay_energy': str(relay), 'positive_remainder': str(remainder),
            'pair_curvature_checks': pair_checks, 'finite_field_pair_checks': n*n,
            'cut_checks': edge_checks, 'current_class_states': len(o.class_rows),
            'fixed_contact_channels': len(getattr(o, 'verified_channels', ()))}


def transfer_path(n, t):
    # Independent two-state transfer of moments of the full source sum.
    state = {s: [F(s**k, 2) for k in range(5)] for s in (-1, 1)}
    for _ in range(1, n):
        nxt = {s: [F(0)]*5 for s in (-1, 1)}
        for s in (-1, 1):
            for z in (-1, 1):
                probability = (1+t*s*z)/2
                for k in range(5):
                    nxt[z][k] += probability*sum(F(math.comb(k, j))*z**(k-j)*state[s][j]
                                                for j in range(k+1))
        state = nxt
    moments = [state[-1][k]+state[1][k] for k in range(5)]
    variance = F(n)+2*sum((n-j)*t**j for j in range(1, n))
    potentials = [(1+t-t**i-t**(n-i+1))/(1-t) for i in range(1, n+1)]
    ab = [((1-t**i)/(1-t), (1-t**(n-i))/(1-t)) for i in range(1, n)]
    raw = sum(x**3 for x in potentials)+sum(t*(1-t*t)*a*b*(a*a+b*b) for a, b in ab)
    require(moments[2] == variance, 'independent path transfer variance')
    require((3*variance**2-moments[4])/2 == raw, 'independent path transfer cumulant')
    theta_raw = raw+2*sum(t*t*(1-t*t)*a*a*b*b for a, b in ab)
    return {'n': n, 't': str(t), 'delta_exact': str(raw/variance**2),
            'Theta_from_proved_identity': str(theta_raw/variance**2),
            'scope': 'Exact moment transfer and closed formulas; not large-current enumeration'}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    require(hashlib.sha256(Path(base.__file__).read_bytes()).hexdigest() == BASE_SHA256,
            'immutable independent oracle hash')
    model_spec = [
        ('isolated', 3, [], [1, 2, F(1, 2)]),
        ('edge', 2, [(0, 1, F(2))], [1, 1]),
        ('unequal-path', 4, [(0, 1, F(2)), (1, 2, F(3)), (2, 3, F(4, 3))], [1, 2, 0, F(1, 2)]),
        ('branch', 5, [(0, 1, F(2)), (1, 2, F(3, 2)), (1, 3, F(2)), (3, 4, F(4, 3))], [1, 0, 2, 0, 1]),
        ('binary-leaf-source', 7, [(0, 1, F(2)), (0, 2, F(2)), (1, 3, F(2)),
                                 (1, 4, F(2)), (2, 5, F(2)), (2, 6, F(2))], [0, 0, 0, 1, 1, 1, 1]),
        ('zero-edge-forest', 5, [(0, 1, F(2)), (1, 2, F(1)), (2, 3, F(3)), (3, 4, F(3, 2))], [1, 1, 2, 0, 1]),
        ('single-supported-source', 5, [(0, i, F(3, 2)) for i in range(1, 5)], [0, 0, 1, 0, 0]),
    ]
    models = [run_model(*spec) for spec in model_spec]
    path = Oracle(5, [(i, i+1, F(2)) for i in range(4)])
    q, eta = path.fixed_contacts((0, 1, 3, 4))
    require(eta/q == F(57, 25) and eta > 2*q, 'fixed distinct source counterexample retained')
    square = Oracle(4, [(0, 1, F(2)), (1, 2, F(2)), (2, 3, F(2)), (3, 0, F(2))])
    true = square.moment((0, 2))
    false = square.moment((0, 1))*square.moment((1, 2))
    require(true != false, 'cyclic covariance factorization rejected')
    require(models[1]['vertex_term'] != '0', 'dropping vertex contribution changes cumulant')
    long_path = [transfer_path(n, F(3, 5)) for n in (3, 8, 32, 64)]
    report = {'unit': 'Ising 3.3.1', 'models': models,
              'totals': {key: sum(m[key] for m in models) for key in
                         ('pair_curvature_checks', 'finite_field_pair_checks', 'cut_checks', 'current_class_states')},
              'path_formula_check': long_path,
              'negative_control': {'fixed_distinct_channel_ratio': str(eta/q),
                                   'cyclic_actual_correlation': str(true),
                                   'cyclic_false_path_product': str(false)},
              'asymptotic_formula': {'fixed_t': '3/5', 'lim_n_times_delta': '47/8',
                                     'lim_n_times_Theta': '7', 'lim_ratio': '56/47',
                                     'evidence': 'Written geometric-tail argument, not inferred from numerical convergence'},
              'scope': 'Finite free forests and comparable nonnegative profiles; no cyclic or critical theorem',
              'base_checker_sha256': BASE_SHA256,
              'checker_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False)+'\n')
    print(json.dumps(report['totals'], sort_keys=True))


if __name__ == '__main__':
    main()
