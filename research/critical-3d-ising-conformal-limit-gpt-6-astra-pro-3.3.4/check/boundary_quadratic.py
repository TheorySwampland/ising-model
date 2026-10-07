#!/usr/bin/env python3
"""Exact finite checks for work/boundary-quadratic.md.

Run: uv run python check/boundary_quadratic.py
All moments use the original zero-field law. Finite loop observations are
recorded separately from theorem assertions. No critical-scale test occurs.
"""

from fractions import Fraction as F
from itertools import product, combinations
from pathlib import Path
import json


def law(n, edges):
    rows = []
    total = F(0)
    for spin in product((-1, 1), repeat=n):
        weight = F(1)
        for a, b, t in edges:
            weight *= 1 + t*spin[a]*spin[b]
        rows.append((spin, weight))
        total += weight
    return [(s, w/total) for s, w in rows]


def linear(spin, weight):
    return sum((v*spin[x] for x, v in weight.items()), F(0))


def inspect(n, edges, interior, boundary, w1, w2):
    groups = {}
    for spin, p in law(n, edges):
        x, y = linear(spin, w1), linear(spin, w2)
        key = tuple(spin[b] for b in boundary)
        z, a, b, c = groups.get(key, (F(0),)*4)
        groups[key] = z+p, a+p*x, b+p*y, c+p*x*y
    conditional = {key: dict(p=p, m1=a/p, m2=b/p, h=c/p)
                   for key, (p, a, b, c) in groups.items()}
    for row in conditional.values():
        row["y"] = row["m1"]*row["m2"]
    r1 = sum((v["p"]*v["m1"]**2 for v in conditional.values()), F(0))
    r2 = sum((v["p"]*v["m2"]**2 for v in conditional.values()), F(0))
    r12 = sum((v["p"]*v["y"] for v in conditional.values()), F(0))
    c = sum((v["p"]*v["h"] for v in conditional.values()), F(0))
    q = sum((v["p"]*(v["h"]-c)**2 for v in conditional.values()), F(0))
    vy = sum((v["p"]*(v["y"]-r12)**2 for v in conditional.values()), F(0))
    return dict(r1=r1, r2=r2, R=r12, C=c, Q=q, var_y=vy,
                conditional=conditional)


def coefficients(data, observable):
    nb = len(next(iter(data["conditional"])))
    result = {}
    for mask in range(1 << nb):
        support = tuple(j for j in range(nb) if mask & (1 << j))
        value = F(0)
        for key, row in data["conditional"].items():
            sign = 1
            for j in support:
                sign *= key[j]
            value += sign*row[observable]
        result[support] = value/(1 << nb)
    return result


def check_coefficient_order(data):
    m1, m2, h, y = [coefficients(data, k) for k in ("m1", "m2", "h", "y")]
    for support in m1:
        if len(support) == 1:
            assert m1[support] >= 0 and m2[support] >= 0
        else:
            assert m1[support] == m2[support] == 0
        if len(support) == 2:
            assert 0 <= h[support] <= y[support]
        elif len(support) != 0:
            assert h[support] == y[support] == 0
    assert data["Q"] <= data["var_y"] <= data["r1"]*data["r2"]+data["R"]**2


def elimination_order(vertices, edges, protected):
    adjacency = {x: set() for x in vertices}
    for a, b, _ in edges:
        adjacency[a].add(b)
        adjacency[b].add(a)
    result = []
    while set(adjacency)-set(protected):
        choices = [x for x in adjacency if x not in protected and len(adjacency[x]) <= 3]
        if not choices:
            return None
        x = min(choices)
        neighbor = sorted(adjacency[x])
        for a, b in combinations(neighbor, 2):
            adjacency[a].add(b)
            adjacency[b].add(a)
        for a in neighbor:
            adjacency[a].remove(x)
        del adjacency[x]
        result.append(x)
    return result


def partition(interior, boundary, edges, key):
    value = F(0)
    for spins in product((-1, 1), repeat=len(interior)):
        config = dict(zip(interior, spins)) | dict(zip(boundary, key))
        weight = F(1)
        for a, b, t in edges:
            if a in interior or b in interior:
                assert a in config and b in config
                weight *= 1+t*config[a]*config[b]
        value += weight
    return value


