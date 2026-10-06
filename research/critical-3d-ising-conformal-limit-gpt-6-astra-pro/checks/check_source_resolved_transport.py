"""Exact source-resolved transport, switching, and sharpness checks.

Run: uv run --offline python checks/check_source_resolved_transport.py --output <path>
The unchanged raw-current oracle sums all integer multiplicities. This checker
uses only rational arithmetic; finite fixtures are not a critical-limit proof.
"""
from __future__ import annotations

import argparse
from collections import defaultdict, deque
from fractions import Fraction as Q
import hashlib
import importlib.util
from itertools import combinations, combinations_with_replacement, product
import json
from pathlib import Path

ORACLE_SHA256 = 'b5a6410041d5229b25a50eff1a87e9673f855a732871e58c455963b5e0362bcc'


def require(ok, message):
    if not ok:
        raise AssertionError(message)


def load_oracle():
    path = Path(__file__).with_name('check_separator_contact_signature.py')
    require(hashlib.sha256(path.read_bytes()).hexdigest() == ORACLE_SHA256, 'unchanged oracle before import')
    spec = importlib.util.spec_from_file_location('source_resolved_oracle', path)
    require(spec is not None and spec.loader is not None, 'module loader')
    oracle = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(oracle)
    return oracle


def minimum_contact(left, right, certificate=False):
    """Rectangular max avoiding flow with exact primal and Hall dual checks."""
    left = {s: Q(p) for s, p in left.items() if p}
    right = {s: Q(p) for s, p in right.items() if p}
    require(sum(left.values()) == sum(right.values()) == 1, 'two normalized laws')
    require(all(p > 0 for p in (*left.values(), *right.values())), 'positive support')
    aa, bb = sorted(left), sorted(right)
    nl, nr = len(aa), len(bb)
    src, sink = nl + nr, nl + nr + 1
    capacity = {}
    adjacent = [[] for _ in range(sink + 1)]

    def edge(i, j, value):
        require((i, j) not in capacity, 'unique arc')
        capacity[i, j], capacity[j, i] = Q(value), Q(0)
        adjacent[i].append(j)
        adjacent[j].append(i)

    for i, s in enumerate(aa):
        edge(src, i, left[s])
    for j, t in enumerate(bb):
        edge(nl + j, sink, right[t])
    for i, s in enumerate(aa):
        for j, t in enumerate(bb):
            if not s & t:
                edge(i, nl + j, 2)
    initial = dict(capacity)
    value, rounds = Q(0), 0
    while True:
        parent, todo = {src: src}, deque([src])
        while todo and sink not in parent:
            i = todo.popleft()
            for j in adjacent[i]:
                if j not in parent and capacity[i, j] > 0:
                    parent[j] = i
                    todo.append(j)
        if sink not in parent:
            break
        j, increment = sink, Q(2)
        while j != src:
            increment = min(increment, capacity[parent[j], j])
            j = parent[j]
        j = sink
        while j != src:
            capacity[parent[j], j] -= increment
            capacity[j, parent[j]] += increment
            j = parent[j]
        value += increment
        rounds += 1
    reach = set(parent)
    cut = sum(c for (i, j), c in initial.items() if i in reach and j not in reach)
    require(cut == value, 'flow equals cut')
    flow = {(s, t): initial[i, nl+j] - capacity[i, nl+j]
            for i, s in enumerate(aa) for j, t in enumerate(bb) if not s & t}
    ra = {s: left[s] - sum(flow.get((s, t), 0) for t in bb) for s in aa}
    rb = {t: right[t] - sum(flow.get((s, t), 0) for s in aa) for t in bb}
    deficit = 1 - value
    require(all(v >= 0 for v in (*flow.values(), *ra.values(), *rb.values())), 'nonnegative primal')
    require(sum(ra.values()) == sum(rb.values()) == deficit, 'residual masses')
    require(all(s & t for s in aa for t in bb if ra[s] * rb[t]), 'residual completion meets')
    coupling = {(s, t): flow.get((s, t), 0) + (ra[s] * rb[t] / deficit if deficit else 0)
                for s in aa for t in bb}
    require(all(sum(coupling[s, t] for t in bb) == left[s] for s in aa), 'left completed marginal')
    require(all(sum(coupling[s, t] for s in aa) == right[t] for t in bb), 'right completed marginal')
    require(sum(v for (s, t), v in coupling.items() if s & t) == deficit, 'primal contact value')
    family = {aa[i] for i in range(nl) if i in reach}
    neighbors = {t for s in family for t in bb if not s & t}
    dual = sum((left[s] for s in family), Q(0)) - sum((right[t] for t in neighbors), Q(0))
    require(dual == deficit, 'rectangular Hall value')
    require(all(int(s in family) - int(t in neighbors) <= int(bool(s & t))
                for s in aa for t in bb), 'two-function dual pointwise constraint')
    if certificate:
        return deficit, {'left': {str(s): str(left[s]) for s in aa},
                         'right': {str(t): str(right[t]) for t in bb},
                         'family': sorted(family), 'disjoint_neighbor': sorted(neighbors),
                         'flow': [[s, t, str(v)] for (s, t), v in sorted(flow.items()) if v],
                         'value': str(deficit), 'augmentations': rounds}
    return deficit


