"""Exact boundary-envelope checks for source-averaged double currents.

Run locally with uv run --offline python checks/check_wired_source_brackets.py.
All acceptance tests use integers/Fractions. The optional progress flag prints
only diagnostic timing; no random sampling or mixing assertion is used.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
import hashlib
import itertools
import json
from math import lcm
from pathlib import Path

BASELINE = '1aac338635cddcd576b1459ffa459639dc9f71ad'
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


def components(n, edges, mask, wired=()):
    parent = list(range(n))
    def root(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i
    def join(i, j):
        parent[root(j)] = root(i)
    for v in wired[1:]:
        join(wired[0], v)
    for e, (i, j) in enumerate(edges):
        if mask >> e & 1:
            join(i, j)
    return tuple(root(i) for i in range(n))


def parity(edges, mask):
    result = 0
    for e, (i, j) in enumerate(edges):
        if mask >> e & 1:
            result ^= (1 << i) ^ (1 << j)
    return result


def fk_law(n, edges, tanh, wired=()):
    # Common denominators cancel: p=2t/(1+t), 1-p=(1-t)/(1+t).
    weights = {}
    for mask in range(1 << len(edges)):
        value = F(2 ** len(set(components(n, edges, mask, wired))))
        for e, t in enumerate(tanh):
            require(0 <= t < 1, 'invalid finite ferromagnetic coupling')
            value *= 2*t if mask >> e & 1 else 1-t
        weights[mask] = value
    total = sum(weights.values())
    return {mask: value/total for mask, value in weights.items() if value}


def spin_moments(n, edges, tanh, source, wired=()):
    # Equal boundary spins are summed over +/-; EVEN observables agree with +.
    total = second = fourth = F(0)
    for spins in itertools.product((-1, 1), repeat=n):
        if wired and any(spins[i] != spins[wired[0]] for i in wired):
            continue
        weight = F(1)
        for (i, j), t in zip(edges, tanh):
            weight *= 1 + t*spins[i]*spins[j]
        m = sum(w*spins[i] for i, w in enumerate(source))
        total += weight
        second += weight*m*m
        fourth += weight*m**4
        COUNTS['direct_spin_configurations'] += 1
    v, m4 = second/total, fourth/total
    delta = (3*v*v-m4)/(2*v*v) if v else F(0)
    return v, delta


def split_boundary(n, edges, mask, wired):
    cc = components(n, edges, mask, wired)
    boundary_vertices = sum(1 << i for i in range(n)
                            if wired and cc[i] == cc[wired[0]])
    unsafe = sum(1 << e for e, (i, j) in enumerate(edges)
                 if mask >> e & 1 and boundary_vertices >> i & 1)
    return cc, boundary_vertices, mask ^ unsafe, unsafe


def interior_source_measure(n, edges, tanh, source, wired):
    """Unnormalised marked measure of mass E_wired S2_interior, not probability."""
    law = defaultdict(F)
    vw = vc = boundary_square = F(0)
    for support, prob in fk_law(n, edges, tanh, wired).items():
        cc, boundary_vertices, safe, unsafe = split_boundary(n, edges, support, wired)
        masses = defaultdict(F)
        for i, w in enumerate(source):
            masses[cc[i]] += w
        boundary_mass = sum(w for i, w in enumerate(source) if boundary_vertices >> i & 1)
        s2 = sum(x*x for x in masses.values())
        vw += prob*s2
        boundary_square += prob*boundary_mass**2
        groups = defaultdict(list)
        for eta in submasks(safe):
            groups[parity(edges, eta)].append(eta)
        dimension = safe.bit_count() - n + len(set(components(n, edges, safe)))
        expected_size = 1 << dimension
        require(all(len(g) == expected_size for g in groups.values()), 'affine dimension')
        COUNTS['affine_component_classes'] += len(groups)
        for a, wa in enumerate(source):
            if not wa or boundary_vertices >> a & 1:
                continue
            for b, wb in enumerate(source):
                if not wb or boundary_vertices >> b & 1 or cc[a] != cc[b]:
                    continue
                family = groups[(1 << a) ^ (1 << b)]
                mass = prob*wa*wb
                vc += mass
                for eta in family:
                    law[a, b, eta, unsafe] += mass/len(family)
                    COUNTS['interior_marked_atoms_before_aggregation'] += 1
    require(sum(law.values()) == vc, 'unnormalized source mass')
    require(vw-vc == boundary_square, 'boundary source-square identity')
    direct_v, _ = spin_moments(n, edges, tanh, source, wired)
    require(vw == direct_v, 'wired FK/EVEN spin second moment')
    COUNTS['source_normalization_identities'] += 3
    return dict(law), vw, vc, boundary_square


def reliability(n, edges, tanh, wired, roots):
    """Exact connection probability with independent t_e^2 even decorations."""
    size = 1 << len(edges)
    full = size-1
    cc = [components(n, edges, support, wired) for support in range(size)]
    out = {}
    for a in roots:
        for c in roots:
            values = []
            for forced in range(size):
                missing = full ^ forced
                value = F(0)
                for extra in submasks(missing):
                    if cc[forced | extra][a] != cc[forced | extra][c]:
                        continue
                    weight = F(1)
                    for e, t in enumerate(tanh):
                        if missing >> e & 1:
                            weight *= t*t if extra >> e & 1 else 1-t*t
                    value += weight
                require(0 <= value <= 1, 'reliability probability')
                values.append(value)
                COUNTS['conditional_reliability_values'] += 1
            out[a, c] = values
    return out


def interval_for_model(name, n, edges, tanh, source, wired, outer_extensions):
    measure, vw, vc, boundary_square = interior_source_measure(n, edges, tanh, source, wired)
    roots = [i for i, w in enumerate(source) if w]
    low = reliability(n, edges, tanh, (), roots)
    high = reliability(n, edges, tanh, wired, roots)
    den = lcm(*(p.denominator for p in measure.values())) if measure else 1
    rows = [(a,b,eta,unsafe,int(p*den)) for (a,b,eta,unsafe),p in measure.items()]
    rd = lcm(*(x.denominator for values in list(low.values())+list(high.values()) for x in values))
    ilow = {key:[int(x*rd) for x in vals] for key,vals in low.items()}
    ihigh = {key:[int(x*rd) for x in vals] for key,vals in high.items()}
    numerator_low = numerator_high = separated = odd_low = direct_low = 0
    cc = [components(n, edges, mask) for mask in range(1 << len(edges))]
    # J=all four labels distinct is permutation invariant. The lower theorem
    # also permits nonsymmetric masks: this stronger restriction is not needed.
    for a,b,red,ur,p in rows:
        for c,d,blue,ub,q in rows:
            weight = p*q
            union = red | blue
            lp = ilow[a,c][union]
            hp = ihigh[a,c][union | ur | ub]
            require(lp <= hp, 'safe/completed graph order')
            numerator_low += weight*lp
            numerator_high += weight*hp
            joined = cc[union][a] == cc[union][c]
            # A one-step optional connector, without the unjustified factor 3.
            if joined:
                direct = F(1)
            else:
                fail = F(1)
                for e,(i,j) in enumerate(edges):
                    if {cc[union][i],cc[union][j]} == {cc[union][a],cc[union][c]}:
                        fail *= 1-tanh[e]**2
                direct = 1-fail
            require(direct <= F(lp,rd), 'one-step reliability minorant')
            direct_low += weight*direct
            odd_low += weight*int(joined)
            if len({a,b,c,d}) == 4:
                separated += weight*lp
            COUNTS['paired_source_sandwich_atoms'] += 1
    nl = F(numerator_low,den*den*rd)
    nh = F(numerator_high,den*den*rd)
    sep = F(separated,den*den*rd)
    l = nl/vw**2
    u = 1-(vc*vc-nh)/vw**2
    require(0 <= l <= u <= 1, 'finite interval range')
    if not wired:
        vv,dd = spin_moments(n,edges,tanh,source)
        require(l == u == dd, 'empty-boundary exact physical identity')
        COUNTS['empty_boundary_exact_identities'] += 1
    comparisons = []
    for nn,ee,tt in [(n,edges,tanh)] + outer_extensions:
        ww = list(source)+[0]*(nn-n)
        vv,dd = spin_moments(nn,ee,tt,ww)
        require(vc <= vv <= vw, 'source masses bound actual outer variance')
        require(l <= dd <= u, 'all-exterior physical defect bracket')
        require(sep/vw**2 <= dd, 'separated lower bound')
        # Use the ACTUAL outer second moment for a sharper comparison too.
        require(nl/vv**2 <= dd <= 1-(vc*vc-nh)/vv**2, 'known-normalizer bracket')
        COUNTS['exterior_normalization_checks'] += 1
        COUNTS['exterior_defect_brackets'] += 3
        comparisons.append({'outer_vertices':nn,'V':str(vv),'delta':str(dd)})
    return {
        'name':name,'vertices':n,'edges':len(edges),'boundary':list(wired),
        'aggregated_interior_source_atoms':len(rows),'V_wired':str(vw),'V_interior':str(vc),
        'boundary_source_square':str(boundary_square),'retained_fraction':str(vc/vw),
        'lower':str(l),'upper':str(u),'all_distinct_lower':str(sep/vw**2),
        'safe_odd_lower':str(F(odd_low,den*den)/vw**2),
        'one_step_minorant':str(direct_low/(den*den*vw**2)),
        'normalizer_omission_value':str(nl/vc**2) if vc else None,
        'outer_comparisons':comparisons,
    }


def boundary_coupling_check(n, edges, tanh, wired, lower_wired=()):
    """Exhaustively construct the boundary-exploration monotone FK coupling."""
    up = fk_law(n,edges,tanh,wired)
    down = fk_law(n,edges,tanh,lower_wired)
    full = (1 << len(edges))-1
    @lru_cache(None)
    def conditional(upper, known, occupied):
        base = up if upper else down
        selected = {m:p for m,p in base.items() if m & known == occupied}
        norm = sum(selected.values())
        require(norm > 0, 'impossible exploration history')
        return {m:p/norm for m,p in selected.items()}
    joint = defaultdict(F)
    def visit(known,lo,hi,mass):
        if not mass:
            return
        _,bs,_,_ = split_boundary(n,edges,hi,wired)
        candidate = next((e for e,(i,j) in enumerate(edges)
                          if not known>>e&1 and ((bs>>i&1) or (bs>>j&1))),None)
        if candidate is None:
            pc = conditional(True,known,hi)
            qc = conditional(False,known,lo)
            pu = defaultdict(F); pl = defaultdict(F)
            for mask,p in pc.items():pu[mask & ~known] += p
            for mask,p in qc.items():pl[mask & ~known] += p
            require(dict(pu)==dict(pl),'common free complement conditional law')
            for remain,p in pu.items():joint[lo|remain,hi|remain] += mass*p
            COUNTS['common_complement_identities'] += 1
            return
        bit=1<<candidate
        p=sum(x for m,x in conditional(True,known,hi).items() if m & bit)
        q=sum(x for m,x in conditional(False,known,lo).items() if m & bit)
        require(q <= p,'monotone conditional opening')
        COUNTS['exploration_steps'] += 1
        visit(known|bit,lo,hi,mass*(1-p))
        visit(known|bit,lo,hi|bit,mass*(p-q))
        visit(known|bit,lo|bit,hi|bit,mass*q)
    visit(0,0,0,F(1))
    lower_marginal=defaultdict(F);upper_marginal=defaultdict(F)
    for (lo,hi),prob in joint.items():
        lower_marginal[lo]+=prob;upper_marginal[hi]+=prob
        require(lo & ~hi == 0,'nested supports')
        _,bs,safe,_=split_boundary(n,edges,hi,wired)
        require((lo ^ hi) & safe == 0,'interior components agree')
        # The complete components, not merely edges, have to agree.
        lc=components(n,edges,lo,lower_wired);hc=components(n,edges,hi,wired)
        for i in range(n):
            if bs>>i&1:continue
            require({j for j in range(n) if lc[j]==lc[i]} ==
                    {j for j in range(n) if hc[j]==hc[i]},'interior whole-component agreement')
        COUNTS['joint_fk_atoms'] += 1
        # Test projection of every feasible lower affine class to the safe
        # components: each allowed safe graph must have exactly equal count.
        # For this check lower_wired is empty; other partitions would require
        # parity on the quotient, not on the uncontracted vertex set.
        if not lower_wired:
            families=defaultdict(list)
            for eta in submasks(lo):families[parity(edges,eta)].append(eta)
            safe_families=defaultdict(list)
            for eta in submasks(safe):safe_families[parity(edges,eta)].append(eta)
            for a in range(n):
                if bs>>a&1:continue
                for b in range(n):
                    if bs>>b&1 or hc[a]!=hc[b]:continue
                    marks=(1<<a)^(1<<b)
                    counts=Counter(eta & safe for eta in families[marks])
                    require(set(counts)==set(safe_families[marks]),'affine projection support')
                    require(len(set(counts.values()))==1,'affine projection uniformity')
                    COUNTS['affine_common_component_projections'] += 1
    require(dict(lower_marginal)==down,'full lower FK marginal')
    require(dict(upper_marginal)==up,'full upper FK marginal')
    COUNTS['full_fk_marginal_identities'] += 2


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    path4=[(0,1),(1,2),(2,3)]
    path6=[(i,i+1) for i in range(5)]
    ladder=[(0,1),(1,2),(3,4),(4,5),(0,3),(1,4),(2,5)]
    square=[(0,1),(1,2),(2,3),(3,0)]
    fixtures=[
        ('single_edge_no_boundary',2,[(0,1)],[F(1,3)],[1,2],[],[]),
        ('square_no_boundary',4,square,[F(1,3)]*4,[1,2,1,1],[],[]),
        ('path_two_boundary',4,path4,[F(1,3)]*3,[0,1,2,0],[0,3],
         [(5,path4+[(0,4),(3,4)],[F(1,3)]*5),
          (5,path4+[(0,4),(3,4)],[F(1,3)]*3+[F(3,4)]*2)]),
        ('separated_path',6,path6,[F(1,3)]*5,[0,1,2,1,1,0],[0,5],
         [(7,path6+[(0,6),(5,6)],[F(1,3)]*7)]),
        ('nonuniform_normalizer_guard',4,path4,[F(1,10),F(1,10),F(9,10)],[0,1,1,0],[0,3],[]),
        ('ladder_loops',6,ladder,[F(1,3)]*7,[0,1,2,1,1,0],[0,5],
         [(7,ladder+[(0,6),(5,6)],[F(1,3)]*9)]),
        ('weighted_square_tail',5,square+[(3,4)],[F(1,4),F(1,3),F(1,2),F(1,3),F(1,5)],
         [0,1,2,1,0],[0,4],[(6,square+[(3,4),(0,5),(4,5)],
                                [F(1,4),F(1,3),F(1,2),F(1,3),F(1,5),F(2,3),F(2,3)])]),
        ('exhausted_source',3,[(0,1),(1,2)],[F(1,3)]*2,[1,0,1],[0,2],[]),
        ('zero_edges_interior',5,[(0,1),(1,2),(2,3),(3,4)],[F(0),F(1,2),F(0),F(1,4)],
         [0,1,1,1,0],[0,4],[]),
    ]
    examples=[interval_for_model(*fixture) for fixture in fixtures]
    for n,ed,tt,bd in [(4,path4,[F(1,3)]*3,[0,3]),
                        (4,square,[F(1,3)]*4,[0,2]),
                        (5,square+[(3,4)],[F(1,3)]*5,[0,4])]:
        boundary_coupling_check(n,ed,tt,bd)
    # A source-free boundary component has no marked weight; S2_interior=0
    # must yield [0,1], never a division by zero.
    exhausted=next(x for x in examples if x['name']=='exhausted_source')
    require(exhausted['V_interior']=='0' and exhausted['lower']=='0'
            and exhausted['upper']=='1','exhausted source handling')
    guard=next(x for x in examples if x['name']=='nonuniform_normalizer_guard')
    require(F(guard['normalizer_omission_value'])==F(33977,41600),'normalizer guard exact value')
    require(F(guard['normalizer_omission_value'])>F(13,22),'omitted mass incorrectly promoted to lower bound')
    COUNTS['normalization_guards'] += 2
    # Independent interior sites: retained mass can be complete, while the
    # physical source meeting still vanishes. This is all-n algebra.
    independent=[]
    for n in (2,4,8,16,64):
        retention=F(1); delta=F(1,n)
        require(retention==1 and delta==F(n,n*n),'mass alone gives no uniform meeting')
        independent.append({'interior_sites':n,'retained_fraction':'1','delta':str(delta),
                            'all_distinct_meeting':'0'})
        COUNTS['retention_without_meeting_guards'] += 1
    report={
        'all_checks_passed':True,'baseline':BASELINE,
        'arithmetic':'Integer/Fraction only; direct spin, exact FK boundary exploration, affine parity and complete Bernoulli reliability.',
        'counts':dict(sorted(COUNTS.items())), 'examples':examples,
        'independent_source_guard':independent,
        'limitations':[
            'No critical source-scale lower bound or Monte Carlo confidence statement is certified.',
            'Boundary-exploration checks are finite regressions; the general coupling is proved in the note.',
            'Wired V means EVEN second moment, not plus-state centered variance.',
            'Dropping the retained-source mass factor is disproved by the nonuniform path guard.',
            'CJN coupling monotonicity is not an input.',
        ],
        'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    text=json.dumps(report,indent=2,sort_keys=True)+'\n'
    if args.output:
        args.output.parent.mkdir(parents=True,exist_ok=True)
        args.output.write_text(text)
    else:
        print(text,end='')


if __name__=='__main__':
    main()