def check_tilt(data, interior, boundary, edges):
    rows = data["conditional"]
    z = {k: partition(interior, boundary, edges, k) for k in rows}
    zbar = sum((row["p"]*z[k] for k, row in rows.items()), F(0))
    zmin, zmax = min(z.values()), max(z.values())
    hmean = sum((row["p"]*z[k]*row["h"]/zbar for k, row in rows.items()), F(0))
    r1h = sum((row["p"]*z[k]*row["m1"]**2/zbar for k, row in rows.items()), F(0))
    r2h = sum((row["p"]*z[k]*row["m2"]**2/zbar for k, row in rows.items()), F(0))
    rh = sum((row["p"]*z[k]*row["y"]/zbar for k, row in rows.items()), F(0))
    qh = sum((row["p"]*z[k]*(row["h"]-hmean)**2/zbar for k, row in rows.items()), F(0))
    assert qh <= r1h*r2h+rh*rh
    assert data["Q"] <= (zbar/zmin)*qh
    coefficient = 2*zmax*zmax/(zmin*zbar)
    assert data["Q"] <= coefficient*data["r1"]*data["r2"]
    assert coefficient <= 2*(zmax/zmin)**2
    return dict(kappa=str(zmax/zmin), refined_coefficient=str(coefficient),
                original_Q=str(data["Q"]), tilted_Q=str(qh))