def spin_data(n, edges, subset):
    vertices = [i for i in range(n) if subset >> i & 1]
    edges = [e for e in edges if subset >> e[0] & 1 and subset >> e[1] & 1]
    partitions = defaultdict(Q)
    for signs in product((-1, 1), repeat=len(vertices)):
        spin = dict(zip(vertices, signs))
        weight = Q(1)
        for i, j, u, v in edges:
            weight *= Q(u, v) if spin[i] == spin[j] else Q(v, u)
        for mask in range(1 << len(vertices)):
            boundary, character = 0, 1
            for j, i in enumerate(vertices):
                if mask >> j & 1:
                    boundary |= 1 << i
                    character *= spin[i]
            partitions[boundary] += weight * character
    zspin = partitions[0]
    return (zspin / 2**len(vertices))**2, {a: z / zspin for a, z in partitions.items()}


def fixture(oracle, name, n, edges, source, forest=False, boundary_order=None):
    edges = tuple(edges)
    vertices, full = tuple(range(n)), (1 << n) - 1
    w = list(map(Q, source))
    table = oracle.current_table(vertices, edges)
    z0 = sum(table[0])
    W, corr = {}, {}
    for subset in range(1 << n):
        W[subset], corr[subset] = spin_data(n, edges, subset)
    G = lambda a, b, subset=full: corr[subset].get((1 << a) ^ (1 << b), Q(0)) if subset >> a & 1 and subset >> b & 1 else Q(0)
    for boundary, weights in table.items():
        require(Q(sum(weights), z0) == corr[full][boundary], 'raw-current vs independent spin correlation')
    laws = {}
    for a, b in combinations_with_replacement(vertices, 2):
        boundary = (1 << a) ^ (1 << b)
        if not G(a, b):
            continue
        union = oracle.or_convolve(table[boundary], table[0])
        total, law = sum(union), defaultdict(Q)
        for mask, value in enumerate(union):
            if not value:
                continue
            component = next(c for c in oracle.components(vertices, edges, mask) if a in c)
            require(b in component, 'both original marks in component')
            law[sum(1 << x for x in component)] += Q(value, total)
        laws[a, b] = dict(law)
        for x in vertices:
            require(sum(v for s, v in law.items() if s >> x & 1) == G(a, x)*G(x, b)/G(a, b), 'fixed-pair visit identity')
    V = sum(w[a] * w[b] * G(a, b) for a in vertices for b in vertices)
    m4 = sum(w[a]*w[b]*w[c]*w[d]*corr[full][(1<<a)^(1<<b)^(1<<c)^(1<<d)]
             for a, b, c, d in product(vertices, repeat=4))
    delta = (3*V*V-m4)/(2*V*V)
    pairmass = {ab: (1 if ab[0] == ab[1] else 2)*w[ab[0]]*w[ab[1]]*G(*ab)/V for ab in laws}
    mixture = defaultdict(Q)
    for ab, mass in pairmass.items():
        for s, value in laws[ab].items():
            mixture[s] += mass*value
    mixture = {s: p for s, p in mixture.items() if p}
    conditional, physical, strict = {}, {}, []
    channels = disjoint_checks = repeated = 0
    witness = None
    for ab, cd in combinations_with_replacement(laws, 2):
        a, b = ab
        c, d = cd
        four = corr[full][(1<<a)^(1<<b)^(1<<c)^(1<<d)]
        defect = G(a,b)*G(c,d)+G(a,c)*G(b,d)+G(a,d)*G(b,c)-four
        p = defect/(2*G(a,b)*G(c,d))
        cost, cert = minimum_contact(laws[ab], laws[cd], True)
        conditional[ab,cd] = conditional[cd,ab] = cost
        physical[ab,cd] = physical[cd,ab] = p
        nu = {(s,t): ps*pt*W[full]*W[full^(s|t)]/(W[full^s]*W[full^t])
              for s,ps in laws[ab].items() for t,pt in laws[cd].items() if not s&t}
        require(sum(nu.values()) == 1-p, 'fixed-channel switched total from spin U4')
        ra = {s: ps*(1-G(c,d,full^s)/G(c,d)) for s,ps in laws[ab].items()}
        rb = {t: pt*(1-G(a,b,full^t)/G(a,b)) for t,pt in laws[cd].items()}
        require(sum(ra.values()) == sum(rb.values()) == p, 'fixed-channel residual totals')
        for s,ps in laws[ab].items():
            require(sum(nu.get((s,t),0) for t in laws[cd])+ra[s] == ps, 'source-resolved first marginal')
        for t,pt in laws[cd].items():
            require(sum(nu.get((s,t),0) for s in laws[ab])+rb[t] == pt, 'source-resolved second marginal')
        require(cost <= p <= 1, 'conditional certificate below original physical probability')
        mandatory = max(sum(pt for t,pt in laws[cd].items() if t>>x&1) for x in ab)
        require(cost >= mandatory, 'mandatory-source lower bound')
        if forest or len(set(ab+cd)) <= 3:
            require(cost == p, 'exactness on forest or repeated labels')
        if len(set(ab+cd)) <= 3:
            repeated += 1
        if cost < p:
            strict.append([list(ab),list(cd),str(cost),str(p)])
        if name == 'K4' and ab == (0,1) and cd == (2,3):
            require(cost == Q(183,187) and p == Q(285,289), 'exact K4 non-equality')
            witness = cert
        disjoint_checks += len(nu)
        channels += 1
    resolved = sum(pairmass[ab]*pairmass[cd]*conditional[ab,cd] for ab in laws for cd in laws)
    averaged_p = sum(pairmass[ab]*pairmass[cd]*physical[ab,cd] for ab in laws for cd in laws)
    require(averaged_p == delta, 'unchanged original source contraction')
    optimized = Q(0)
    for a,b,c,d in product(vertices, repeat=4):
        candidates=[]
        for pair in (((a,b),(c,d)),((a,c),(b,d)),((a,d),(b,c))):
            ab,cd=map(lambda x:tuple(sorted(x)),pair)
            candidates.append(G(*ab)*G(*cd)*conditional.get((ab,cd),0))
        best=max(candidates)
        four=corr[full][(1<<a)^(1<<b)^(1<<c)^(1<<d)]
        defect=G(a,b)*G(c,d)+G(a,c)*G(b,d)+G(a,d)*G(b,c)-four
        require(2*best <= defect, 'pairing-optimized pointwise minorant')
        if forest or len({a,b,c,d})<=3:
            require(2*best == defect, 'pointwise equality scope')
        optimized+=w[a]*w[b]*w[c]*w[d]*best/V**2
    if boundary_order is not None:
        require(set(i for i in vertices if w[i])<=set(boundary_order), 'specified boundary source support')
        for a,b,c,d in combinations(boundary_order,4):
            ac,bd=tuple(sorted((a,c))),tuple(sorted((b,d)))
            if ac in laws and bd in laws:
                require(all(s&t for s in laws[ac] for t in laws[bd]), 'all alternating supported paths intersect')
        require(optimized==delta, 'planar disk-boundary calibration')
    unmarked=minimum_contact(mixture,mixture)
    F=[sum(w[y]*G(x,y) for y in vertices)for x in vertices]
    star=sum(w[x]*F[x]**3 for x in vertices)/V**2
    require(unmarked<=resolved<=optimized<=delta and star<=resolved, 'all-source hierarchy and source-star domination')
    if forest:
        require(resolved==delta, 'all-source forest exactness')
    if sum(x > 0 for x in w) <= 3:
        require(resolved == optimized == delta, 'all-graph small source support exactness')
    if name=='square':
        require(resolved<optimized==delta, 'pairing optimization can improve source resolution')
    if name=='K4':
        require(optimized==resolved<delta and delta-resolved==Q(81,118976), 'strict all-source K4 gap')
    if name=='independent':
        require(unmarked==0 and resolved==delta==Q(1,3), 'mixing endpoints can lose all finite certificate')
    return {'name':name,'vertices':n,'edges':len(edges),'source':list(map(str,w)),
            'variance':str(V),'delta':str(delta),'unresolved_transport':str(unmarked),
            'source_resolved_transport':str(resolved),'pairing_optimized_transport':str(optimized),
            'source_star':str(star),'fixed_channels':channels,'repeated_channels':repeated,
            'strict_channels':strict,'disjoint_subcoupling_entries':disjoint_checks,
            'single_current_classes':3**len(edges),'K4_primal_dual':witness}


