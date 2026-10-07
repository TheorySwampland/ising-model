"""Exact random-current localization check by independent spin enumeration.

Vertices 0,1,2,3 are a,b,c,d and vertex 4 is z.  Edge tuples give
(u,v,P,Q), where exp(K_uv)=P/Q >= 1.  No current enumeration is used.
"""
from __future__ import annotations

from functools import cache
from itertools import combinations
from math import prod
import argparse
import json
import random


def audit(n: int, edges: list[tuple[int, int, int, int]]) -> dict:
    assert n >= 5
    assert all(0 <= u < v < n and p >= q > 0 for u, v, p, q in edges)
    full = (1 << n) - 1
    source_1, source_2, terminals = 3, 12, 31

    @cache
    def induced(mask):
        return tuple(e for e in edges if (mask >> e[0]) & (mask >> e[1]) & 1)

    @cache
    def z_scaled(mask, sources):
        # Z_S = 2^(-|V|) sum_sigma sigma_S prod_e q_e^(sigma_u sigma_v).
        # Multiplication by prod_e 2P_eQ_e gives this integer expression.
        if sources.bit_count() % 2:
            return 0
        vertices = [i for i in range(n) if mask >> i & 1]
        ee = induced(mask)
        total = 0
        for bits in range(1 << len(vertices)):
            minus = sum((1 << v) for j, v in enumerate(vertices) if bits >> j & 1)
            weight = prod(q*q if ((minus >> u) ^ (minus >> v)) & 1 else p*p
                          for u, v, p, q in ee)
            total += (-1 if (minus & sources).bit_count() % 2 else 1) * weight
        shift = len(ee) - len(vertices)
        if shift >= 0:
            return total << shift
        assert total % (1 << -shift) == 0
        return total >> -shift

    @cache
    def h(mask):
        return z_scaled(mask, source_1 & mask) * z_scaled(mask, source_2 & mask)

    @cache
    def cross_square(left, right):
        return prod((2*p*q)**2 for u, v, p, q in edges
                    if ((left >> u & 1) and (right >> v & 1))
                    or ((right >> u & 1) and (left >> v & 1)))

    @cache
    def connected(mask):
        """Weight of pairs whose entire induced union is connected."""
        if not mask:
            return 0
        if (source_1 & mask).bit_count() % 2 or (source_2 & mask).bit_count() % 2:
            return 0
        total = h(mask)
        root = mask & -mask
        sub = (mask - 1) & mask
        while sub:
            if sub & root:
                rest = mask ^ sub
                total -= connected(sub) * h(rest) * cross_square(sub, rest)
            sub = (sub - 1) & mask
        assert total >= 0
        return total

    event_num = 0
    extra = full ^ terminals
    sub = extra
    while True:
        component = terminals | sub
        rest = full ^ component
        event_num += connected(component) * h(rest) * cross_square(component, rest)
        if sub == 0:
            break
        sub = (sub - 1) & extra

    def partition_weight(blocks):
        result = prod(h(b) for b in blocks)
        for left, right in combinations(blocks, 2):
            result *= cross_square(left, right)
        return result

    if n == 5:
        five_term = (h(full) - partition_weight((3, 28))
                     - partition_weight((19, 12)) - partition_weight((15, 16))
                     + 2 * partition_weight((3, 12, 16)))
        assert five_term == event_num

    z0 = z_scaled(full, 0)
    zij = [z_scaled(full, (1 << i) | 16) for i in range(4)]
    lhs, rhs = event_num * z0*z0, prod(zij)
    return dict(n=n, edges=edges, z0=z0, zi_z=zij, event_num=event_num,
                lhs=lhs, rhs=rhs, difference=lhs-rhs,
                ratio=float(lhs / rhs) if rhs else None)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--n', type=int, default=5)
    parser.add_argument('--count', type=int, default=1000)
    parser.add_argument('--seed', type=int, default=1908)
    parser.add_argument('--input')
    parser.add_argument('--topology-q', help='Exhaust all simple graphs, with exp(K)=P/Q on present edges.')
    args = parser.parse_args()
    if args.input:
        obj = json.loads(args.input)
        print(json.dumps(audit(obj['n'], [tuple(e) for e in obj['edges']]), indent=2))
        return
    if args.topology_q:
        p, q = map(int, args.topology_q.split('/'))
        possible = list(combinations(range(args.n), 2))
        assert len(possible) <= 15
        counts = dict(zero_rhs=0, equality=0, strict=0, violation=0)
        for support in range(1 << len(possible)):
            edges = [(u, v, p, q) for j, (u, v) in enumerate(possible) if support >> j & 1]
            result = audit(args.n, edges)
            if not result['rhs']:
                counts['zero_rhs'] += 1
            elif result['difference'] == 0:
                counts['equality'] += 1
            elif result['difference'] > 0:
                counts['strict'] += 1
            else:
                counts['violation'] += 1
                print(json.dumps(result, indent=2))
                return
        print(json.dumps(dict(n=args.n, q=args.topology_q, counts=counts), indent=2))
        return
    rng = random.Random(args.seed)
    best = None
    choices = [(1, 1), (1, 1), (11, 10), (5, 4), (3, 2), (2, 1), (3, 1), (10, 1)]
    for trial in range(args.count):
        ee = [(u, v, *rng.choice(choices)) for u, v in combinations(range(args.n), 2)]
        ee = [e for e in ee if e[2] != e[3]]
        result = audit(args.n, ee)
        if result['rhs'] and (best is None or result['ratio'] < best['ratio']):
            best = result
        if result['difference'] < 0:
            print(json.dumps(dict(trial=trial, result=result), indent=2))
            return
    print(json.dumps(dict(count=args.count, seed=args.seed, best=best), indent=2))


if __name__ == '__main__':
    main()