def main():
    # Direct rational check of the four-point path coefficient identity.
    chain_formula = 0
    for t, rho, s in product((F(0), F(1, 4), F(1, 2), F(3, 4)), repeat=3):
        d = 1-rho*rho*t*t*s*s
        a = t*(1-rho*rho*s*s)/d
        b = rho*s*(1-t*t)/d
        c = rho*t*(1-s*s)/d
        f = s*(1-rho*rho*t*t)/d
        e = t*s*(1-rho*rho)/d
        assert a*f-b*c == e
        assert a*f+b*c-e == 2*rho*rho*t*s*(1-t*t)*(1-s*s)/(d*d)
        chain_formula += 1

    values = (F(1, 4), F(1, 2), F(3, 4))
    tree_cases, ordered_cases = 0, 0
    tilt_records = []
    for index, (t, s) in enumerate(product(values, repeat=2)):
        # Two distinct two-terminal interior trees, a three-spin boundary,
        # and an actual external path producing a loop through the boundary.
        edges = [(5, 0, t), (0, 1, s), (1, 2, t), (2, 6, s),
                 (6, 3, t), (3, 4, s), (4, 7, t),
                 (5, 8, s), (8, 7, t), (5, 6, s), (6, 7, t)]
        for w1, w2 in [({0:F(1), 3:F(2)}, {2:F(1), 4:F(1,2)}),
                       ({0:F(1), 1:F(1), 4:F(1)}, {0:F(1), 2:F(2), 3:F(1)})]:
            data = inspect(9, edges, list(range(5)), [5, 6, 7], w1, w2)
            check_coefficient_order(data)
            tree_cases += 1
            if index in (0, 4, 8):
                tilt_records.append(check_tilt(data, list(range(5)), [5, 6, 7], edges))

        edges = [(6,0,t),(0,1,s),(1,2,t),(2,3,s),(3,7,t),
                 (0,4,s),(3,5,t),(6,8,t),(8,7,s),(6,7,F(1,3))]
        w1={0:F(1),1:F(2),4:F(1,2)}
        w2={2:F(1,3),3:F(1),5:F(2)}
        data=inspect(9,edges,list(range(6)),[6,7],w1,w2)
        assert data["Q"] == data["r1"]*data["r2"]-data["R"]**2
        check_coefficient_order(data)
        ordered_cases += 1

    # Cyclic interior with a verifiable degree-at-most-three elimination.
    reducible_cases = 0
    for t, s in product(values, repeat=2):
        edges=[(0,1,t),(1,2,s),(2,3,t),(3,0,s),(4,0,t),(5,2,s),(4,5,F(1,3))]
        for x, y in combinations(range(4),2):
            assert elimination_order(range(6),edges,{x,y,4,5}) is not None
            data=inspect(6,edges,list(range(4)),[4,5],{x:F(1)},{y:F(1)})
            check_coefficient_order(data)
            reducible_cases += 1

    # Exact signed-weight failure. It does not refute either positive-weight theorem.
    rho=t=F(1,2)
    edges=[(0,1,rho),(0,2,t),(1,3,t)]
    signed=inspect(4,edges,[0,1],[2,3],{0:F(1),1:F(-1)},{0:F(1),1:F(-1)})
    assert signed["r1"] == signed["r2"] == signed["R"] == F(1,7)
    assert signed["Q"] == F(1,7)
    assert signed["var_y"] == F(9,343)
    assert signed["Q"]/(2*signed["r1"]**2) == F(7,2)
    assert signed["Q"]/signed["var_y"] == F(49,9)

    # A single non-reducible marginal can arise by removing a degree-four star.
    # These observations do not assert the universal two-boundary conjecture.
    loop_observations=[]
    for inner_t, outer_t in product((F(1,3),F(2,3)),(F(1,4),F(3,4))):
        for mask_u,mask_v in product(range(1,8),repeat=2):
            edges=[(0,1,inner_t),(1,2,inner_t),(2,0,inner_t)]
            edges += [(a,3,outer_t) for a in range(3) if mask_u & (1<<a)]
            edges += [(a,4,outer_t) for a in range(3) if mask_v & (1<<a)]
            data=inspect(5,edges,[0,1,2],[3,4],{0:F(1)},{1:F(1)})
            h=coefficients(data,"h")[(0,1)]
            y=coefficients(data,"y")[(0,1)]
            loop_observations.append(dict(inner_t=str(inner_t),outer_t=str(outer_t),
                mask_u=mask_u,mask_v=mask_v,e=str(h),l=str(y),violation=h>y,
                degree_three_reducible=elimination_order(range(5),edges,{0,1,3,4}) is not None))

    # Exact local factor underlying the cube surface lower bound.
    matching=[]
    for t in values:
        for count in range(1,4):
            # Independent interior edges; every interior site has one boundary leaf.
            n=4*count
            interior=list(range(2*count));boundary=list(range(2*count,n))
            edges=[(2*j,2*j+1,t) for j in range(count)]
            edges += [(j,j+2*count,t) for j in interior]
            plus=partition(interior,boundary,edges,(1,)*(2*count))
            minus=partition(interior,boundary,edges,tuple((1,-1)*count))
            zfree=F(2)**(2*count)
            assert plus/zfree == (1+t**3)**count
            assert plus/minus == ((1+t**3)/(1-t**3))**count
            matching.append(dict(t=str(t),N=count,plus_over_average=str(plus/zfree),
                                 kappa=str(plus/minus)))

    report=dict(status="all theorem checks passed exactly",method="Fraction spin enumeration and rational identities",
        chain_parameter_cases=chain_formula,two_terminal_tree_cases=tree_cases,
        ordered_tree_cases=ordered_cases,degree_three_reducible_cycle_cases=reducible_cases,
        replica_tilt_examples=tilt_records,
        signed_weight_counterexample={k:str(v) for k,v in signed.items() if k!="conditional"},
        boundary_partition_matching=matching,
        two_boundary_loop_observation=dict(status="observations only; no universal conclusion",count=len(loop_observations),
            outside_reducible_class=sum(not row["degree_three_reducible"] for row in loop_observations),
            violations=[row for row in loop_observations if row["violation"]],cases=loop_observations),
        not_tested=["critical-scale estimates", "infinite-volume conditional kernels", "the uniform cube surface proof"])
    target=Path(__file__).with_name("boundary_quadratic_result.json")
    target.write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n")
    print(json.dumps({k:v for k,v in report.items() if k.endswith("cases") or k=="status"},ensure_ascii=False))
    print(json.dumps(dict(loop_observations=len(loop_observations),loop_violations=len(report["two_boundary_loop_observation"]["violations"]),saved=str(target)),ensure_ascii=False))


if __name__=="__main__":
    main()
