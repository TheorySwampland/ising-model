#!/usr/bin/env python3
"""Exact finite checks of the biased-color fusion certificate.

Only rational arithmetic is used. These checks do not prove an infinite-volume
Ising statement and do not claim that each tested padding geometry is generated
by the nominal ordinary-completion algorithm. Run with uv run this_file.py.
"""
from __future__ import annotations

import argparse
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
import json
from pathlib import Path
import platform


def signs(n: int):
    return list(product((-1, 1), repeat=n))


def product_of(values):
    ans = F(1)
    for v in values:
        ans *= v
    return ans


def biased_mean(table, means):
    return sum((value * product_of((1 + m * q) / 2
                for m, q in zip(means, key))
                for key, value in table.items()), F(0))


def partition(n, edges):
    parent = list(range(n))
    def root(i):
        while parent[i] != i:
            i = parent[i]
        return i
    for u, v in edges:
        a, b = root(u), root(v)
        parent[b] = a
    blocks = {}
    for v in range(n):
        blocks.setdefault(root(v), []).append(v)
    return tuple(sorted(tuple(c) for c in blocks.values()))


def original_variance(n, edges, w, t):
    z = num = F(0)
    for spin in signs(n):
        weight = product_of(1 + t * spin[u] * spin[v] for u, v in edges)
        z += weight
        num += weight * sum((w[i] * spin[i] for i in range(n)), F(0)) ** 2
    assert z > 0 and num > 0
    return num / z


@lru_cache(maxsize=None)
def kernel_table(n, edges, blocks, w, t, rho_power=0):
    """Average the original augmentation coins; return b_N (not divided by V)."""
    eta = 2 * t / (1 + t)  # exactly 1-exp(-2J) when t=tanh(J)
    which = {v: i for i, block in enumerate(blocks) for v in block}
    relevant = tuple((u, v) for u, v in edges if which[u] != which[v])
    raw_edges = tuple((block[0], v) for block in blocks for v in block[1:])
    table = {}
    for q in signs(len(blocks)):
        total = F(0)
        for bit in product((0, 1), repeat=len(relevant)):
            prob = product_of(eta if b else 1 - eta for b in bit)
            active = raw_edges + tuple(edge for edge, b in zip(relevant, bit)
                if b and q[which[edge[0]]] == q[which[edge[1]]])
            augmented = partition(n, active)
            mass_square = [sum((w[v] for v in d), F(0)) ** 2 for d in augmented]
            value = (sum(mass_square, F(0)) ** rho_power if rho_power else
                     sum((q[which[d[0]]] * a2 for d, a2 in zip(augmented, mass_square)), F(0)))
            total += prob * value
        table[q] = total
    return table


def conditional_table(table, keep):
    out = {q: F(0) for q in signs(len(keep))}
    factor = F(1, 2 ** (len(next(iter(table))) - len(keep)))
    for q, value in table.items():
        out[tuple(q[i] for i in keep)] += factor * value
    return out


def walsh(table):
    n = len(next(iter(table)))
    return {mask: sum((v * product_of(q[i] for i in range(n) if mask >> i & 1)
                      for q, v in table.items()), F(0)) / 2 ** n
            for mask in range(2 ** n)}


def check_odd_monotone(table):
    for q, value in table.items():
        assert table[tuple(-x for x in q)] == -value
        for i, x in enumerate(q):
            if x == -1:
                raised = q[:i] + (1,) + q[i + 1:]
                assert value <= table[raised]


def cube_checks():
    theta = (F(1, 10), F(1, 4), F(1, 2), F(9, 10))
    counts, tests = {}, 0
    for n in range(1, 5):
        half = [q for q in signs(n) if q[0] == 1]
        count = 0
        for values in product((-1, 0, 1), repeat=len(half)):
            table = {}
            for q, value in zip(half, values):
                table[q] = F(value)
                table[tuple(-x for x in q)] = F(-value)
            try:
                check_odd_monotone(table)
            except AssertionError:
                continue
            count += 1
            amplitude = sum(map(abs, table.values()), F(0)) / 2 ** n
            for p in theta:
                assert biased_mean(table, (p,) * n) >= p * amplitude
                tests += 1
        counts[str(n)] = count
    return {"exhaustive_ternary_function_counts": counts,
            "bias_values": list(map(str, theta)), "inequality_checks": tests}


