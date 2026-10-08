"""Exact finite calibrations for FO, reconstructed on 2026-10-08.

This is a new checker, not a byte recovery of the unavailable historical checker.
It checks the pure-pair cancellation and the Petersen obstruction. It is not a
proof of the general FO theorem or an Ising-model counterexample.
Run with: uv run --no-project python checks/fixed-odd-combinatorics.py
"""
from fractions import Fraction
from itertools import combinations
from math import factorial
import json

def even_partitions(labels):
    labels=tuple(labels)
    if not labels:
        yield ()
        return
    first=labels[0]
    others=labels[1:]
    for size in range(2,len(labels)+1,2):
        for rest in combinations(others,size-1):
            block=(first,)+rest
            remainder=tuple(x for x in others if x not in rest)
            for partition in even_partitions(remainder):
                yield (block,)+partition

def partition_check(m):
    n=2*m
    groups={}
    count=0
    constant=0
    for partition in even_partitions(range(n)):
        count+=1
        k=len(partition)
        constant+=factorial(k-1)
        block=next(b for b in partition if 0 in b)
        if 1 not in block:
            continue
        remaining=[b for b in partition if b!=block]
        stripped=tuple(x for x in block if x not in (0,1))
        if stripped:
            remaining.append(stripped)
        rho=tuple(sorted(remaining))
        groups[rho]=groups.get(rho,0)+(-1)**(k-1)*factorial(k-1)
    assert groups and all(v==0 for v in groups.values())
    expected={2:4,3:46,4:1114,5:46246}[m]
    assert constant==expected
    return {"m":m,"formal_labels":n,"even_partition_count":count,
            "safe_constant":constant,"pure_pair_groups":len(groups),
            "all_group_coefficients_zero":True}

edges={tuple(sorted((i,(i+1)%5))) for i in range(5)}
edges|={(i,i+5) for i in range(5)}
edges|={tuple(sorted((i+5,(i+2)%5+5))) for i in range(5)}
assert len(edges)==15
adj={i:{v if u==i else u for u,v in edges if i in (u,v)} for i in range(10)}
assert all(len(v)==3 for v in adj.values())

def perfect_matchings(remaining):
    if not remaining:
        yield frozenset()
        return
    i=min(remaining)
    for j in sorted(adj[i]&remaining):
        e=tuple(sorted((i,j)))
        for rest in perfect_matchings(remaining-{i,j}):
            yield rest|{e}

matchings=list(perfect_matchings(set(range(10))))
assert len(matchings)==6 and len(set(matchings))==6
assert all(a&b for a,b in combinations(matchings,2))
assert not set.intersection(*(set(x) for x in matchings))
weights={e:Fraction(2*sum(e in m for m in matchings),len(matchings)) for e in edges}
assert set(weights.values())=={Fraction(2,3)}
degrees={i:sum((w for e,w in weights.items() if i in e),Fraction(0)) for i in range(10)}
assert set(degrees.values())=={Fraction(2)}
power=Fraction(11,10)
margins=[]
minimizers=[]
for k in range(2,11):
    for vertices in combinations(range(10),k):
        a=set(vertices)
        internal=sum((w*power for e,w in weights.items() if set(e)<=a),Fraction(0))
        margin=3*(k-1)-Fraction(3,2)*internal
        assert margin>0
        margins.append(margin)
        if margin==Fraction(19,10):
            minimizers.append(list(vertices))
assert len(margins)==1013 and min(margins)==Fraction(19,10)
report={
 "date_utc":"2026-10-08","unit":"Ising 3.3.3",
 "status":"New exact checker reconstruction; historical checker bytes unavailable.",
 "scope":"Finite combinatorial calibration only; general theorem is proved in FO4-FO31.",
 "partition_checks":[partition_check(m) for m in range(2,6)],
 "petersen":{
  "vertices":10,"edges":15,"perfect_matchings":len(matchings),
  "pairwise_intersecting":True,"common_edge_intersection_empty":True,
  "fractional_edge_weight":str(next(iter(weights.values()))),
  "weighted_vertex_degree":str(next(iter(degrees.values()))),
  "integrability_power":str(power),"nontrivial_vertex_subsets":len(margins),
  "minimum_cluster_margin":str(min(margins)),"minimizing_subsets":minimizers,
  "matching_edge_sets":[[list(e) for e in sorted(m)] for m in matchings]
 },
 "proof_dependence":False,
 "not_an_ising_counterexample":True
}
print(json.dumps(report,ensure_ascii=False,indent=2))

