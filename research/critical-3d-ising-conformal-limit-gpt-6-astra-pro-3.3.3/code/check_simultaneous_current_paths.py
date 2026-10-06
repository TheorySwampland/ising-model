"""Exact simultaneous-current-path audit on a nearest-neighbor eight-cycle.

All positive integer current counts are summed through support/parity weights.
There is no current cutoff and no floating-point assertion. The Ising spin
enumeration supplies an independent partition-function/correlation check.
"""

from collections import defaultdict
from fractions import Fraction
from itertools import product
import json

Q = Fraction
VERTICES = tuple(range(8))
# Perimeter of a 3x1 rectangle in Z^2, embedded in Z^3; absent chords have coupling zero.
EDGES = tuple((i, (i + 1) % 8) for i in range(8))
EXP_J = tuple(Q(p, q) for p, q in ((3, 2), (4, 3), (5, 4), (6, 5), (7, 5), (8, 5), (9, 7), (10, 7)))
CS = tuple((r + 1 / r) / 2 for r in EXP_J)
SN = tuple((r - 1 / r) / 2 for r in EXP_J)
EDGE_INDEX = {frozenset(e): i for i, e in enumerate(EDGES)}


def mul(xs):
    ans = Q(1)
    for x in xs:
        ans *= x
    return ans


def bitset(vertices):
    return sum(1 << v for v in set(vertices))


def boundary(status):
    ans = 0
    for c, (u, v) in zip(status, EDGES):
        if c == 2:
            ans ^= (1 << u) | (1 << v)
    return ans


def support(status):
    return sum((1 << i) for i, c in enumerate(status) if c)


ALL = [(s, boundary(s), support(s)) for s in product(range(3), repeat=len(EDGES))]


def table(sources, counts=None):
    """Unnormalized support law, optionally weighted by product (n)_k/J^k."""
    counts = counts or {}
    ans = defaultdict(Q)
    source_mask = bitset(sources)
    for status, source, mask in ALL:
        if source != source_mask:
            continue
        weight = Q(1)
        for i, c in enumerate(status):
            k = counts.get(i, 0)
            if k:
                if c == 0:
                    weight = Q(0)
                    break
                weight *= CS[i] if int(c == 2) == k % 2 else SN[i]
            else:
                weight *= (Q(1), CS[i] - 1, SN[i])[c]
        ans[mask] += weight
    return {s: w for s, w in ans.items() if w}


def component(mask, root):
    seen, todo = {root}, [root]
    while todo:
        x = todo.pop()
        for i, (u, v) in enumerate(EDGES):
            if not mask & (1 << i):
                continue
            y = v if x == u else u if x == v else None
            if y is not None and y not in seen:
                seen.add(y)
                todo.append(y)
    return frozenset(seen)


COMP = {(m, v): component(m, v) for m in range(1 << len(EDGES)) for v in VERTICES}


def spin_corr(vertices):
    """Spin product: repeated labels cancel by parity."""
    odd = set()
    for v in vertices:
        odd.symmetric_difference_update((v,))
    den, num = Q(0), Q(0)
    for signs in product((-1, 1), repeat=len(VERTICES)):
        w = mul(r ** (signs[u] * signs[v]) for r, (u, v) in zip(EXP_J, EDGES))
        den += w
        num += w * mul(signs[v] for v in odd)
    return num / den


CORR = {(u, v): spin_corr((u, v)) for u in VERTICES for v in VERTICES}


def expectation(tab1, tab2, fn):
    return sum(w1 * w2 * fn(m1 | m2) for m1, w1 in tab1.items() for m2, w2 in tab2.items()) / (sum(tab1.values()) * sum(tab2.values()))


def walk_data(paths):
    counts = defaultdict(int)
    vertices = set()
    for path in paths:
        vertices.update(path)
        for edge in zip(path, path[1:]):
            counts[EDGE_INDEX[frozenset(edge)]] += 1
    mask = sum(1 << i for i in counts)
    return counts, vertices, mask


