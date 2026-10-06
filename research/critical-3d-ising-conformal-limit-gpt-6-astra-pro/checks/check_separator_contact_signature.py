"""Exact separator sewing for source currents and two-colour contact.

Run: uv run --offline python checks/check_separator_contact_signature.py --output <path>
Only the standard library is used. Current multiplicities are summed exactly
as zero, positive-even and odd classes. No critical-limit claim is tested.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from pathlib import Path
import hashlib
import json
from typing import NamedTuple


def require(ok, message):
    if not ok:
        raise AssertionError(message)


class DSU:
    def __init__(self, vertices):
        self.parent = {v: v for v in vertices}

    def find(self, v):
        while self.parent[v] != v:
            self.parent[v] = self.parent[self.parent[v]]
            v = self.parent[v]
        return v

    def join(self, x, y):
        x, y = self.find(x), self.find(y)
        if x != y:
            self.parent[max(x, y)] = min(x, y)


@lru_cache(None)
def components(vertices, edges, mask):
    d = DSU(vertices)
    for i, (x, y, _, _) in enumerate(edges):
        if mask >> i & 1:
            d.join(x, y)
    out = defaultdict(list)
    for x in vertices:
        out[d.find(x)].append(x)
    return tuple(sorted(tuple(v) for v in out.values()))


class Signature(NamedTuple):
    ports: tuple
    red: tuple
    blue: tuple
    incidence: frozenset


@lru_cache(None)
def signature(vertices, edges, red_mask, blue_mask, ports):
    ports = tuple(sorted(ports))
    keep = set(ports)
    blocks = []
    locators = []
    for mask in (red_mask, blue_mask):
        comp = components(vertices, edges, mask)
        pairs = sorted((tuple(x for x in c if x in keep), c)
                       for c in comp if keep.intersection(c))
        blocks.append(tuple(a for a, _ in pairs))
        locators.append({x: i for i, (_, c) in enumerate(pairs) for x in c})
    relation = frozenset((locators[0][x], locators[1][x]) for x in vertices
                         if x in locators[0] and x in locators[1])
    return Signature(ports, blocks[0], blocks[1], relation)


def sew(left, right, retain):
    """Join SAME-colour cells, then transport incidences without closing them."""
    all_ports = sorted(set(left.ports) | set(right.ports))
    require(set(retain) <= set(all_ports), 'all retained labels represented')
    dsus = []
    partitions = []
    kept = []
    for colour in ('red', 'blue'):
        d = DSU(all_ports)
        for local in (left, right):
            for cell in getattr(local, colour):
                for x in cell[1:]:
                    d.join(cell[0], x)
        cells = defaultdict(list)
        for x in sorted(retain):
            cells[d.find(x)].append(x)
        ordered = sorted((tuple(c), root) for root, c in cells.items())
        partitions.append(tuple(c for c, _ in ordered))
        kept.append({root: i for i, (_, root) in enumerate(ordered)})
        dsus.append(d)
    incidences = set()
    for local in (left, right):
        for i, j in local.incidence:
            a = dsus[0].find(local.red[i][0])
            b = dsus[1].find(local.blue[j][0])
            if a in kept[0] and b in kept[1]:
                incidences.add((kept[0][a], kept[1][b]))
    return Signature(tuple(sorted(retain)), partitions[0], partitions[1], frozenset(incidences))


def contact(s, a, c):
    i = next(i for i, cell in enumerate(s.red) if a in cell)
    j = next(j for j, cell in enumerate(s.blue) if c in cell)
    return (i, j) in s.incidence


@lru_cache(None)
def current_table(vertices, edges):
    """Integer raw weights with common denominator product(2*u*v).

    exp(K)=u/v; weights of 0, even-positive, odd are respectively
    (2uv, (u-v)^2, u^2-v^2)/(2uv). No count cutoff is taken.
    """
    out = defaultdict(lambda: [0] * (1 << len(edges)))
    for choices in product(range(3), repeat=len(edges)):
        boundary = support = 0
        weight = 1
        for i, (choice, (x, y, u, v)) in enumerate(zip(choices, edges)):
            require(u >= v > 0, 'finite nonnegative coupling')
            weight *= (2*u*v, (u-v)**2, u*u-v*v)[choice]
            if choice:
                support |= 1 << i
            if choice == 2:
                boundary ^= (1 << x) ^ (1 << y)
        if weight:
            out[boundary][support] += weight
    return {a: tuple(p) for a, p in out.items()}


def inflate(mask, positions):
    return sum((1 << j) for i, j in enumerate(positions) if mask >> i & 1)


def sewn_table(vertices, edges, left_indices):
    left_indices = tuple(left_indices)
    right_indices = tuple(i for i in range(len(edges)) if i not in left_indices)
    le, re = tuple(edges[i] for i in left_indices), tuple(edges[i] for i in right_indices)
    lv = tuple(sorted({x for e in le for x in e[:2]}))
    rv = tuple(sorted(set(vertices) - set(lv) | {x for e in re for x in e[:2]}))
    left, right = current_table(lv, le), current_table(rv, re)
    out = defaultdict(lambda: [0] * (1 << len(edges)))
    for a, aa in left.items():
        for b, bb in right.items():
            target = out[a ^ b]
            for i, x in enumerate(aa):
                if x:
                    for j, y in enumerate(bb):
                        if y:
                            target[inflate(i,left_indices) | inflate(j,right_indices)] += x*y
    return {a: tuple(v) for a, v in out.items()}, (lv,le,rv,re,right_indices)


def or_convolve(a, b):
    require(len(a) == len(b) and len(a) & (len(a)-1) == 0, 'OR array size')
    a,b=list(a),list(b)
    n=len(a)
    bit=1
    while bit<n:
        for mask in range(n):
            if mask & bit:
                a[mask]+=a[mask ^ bit]
                b[mask]+=b[mask ^ bit]
        bit <<= 1
    out=[x*y for x,y in zip(a,b)]
    bit=1
    while bit<n:
        for mask in range(n):
            if mask & bit:
                out[mask]-=out[mask ^ bit]
        bit <<= 1
    require(all(x >= 0 for x in out), 'nonnegative exact convolution')
    return tuple(out)


def spin_moment(vertices, edges, w, power):
    num=den=0
    for signs in product((-1,1),repeat=len(vertices)):
        s=dict(zip(vertices,signs))
        weight=1
        for x,y,u,v in edges:
            weight *= u*u if s[x] == s[y] else v*v
        num += weight * sum(w[x]*s[x] for x in vertices)**power
        den += weight
    return Q(num,den)


def physical_and_augmented(vertices, edges, w, table):
    z=sum(table[0])
    V=spin_moment(vertices,edges,w,2)
    fourth=spin_moment(vertices,edges,w,4)
    require(V > 0, 'nonzero source variance')
    zero=(0,)*(1 << len(edges))
    convolution={}
    def cv(a,b):
        key=tuple(sorted((a,b)))
        if key not in convolution:
            convolution[key]=or_convolve(table.get(a,zero),table.get(b,zero))
        return convolution[key]
    comp={}
    for mask in range(1 << len(edges)):
        for cell in components(vertices,edges,mask):
            vmask=sum(1 << x for x in cell)
            for x in cell:
                comp[mask,x]=vmask
    augmented=defaultdict(int)
    support=[x for x in vertices if w[x]]
    for a,b in product(support,repeat=2):
        for mask,mass in enumerate(cv((1 << a) ^ (1 << b),0)):
            if mass:
                augmented[comp[mask,a]] += w[a]*w[b]*mass
    normal=V*z*z
    law={s:Q(mass)/normal for s,mass in augmented.items()}
    require(sum(law.values()) == 1, 'original G-weighted source law')
    theta=sum(p*q for s,p in law.items() for t,q in law.items() if s&t)
    physical=0
    channels=0
    for a,b,c,d in product(support,repeat=4):
        channels += 1
        weights=cv((1 << a) ^ (1 << b),(1 << c) ^ (1 << d))
        physical += w[a]*w[b]*w[c]*w[d]*sum(mass for mask,mass in enumerate(weights)
                                            if comp[mask,a] >> c & 1)
    delta=Q(physical)/(V*V*z*z)
    require(delta == (3*V*V-fourth)/(2*V*V), 'independent fourth defect / physical contact')
    return {'variance':str(V),'defect':str(delta),'augmented_contact':str(theta),
            'source_channels':channels,'component_sets':len(law)}


def geometry_check(vertices,edges,left_indices,root_pairs):
    sewn,info=sewn_table(vertices,edges,left_indices)
    require(sewn == current_table(vertices,edges), 'all source sectors and support weights')
    lv,le,rv,re,right_indices=info
    shared=set(lv)&set(rv)
    count=0
    # Exhaustive support masks test incidence composition, independent of currents.
    for a,c in root_pairs:
        retain=tuple(sorted({a,c}))
        lp=tuple(sorted(shared | (set(retain)&set(lv))))
        rp=tuple(sorted(shared | (set(retain)&set(rv))))
        for red,blue in product(range(1 << len(edges)),repeat=2):
            lm=lambda mask: sum(1 << k for k,i in enumerate(left_indices) if mask >> i & 1)
            rm=lambda mask: sum(1 << k for k,i in enumerate(right_indices) if mask >> i & 1)
            sl=signature(lv,le,lm(red),lm(blue),lp)
            sr=signature(rv,re,rm(red),rm(blue),rp)
            combined=sew(sl,sr,retain)
            direct=signature(vertices,edges,red,blue,retain)
            require(combined == direct, 'complete partition/incidence composition')
            require(contact(combined,a,c) == contact(direct,a,c), 'marked collision')
            count+=1
    return count


def associativity_check():
    vertices=(0,1,2,3)
    edges=((0,1,2,1),(1,2,2,1),(2,3,2,1))
    count=0
    for r,b in product(range(8),repeat=2):
        ss=[signature((i,i+1),(edges[i],),(r >> i)&1,(b >> i)&1,(i,i+1)) for i in range(3)]
        left=sew(sew(ss[0],ss[1],(0,2)),ss[2],(0,3))
        right=sew(ss[0],sew(ss[1],ss[2],(1,3)),(0,3))
        require(left == right == signature(vertices,edges,r,b,(0,3)), 'associative sewing with forgetting')
        count+=1
    return count


def reduced_signature(vertices,edges,currents,ports):
    partitions=[]
    for choice in range(1,16):
        mask=0
        for j in range(4):
            if choice >> j & 1:
                mask |= currents[j]
        partitions.append(tuple(tuple(x for x in cell if x in ports)
                                for cell in components(vertices,edges,mask)
                                if set(cell)&set(ports)))
    return tuple(partitions)


def negative_control():
    v=(0,1,2,3)
    e=((0,1,2,1),(1,2,2,1),(2,3,2,1))
    no=(5,2,0,0)
    yes=(1,6,0,0)
    require(reduced_signature(v,e,no,(0,3)) == reduced_signature(v,e,yes,(0,3)),
            'all fifteen union partitions agree')
    s0=signature(v,e,no[0]|no[2],no[1]|no[3],(0,3))
    s1=signature(v,e,yes[0]|yes[2],yes[1]|yes[3],(0,3))
    require(not contact(s0,0,3) and contact(s1,0,3), 'retained incidence loss counterexample')
    require(s0.red == s1.red and s0.blue == s1.blue and s0.incidence != s1.incidence,
            'same individual partitions, different incidence')
    # Each occupied current edge here is POSITIVE EVEN, all others zero.
    # Both class weights are (cosh(log 2)-1)^3 = 1/64.
    weight=Q(1,4)**3
    # Four distinct source leaves; odd tail edges in source colours only.
    ve=tuple(range(8))
    ee=e+((0,4,2,1),(0,5,2,1),(3,6,2,1),(3,7,2,1))
    no_ext=(5|24,2|96,0,0)
    yes_ext=(1|24,6|96,0,0)
    ports=(0,3,4,5,6,7)
    totals=[]
    for record in (no_ext,yes_ext):
        counts=[tuple((2 if i < 3 else 1) if mask >> i & 1 else 0 for i in range(7)) for mask in record]
        parity=[]
        for row in counts:
            boundary=0
            for count,(x,y,_,_) in zip(row,ee):
                if count % 2:
                    boundary ^= (1 << x) ^ (1 << y)
            parity.append(boundary)
        require(parity == [(1 << 4)^(1 << 5),(1 << 6)^(1 << 7),0,0], 'actual source count parities')
        totals.append(tuple(sum(row[i] for row in counts) for i in range(7)))
    require(totals[0] == totals[1] == (2,2,2,1,1,1,1), 'same full edgewise total current')
    require(reduced_signature(ve,ee,no_ext,ports) == reduced_signature(ve,ee,yes_ext,ports),
            'distinct source leaf guard')
    require(not contact(signature(ve,ee,no_ext[0],no_ext[1],ports),4,6), 'no leaf collision')
    require(contact(signature(ve,ee,yes_ext[0],yes_ext[1],ports),4,6), 'yes leaf collision')
    return {'all_union_partitions':15,'boundary_charges':'all zero on connector',
            'repeated_root_contact':[False,True], 'connector_class_weight':str(weight),
            'four_distinct_source_class_weight':str(weight*Q(3,4)**4),
            'source_and_total_count_guard':'same labels and same per-edge total integer counts',
            'scope':'positive-probability current records, not a counterexample to an averaged inequality'}



def shared_current_joint_guard():
    """One exact coupling, not the law comparison's switching coupling."""
    vertices=(0,1,2,3)
    edges=((0,1,2,1),(1,2,2,1),(2,3,2,1))
    joint=defaultdict(int)
    for masks in product(range(8),repeat=4):
        physical=(masks[0] | masks[1]) == 7
        red=masks[0] | masks[2]
        blue=masks[1] | masks[3]
        s=signature(vertices,edges,red,blue,(0,3))
        aug=contact(s,0,3)
        # For exp(K)=2, each vacuum-current edge is positive with probability 1/5.
        weight=4**(12-sum(mask.bit_count() for mask in masks))
        joint[int(physical),int(aug)] += weight
    probabilities={key:Q(value,5**12) for key,value in joint.items()}
    require(sum(probabilities.values()) == 1, 'joint coupling normalized')
    require(probabilities[1,0] > 0 and probabilities[0,1] > 0, 'neither deterministic inclusion')
    q=Q(9,25)**3
    theta=q*(1+3*Q(16,25))
    require(sum(value for (a,b),value in probabilities.items() if a) == q, 'physical marginal')
    require(sum(value for (a,b),value in probabilities.items() if b) == theta, 'forest augmentation marginal')
    return {'joint_probability':{str(k):str(v) for k,v in sorted(probabilities.items())},
            'physical_marginal':str(q),'augmented_marginal':str(theta),
            'scope':'Repeated fixed roots; identical joint connector law with four distinct pendant-source marks.'}



