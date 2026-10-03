"""Exact geometry/algebra checks; the critical bubble theorem is an external input."""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction as Q
import hashlib
import itertools
import json
import math
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('--write-results', type=Path)
    args = parser.parse_args()
    windows = displacement_checks = kernel_checks = endpoints = 0
    for d in (1, 2, 3):
        for n in range(1, 7):
            points = list(itertools.product(range(n), repeat=d))
            counts = Counter(tuple(x[i]-y[i] for i in range(d)) for x in points for y in points)
            assert sum(counts.values()) == n**(2*d)
            for z, count in counts.items():
                assert count == math.prod(n-abs(a) for a in z)
                weight = Q(count, n**d)
                assert weight == math.prod(Q(n-abs(a), n) for a in z)
                if max(map(abs, z)) <= n//2:
                    assert weight >= Q(1, 2**d)
                displacement_checks += 1
            for rho in (Q(1, 3), Q(2, 3)):
                direct = sum((rho**sum(abs(x[i]-y[i]) for i in range(d)) for x in points for y in points), Q(0))/n**d
                grouped = sum((Q(c, n**d)*rho**sum(map(abs, z)) for z, c in counts.items()), Q(0))
                inner = sum((rho**sum(map(abs, z)) for z in counts if max(map(abs, z)) <= n//2), Q(0))
                assert direct == grouped and grouped >= inner/2**d
                kernel_checks += 1
            windows += 1
    for b in range(2, 64):
        for alpha in (Q(1, 8), Q(1, 4), Q(1, 2), Q(1), Q(2)):
            if b <= 4*alpha:
                continue
            low, high = alpha/(b+alpha), alpha/(b-3*alpha)
            assert 0 < low <= alpha/b <= high < 1
            assert high-low == 4*alpha**2/((b-3*alpha)*(b+alpha))
            assert alpha-b*low == alpha**2/(b+alpha)
            assert b*high-alpha == 3*alpha**2/(b-3*alpha)
            endpoints += 1
    report = {
        'arithmetic': 'Exact integer pair counts and Fraction algebra.',
        'windows': windows, 'displacement_counts': displacement_checks,
        'nonnegative_kernel_rayleigh_checks': kernel_checks,
        'rational_channel_endpoint_checks': endpoints,
        'all_checks_passed': True,
        'scope': 'Geometry and parameter algebra only. The critical bubble divergence/lower bound is the checked external theorem, not certified by these tests.',
        'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    text = json.dumps(report, indent=2)+'\n'
    print(text, end='')
    if args.write_results:
        args.write_results.parent.mkdir(parents=True, exist_ok=True)
        args.write_results.write_text(text)


if __name__ == '__main__':
    main()
