"""Exact checks for serial refinement of source-averaged current clusters.

Run: uv run --offline python checks/check_serial_refinement_current.py
The subset recurrence and the independent five-state current oracle sum all
current multiplicities. All sign decisions in this report use rational numbers.
"""
from __future__ import annotations
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import prod
from pathlib import Path
import hashlib
import json

from check_source_averaged_current_transfer import (
    induced_data, component_recurrence, direct_current_law,
)

UNIT = Path(__file__).resolve().parents[1]
COUNTS = Counter()


def require(ok: bool, why: str) -> None:
    if not ok:
        raise AssertionError(why)


def bridge_contact(qs: list[Q]) -> Q:
    """Conditional meeting probability when both coarse paths are closed."""
    require(bool(qs) and all(0 < x < 1 for x in qs), 'strict path probabilities')
    q = prod(qs)
    return q * (sum(1-x for x in qs) - 1 + q) / (1-q)**2


def bernoulli_oracle(qs: list[Q]) -> tuple[Q, Q]:
    """Enumerate two independent paths, independently of current recurrence."""
    m = len(qs)
    rows = []
    for bits in product((0, 1), repeat=m):
        p = prod(q if bit else 1-q for bit, q in zip(bits, qs))
        left = 0
        while left < m and bits[left]:
            left += 1
        right = 0
        while right < m and bits[m-1-right]:
            right += 1
        rows.append((bits, p, left, right))
    q = prod(qs)
    meet = conditional = Q(0)
    for a, pa, left, _ in rows:
        for b, pb, _, right in rows:
            if left + right >= m:
                meet += pa * pb
                if not all(a) and not all(b):
                    conditional += pa * pb
            COUNTS['independent_bernoulli_path_pairs'] += 1
    q = prod(qs)
    return meet, conditional / (1-q)**2


def collision(law: list[Q]) -> Q:
    return sum(p*q for s, p in enumerate(law) for t, q in enumerate(law) if s & t)


def refine(n: int, edges: list[tuple[int, int]], paths: list[list[Q]], w: list[Q]):
    require(len(edges) == len(paths), 'one path per edge')
    re, rt = [], []
    size = n
    for (u, v), ts in zip(edges, paths):
        require(bool(ts) and all(0 < t < 1 for t in ts), 'finite positive subedges')
        points = [u] + list(range(size, size + len(ts)-1)) + [v]
        size += len(ts)-1
        re.extend(zip(points[:-1], points[1:]))
        rt.extend(ts)
    return size, re, rt, w + [Q(0)] * (size-n)


def projected_law(law: list[Q], n: int) -> list[Q]:
    out = [Q(0)] * (1 << n)
    mask = (1 << n)-1
    for s, p in enumerate(law):
        out[s & mask] += p
    return out


def projected_spin_law(n, edges, ts, coarse_n):
    """Full original-spin marginal, not only its second/fourth moments."""
    raw = [Q(0)] * (1 << coarse_n)
    for s in range(1 << n):
        signs = [2*((s >> i) & 1)-1 for i in range(n)]
        weight = prod(t.denominator + t.numerator * signs[u] * signs[v]
                      for (u,v), t in zip(edges, ts))
        raw[s & ((1 << coarse_n)-1)] += weight
    z = sum(raw)
    return [p/z for p in raw]


def contact_formula(n, edges, paths, law):
    gammas = [bridge_contact([t*t for t in ts]) for ts in paths]
    gain = Q(0)
    for s, ps in enumerate(law):
        if not ps:
            continue
        for t, pt in enumerate(law):
            if not pt or s & t:
                continue
            none = Q(1)
            for (u,v), gamma in zip(edges, gammas):
                if (((s >> u) & 1) and ((t >> v) & 1)) or (((s >> v) & 1) and ((t >> u) & 1)):
                    none *= 1-gamma
            gain += ps*pt*(1-none)
            COUNTS['disjoint_cluster_contact_products'] += 1
    return collision(law) + gain, gain, gammas


