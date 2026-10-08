#!/usr/bin/env python3
"""Exact checks of a three-current transport remainder and flow corners.

This is a targeted author check, not a proof for arbitrary graphs and not a
nonauthor review.  No integer current is truncated.  Each single-edge current
is summed into zero, positive even, and odd classes.  The three-current
observables used below retain the parity and support of each of the three
colors, so this compression is exact.

Run with:
    uv run check_three_current_transport_corners.py --output REPORT.json
"""

from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction
from itertools import product
import json
from pathlib import Path


def source_of_vertices(vertices):
    """Occurrence convention: remove a label only by parity cancellation."""
    result = 0
    for vertex in vertices:
        result ^= 1 << vertex
    return result


def edge_boundary(edges, mask):
    boundary = 0
    for index, (left, right) in enumerate(edges):
        if (mask >> index) & 1:
            boundary ^= (1 << left) ^ (1 << right)
    return boundary


def components(n, edges, mask):
    """Vertex bitmasks for all components, retaining isolated vertices."""
    parent = list(range(n))

    def find(vertex):
        while parent[vertex] != vertex:
            parent[vertex] = parent[parent[vertex]]
            vertex = parent[vertex]
        return vertex

    for index, (left, right) in enumerate(edges):
        if (mask >> index) & 1:
            root_left, root_right = find(left), find(right)
            if root_left != root_right:
                parent[root_left] = root_right
    groups = defaultdict(int)
    for vertex in range(n):
        groups[find(vertex)] |= 1 << vertex
    return tuple(groups[find(vertex)] for vertex in range(n))


def component_tables(n, edges):
    return [components(n, edges, mask) for mask in range(1 << len(edges))]


def complement_edge_mask(edges, removed_vertices):
    mask = 0
    for index, (left, right) in enumerate(edges):
        if not (removed_vertices & ((1 << left) | (1 << right))):
            mask |= 1 << index
    return mask


def port_count(component, ports):
    return sum(bool(component & (1 << port)) for port in ports)


def positive_factors(comp12, comp23, edges, tables, u, w, ports):
    """A, B, C multiplicities, with C's actual deleted-domain event.

    A is used only in source sectors (uP,0,0).  B and C are used only in
    (wP,0,uw).  In C the recorded component uses colors 1 and 2, while the
    restricted connection uses colors 2 and 3.  The first current is never
    frozen in a source-order inequality.
    """
    root_component = tables[comp12][u]
    not_joined = not (root_component & (1 << w))
    a = (port_count(root_component, ports) - 1) if not_joined else 0
    b = port_count(root_component, ports) if not_joined else 0
    c = 0
    root_mask = (1 << u) | (1 << w)
    for port in ports:
        recorded = tables[comp12][port]
        if recorded & root_mask:
            continue
        restricted = comp23 & complement_edge_mask(edges, recorded)
        if not (tables[restricted][u] & (1 << w)):
            c += 1
    return a, b, c


def current_classes(n, edges, ratios):
    """All native counts, exactly compressed for every color.

    For exp(J)=a/b, multiplying every edge weight by 2ab gives
    zero=2ab, positive-even=(a-b)^2, odd=a^2-b^2.
    """
    groups = defaultdict(list)
    for states in product(range(3), repeat=len(edges)):
        parity = support = 0
        weight = 1
        for index, (state, (a, b)) in enumerate(zip(states, ratios)):
            weights = (2 * a * b, (a - b) ** 2, a * a - b * b)
            weight *= weights[state]
            if state:
                support |= 1 << index
            if state == 2:
                parity |= 1 << index
        if weight:
            groups[edge_boundary(edges, parity)].append((parity, support, weight))
    assert sum(map(len, groups.values())) == 3 ** len(edges)
    return groups


def ht_subgraphs(edges):
    groups = defaultdict(list)
    for mask in range(1 << len(edges)):
        groups[edge_boundary(edges, mask)].append(mask)
    return groups


def numerator_terms(u, w, ports):
    """Signed triples of source masks for Z0^3 [D(u;P)-Guw D(w;P)]."""
    terms = []
    uw = source_of_vertices((u, w))
    for index, port in enumerate(ports):
        remainder = ports[:index] + ports[index + 1 :]
        spectator = source_of_vertices(remainder)
        terms.append((1, (source_of_vertices((u, port)), spectator, 0)))
        terms.append((-1, (uw, source_of_vertices((w, port)), spectator)))
    terms.append((-1, (source_of_vertices((u,) + ports), 0, 0)))
    terms.append((1, (uw, source_of_vertices((w,) + ports), 0)))
    return terms


