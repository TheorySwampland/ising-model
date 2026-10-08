"""Recompute every six-vertex connected-coset count using Python integers.

Run: uv run verify_core_six.py flow_core_six.csv
This is a separate implementation by the same author, not a nonauthor review.
"""
from __future__ import annotations
import csv
import hashlib
import itertools
import json
import sys
from collections import Counter
from pathlib import Path


def patterns():
    def rec(a):
        if len(a) == 5:
            yield tuple(a)
        else:
            for v in range(max(a) + 2):
                yield from rec(a + [v])
    return list(rec([0]))


def verify(path: Path, n: int = 6):
    edges = list(itertools.combinations(range(n), 2))
    size = 1 << len(edges)
    boundary = [0] * size
    connected = [None] * size
    weight = [0] * size
    for mask in range(size):
        parent = list(range(n))
        def root(x):
            while parent[x] != x:
                x = parent[x]
            return x
        left = mask
        while left:
            bit = left & -left
            u, v = edges[bit.bit_length() - 1]
            parent[root(u)] = root(v)
            boundary[mask] ^= (1 << u) ^ (1 << v)
            left ^= bit
        component = tuple(root(i) for i in range(n))
        connected[mask] = component
        weight[mask] = 1 << (mask.bit_count() - n + len(set(component)))
    expected = {(a, mask) for a in patterns() for mask in range(size)
                if boundary[mask] == ((1 << a[1]) ^ (1 << a[2]) ^ (1 << a[3]) ^ (1 << a[4]))}
    assert len(expected) == 52 * (1 << (len(edges) - n + 1))
    histogram = Counter()
    rank_histogram = Counter()
    count = 0
    with path.open(newline='') as handle:
        for row in csv.DictReader(handle):
            a = tuple(map(int, row['pattern']))
            mask = int(row['graph_mask'])
            key = (a, mask)
            if key not in expected:
                raise AssertionError(f'Duplicate/unexpected record {key}')
            expected.remove(key)
            x, y, b, c, d = a
            xy = (1 << x) ^ (1 << y)
            positive = negative = 0
            first = mask
            while True:
                remaining = mask ^ first
                cc = connected[remaining]
                if boundary[first] == 0 and cc[y] == cc[b] == cc[c] == cc[d]:
                    positive += weight[remaining]
                if boundary[first] == xy and cc[x] == cc[b] == cc[c] == cc[d]:
                    negative += weight[remaining]
                if first == 0:
                    break
                first = (first - 1) & mask
            difference = 2 * (positive - negative)
            assert (positive, negative, difference) == tuple(int(row[k]) for k in ('A', 'C', 'delta'))
            assert difference >= 0
            actual_rank = weight[mask].bit_length() - 1
            assert actual_rank == int(row['rank'])
            histogram[difference] += 1
            rank_histogram[actual_rank] += 1
            count += 1
    assert not expected, f'Missing {len(expected)} cases'
    return {'vertices': n, 'case_count': count, 'negative': 0,
            'zero': histogram[0], 'positive': count - histogram[0],
            'maximum': max(histogram), 'histogram': dict(sorted(histogram.items())),
            'rank_histogram': dict(sorted(rank_histogram.items())),
            'certificate_sha256': hashlib.sha256(path.read_bytes()).hexdigest(),
            'verification': 'Python unbounded-integer complete recomputation; same author'}


if __name__ == '__main__':
    if len(sys.argv) not in (2, 3):
        raise SystemExit('Usage: uv run verify_core_six.py CERTIFICATE.csv [VERTICES]')
    result = verify(Path(sys.argv[1]), int(sys.argv[2]) if len(sys.argv) == 3 else 6)
    print(json.dumps(result, indent=2))