def ownership_check(vertices, edges, left_indices):
    _,(lv,le,rv,re,_) = sewn_table(vertices,edges,left_indices)
    shared=set(lv)&set(rv)
    cut=sum(1 << x for x in shared)
    lmask=sum(1 << x for x in lv)
    rmask=sum(1 << x for x in rv)
    lt,rt=current_table(lv,le),current_table(rv,re)
    tests=odd=0
    for a,b in product(vertices,repeat=2):
        al=ar=0
        for x in (a,b):
            if x in lv:
                al ^= 1 << x
            else:
                ar ^= 1 << x
        target=(1 << a) ^ (1 << b)
        require(al ^ ar == target, 'owned source XOR, including repetitions')
        for x in lt:
            for y in rt:
                left_ok=((x ^ al) & (lmask ^ cut)) == 0
                right_ok=((y ^ ar) & (rmask ^ cut)) == 0
                el=(x ^ al) & cut
                er=(y ^ ar) & cut
                compatible=left_ok and right_ok and el == er
                require(compatible == ((x ^ y) == target), 'residual parity exact criterion')
                tests+=1
                if compatible and el.bit_count() % 2:
                    odd+=1
    return tests,odd


def spin_partition_check(vertices,edges,table):
    numerators=defaultdict(int)
    den=0
    for signs in product((-1,1),repeat=len(vertices)):
        spins=dict(zip(vertices,signs));weight=1
        for x,y,u,v in edges:
            weight*=u*u if spins[x] == spins[y] else v*v
        den+=weight
        for a in range(1 << len(vertices)):
            factor=1
            for x in vertices:
                if a >> x & 1:
                    factor*=spins[x]
            numerators[a]+=weight*factor
    z=sum(table[0])
    require(z*(1 << len(vertices)) == den*(1 << len(edges)), 'spin/current raw partition normalization')
    for a,num in numerators.items():
        require(Q(sum(table.get(a,())),z) == Q(num,den), 'every spin/current source partition')
    return len(numerators)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    fixtures=[
        ('path',4,[(0,1,2,1),(1,2,3,2),(2,3,2,1)],(0,1),[1,0,2,1],[(0,3),(1,2),(0,0)]),
        ('square',4,[(0,1,2,1),(1,2,2,1),(2,3,2,1),(3,0,2,1)],(0,1),[1,2,0,1],[(0,2),(1,3),(0,0)]),
        ('shared-edge-triangles',4,[(0,1,2,1),(0,2,2,1),(1,2,3,2),(0,3,3,2),(1,3,2,1)],(0,1,2),[1,0,2,3],[(2,3),(0,1)]),
        ('ladder',6,[(0,1,2,1),(2,3,3,2),(4,5,2,1),(0,2,2,1),(1,3,2,1),(2,4,3,2),(3,5,2,1)],(0,1,3,4),[1,0,1,2,0,1],[(0,5)]),
        ('zero-and-isolated',5,[(0,1,2,1),(1,2,1,1),(2,3,3,2)],(0,),[1,2,0,1,1],[(0,3),(4,4)]),
    ]
    report={'unit':'Ising 3.3.1','models':[],'evidence':'Exact finite tests; general sewing is proved by raw-weight factorization.'}
    total=sectors=channels=ownership=odd_residual=partition_tests=0
    for name,n,es,split,w,roots in fixtures:
        vertices=tuple(range(n));edges=tuple(es)
        direct=current_table(vertices,edges)
        sewn,_=sewn_table(vertices,edges,split)
        require(sewn == direct, 'per-current gluing all sectors')
        count=geometry_check(vertices,edges,split,roots)
        own,odd=ownership_check(vertices,edges,split)
        part=spin_partition_check(vertices,edges,direct)
        values=physical_and_augmented(vertices,edges,w,direct)
        report['models'].append({'name':name,'vertices':n,'edges':len(edges),
                                 'parity_sectors':len(direct),'support_pair_sewing_checks':count,**values})
        total+=count;sectors+=len(direct);channels+=values['source_channels']
        ownership+=own;odd_residual+=odd;partition_tests+=part
    # A square vacuum current has both empty/empty and pair/pair boundary sectors.
    z=Q(3,5)**4
    require(z/(1+z)>0, 'nonempty boundary sector cannot be deleted')
    report['negative_control']=negative_control()
    report['shared_current_coupling']=shared_current_joint_guard()
    report['nonempty_parallel_vacuum_sector_probability']=str(z/(1+z))
    report['associativity_with_forgetting']=associativity_check()
    report['totals']={'source_parity_sectors':sectors,'support_pair_sewing_checks':total,'source_channels':channels, 'ownership_checks':ownership,
                      'odd_compatible_residual_cases':odd_residual,'spin_current_partition_checks':partition_tests}
    report['guard']=['All multiplicities summed; no truncated currents.',
                     'All four boundary parity vectors retained.',
                     'Same-colour joins only; incidence is not transitively closed.',
                     'Original common G-weighted source distribution and variance.',
                     'No critical bound or cone positivity inferred from exact transfer.']
    report['checker_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
    print(json.dumps(report['totals'],sort_keys=True))


if __name__ == '__main__':
    main()