def inspect(name, n, edges, paths, w, brute=False):
    base_ts = [prod(ts) for ts in paths]
    W, V, G, D = induced_data(n, edges, base_ts, w)
    _, law = component_recurrence(n, W, V)
    nn, ee, tt, ww = refine(n, edges, paths, w)
    Wr, Vr, Gr, Dr = induced_data(nn, ee, tt, ww)
    _, fine_law = component_recurrence(nn, Wr, Vr)
    require(projected_spin_law(n, edges, base_ts, n) == projected_spin_law(nn, ee, tt, n), 'all original-spin probabilities')
    COUNTS['original_spin_probability_equalities'] += 1 << n
    require(V[-1] == Vr[-1] and D == Dr, 'source moments preserved')
    require(G == [row[:n] for row in Gr[:n]], 'original covariance preserved')
    require(projected_law(fine_law, n) == law, 'entire projected marked cluster law')
    COUNTS['projected_cluster_probability_equalities'] += 1 << n
    predicted, gain, gammas = contact_formula(n, edges, paths, law)
    actual = collision(fine_law)
    require(actual == predicted and gain >= 0, 'exact contact increment')
    if brute:
        oracle, _ = direct_current_law(nn, ee, tt, ww)
        require(oracle == fine_law, 'independent five-state all-multiplicity oracle')
        COUNTS['independent_current_oracles'] += 1
    COUNTS['refined_graphs'] += 1
    return {'model': name, 'base_vertices': n, 'refined_vertices': nn,
            'base_edges': len(edges), 'refined_edges': len(ee),
            'delta_unchanged': str(D/(2*V[-1]**2)), 'collision_base': str(collision(law)),
            'collision_refined': str(actual), 'increase': str(gain),
            'conditional_edge_contacts': list(map(str, gammas))}


def pruning_checks():
    # An arbitrary source-free attached block, not just a single dangling edge.
    n, edges, ts, w = 2, [(0,1)], [Q(1,3)], [Q(1), Q(2)]
    W,V,G,D = induced_data(n,edges,ts,w)
    _,base = component_recurrence(n,W,V)
    for name,extra in [('attached-triangle',[(1,2),(2,3),(3,1)]),
                       ('attached-diamond',[(1,2),(1,3),(2,3),(2,4),(3,4)])]:
        nn = 1 + max(max(e) for e in extra)
        ee, tt, ww = edges+extra, ts+[Q(1,2)]*len(extra), w+[Q(0)]*(nn-n)
        WR,VR,GR,DR = induced_data(nn,ee,tt,ww)
        _,fine = component_recurrence(nn,WR,VR)
        require(projected_law(fine,n)==base and collision(fine)==collision(base),'one-terminal pruning preserves collision')
        require(V[-1]==VR[-1] and D==DR,'one-terminal pruning source moments')
        COUNTS['one_terminal_pruning_checks'] += 1


def log_interval(x: Q, terms: int = 40) -> tuple[Q, Q]:
    """Rigorous rational enclosure using range reduction and positive atanh tails."""
    require(x >= 1, 'log argument at least one')
    power = 0
    while x >= 2:
        x /= 2
        power += 1
    def series(y):
        r = (y-1)/(y+1)
        lower = 2*sum(r**(2*k+1)/Q(2*k+1) for k in range(terms))
        remainder = 2*r**(2*terms+1)/((2*terms+1)*(1-r*r))
        return lower, lower+remainder
    lo,hi=series(x);l2,h2=series(Q(2))
    return lo+power*l2,hi+power*h2


