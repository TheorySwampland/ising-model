"""Complete small-kernel certificate for the batch-17 source-flow reduction.

Run with uv run python even_source_low_rank_batch17.py.
The program computes all 52 marked-coincidence patterns on every compatible
simple five-vertex graph.  Two separate exact algorithms must agree in every
case.  The output includes every case, not only a histogram or a saved digest.
The analytic reductions in the companion manuscript extend this finite
certificate to arbitrary weak multigraphs of cycle rank at most three.

This program neither imports nor reruns either older large graph screen.
All counts, differences, and normalizations are signed Python integers.
"""

from collections import Counter
from itertools import combinations
import json


def source_mask(vertices):
    value = 0
    for vertex in vertices:
        value ^= 1 << vertex
    return value


def boundary(edges):
    value = 0
    for u, v in edges:
        value ^= (1 << u) ^ (1 << v)
    return value


def eight_terms(labels):
    x, y, b, c, d = labels
    return [
        (1, ((), (y, b), (c, d))),
        (1, ((), (y, c), (b, d))),
        (1, ((), (y, d), (b, c))),
        (-1, ((), (), (y, b, c, d))),
        (-1, ((x, y), (x, b), (c, d))),
        (-1, ((x, y), (x, c), (b, d))),
        (-1, ((x, y), (x, d), (b, c))),
        (1, ((x, y), (), (x, b, c, d))),
    ]


def vector_charge(source_triple):
    value = 0
    for color, vertices in enumerate(source_triple, start=1):
        for vertex in vertices:
            value ^= color << (2 * vertex)
    return value


def group_flows(edges):
    """Independent edge-by-edge convolution in (F_2^2)^V."""
    distribution = {0: 1}
    for u, v in edges:
        updated = {}
        for color in (1, 2, 3):
            shift = (color << (2 * u)) ^ (color << (2 * v))
            for old, multiplicity in distribution.items():
                new = old ^ shift
                updated[new] = updated.get(new, 0) + multiplicity
        distribution = updated
    assert sum(distribution.values()) == 3 ** len(edges)
    return distribution


def flow_difference(edges, labels, precomputed=None):
    distribution = group_flows(edges) if precomputed is None else precomputed
    summands = [
        sign * distribution.get(vector_charge(sources), 0)
        for sign, sources in eight_terms(labels)
    ]
    return sum(summands), summands


def connected_components(n, edges):
    parent = list(range(n))

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    for u, v in edges:
        ru, rv = find(u), find(v)
        if ru != rv:
            parent[ru] = rv
    component = [find(v) for v in range(n)]
    rank = len(edges) - n + len(set(component))
    assert rank >= 0
    return component, rank


def connected_cosets(n, edges, labels):
    """Separate subset/DSU algorithm for the two sums in FC10."""
    x, y, b, c, d = labels
    assert boundary(edges) == source_mask((y, b, c, d))
    target = source_mask((x, y))
    positive = negative = 0
    for mask in range(1 << len(edges)):
        first = []
        remainder = []
        for index, edge in enumerate(edges):
            (first if mask >> index & 1 else remainder).append(edge)
        first_boundary = boundary(first)
        if first_boundary not in (0, target):
            continue
        component, rank = connected_components(n, remainder)
        weight = 1 << rank
        if first_boundary == 0 and len({component[v] for v in (y, b, c, d)}) == 1:
            positive += weight
        if first_boundary == target and len({component[v] for v in (x, b, c, d)}) == 1:
            negative += weight
    return positive, negative


def marked_patterns(length=5):
    """Restricted-growth strings: each set partition appears exactly once."""
    def extend(prefix):
        if len(prefix) == length:
            yield tuple(prefix)
        else:
            for value in range(max(prefix) + 2):
                yield from extend(prefix + [value])
    yield from extend([0])


def exact_case(n, edges, labels):
    value, summands = flow_difference(edges, labels)
    positive, negative = connected_cosets(n, edges, labels)
    assert value == 2 * (positive - negative)
    return dict(vertices=n, edges=edges, labels=labels, flow=value,
                A=positive, C=negative, signed_terms=summands)


def contract_vertices(n, edges, labels, u, v):
    """Identify endpoints; callers explicitly remove contracted bundle edges."""
    representative = [u if z == v else z for z in range(n)]
    surviving = sorted(set(representative))
    relabel = {old: i for i, old in enumerate(surviving)}
    image = [relabel[representative[z]] for z in range(n)]
    return (len(surviving),
            [(image[a], image[b]) for a, b in edges],
            tuple(image[z] for z in labels))