def marked_joint(oracle, n, edges, w):
    edges=tuple(edges);vertices=tuple(range(n))
    table=oracle.current_table(vertices,edges);z=sum(table[0])
    corr=lambda a,b:Q(sum(table.get((1<<a)^(1<<b),())),z)
    V=sum(w[a]*w[b]*corr(a,b)for a,b in product(vertices,repeat=2))
    out=defaultdict(Q)
    for a,b in product(vertices,repeat=2):
        lam=w[a]*w[b]*corr(a,b)/V
        if not lam:continue
        union=oracle.or_convolve(table[(1<<a)^(1<<b)],table[0]);total=sum(union)
        for mask,value in enumerate(union):
            if value:
                comp=next(c for c in oracle.components(vertices,edges,mask)if a in c)
                out[(a,b),sum(1<<x for x in comp)]+=lam*Q(value,total)
    require(sum(out.values())==1,'complete marked probability')
    return dict(out)


def marked_cost_array(joint):
    rows=defaultdict(lambda:defaultdict(Q))
    for (ab,s),p in joint.items():rows[ab][s]+=p
    mass={ab:sum(row.values())for ab,row in rows.items()}
    law={ab:{s:p/mass[ab]for s,p in row.items()}for ab,row in rows.items()}
    result={}
    for ab,cd in combinations_with_replacement(sorted(rows),2):
        val=mass[ab]*mass[cd]*minimum_contact(law[ab],law[cd])
        result[ab,cd]=result[cd,ab]=val
    resolved=sum(result.values())
    vertices=sorted({x for ab in rows for x in ab})
    sym=sum(max(result.get(((a,b),(c,d)),0),result.get(((a,c),(b,d)),0),result.get(((a,d),(b,c)),0))
            for a,b,c,d in product(vertices,repeat=4))
    return result,resolved,sym,mass


