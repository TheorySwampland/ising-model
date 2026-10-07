"""Exact finite calibration for work/augmentation-transfer.md.

Current counts are summed analytically into zero / positive-even / odd
edge states.  Rational exp(K_e) makes every retained weight exact.
Run with uv run --no-project check/augmentation_transfer.py.
"""

from collections import defaultdict
from fractions import Fraction as F
from itertools import product
import json


def bits(mask):
    return [i for i in range(mask.bit_length()) if mask & (1 << i)]


def component(vertex, edge, support):
    seen = 1 << vertex
    changed = True
    while changed:
        changed = False
        for j, (a, b, _) in enumerate(edge):
            if support & (1 << j) and seen & ((1 << a) | (1 << b)):
                new = seen | (1 << a) | (1 << b)
                changed |= new != seen
                seen = new
    return seen


def model(vertex_mask, all_edge, w):
    vertex = bits(vertex_mask)
    edge = [(a, b, q) for a, b, q in all_edge
            if vertex_mask & (1 << a) and vertex_mask & (1 << b)]
    current = []
    partition = defaultdict(F)
    for state in product(range(3), repeat=len(edge)):
        weight, parity, support = F(1), 0, 0
        for j, ((a, b, q), value) in enumerate(zip(edge, state)):
            c, s = (q + 1 / q) / 2, (q - 1 / q) / 2
            weight *= (F(1), c - 1, s)[value]
            if value:
                support |= 1 << j
            if value == 2:
                parity ^= (1 << a) ^ (1 << b)
        if weight:
            current.append((parity, support, weight))
            partition[parity] += weight
    z = partition[0]

    def moment(mark):
        parity = 0
        for a in mark:
            parity ^= 1 << a
        return partition[parity] / z

    potential = {x: sum((w[a] * moment((x, a)) for a in vertex), F(0))
                 for x in vertex}
    variance = sum((w[x] * potential[x] for x in vertex), F(0))
    root_raw = {x: defaultdict(F) for x in vertex}
    vacuum = [(support, weight) for parity, support, weight in current if parity == 0]
    for parity, s1, aweight in current:
        mark = bits(parity)
        if len(mark) not in (0, 2):
            continue
        pairs = [(x, x) for x in vertex] if not mark else [tuple(mark), tuple(reversed(mark))]
        for s2, bweight in vacuum:
            for x, a in pairs:
                root_raw[x][component(x, edge, s1 | s2)] += w[a] * aweight * bweight
    root = {x: {k: mass / (potential[x] * z * z) for k, mass in raw.items()}
            for x, raw in root_raw.items() if potential[x] > 0}
    for law in root.values():
        assert sum(law.values(), F(0)) == 1
    law = defaultdict(F)
    if variance:
        for x, distribution in root.items():
            for k, mass in distribution.items():
                law[k] += w[x] * potential[x] / variance * mass
        assert sum(law.values(), F(0)) == 1
    return {"z": z, "v": variance, "f": potential, "q": dict(law),
            "root": root, "moment": moment, "vertex": vertex}


