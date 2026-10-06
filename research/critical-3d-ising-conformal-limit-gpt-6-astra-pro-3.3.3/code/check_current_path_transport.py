"""Exact finite-graph audit of the deterministic current-path transport identities.

No current-count truncation is used.  On each edge exp(J) is rational, so the
three support/parity weights 1, cosh(J)-1, sinh(J) and factorial-tilted weights
are rational.  Enumeration sums every integer current through these weights.
"""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
import json


VERTICES = tuple(range(6))
EDGES = ((0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0), (5, 1))
EXP_J = (Q(3, 2), Q(4, 3), Q(5, 4), Q(6, 5), Q(7, 5), Q(8, 5), Q(9, 7))
COSH = tuple((q + 1 / q) / 2 for q in EXP_J)
SINH = tuple((q - 1 / q) / 2 for q in EXP_J)
EDGE_INDEX = {frozenset(e): i for i, e in enumerate(EDGES)}


def mul(items):
    out = Q(1)
    for item in items:
        out *= item
    return out


def sources(status):
    parity = set()
    for code, (u, v) in zip(status, EDGES):
        if code == 2:  # An odd positive current count.
            parity.symmetric_difference_update((u, v))
    return frozenset(parity)


def weight(status, multiplicity=None):
    multiplicity = multiplicity or {}
    weights = []
    for i, code in enumerate(status):
        k = multiplicity.get(i, 0)
        if k:
            if code == 0:
                return Q(0)
            parity = int(code == 2)
            weights.append(COSH[i] if parity == (k % 2) else SINH[i])
        else:
            weights.append((Q(1), COSH[i] - 1, SINH[i])[code])
    return mul(weights)


STATES = defaultdict(list)
for status in product(range(3), repeat=len(EDGES)):
    STATES[sources(status)].append((status, weight(status)))
PARTITION = {a: sum(w for _, w in states) for a, states in STATES.items()}


def cluster(status1, status2, anchor, extra_edges=()):
    adjacency = {v: set() for v in VERTICES}
    for c1, c2, (u, v) in zip(status1, status2, EDGES):
        if c1 or c2:
            adjacency[u].add(v)
            adjacency[v].add(u)
    for u, v in extra_edges:
        adjacency[u].add(v)
        adjacency[v].add(u)
    seen = {anchor}
    todo = [anchor]
    while todo:
        u = todo.pop()
        for v in adjacency[u] - seen:
            seen.add(v)
            todo.append(v)
    return frozenset(seen)


def spin_correlation(a, keep=None):
    keep = frozenset(VERTICES if keep is None else keep)
    a = frozenset(a)
    assert a <= keep
    denominator = numerator = Q(0)
    for values in product((-1, 1), repeat=len(keep)):
        spin = dict(zip(sorted(keep), values))
        w = mul(q ** (spin[u] * spin[v]) for q, (u, v) in zip(EXP_J, EDGES) if u in keep and v in keep)
        denominator += w
        numerator += w * mul(spin[v] for v in a)
    return numerator / denominator


def probability(a, b, predicate):
    numerator = Q(0)
    for n, wn in STATES[frozenset(a)]:
        for m, wm in STATES[frozenset(b)]:
            if predicate(n, m):
                numerator += wn * wm
    return numerator / (PARTITION[frozenset(a)] * PARTITION[frozenset(b)])


def cluster_law(a, b, anchor):
    law = defaultdict(Q)
    for n, wn in STATES[frozenset(a)]:
        for m, wm in STATES[frozenset(b)]:
            law[cluster(n, m, anchor)] += wn * wm
    z = PARTITION[frozenset(a)] * PARTITION[frozenset(b)]
    return {s: w / z for s, w in law.items()}


def check_path(path, original=(0, 2), opposite=(3, 4)):
    u, v = path[0], path[-1]
    assert u in original
    partner = next(x for x in original if x != u)
    moved = frozenset(original).symmetric_difference((u, v)) if u != v else frozenset(original)
    added = tuple(zip(path, path[1:]))
    multiplicity = defaultdict(int)
    for edge in added:
        multiplicity[EDGE_INDEX[frozenset(edge)]] += 1
    r, s, t = partner, opposite[0], opposite[1]
    connected = lambda n, m: s in cluster(n, m, r)
    p = probability(original, opposite, connected)
    p_moved = probability(moved, opposite, connected)
    ratio = PARTITION[moved] / PARTITION[frozenset(original)]
    tilt_mass = sum(weight(n, multiplicity) for n, _ in STATES[frozenset(original)]) / PARTITION[frozenset(original)]
    assert tilt_mass == ratio
    weighted_connection = Q(0)
    for n, _ in STATES[frozenset(original)]:
        wn = weight(n, multiplicity)
        if not wn:
            continue
        for m, wm in STATES[frozenset(opposite)]:
            if connected(n, m):
                weighted_connection += wn * wm
    weighted_connection /= PARTITION[frozenset(original)] * PARTITION[frozenset(opposite)] * ratio
    gain = probability(moved, opposite, lambda n, m: not connected(n, m) and s in cluster(n, m, r, added))
    assert weighted_connection == p_moved + gain
    covariance = weighted_connection - p
    assert p_moved - p == covariance - gain
    union_bound = sum(spin_correlation((z, s)) * spin_correlation((z, t)) / spin_correlation((s, t)) for z in set(path) if z not in moved)
    assert gain <= union_bound
    if u == v:
        assert covariance == gain
    return {"path": path, "exact_identity": True, "gain": str(gain), "gain_decimal": float(gain)}


