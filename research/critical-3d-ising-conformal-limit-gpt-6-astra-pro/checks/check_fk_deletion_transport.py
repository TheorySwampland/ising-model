"""Exact source-martingale FK couplings for genuine graph deletions.

Run: uv run --offline python checks/check_fk_deletion_transport.py
Only integer/Fraction arithmetic is used in acceptance checks.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from collections import defaultdict, deque
from fractions import Fraction as Q
from pathlib import Path


def require(ok: bool, message: str) -> None:
    if not ok:
        raise AssertionError(message)


def sites(mask: int, n: int) -> list[int]:
    return [i for i in range(n) if mask >> i & 1]


def components(n: int, edges: list[tuple[int, int, Q]], bits: int) -> tuple[int, ...]:
    parent = list(range(n))
    def root(i: int) -> int:
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i
    for e, (i, j, _) in enumerate(edges):
        if bits >> e & 1:
            parent[root(i)] = root(j)
    groups: dict[int, int] = defaultdict(int)
    for i in range(n):
        groups[root(i)] |= 1 << i
    return tuple(sorted(groups.values()))


def spin_law(n: int, edges: list[tuple[int, int, Q]], removed: int = 0):
    active = sites(((1 << n) - 1) ^ removed, n)
    raw = {}
    for signs in itertools.product((-1, 1), repeat=len(active)):
        x = [0] * n
        for i, sign in zip(active, signs):
            x[i] = sign
        mass = 1
        for i, j, t in edges:
            if x[i] and x[j]:
                mass *= t.denominator + t.numerator * x[i] * x[j]
        raw[tuple(x)] = mass
    norm = sum(raw.values())
    return {x: Q(mass, norm) for x, mass in raw.items()}


def fk_raw(n: int, edges: list[tuple[int, int, Q]], removed: int = 0):
    # p=2a/(a+b). Common denominators cancel: open 2a, closed b-a.
    raw, parts = {}, {}
    for bits in range(1 << len(edges)):
        mass = 1
        for e, (i, j, t) in enumerate(edges):
            if removed & ((1 << i) | (1 << j)):
                if bits >> e & 1:
                    mass = 0
                    break
            else:
                mass *= 2*t.numerator if bits >> e & 1 else t.denominator-t.numerator
        if mass:
            part = components(n, edges, bits)
            raw[bits] = mass * (1 << len(part))
            parts[bits] = part
    return raw, parts


def color_law(n: int, raw, parts, removed: int):
    histogram = defaultdict(Q)
    keep = ((1 << n) - 1) ^ removed
    norm = sum(raw.values())
    for bits, mass in raw.items():
        active = [k & keep for k in parts[bits] if k & keep]
        atom = Q(mass, norm * (1 << len(active)))
        for signs in itertools.product((-1, 1), repeat=len(active)):
            x = [0]*n
            for mask, sign in zip(active, signs):
                for i in sites(mask, n):
                    x[i] = sign
            histogram[tuple(x)] += atom
    return dict(histogram)


class Flow:
    """Small exact-integer Dinic network; no floating-point LP solver."""
    def __init__(self, n: int):
        self.graph = [[] for _ in range(n)]
    def edge(self, u: int, v: int, cap: int):
        forward = [v, len(self.graph[v]), cap]
        back = [u, len(self.graph[u]), 0]
        self.graph[u].append(forward)
        self.graph[v].append(back)
        return forward
    def run(self, s: int, t: int, target: int) -> int:
        total = 0
        while total < target:
            level = [-1] * len(self.graph)
            level[s] = 0
            queue = deque([s])
            while queue:
                u = queue.popleft()
                for v, _, cap in self.graph[u]:
                    if cap and level[v] < 0:
                        level[v] = level[u] + 1
                        queue.append(v)
            if level[t] < 0:
                break
            nxt = [0] * len(level)
            def send(u: int, amount: int) -> int:
                if u == t:
                    return amount
                while nxt[u] < len(self.graph[u]):
                    edge = self.graph[u][nxt[u]]
                    v, reverse, cap = edge
                    if cap and level[v] == level[u] + 1:
                        pushed = send(v, min(amount, cap))
                        if pushed:
                            edge[2] -= pushed
                            self.graph[v][reverse][2] += pushed
                            return pushed
                    nxt[u] += 1
                return 0
            while total < target:
                sent = send(s, target-total)
                if not sent:
                    break
                total += sent
        return total


def nested_coupling(lower, upper):
    zl, zu = sum(lower.values()), sum(upper.values())
    if lower == upper:
        return [(m, m, Q(w, zl)) for m, w in lower.items()]
    ls, us = list(lower), list(upper)
    sink, source = len(ls)+len(us)+1, len(ls)+len(us)
    network = Flow(sink+1)
    target = zl*zu
    for j, m in enumerate(ls):
        network.edge(source, j, lower[m]*zu)
    for j, m in enumerate(us):
        network.edge(len(ls)+j, sink, upper[m]*zl)
    links = []
    for j, lo in enumerate(ls):
        for k, hi in enumerate(us):
            if lo & hi == lo:
                edge = network.edge(j, len(ls)+k, target)
                links.append((lo, hi, edge))
    require(network.run(source, sink, target) == target, 'monotone FK transport exists')
    answer = [(lo, hi, Q(target-edge[2], target)) for lo, hi, edge in links if edge[2] < target]
    ml, mu = defaultdict(Q), defaultdict(Q)
    for lo, hi, p in answer:
        require(lo & hi == lo, 'transport is nested')
        ml[lo] += p
        mu[hi] += p
    require(dict(ml) == {m: Q(p, zl) for m, p in lower.items()}, 'lower FK marginal')
    require(dict(mu) == {m: Q(p, zu) for m, p in upper.items()}, 'upper FK marginal')
    return answer


def error_kernel(n, upper_part, lower_part, removed, weights):
    keep = ((1 << n)-1) ^ removed
    d = [[Q(0) for _ in range(n)] for _ in range(n)]
    loss = Q(0)
    for parent in upper_part:
        ids = sites(parent, n)
        children = [b & keep for b in lower_part if b & keep and b & parent]
        require(all(b & parent == b for b in children), 'lower partition refines upper')
        masses = [sum(weights[i] for i in sites(b, n)) for b in children]
        w = sum(weights[i] for i in ids)
        probability = [Q(x, w) if w else Q(0) for x in masses]
        child_of = {i: k for k, b in enumerate(children) for i in sites(b, n)}
        p_at = {i: probability[child_of[i]] if i in child_of else Q(0) for i in ids}
        for i in ids:
            for j in ids:
                same = i in child_of and j in child_of and child_of[i] == child_of[j]
                d[i][j] = 1+int(same)-p_at[i]-p_at[j]
                require(0 <= d[i][j] <= 2, 'conditional difference covariance nonnegative')
        loss += w*w-sum(x*x for x in masses)
        if w:
            # Exact martingale check for every lower coloring of this parent.
            for signs in itertools.product((-1, 1), repeat=len(children)):
                conditional_upper = w*sum((p*z for p, z in zip(probability, signs)), Q(0))
                actual_lower = sum(x*z for x, z in zip(masses, signs))
                require(conditional_upper == actual_lower, 'source conditional martingale')
    qform = sum(weights[i]*d[i][j]*weights[j] for i in range(n) for j in range(n))
    require(qform == loss, 'exact source transport cost')
    return d, loss


def direct_color_error(n, upper_part, lower_part, removed, weights):
    """Independent enumeration of child choice, its fresh-color option and all colors."""
    keep = ((1 << n)-1) ^ removed
    result = [[Q(0) for _ in range(n)] for _ in range(n)]
    for parent in upper_part:
        ids = sites(parent, n)
        children = [b & keep for b in lower_part if b & keep and b & parent]
        masses = [sum(weights[i] for i in sites(b, n)) for b in children]
        w = sum(weights[i] for i in ids)
        choices = [(k, Q(m, w)) for k, m in enumerate(masses) if m] if w else []
        fresh = 1-sum((p for _, p in choices), Q(0))
        if fresh:
            choices.append((-1, fresh))
        for signs in itertools.product((-1, 1), repeat=len(children)):
            y = {i: signs[k] for k, b in enumerate(children) for i in sites(b, n)}
            for selected, pc in choices:
                options = [(signs[selected], Q(1))] if selected >= 0 else [(-1, Q(1, 2)), (1, Q(1, 2))]
                for upper, pf in options:
                    atom = pc*pf/(1 << len(children))
                    for i in ids:
                        for j in ids:
                            result[i][j] += atom*(upper-y.get(i, 0))*(upper-y.get(j, 0))
    return result


def variance(law, weights):
    return sum((p*sum(w*x for w, x in zip(weights, spin))**2 for spin, p in law.items()), Q(0))


def source_components(n, edges, weights, variance_value):
    """Separate exact current calculation; sums all multiplicities by parity/support."""
    z0, histogram, count = 0, defaultdict(int), 0
    for labels in itertools.product(range(3), repeat=len(edges)):
        open_mask = boundary = 0
        mass = 1
        for e, (label, (i, j, t)) in enumerate(zip(labels, edges)):
            a, b = t.numerator, t.denominator
            mass *= (b*b-a*a, 2*a*a, 2*a*b)[label]
            if label:
                open_mask |= 1 << e
            if label == 2:
                boundary ^= (1 << i) | (1 << j)
        if not mass:
            continue
        count += 1
        part = components(n, edges, open_mask)
        mass *= 1 << len(part)
        if boundary == 0:
            z0 += mass
            for i, w in enumerate(weights):
                histogram[next(b for b in part if b >> i & 1)] += w*w*mass
        elif boundary.bit_count() == 2:
            i, j = sites(boundary, n)
            histogram[next(b for b in part if b >> i & 1)] += 2*weights[i]*weights[j]*mass
    law = {m: Q(p, z0)/variance_value for m, p in histogram.items() if p}
    require(sum(law.values()) == 1, 'source current law normalization')
    return law, count


def run():
    models = [
        ('isolated', 1, [], [2]),
        ('edge', 2, [(0, 1, Q(1, 2))], [1, 3]),
        ('path', 3, [(0, 1, Q(1, 3)), (1, 2, Q(3, 4))], [2, 0, 3]),
        ('triangle', 3, [(0, 1, Q(1, 4)), (1, 2, Q(1, 2)), (2, 0, Q(2, 3))], [1, 2, 4]),
        ('star', 4, [(0, i, Q(1, 2)) for i in (1, 2, 3)], [0, 1, 2, 8]),
        ('square', 4, [(0, 1, Q(1, 3)), (1, 2, Q(1, 3)), (2, 3, Q(1, 3)), (3, 0, Q(1, 3))], [1, 3, 0, 2]),
        ('square_leaf', 5, [(0, 1, Q(2, 3)), (1, 2, Q(2, 3)), (2, 3, Q(2, 3)), (3, 0, Q(2, 3)), (3, 4, Q(2, 3))], [1, 0, 2, 1, 5]),
        ('shared_squares', 6, [(0, 1, Q(1, 3)), (1, 2, Q(1, 3)), (2, 3, Q(1, 3)), (3, 0, Q(1, 3)), (1, 4, Q(1, 3)), (4, 5, Q(1, 3)), (5, 2, Q(1, 3))], [1, 0, 2, 1, 4, 1]),
        ('disconnected_zero', 4, [(0, 1, Q(1, 2)), (1, 2, Q(0)), (2, 3, Q(3, 4))], [1, 2, 0, 5]),
    ]
    result = {'baseline': 'aa6de53198603e75c4e556fab0224e9d1cd417b4',
              'arithmetic': 'Exact integer monotone max-flow, Fraction spin/FK coloring and untruncated parity-current sums.',
              'models': len(models), 'deleted_domains': 0, 'nested_fk_atoms': 0,
              'spin_marginal_atoms': 0, 'direct_color_bilinear_entries': 0,
              'signed_probe_checks': 0, 'transport_cost_identities': 0,
              'source_current_states': 0, 'source_deletion_transport_identities': 0,
              'changed_source_measure_bounds': 0, 'separator_bounds': 0,
              'examples': []}
    for name, n, edges, weights in models:
        upper_spin = spin_law(n, edges)
        upper, uparts = fk_raw(n, edges)
        require(color_law(n, upper, uparts, 0) == upper_spin, 'upper ES full marginal')
        v = variance(upper_spin, weights)
        fourth = sum((p*sum(w*x for w, x in zip(weights, spin))**4 for spin, p in upper_spin.items()), Q(0))
        g = [[sum((p*x[i]*x[j] for x, p in upper_spin.items()), Q(0)) for j in range(n)] for i in range(n)]
        costs, deleted_variances = {}, {}
        for removed in range(1 << n):
            result['deleted_domains'] += 1
            lower_spin = spin_law(n, edges, removed)
            lower, lparts = fk_raw(n, edges, removed)
            require(color_law(n, lower, lparts, removed) == lower_spin, 'deleted ES full marginal')
            result['spin_marginal_atoms'] += len(lower_spin)
            joint = nested_coupling(lower, upper)
            result['nested_fk_atoms'] += len(joint)
            matrix = [[Q(0) for _ in range(n)] for _ in range(n)]
            for lo, hi, p in joint:
                d, _ = error_kernel(n, uparts[hi], lparts[lo], removed, weights)
                if n <= 3:
                    require(d == direct_color_error(n, uparts[hi], lparts[lo], removed, weights), 'direct color error kernel')
                    result['direct_color_bilinear_entries'] += n*n
                for i in range(n):
                    for j in range(n):
                        matrix[i][j] += p*d[i][j]
            vs = variance(lower_spin, weights)
            loss = v-vs
            require(loss >= 0, 'source variance monotonicity')
            cost = sum(weights[i]*matrix[i][j]*weights[j] for i in range(n) for j in range(n))
            require(cost == loss, 'averaged exact source martingale transport cost')
            result['transport_cost_identities'] += 1
            require(all(0 <= matrix[i][j] <= 2*g[i][j] for i in range(n) for j in range(n)), 'difference covariance envelope')
            for signs in itertools.product((-1, 1), repeat=n):
                test = [w*z for w, z in zip(weights, signs)]
                qf = sum(test[i]*matrix[i][j]*test[j] for i in range(n) for j in range(n))
                require(0 <= qf <= loss, 'all signed corners dominated by one source cost')
                result['signed_probe_checks'] += 1
            # A deterministic connectivity loss, including marked removed vertices.
            active_edges = sum(1 << e for e, (i, j, t) in enumerate(edges) if t and not removed & ((1 << i)|(1 << j)))
            parts = components(n, edges, active_edges)
            lost_pairs = sum(weights[i]*weights[j]*g[i][j] for i in range(n) for j in range(n)
                             if removed & ((1 << i)|(1 << j)) or not any(b >> i & 1 and b >> j & 1 for b in parts))
            require(lost_pairs <= loss, 'genuine deletion disconnectivity lower bound')
            result['separator_bounds'] += 1
            costs[removed], deleted_variances[removed] = cost, vs
        source, count = source_components(n, edges, weights, v)
        result['source_current_states'] += count
        mean_cost = sum((p*costs[s] for s, p in source.items()), Q(0))
        require(mean_cost == (3*v*v-fourth)/(2*v), 'random source deletion equals exact coupling cost')
        result['source_deletion_transport_identities'] += 1
        # A genuinely different envelope source; support zeros must not be removed from the model.
        env = [w+1 for w in weights]
        ve = variance(upper_spin, env)
        envelope_law, _ = source_components(n, edges, env, ve)
        for s in range(1 << n):
            require(source.get(s, Q(0)) <= ve/v*envelope_law.get(s, Q(0)), 'positive source-mixture RN domination')
            result['changed_source_measure_bounds'] += 1
        fourth_env = sum((p*sum(w*x for w, x in zip(env, spin))**4 for spin, p in upper_spin.items()), Q(0))
        changed_loss = sum((p*(ve-variance(spin_law(n, edges, s), env)) for s, p in source.items()), Q(0))
        require(changed_loss <= (3*ve*ve-fourth_env)/(2*v), 'changed-source mean transport budget')
        result['examples'].append({'model': name, 'variance': str(v), 'fourth_defect': str(3*v*v-fourth),
                                   'mean_transport_cost': str(mean_cost), 'deleted_domains': 1 << n})
    # A fiber guard: choosing largest NUMBER of sites instead of source mass can fail.
    wrong_cost, positive_loss = (12-2)**2+10**2, 12**2-2**2-10**2
    require(wrong_cost == 200 and positive_loss == 40, 'unweighted representative guard')
    # The source-specific martingale is not a simultaneous vector martingale.
    edge = [(0, 1, Q(1, 2))]
    gu, gl = spin_law(2, edge), spin_law(2, edge, 1)
    difference = [[sum((p*x[i]*x[j] for x, p in gu.items()), Q(0))-sum((p*x[i]*x[j] for x, p in gl.items()), Q(0)) for j in range(2)] for i in range(2)]
    determinant = difference[0][0]*difference[1][1]-difference[0][1]*difference[1][0]
    require(determinant == Q(-1, 4), 'one-edge covariance difference is not PSD')
    result['guards'] = {'wrong_unweighted_representative_cost': wrong_cost,
                        'same_fiber_variance_loss': positive_loss,
                        'one_edge_non_Loewner_determinant': '-1/4'}
    # Rate balance is algebraic; continuum Sobolev kernels are proved in the note, not numerically certified.
    rates = []
    for a in (Q(8, 5), Q(7, 4), Q(19, 10)):
        for s in (Q(3, 4), Q(1), Q(5, 4)):
            eta = (a+2*s-3)/a
            if eta > 0:
                require((a+2*s-3)/a == 1-(3-2*s)/a, 'near/far Sobolev rate balance')
                rates.append({'a': str(a), 's': str(s), 'eta': str(eta)})
    result['sobolev_rate_checks'] = rates
    result['all_checks_passed'] = True
    result['scope'] = 'Finite checks certify actual FK transport, full spin marginals and source-current averaging. Sobolev and conditional limiting-law results use the written analytic proof; no critical non-Gaussian limit is certified.'
    result['script_sha256'] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--write-results', type=Path)
    args = parser.parse_args()
    report = json.dumps(run(), indent=2, ensure_ascii=False) + '\n'
    if args.write_results:
        args.write_results.parent.mkdir(parents=True, exist_ok=True)
        args.write_results.write_text(report, encoding='utf-8')
    print(report, end='')
