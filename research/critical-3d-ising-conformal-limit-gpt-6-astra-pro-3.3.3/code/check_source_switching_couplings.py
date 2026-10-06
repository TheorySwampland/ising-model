"""Exact checks of source switching, labelled fibers and remote-source records.

Infinite edge counts are summed through rational support/parity weights.  The
separate fixed-total labelled fibers are exact conditional experiments, not a
truncation of the current law.  Run with uv run and --output for saved results.
"""

from collections import defaultdict, deque
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, product
from pathlib import Path
import argparse
import json

from check_current_path_transport import (
    COSH, EDGES, PARTITION, SINH, STATES, VERTICES, cluster, mul,
    probability, spin_correlation,
)

EMPTY = frozenset()
A, AP, D = frozenset((0, 2)), frozenset((5, 2)), frozenset((0, 5))
T = tuple(s / c for s, c in zip(SINH, COSH))


def boundary(bits, edges=EDGES):
    out = set()
    for value, edge in zip(bits, edges):
        if value % 2:
            out.symmetric_difference_update(edge)
    return frozenset(out)


def component(active, anchor, edges=EDGES, vertices=VERTICES):
    adjacency = {v: set() for v in vertices}
    for on, (u, v) in zip(active, edges):
        if on:
            adjacency[u].add(v)
            adjacency[v].add(u)
    seen, todo = {anchor}, [anchor]
    while todo:
        for v in adjacency[todo.pop()] - seen:
            seen.add(v)
            todo.append(v)
    return frozenset(seen)


PARITY = defaultdict(list)
for eta in product((0, 1), repeat=len(EDGES)):
    PARITY[boundary(eta)].append((eta, mul(t ** bit for t, bit in zip(T, eta))))
ZP = {a: sum(w for _, w in states) for a, states in PARITY.items()}


@lru_cache(None)
def g(a):
    return spin_correlation(a)


def law_tv(first, second):
    return sum(abs(first.get(x, Q(0)) - second.get(x, Q(0)))
               for x in first.keys() | second.keys()) / 2


def restriction(source, indices, parity=False):
    result = defaultdict(Q)
    states, normalizer = (PARITY, ZP) if parity else (STATES, PARTITION)
    for n, w in states[source]:
        result[tuple(n[i] for i in indices)] += w / normalizer[source]
    return dict(result)


def total_status(n, m):
    return tuple(2 if (a == 2) != (b == 2) else int(bool(a or b))
                 for a, b in zip(n, m))


def total_law(a, b):
    out = defaultdict(Q)
    normalizer = PARTITION[a] * PARTITION[b]
    for n, wn in STATES[a]:
        for m, wm in STATES[b]:
            out[total_status(n, m)] += wn * wm / normalizer
    return dict(out)


def parity_total_law(a, b):
    out = defaultdict(Q)
    for n, wn in PARITY[a]:
        for m, wm in PARITY[b]:
            out[tuple(x ^ y for x, y in zip(n, m))] += wn * wm / (ZP[a] * ZP[b])
    return dict(out)


def hard_spin_correlation(tau, source):
    numerator = denominator = Q(0)
    for sigma in product((-1, 1), repeat=len(VERTICES)):
        if any(on and sigma[u] != sigma[v] for on, (u, v) in zip(tau, EDGES)):
            continue
        w = mul(1 + t * t * sigma[u] * sigma[v]
                for on, t, (u, v) in zip(tau, T, EDGES) if not on)
        denominator += w
        numerator += w * mul(sigma[v] for v in source)
    return numerator / denominator


def check_source_densities():
    for source in PARITY:
        assert ZP[source] / ZP[EMPTY] == g(source)
    ref, target = total_law(EMPTY, D), total_law(A, AP)
    q = g(A) * g(AP) / g(D)
    hit_mass = Q(0)
    for n in ref.keys() | target.keys():
        feasible = 2 in component(n, 0)
        assert target.get(n, Q(0)) == ref.get(n, Q(0)) * feasible / q
        if feasible:
            hit_mass += ref.get(n, Q(0))
    assert hit_mass == q
    pref, ptarget = parity_total_law(EMPTY, D), parity_total_law(A, AP)
    hs = []
    for tau, mass in pref.items():
        h0 = sum(mul(t ** (2 * x) for on, t, x in zip(tau, T, eta) if not on)
                 for eta, _ in PARITY[EMPTY])
        ha = sum(mul(t ** (2 * x) for on, t, x in zip(tau, T, eta) if not on)
                 for eta, _ in PARITY[A])
        h = ha / h0
        assert h == hard_spin_correlation(tau, A)
        assert ptarget.get(tau, Q(0)) == mass * h / q
        assert ptarget.get(tau, Q(0)) == mul(t for on, t in zip(tau, T) if on) * ha / (ZP[A] * ZP[AP])
        conditional_hit = sum(p for n, p in ref.items()
                              if tuple(int(x == 2) for x in n) == tau and 2 in component(n, 0)) / mass
        assert conditional_hit == h
        hs.append(h)
    assert min(hs) < max(hs)
    return {
        "total_support_parity_states": len(ref), "parity_states": len(pref),
        "conditioning_probability": str(q), "conditional_density_nonconstant": True,
        "hard_spin_ratio_range": [str(min(hs)), str(max(hs))],
        "total_law_and_parity_projection_exact": True,
    }