def check_path_mixture():
    original, moved = frozenset((0, 2)), frozenset((5, 2))
    u, v, r = 0, 5, 2
    zero_status = (0,) * len(EDGES)
    q = spin_correlation((u, v)) * spin_correlation((v, r)) / spin_correlation((u, r))
    double_probability = probability(original, (), lambda n, m: v in cluster(n, m, u))
    assert double_probability == q
    mixtures = ((Q(1, 3), (0, 5)), (Q(2, 3), (0, 1, 5)))
    multiplicities = []
    for coefficient, path in mixtures:
        k = defaultdict(int)
        for edge in zip(path, path[1:]):
            k[EDGE_INDEX[frozenset(edge)]] += 1
        multiplicities.append((coefficient, k))
    ratio = PARTITION[moved] / PARTITION[original]
    h = tilted_mass = coarse_tv_twice = conditional_second_moment = Q(0)
    for n, wn in STATES[original]:
        mu = wn / PARTITION[original]
        nu = sum(coefficient * weight(n, k) for coefficient, k in multiplicities) / (ratio * PARTITION[original])
        in_h = v in cluster(n, zero_status, u)
        if in_h:
            h += mu
        else:
            assert nu == 0
        tilted_mass += nu
        coarse_tv_twice += abs(nu - mu)
        conditional_second_moment += nu * nu / mu
    assert tilted_mass == 1
    assert 0 < h <= q < 1
    assert coarse_tv_twice / 2 >= 1 - h >= 1 - q
    assert conditional_second_moment >= 1 / h >= 1 / q
    opposite, anchor = frozenset((3, 4)), 3
    reference_clusters = cluster_law((), opposite, anchor)
    for a in (original, moved):
        value = Q(0)
        for component, mass in reference_clusters.items():
            ratio_on_component = spin_correlation(a, set(VERTICES) - component) / spin_correlation(a) if component.isdisjoint(a) else Q(0)
            assert 0 <= ratio_on_component <= 1
            value += mass * ratio_on_component
        p_a = probability(a, opposite, lambda n, m: anchor in cluster(n, m, r))
        assert value == 1 - p_a
    return {"exact_mixture_checks": True, "bounded_deleted_domain_identity_checked": True, "first_current_hit_probability": str(h), "double_current_switching_ratio": str(q), "coarse_total_variation": str(coarse_tv_twice / 2), "first_current_hit_decimal": float(h), "double_current_ratio_decimal": float(q)}


def main():
    for a in ((), (0, 2), (1, 2), (3, 4)):
        assert PARTITION[frozenset(a)] / PARTITION[frozenset()] == spin_correlation(a)
    a, b, anchor = frozenset((1, 2)), frozenset((3, 4)), 3
    source_law = cluster_law(a, b, anchor)
    vacuum_law = cluster_law((), b, anchor)
    checked_clusters = 0
    for s, p in source_law.items():
        if s.isdisjoint(a):
            ratio = spin_correlation(a, set(VERTICES) - s) / spin_correlation(a)
            assert p == vacuum_law.get(s, Q(0)) * ratio
            assert p <= vacuum_law.get(s, Q(0))
            checked_clusters += 1
    for z in set(VERTICES) - b:
        lhs = probability((), b, lambda n, m: z in cluster(n, m, anchor))
        rhs = spin_correlation((z, 3)) * spin_correlation((z, 4)) / spin_correlation((3, 4))
        assert lhs == rhs
    results = [check_path((0, 1)), check_path((0, 5, 1)), check_path((0, 5, 0, 1)), check_path((0, 5, 1, 0))]
    assert checked_clusters > 0
    assert any(result["gain_decimal"] > 0 for result in results)
    mixture_result = check_path_mixture()
    print(json.dumps({"all_checks_exact": True, "graph_vertices": len(VERTICES), "graph_edges": len(EDGES), "cluster_identities_checked": checked_clusters, "path_results": results, "mixture_result": mixture_result}, indent=2))


if __name__ == "__main__":
    main()
