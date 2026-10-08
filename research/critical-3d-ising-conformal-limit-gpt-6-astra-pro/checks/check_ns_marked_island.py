"""Exact finite checks for P23, using fresh full-parity killing and spin-sum oracles.

No previous checker is imported. Infinite-lattice geometry and asymptotics are not tested.
"""
from functools import lru_cache
from fractions import Fraction as Q
from itertools import product
import json
from pathlib import Path


def exact_fixture(name, vertices, edges, t, weights):
    n = len(vertices)
    m = len(edges)
    full = (1 << m) - 1
    ends = tuple((1 << u) ^ (1 << v) for u, v in edges)
    adjacent = tuple(tuple(i for i, e in enumerate(edges) if v in e) for v in range(n))
    w = tuple(map(Q, weights))

    @lru_cache(None)
    def component(available):
        unseen = set(range(n))
        out = []
        while unseen:
            todo = [min(unseen)]
            unseen.remove(todo[0])
            group = []
            while todo:
                u = todo.pop()
                group.append(u)
                for i in adjacent[u]:
                    if not (available >> i) & 1:
                        continue
                    a, b = edges[i]
                    v = a ^ b ^ u
                    if v in unseen:
                        unseen.remove(v)
                        todo.append(v)
            out.append(tuple(sorted(group)))
        return tuple(out)

    @lru_cache(None)
    def feasible(available, source):
        return all(sum((source >> v) & 1 for v in c) % 2 == 0 for c in component(available))

    @lru_cache(None)
    def spin_moments(available):
        # Independent direct spin sum: exp(K sigma_u sigma_v) is proportional
        # to denominator(t) + numerator(t) sigma_u sigma_v on every present edge.
        numerator = [0] * (1 << n)
        denominator = 0
        for sign_bits in range(1 << n):
            spin = tuple(1 if (sign_bits >> v) & 1 else -1 for v in range(n))
            weight = 1
            for i, (u, v) in enumerate(edges):
                if (available >> i) & 1:
                    weight *= t.denominator + t.numerator * spin[u] * spin[v]
            denominator += weight
            for source in range(1 << n):
                val = 1
                for v in range(n):
                    if (source >> v) & 1:
                        val *= spin[v]
                numerator[source] += weight * val
        return tuple(Q(a, denominator) for a in numerator)

    def corr(available, a, b):
        return spin_moments(available)[(1 << a) ^ (1 << b)]

    def covariance(available, a, b):
        return sum(a[i] * b[j] * corr(available, i, j) for i in range(n) for j in range(n))

    parity = {}
    for mask in range(1 << m):
        source = 0
        for i in range(m):
            if (mask >> i) & 1:
                source ^= ends[i]
        parity.setdefault(source, []).append((mask, t ** mask.bit_count()))
    partition = {s: sum(a for _, a in entries) for s, entries in parity.items()}
    z0 = partition[0]
    g = spin_moments(full)
    for source, z in partition.items():
        assert z / z0 == g[source]

    @lru_cache(None)
    def walk(original_source, eta1, eta2):
        # Both actual parity arrays are read completely by the oracle, while the
        # algorithm exposes only its prescribed next edge and uses ORIGINAL charges.
        s1, s2, available, number = original_source, 0, full, 0
        while s1 or s2:
            charged = s1 | s2
            u = (charged & -charged).bit_length() - 1
            choices = [i for i in adjacent[u] if (available >> i) & 1]
            assert choices
            i = choices[0]
            available ^= 1 << i
            number += 1
            if (eta1 >> i) & 1:
                s1 ^= ends[i]
            if (eta2 >> i) & 1:
                s2 ^= ends[i]
            if not feasible(available, s1) or not feasible(available, s2):
                return True, number, available
        return False, number, available

    @lru_cache(None)
    def killed_kernel(original_source, target_source, colour):
        actual1 = original_source ^ target_source if colour == 1 else original_source
        actual2 = 0 if colour == 1 else target_source
        return sum(w1 * w2 for e1, w1 in parity[actual1] for e2, w2 in parity[actual2]
                   if walk(original_source, e1, e2)[0]) / (z0 * z0)

    variance = covariance(full, w, w)
    fourth = sum(w[a] * w[b] * w[x] * w[y] * g[(1 << a) ^ (1 << b) ^ (1 << x) ^ (1 << y)]
                 for a, b, x, y in product(range(n), repeat=4))
    delta = (3 * variance * variance - fourth) / (2 * variance * variance)
    nu1 = nu2 = wick = missing = Q(0)
    strict_lower = strict_upper = repetition_cases = 0
    for a, b, x, y in product(range(n), repeat=4):
        ab = (1 << a) ^ (1 << b)
        xy = (1 << x) ^ (1 << y)
        k1 = killed_kernel(ab, xy, 1)
        k2 = killed_kernel(ab, xy, 2)
        cross = corr(full, a, x) * corr(full, b, y) + corr(full, a, y) * corr(full, b, x)
        defect = corr(full, a, b) * corr(full, x, y) + cross - g[ab ^ xy]
        assert 0 <= k2 <= defect / 2
        assert k1 == cross - defect + k2
        assert defect / 2 <= cross - k1 <= defect
        strict_lower += defect / 2 < cross - k1
        strict_upper += cross - k1 < defect
        if a == b or x == y:
            assert k1 == k2 == 0
            repetition_cases += 1
        theta = w[a] * w[b] * w[x] * w[y] / (variance * variance)
        nu1 += theta * k1
        nu2 += theta * k2
        wick += theta * cross
        missing += theta * (cross - k1)

    loss = Q(0)
    tested_records = set()
    records = 0
    depth_mass = {r: Q(0) for r in (0, 1, 2)}
    for a, b in product(range(n), repeat=2):
        ab = (1 << a) ^ (1 << b)
        for eta1, v1 in parity[ab]:
            for eta2, v2 in parity[0]:
                probability = w[a] * w[b] * v1 * v2 / (variance * z0 * z0)
                killed, steps, available = walk(ab, eta1, eta2)
                assert not killed
                records += 1
                queried = full ^ available
                key = (a, b, queried, eta1 & queried, eta2 & queried)
                tested_records.add(key)
                variance_h = covariance(available, w, w)
                ell = (variance - variance_h) / variance
                loss += probability * ell
                exposed = {a, b}
                for i, edge in enumerate(edges):
                    if (queried >> i) & 1:
                        exposed.update(edge)
                active = {v for v in exposed if any((available >> i) & 1 for i in adjacent[v])}
                for r in depth_mass:
                    selected = set()
                    trial = [Q(0)] * n
                    retained_nonisolated = Q(0)
                    for c in component(available):
                        if len(c) == 1:
                            # Every original fixture has no pre-existing isolated vertex.
                            assert c[0] in exposed
                            selected.update(c)
                            continue
                        anchors = active.intersection(c)
                        distance = {v: 0 for v in anchors}
                        queue = list(sorted(anchors))
                        for u in queue:
                            for i in adjacent[u]:
                                if (available >> i) & 1:
                                    aa, bb = edges[i]
                                    v = aa ^ bb ^ u
                                    if v not in distance:
                                        distance[v] = distance[u] + 1
                                        queue.append(v)
                        if any(distance.get(v, r + 1) > r for v in c):
                            continue
                        selected.update(c)
                        wc = tuple(w[v] if v in c else Q(0) for v in range(n))
                        retained_nonisolated += covariance(available, wc, wc)
                        for x in c:
                            # Select an anchor using actual graph distance, not covariance.
                            frontier, seen = {x}, {x}
                            candidates = frontier.intersection(anchors)
                            for _ in range(r):
                                if candidates:
                                    break
                                frontier = {aa ^ bb ^ u for u in frontier for i in adjacent[u]
                                            for aa, bb in [edges[i]] if (available >> i) & 1} - seen
                                seen.update(frontier)
                                candidates = frontier.intersection(anchors)
                            assert candidates
                            z = min(candidates)
                            trial[z] += w[x] * corr(available, x, z)
                    tv = covariance(available, trial, trial)
                    tc = covariance(available, w, trial)
                    assert tv <= retained_nonisolated
                    assert tc >= t ** (2 * r) * retained_nonisolated
                    if tv:
                        assert tc * tc / tv >= t ** (4 * r) * retained_nonisolated
                    original_mass = sum(w[x] * sum(w[y] * corr(full, x, y) for y in range(n))
                                        for x in selected) / variance
                    retained_mass = sum(w[x] * w[y] * corr(available, x, y)
                                        for x in selected for y in selected) / variance
                    assert original_mass <= ell + retained_mass
                    depth_mass[r] += probability * original_mass
    assert wick == 2
    assert nu2 == loss
    assert nu1 == 2 - 2 * delta + loss
    assert missing == 2 * delta - loss and delta <= missing <= 2 * delta
    assert all(t ** (2 + 4 * r) * mass <= delta for r, mass in depth_mass.items())
    return dict(name=name,vertices=vertices,edges=edges,t=str(t),weights=list(map(str,w)),
                four_mark_tuples=n**4,repeated_ab_or_xy_tuples=repetition_cases,
                strict_defect_half_lower_cases=strict_lower,strict_defect_upper_cases=strict_upper,
                original_parity_trajectories=records,distinct_stopped_records=len(tested_records),
                full_array_query_experiments=walk.cache_info().currsize,
                variance=str(variance),delta=str(delta),first_extinction_mass=str(nu1),
                second_extinction_mass=str(nu2),cross_wick_mass=str(wick),
                exact_missing_mass=str(missing),query_variance_loss=str(loss),
                original_component_mass_by_depth={str(r):str(v) for r,v in depth_mass.items()},
                checked=['direct full-parity killed measures against independent rational spin moments',
                         'coefficientwise half-defect sandwich and every repeated mark case',
                         'exact marked missing mass and original query variance loss',
                         'actual-H nonnegative component trial and original cut-mass inequality',
                         'finite entire-component mass bound at retained depths zero, one, two'],passed=True)


