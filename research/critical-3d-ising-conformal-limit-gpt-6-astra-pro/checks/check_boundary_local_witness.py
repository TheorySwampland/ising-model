"""Exact source-weighted FK boundary and local current-witness checks.

Run with uv run --offline python checks/check_boundary_local_witness.py.
Finite rational enumerations are regression checks, not a critical lower bound.
"""
from __future__ import annotations
import argparse
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
import hashlib
import itertools
import json
from pathlib import Path

COUNTS: Counter[str] = Counter()
BASELINE = '1aac338635cddcd576b1459ffa459639dc9f71ad'


def require(value: bool, label: str) -> None:
    if not value:
        raise AssertionError(label)


def components(n, edges, mask, blocks=()):
    parent = list(range(n))
    def root(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i
    for block in blocks:
        for i in block[1:]:
            parent[root(i)] = root(block[0])
    for e, (i, j) in enumerate(edges):
        if mask >> e & 1:
            parent[root(i)] = root(j)
    return tuple(root(i) for i in range(n))


def masks(k):
    return range(1 << k)


def products(values):
    result = [F(1)]
    for v in values:
        result += [x*v for x in result]
    return result


def spin_moments(n, edges, ts, w, blocks=()):
    labels = components(n, edges, 0, blocks)
    classes = sorted(set(labels)); lookup = {c:i for i,c in enumerate(classes)}
    z = second = fourth = F(0)
    for bits in masks(len(classes)):
        sig = [1 if bits >> lookup[labels[i]] & 1 else -1 for i in range(n)]
        weight = F(1)
        for (i,j),t in zip(edges,ts):
            weight *= 1+t*sig[i]*sig[j]
        m = sum(wi*si for wi,si in zip(w,sig))
        z += weight; second += weight*m*m; fourth += weight*m**4
        COUNTS['direct_spin_configurations'] += 1
    v=second/z
    return v, (3*v*v-fourth/z)/(2*v*v)


def parity_table(n, edges, ts, w, observed, blocks=()):
    labels = components(n,edges,0,blocks)
    points = [i for i,x in enumerate(w) if x]
    weights = products(ts)
    table=defaultdict(F); z0=F(0)
    for eta, weight in enumerate(weights):
        boundary=0
        for e,(i,j) in enumerate(edges):
            if eta >> e & 1:
                boundary ^= (1<<labels[i])^(1<<labels[j])
        if not boundary: z0+=weight
        reduced=sum(((eta>>e)&1)<<k for k,e in enumerate(observed))
        for a,b in itertools.product(points,repeat=2):
            if boundary == ((1<<labels[a])^(1<<labels[b])):
                table[a,b,reduced]+=weight*w[a]*w[b]
        COUNTS['parity_configurations']+=1
    norm=sum(table.values()); v,delta=spin_moments(n,edges,ts,w,blocks)
    require(norm==z0*v,'marked parity normalization versus direct spins')
    COUNTS['independent_source_normalizations']+=1
    return {key:value/norm for key,value in table.items()},v,delta


def wired_budget(n, edges, ts, w, observed, boundary):
    odds=[2*t/(1-t) for t in ts]
    weights=products(odds); qverts=set(itertools.chain.from_iterable(edges[e] for e in observed))
    support={i for i,wi in enumerate(w) if wi}
    z=s2sum=good=badall=badobs=bmass=s2square=F(0)
    for om,edgeweight in enumerate(weights):
        labels=components(n,edges,om,[boundary]); b=labels[boundary[0]]
        weight=edgeweight*(1<<len(set(labels)))
        mass=defaultdict(F)
        for i,wi in enumerate(w): mass[labels[i]]+=wi
        s2=sum(x*x for x in mass.values()); wb2=mass[b]**2
        obsbad=any(labels[i]==b for i in qverts)
        allbad=any(labels[i]==b for i in qverts|support)
        z+=weight; s2sum+=weight*s2; s2square+=weight*s2*s2
        good+=weight*(s2-wb2)*(not obsbad)
        badall+=weight*allbad; badobs+=weight*obsbad; bmass+=weight*wb2
        COUNTS['fk_configurations']+=1
    v=s2sum/z; tau=1-good/s2sum; kap=bmass/s2sum
    p=badall/z; po=badobs/z
    require(0<=tau<=1,'boundary budget probability')
    require(s2square/z<=3*v*v,'FK quadratic-source moment bound')
    require(tau*tau<=3*p,'dimension-free square-root upper bound')
    require(max(F(0),tau-kap)**2<=3*po,'separate source/observation budget')
    COUNTS['boundary_budget_checks']+=4
    return {'tau':tau,'beta':2*tau-tau*tau,'V_wired':v,
            'source_boundary_fraction':kap,'ordinary_boundary_hit':p,'observation_boundary_hit':po}


def tv(first,second):
    return sum(abs(first.get(k,0)-second.get(k,0)) for k in first.keys()|second.keys())/2


def tensor(table):
    return {(a,b):x*y for a,x in table.items() for b,y in table.items()}


def local_witness(n,edges,ts,observed,table,distinct=False):
    local=[edges[e] for e in observed]; ps=[ts[e]**2 for e in observed]
    full=(1<<len(local))-1
    @lru_cache(None)
    def reliability(a,c,forced):
        total=F(0); optional=full^forced; sub=optional
        while True:
            prob=F(1)
            for e,p in enumerate(ps):
                if optional>>e&1: prob*=p if sub>>e&1 else 1-p
            labels=components(n,local,forced|sub)
            if labels[a]==labels[c]: total+=prob
            COUNTS['optional_supports']+=1
            if not sub: break
            sub=(sub-1)&optional
        return total
    result=F(0)
    for (a,b,eta),p in table.items():
        for (c,d,xi),q in table.items():
            if distinct and len({a,b,c,d})<4: continue
            result+=p*q*reliability(a,c,eta|xi)
    return result


def check_model(name,n,edges,ts,w,observed,boundary,partitions):
    top=wired_budget(n,edges,ts,w,observed,boundary)
    p0,v0,delta0=parity_table(n,edges,ts,w,observed)
    l0=local_witness(n,edges,ts,observed,p0)
    require(l0<=delta0,'local witness is a physical meeting minorant')
    separated=local_witness(n,edges,ts,observed,p0,distinct=True) if sum(x>0 for x in w)>=4 else F(0)
    truths=[]
    for blocks in partitions+[[boundary]]:
        law,v,delta=parity_table(n,edges,ts,w,observed,blocks)
        require(v0<=v<=top['V_wired'],'source normalizer sandwich')
        distance=tv(p0,law)
        require(distance<=top['tau'],'source-marked local TV budget')
        if len(p0)*len(law)<25000:
            two=tv(tensor(p0),tensor(law))
            require(two<=top['beta'],'two-copy total variation budget')
            COUNTS['two_replica_tv_checks']+=1
        value=local_witness(n,edges,ts,observed,law)
        require(abs(value-l0)<=top['beta'],'bounded local witness transport')
        require(value<=delta,'wired quotient physical witness')
        require(delta>=max(F(0),l0-top['beta']),'finite boundary-uniform lower certificate')
        COUNTS['boundary_condition_comparisons']+=1
        truths.append({'blocks':blocks,'tv':str(distance),'defect':str(delta)})
    COUNTS['nonvacuous_local_certificates']+=l0>top['beta']
    return {'model':name, 'vertices':n,'local_edges':len(observed),
            'local_witness':str(l0),'free_defect':str(delta0),
            'all_distinct_witness':str(separated),
            'all_distinct_certified_lower':str(max(F(0),separated-top['beta'])),
            'certified_lower':str(max(F(0),l0-top['beta'])),
            **{k:str(v) for k,v in top.items()},'comparisons':truths}


def amplification_guard():
    # A chain of squares, observed only on its top path. At t near one,
    # local odd disconnection does NOT imply global odd disconnection.
    L=8; t=F(19,20); pe=t*t
    z=(t+t**3)/(1+t**4); g=z**L
    alpha=[1/(1+g),g/(1+g)]
    rho=[t**4/(1+t**4),1/(1+t*t)]
    decoration=F(0); local=F(1,2)
    for i,j in itertools.product(range(2),repeat=2):
        q=1-(1-rho[i])*(1-rho[j]); qp=q+(1-q)*pe
        decoration+=alpha[i]*alpha[j]*(qp**L-q**L)/2
        local+=alpha[i]*alpha[j]*qp**L/2
    delta=(1+3*g)/(2*(1+g))
    require(local<=delta,'square-chain local minorant')
    require(3*decoration-delta>F(9,100),'invalid local factor-three guard')
    # Independently verify the square edge-occupation probabilities.
    n=4; edges=[(0,1),(0,2),(2,3),(3,1)]; ts=[t]*4
    ws=products(ts); totals=defaultdict(F); occupied=defaultdict(F)
    for eta,weight in enumerate(ws):
        src=0
        for e,(a,b) in enumerate(edges):
            if eta>>e&1: src^=(1<<a)^(1<<b)
        totals[src]+=weight
        if eta&1: occupied[src]+=weight
    require(totals[3]/totals[0]==z,'independent block spin correlation')
    require(occupied[0]/totals[0]==rho[0],'even block top occupation')
    require(occupied[3]/totals[3]==rho[1],'sourced block top occupation')
    # A four-direction rotation embeds the whole chain as an induced Z^3 graph.
    points=[(i,0,0) for i in range(L+1)]; intended=set()
    shifts=[(1,0),(0,1),(-1,0),(0,-1)]
    for i in range(L):
        y,z0=shifts[i%4]; a=len(points); points.extend([(i,y,z0),(i+1,y,z0)])
        intended.update(tuple(sorted(e)) for e in [(i,i+1),(i,a),(a,a+1),(a+1,i+1)])
    induced={(i,j) for i in range(len(points)) for j in range(i+1,len(points))
             if sum(abs(x-y) for x,y in zip(points[i],points[j]))==1}
    require(induced==intended,'induced cubic embedding of square chain')
    COUNTS['amplification_guards']+=5
    return {'length':L,'tanh_K':str(t),'physical_defect':str(delta),
            'local_decoration':str(decoration),
            'three_times_decoration_minus_defect':str(3*decoration-delta),
            'scope':'Uniform finite induced cubic square-chain, endpoint source; not critical cubic boxes.'}


def main():
    parser=argparse.ArgumentParser(); parser.add_argument('--output',type=Path)
    args=parser.parse_args(); specs=[]
    for length in [4,6,8]:
        n=length+1; e=[(i,i+1) for i in range(length)]
        w=[F(0)]*n; mid=length//2; w[mid-1]=F(1);w[mid]=F(2)
        specs.append((f'path_{length}',n,e,[F(1,3)]*length,w,[mid-1],(0,length),[]))
    specs += [
      ('four_separated_sources',13,[(i,i+1) for i in range(12)],
       [F(1,8)]*4+[F(2,3)]*4+[F(1,8)]*4,
       [F(1) if i in (4,5,7,8) else F(0) for i in range(13)],
       [4,5,6,7],(0,12),[]),
      ('cycle',6,[(0,1),(1,2),(2,3),(3,4),(4,5),(5,0)],
       [F(1,4)]*6,[F(0),F(1),F(2),F(1),F(0),F(0)],[1,2],(0,4,5),[[(0,4)],[(4,5)]]),
      ('square_tails',6,[(0,1),(1,2),(2,3),(3,4),(4,1),(4,5)],
       [F(1,5),F(1,2),F(1,3),F(1,4),F(1,3),F(1,6)],
       [F(0),F(1),F(2),F(1),F(1),F(0)],[1,2,3,4],(0,5),[]),
      ('branch',7,[(0,1),(1,2),(2,3),(2,4),(4,5),(4,6)],
       [F(1,4)]*6,[F(0),F(1),F(2),F(0),F(1),F(0),F(0)],[1,3],(0,3,5,6),[[(0,3)],[(0,5),(3,6)]]),
      ('zero_bond',5,[(0,1),(1,2),(2,3),(3,4),(1,3)],
       [F(1,4),F(0),F(1,2),F(1,4),F(1,3)],
       [F(0),F(1),F(2),F(1),F(0)],[1,2,4],(0,4),[]),
      ('marks_only',4,[(0,1),(1,2),(2,3)],[F(1,2)]*3,
       [F(0),F(1),F(1),F(0)],[],(0,3),[]),
      ('source_outside_observation',7,[(i,i+1) for i in range(6)],
       [F(1,4)]*6,[F(0),F(2),F(0),F(1),F(1),F(0),F(0)],[3],(0,6),[]),
    ]
    examples=[check_model(*spec) for spec in specs]
    require(any(F(x['all_distinct_certified_lower'])>F(3,125) for x in examples),
            'nonvacuous separated-source certificate')
    COUNTS['separated_nonvacuity_guard']+=1
    guard=amplification_guard()
    marks_example=next(x for x in examples if x['model']=='marks_only')
    require(F(marks_example['observation_boundary_hit'])==0 and
            F(marks_example['comparisons'][0]['tv'])==F(1,15),
            'source normalization remains important without observed edges')
    COUNTS['marked_bias_guard']+=1
    report={'all_checks_passed':True,'baseline':BASELINE,
       'arithmetic':'Exact integer/Fraction FK, affine-parity and independent spin enumeration.',
       'counts':dict(sorted(COUNTS.items())),'examples':examples,'local_factor_three_guard':guard,
       'limitations':['No Monte Carlo or boundary mixing rate is used.',
        'Finite checks do not prove a uniform critical positive margin.',
        'The common-submeasure coupling is justified by the written boundary exploration proof.'],
       'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    text=json.dumps(report,indent=2,sort_keys=True)+'\n'
    if args.output:
        args.output.parent.mkdir(parents=True,exist_ok=True);args.output.write_text(text)
    else: print(text,end='')

if __name__=='__main__': main()
