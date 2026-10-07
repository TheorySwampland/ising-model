"""Exact finite ghost-component and endpoint-transfer calibration.

Run with uv run --no-project check/green_interaction_transfer.py.
Internal current multiplicities are summed exactly; ghost coefficients through
degree six retain their exact factorials. This is not a critical estimate.
"""

from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import factorial
import json

from augmentation_transfer import bits, component, model


ORDER = 6


def convolution(a, b, order=ORDER):
    out = [F(0)] * (order + 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b[:order + 1 - i]):
            out[i + j] += x * y
    return out


def current_record(mask, all_edge):
    edge = [(a, b, q) for a, b, q in all_edge
            if mask & (1 << a) and mask & (1 << b)]
    record = []
    for state in product(range(3), repeat=len(edge)):
        parity, support, weight = 0, 0, F(1)
        for j, ((a, b, q), value) in enumerate(zip(edge, state)):
            c, s = (q + 1 / q) / 2, (q - 1 / q) / 2
            weight *= (F(1), c - 1, s)[value]
            if value:
                support |= 1 << j
            if value == 2:
                parity ^= (1 << a) ^ (1 << b)
        if weight:
            record.append((parity, support, weight))
    return edge, record


def activity(mask, all_edge, w):
    if not mask:
        return [F(0)] * 4
    vertices = bits(mask)
    edge, record = current_record(mask, all_edge)

    @lru_cache(None)
    def ghost_polynomial(p1, p2):
        poly = [F(1)] + [F(0)] * ORDER
        for parity in (p1, p2):
            for x in vertices:
                odd = bool(parity & (1 << x))
                factor = [w[x] ** j / factorial(j) if j % 2 == odd
                          else F(0) for j in range(ORDER + 1)]
                poly = convolution(poly, factor)
        return poly

    result = [F(0)] * (ORDER + 1)
    for p1, s1, weight1 in record:
        for p2, s2, weight2 in record:
            if component(vertices[0], edge, s1 | s2) != mask:
                continue
            poly = ghost_polynomial(p1, p2)
            for r, value in enumerate(poly):
                result[r] += weight1 * weight2 * value
    assert result[1] == result[3] == result[5] == 0
    return result[::2]


def marked_law(mask, all_edge, w, data):
    if not data['v']:
        return {(-1, -1, 0): F(1)}
    vertex = bits(mask)
    edge, record = current_record(mask, all_edge)
    law = defaultdict(F)
    for p1, s1, weight1 in record:
        mark = bits(p1)
        if len(mark) not in (0, 2):
            continue
        pairs = [(a, a) for a in vertex] if not mark else [tuple(mark), tuple(reversed(mark))]
        for p2, s2, weight2 in record:
            if p2:
                continue
            for a, b in pairs:
                k = component(a, edge, s1 | s2)
                law[a, b, k] += w[a] * w[b] * weight1 * weight2 / (data['v'] * data['z'] ** 2)
    law = {key: mass for key, mass in law.items() if mass}
    assert sum(law.values(), F(0)) == 1
    return law


def spin_polynomial(mask, all_edge, w):
    vertex = bits(mask)
    edge = [(a, b, q) for a, b, q in all_edge if a in vertex and b in vertex]
    total = F(0)
    coefficient = [F(0)] * (ORDER + 1)
    for signs in product((-1, 1), repeat=len(vertex)):
        sigma = dict(zip(vertex, signs))
        weight = F(1)
        for a, b, q in edge:
            weight *= q ** (sigma[a] * sigma[b])
        magnetic = sum((w[a] * sigma[a] for a in vertex), F(0))
        total += weight
        for j in range(ORDER + 1):
            coefficient[j] += weight * magnetic ** j / factorial(j)
    phi = [x / total for x in coefficient]
    return total / (2 ** len(vertex)), convolution(phi, phi)[::2], 2 * phi[2], 24 * phi[4]


