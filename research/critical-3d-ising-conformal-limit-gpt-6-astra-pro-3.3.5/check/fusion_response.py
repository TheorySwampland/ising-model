#!/usr/bin/env python3
"""Exact finite Ising obstruction to multiplying two RP reflections.

Run with uv run python check/fusion_response.py.  Only the Python standard
library is used.  This checks a finite-volume polynomial, not a scaling law.
"""

from __future__ import annotations

import json
from pathlib import Path


def polynomial_product(a: list[int], b: list[int]) -> list[int]:
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def determinant(a: list[list[int]]) -> int:
    return (
        a[0][0] * (a[1][1] * a[2][2] - a[1][2] * a[2][1])
        - a[0][1] * (a[1][0] * a[2][2] - a[1][2] * a[2][0])
        + a[0][2] * (a[1][0] * a[2][1] - a[1][1] * a[2][0])
    )


def check() -> dict:
    vertex = [(t, s) for t in range(-1, 3) for s in range(-2, 3)]
    position = [(t, max(s, 0), max(-s, 0)) for t, s in vertex]
    index = {x: i for i, x in enumerate(vertex)}
    edge = [
        (a, b)
        for a in range(len(vertex))
        for b in range(a + 1, len(vertex))
        if sum(abs(x - y) for x, y in zip(position[a], position[b])) == 1
    ]
    expected_edge = {
        tuple(sorted((index[(t, s)], index[(t + 1, s)])))
        for t in range(-1, 2)
        for s in range(-2, 3)
    } | {
        tuple(sorted((index[(t, s)], index[(t, s + 1)])))
        for t in range(-1, 3)
        for s in range(-2, 2)
    }
    assert set(edge) == expected_edge and len(edge) == 31
    theta = [index[(1 - t, s)] for t, s in vertex]
    tau = [index[(t, -s)] for t, s in vertex]
    for reflection in (theta, tau):
        assert all(reflection[reflection[a]] == a for a in range(len(vertex)))
        assert {
            tuple(sorted((reflection[a], reflection[b]))) for a, b in edge
        } == set(edge)
    assert all(theta[tau[a]] == tau[theta[a]] for a in range(len(vertex)))

    # F = sigma_(1,1) [sigma_(1,2) - sigma_(2,1)] = d_10(1,1,0).
    source = [index[p] for p in [(1, 1), (1, 2), (2, 1)]]
    assert all(vertex[a][0] > 0.5 and vertex[a][1] > 0 for a in source)
    reflected_source = [theta[tau[a]] for a in source]
    adjacent = [[] for _ in vertex]
    for a, b in edge:
        adjacent[a].append(b)
        adjacent[b].append(a)

    spin = [-1] * len(vertex)
    aligned = len(edge)
    numerator = [0] * (len(edge) + 1)
    partition = [0] * (len(edge) + 1)
    # Gray-code enumeration: consecutive states flip exactly one spin.
    for state in range(1 << len(vertex)):
        if state:
            changed = (state & -state).bit_length() - 1
            aligned -= spin[changed] * sum(spin[b] for b in adjacent[changed])
            spin[changed] = -spin[changed]
        a, b, c = source
        ar, br, cr = reflected_source
        value = spin[a] * (spin[b] - spin[c])
        reflected_value = spin[ar] * (spin[br] - spin[cr])
        numerator[aligned] += value * reflected_value
        partition[aligned] += 1

    positive_factor = [2, 15, 51, 105, 147, 147, 105, 51, 15, 2]
    factor = [0] * 7 + [-32]
    for _ in range(8):
        factor = polynomial_product(factor, [-1, 1])
    factor = polynomial_product(factor, positive_factor)
    factor += [0] * (len(numerator) - len(factor))
    assert numerator == factor
    assert all(x > 0 for x in positive_factor)
    assert sum(partition) == 1 << len(vertex)
    assert sum(numerator) == 0

    basis_count = 0
    for dominant in range(3):
        other = [i for i in range(3) if i != dominant]
        for bits in range(8):
            sign = [1 if bits & (1 << i) else -1 for i in range(3)]
            v0 = [0, 0, 0]
            v0[dominant] = sign[dominant]
            v1, v2 = v0.copy(), v0.copy()
            v1[other[0]], v2[other[1]] = sign[other[0]], sign[other[1]]
            assert abs(determinant([v0, v1, v2])) == 1
            assert all(sum(x * x for x in v) in (1, 2) for v in (v0, v1, v2))
            basis_count += 1

    return {
        "status": "passed",
        "state_count": 1 << len(vertex),
        "vertex_count": len(vertex),
        "edge_count": len(edge),
        "vertex_parameter": vertex,
        "physical_vertex": position,
        "edge_index": edge,
        "reflection": {
            "theta": "(t,s) -> (1-t,s)",
            "tau": "(t,s) -> (t,-s)",
            "commute": True,
            "preserve_all_induced_nearest_neighbor_edges": True,
        },
        "source": "F = sigma_(1,1) [sigma_(1,2) - sigma_(2,1)]",
        "strict_positive_support_for_both_reflections": True,
        "q": "exp(2 beta)",
        "partition_coefficient_ascending": partition,
        "numerator_coefficient_ascending": numerator,
        "numerator_factor": "-32 q^7 (q-1)^8 P(q)",
        "positive_P_coefficient_ascending": positive_factor,
        "conclusion": "E[(theta tau F) F] < 0 for every beta > 0",
        "unimodular_native_basis_count": basis_count,
        "scope": (
            "Exact finite free nearest-neighbor Ising domain in Z^3; a failure "
            "of product-reflection positivity even for an even directional "
            "bond source. This is not a counterexample to a separately proved "
            "restricted infinite-state tensor slicing theorem. The analytic "
            "r^-3 and r^-5/2 estimates are established in the accompanying proof."
        ),
    }


if __name__ == "__main__":
    result = check()
    destination = Path(__file__).with_suffix(".json")
    destination.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(
        "passed: 1,048,576 exact spin states; negative product-reflection "
        "polynomial for every beta > 0; 24 unimodular native bases"
    )
