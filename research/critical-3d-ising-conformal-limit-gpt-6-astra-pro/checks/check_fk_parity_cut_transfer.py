"""Exact affine-cut checks and a source-separated FK-to-parity obstruction.

Run locally with uv run --offline python checks/check_fk_parity_cut_transfer.py.
No Monte Carlo, cumulant-monotonicity import, or critical-limit extrapolation.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from fractions import Fraction as F
import hashlib
import itertools
import json
from pathlib import Path

BASELINE = 'e6a6260ae7d473cecceb669884e48fe74e1c8c78'
COUNTS: Counter[str] = Counter()


def require(ok: bool, message: str) -> None:
    if not ok:
        raise AssertionError(message)


def submasks(mask: int):
    value = mask
    while True:
        yield value
        if value == 0:
            return
        value = (value - 1) & mask


def boundary(edges: list[tuple[int, int]], mask: int) -> int:
    out = 0
    for e, (a, b) in enumerate(edges):
        if mask >> e & 1:
            out ^= (1 << a) ^ (1 << b)
    return out


def components(n: int, edges: list[tuple[int, int]], mask: int) -> tuple[int, ...]:
    parent = list(range(n))
    def root(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v
    for e, (a, b) in enumerate(edges):
        if mask >> e & 1:
            parent[root(a)] = root(b)
    return tuple(root(i) for i in range(n))


def binary_rank(vectors) -> int:
    pivots = {}
    for value in vectors:
        while value:
            lead = value.bit_length() - 1
            if lead not in pivots:
                pivots[lead] = value
                break
            value ^= pivots[lead]
    return len(pivots)


def zero_probability(n, edges, support, sources, removed, comps):
    cut = support & removed
    before, after = comps[support], comps[support & ~removed]
    parity = Counter()
    for i in range(n):
        if sources >> i & 1:
            parity[after[i]] ^= 1
    rank = cut.bit_count() - len(set(after)) + len(set(before))
    require(rank >= 0, 'negative restriction rank')
    feasible = not any(parity.values())
    return (F(1, 1 << rank) if feasible else F(0)), rank, feasible


def affine_checks(name, n, edges):
    full = (1 << len(edges)) - 1
    comps = [components(n, edges, mask) for mask in range(full + 1)]
    tables = {}
    for support in range(full + 1):
        families = defaultdict(list)
        for eta in submasks(support):
            families[boundary(edges, eta)].append(eta)
        tables[support] = families
        expected = 1 << (support.bit_count() - n + len(set(comps[support])))
        for sources, family in families.items():
            require(len(family) == expected, 'affine class size')
            COUNTS['affine_classes'] += 1
            # Every deleted subset, not just vertex cuts; multiple cut events
            # are checked by their UNION of removed edges.
            for removed in submasks(support):
                predicted, rank, _ = zero_probability(n, edges, support, sources, removed, comps)
                actual = F(sum(not eta & removed for eta in family), len(family))
                require(actual == predicted, 'erased-edge probability')
                require(binary_rank(eta & removed for eta in families[0]) == rank,
                        'independent binary restriction rank')
                COUNTS['zero_restriction_identities'] += 1
                COUNTS['binary_rank_identities'] += 1
    return comps, tables


def cut_bound(n, edges, first, second, marks, comps):
    a, b, c, d = marks
    if a == c:
        return F(1)
    union = first | second
    ambient = comps[union]
    if ambient[a] != ambient[c]:
        return F(0)
    component = sum(1 << i for i in range(n) if ambient[i] == ambient[a])
    cost = F(0)
    for shore in submasks(component):
        if not (shore >> a & 1) or shore >> c & 1:
            continue
        cut = sum(1 << e for e, (i, j) in enumerate(edges)
                  if (union >> e & 1) and ((shore >> i & 1) != (shore >> j & 1)))
        # Retain inclusion-minimal a-c cuts: both ambient shores connected.
        cc = comps[union & ~cut]
        left = {cc[i] for i in range(n) if shore >> i & 1}
        right = {cc[i] for i in range(n) if (component ^ shore) >> i & 1}
        if len(left) != 1 or len(right) != 1:
            continue
        p, _, _ = zero_probability(n, edges, first, (1 << a) ^ (1 << b), cut, comps)
        q, _, _ = zero_probability(n, edges, second, (1 << c) ^ (1 << d), cut, comps)
        cost += p * q
    return max(F(0), 1 - cost)


def conditional_checks(name, n, edges, comps, tables):
    full = (1 << len(edges)) - 1
    patterns = [(0, 1, n-2, n-1), (0, n-2, 1, n-1),
                (0, 0, n-1, n-1), (0, 1, 0, n-1)]
    positives = 0
    for first in range(full + 1):
        for second in range(full + 1):
            for marks in patterns:
                a, b, c, d = marks
                red = tables[first].get((1 << a) ^ (1 << b), [])
                blue = tables[second].get((1 << c) ^ (1 << d), [])
                if not red or not blue:
                    continue
                exact = F(sum(comps[x | y][a] == comps[x | y][c]
                              for x in red for y in blue), len(red) * len(blue))
                bound = cut_bound(n, edges, first, second, marks, comps)
                require(0 <= bound <= exact <= 1, 'conditional minimal-cut lower certificate')
                positives += bound > 0
                COUNTS['conditional_connection_certificates'] += 1
    return {'graph': name, 'positive_conditional_certificates': positives}


def source_weighted_square(edges, comps, tables):
    """Independent direct spin moments versus source-tilted FK and affine law."""
    n = 4
    t = F(1, 3)
    pfk = 2*t/(1+t)
    source = [1, 2, 1, 1]
    spin = []
    for signs in itertools.product((-1, 1), repeat=n):
        mass = F(1)
        for a, b in edges:
            mass *= 1 + t*signs[a]*signs[b]
        M = sum(w*s for w, s in zip(source, signs))
        spin.append((mass, M))
    z = sum(row[0] for row in spin)
    V = sum(m*x*x for m, x in spin)/z
    D = 3*V*V-sum(m*x**4 for m, x in spin)/z
    delta = D/(2*V*V)
    weights = {s: pfk**s.bit_count()*(1-pfk)**(len(edges)-s.bit_count())
                  *2**len(set(comps[s])) for s in tables}
    Z = sum(weights.values())
    fk_mean = F(0)
    kernel_rows = []
    for support, mass in weights.items():
        cluster_weight = defaultdict(int)
        for i, w in enumerate(source):
            cluster_weight[comps[support][i]] += w
        S2 = sum(w*w for w in cluster_weight.values())
        fk_mean += mass*S2/Z
        # After tilt and marked-pair selection, exact raw factor is phi*w_a*w_b/V.
        for a in range(n):
            for b in range(n):
                if comps[support][a] == comps[support][b]:
                    kernel_rows.append((support, a, b, mass*source[a]*source[b]/(Z*V)))
    require(fk_mean == V and sum(r[3] for r in kernel_rows) == 1, 'source FK normalization')
    total_odd, lower, separated_lower = F(0), F(0), F(0)
    for first, a, b, p in kernel_rows:
        red = tables[first][(1 << a) ^ (1 << b)]
        for second, c, d, q in kernel_rows:
            blue = tables[second][(1 << c) ^ (1 << d)]
            exact = F(sum(comps[x | y][a] == comps[x | y][c] for x in red for y in blue),
                      len(red)*len(blue))
            bound = cut_bound(n, edges, first, second, (a,b,c,d), comps)
            total_odd += p*q*exact
            lower += p*q*bound
            if len({a,b,c,d}) == 4:
                separated_lower += p*q*bound
            COUNTS['source_weighted_kernel_terms'] += 1
    require(0 <= separated_lower <= lower <= total_odd <= delta, 'source weighted certificate')
    require(2*delta <= 3*total_odd, 'same-source odd comparison independently averaged')
    return {'V': str(V), 'delta': str(delta), 'theta': str(total_odd),
            'cut_lower': str(lower), 'all_distinct_cut_lower': str(separated_lower)}


def ladder(N):
    """Complete two-rail FK support, four separated marks 0,N,3N,4N."""
    length = 4*N
    edges = []
    for j in range(length):
        edges.extend([(2*j,2*j+2), (2*j+1,2*j+3)])
    for j in range(length+1):
        edges.append((2*j,2*j+1))
    lookup = {tuple(sorted(edge)): i for i, edge in enumerate(edges)}
    cycles = []
    for j in range(length):
        cycle_edges = [(2*j,2*j+2),(2*j+1,2*j+3),(2*j,2*j+1),(2*j+2,2*j+3)]
        cycles.append(sum(1 << lookup[tuple(sorted(e))] for e in cycle_edges))
    baseline_red = sum(1 << (2*j) for j in range(N))
    baseline_blue = sum(1 << (2*j) for j in range(3*N,4*N))
    even = []
    for bits in range(1 << length):
        mask = 0
        for j, cycle in enumerate(cycles):
            if bits >> j & 1:
                mask ^= cycle
        even.append(mask)
    n = 2*(length+1)
    require(binary_rank(cycles) == length, 'ladder cycle basis independent')
    meet = adjacent = 0
    for bits1, x in enumerate(even):
        red = baseline_red ^ x
        for bits2, y in enumerate(even):
            blue = baseline_blue ^ y
            comp = components(n, edges, red | blue)
            connected = comp[0] == comp[6*N]
            contacts = sum({comp[i],comp[j]} == {comp[0],comp[6*N]}
                           for i,j in edges) if not connected else 0
            empty = sum(not ((bits1 | bits2) >> j & 1) for j in range(N,3*N))
            require(connected == (empty == 0), 'ladder connection event')
            require(bool(contacts) == (empty == 1), 'ladder rooted adjacency event')
            if contacts:
                require(contacts in (1, 2), 'one or two direct ladder edges')
            meet += connected
            adjacent += bool(contacts)
            COUNTS['ladder_affine_pairs'] += 1
    denominator = len(even)**2
    expected_meet = F(3,4)**(2*N)
    expected_adj = F(2*N,4)*F(3,4)**(2*N-1)
    require(F(meet,denominator) == expected_meet, 'exact ladder meeting formula')
    require(F(adjacent,denominator) == expected_adj, 'exact ladder adjacency formula')
    return {'N': N, 'conditional_meeting': str(expected_meet), 'conditional_adjacency': str(expected_adj)}


def opposite_comb_checks(m):
    """Actual cubic spanning trees, source averaged before taking the bound."""
    L = 4*m
    source = list(itertools.product(range(m,2*m), repeat=3))
    def ident(x,y,z): return (x*L+y)*L+z
    def path(a,b,top):
        x,y,z=a; X,Y,Z=b; plane=L-1 if top else 0
        vertices=set()
        if (x,y)==(X,Y):
            vertices.update((x,y,h) for h in range(min(z,Z),max(z,Z)+1))
        else:
            vertices.update((x,y,h) for h in range(min(z,plane),max(z,plane)+1))
            vertices.update((X,Y,h) for h in range(min(Z,plane),max(Z,plane)+1))
            if x==X:
                vertices.update((x,h,plane) for h in range(min(y,Y),max(y,Y)+1))
            else:
                vertices.update((x,h,plane) for h in range(y+1))
                vertices.update((X,h,plane) for h in range(Y+1))
                vertices.update((h,0,plane) for h in range(min(x,X),max(x,X)+1))
        mask=sum(1 << ident(*v) for v in vertices)
        near=set(vertices)
        for v in vertices:
            for axis in range(3):
                for sign in (-1,1):
                    u=list(v);u[axis]+=sign
                    if 0<=u[axis]<L: near.add(tuple(u))
        return mask, sum(1 << ident(*v) for v in near)
    pairs=list(itertools.product(range(len(source)), repeat=2))
    red=[path(source[a],source[b],False) for a,b in pairs]
    blue=[path(source[c],source[d],True) for c,d in pairs]
    meet=adj=sep=sepmeet=sepadj=0
    for (a,b),(r,near) in zip(pairs,red):
        for (c,d),(q,_) in zip(pairs,blue):
            hit=bool(r&q); touch=not hit and bool(near&q)
            marks=[source[i] for i in (a,b,c,d)]
            separated=all(4*sum((u-v)**2 for u,v in zip(marks[i],marks[j])) >= m*m
                          for i in range(4) for j in range(i))
            column_hit=any(marks[i][:2]==marks[j][:2] for i in (0,1) for j in (2,3))
            column_near=any(sum(abs(marks[i][h]-marks[j][h]) for h in (0,1))<=1
                            for i in (0,1) for j in (2,3))
            require(not hit or column_hit, 'opposite comb meeting implies column collision')
            require(not touch or column_near, 'opposite comb adjacency implies column proximity')
            meet+=hit;adj+=touch;sep+=separated
            sepmeet+=hit and separated;sepadj+=touch and separated
            COUNTS['opposite_comb_mark_quadruples'] += 1
    den=len(pairs)**2
    require(F(meet,den)<=F(4,m*m), 'source averaged comb meeting bound')
    require(F(adj,den)<=F(20,m*m), 'source averaged comb adjacency bound')
    require(sep>0, 'nonempty separated-source mask in comb test')
    return {'source_side':m,'outer_side':L,'source_sites':len(source),
            'conditional_on_two_FK_trees_meeting':str(F(meet,den)),
            'conditional_on_two_FK_trees_adjacency':str(F(adj,den)),
            'separated_source_mass':str(F(sep,den)),
            'unnormalized_separated_meeting':str(F(sepmeet,den)),
            'unnormalized_separated_adjacency':str(F(sepadj,den)),
            'meeting_upper':'4/m^2','adjacency_upper':'20/m^2'}


def guards():
    # Two disjoint cut-edge sets on a single cycle use the SAME cycle bit.
    # With two replicas both erased-cut events have probability 1/4, not 1/16 jointly.
    edges = [(0,1),(1,2),(2,3),(3,0)]
    comp = [components(4,edges,s) for s in range(16)]
    p, r1, _ = zero_probability(4,edges,15,0,0b1001,comp)
    q, r2, _ = zero_probability(4,edges,15,0,0b0110,comp)
    both, joint, _ = zero_probability(4,edges,15,0,15,comp)
    require(r1 == r2 == joint == 1 and p*q != both, 'disjoint cuts need not be independent')
    # Cutting the only path between a pair is impossible in an affine source class.
    edge_comp = [components(2,[(0,1)],s) for s in range(2)]
    zero, rank, feasible = zero_probability(2,[(0,1)],1,3,1,edge_comp)
    require(zero == 0 and rank == 0 and not feasible, 'source-feasibility indicator cannot be dropped')
    COUNTS['negative_controls'] += 2
    return {'two_cut_joint_probability_two_replicas': str(both*both),
            'incorrect_independent_product': str((p*p)*(q*q)),
            'source_cut_actual': str(zero), 'incorrect_rank_only_value': str(F(1,1<<rank))}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--output', type=Path)
    args = ap.parse_args()
    require(__debug__, 'run without optimization flags')
    graphs = [('path',4,[(0,1),(1,2),(2,3)]),
              ('square',4,[(0,1),(1,2),(2,3),(3,0)]),
              ('diamond',4,[(0,1),(1,2),(2,3),(3,0),(0,2)]),
              ('disconnected',4,[(0,1),(2,3)])]
    results = []
    weighted = None
    for name, n, edges in graphs:
        comps, tables = affine_checks(name,n,edges)
        results.append(conditional_checks(name,n,edges,comps,tables))
        if name == 'square':
            weighted = source_weighted_square(edges,comps,tables)
    ladders = [ladder(N) for N in (1,2)]
    table = [{'N':N, 'conditional_meeting':str(F(3,4)**(2*N)),
              'conditional_adjacency':str(F(2*N,4)*F(3,4)**(2*N-1))} for N in (1,2,4,8,16,32)]
    combs = [opposite_comb_checks(m) for m in (2,3)]
    bad = guards()
    report = {'all_checks_passed': True, 'baseline': BASELINE,
              'arithmetic': 'Integer/Fraction; complete finite affine enumeration and independent binary rank.',
              'counts': dict(sorted(COUNTS.items())), 'graphs': results,
              'source_weighted_square': weighted, 'enumerated_ladders': ladders,
              'all_size_formula_examples': table, 'opposite_combs': combs, 'negative_controls': bad,
              'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              'limits': ['The combs and ladder are possible conditioned FK supports inside cubic graphs, not typical critical configurations.',
                         'No critical probability estimate for the favorable cut-rank event is supplied.',
                         'No convergence, non-Gaussianity, pure-power or conformal obligation is completed.']}
    text = json.dumps(report, indent=2, sort_keys=True)+'\n'
    if args.output:
        args.output.write_text(text)
    print(text, end='')


if __name__ == '__main__':
    main()