def ht_integer_parity_numerator(edges, ratios, u, w, ports):
    """Independent high-temperature evaluation, grouped by edge parity.

    Each of the three replica factors is multiplied by prod(a^2+b^2).
    The resulting integer scale is exactly (prod 2ab)^3 times the native
    current numerator.  A replica's even edge has weight a^2+b^2 and its
    odd edge has weight a^2-b^2.  No connectivity routines enter this side.
    """
    groups = ht_subgraphs(edges)
    weights = {}
    for mask in range(1 << len(edges)):
        weight = 1
        for index, (a, b) in enumerate(ratios):
            weight *= a * a - b * b if (mask >> index) & 1 else a * a + b * b
        weights[mask] = weight
    result = [0] * (1 << len(edges))
    for sign, sources in numerator_terms(u, w, ports):
        for first, second, third in product(*(groups[source] for source in sources)):
            result[first ^ second ^ third] += (
                sign * weights[first] * weights[second] * weights[third]
            )
    return result


def spin_moments(n, edges, ratios):
    """Direct rational physical-spin sum, separate from current expansions."""
    sums = [0] * (1 << n)
    total = 0
    for minus in range(1 << n):
        weight = 1
        for (left, right), (a, b) in zip(edges, ratios):
            same = ((minus >> left) & 1) == ((minus >> right) & 1)
            weight *= a * a if same else b * b
        total += weight
        for source in range(1 << n):
            sums[source] += weight if (minus & source).bit_count() % 2 == 0 else -weight
    return [Fraction(value, total) for value in sums]


def spin_defect(moments, root, ports):
    result = -moments[source_of_vertices((root,) + ports)]
    for index, port in enumerate(ports):
        remainder = ports[:index] + ports[index + 1 :]
        result += moments[source_of_vertices((root, port))] * moments[source_of_vertices(remainder)]
    return result


def native_three_current_fixture():
    n = 5
    edges = ((0, 1), (1, 2), (2, 3), (3, 4), (4, 0))
    ratios = ((2, 1), (3, 2), (5, 4), (7, 5), (4, 3))
    u, w, ports = 0, 4, (1, 2, 3)
    au = source_of_vertices((u,) + ports)
    aw = source_of_vertices((w,) + ports)
    uw = source_of_vertices((u, w))
    classes = current_classes(n, edges, ratios)
    tables = component_tables(n, edges)
    values = [[0, 0, 0] for _ in range(1 << len(edges))]
    checked = {"A": 0, "BC": 0}
    positive_triples = {"A": 0, "B": 0, "C": 0}
    recorded_components = set()
    for first, second, third in product(classes[au], classes[0], classes[0]):
        checked["A"] += 1
        p1, s1, v1 = first
        p2, s2, v2 = second
        p3, s3, v3 = third
        a, _, _ = positive_factors(s1 | s2, s2 | s3, edges, tables, u, w, ports)
        assert a >= 0
        if a:
            positive_triples["A"] += 1
            values[p1 ^ p2 ^ p3][0] += v1 * v2 * v3 * a
    for first, second, third in product(classes[aw], classes[0], classes[uw]):
        checked["BC"] += 1
        p1, s1, v1 = first
        p2, s2, v2 = second
        p3, s3, v3 = third
        _, b, c = positive_factors(s1 | s2, s2 | s3, edges, tables, u, w, ports)
        assert b >= 0 and c >= 0
        parity = p1 ^ p2 ^ p3
        weight = v1 * v2 * v3
        values[parity][1] += weight * b
        values[parity][2] += weight * c
        positive_triples["B"] += bool(b)
        positive_triples["C"] += bool(c)
        if c:
            for port in ports:
                recorded = tables[s1 | s2][port]
                if recorded & ((1 << u) | (1 << w)):
                    continue
                restricted = (s2 | s3) & complement_edge_mask(edges, recorded)
                if not (tables[restricted][u] & (1 << w)):
                    recorded_components.add((port, recorded))
    numerator = ht_integer_parity_numerator(edges, ratios, u, w, ports)
    rows = []
    for parity, (expected, abc) in enumerate(zip(numerator, values)):
        assert expected == sum(abc), (parity, expected, abc)
        assert all(value >= 0 for value in abc)
        if edge_boundary(edges, parity) != au:
            assert expected == 0
        rows.append({"parity_mask": parity, "boundary": edge_boundary(edges, parity),
                     "high_temperature_integer_numerator": expected,
                     "A": abc[0], "B": abc[1], "C": abc[2]})
    totals = [sum(row[index] for row in values) for index in range(3)]
    assert all(value > 0 for value in totals)
    z0 = sum(weight for _, _, weight in classes[0])
    normalized = [Fraction(value, z0 ** 3) for value in totals]
    moments = spin_moments(n, edges, ratios)
    # All current moments are independently checked against the direct spin sum.
    for source in range(1 << n):
        current_sum = sum(weight for _, _, weight in classes[source])
        assert Fraction(current_sum, z0) == moments[source]
    spin_slack = spin_defect(moments, u, ports) - moments[uw] * spin_defect(moments, w, ports)
    assert sum(normalized) == spin_slack
    assert spin_slack == Fraction(7045262786390400, 121502879485918757)
    assert normalized == [Fraction(7810992000, 245315155849),
                          Fraction(2798731231395840, 121502879485918757),
                          Fraction(377801894338560, 121502879485918757)]
    return {"vertices": n, "edges": edges,
            "exp_J_ratios": [f"{a}/{b}" for a, b in ratios],
            "roots_and_ports": {"u": u, "w": w, "P": ports},
            "single_current_compressed_configurations": 3 ** len(edges),
            "source_class_counts": {str(source): len(classes[source]) for source in (0, au, aw, uw)},
            "triple_configurations_checked": checked,
            "positive_triple_counts": positive_triples,
            "nonempty_inside_source_component_records": [
                {"port": port, "component_vertices": [v for v in range(n) if (mask >> v) & 1],
                 "inside_first_source": aw & mask}
                for port, mask in sorted(recorded_components)],
            "scaled_vacuum_partition": z0,
            "integer_remainder_totals": dict(zip(("A", "B", "C"), totals)),
            "normalized_remainders": dict(zip(("A", "B", "C"), map(str, normalized))),
            "direct_spin_slack": str(spin_slack),
            "parity_sectors_checked": len(rows), "parity_rows": rows}


