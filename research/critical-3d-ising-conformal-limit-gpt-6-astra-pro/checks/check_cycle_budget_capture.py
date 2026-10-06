"""Exact cycle-rank and forest-capture checks; run with uv run --offline python.

Finite computations verify the identities and specified models. Critical-scale
statements depend on the written proof and its identified MMS/bubble inputs.
"""
from __future__ import annotations
from collections import Counter, defaultdict, deque
from fractions import Fraction as Q
from itertools import product
from math import prod
from pathlib import Path
import hashlib
import json

from check_adaptive_overlap_defect import Model, submasks
from check_fk_fragment_variance import geometry, independent_replica_check

UNIT = Path(__file__).resolve().parents[1]
COUNTS = Counter()


def need(ok: bool, message: str) -> None:
    if not ok:
        raise AssertionError(message)


def components(n: int, edges: tuple, mask: int):
    """Independent DFS connectivity, including every isolated vertex."""
    adj = [[] for _ in range(n)]
    for e, (i, j, _) in enumerate(edges):
        if mask >> e & 1:
            adj[i].append(j); adj[j].append(i)
    blocks = []; labels = [0]*n; left = set(range(n))
    while left:
        root = min(left); left.remove(root); todo = [root]; reached = {root}
        while todo:
            for j in adj[todo.pop()]:
                if j in left:
                    left.remove(j); reached.add(j); todo.append(j)
        block = sum(1 << i for i in reached)
        blocks.append(block)
        for i in reached:
            labels[i] = block
    return tuple(sorted(blocks)), labels


def forest(n: int, edges: tuple, mask: int) -> int:
    parent = list(range(n))
    def root(i):
        while parent[i] != i:
            i = parent[i]
        return i
    out = 0
    for e, (i, j, _) in enumerate(edges):
        if mask >> e & 1 and root(i) != root(j):
            parent[root(i)] = root(j); out |= 1 << e
    return out


def qmass(blocks: tuple, w: tuple) -> int:
    return sum(sum(w[i] for i in range(len(w)) if block >> i & 1)**2
               for block in blocks)


def distances(n: int, edges: tuple, mask: int, start: int):
    adj = [[] for _ in range(n)]
    for e, (i, j, _) in enumerate(edges):
        if mask >> e & 1:
            adj[i].append(j); adj[j].append(i)
    dist = {start: 0}; queue = deque([start])
    while queue:
        i = queue.popleft()
        for j in adj[i]:
            if j not in dist:
                dist[j] = dist[i]+1; queue.append(j)
    return dist