def verify(name, n, edge, source):
    full = (1 << n) - 1
    data = {mask: model(mask, edge, source) for mask in range(full + 1)}
    act = {mask: activity(mask, edge, source) for mask in range(full + 1)}
    global_act = {}
    state_checks = contraction_checks = 0

    @lru_cache(None)
    def gas(mask, restricted):
        if not mask:
            return (F(1), F(0), F(0), F(0))
        root = 1 << bits(mask)[0]
        result = [F(0)] * 4
        k = mask
        while k:
            if k & root:
                factor = act[k] if not restricted else act[k][:2] + [F(0), F(0)]
                poly = convolution(factor, gas(mask ^ k, restricted), 3)
                result = [a + b for a, b in zip(result, poly)]
            k = (k - 1) & mask
        return tuple(result)

    @lru_cache(None)
    def accepted(mask, m, original_v):
        if not m:
            return F(1)
        if not data[mask]['v']:
            return F(0)
        value = sum((p * accepted(mask ^ k, m - 1, original_v)
                     for k, p in data[mask]['q'].items()), F(0))
        return value * data[mask]['v'] / original_v

    for mask, item in data.items():
        z, c, v, fourth = spin_polynomial(mask, edge, source)
        assert z == item['z'] and v == item['v']
        assert list(gas(mask, False)) == [x * z * z for x in c]
        assert act[mask][1] == item['q'].get(mask, F(0)) * v * z ** 2
        quartic = 3 * v * v - fourth
        globals_here = [sum((act[k][r] * data[mask ^ k]['z'] ** 2 / z ** 2
                             for k in range(1, full + 1) if not k & ~mask), F(0))
                        for r in range(4)]
        global_act[mask] = globals_here
        assert globals_here[1] == v and globals_here[2] == quartic / 6
        if not v:
            continue
        delta = quartic / (2 * v * v)
        restricted = [x / z ** 2 for x in gas(mask, True)]
        for m in range(1, 4):
            tm = accepted(mask, m, v)
            assert restricted[m] == v ** m * tm / factorial(m)
            assert 0 <= 1 - tm <= min(F(1), F(m * (m - 1), 2) * delta)
            if m >= 2:
                assert 0 <= globals_here[m] <= c[m] - restricted[m] <= delta * v ** m / (2 * factorial(m - 2))
        state_checks += 1

    for mask, item in data.items():
        if not item['v']:
            continue
        for r in range(1, 4):
            left = sum((p * global_act[mask ^ k][r] for k, p in item['q'].items()), F(0))
            right = sum((act[k][r] * data[mask ^ k]['z'] ** 2 * data[mask ^ k]['v']
                         / (item['z'] ** 2 * item['v'])
                         for k in range(1, full + 1) if not k & ~mask), F(0))
            assert left == right <= global_act[mask][r]
            contraction_checks += 1

    laws = {mask: marked_law(mask, edge, source, data[mask]) for mask in data}
    pair = defaultdict(F)
    for (a, b, _), mass in laws[full].items():
        pair[a, b] += mass
    endpoint_checks = 0
    tv_records = []
    _, _, v, fourth = spin_polynomial(full, edge, source)
    delta = (3 * v * v - fourth) / (2 * v * v)
    for horizon in (2, 3):
        seq, eta = defaultdict(F), defaultdict(F)

        def walk(mask, pairs, mass, acc):
            if len(pairs) == horizon:
                seq[pairs] += mass
                eta[pairs] += mass * acc
                return
            if pairs:
                acc *= data[mask]['v'] / v
            for (a, b, k), probability in laws[mask].items():
                walk(mask ^ k, pairs + ((a, b),), mass * probability, acc)

        walk(full, (), F(1), F(1))
        iid = {marks: F(1) for marks in product(pair, repeat=horizon)}
        for marks in iid:
            for mark in marks:
                iid[marks] *= pair[mark]
        for marks, mass in eta.items():
            assert mass <= seq[marks] and mass <= iid.get(marks, F(0))
            endpoint_checks += 1
        tm = sum(eta.values(), F(0))
        assert tm == accepted(full, horizon, v)
        tv = sum((abs(seq.get(key, F(0)) - iid.get(key, F(0)))
                  for key in set(seq) | set(iid)), F(0)) / 2
        assert tv <= 1 - tm <= F(horizon * (horizon - 1), 2) * delta
        tv_records.append({'m': horizon, 'T_m': str(tm), 'endpoint_TV': str(tv), 'common_mass_defect': str(1 - tm)})
    return {'graph': name, 'vertices': n, 'exp_coupling': [(a, b, str(q)) for a, b, q in edge],
            'source': list(map(str, source)), 'positive_variance_states': state_checks,
            'activity_contractions': contraction_checks, 'endpoint_submeasure_records': endpoint_checks,
            'delta': str(delta), 'history': tv_records}


def main():
    graphs = [
        ('path', 4, [(0, 1, F(2)), (1, 2, F(3, 2)), (2, 3, F(5, 4))], list(map(F, (1, 2, 1, 3)))),
        ('triangle', 3, [(0, 1, F(2)), (1, 2, F(3, 2)), (2, 0, F(5, 4))], list(map(F, (1, 2, 1)))),
        ('disconnected_zero_source', 4, [(0, 1, F(2)), (2, 3, F(3, 2))], list(map(F, (1, 0, 2, 1)))),
        ('six_independent_spins', 6, [], [F(1)] * 6),
    ]
    models = [verify(*args) for args in graphs]
    path_records = []
    for length in range(1, 5):
        edge = [(i, i + 1, F(2)) for i in range(length)]
        w = [F(1)] + [F(0)] * (length - 1) + [F(1)]
        a = activity((1 << (length + 1)) - 1, edge, w)
        s, c = F(3, 4), F(5, 4)
        assert a[0] == s ** (2 * length)
        assert a[1] == 2 * s ** (2 * length) + 2 * (s * c) ** length
        assert a[2] == F(4, 3) * a[1]
        ratio = a[1] ** 2 / (a[0] * a[2])
        assert ratio == F(3, 2) * (1 + (c / s) ** length)
        path_records.append({'length': length, 'activity_ratio': str(ratio)})
    z_path3 = F(5, 4) ** 2
    result = {'status': 'PASS', 'arithmetic': 'exact rational',
              'internal_current': 'all multiplicities summed into zero, positive even, odd',
              'ghost_coefficients': 'exact through six legs; factorial Taylor coefficients',
              'model': models, 'fixed_coupling_path_obstruction': path_records,
              'three_pair_law_distinction': {'accepted_density': str(z_path3 ** -2),
                                              'three_current_avoidance': str(z_path3 ** -3)},
              'scope': 'Finite graph calibration only; no critical probability estimate.'}
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