def ht_numerator_polynomial(edges, u, w, ports):
    """Full integer coefficient dictionary in the original t_e variables."""
    groups = ht_subgraphs(edges)
    coefficients = defaultdict(int)
    for sign, sources in numerator_terms(u, w, ports):
        for masks in product(*(groups[source] for source in sources)):
            exponent = tuple(sum((mask >> edge) & 1 for mask in masks)
                             for edge in range(len(edges)))
            coefficients[exponent] += sign
    return {exponent: value for exponent, value in coefficients.items() if value}


def pendant_clone_check():
    edges = ((0, 1), (1, 2), (2, 3), (3, 4), (4, 0))
    u, w, ports = 0, 4, (0, 1, 1)
    clone_ports = (5, 6, 7)
    clone_edges = edges + tuple(zip(ports, clone_ports))
    original = ht_numerator_polynomial(edges, u, w, ports)
    cloned = ht_numerator_polynomial(clone_edges, u, w, clone_ports)
    expected = {exponent + (1, 1, 1): coefficient for exponent, coefficient in original.items()}
    assert cloned == expected
    assert original
    # The exact identity holds with three independent pendant variables.
    return {"base_edges": edges, "u": u, "w": w, "repeated_ports": ports,
            "clone_edges": clone_edges, "clone_ports": clone_ports,
            "nonzero_original_monomials": len(original),
            "nonzero_cloned_monomials": len(cloned),
            "identity": "P_clone(t,s_1,s_2,s_3) = s_1 s_2 s_3 P_original(t)",
            "complete_original_polynomial": [
                {"exponents": exponent, "coefficient": value}
                for exponent, value in sorted(original.items())],
            "all_independent_pendant_exponents_equal_one": True}


def weak_coset_count(n, edges, x, y, ports):
    """Independent binary-subgraph evaluation of peer 2(A_W-C_W)."""
    full = (1 << len(edges)) - 1
    uw = source_of_vertices((x, y))
    a = c = 0
    for first in range(1 << len(edges)):
        boundary = edge_boundary(edges, first)
        if boundary not in (0, uw):
            continue
        complement = full ^ first
        comps = components(n, edges, complement)
        rank = complement.bit_count() - n + len(set(comps))
        assert rank >= 0
        if boundary == 0 and all(comps[y] & (1 << port) for port in ports):
            a += 1 << rank
        if boundary == uw and all(comps[x] & (1 << port) for port in ports):
            c += 1 << rank
    return a, c