def run():
    cases = [[Q(1,4)], [Q(1,4),Q(1,4)], [Q(1,9),Q(4,9)],
             [Q(1,4)]*3,[Q(1,4),Q(4,9),Q(9,16)], [Q(4,9)]*4,
             [Q(9,16)]*5,[Q(1,4)]*6]
    path_examples=[]
    for qs in cases:
        q=prod(qs)
        uncond,gamma=bernoulli_oracle(qs)
        require(uncond == q*(1+sum(1-x for x in qs)), 'unconditioned first-failure formula')
        require(gamma==bridge_contact(qs) and 0<=gamma<Q(1,2), 'conditional contact and half bound')
        lo,hi=log_interval(1/q)
        starlo=q*(lo-1+q)/(1-q)**2;starhi=q*(hi-1+q)/(1-q)**2
        require(gamma <= starlo and starhi < Q(1,2), 'certified sharp logarithmic upper')
        COUNTS['certified_logarithmic_bounds'] += 1
        COUNTS['exact_bridge_laws'] += 1
        path_examples.append({'q':str(q),'subedge_probabilities':list(map(str,qs)),'gamma':str(gamma)})
    for p in [Q(1,5),Q(1,2),Q(4,5)]:
        for q in [Q(1,7),Q(1,3),Q(6,7)]:
            rest=[Q(2,3),Q(3,4)]
            old=bridge_contact([p*q]+rest);new=bridge_contact([p,q]+rest)
            total=prod([p,q]+rest)
            require(new-old == total*(1-p)*(1-q)/(1-total)**2 > 0, 'strict refinement identity')
            COUNTS['strict_refinement_identities'] += 1
    # Check common normalization of all five coarse edge states.
    for ts in [[Q(1,2)],[Q(1,2),Q(2,3)],[Q(1,3),Q(3,4),Q(2,5)]]:
        t=prod(ts); C=prod(1/(1-x*x) for x in ts); factor=C*(1-t*t)
        eff=[Q(1),t*t/(1-t*t),t/(1-t*t),t/(1-t*t),t*t/(1-t*t)]
        collapsed=[C*(1-t*t),C*t*t,C*t,C*t,C*t*t]
        require(collapsed==[factor*x for x in eff], 'five-state contraction normalization')
        COUNTS['coarse_edge_state_normalizations'] += 5
    rows=[]
    rows.append(inspect('edge-split',2,[(0,1)],[[Q(1,2)]*2],[Q(1),Q(1)],True))
    rows.append(inspect('edge-three-inhomogeneous',2,[(0,1)],[[Q(1,2),Q(2,3),Q(3,4)]],[Q(2),Q(1)],True))
    rows.append(inspect('path-hidden-source',3,[(0,1),(1,2)],[[Q(1,2)]*2,[Q(2,3),Q(3,4)]],[Q(1),Q(0),Q(3)],True))
    rows.append(inspect('triangle-all-split',3,[(0,1),(1,2),(2,0)],[[Q(1,2)]*2]*3,[Q(1),Q(2),Q(0)],True))
    rows.append(inspect('square-all-split',4,[(0,1),(1,2),(2,3),(3,0)],[[Q(1,2)]*2]*4,[Q(1)]*4))
    diamond=[(0,1),(0,2),(1,2),(1,3),(2,3)]
    rows.append(inspect('overlapping-loops',4,diamond,[[Q(1,2)]*2]+[[Q(1,3)]]*4,[Q(1),Q(0),Q(2),Q(3)],True))
    complete4=[(i,j) for i in range(4) for j in range(i+1,4)]
    rows.append(inspect('complete-four',4,complete4,[[Q(2,3),Q(3,4)]]+[[Q(1,4)]]*5,[Q(1),Q(2),Q(1),Q(0)]))
    cube=[(i,i^(1<<b)) for i in range(8) for b in range(3) if i < (i^(1<<b))]
    rows.append(inspect('cube-one-edge-split',8,cube,[[Q(1,2)]*2]+[[Q(1,4)]]*11,[Q(1)]*8))
    rows.append(inspect('disconnected-source-components',4,[(0,1),(2,3)],[[Q(1,2)]*2,[Q(2,3)]*2],[Q(1),Q(0),Q(2),Q(1)],True))
    pruning_checks()
    require(rows[0]['delta_unchanged']=='7/10' and rows[0]['collision_base']=='23/32' and rows[0]['collision_refined']=='73/100', 'explicit marginal-invariance guard')
    return {'all_exact_checks_passed':True,
            'arithmetic':'Integer spin enumeration, exact rational induced-subgraph recurrences and independent five-state current/ Bernoulli oracles. All current multiplicities are summed.',
            'counts':dict(sorted(COUNTS.items())), 'bridge_examples':path_examples,'models':rows,
            'scope':'Finite identities and normalized laws only. All-size contraction, sharp refinement supremum and infinite-spin marginal passage rely on the written proof. No uniform loop transfer factor, critical lower defect, independent-agent or formal certification.',
            'proof_sha256':hashlib.sha256((UNIT/'work/serial-refinement-current-contact.md').read_bytes()).hexdigest(),
            'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}

if __name__=='__main__':
    print(json.dumps(run(),indent=2,sort_keys=True))
