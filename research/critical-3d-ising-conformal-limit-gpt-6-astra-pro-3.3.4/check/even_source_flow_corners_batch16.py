"""Exact checks for FC: corner flows, binary cosets, and bounded screens.

Run with uv run python even_source_flow_corners_batch16.py.  The C++ component
is compiled into a temporary directory.  No result file is trusted or edited.
No finite screen below is asserted to prove the general source Harnack bound.
"""
from collections import Counter
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory


def terms(labels=(0, 1, 2, 3, 4)):
    x, y, b, c, d = labels
    return [(1, ((), (y, b), (c, d))),
            (1, ((), (y, c), (b, d))),
            (1, ((), (y, d), (b, c))),
            (-1, ((), (), (y, b, c, d))),
            (-1, ((x, y), (x, b), (c, d))),
            (-1, ((x, y), (x, c), (b, d))),
            (-1, ((x, y), (x, d), (b, c))),
            (1, ((x, y), (), (x, b, c, d)))]


def source_mask(vertices):
    mask = 0
    for vertex in vertices:
        mask ^= 1 << vertex
    return mask


def boundary(edges):
    mask = 0
    for u, v in edges:
        mask ^= (1 << u) ^ (1 << v)
    return mask


def components(n, edges):
    parent = list(range(n))

    def root(v):
        while v != parent[v]:
            v = parent[v]
        return v

    for u, v in edges:
        parent[root(u)] = root(v)
    roots = sorted({root(v) for v in range(n)})
    component = [roots.index(root(v)) for v in range(n)]
    rank = len(edges) - n + len(roots)
    assert rank >= 0
    return component, rank


def charge(sources):
    code = 0
    for color, vertices in enumerate(sources, 1):
        for vertex in vertices:
            code ^= color << (2 * vertex)
    return code


def flow_counts(edges):
    counts = {0: 1}
    for u, v in edges:
        nxt = Counter()
        for color in (1, 2, 3):
            shift = (color << (2 * u)) ^ (color << (2 * v))
            for old, number in counts.items():
                nxt[old ^ shift] += number
        counts = dict(nxt)
    return counts


def flow_gap(edges, labels=(0, 1, 2, 3, 4)):
    counts = flow_counts(edges)
    summands = [sign * counts.get(charge(src), 0)
                for sign, src in terms(labels)]
    return sum(summands), summands


def corner_by_flow(n, edges, parity, corner, labels):
    strong = [edge for i, edge in enumerate(edges) if corner >> i & 1]
    component, rank = components(n, strong)
    weak = [(component[u], component[v]) for i, (u, v) in enumerate(edges)
            if parity >> i & 1 and not corner >> i & 1]
    marked = tuple(component[v] for v in labels)
    assert boundary(weak) == source_mask(marked[1:])
    value, _ = flow_gap(weak, marked)
    return 4 ** rank * value, (max(component) + 1, weak, marked)


def binary_coset_gap(n, edges, labels):
    x, y, b, c, d = labels
    assert boundary(edges) == source_mask((y, b, c, d))
    positive = negative = 0
    for mask in range(1 << len(edges)):
        first = [edge for i, edge in enumerate(edges) if mask >> i & 1]
        parity = boundary(first)
        if parity not in (0, source_mask((x, y))):
            continue
        remaining = [edge for i, edge in enumerate(edges)
                     if not mask >> i & 1]
        component, rank = components(n, remaining)
        if parity == 0 and len({component[v] for v in (y, b, c, d)}) == 1:
            positive += 2 ** rank
        if parity == source_mask((x, y)) and len({component[v] for v in (x, b, c, d)}) == 1:
            negative += 2 ** rank
    return 2 * (positive - negative), positive, negative


def ht_polynomial(n, edges, labels):
    """Independent tuple-exponent expansion, not the earlier base-four code."""
    sources = {}
    for mask in range(1 << len(edges)):
        selected = [edge for i, edge in enumerate(edges) if mask >> i & 1]
        sources.setdefault(boundary(selected), []).append(
            tuple(mask >> i & 1 for i in range(len(edges))))
    polynomial = Counter()
    for sign, triple in terms(labels):
        lists = [sources.get(source_mask(src), []) for src in triple]
        for a, b, c in product(*lists):
            exponent = tuple(u + v + w for u, v, w in zip(a, b, c))
            polynomial[exponent] += sign
    return {exponent: coefficient for exponent, coefficient in polynomial.items()
            if coefficient}