def reduction_calibrations():
    labels = (0, 1, 2, 3, 4)
    tree = [(5, 0), (0, 2), (5, 1), (5, 3), (5, 4)]
    original = exact_case(6, tree, labels)
    assert (original["A"], original["C"], original["flow"]) == (1, 0, 2)

    # A strict bridge comparison: C grows, A and every cycle weight are kept.
    bridge_records = []
    for extra, n in [([], 6), ([(5, 6), (6, 7), (7, 5)], 8)]:
        edges = tree + extra
        before = exact_case(n, edges, labels)
        after_graph = contract_vertices(n, edges[1:], labels, 5, 0)
        after = exact_case(*after_graph)
        assert before["A"] == after["A"]
        assert before["C"] < after["C"]
        assert before["flow"] > after["flow"] == 0
        bridge_records.append(dict(before=before, after=after))

    # A series subdivision at an unmarked vertex does not change the flow.
    subdivided = [(5, 0), (0, 2), (5, 1), (5, 6), (6, 3), (5, 4)]
    series = exact_case(7, subdivided, labels)
    assert series["flow"] == original["flow"]

    loop_records = []
    for number in (1, 2, 3):
        augmented = exact_case(6, tree + [(5, 5)] * number, labels)
        assert augmented["flow"] == 3 ** number * original["flow"]
        loop_records.append(augmented)

    parallel_records = []
    # Even bundles added between y and b preserve the compatible boundary.
    for number in (2, 4, 6):
        full = exact_case(6, tree + [(1, 2)] * number, labels)
        contracted = exact_case(*contract_vertices(6, tree, labels, 1, 2))
        coefficient = (3 ** number - 1) // 4
        assert 4 * coefficient == 3 ** number - 1
        assert full["flow"] == original["flow"] + coefficient * contracted["flow"]
        assert contracted["flow"] == 2
        parallel_records.append(dict(parity="even", multiplicity=number,
                                     coefficient=coefficient, full=full,
                                     deleted=original, contracted=contracted))
    # Odd bundles replace one edge in a subdivided y arm.
    outside = [(5, 0), (0, 2), (6, 1), (5, 3), (5, 4)]
    single = exact_case(7, outside + [(5, 6)], labels)
    contracted = exact_case(*contract_vertices(7, outside, labels, 5, 6))
    for number in (1, 3, 5):
        full = exact_case(7, outside + [(5, 6)] * number, labels)
        coefficient = (3 ** number - 3) // 4
        assert 4 * coefficient == 3 ** number - 3
        assert full["flow"] == single["flow"] + coefficient * contracted["flow"]
        assert contracted["flow"] == 2
        parallel_records.append(dict(parity="odd", multiplicity=number,
                                     coefficient=coefficient, full=full,
                                     single=single, contracted=contracted))

    # Permanent signed-arithmetic calibration, deliberately outside compatibility.
    wrong_edges = [(0, 4), (1, 2), (1, 3)]
    wrong_value, wrong_terms = flow_difference(wrong_edges, labels)
    assert boundary(wrong_edges) != source_mask(labels[1:])
    assert wrong_value == -2 and wrong_terms == [0, 0, 0, 0, -1, -1, 0, 0]
    return dict(positive=original, strict_bridge=bridge_records, series=series,
                loops=loop_records, parallel=parallel_records,
                wrong_boundary=dict(edges=wrong_edges, labels=labels,
                                    value=wrong_value, signed_terms=wrong_terms))


def complete_five_vertex_certificate():
    all_edges = list(combinations(range(5), 2))
    graphs = []
    for mask in range(1 << len(all_edges)):
        edges = [edge for index, edge in enumerate(all_edges) if mask >> index & 1]
        graphs.append((mask, edges, boundary(edges), group_flows(edges)))
    patterns = list(marked_patterns())
    assert len(patterns) == len(set(patterns)) == 52
    histogram = Counter()
    records = []
    for labels in patterns:
        required = source_mask(labels[1:])
        cases = []
        for mask, edges, degree_boundary, distribution in graphs:
            if degree_boundary != required:
                continue
            value, _ = flow_difference(edges, labels, distribution)
            positive, negative = connected_cosets(5, edges, labels)
            assert value == 2 * (positive - negative), (labels, mask, value, positive, negative)
            assert value >= 0, (labels, mask, value, positive, negative)
            histogram[value] += 1
            cases.append([mask, value, positive, negative])
        assert len(cases) == 64
        records.append(dict(labels=labels, cases=cases))
    assert sum(histogram.values()) == 3328
    assert histogram[0] == 1774
    assert max(histogram) == 54
    return dict(vertices=5, ordered_possible_edges=all_edges,
                pattern_count=len(patterns), compatible_graphs_per_pattern=64,
                case_count=sum(histogram.values()), zero=histogram[0],
                positive=sum(count for value, count in histogram.items() if value > 0),
                negative=sum(count for value, count in histogram.items() if value < 0),
                histogram=sorted(histogram.items()),
                case_columns=["graph_edge_mask", "flow_Delta", "A", "C"],
                complete_cases=records)


def main():
    calibrations = reduction_calibrations()
    certificate = complete_five_vertex_certificate()
    print(json.dumps(dict(schema="even-source-low-rank-batch17-v1",
                          algorithms=["F2-squared edge convolution", "binary cosets with DSU connectivity"],
                          calibrations=calibrations, certificate=certificate),
                     separators=(",", ":"), sort_keys=True))


if __name__ == "__main__":
    main()