def weak_positive_count(n, edges, x, y, ports):
    """Every edge has total current count exactly one: three colors."""
    # The native remainder is used only in its proved distinct-port range.
    # Callers must clone occurrence coincidences before extracting coefficients.
    assert x != y and len(set(ports)) == len(ports)
    assert x not in ports and y not in ports
    tables = component_tables(n, edges)
    au = source_of_vertices((y,) + ports)
    aw = source_of_vertices((x,) + ports)
    uw = source_of_vertices((y, x))
    positive = [0, 0, 0]
    for colors in product(range(3), repeat=len(edges)):
        masks = [0, 0, 0]
        for edge, color in enumerate(colors):
            masks[color] |= 1 << edge
        sources = tuple(edge_boundary(edges, mask) for mask in masks)
        if sources not in ((au, 0, 0), (aw, 0, uw)):
            continue
        a, b, c = positive_factors(masks[0] | masks[1], masks[1] | masks[2],
                                   edges, tables, y, x, ports)
        if sources == (au, 0, 0):
            assert a >= 0
            positive[0] += a
        if sources == (aw, 0, uw):
            assert b >= 0 and c >= 0
            positive[1] += b
            positive[2] += c
    return positive


def weak_graph_checks():
    fixtures = [
        ("seven_edge_distinct_mark_core", 5,
         ((0, 3), (0, 4), (1, 2), (1, 3), (1, 4), (2, 3), (2, 4)),
         0, 1, (2, 3, 4)),
        ("loop_and_parallel_edges", 5,
         ((1, 2), (1, 3), (1, 4), (0, 1), (0, 1), (4, 4)),
         0, 1, (2, 3, 4)),
        ("coincident_roots_zero_slack", 4,
         ((0, 1), (0, 2), (0, 3)),
         0, 0, (1, 2, 3)),
        ("root_port_and_repeated_ports", 3,
         ((0, 1), (1, 2), (2, 0)),
         0, 1, (1, 2, 2)),
    ]
    result = []
    for name, n, edges, x, y, ports in fixtures:
        boundary = edge_boundary(edges, (1 << len(edges)) - 1)
        assert boundary == source_of_vertices((y,) + ports)
        a, c = weak_coset_count(n, edges, x, y, ports)
        if x == y:
            positive = [0, 0, 0]
            positive_certificate = {"method": "Coincident-root identity: the entire slack is zero.",
                                    "three_colorings_checked": 0}
        else:
            needs_clones = len(set(ports)) != len(ports) or x in ports or y in ports
            if needs_clones:
                positive_ports = tuple(range(n, n + len(ports)))
                positive_edges = edges + tuple(zip(ports, positive_ports))
                positive_n = n + len(ports)
                method = "Pendant clone: extract square-free coefficients of all original and pendant edges."
            else:
                positive_ports, positive_edges, positive_n = ports, edges, n
                method = "Native distinct-port three-current representation."
            positive = weak_positive_count(positive_n, positive_edges, x, y, positive_ports)
            positive_certificate = {"method": method, "vertices": positive_n,
                                    "edges": positive_edges, "ports": positive_ports,
                                    "three_colorings_checked": 3 ** len(positive_edges)}
        poly = ht_numerator_polynomial(edges, y, x, ports)
        squarefree = poly.get((1,) * len(edges), 0)
        assert squarefree == 2 * (a - c) == sum(positive)
        assert all(value >= 0 for value in positive)
        result.append({"name": name, "vertices": n, "edges": edges,
                       "x": x, "y": y, "P": ports, "compatible_boundary": boundary,
                       "binary_subgraphs_checked": 1 << len(edges),
                       "positive_certificate": positive_certificate,
                       "coset_A": a, "coset_C": c, "Delta": squarefree,
                       "positive_A_B_C": positive})
    assert any(row["Delta"] > 0 for row in result)
    assert any(row["Delta"] == 0 for row in result)
    assert any(row["positive_A_B_C"][2] > 0 for row in result)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_name("three-current-transport-corners-checks.json"))
    args = parser.parse_args()
    report = {
        "schema": 1,
        "status": "pass",
        "verification_role": "Targeted exact author verification; no nonauthor review claimed.",
        "scope": "One native current fixture, one exact clone polynomial identity, four weak multigraph fixtures; no random search.",
        "compression": {
            "exp_J": "a/b",
            "common_single_edge_scale": "2ab",
            "zero_positive_even_odd_weights": ["2ab", "(a-b)^2", "a^2-b^2"],
            "native_count_cutoff": None,
            "retained_information": "Parity and support of each of three currents, without conditioning away any source sector.",
        },
        "native_three_current_fixture": native_three_current_fixture(),
        "pendant_clone_polynomial": pendant_clone_check(),
        "weak_multigraph_fixtures": weak_graph_checks(),
    }
    args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    native = report["native_three_current_fixture"]
    print(json.dumps({"status": report["status"], "output": str(args.output),
                      "native_triples": native["triple_configurations_checked"],
                      "parity_sectors": native["parity_sectors_checked"],
                      "spin_slack": native["direct_spin_slack"],
                      "weak_Deltas": [row["Delta"] for row in report["weak_multigraph_fixtures"]]},
                     sort_keys=True))


if __name__ == "__main__":
    main()