def corner_calibration():
    cycle5 = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)]
    double_triangle = [(0, 1), (1, 2), (2, 0), (2, 3), (3, 4), (4, 2)]
    complete4 = [(u, v) for u in range(4) for v in range(u + 1, 4)]
    cycle4 = [(0, 1), (1, 2), (2, 3), (3, 0)]
    fixtures = [(5, cycle5, (0, 1, 2, 3, 4)),
                (5, double_triangle, (0, 1, 2, 3, 4)),
                (4, complete4, (0, 1, 2, 2, 3)),
                (4, cycle4, (0, 1, 0, 2, 3)),
                (4, cycle4, (0, 1, 1, 2, 3)),
                (4, cycle4, (0, 0, 1, 2, 3))]
    records = []
    for n, edges, labels in fixtures:
        polynomial = ht_polynomial(n, edges, labels)
        grouped = {}
        for exponent, coefficient in polynomial.items():
            parity = sum((value & 1) << i for i, value in enumerate(exponent))
            square = sum((value >> 1) << i for i, value in enumerate(exponent))
            grouped.setdefault(parity, Counter())[square] += coefficient
        checked = 0
        weak_loops = strong_cycles = merged_marks = 0
        values = []
        for parity in range(1 << len(edges)):
            p_edges = [edge for i, edge in enumerate(edges) if parity >> i & 1]
            if boundary(p_edges) != source_mask(labels[1:]):
                continue
            for corner in range(1 << len(edges)):
                expected = sum(coefficient for square, coefficient in grouped.get(parity, {}).items()
                               if square & corner == square)
                actual, quotient = corner_by_flow(n, edges, parity, corner, labels)
                qn, weak, marked = quotient
                coset, _, _ = binary_coset_gap(qn, weak, marked)
                assert expected == actual, (n, edges, labels, parity, corner, expected, actual)
                _, strong_rank = components(n, [edge for i, edge in enumerate(edges) if corner >> i & 1])
                assert actual == (4 ** strong_rank) * coset
                weak_loops += any(u == v for u, v in weak)
                strong_cycles += strong_rank > 0
                merged_marks += len(set(marked)) < len(set(labels))
                if all(u != v for u, v in weak):
                    _, weak_rank = components(qn, weak)
                    if weak_rank == 0:
                        assert coset in (0, 2)
                checked += 1
                values.append(actual)
        records.append(dict(vertices=n, edges=edges, labels=labels,
                            corners=checked, weak_loop_corners=weak_loops,
                            strong_cycle_corners=strong_cycles,
                            merged_mark_corners=merged_marks,
                            ordered_values_sha256=sha256(json.dumps(values, separators=(',', ':')).encode()).hexdigest()))
    return records


def obstruction_calibration():
    wrong = [(0, 4), (1, 2), (1, 3)]
    wrong_gap, wrong_summands = flow_gap(wrong)
    assert boundary(wrong) != source_mask((1, 2, 3, 4)) and wrong_gap == -2
    restricted_edges = [(0, 5), (5, 1), (0, 2), (3, 4)]
    assert boundary(restricted_edges) == source_mask((1, 2, 3, 4))
    counts = Counter()
    for colors in product((1, 2, 3), repeat=len(restricted_edges)):
        if not (colors[0] != colors[2] and colors[2] != colors[3]):
            continue
        code = 0
        for (u, v), color in zip(restricted_edges, colors):
            code ^= (color << (2 * u)) ^ (color << (2 * v))
        counts[code] += 1
    restricted_summands = [sign * counts.get(charge(src), 0) for sign, src in terms()]
    assert restricted_summands == [0, 0, 0, 0, -1, 0, 0, 0]
    unrestricted_gap, unrestricted_summands = flow_gap(restricted_edges)
    assert unrestricted_gap == 0
    theta = [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (5, 1), (0, 6), (6, 1)]
    theta_gap, theta_summands = flow_gap(theta)
    coset, positive, negative = binary_coset_gap(7, theta, (0, 1, 2, 3, 4))
    assert theta_gap == coset == 0 and positive == negative == 7
    return dict(wrong_boundary=dict(edges=wrong, boundary=boundary(wrong), signed_counts=wrong_summands),
                restricted=dict(edges=restricted_edges, unequal_edge_pairs=[[0, 2], [2, 3]],
                                signed_counts=restricted_summands,
                                unrestricted_signed_counts=unrestricted_summands),
                theta=dict(edges=theta, signed_counts=theta_summands,
                           positive_weight=positive, negative_weight=negative,
                           single_path_preimage_weight=6, empty_first_color_weight=4))


def main():
    records = corner_calibration()
    obstructions = obstruction_calibration()
    source = Path(__file__).with_suffix('.cpp')
    screens = []
    with TemporaryDirectory(prefix='ising-fc16-') as directory:
        binary = str(Path(directory) / 'screen')
        subprocess.run(['g++', '-O3', '-std=c++17', '-Wall', '-Wextra', str(source), '-o', binary], check=True)
        for n in (7, 8):
            output = subprocess.check_output([binary, str(n)])
            record = json.loads(output)
            assert record['graphs'] == 2 ** ((n - 1) * (n - 2) // 2)
            assert record['positive'] + record['zero'] + record['negative'] == record['graphs']
            assert sum(number for _, number in record['histogram']) == record['graphs']
            histogram = record.pop('histogram')
            record['distinct_values'] = len(histogram)
            record['histogram_sha256'] = sha256(json.dumps(histogram, separators=(',', ':')).encode()).hexdigest()
            screens.append(record)
    print(json.dumps(dict(schema='even-source-flow-corners-batch16-v1',
                         corner_calibrations=records,
                         corner_calibration_total=sum(record['corners'] for record in records),
                         obstructions=obstructions,
                         square_free_screens=screens), indent=2))


if __name__ == '__main__':
    main()