def main():
    fixture = [
        exact_fixture('cubic_square_with_leaf',[(0,0,0),(1,0,0),(1,1,0),(0,1,0),(2,1,0)],
                      [(0,1),(0,3),(1,2),(2,3),(2,4)],Q(3,5),[1,2,1,3,2]),
        exact_fixture('cubic_two_by_three_ladder',[(0,0,0),(1,0,0),(2,0,0),(0,1,0),(1,1,0),(2,1,0)],
                      [(0,1),(0,3),(1,2),(1,4),(2,5),(3,4),(4,5)],Q(2,5),[1,2,3,2,1,2]),
    ]
    report=dict(passed=True,arithmetic='fractions.Fraction; direct rational spin oracle',
                scope='Two finite connected cubic induced graphs. No old checker import or run; '
                      'no integer-padding enumeration, infinite critical simulation, finite-box '
                      'test of infinite-island topology, or asymptotic proof is claimed.',
                fixture=fixture,
                totals={k:sum(f[k] for f in fixture) for k in ['four_mark_tuples','repeated_ab_or_xy_tuples',
                    'original_parity_trajectories','distinct_stopped_records','full_array_query_experiments']})
    target=Path(__file__).with_name('p23-marked-island-exact.json')
    target.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(dict(result=str(target),passed=True,totals=report['totals']),ensure_ascii=False))


if __name__ == '__main__':
    main()