def run_case(paths1, paths2):
    a0, b0 = tuple(p[0] for p in paths1), tuple(p[0] for p in paths2)
    a1, b1 = tuple(p[-1] for p in paths1), tuple(p[-1] for p in paths2)
    assert len(set(a0 + b0)) == len(set(a1 + b1)) == 4
    k1, g1, mask1 = walk_data(paths1)
    k2, g2, mask2 = walk_data(paths2)
    original1, original2 = table(a0), table(b0)
    final1, final2 = table(a1), table(b1)
    tilted1, tilted2 = table(a0, k1), table(b0, k2)
    # Exact factorial normalization, independent for both currents.
    assert sum(tilted1.values()) == sum(final1.values())
    assert sum(tilted2.values()) == sum(final2.values())
    e0 = lambda m: b0[0] in COMP[m, a0[0]]
    e1 = lambda m: b1[0] in COMP[m, a1[0]]
    added = mask1 | mask2
    gain_event = lambda m: not e1(m) and e1(m | added)
    p0 = expectation(original1, original2, e0)
    p1 = expectation(final1, final2, e1)
    tilted_connection = expectation(tilted1, tilted2, e0)
    gain = expectation(final1, final2, gain_event)
    assert tilted_connection == p1 + gain
    covariance = tilted_connection - p0
    assert p1 - p0 == covariance - gain
    first = sum(CORR[u, b1[0]] * CORR[u, b1[1]] / CORR[b1[0], b1[1]] for u in g1)
    second = sum(CORR[v, a1[0]] * CORR[v, a1[1]] / CORR[a1[0], a1[1]] for v in g2)
    third = sum(CORR[u, v] ** 2 for u in g1 for v in g2)
    assert gain <= first + second + third
    all_sources = set(a1 + b1)

    def pure_sourceless_gain(m):
        if not gain_event(m):
            return False
        c1, c2 = COMP[m, a1[0]], COMP[m, b1[0]]
        first_hit, second_hit = bool(g1 & c2), bool(g2 & c1)
        free_hit = any(
            not (COMP[m, u] & all_sources) and bool(COMP[m, u] & g2)
            for u in g1
        )
        # Check the topological cover on each support configuration, not just averages.
        assert first_hit or second_hit or free_hit
        return free_hit and not first_hit and not second_hit

    pure_gain = expectation(final1, final2, pure_sourceless_gain)
    assert pure_gain <= third
    return {
        "paths1": paths1, "paths2": paths2,
        "transport_identity": True,
        "three_term_bound": True,
        "gain": str(gain), "gain_decimal": float(gain),
        "pure_sourceless_gain": str(pure_gain),
        "pure_sourceless_gain_decimal": float(pure_gain),
        "covariance": str(covariance),
    }


def main():
    z0 = sum(table(()).values())
    for a in ((), (0, 2), (1, 2), (3, 4), (3, 5), (0, 2, 3, 5)):
        assert sum(table(a).values()) / z0 == spin_corr(a)
    assert all(CORR[u, u] == 1 for u in VERTICES)
    cases = [
        run_case(((1, 0), (7,)), ((2, 3), (4,))),
        run_case(((1, 0, 1, 0), (7,)), ((2, 3), (4,))),
        run_case(((1, 2, 3, 4, 5, 6, 7, 0), (7,)), ((2, 3), (4,))),
    ]
    assert cases[0]["pure_sourceless_gain_decimal"] > 0
    result = {
        "all_checks_exact": True,
        "graph": "nearest-neighbor eight-cycle (3x1 rectangle perimeter)",
        "vertices": len(VERTICES), "edges": len(EDGES),
        "support_categories_per_edge": 3,
        "integer_current_truncation": False,
        "independent_spin_partition_checks": True,
        "cases": cases,
        "scope": "Finite identities and comparison only; no critical scaling estimate is numerically certified.",
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
