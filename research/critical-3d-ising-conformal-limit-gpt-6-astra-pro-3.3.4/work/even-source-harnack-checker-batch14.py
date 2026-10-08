"""Exact finite-spin audit for even-source-harnack-audit-batch14.md.

Run with: uv run python even-source-harnack-checker-batch14.py
Every expectation is a Fraction. Couplings are encoded by t_e=tanh(K_e).
This checks identities and one explicit positive-field obstruction, not the
conjectured full-G Harnack inequality for arbitrary graphs or critical scales.
"""

from fractions import Fraction as Q
from itertools import combinations, product
from math import factorial
import json


def set_partitions(items):
    if not items:
        yield []
        return
    first, *rest = items
    for partition in set_partitions(rest):
        yield [[first]] + partition
        for j in range(len(partition)):
            yield partition[:j] + [[first] + partition[j]] + partition[j + 1:]


def cumulant(moment, labels):
    value = Q(0)
    for partition in set_partitions(list(labels)):
        term = Q((-1) ** (len(partition) - 1) * factorial(len(partition) - 1))
        for block in partition:
            term *= moment(block)
        value += term
    return value


class SpinModel:
    def __init__(self, n, edges):
        self.n = n
        self.weighted_spins = []
        for spin in product((-1, 1), repeat=n):
            weight = Q(1)
            for i, j, t in edges:
                weight *= 1 + t * spin[i] * spin[j]
            self.weighted_spins.append((spin, weight))
        self.partition = sum(w for _, w in self.weighted_spins)
        self.cache = {}

    def moment(self, labels):
        mask = 0
        for label in labels:
            mask ^= 1 << label
        if mask not in self.cache:
            value = Q(0)
            for spin, weight in self.weighted_spins:
                sign = 1
                for j in range(self.n):
                    if mask & (1 << j):
                        sign *= spin[j]
                value += sign * weight
            self.cache[mask] = value / self.partition
        return self.cache[mask]

    def pinned_moment(self, x, labels):
        return self.moment(labels) + self.moment([x] + list(labels))


def source_defect(model, a, b, c, d):
    m = model.moment
    return (m([a, b]) * m([c, d]) + m([a, c]) * m([b, d])
            + m([a, d]) * m([b, c]) - m([a, b, c, d]))


def replica_expectation(moment, q_labels, t_labels):
    # Direct expansion under two independent replicas; not the cumulant formula.
    labels = list(q_labels) + list(t_labels)
    value = Q(0)
    for assignments in product((0, 1), repeat=len(labels)):
        left, right = [], []
        sign = 1
        for pos, (label, side) in enumerate(zip(labels, assignments)):
            (left if side == 0 else right).append(label)
            if pos < len(q_labels) and side == 1:
                sign = -sign
        value += sign * moment(left) * moment(right)
    return value / 2 ** len(labels)


def audit_case(model, x, y, b, c, d):
    m = model.moment
    p = lambda labels: model.pinned_moment(x, labels)
    mean = lambda i: p([i])
    ports = [b, c, d]
    gap = source_defect(model, y, b, c, d) - m([x, y]) * source_defect(model, x, b, c, d)
    fourth = cumulant(p, [y, b, c, d])
    amplitudes = []
    for a in ports:
        others = [j for j in ports if j != a]
        third = cumulant(p, [y] + others)
        assert third <= 0, 'GHS sign failed in exact fixture'
        amplitudes.append(-mean(a) * third)
    assert gap == sum(amplitudes) - fourth

    linear_bound = sum((p([y, a]) - mean(y) * mean(a))
                       * p([j for j in ports if j != a]) for a in ports)
    conditional_cov = p([y] + ports) - mean(y) * p(ports)
    assert gap == linear_bound - conditional_cov

    for a in ports:
        k, ell = [j for j in ports if j != a]
        covariance = (replica_expectation(p, [y, a], [k, ell])
                      - replica_expectation(p, [y, a], [])
                      * replica_expectation(p, [], [k, ell]))
        right = fourth + 2 * (mean(k) * cumulant(p, [y, a, ell])
                             + mean(ell) * cumulant(p, [y, a, k]))
        assert 8 * covariance == right
        assert covariance <= 0, 'Lebowitz sign failed in exact fixture'

    lower = 2 * max(amplitudes) - sum(amplitudes)
    assert gap >= lower

    # Independent differentiation of every raw expectation with respect to K_xy.
    derivative = lambda labels: m(list(labels) + [x, y]) - m(labels) * m([x, y])
    d_defect = -derivative([x, b, c, d])
    correction = Q(0)
    for a in ports:
        other = [j for j in ports if j != a]
        d_defect += derivative([x, a]) * m(other) + m([x, a]) * derivative(other)
        correction += m([x, a]) * (m([x, y] + other) - m([x, y]) * m(other))
    assert correction >= 0
    assert d_defect == gap + correction
    return {'gap': str(gap), 'conditional_fourth': str(fourth),
            'A': list(map(str, amplitudes)), 'Lebowitz_lower_bound': str(lower),
            'derivative_correction': str(correction)}


def main():
    star = SpinModel(5, [(0, 1, Q(3, 4)), (1, 2, Q(1, 2)),
                         (1, 3, Q(1, 2)), (1, 4, Q(1, 2))])
    fixture = audit_case(star, 0, 1, 2, 3, 4)
    assert fixture['gap'] == '7/64'
    assert fixture['conditional_fourth'] == '77/1024'
    assert fixture['A'] == ['63/1024'] * 3
    assert fixture['Lebowitz_lower_bound'] == '-63/1024'

    models = [
        ('pinned_positive_fourth_star', star),
        ('six_site_path', SpinModel(6, [(i, i + 1, Q(i + 1, i + 4)) for i in range(5)])),
        ('six_site_complete', SpinModel(6, [(i, j, Q(1 + ((i + j) % 3), 7))
                                            for i, j in combinations(range(6), 2)])),
    ]
    total = 0
    reports = []
    for name, model in models:
        count = 0
        minimum = None
        for x in range(model.n):
            for y in range(model.n):
                if x == y:
                    continue
                for ports in combinations([i for i in range(model.n) if i not in (x, y)], 3):
                    report = audit_case(model, x, y, *ports)
                    gap = Q(report['gap'])
                    minimum = gap if minimum is None else min(minimum, gap)
                    count += 1
        total += count
        reports.append({'model': name, 'distinct_label_cases': count,
                        'minimum_exact_harnack_gap': str(minimum)})
    print(json.dumps({'status': 'exact identity and finite-obstruction audit passed',
                      'scope': 'finite fixtures only; no general Harnack or critical-scale proof',
                      'total_distinct_label_cases': total, 'models': reports,
                      'positive_conditional_fourth_fixture': fixture}, indent=2))


if __name__ == '__main__':
    main()