def verify(name, n, edge, source):
    all_mask = (1 << n) - 1
    m = {s: model(s, edge, source) for s in range(1 << n)}
    full = m[all_mask]

    def interaction(h, k, ell):
        assert not k & ell and k | ell | h == h
        return m[h]["z"] * m[h ^ (k | ell)]["z"] / (m[h ^ k]["z"] * m[h ^ ell]["z"])

    rn_checks = 0
    exchange_checks = 0
    triple_checks = 0
    positivity_checks = 0
    for h in range(1, 1 << n):
        if not m[h]["v"]:
            continue
        for k in range(1 << n):
            if k & ~h:
                continue
            d = h ^ k
            for ell in range(1, 1 << n):
                if ell & ~d:
                    continue
                interaction_value = interaction(h, k, ell)
                assert interaction_value >= 1
                positivity_checks += 1
                left = m[d]["v"] / m[h]["v"] * m[d]["q"].get(ell, F(0))
                right = m[h]["q"].get(ell, F(0)) * interaction_value ** 2
                assert left == right
                rn_checks += 1
        for k, pk in m[h]["q"].items():
            d1 = h ^ k
            for ell, pl in m[d1]["q"].items():
                left = pk * pl * m[d1]["v"] / m[h]["v"]
                right = m[h]["q"].get(ell, F(0)) * m[h ^ ell]["q"].get(k, F(0)) * m[h ^ ell]["v"] / m[h]["v"]
                assert left == right
                exchange_checks += 1
                d2 = d1 ^ ell
                for a, pa in m[d2]["q"].items():
                    sequential = pk * pl * pa * m[d1]["v"] * m[d2]["v"] / m[h]["v"] ** 2
                    w3 = m[h]["z"] ** 2 * m[h ^ (k | ell | a)]["z"] / (m[h ^ k]["z"] * m[h ^ ell]["z"] * m[h ^ a]["z"])
                    independent = pk * m[h]["q"].get(ell, F(0)) * m[h]["q"].get(a, F(0)) * w3 ** 2
                    assert sequential == independent
                    triple_checks += 1

    vertex = full["vertex"]
    moment = full["moment"]
    v, fx = full["v"], full["f"]
    fourth = sum((source[a] * source[b] * source[c] * source[d] * moment((a, b, c, d))
                  for a, b, c, d in product(vertex, repeat=4)), F(0))
    delta = (3 * v * v - fourth) / (2 * v * v)
    augmented_hit = F(0)
    weighted_avoid = F(0)
    wrong_single_power = F(0)
    for k, pk in full["q"].items():
        for ell, pl in full["q"].items():
            if k & ell:
                augmented_hit += pk * pl
            else:
                ww = interaction(all_mask, k, ell)
                weighted_avoid += pk * pl * ww ** 2
                wrong_single_power += pk * pl * ww
    assert delta == 1 - weighted_avoid
    assert 0 <= delta <= augmented_hit <= 1
    root_checks = 0
    for x, y in product(vertex, repeat=2):
        if fx[x] * fx[y] == 0:
            continue
        mxxy = sum((source[a] * source[b] * moment((a, b, x, y))
                    for a, b in product(vertex, repeat=2)), F(0))
        rxy = (v * moment((x, y)) + 2 * fx[x] * fx[y] - mxxy) / (2 * fx[x] * fx[y])
        avoid = sum((pk * pl * interaction(all_mask, k, ell) ** 2
                     for k, pk in full["root"][x].items()
                     for ell, pl in full["root"][y].items() if not k & ell), F(0))
        assert rxy == 1 - avoid
        root_checks += 1
    return {"graph": name, "vertex_count": n,
            "exp_coupling": [(a, b, str(q)) for a, b, q in edge],
            "source": list(map(str, source)),
            "rn_checks": rn_checks, "weighted_exchange_checks": exchange_checks,
            "three_step_checks": triple_checks, "w_ge_one_checks": positivity_checks,
            "root_pair_checks_including_repeated_root": root_checks,
            "delta": str(delta), "augmented_intersection": str(augmented_hit),
            "interaction_penalty": str(augmented_hit - delta),
            "wrong_W_in_place_of_W_squared_residual": str((1 - wrong_single_power) - delta)}


def main():
    graph = [
        ("path", 4, [(0, 1, F(2)), (1, 2, F(3, 2)), (2, 3, F(5, 4))], [F(1), F(2), F(1), F(3)]),
        ("cycle_with_chord", 4, [(0, 1, F(2)), (1, 2, F(3, 2)), (2, 3, F(5, 4)), (3, 0, F(4, 3)), (0, 2, F(7, 6))], [F(1), F(2), F(1), F(0)]),
        ("disconnected", 4, [(0, 1, F(2)), (2, 3, F(3, 2))], [F(1), F(0), F(2), F(1)]),
    ]
    result = [verify(*args) for args in graph]
    assert any(F(r["wrong_W_in_place_of_W_squared_residual"]) != 0 for r in result)
    print(json.dumps({"status": "PASS", "arithmetic": "exact rational",
                      "current_state": "zero / positive even / odd; all multiplicities analytically summed",
                      "model": result,
                      "scope": "Finite free ferromagnetic graphs only; no critical-lattice estimate or uniform growing-scale claim."}, indent=2))


if __name__ == "__main__":
    main()