def check_exterior_criteria():
    out = []
    for window in ((0, 5), (0, 1, 5), (0, 1, 4, 5)):
        inside = tuple(u in window and v in window for u, v in EDGES)
        outside = tuple(i for i, on in enumerate(inside) if not on)
        tv = law_tv(restriction(A, outside), restriction(AP, outside))
        assert tv == law_tv(restriction(A, outside, True), restriction(AP, outside, True))
        support_bad = probability(A, AP, lambda n, m:
            5 not in component(tuple(on and (a or b) for on, a, b in zip(inside, n, m)), 0))
        parity_bad = sum(wn * wm for n, wn in PARITY[A] for m, wm in PARITY[AP]
                         if 5 not in component(tuple(on and (a ^ b) for on, a, b in zip(inside, n, m)), 0)) / (ZP[A] * ZP[AP])
        assert tv <= support_bad <= parity_bad
        out.append({"window": window, "exterior_tv": str(tv),
                    "positive_support_failure": str(support_bad), "parity_failure": str(parity_bad)})
    return out


def selected_path(total, window):
    def search(restricted):
        todo, visited = deque([(0, ())]), {0}
        while todo:
            u, path = todo.popleft()
            if u == 5:
                return path
            for i, (x, y) in enumerate(EDGES):
                if not total[i] or u not in (x, y):
                    continue
                v = y if u == x else x
                if restricted and not (u in window and v in window):
                    continue
                if v not in visited:
                    visited.add(v)
                    todo.append((v, path + (i,)))
        return None
    result = search(True)
    return result if result is not None else search(False)


def labelled_fiber(total, source):
    labels = tuple(i for i, n in enumerate(total) for _ in range(n))
    fiber = {}
    for colors in product((0, 1), repeat=len(labels)):
        red = tuple(sum(color for edge, color in zip(labels, colors) if edge == i)
                    for i in range(len(EDGES)))
        if boundary(red) == source:
            fiber[colors] = red
    return labels, fiber


def check_fibers_and_pivotal():
    examples = ((1, 2, 0, 0, 0, 0, 1), (1, 1, 1, 1, 1, 2, 0), (1, 1, 1, 1, 1, 2, 2))
    results = []
    signed = None
    for total in examples:
        assert boundary(total) == D
        path = selected_path(total, {0, 5})
        assert path is not None
        labels, first = labelled_fiber(total, A)
        _, second = labelled_fiber(total, AP)
        label_indices = tuple(labels.index(e) for e in path)
        images = set()
        for colors, red in first.items():
            updated = tuple(bit ^ int(i in label_indices) for i, bit in enumerate(colors))
            assert updated in second
            assert tuple(bit ^ int(i in label_indices) for i, bit in enumerate(updated)) == colors
            images.add(updated)
            for e, (a, b) in enumerate(zip(red, second[updated])):
                assert abs(a - b) == int(e in path)
        assert images == second.keys()
        seen, count = set(), 0
        for v in VERTICES:
            if v not in seen:
                seen.update(component(total, v))
                count += 1
        assert len(first) == len(second) == 2 ** (sum(total) - len(VERTICES) + count)
        parity_internal_connection = 5 in component(tuple(n % 2 if i == 5 else 0 for i, n in enumerate(total)), 0)
        positive_internal_connection = total[5] > 0
        results.append({"total_counts": total, "labelled_fiber_size": len(first), "path_edges": path,
                        "positive_internal_connection": positive_internal_connection,
                        "parity_internal_connection": parity_internal_connection})
        if total == examples[1]:
            assert path == (5,) and positive_internal_connection and not parity_internal_connection
            third = (0, 0, 0, 1, 2, 0, 0)
            assert boundary(third) == frozenset((3, 4))
            raw_difference = coefficient_sum = Q(0)
            for colors, red in first.items():
                updated = tuple(bit ^ int(i in label_indices) for i, bit in enumerate(colors))
                new = second[updated]
                before = int(3 in component(tuple(a + b for a, b in zip(red, third)), 2))
                after = int(3 in component(tuple(a + b for a, b in zip(new, third)), 2))
                raw_difference += after - before
                removed = tuple(0 if i == 5 else red[i] + third[i] for i in range(len(EDGES)))
                absent = int(3 in component(removed, 2))
                present = int(3 in component(tuple(x + int(i == 5) for i, x in enumerate(removed)), 2))
                pivotal = present - absent
                coefficient = Q(int(red[5] == 0)) - Q(int(red[5] == 1), total[5])
                coefficient_sum += coefficient * pivotal
            raw_difference /= len(first)
            coefficient_sum /= len(first)
            assert raw_difference == coefficient_sum == Q(1, 4)
            signed = {"third_current_counts": third, "signed_response": str(raw_difference),
                      "signed_pivotal_average": str(coefficient_sum), "nonzero_witness": True}
    # Edge balance is independent of the graph and covers zero-donor boundaries.
    for total in range(1, 12):
        for a in range(1, total + 1):
            b = total - a
            from math import factorial
            assert Q(a, factorial(a) * factorial(b) * total) == Q(b + 1, factorial(a - 1) * factorial(b + 1) * total)
    return results, signed