def stability_check(oracle):
    cases=[('lost-cross-source',4,[(0,1,2,1),(1,2,2,1),(2,3,2,1)],[1,0,0,1],0b1101),
           ('hidden-ring-vertex',5,[(i,(i+1)%5,2,1)for i in range(5)],[1,2,1,3,0],0b01111),
           ('hidden-K4-vertex',4,[(i,j,2,1)for i,j in combinations(range(4),2)],[1,2,3,0],0b0111)]
    out=[]
    for name,n,edges,w,D in cases:
        require(all(D>>i&1 or w[i]==0 for i in range(n)), 'source support kept')
        smaller=[e for e in edges if D>>e[0]&1 and D>>e[1]&1]
        U=marked_joint(oracle,n,edges,list(map(Q,w)))
        Ud=marked_joint(oracle,n,smaller,list(map(Q,w)))
        tv=sum(abs(U.get(x,0)-Ud.get(x,0))for x in U.keys()|Ud.keys())/2
        escape=sum(p for (ab,S),p in U.items()if S&~D)
        require(tv==escape, 'full marked TV equals exit probability')
        require(all(p<=Ud.get((ab,S),0)for (ab,S),p in U.items()if not S&~D), 'one-sided internal record comparison')
        a,c,cs,lam=marked_cost_array(U);b,d,ds,lamd=marked_cost_array(Ud)
        array=sum(abs(a.get(x,0)-b.get(x,0))for x in a.keys()|b.keys())
        require(array<=4*tv and abs(c-d)<=4*tv and abs(cs-ds)<=12*tv, 'source-resolved marked stability')
        lost=sorted(set(lam)-set(lamd))
        if name=='lost-cross-source':require(lost,'vanishing conditional label actually tested')
        out.append({'name':name,'marked_TV':str(tv),'escape':str(escape),'cost_array_L1':str(array),
                    'resolved_change':str(abs(c-d)),'optimized_change':str(abs(cs-ds)),
                    'lost_pair_labels':lost})
    return out


