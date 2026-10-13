"""Exact finite regression for Ising 3.3.8 B53 (stdlib only).

Run: uv run python check/no_loss_retained_interpolation_batch_53.py
Every FK configuration is summed with integer weights; final arithmetic uses
fractions.Fraction. This does not prove the infinite-volume theorem and does
not approximate beta_c. Fixed rational tanh values are finite calibrations.
"""
from __future__ import annotations

import argparse
from fractions import Fraction as Q
import json
from pathlib import Path


def partition(n: int, edges: list[tuple[int, int]], mask: int) -> tuple[int, ...]:
    parent = list(range(n))

    def root(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for i, (u, v) in enumerate(edges):
        if mask & (1 << i):
            parent[root(u)] = root(v)
    return tuple(root(v) for v in range(n))


def square(labels: tuple[int, ...], source: list[int]) -> int:
    mass: dict[int, int] = {}
    for c, w in zip(labels, source):
        mass[c] = mass.get(c, 0) + w
    return sum(m * m for m in mass.values())


def verify(name: str, n: int, edges: list[tuple[int, int]], deleted: int,
           t: Q, fixed_t: Q, source: list[int]) -> dict[str, object]:
    if len(source) != n or any(w < 0 for w in source) or not any(source):
        raise ValueError("A nonzero nonnegative integer source is required.")
    if not (0 < t < 1 and 0 < fixed_t < 1):
        raise ValueError("The tanh parameters must be strictly between zero and one.")
    m = len(edges)
    full = (1 << m) - 1
    if deleted < 0 or deleted > full:
        raise ValueError("Invalid deleted-edge mask.")
    retained = full ^ deleted
    p = 2 * t / (1 + t)
    ps = [2 * fixed_t / (1 + fixed_t) if deleted >> i & 1 else p
          for i in range(m)]
    # Product denominators are common to every state and cancel exactly.
    edge_factor = [(x.numerator, x.denominator - x.numerator) for x in ps]
    labels = [partition(n, edges, mask) for mask in range(1 << m)]
    hlabels = [partition(n, edges, mask & retained) for mask in range(1 << m)]
    target = [square(c, source) for c in hlabels]
    raw: list[int] = []
    for mask, lab in enumerate(labels):
        weight = 1 << len(set(lab))
        for i, (opened, closed) in enumerate(edge_factor):
            weight *= opened if mask >> i & 1 else closed
        raw.append(weight)
    z = sum(raw)
    es = Q(sum(a * s for a, s in zip(raw, target)), z)
    fields = [Q(sum(raw[mask] * sum(source[x] for x in range(n)
                                   if labels[mask][x] == labels[mask][v])
                    for mask in range(1 << m)), z) for v in range(n)]
    total_g = Q(0)
    total_a = Q(0)
    checked = 0
    for e, (u, v) in enumerate(edges):
        if deleted >> e & 1:
            continue
        bit = 1 << e
        r = Q(sum(raw[s] for s in range(1 << m) if s & bit), z)
        esbit = Q(sum(raw[s] * target[s] for s in range(1 << m) if s & bit), z)
        cov = esbit - es * r
        assert 0 <= cov <= sum(source) * (fields[u] + fields[v]), (name, e, "NL5")
        eth = emth = edelta_not_th = 0
        loss = Q(0)
        for s in range(1 << m):
            if s & bit:
                continue
            a0, a1 = raw[s], raw[s | bit]
            off_weight = a0 + a1
            theta = int(labels[s][u] == labels[s][v])
            theta_h = int(hlabels[s][u] == hlabels[s][v])
            delta = target[s | bit] - target[s]
            assert delta >= 0
            assert Q(a1, off_weight) == t + (p - t) * theta, (name, e, "full kernel")
            lower_q = t + (p - t) * theta_h
            loss += delta * (a1 - off_weight * lower_q)
            eth += off_weight * theta
            emth += theta * (a0 * target[s] + a1 * target[s | bit])
            edelta_not_th += off_weight * delta * (1 - theta)
        loss /= z
        remainder = ((1 - t*t) * Q(edelta_not_th, z)
                     + (1 - t) * (Q(emth, z) - es * Q(eth, z))) / 2
        g = cov / p
        assert loss >= 0 and remainder >= 0
        assert g == loss / t + remainder, (name, e, "NL14")
        if deleted == 0:
            assert loss == 0, (name, e, "empty-K bypass")
        total_g += g
        total_a += loss
        checked += 1
    # Direct derivative of the normalized finite FK weight in the j direction.
    # Each open H edge contributes 2(1-p)/p to its log-weight derivative,
    # and each closed H edge contributes -2.
    e_score = Q(0)
    e_s_score = Q(0)
    h_count = retained.bit_count()
    for mask, weight in enumerate(raw):
        opened = (mask & retained).bit_count()
        score = 2 * (1-p) * opened / p - 2 * (h_count - opened)
        e_score += weight * score
        e_s_score += weight * target[mask] * score
    derivative = e_s_score / z - es * e_score / z
    assert derivative == 2 * total_g, (name, "NL9 synchronous derivative")
    if retained == 0:
        assert es == sum(w*w for w in source) and total_g == 0
    return {"name": name, "vertex_count": n, "edge_count": m,
            "deleted_mask": deleted, "t": str(t), "fixed_t": str(fixed_t),
            "source": source, "configuration_count": 1 << m,
            "retained_edge_check_count": checked, "F": str(es),
            "derivative": str(derivative), "sum_A": str(total_a),
            "verdict": "PASS"}



def verify_coupling(deleted: int, edge: int) -> None:
    """Enumerate the actual shared-filtration construction on one square."""
    edges = [(0, 1), (1, 2), (2, 3), (3, 0)]
    ps = [Q(4, 5) if deleted >> i & 1 else Q(1, 3) for i in range(4)]
    labels = [partition(4, edges, s) for s in range(16)]
    raw = []
    for state in range(16):
        z = Q(1 << len(set(labels[state])))
        for i, p in enumerate(ps):
            z *= p if state >> i & 1 else 1 - p
        raw.append(z)
    plus = [Q(0)] * 16
    minus = [Q(0)] * 16

    def next_probability(assigned: int, state: int, f: int) -> Q:
        allowed = [s for s in range(16) if s & assigned == state]
        return sum((raw[s] for s in allowed if s >> f & 1), Q(0)) / sum(
            (raw[s] for s in allowed), Q(0))

    def walk(assigned: int, upper: int, lower: int, discovered: int,
             weight: Q, common: bool = False) -> None:
        if assigned == 15:
            assert lower & upper == lower
            u = edges[edge][0]
            cluster = {x for x in range(4) if labels[upper][x] == labels[upper][u]}
            for f, (a, b) in enumerate(edges):
                if a not in cluster or b not in cluster:
                    assert (upper >> f & 1) == (lower >> f & 1)
            plus[upper] += weight
            minus[lower] += weight
            return
        options = [f for f, (a, b) in enumerate(edges) if not assigned >> f & 1
                   and (discovered >> a & 1 or discovered >> b & 1)]
        if not options:
            common = True
            options = [f for f in range(4) if not assigned >> f & 1]
        f = options[0]
        pu = next_probability(assigned, upper, f)
        pl = next_probability(assigned, lower, f)
        assert pl <= pu
        if common:
            assert pu == pl, "Exterior conditional laws must agree."
        for bu, bl, probability in ((0, 0, 1-pu), (1, 0, pu-pl), (1, 1, pl)):
            if not probability:
                continue
            seen = discovered
            if bu and not common:
                a, b = edges[f]
                seen |= (1 << a) | (1 << b)
            walk(assigned | (1 << f), upper | (bu << f), lower | (bl << f),
                 seen, weight * probability, common)

    u, v = edges[edge]
    walk(1 << edge, 1 << edge, 0, (1 << u) | (1 << v), Q(1))
    zp = sum((raw[s] for s in range(16) if s >> edge & 1), Q(0))
    zm = sum(raw, Q(0)) - zp
    assert plus == [raw[s]/zp if s >> edge & 1 else Q(0) for s in range(16)]
    assert minus == [Q(0) if s >> edge & 1 else raw[s]/zm for s in range(16)]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="Optional JSON result path.")
    args = parser.parse_args()
    result = []
    cycle = [(0, 1), (1, 2), (2, 3), (3, 0)]
    for mask in range(16):
        for t in (Q(1, 5), Q(1, 3), Q(1, 2)):
            result.append(verify("square", 4, cycle, mask, t, Q(2, 3), [1, 2, 0, 3]))
    cube = [(x, x ^ (1 << k)) for x in range(8) for k in range(3)
            if x < (x ^ (1 << k))]
    star = sum(1 << i for i, (u, v) in enumerate(cube) if u == 0 or v == 0)
    for mask in (0, 1, star, (1 << 12)-1):
        result.append(verify("cube", 8, cube, mask, Q(1, 5), Q(2, 3),
                             [1, 0, 2, 1, 3, 0, 1, 2]))
    for mask in range(16):
        for edge in range(4):
            verify_coupling(mask, edge)
    output = {"joint_coupling_case_count": 64, "arithmetic": "exact integer weights and Fraction; no current cutoff",
              "case_count": len(result),
              "configuration_count": sum(x["configuration_count"] for x in result),
              "retained_edge_check_count": sum(x["retained_edge_check_count"] for x in result),
              "independent_reviewer": False,
              "scope": "finite NL5, NL9, NL14, empty/full K boundaries, and exact coupled marginals/exterior agreement",
              "case": result}
    encoded = json.dumps(output, indent=2) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(encoded, encoding="utf-8")
    print(json.dumps({k: v for k, v in output.items() if k != "case"}, indent=2))


if __name__ == "__main__":
    main()