def query(h: Model, xyz: tuple, rows: list, F: int):
    n, edges, w = h.n, h.edges, h.w
    T = forest(n, edges, F)
    blocks, label = components(n, edges, F)
    rank = {}; endpoints = {}
    for block in blocks:
        emask = sum(1 << e for e, (i, j, _) in enumerate(edges)
                    if F >> e & 1 and block >> i & 1)
        rank[block] = emask.bit_count()-block.bit_count()+1
        endpoints[block] = {i for e, (a, b, _) in enumerate(edges)
                            if (emask & ~T) >> e & 1 for i in (a, b)}
        need(len(endpoints[block]) <= 2*rank[block], 'surplus endpoint count')
    p = max((4*t/(1+t)**2 for e, (_, _, t) in enumerate(edges) if F >> e & 1),
            default=Q(0))
    C = ((1+p)/(1-p))**3
    P, D = p.numerator, p.denominator
    z = D**F.bit_count()
    bern_rows = [0]*n; tree_rows = [0]*n
    pair = [[0]*n for _ in range(n)]; total = bernq = 0
    for om in submasks(F):
        m = P**om.bit_count()*(D-P)**(F.bit_count()-om.bit_count())
        if not m:
            continue
        cblocks, clabel = components(n, edges, om)
        _, tlabel = components(n, edges, om & T)
        total += m; bernq += m*qmass(cblocks, w)
        for i in range(n):
            cover = tlabel[i]
            for a in endpoints[label[i]]:
                cover |= tlabel[a]
            need(clabel[i] & ~cover == 0, 'pointwise spanning-forest cover')
            COUNTS['pointwise_forest_covers'] += 1
            bern_rows[i] += m*clabel[i].bit_count()
            tree_rows[i] += m*tlabel[i].bit_count()
            for j in range(n):
                if clabel[i] >> j & 1:
                    pair[i][j] += m
        COUNTS['independent_bernoulli_states'] += 1
    need(total == z, 'independent Bernoulli normalization')
    for i in range(n):
        dd = distances(n, edges, T, i)
        exact = sum((p**d for d in dd.values()), Q(0))
        need(Q(tree_rows[i], z) == exact, 'tree row equals unique-path powers')
        need(all(d >= sum(abs(a-b) for a, b in zip(xyz[i], xyz[j]))
                 for j, d in dd.items()), 'intrinsic distance dominates ambient l1')
        need(exact <= C, 'ambient lattice generating-function bound')
        need(Q(bern_rows[i], z) <= C*(1+len(endpoints[label[i]]))
             <= C*(1+2*rank[label[i]]), 'linear-rank row bound')
        COUNTS['tree_and_rank_row_checks'] += 1
    colored_pair = [[0]*n for _ in range(n)]; coloredq = 0
    cached = {}
    for eta, bonds, m, _, _, _ in rows:
        om = bonds & F
        if om not in cached:
            cached[om] = components(n, edges, om)
        cb, lab = cached[om]; coloredq += m*qmass(cb, w)
        for i in range(n):
            for j in range(n):
                if lab[i] >> j & 1:
                    colored_pair[i][j] += m
    cz = h.Z*h.Z; captured = Q(coloredq, cz)
    a2 = sum(a*a for a in w)
    rbar = Q(sum(w[i]**2*rank[label[i]] for i in range(n)), a2)
    need(a2 <= captured <= h.v, 'original source-variance normalization')
    need(captured <= Q(bernq, z), 'colored query dominated by independent bonds')
    row_source = Q(sum(w[i]**2*bern_rows[i] for i in range(n)), z)
    need(Q(bernq, z) <= row_source <= C*a2*(1+2*rbar), 'weighted symmetric row bound')
    for i in range(n):
        for j in range(n):
            need(Q(colored_pair[i][j], cz) <= Q(pair[i][j], z), 'pair Bernoulli bound')
            COUNTS['pair_domination_checks'] += 1
    vfree = None
    if T == F:
        ff = Model(h.name+'_forest', n,
                   tuple(edge for e, edge in enumerate(edges) if F >> e & 1), w)
        vfree = ff.v
        need(ff.v <= captured, 'whole-source forest lower comparison')
        adj = [[] for _ in range(n)]
        for e, (i, j, t) in enumerate(edges):
            if F >> e & 1:
                adj[i].append((j, e)); adj[j].append((i, e))
        for i in range(n):
            for j in range(i, n):
                if label[i] != label[j]:
                    continue
                pred = {i: (i, -1)}; queue = deque([i])
                while j not in pred:
                    u = queue.popleft()
                    for v, e in adj[u]:
                        if v not in pred:
                            pred[v] = (u, e); queue.append(v)
                verts = [j]; path = []; u = j
                while u != i:
                    u0, e = pred[u]; path.append(e); verts.append(u0); u = u0
                align = Q(sum(m for s, m in enumerate(h.W)
                              if len({s >> u & 1 for u in verts}) == 1), h.Z)
                pp = prod((4*edges[e][2]/(1+edges[e][2])**2 for e in path), start=Q(1))
                gg = prod((edges[e][2] for e in path), start=Q(1))
                conn = Q(colored_pair[i][j], cz)
                need(conn == pp*align*align and conn >= gg,
                     'forest alignment identity and original-coupling GKS bound')
                COUNTS['forest_path_identities'] += 1
        COUNTS['forest_query_graphs'] += 1
    COUNTS['query_graphs'] += 1
    return {'model': h.name, 'query_mask': F, 'edges': F.bit_count(),
            'weighted_cycle_rank': str(rbar), 'a2': str(a2),
            'original_v': str(h.v), 'captured': str(captured),
            'bernoulli_captured': str(Q(bernq,z)), 'free_forest_v': str(vfree),
            'p_upper': str(p), 'rank_upper': str(C*a2*(1+2*rbar))}