def check_cycle_cancellation():
    vertices = tuple(range(7))
    edges = ((0, 1), (1, 2), (1, 3), (3, 4), (4, 5), (5, 6), (6, 3))
    by_source = defaultdict(list)
    for eta in product((0, 1), repeat=len(edges)):
        by_source[boundary(eta, edges)].append((eta, Q(1, 3) ** sum(eta)))
    first, second = frozenset((0, 2)), frozenset((1, 2))
    z = {a: sum(w for _, w in states) for a, states in by_source.items()}
    marginal = []
    for a in (first, second):
        law = defaultdict(Q)
        for eta, w in by_source[a]:
            law[eta[1:]] += w / z[a]
        marginal.append(dict(law))
    assert law_tv(*marginal) == 0
    cycle_disagreement = Q(0)
    for eta, w in by_source[first]:
        for xi, v in by_source[second]:
            tau = tuple(a ^ b for a, b in zip(eta, xi))
            assert tau[0] == 1 and tau[1] == tau[2] == 0
            if any(tau[3:]):
                cycle_disagreement += w * v / (z[first] * z[second])
            assert boundary((eta[0] ^ 1,) + eta[1:], edges) == second
    assert cycle_disagreement > 0
    return {"vertices": len(vertices), "exact_exterior_tv": "0",
            "independent_parity_cycle_disagreement": str(cycle_disagreement)}


def check_multiple_sources():
    pairing_count = 0
    for even in PARITY:
        for z in even:
            rhs = sum(g(frozenset((z, t))) * g(even - {z, t}) for t in even - {z})
            assert g(even) <= rhs
            pairing_count += 1
    results = []
    for b in (frozenset((1, 2, 3, 4)), frozenset((2, 3, 4, 5))):
        pairs = tuple(combinations(sorted(b), 2))
        omega = {}
        for s, t in pairs:
            value = g(frozenset((s, t))) * g(b - {s, t}) / g(b)
            assert value == probability(EMPTY, b, lambda n, m: t in cluster(n, m, s))
            assert 0 <= value <= 1
            omega[s, t] = value
        for z in set(VERTICES) - b:
            hits = {}
            for s in b:
                hits[s] = probability(EMPTY, b, lambda n, m: s in cluster(n, m, z))
                assert hits[s] == g(frozenset((z, s))) * g((b - {s}) | {z}) / g(b)
            hit = probability(EMPTY, b, lambda n, m: bool(cluster(n, m, z) & b))
            half = sum(hits.values()) / 2
            weighted = sum(omega[s, t] * g(frozenset((z, s))) * g(frozenset((z, t))) / g(frozenset((s, t))) for s, t in pairs)
            plain = sum(g(frozenset((z, s))) * g(frozenset((z, t))) / g(frozenset((s, t))) for s, t in pairs)
            assert hit <= half <= weighted <= plain
            results.append({"sources": sorted(b), "root": z, "actual_hit": str(hit),
                            "half_source_sum": str(half), "weighted_pair_bound": str(weighted),
                            "unweighted_pair_bound": str(plain)})
    return {"recursive_pairing_checks": pairing_count, "weighted_bounds": results}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    densities = check_source_densities()
    criteria = check_exterior_criteria()
    fibers, pivotal = check_fibers_and_pivotal()
    result = {
        "all_checks_exact": True, "integer_current_law_truncated": False,
        "graph_vertices": len(VERTICES), "graph_edges": len(EDGES),
        "conditional_source_densities": densities, "exterior_criteria": criteria,
        "labelled_conditional_fibers": fibers, "signed_pivotal_witness": pivotal,
        "vacuum_cycle_cancellation": check_cycle_cancellation(),
        "multiple_source_bounds": check_multiple_sources(),
    }
    encoded = json.dumps(result, indent=2) + "\n"
    if args.output:
        args.output.write_text(encoded)
    print(encoded, end="")


if __name__ == "__main__":
    main()
