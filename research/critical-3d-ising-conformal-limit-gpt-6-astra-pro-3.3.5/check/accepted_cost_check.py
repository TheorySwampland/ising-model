"""Exact parity-integrated two-current checks, batch 13. No current cutoff.

Run: uv run --offline python accepted_cost_check.py
All current multiplicities are summed by sinh/cosh identities. Fractions only.
"""
from collections import defaultdict
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path
import time


def submasks(mask):
    s = mask
    while True:
        yield s
        if not s:
            return
        s = (s - 1) & mask


def boundary(mask, edges):
    ans = 0
    for j, (a, b) in enumerate(edges):
        if mask >> j & 1:
            ans ^= (1 << a) | (1 << b)
    return ans


def components(n, edges, mask):
    blocks = [1 << j for j in range(n)]
    for j, (a, b) in enumerate(edges):
        if mask >> j & 1:
            join = blocks[a] | blocks[b]
            for z in range(n):
                if join >> z & 1:
                    blocks[z] = join
    return tuple(blocks)


def graph_data(n, edges, t=F(1, 5)):
    m = len(edges)
    parity = [boundary(b, edges) for b in range(1 << m)]
    comps = [components(n, edges, b) for b in range(1 << m)]
    z = [F(0)] * (1 << n)
    for b in range(1 << m):
        z[parity[b]] += t ** b.bit_count()
    records = defaultdict(list)
    # Per edge states: both even absent/present, first odd, second odd, both odd.
    factors = (1 - t*t, t*t, t, t, t*t)
    for state in product(range(5), repeat=m):
        b1 = b2 = support = 0
        weight = F(1)
        for j, value in enumerate(state):
            weight *= factors[value]
            if value:
                support |= 1 << j
            if value in (2, 4):
                b1 |= 1 << j
            if value in (3, 4):
                b2 |= 1 << j
        records[parity[b1], parity[b2]].append((b1, b2, support, weight))
    for (a, c), rows in records.items():
        assert sum(row[-1] for row in rows) == z[a] * z[c]
    edge_in = {}
    z_squared = {}
    for vertices in range(1 << n):
        mask = sum(1 << j for j, (a, b) in enumerate(edges)
                   if vertices >> a & 1 and vertices >> b & 1)
        edge_in[vertices] = mask
        ze = sum(t ** sub.bit_count() for sub in submasks(mask)
                 if parity[sub] == 0)
        z_squared[vertices] = ze * ze / (1 - t*t) ** mask.bit_count()
    return parity, comps, z, records, edge_in, z_squared