def physical_case(name, n, edges, raw, queried, w, t):
    edges, raw, queried = tuple(edges), tuple(raw), tuple(queried)
    w = tuple(map(F, w))
    p = t * t
    blocks = partition(n, raw)
    which = {v: i for i, block in enumerate(blocks) for v in block}
    root = which[0]
    assert not (set(raw) & set(queried))
    group = {}
    for u, v in queried:
        assert root in (which[u], which[v])
        other = which[v] if which[u] == root else which[u]
        if other != root:
            group[other] = group.get(other, 0) + 1
    keep = (root,) + tuple(sorted(group))
    inclusion = (F(1),) + tuple(1 - (1 - p) ** group[i] for i in keep[1:])
    variance = original_variance(n, edges, w, t)
    unscaled = kernel_table(n, edges, blocks, w, t)
    table = {q: value / variance for q, value in unscaled.items()}
    h = conditional_table(table, keep)
    check_odd_monotone(h)
    coeff = walsh(h)
    assert all(c == 0 for mask, c in coeff.items() if mask.bit_count() % 2 == 0)
    amplitude = sum(map(abs, h.values()), F(0)) / len(h)
    bias = biased_mean(h, inclusion)
    norm2 = sum((c * c * product_of(inclusion[i] ** 2 for i in range(len(keep))
                  if mask >> i & 1) for mask, c in coeff.items()), F(0))
    first2 = sum((coeff[1 << i] ** 2 for i in range(len(keep))), F(0))
    actual = F(0)
    rho_moment = {k: F(0) for k in (1, 2, 4)}
    for bit in product((0, 1), repeat=len(queried)):
        prob = product_of(p if b else 1 - p for b in bit)
        fused = partition(n, raw + tuple(e for e, b in zip(queried, bit) if b))
        root_index = next(i for i, c in enumerate(fused) if 0 in c)
        new_table = kernel_table(n, edges, fused, w, t)
        r = sum((v * q[root_index] for q, v in new_table.items()), F(0))
        actual += prob * r / (2 ** len(fused) * variance)
        for k in rho_moment:
            rho_table = kernel_table(n, edges, fused, w, t, k)
            rho_moment[k] += prob * sum(rho_table.values(), F(0)) / (2 ** len(fused) * variance ** k)
    h_moment = {k: sum((abs(v) ** k for v in h.values()), F(0)) / len(h) for k in rho_moment}
    assert all(h_moment[k] <= 2 * rho_moment[k] for k in rho_moment)
    assert actual >= bias >= p * amplitude >= 0
    assert bias * bias >= norm2 >= p * p * first2
    return {"name": name, "tanh_J": str(t), "eta": str(2*t/(1+t)), "p": str(p),
            "original_V": str(variance), "component_count": len(keep),
            "group_inclusion": list(map(str, inclusion)), "padding_mean_root": str(actual),
            "bias": str(bias), "absolute_amplitude": str(amplitude),
            "noise_norm_squared": str(norm2), "first_degree_norm_squared": str(first2),
            "h_absolute_moment": {str(k): str(v) for k,v in h_moment.items()},
            "actual_rho_moment": {str(k): str(v) for k,v in rho_moment.items()}}


def physical_checks():
    cases = [
        ("path_partial", 4, ((0,1),(1,2),(2,3)), ((0,1),), ((1,2),), (1,0,2,1)),
        ("square_two_ports", 4, ((0,1),(1,2),(2,3),(0,3)), ((0,1),(2,3)),
         ((1,2),(0,3)), (1,0,2,F(1,2))),
        ("square_one_port", 4, ((0,1),(1,2),(2,3),(0,3)), ((0,1),),
         ((0,3),), (1,0,2,F(1,2))),
        ("star_zero_mass_root", 4, ((0,1),(0,2),(0,3)), (),
         ((0,1),(0,2),(0,3)), (0,1,1,2)),
        ("square_cycle", 4, ((0,1),(1,2),(2,3),(0,3)), (),
         ((0,1),(0,3)), (1,1,1,1)),
        ("empty_query", 3, ((0,1),(1,2)), (), (), (1,2,1)),
    ]
    return [physical_case(*case, t) for case in cases
            for t in (F(1,5), F(1,2), F(3,4))]


def diagnostic_checks():
    n, p = 9, F(1,10)
    extreme_bias = ((1+p)/2) ** n - ((1-p)/2) ** n
    extreme_l2_sq = F(2, 2 ** n)
    assert extreme_bias ** 2 < p * p * extreme_l2_sq
    recursive = []
    mean, stable, first2 = F(1,2), F(1,4), F(1)
    # Depth 6 already involves 729 input colors. Fractions stay exact.
    for depth in range(1, 7):
        mean = (3 * mean - mean ** 3) / 2
        stable = (3 * stable + stable ** 3) / 4
        first2 *= F(3,4)
        assert mean >= F(1,2) and stable <= F(1,4)
        recursive.append({"depth": depth, "first_degree_squared": str(first2),
                          "bias_decimal_diagnostic": float(mean),
                          "noise_norm_squared_decimal_diagnostic": float(stable)})
    return {"extreme_odd_function_n": n, "theta": str(p),
            "bias_exact": str(extreme_bias), "theta_squared_L2_squared": str(p*p*extreme_l2_sq),
            "L2_replacement_fails_by_exact_squared_comparison": True,
            "recursive_majority": recursive,
            "recursive_note": "Only displayed decimal summaries are rounded; all assertions use Fractions."}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = {"scope": "Exact finite diagnostics, not an original critical lattice proof or independent review.",
              "python": platform.python_version(), "cube": cube_checks(),
              "physical_kernel": physical_checks(), "diagnostic": diagnostic_checks(),
              "status": "all_assertions_passed", "independent_reviews": 0}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": result["status"], "cube": result["cube"],
                      "physical_cases": len(result["physical_kernel"]),
                      "output": str(args.output)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