def polynomial_check():
    def add(a,b,scale=1):
        out=list(a)+[0]*max(0,len(b)-len(a))
        for i,x in enumerate(b): out[i]+=scale*x
        while len(out)>1 and not out[-1]: out.pop()
        return out
    def mul(a,b):
        out=[0]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b): out[i+j]+=x*y
        return out
    def power(a,n):
        out=[1]
        for _ in range(n): out=mul(out,a)
        return out
    z=[1,0,0,4,3]; h=[0,1,2,2,2,1]; z4=[0,0,3,4,0,0,1]
    edge=list(combinations(range(4),2));parts=defaultdict(lambda:[0]*7)
    for mask in range(1<<6):
        boundary=0
        for i,(a,b)in enumerate(edge):
            if mask>>i&1:boundary^=(1<<a)^(1<<b)
        parts[boundary][mask.bit_count()]+=1
    require(parts[0]==z+[0,0] and parts[3]==h+[0] and parts[15]==z4, 'independent full high-temperature subset enumeration')
    numerator=add(add(mul(z,mul(h,h)),mul(mul(z,z),z4),-1),mul([0,2],mul(power([1,0,-1],4),h)))
    expected=mul([0,0,0,4],mul(power([1,-1],5),power([1,1],6)))
    require(numerator==expected, 'all-coupling exact K4 positive numerator identity')
    require(z==mul(power([1,1],2),[1,-2,3]), 'K4 even partition factorization')
    require(h==mul([0,1],mul(power([1,1],2),[1,0,1])), 'K4 pair partition factorization')
    return {'positive_gap_numerator':'4*t^3*(1-t)^5*(1+t)^6',
            'identity':'z*h^2-z^2*z4+2*t*(1-t^2)^4*h', 'method':'exact integer polynomial coefficients'}


def abstract_check():
    alphabet=(0,1,2,3)
    cases=0
    for aa in combinations(alphabet,3):
        for bb in combinations(alphabet,3):
            for leftweights,rightweights in (((1,2,3),(3,1,2)),((2,1,1),(1,2,1))):
                left={a:Q(w,sum(leftweights))for a,w in zip(aa,leftweights)}
                right={b:Q(w,sum(rightweights))for b,w in zip(bb,rightweights)}
                got=minimum_contact(left,right)
                brute=Q(0)
                for mask in range(1<<len(aa)):
                    fam=[a for i,a in enumerate(aa)if mask>>i&1]
                    nbr={b for a in fam for b in bb if not a&b}
                    brute=max(brute,sum((left[a]for a in fam),Q(0))-sum((right[b]for b in nbr),Q(0)))
                require(brute==got, 'independent exhaustive rectangular Hall check')
                cases+=1
    p={1:Q(1)};q={1:Q(1,2),2:Q(1,2)};q2={1:Q(3,5),2:Q(2,5)}
    require(minimum_contact(p,q2)-minimum_contact(p,q)==Q(1,10), 'one-marginal TV constant one is sharp')
    return {'rectangular_laws':cases,'Hall_subsets':8*cases,'sharp_one_marginal_TV':'1/10',
            'empty_observation_included':True}


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',required=True,type=Path)
    args=parser.parse_args()
    oracle=load_oracle()
    fixtures=[
        ('independent',3,[],[1,1,1],True,None),
        ('unequal-tree',5,[(0,1,2,1),(1,2,3,2),(1,3,4,1),(3,4,5,3)],[1,0,2,1,3],True,None),
        ('zero-disconnected',4,[(0,1,1,1),(1,2,2,1)],[1,1,0,2],True,None),
        ('square',4,[(0,1,2,1),(1,2,2,1),(2,3,2,1),(3,0,2,1)],[1,1,1,1],False,[0,1,2,3]),
        ('unequal-disk',5,[(0,1,2,1),(1,2,3,2),(2,3,4,1),(3,0,5,3),(0,4,2,1),(2,4,3,1)],[1,2,1,3,0],False,[0,1,2,3]),
        ('K4',4,[(i,j,2,1)for i,j in combinations(range(4),2)],[1,1,1,1],False,None),
        ('three-source-K4',4,[(i,j,2,1)for i,j in combinations(range(4),2)],[1,0,2,3],False,None),
    ]
    reports=[fixture(oracle,*entry)for entry in fixtures]
    out={'unit':'Ising 3.3.1','baseline':'ddff5bbf64b1068af6b1abfe727342a64bf02927',
         'fixture':reports,'abstract':abstract_check(),'symbolic_K4':polynomial_check(),
         'marked_stability':stability_check(oracle),
         'totals':{'graphs':len(reports),'fixed_channels':sum(x['fixed_channels']for x in reports),
                   'repeated_channels':sum(x['repeated_channels']for x in reports),
                   'disjoint_subcoupling_entries':sum(x['disjoint_subcoupling_entries']for x in reports)},
         'oracle_sha256':ORACLE_SHA256,'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
         'scope':'Full finite proof with exact spin/current and primal/dual checks. No original critical positivity or formal certification.'}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
    print(json.dumps(out['totals'],sort_keys=True))


if __name__=='__main__':
    main()
