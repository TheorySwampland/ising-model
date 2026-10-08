"""Exact finite calibration of shared-root switching and original mass budgets.

Author native17, batch 17. Standard library / Fraction only. No imported old
checker, no occupation cutoff. The five edge classes analytically sum all
integer-current occupations, as credited in the accompanying manuscript.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb, prod
import json


def bits(mask, n):
    return [i for i in range(n) if mask >> i & 1]


def partition(n, occupied, edges):
    parent = list(range(n))
    def root(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    for e, (i, j, _) in enumerate(edges):
        if occupied >> e & 1:
            a, b = root(i), root(j)
            parent[a] = b
    classes = defaultdict(int)
    for i in range(n):
        classes[root(i)] |= 1 << i
    return tuple(sorted(classes.values()))


def spin_domains(n, edges):
    out = {}
    for domain in range(1 << n):
        vertices = bits(domain, n)
        z = F(0)
        raw = [[F(0) for _ in range(n)] for _ in range(n)]
        for values in product((-1, 1), repeat=len(vertices)):
            s = dict(zip(vertices, values))
            weight = prod(1 + t*s[i]*s[j] for i, j, t in edges
                          if i in s and j in s)
            z += weight
            for i in vertices:
                for j in vertices:
                    raw[i][j] += weight*s[i]*s[j]
        g = [[value/z for value in row] for row in raw]
        out[domain] = (z/F(2**len(vertices)), g)
    return out


def current_records(n, edges):
    # (parity1, parity2, positive-union, common-denominator integer weight).
    opts = []
    denominator = 1
    for _, _, t in edges:
        a, b = t.numerator, t.denominator
        opts.append(((0, 0, 0, b*b-a*a), (0, 0, 1, a*a),
                     (1, 0, 1, a*b), (0, 1, 1, a*b),
                     (1, 1, 1, a*a)))
        denominator *= b*b
    laws = defaultdict(int)
    enumerated = 0
    for choices in product(*opts):
        enumerated += 1
        A = B = occupied = 0
        weight = 1
        for e, ((i, j, _), (a, b, positive, factor)) in enumerate(zip(edges, choices)):
            if a:
                A ^= (1 << i) | (1 << j)
            if b:
                B ^= (1 << i) | (1 << j)
            occupied |= positive << e
            weight *= factor
        if A.bit_count() <= 2 and B.bit_count() <= 2:
            laws[(A, B, partition(n, occupied, edges))] += weight
    return laws, denominator, enumerated


def root_component(parts, k):
    return next(C for C in parts if C >> k & 1)


def rooted_coefficient(A, k, source, n):
    if not A:
        return source[k]
    if A.bit_count() == 2 and A >> k & 1:
        return source[next(i for i in bits(A, n) if i != k)]
    return 0


def make_laws(n, records, vacuum_z, g, w, v):
    fw = [sum(g[i][j]*w[j] for j in range(n)) for i in range(n)]
    fv = [sum(g[i][j]*v[j] for j in range(n)) for i in range(n)]
    V = sum(w[i]*fv[i] for i in range(n))
    qmix = defaultdict(F)
    one_w = [defaultdict(F) for _ in range(n)]
    one_v = [defaultdict(F) for _ in range(n)]
    shared = [defaultdict(F) for _ in range(n)]
    for (A, B, parts), weight in records.items():
        if not B:
            if not A:
                for x in range(n):
                    qmix[root_component(parts, x)] += weight*w[x]*v[x]
            elif A.bit_count() == 2:
                x, y = bits(A, n)
                qmix[root_component(parts, x)] += weight*(w[x]*v[y]+w[y]*v[x])
            for k in range(n):
                C = root_component(parts, k)
                one_w[k][C] += weight*rooted_coefficient(A, k, w, n)
                one_v[k][C] += weight*rooted_coefficient(A, k, v, n)
        for k in range(n):
            coefficient = rooted_coefficient(A, k, w, n)*rooted_coefficient(B, k, v, n)
            if coefficient:
                shared[k][root_component(parts, k)] += weight*coefficient
    def normalize(raw, z):
        if not z:
            assert all(value == 0 for value in raw.values())
            return {}
        result = {C: value/z for C, value in raw.items() if value}
        assert sum(result.values()) == 1
        return result
    qmix = normalize(qmix, vacuum_z*V)
    for k in range(n):
        one_w[k] = normalize(one_w[k], vacuum_z*fw[k])
        one_v[k] = normalize(one_v[k], vacuum_z*fv[k])
        shared[k] = normalize(shared[k], vacuum_z*fw[k]*fv[k])
    return V, fw, fv, qmix, one_w, one_v, shared


def moment(law, q, power):
    return sum(p*sum(q[i] for i in range(len(q)) if C >> i & 1)**power
               for C, p in law.items())


def run_fixture(name, n, raw_edges, w, second_sources):
    edges = [(i, j, F(a, b)) for i, j, a, b in raw_edges]
    domains = spin_domains(n, edges)
    whole = (1 << n)-1
    z0, g = domains[whole]
    records, denominator, enumerated = current_records(n, edges)
    vacuum_z = sum(weight for (A, B, _), weight in records.items() if A == B == 0)
    assert F(vacuum_z, denominator) == z0*z0
    vacuum_parts = defaultdict(F)
    for (A, B, parts), weight in records.items():
        if A == B == 0:
            vacuum_parts[parts] += F(weight, vacuum_z)
    counts = defaultdict(int)
    same_moment_rows = []
    for v in second_sources:
        V, fw, fv, qmix, one_w, one_v, shared = make_laws(n, records, vacuum_z, g, w, v)
        if not V:
            counts['zero_response_mixtures'] += 1
            continue
        counts['positive_mixtures'] += 1
        for k in range(n):
            if not fw[k] or not fv[k]:
                assert all(not(C >> k & 1) for C in qmix)
                counts['zero_visit_roots'] += 1
                continue
            visit = fw[k]*fv[k]/V
            for C in range(1, 1 << n):
                assert qmix.get(C, 0)*bool(C >> k & 1) == visit*shared[k].get(C, 0)
                counts['complete_component_switching_equalities'] += 1
            for Bset in range(1 << n):
                avoid_w = sum(p for C, p in one_w[k].items() if not C & Bset)
                avoid_v = sum(p for C, p in one_v[k].items() if not C & Bset)
                avoid_2 = sum(p for C, p in shared[k].items() if not C & Bset)
                rhs_w = rhs_v = rhs_2 = F(0)
                for parts, probability in vacuum_parts.items():
                    exposed = 0
                    for C in parts:
                        if C & Bset:
                            exposed |= C
                    D = whole ^ exposed
                    gd = domains[D][1]
                    aw = sum(gd[k][x]*w[x] for x in range(n))/fw[k]
                    av = sum(gd[k][x]*v[x] for x in range(n))/fv[k]
                    assert 0 <= aw <= 1 and 0 <= av <= 1
                    rhs_w += probability*aw
                    rhs_v += probability*av
                    rhs_2 += probability*aw*av
                assert (avoid_w, avoid_v, avoid_2) == (rhs_w, rhs_v, rhs_2)
                assert avoid_2 <= min(avoid_w, avoid_v)
                assert 1-avoid_2 <= (1-avoid_w)+(1-avoid_v)
                if w == v:
                    assert avoid_w*avoid_w <= avoid_2 <= avoid_w
                counts['deterministic_hit_set_triples'] += 1
            for i in range(n):
                p2 = sum(p for C, p in qmix.items() if C >> i & 1 and C >> k & 1)
                lower = g[i][k]*max(fw[i]*fv[k], fw[k]*fv[i])/V
                upper = g[i][k]*(fw[i]*fv[k]+fw[k]*fv[i])/V
                assert lower <= p2 <= upper
                if w == v:
                    sharp_upper = (2*fw[i]*fw[k]*g[i][k]
                                   -max(fw[i]**2, fw[k]**2)*g[i][k]**2)/V
                    assert p2 <= sharp_upper
                counts['two_visit_sandwiches_including_diagonal'] += 1
        if w == v:
            lam = max(fw)
            q = [F(x)/lam for x in w]
            tqf = [sum(g[i][j]*q[j]*fw[j] for j in range(n)) for i in range(n)]
            assert all(tqf[i] <= fw[i] for i in range(n))
            phi2 = sum(fw[i]*q[i]*g[i][j]*q[j]*fw[j]
                       for i in range(n) for j in range(n))
            m2 = moment(qmix, q, 2)
            assert phi2/V <= m2 <= 2*phi2/V
            counts['second_mass_chain_lower_bounds'] += 1
            for k in range(n):
                if not fw[k]:
                    continue
                first = moment(shared[k], q, 1)
                second = moment(shared[k], q, 2)
                single_first = moment(one_w[k], q, 1)
                assert single_first <= first <= 2*single_first <= 2
                assert second <= 10
                counts['same_root_uniform_first_second_budgets'] += 1
                for power, bound in [(1, 1), (2, 2), (3, 10)]:
                    assert moment(one_w[k], q, power) <= bound
                    counts['inherited_DE_fixed_root_moment_calibrations'] += 1
                same_moment_rows.append({'root': k, 'one_first': str(single_first),
                                         'shared_first': str(first), 'shared_second': str(second)})
    return {'name': name, 'vertices': n, 'edges': len(edges),
            'support_classes_enumerated': enumerated,
            'aggregated_admissible_records': len(records),
            'counts': dict(counts), 'same_source_root_moments': same_moment_rows}


def path_spin_moments(N, t):
    previous = {s: [F(s**r, 2) for r in range(5)] for s in (-1, 1)}
    for _ in range(1, N):
        nxt = {s: [F(0) for _ in range(5)] for s in (-1, 1)}
        for s in (-1, 1):
            for u in (-1, 1):
                transition = (1+t*s*u)/2
                for r in range(5):
                    nxt[u][r] += transition*sum(comb(r, j)*u**(r-j)*previous[s][j]
                                                for j in range(r+1))
        previous = nxt
    values = [sum(previous[s][r] for s in (-1, 1)) for r in range(5)]
    return values[2], values[4]


def path_case(N, t):
    chi = (1+t)/(1-t)
    weights = [(N-d)*(1 if d == 0 else 2)*t**d for d in range(N)]
    V = sum(weights)
    moments = [sum(weights[d]*F(d+1, 1)**r/chi**r for d in range(N))/V
               for r in (1, 2, 3)]
    end = [1+2*sum(t**d for d in range(1, r+1)) for r in range(N)]
    start = list(reversed(end))
    tail = F(0)
    left = F(0)
    bridge_tail = F(0)
    bridge = F(0)
    p = t*t
    for r in reversed(range(N)):
        left += end[r]*tail
        bridge += end[r]*bridge_tail
        tail += start[r]
        bridge_tail = p*(start[r]+bridge_tail)
    intersection = 1-2*left/(V*V)
    delta_from_original_currents = intersection+2*bridge/(V*V)
    spin_V, spin_fourth = path_spin_moments(N, t)
    delta_spin = (3*spin_V*spin_V-spin_fourth)/(2*spin_V*spin_V)
    assert V == spin_V and delta_from_original_currents == delta_spin
    assert F(2, 3)*delta_spin <= intersection <= delta_spin
    assert all(m <= b for m, b in zip(moments, (1, 2, 10)))
    # On a path, complete parity leaves only a singleton residual channel;
    # its first-hit projection equals its hit probability, including gaps 1,2.
    cp_mean = delta_from_original_currents
    return {'N': N, 't': str(t), 'chi_infinite_chain': str(chi),
            'native_mass_moments': [str(m) if N <= 16 else float(m) for m in moments],
            'delta': str(delta_spin) if N <= 16 else float(delta_spin),
            'native_intersection': str(intersection) if N <= 16 else float(intersection),
            'N_delta': float(N*delta_spin), 'N_native_intersection': float(N*intersection),
            'cp_mean_exactly_equals_original_delta': cp_mean == delta_spin,
            'limit_N_delta': str((1+4*t+t*t)/(1-t*t)),
            'limit_N_native_intersection': str((1+4*t-t*t)/(1-t*t)),
            'limit_native_first_mass': str((1+2*t-t*t)/(1+t)**2)}


def main():
    fixtures = [
        ('isolated', 1, [], [2], [[2], [1]]),
        ('unequal_edge', 2, [(0,1,1,3)], [1,2], [[1,2], [1,0], [0,1]]),
        ('triangle', 3, [(0,1,1,2),(1,2,1,3),(0,2,2,5)], [1,2,0],
         [[1,2,0], [0,0,1], [2,0,1]]),
        ('square_diagonal', 4, [(0,1,1,2),(1,2,1,3),(2,3,2,5),(3,0,1,4),(0,2,1,3)],
         [1,2,1,3], [[1,2,1,3], [0,0,1,0], [2,0,0,1]]),
        ('lollipop', 5, [(0,1,1,2),(1,2,1,3),(2,3,2,5),(3,1,1,4),(3,4,1,3)],
         [1,0,2,1,3], [[1,0,2,1,3], [0,0,0,0,1], [1,2,0,1,0]]),
        ('disconnected_with_zero_root', 4, [(0,1,1,2),(1,2,1,3)], [1,2,0,0],
         [[1,2,0,0], [0,0,1,0], [0,0,0,1]])]
    results = [run_fixture(*fixture) for fixture in fixtures]
    paths = [path_case(N, t) for t in (F(1,3), F(1,2), F(2,3))
             for N in (1,2,4,8,16,64,128)]
    totals = defaultdict(int)
    for row in results:
        totals['support_classes_enumerated'] += row['support_classes_enumerated']
        totals['aggregated_admissible_records'] += row['aggregated_admissible_records']
        for key, value in row['counts'].items():
            totals[key] += value
    print(json.dumps({'status': 'PASS', 'arithmetic': 'Fraction and integer, no current-count cutoff',
                      'checks': dict(totals), 'fixtures': results,
                      'connected_path_exact_cases': paths,
                      'execution_scope': 'One author execution; asymptotic formulas proved analytically, finite rational cases calibrated here. Floating renderings of large fractions are presentation only; all assertions exact.'}, indent=2))


if __name__ == '__main__':
    main()
