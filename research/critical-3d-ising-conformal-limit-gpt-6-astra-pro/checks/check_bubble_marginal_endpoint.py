"""Exact regressions for the conditional bubble-marginal endpoint proof.

Run: uv run --offline python checks/check_bubble_marginal_endpoint.py --output <path>
No critical simulation or floating-point acceptance test is used. Selected total
current fibers are checked exactly, separately from untruncated single-current
support laws, whose zero/positive-even/odd edge masses are summed analytically.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from fractions import Fraction as F
import hashlib
from itertools import product
import json
from pathlib import Path


def need(ok: bool, text: str) -> None:
    if not ok:
        raise AssertionError(text)


def components(n: int, edges: list[tuple[int, int]], occupied: int) -> tuple[int, ...]:
    parent = list(range(n))
    def root(v: int) -> int:
        while parent[v] != v:
            v = parent[v]
        return v
    for j, (a, b) in enumerate(edges):
        if occupied >> j & 1:
            parent[root(a)] = root(b)
    blocks: dict[int, int] = defaultdict(int)
    for a in range(n):
        blocks[root(a)] |= 1 << a
    return tuple(sorted(blocks.values()))


def boundary_table(edges: list[tuple[int, int]]) -> list[int]:
    out = [0] * (1 << len(edges))
    for mask in range(1, len(out)):
        bit = mask & -mask
        a, b = edges[bit.bit_length()-1]
        out[mask] = out[mask ^ bit] ^ (1 << a) ^ (1 << b)
    return out


def constrained_switch() -> dict:
    # Abstract inner vertices {0,1}; insertion 2; far endpoint 4.
    original = [(0,1), (1,2), (2,3), (3,4), (1,3), (0,2), (2,4)]
    source_old, source_new, source_toggle = (1<<0)^(1<<4), (1<<0)^(1<<2), (1<<2)^(1<<4)
    totals = allocations = good_fibers = good_constructions = ordinary_counts = 0
    bad_unrestricted = None
    for multiplicities in product(range(3), repeat=len(original)):
        links = [edge for edge, count in zip(original, multiplicities) for _ in range(count)]
        if not links:
            continue
        boundary = boundary_table(links)
        all_links = (1 << len(links)) - 1
        if boundary[all_links] != source_old:
            continue
        totals += 1
        inner = sum(1<<j for j, (a,b) in enumerate(links) if a<=1 and b<=1)
        outer = sum(1<<j for j, (a,b) in enumerate(links) if a>=3 and b>=3)
        target = [mask for mask, bd in enumerate(boundary) if bd == source_new]
        root_total = next(c for c in components(5, links, all_links) if c & 1)
        source = [mask for mask, bd in enumerate(boundary) if bd == source_old]
        need((len(source) if root_total & (1<<2) else 0) == len(target), 'ordinary insertion count')
        ordinary_counts += 1
        choices = [k for k, bd in enumerate(boundary)
                   if bd == source_toggle and not k & inner and k & outer == outer]
        unrestricted = [k for k, bd in enumerate(boundary) if bd == source_toggle and not k & inner]
        if unrestricted:
            wrong = unrestricted[0]
            if wrong & outer != outer and source:
                old = source[0]
                new = old ^ wrong
                if old & outer != (all_links ^ new) & outer and bad_unrestricted is None:
                    bad_unrestricted = {'multiplicities': multiplicities, 'old_red': old,
                                        'wrong_toggle': wrong, 'outer': outer}
        if not choices:
            continue
        good_fibers += 1
        k = choices[0]
        left, right = Counter(), Counter()
        for red in source:
            blue_new = all_links ^ (red ^ k)
            need(boundary[red ^ k] == source_new, 'switched boundary')
            need((red ^ k) & inner == red & inner, 'inner preservation')
            need(blue_new & outer == red & outer, 'outer role exchange')
            need((red ^ k) ^ k == red, 'switch inverse')
            left[(red & inner, red & outer)] += 1
            allocations += 1
        for red in target:
            right[(red & inner, (all_links ^ red) & outer)] += 1
            red_blocks = components(5, links, red)
            blue = all_links ^ red
            blue_blocks = components(5, links, blue)
            # Strong finite separator condition used only to test the construction.
            no_red_cross = not any(c & 0b00111 and c & 0b11000 for c in red_blocks)
            no_blue_cross = not any(c & 0b00011 and c & 0b11100 for c in blue_blocks)
            if no_red_cross and no_blue_cross:
                selected_red = 0
                selected_blue = 0
                red_vertices = sum((c for c in red_blocks if c & 0b11000), 0)
                blue_vertices = sum((c for c in blue_blocks if c & 0b11100), 0)
                for j, (a,b) in enumerate(links):
                    if red >> j & 1 and red_vertices >> a & 1:
                        selected_red |= 1 << j
                    if blue >> j & 1 and blue_vertices >> a & 1:
                        selected_blue |= 1 << j
                built = selected_red | selected_blue
                need(boundary[built] == source_toggle, 'component construction boundary')
                need(not built & inner and built & outer == outer, 'component construction regions')
                good_constructions += 1
        need(left == right, 'complete inner/outer allocation signature')
    need(bad_unrestricted is not None, 'unrestricted-toggle negative control must fail')
    need(good_constructions > 0, 'construction control nonempty')
    return {'total_multigraphs': totals, 'ordinary_insertion_fibers': ordinary_counts,
            'constrained_fibers': good_fibers, 'switched_allocations': allocations,
            'component_constructions': good_constructions,
            'rejected_unrestricted_toggle': bad_unrestricted}


def exact_current_model(name: str, n: int, edges: list[tuple[int,int]], ds: list[int]) -> dict:
    # exp(-K_e)=1/d_e.  Exact three-state weights have common denominator 2*d_e.
    weights = [(2*d, (d-1)**2, d*d-1) for d in ds]
    spin_z = 0
    spin_pair = [[0]*n for _ in range(n)]
    for values in product((-1,1), repeat=n):
        weight = 1
        for (a,b), d in zip(edges, ds):
            weight *= d*d if values[a] == values[b] else 1
        spin_z += weight
        for a in range(n):
            for b in range(n):
                spin_pair[a][b] += weight * values[a] * values[b]
    g = [[F(num, spin_z) for num in row] for row in spin_pair]
    rows_by_boundary: dict[int, list] = defaultdict(list)
    ev_sub = Counter()
    all_vertices = (1 << n) - 1
    rows = []
    for states in product(range(3), repeat=len(edges)):
        weight, bd, occupied = 1, 0, 0
        for j, ((a,b), state) in enumerate(zip(edges, states)):
            weight *= weights[j][state]
            if state:
                occupied |= 1 << j
            if state == 2:
                bd ^= (1 << a) ^ (1 << b)
        if not weight:
            continue
        blocks = components(n, edges, occupied)
        row = (weight, states, occupied, blocks)
        rows_by_boundary[bd].append(row)
        rows.append((bd, row))
    z_even = sum(row[0] for row in rows_by_boundary[0])
    need(z_even * (1 << n) == spin_z * (1 << len(edges)), 'spin/current normalizers')
    # Induced even partitions have their OWN edge denominators.
    for mask in range(1 << n):
        indices = [j for j,(a,b) in enumerate(edges) if mask >> a & 1 and mask >> b & 1]
        total = 0
        for states in product(range(3), repeat=len(indices)):
            weight, bd = 1, 0
            for j, state in zip(indices, states):
                a,b = edges[j]
                weight *= weights[j][state]
                if state == 2:
                    bd ^= (1 << a) ^ (1 << b)
            if bd == 0:
                total += weight
        ev_sub[mask] = total
    factors = hits = unmarked = sources = 0
    for a in range(n):
        for b in range(n):
            bd = (1 << a) ^ (1 << b)
            source_rows = rows_by_boundary[bd]
            za = sum(row[0] for row in source_rows)
            need(F(za, z_even) == g[a][b], 'independent spin two-point check')
            if not za:
                continue
            sources += 1
            hit_mass = [0]*n
            unmarked_mass = [[0]*n for _ in range(n)]
            records = Counter()
            record_factors = {}
            for weight, states, _, blocks in source_rows:
                c = next(block for block in blocks if block >> a & 1)
                need(bool(c >> b & 1), 'other source in marked component')
                inside = tuple((j, states[j]) for j,(u,v) in enumerate(edges)
                               if c >> u & 1 and c >> v & 1)
                key = (c, inside)
                records[key] += weight
                internal_weight = cross_weight = 1
                for j, state in inside:
                    internal_weight *= weights[j][state]
                for j,(u,v) in enumerate(edges):
                    if bool(c >> u & 1) != bool(c >> v & 1):
                        need(states[j] == 0, 'component crossing current absent')
                        cross_weight *= weights[j][0]
                record_factors[key] = internal_weight * cross_weight * ev_sub[all_vertices ^ c]
                for u in range(n):
                    if c >> u & 1:
                        hit_mass[u] += weight
                for block in blocks:
                    if block == c:
                        continue
                    vertices = [u for u in range(n) if block >> u & 1]
                    for u in vertices:
                        for v in vertices:
                            unmarked_mass[u][v] += weight
            for key, value in records.items():
                need(value == record_factors[key], 'untruncated component factorization')
                factors += 1
            for u in range(n):
                need(F(hit_mass[u], za) <= g[a][u]*g[u][b]/g[a][b], 'marked visit upper bound')
                hits += 1
                for v in range(n):
                    need(F(unmarked_mass[u][v], za) <= g[u][v]**2,
                         'unmarked component comparison')
                    unmarked += 1
    return {'name': name, 'vertices': n, 'edges': len(edges), 'nonzero_support_states': len(rows),
            'ordered_source_pairs': sources, 'component_factorizations': factors,
            'marked_visit_bounds': hits, 'unmarked_connection_bounds': unmarked}


def spectral_algebra() -> dict:
    atoms = [(F(1,4), F(3), F(-2)), (F(1,2), F(2), F(1)),
             (F(3,4), F(5), F(-4)), (F(1), F(1), F(1))]
    count = 0
    for n in range(2, 65):
        u0 = sum(mass * lam**n for lam,mass,cross in atoms)
        u1 = sum(mass * lam**(n+1) for lam,mass,cross in atoms)
        v0 = sum(cross * lam**n for lam,mass,cross in atoms)
        v1 = sum(cross * lam**(n+1) for lam,mass,cross in atoms)
        half = sum(mass * lam**(n//2) for lam,mass,cross in atoms)
        need(abs(v1-v0) <= u0-u1 <= 2*half/n, 'positive matrix moment differences')
        count += 1
        for denominator in range(2, 15):
            for numerator in range(denominator+1):
                lam = F(numerator,denominator)
                need(lam**n*(1-lam) <= 2*lam**(n//2)/n, 'spectral scalar inequality')
                count += 1
    return {'rational_spectral_checks': count, 'scope': 'finite positive measures only, not critical covariance data'}


def mixing_product() -> dict:
    # Two arbitrary independent binary (inner,outer) pairs; all vector events.
    models = [[F(a, d) for a in nums] for nums,d in
              [((1,2,3,4),10), ((4,1,1,4),10), ((1,1,1,1),4), ((0,1,1,0),2)]]
    checks = 0
    for first in models:
        for second in models:
            def marg_alpha(p):
                pu = [p[0]+p[1], p[2]+p[3]]
                pv = [p[0]+p[2], p[1]+p[3]]
                return pu, pv, abs(p[0]-pu[0]*pv[0])
            u1,v1,a1 = marg_alpha(first)
            u2,v2,a2 = marg_alpha(second)
            for event in range(16):
                for far in range(16):
                    joint = pe = pf = F(0)
                    for x1,y1,x2,y2 in product(range(2), repeat=4):
                        p = first[2*x1+y1] * second[2*x2+y2]
                        ei = event >> (2*x1+x2) & 1
                        fi = far >> (2*y1+y2) & 1
                        joint += p*ei*fi
                        pe += p*ei
                        pf += p*fi
                    need(abs(joint-pe*pf) <= a1+a2, 'product alpha-mixing bound')
                    checks += 1
    return {'all_event_tensorization_checks': checks}


def covering_and_powers() -> dict:
    points = [(i,j,0) for i in range(3) for j in range(3)]
    annuli = [(1,2),(2,4),(4,8)]
    count = 0
    for mask in range(1, 1 << len(points)):
        chosen = [p for j,p in enumerate(points) if mask >> j & 1]
        def annular_count(center):
            distances = [max(abs(a-b) for a,b in zip(center, point)) for point in chosen]
            return sum(any(lo<=d<=hi for d in distances) for lo,hi in annuli)
        minimum = min(annular_count(p) for p in chosen)
        need(len(chosen)**5 >= 2**minimum, 'annular covering arithmetic')
        count += 1
    d,p = F(3),F(3,2)
    need(d-2*p == 0, 'logarithmic bubble exponent')
    need(2*(d-1)-2*p == 1, 'outer radius exponent before inner factor')
    need(d-1-2*p == -1, 'fixed-inner-radius crossing decay')
    need(4*(d-p)+d == 2*(2*d-p) == 9, 'smeared tree marginal balance')
    need(d+2*(d-p)-2*(2*d-p) == -3, 'close-pair normalized N exponent')
    bad = [2-4, 2*4-16, 2*32-128, 2*128-4096]
    need(all(x<0 for x in bad), 'annular failure powers')
    mix_base = [2*32-128, 2-16, 32-128]
    mix_full = [2*512-4096, 2-256, 512-4096]
    need(all(x<0 for x in mix_base+mix_full), 'mixing failure powers')
    need(256>128 and 4096>4*512, 'endpoint comparison scale nesting')
    return {'finite_covering_checks': count, 'annular_error_exponents': bad,
            'basic_mixing_error_exponents': mix_base, 'final_mixing_error_exponents': mix_full,
            'bubble_power': '0', 'tree_over_variance_squared_power': '0',
            'scope': 'exact exponent bookkeeping; not an assumed lattice estimate'}


def run() -> dict:
    models = [('edge',2,[(0,1)],[2]),
              ('path',5,[(0,1),(1,2),(2,3),(3,4)],[2,3,2,3]),
              ('square',4,[(0,1),(1,2),(2,3),(3,0)],[2]*4),
              ('complete_four',4,[(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)],[2,3,2,2,3,2]),
              ('ladder',6,[(0,1),(1,2),(3,4),(4,5),(0,3),(1,4),(2,5)],[2]*7),
              ('zero_edge_disconnected',4,[(0,1),(1,2),(2,3)],[2,1,3])]
    return {'research_date': '2026-10-06',
            'scope': 'finite exact and algebraic regressions, not proof of the critical endpoint theorem',
            'constrained_switch': constrained_switch(),
            'untruncated_current_models': [exact_current_model(*model) for model in models],
            'spectral': spectral_algebra(), 'tensorization': mixing_product(),
            'geometry_and_powers': covering_and_powers(),
            'guards': ['No sampled critical correlations', 'No integer-current probability cutoff',
                       'Selected allocation fibers are not claimed to exhaust a current law',
                       'No arbitrary source/coupling monotonicity', 'Repeated marked vertices retained'],
            'checker_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    result = json.dumps(run(), indent=2) + '\n'
    if args.output is not None:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(result)
    print(result, end='')


if __name__ == '__main__':
    main()