def main():
    began = time.time()
    complete = list(combinations(range(4), 2))
    t = F(1, 5)
    v = 2*t*t/(1-t*t)
    p = v/(1+v)
    report = dict(graphs=0, marked_channels=0, nonzero_separation_channels=0,
                  fixed_parity_separation_laws=0, conditional_edge_cases=0,
                  accepted_record_equalities=0, diagonal_partner_channels=0)
    weights = (1, 2, 3, 4)
    for graph in range(1 << len(complete)):
        edges = [e for j, e in enumerate(complete) if graph >> j & 1]
        m, n, full = len(edges), 4, 15
        parity, comps, z, rows, edge_in, z2 = graph_data(n, edges, t)
        report['graphs'] += 1
        fnum = [sum(weights[a] * z[(1 << x) ^ (1 << a)]
                    for a in range(n)) for x in range(n)]
        qs = []
        for x in range(n):
            q = defaultdict(F)
            for a in range(n):
                A = (1 << x) ^ (1 << a)
                for b1, b2, support, mass in rows[A, 0]:
                    K = comps[support][x]
                    local = edge_in[K]
                    record = (a, K, b1 & local, b2 & local, support & local)
                    q[record] += weights[a] * mass / (fnum[x] * z[0])
            assert sum(q.values()) == 1
            qs.append(q)
        for x, a, y, b in product(range(n), repeat=4):
            report['marked_channels'] += 1
            A, C = (1 << x) ^ (1 << a), (1 << y) ^ (1 << b)
            conditioned = defaultdict(lambda: defaultdict(F))
            physical = defaultdict(F)
            for b1, b2, support, mass in rows[A, C]:
                K, L = comps[support][x], comps[support][y]
                if K == L:
                    continue
                totalodd = b1 ^ b2
                assert comps[totalodd][x] == comps[totalodd][a]
                assert comps[totalodd][y] == comps[totalodd][b]
                assert comps[totalodd][x] != comps[totalodd][y]
                even = support & ~totalodd
                conditioned[totalodd][even] += mass
                ek, el = edge_in[K], edge_in[L]
                rx = (a, K, b1 & ek, b2 & ek, support & ek)
                # Physical color swap in the second component.
                ry = (b, L, b2 & el, b1 & el, support & el)
                physical[rx, ry] += weights[a]*weights[b]*mass/(fnum[x]*fnum[y])
            if not conditioned:
                continue
            report['nonzero_separation_channels'] += 1
            if a == x or b == y:
                report['diagonal_partner_channels'] += 1
            for B, actual in conditioned.items():
                other = ((1 << m) - 1) ^ B
                expected = {}
                for omega in submasks(other):
                    cf = comps[B | omega]
                    if cf[x] != cf[y]:
                        expected[omega] = 2 ** len(set(cf)) * v ** omega.bit_count()
                assert set(actual) == set(expected)
                a0, e0 = sum(actual.values()), sum(expected.values())
                assert all(actual[o] * e0 == expected[o] * a0 for o in actual)
                report['fixed_parity_separation_laws'] += 1
                for j in range(m):
                    bit = 1 << j
                    if B & bit:
                        continue
                    for om in submasks(other ^ bit):
                        shut = expected.get(om, F(0))
                        opened = expected.get(om | bit, F(0))
                        if not shut and not opened:
                            continue
                        assert shut > 0
                        prob = opened/(shut+opened)
                        ce = comps[B | om]
                        u, w = edges[j]
                        if not opened:
                            assert prob == 0
                        elif ce[u] == ce[w]:
                            assert prob == v/(1+v)
                        else:
                            assert prob == v/(2+v)
                        assert prob <= p
                        report['conditional_edge_cases'] += 1
            for (rx, ry), physical_mass in physical.items():
                K, L = rx[1], ry[1]
                assert not K & L
                w_squared = z2[full] * z2[full ^ (K | L)] / (z2[full ^ K]*z2[full ^ L])
                product_mass = qs[x][rx] * qs[y][ry] * w_squared
                assert product_mass == physical_mass
                report['accepted_record_equalities'] += 1
            # Also rule out any product-record channel omitted by physical enumeration.
            for rx, mx in qs[x].items():
                if rx[0] != a:
                    continue
                for ry, my in qs[y].items():
                    if ry[0] == b and not rx[1] & ry[1]:
                        assert (rx, ry) in physical

    ladder = []
    for length in range(2, 6):
        edges = [(row*length+j, row*length+j+1)
                 for row in range(2) for j in range(length-1)]
        edges += [(j, length+j) for j in range(length)]
        odd = (1 << (2*(length-1))) - 1
        fk = F(0)
        separated = F(0)
        for rungs in range(1 << length):
            support = odd | (rungs << (2*(length-1)))
            blocks = components(2*length, edges, support)
            mass = 2 ** len(set(blocks)) * v ** rungs.bit_count()
            fk += mass
            if blocks[0] != blocks[length]:
                separated += mass
                assert rungs == 0
        assert separated/fk == 2/(1+(1+v)**length)
        ze = sum(t**s.bit_count() for s in range(1 << len(edges))
                 if boundary(s, edges) == 0)
        w2 = ze*ze/(1-t*t)**length
        assert w2 >= 1/(1-t*t)**length
        ladder.append(dict(length=length, even_component_size=1,
                           fk_separation_probability=str(separated/fk),
                           W_squared=str(w2)))
    pcrit, s = F(3, 16), F(16, 15)
    a = 1-pcrit+pcrit*s
    q = a**5/s
    assert q == F(52301766015, 52428800000) and q <= F(499, 500)
    for N in range(1, 1001):
        energy = F(N**3+12*N*N+29*N+6, 8*N*(N+1)**2*(N+2)**2)
        gap = F((N-1)**2*(5*N+14), 24*N*(N+1)**2*(N+2)**2)
        assert F(1, 3*N*(N+1))-energy == gap
    report.update(status='PASS', arithmetic='exact fractions; all counts analytically integrated',
                  tanh_beta=str(t), source_weights=list(weights), ladder=ladder,
                  branch_q=str(q), flow_polynomial_integer_checks=1000,
                  elapsed_seconds=round(time.time()-began, 3),
                  limitations='Finite law and normalization calibration; no critical asymptotic estimate.',
                  script_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
    target = Path(__file__).with_suffix('.json')
    target.write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
