#!/usr/bin/env python3
"""Exact finite checks for WC folding, path switching, port counts and walk lift.

This is supplementary verification. It does not check a thermodynamic theorem.
The script is intended for one recorded execution and writes its own JSON record.
"""
from collections import Counter, defaultdict
from datetime import datetime, timezone
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, product
from math import factorial
from pathlib import Path
import json
import sys

COUNTS = Counter()


def check(condition, name):
    if not condition:
        raise AssertionError(name)
    COUNTS[name] += 1


def odd_df(k):
    ans = 1
    while k > 0:
        ans *= k
        k -= 2
    return ans


def falling(n, k):
    ans = 1
    for j in range(k):
        ans *= n - j
    return ans


def rising(a, k):
    ans = F(1)
    for j in range(k):
        ans *= a + j
    return ans


def inv(a):
    n = len(a)
    x = [[F(a[i][j]) for j in range(n)]
         + [F(i == j) for j in range(n)] for i in range(n)]
    for j in range(n):
        k = next(k for k in range(j, n) if x[k][j])
        x[j], x[k] = x[k], x[j]
        pivot = x[j][j]
        x[j] = [v / pivot for v in x[j]]
        for i in range(n):
            if i != j and x[i][j]:
                c = x[i][j]
                x[i] = [u - c * v for u, v in zip(x[i], x[j])]
    return [r[n:] for r in x]


def mm(a, b):
    return [[sum((a[i][k] * b[k][j] for k in range(len(b))), F(0))
             for j in range(len(b[0]))] for i in range(len(a))]


@lru_cache(None)
def matchings(labels, monomers):
    """Every labeled matching with exactly the specified number of monomers."""
    if monomers < 0 or monomers > len(labels) or (len(labels) - monomers) % 2:
        return ()
    if not labels:
        return (((), ()),) if monomers == 0 else ()
    first, rest = labels[0], labels[1:]
    out = []
    if monomers:
        for pairs, unpaired in matchings(rest, monomers - 1):
            out.append((pairs, (first,) + unpaired))
    for j, second in enumerate(rest):
        rem = rest[:j] + rest[j + 1:]
        for pairs, unpaired in matchings(rem, monomers):
            out.append((((first, second),) + pairs, unpaired))
    return tuple(out)


def components(vertices, edges):
    adj = {x: [] for x in vertices}
    for x, y in edges:
        adj[x].append(y)
        adj[y].append(x)
    comps = []
    unseen = set(vertices)
    while unseen:
        start = min(unseen)
        todo, comp = [start], set()
        unseen.remove(start)
        while todo:
            x = todo.pop()
            comp.add(x)
            for y in adj[x]:
                if y in unseen:
                    unseen.remove(y)
                    todo.append(y)
        comps.append(comp)
    return comps


def path_cross(red, blue, size):
    rp, ru = red
    bp, bu = blue
    rset, bset = set(ru), set(bu)
    terminal_components = []
    for comp in components(range(size), rp + bp):
        nr, nb = len(comp & rset), len(comp & bset)
        if nr + nb:
            terminal_components.append((nr, nb))
    check(len(terminal_components) == 2, "two_terminal_path_components")
    return all(x == (1, 1) for x in terminal_components)


def cov_case(size, t, edges, b):
    q = [F(t) + F(6, 5)] * size
    jmat = [[F(0) for _ in range(size)] for _ in range(size)]
    for x, y in edges:
        jmat[x][y] = jmat[y][x] = F(1, 5)
    a = [[(q[x] if x == y else F(0)) - jmat[x][y]
          for y in range(size)] for x in range(size)]
    c = inv(a)
    v = [sum((c[x][y] * b[y] for y in range(size)), F(0))
         for x in range(size)]
    return q, jmat, c, v


def matching_weight(state, sites, c, v):
    pairs, mono = state
    ans = F(1)
    for i, j in pairs:
        ans *= c[sites[i]][sites[j]]
    for i in mono:
        ans *= v[sites[i]]
    return ans