def main():
    cube = tuple(product((0,1), repeat=3))
    square = ((0,0,0),(1,0,0),(1,1,0),(0,1,0))
    specifications = [
        ('single', ((0,0,0),), (), (1,)),
        ('line4', tuple((i,0,0) for i in range(4)), ((0,1),(1,2),(2,3)), (1,2,0,1)),
        ('square4', square, ((0,1),(1,2),(2,3),(3,0)), (1,1,2,1)),
        ('ladder6', tuple((i,j,0) for i in range(3) for j in range(2)),
         ((0,1),(2,3),(4,5),(0,2),(2,4),(1,3),(3,5)), (1,0,2,1,0,1)),
        ('cycle6', ((0,0,0),(1,0,0),(2,0,0),(2,1,0),(1,1,0),(0,1,0)),
         ((0,1),(1,2),(2,3),(3,4),(4,5),(5,0)), (1,0,0,2,0,0)),
        ('disjoint6', square+((4,0,0),(5,0,0)),
         ((0,1),(1,2),(2,3),(3,0),(4,5)), (1,1,0,1,2,1)),
        ('cube8', cube, tuple((i,j) for i in range(8) for j in range(i+1,8)
                             if i^j in (1,2,4)), (1,0,1,0,0,2,0,1))]
    profiles = []
    for k, (name, xyz, ed, w) in enumerate(specifications):
        need(len(set(xyz)) == len(xyz), 'distinct embedded vertices')
        need(all(sum(abs(x-y) for x,y in zip(xyz[i],xyz[j])) == 1 for i,j in ed),
             'nearest-neighbor query geometry')
        edges = tuple((i,j,(Q(1,100),Q(1,5),Q(1,2))[(e+k)%3])
                      for e,(i,j) in enumerate(ed))
        h = Model(name, len(w), edges, w); rows = geometry(h)
        COUNTS['colored_states'] += len(rows); COUNTS['models'] += 1
        if h.n <= 4:
            independent_replica_check(h, rows)
            COUNTS['independent_replica_models'] += 1
        full = (1 << len(edges))-1
        queries = (set(submasks(full)) if len(edges) <= 5 else
                   {0, full, forest(h.n, edges, full)}
                   | {full ^ (1 << e) for e in range(len(edges))}
                   | {(1 << k)-1 for k in range(len(edges)+1)})
        for F in sorted(queries):
            profiles.append(query(h,xyz,rows,F))
        for _, bonds, _, _, _, blocks in rows:
            need(components(h.n,edges,forest(h.n,edges,bonds))[0] == blocks,
                 'postselected forest preserves full connectivity')
            COUNTS['postselection_controls'] += 1
    guard = Model('square_fkg_guard', 4,
                  tuple((i,(i+1)%4,Q(1,2)) for i in range(4)), (1,1,1,1))
    gr = geometry(guard); weights = defaultdict(int)
    independent_replica_check(guard,gr)
    for _,om,m,_,_,_ in gr:
        weights[om] += m
    probs = [Q(weights[om],guard.Z**2) for om in range(16)]
    need(probs == [Q(x,289) for x in (17,14,14,20,14,20,20,8,14,20,20,8,20,8,8,64)],
         'exact uncolored square law')
    det = probs[0]*probs[7]-probs[3]*probs[4]
    need(det == Q(-144,83521), 'negative FKG lattice determinant; not association claim')
    COUNTS['independent_replica_guard_models'] += 1
    for p in (Q(0),Q(1,10),Q(1,2),Q(3,4)):
        for r in range(10):
            one = sum((p**abs(x) for x in range(-r,r+1)),Q(0))
            need(one == 1+2*p*(1-p**r)/(1-p), 'finite lattice geometric sum')
            need(one**3 <= ((1+p)/(1-p))**3, 'three-dimensional lattice bound')
            COUNTS['lattice_generating_functions'] += 1
    binary = sum((Q(3,2)**j for j in range(14)),Q(0))
    need(binary > 343, 'bounded degree without lattice embedding is insufficient')
    proof = UNIT/'work/cycle-budget-variance-capture.md'
    report = {'all_exact_checks_passed': True,
              'arithmetic':'Integer colored weights, independent replica sums, exhaustive rational Bernoulli masks and exact graph algorithms.',
              'counts':dict(sorted(COUNTS.items())),
              'all_profiles_sha256':hashlib.sha256(json.dumps(profiles,sort_keys=True).encode()).hexdigest(),
              'selected_profiles':[p for p in profiles if p['query_mask']==0 or p['model']=='cube8'],
              'guards':{'square_edge_mask_probabilities':[str(p) for p in probs],
                        'square_fkg_lattice_determinant':str(det),
                        'binary_tree_depth13_expected_cluster':str(binary),
                        'comparison_lattice_constant':'343'},
              'scope':{'finite_models':len(specifications),
                       'critical_claim_basis':'Written MMS/bubble argument, not finite extrapolation.',
                       'not_proved':['ordered large-buffer boundary upper bound','general cyclic captured/free comparison',
                                     'adaptive query lower bound','positive critical defect','any original CFT obligation']},
              'proof_sha256':hashlib.sha256(proof.read_bytes()).hexdigest(),
              'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    text=json.dumps(report,indent=2,sort_keys=True)+'\n'
    (UNIT/'output/cycle-budget-capture-checks.json').write_text(text)
    print(text,end='')


if __name__ == '__main__':
    main()