FOLD_CASES = [
    (1, 2, (), (F(1),)),
    (1, 4, (), (F(1),)),
    (1, 6, (), (F(1),)),
    (2, 2, ((0, 1),), (F(1), F(2))),
    (2, 4, ((0, 1),), (F(1), F(2))),
    (3, 2, ((0, 1), (1, 2)), (F(1), F(0), F(2))),
    (2, 2, (), (F(1), F(2))),
]
for size, t, edges, b in FOLD_CASES:
    q, jmat, c, v = cov_case(size, t, edges, b)
    sites = tuple(x for x in range(size) for _ in range(t))
    labels = tuple(range(len(sites)))
    off_edges = tuple(combinations(range(size), 2))
    eindex = {e: i for i, e in enumerate(off_edges)}
    baseline = F(1)
    for x in range(size):
        baseline *= odd_df(t - 1) * c[x][x] ** (t // 2)
    coeffs = {}
    for u_total in (0, 2, 4):
        states = matchings(labels, u_total)
        grouped = defaultdict(F)
        weighted = []
        for state in states:
            pairs, mono = state
            m = [0] * len(off_edges)
            u = [0] * size
            for i, j in pairs:
                x, y = sites[i], sites[j]
                if x != y:
                    m[eindex[tuple(sorted((x, y)))]] += 1
            for i in mono:
                u[sites[i]] += 1
            w = matching_weight(state, sites, c, v)
            grouped[(tuple(m), tuple(u))] += w
            weighted.append((state, w))
        coeffs[u_total] = sum((w for _, w in weighted), F(0))
        for (m, u), w in grouped.items():
            degrees = [0] * size
            ans = F(1)
            for (x, y), me in zip(off_edges, m):
                degrees[x] += me
                degrees[y] += me
                ans *= c[x][y] ** me / factorial(me)
            for x in range(size):
                r = degrees[x] + u[x]
                check(r % 2 == 0 and r <= t, "fold_parity_and_capacity")
                k = r // 2
                ans *= (2 ** k * falling(t // 2, k)
                        * c[x][x] ** (-k) * v[x] ** u[x] / factorial(u[x]))
            check(w / baseline == ans, "folded_weight_identity")
    if len(sites) <= 6:
        two = [(state, matching_weight(state, sites, c, v))
               for state in matchings(labels, 2)]
        crossed = F(0)
        for red, wr in two:
            for blue, wb in two:
                if path_cross(red, blue, len(sites)):
                    crossed += wr * wb
        check(coeffs[2] ** 2 - 2 * coeffs[0] * coeffs[4] == crossed,
              "alternating_path_gap")
    COUNTS["fold_cases"] += 1


def port_pairing(red_pairs, blue_pairs, ports, size):
    output = []
    pset = set(ports)
    for comp in components(range(size), red_pairs + blue_pairs):
        marked = sorted(comp & pset)
        if marked:
            check(len(marked) == 2, "local_path_has_two_ports")
            output.append(tuple(marked))
    return tuple(sorted(output))


PORT_CASES = []
for t in (2, 4, 6, 8):
    for r, s in product((0, 2, 4), repeat=2):
        if 0 < r + s <= t:
            PORT_CASES.append((t, r, s))
PORT_CASES.append((10, 2, 2))
for t, r, s in PORT_CASES:
    red_ports = tuple(range(r))
    blue_ports = tuple(range(r, r + s))
    red_internal = tuple(x for x in range(t) if x not in red_ports)
    blue_internal = tuple(x for x in range(t) if x not in blue_ports)
    counts = Counter()
    for red, _ in matchings(red_internal, 0):
        for blue, _ in matchings(blue_internal, 0):
            counts[port_pairing(red, blue, red_ports + blue_ports, t)] += 1
    d, ninternal = r + s, t - r - s
    m, ell = d // 2, ninternal // 2
    for pairing, _ in matchings(tuple(range(d)), 0):
        pairing = tuple(sorted(pairing))
        cross = sum((x < r) != (y < r) for x, y in pairing)
        check(cross % 2 == 0, "port_cross_count_even")
        k = ell - cross // 2
        predicted = (F(factorial(ninternal)) * rising(F(m) + F(1, 2), k)
                     / factorial(k)) if k >= 0 else F(0)
        check(counts[pairing] == predicted, "exact_internal_port_count")
    check(sum(counts.values()) == odd_df(t - r - 1) * odd_df(t - s - 1),
          "port_count_total")
    if r == s == 2:
        cross_n = sum(number for pairing, number in counts.items()
                      if all((x < r) != (y < r) for x, y in pairing))
        check(F(cross_n, sum(counts.values())) == F(2 * (t - 4), 3 * (t - 3)),
              "four_port_cross_probability")
    COUNTS["port_cases"] += 1


GLOBAL_PAIRINGS = (((0, 1), (2, 3)),
                   ((0, 2), (1, 3)),
                   ((0, 3), (1, 2)))
for size, edges in (
    (3, ((0, 1), (1, 2), (0, 2))),
    (4, ((0, 1), (0, 2), (0, 3))),
):
    for multiplicities in product(range(3), repeat=len(edges)):
        copies = tuple(e for e, number in zip(edges, multiplicities)
                       for _ in range(number))
        comps = components(range(size), copies)
        component_id = {x: j for j, comp in enumerate(comps) for x in comp}
        total_boundary = 0
        for x, y in copies:
            total_boundary ^= (1 << x) ^ (1 << y)
        color_counts = Counter()
        for bits in range(1 << len(copies)):
            boundary = 0
            for j, (x, y) in enumerate(copies):
                if (bits >> j) & 1:
                    boundary ^= (1 << x) ^ (1 << y)
            color_counts[boundary] += 1
        expected_fiber = 1 << (len(copies) - size + len(comps))
        for marks in product(range(size), repeat=4):
            terminal_boundary = 0
            for x in marks:
                terminal_boundary ^= 1 << x
            if terminal_boundary != total_boundary:
                continue
            red_sets = []
            for chosen in combinations(range(4), 2):
                boundary = 0
                for j in chosen:
                    boundary ^= 1 << marks[j]
                feasible = all(sum(component_id[marks[j]] == ci for j in chosen) % 2 == 0
                               for ci in range(len(comps)))
                check(color_counts[boundary] == (expected_fiber if feasible else 0),
                      "parity_coloring_fiber")
                if feasible:
                    red_sets.append(set(chosen))
            connected = len({component_id[x] for x in marks}) == 1
            check(len(red_sets) == (6 if connected else 2), "admissible_terminal_colors")
            for pairing in GLOBAL_PAIRINGS:
                if not all(component_id[marks[x]] == component_id[marks[y]]
                           for x, y in pairing):
                    continue
                crossed = sum(all((x in red) != (y in red) for x, y in pairing)
                              for red in red_sets)
                check(F(crossed, len(red_sets)) == (F(2, 3) if connected else F(0)),
                      "contracted_two_thirds")
        COUNTS["current_support_cases"] += 1


ORDER = 6


def poly_mul(a, b):
    out = [F(0)] * (ORDER + 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b[:ORDER + 1 - i]):
            out[i + j] += x * y
    return out


def exp_series(log_series):
    out = [F(1)] + [F(0)] * ORDER
    for k in range(1, ORDER + 1):
        out[k] = sum((j * log_series[j] * out[k - j]
                      for j in range(1, k + 1)), F(0)) / k
    return out


LIFT_CASES = (
    (1, 2, ()),
    (2, 2, ((0, 1),)),
    (2, 4, ((0, 1),)),
    (3, 2, ((0, 1), (1, 2))),
    (3, 2, ((0, 1), (1, 2), (0, 2))),
)
for size, t, edges in LIFT_CASES:
    q = [F(t) + F(6 + x, 5) for x in range(size)]
    jmat = [[F(0) for _ in range(size)] for _ in range(size)]
    for x, y in edges:
        jmat[x][y] = jmat[y][x] = F(1, 5)
    transition = [[jmat[x][y] / q[x] for y in range(size)] for x in range(size)]
    power = [[F(x == y) for y in range(size)] for x in range(size)]
    cov_coeff = []
    log_loop = [F(0)] * (ORDER + 1)
    for k in range(ORDER + 1):
        cov_coeff.append([[power[x][y] / q[y] for y in range(size)]
                          for x in range(size)])
        if k:
            log_loop[k] = sum((power[x][x] for x in range(size)), F(0)) / (2 * k)
        power = mm(power, transition)
    sites = tuple(x for x in range(size) for _ in range(t))
    perfect_poly = [F(0)] * (ORDER + 1)
    for pairs, _ in matchings(tuple(range(len(sites))), 0):
        term = [F(1)] + [F(0)] * ORDER
        for i, j in pairs:
            term = poly_mul(term, [cov_coeff[k][sites[i]][sites[j]]
                                   for k in range(ORDER + 1)])
        perfect_poly = [x + y for x, y in zip(perfect_poly, term)]
    zero_normalizer = F(1)
    for x in range(size):
        zero_normalizer *= odd_df(t - 1) / q[x] ** (t // 2)
    combined = [x / zero_normalizer
                for x in poly_mul(exp_series(log_loop), perfect_poly)]
    direct = [F(0)] * (ORDER + 1)
    for multiplicities in product(range(ORDER + 1), repeat=len(edges)):
        degree = sum(multiplicities)
        if degree > ORDER:
            continue
        vertex_degrees = [0] * size
        term = F(1)
        for (x, y), number in zip(edges, multiplicities):
            vertex_degrees[x] += number
            vertex_degrees[y] += number
            term *= jmat[x][y] ** number / factorial(number)
        if any(k % 2 for k in vertex_degrees):
            continue
        for x, k in enumerate(vertex_degrees):
            term *= (F(2) ** (k // 2) * rising(F(t + 1, 2), k // 2)
                     / q[x] ** (k // 2))
        direct[degree] += term
    for x, y in zip(combined, direct):
        check(x == y, "walk_loop_vs_native_current_coefficient")
    if edges:
        check(perfect_poly[2] / zero_normalizer != direct[2],
              "omitting_loop_factor_fails")
    COUNTS["lift_cases"] += 1

script = Path(__file__)
raw = script.read_bytes()
result = {
    "unit": "Ising 3.3.7",
    "batch": "008",
    "status": "PASS",
    "executed_at_utc": datetime.now(timezone.utc).isoformat(),
    "python_version": sys.version.split()[0],
    "arithmetic": "fractions.Fraction; exact labeled enumeration and truncated formal series",
    "script_bytes": len(raw),
    "script_sha256": sha256(raw).hexdigest(),
    "counts": dict(sorted(COUNTS.items())),
    "formal_series_order": ORDER,
    "restrictions": [
        "One new checker execution; no old checker run.",
        "Finite identities only; no thermodynamic, total-variation or critical-amplitude claim is certified by enumeration.",
        "Small abstract graphs supplement actual retained-diagonal nearest-neighbor examples.",
    ],
}
output = script.with_suffix(".json")
output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
print(json.dumps(result, indent=2, ensure_ascii=False))

