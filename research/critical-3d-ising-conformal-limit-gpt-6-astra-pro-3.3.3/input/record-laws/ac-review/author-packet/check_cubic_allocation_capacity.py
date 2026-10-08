#!/usr/bin/env python3
"""Author-side exact finite fixtures; no critical/asymptotic numerical inference."""
from fractions import Fraction as Q
from itertools import product, combinations
from math import comb, factorial
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent
VTX = list(product(range(2), repeat=3))
EDGES = [(i,j) for i in range(8) for j in range(i+1,8)
         if sum(abs(a-b) for a,b in zip(VTX[i],VTX[j])) == 1]
xy = [(x,y) for y in range(2) for x in (range(2) if y%2==0 else reversed(range(2)))]
PATH = [VTX.index((x,y,z)) for z in range(2)
        for x,y in (xy if z%2==0 else list(reversed(xy)))]
PE = [tuple(sorted((a,b))) for a,b in zip(PATH,PATH[1:])]
assert len(set(PATH)) == 8 and all(e in EDGES for e in PE)

def spin_data(vertices, q):
    es = [(i,j) for i,j in EDGES if i in vertices and j in vertices]
    raw = []
    for signs in product([-1,1], repeat=len(vertices)):
        s = dict(zip(vertices,signs)); wt=q**sum(s[i]*s[j] for i,j in es)
        raw.append((s,wt))
    z = sum(wt for _,wt in raw)
    g = {(i,j):sum(wt*s[i]*s[j] for s,wt in raw)/z for i in vertices for j in vertices}
    return z / 2**len(vertices), g

def solve(mat, rhs):
    a=[list(row)+[v] for row,v in zip(mat,rhs)]; n=len(a)
    for j in range(n):
        k=next(k for k in range(j,n) if a[k][j])
        a[j],a[k]=a[k],a[j]; d=a[j][j]; a[j]=[v/d for v in a[j]]
        for k in range(n):
            if k!=j:
                d=a[k][j]; a[k]=[x-d*y for x,y in zip(a[k],a[j])]
    return [row[-1] for row in a]

def capacity(a, g, f, variance):
    # Enumerate all positive stationary faces of the strictly convex energy problem.
    best=Q(0); a=sorted(a)
    for n in range(1,len(a)+1):
        for face in combinations(a,n):
            x=solve([[g[i,j] for j in face] for i in face],[f[i] for i in face])
            if min(x)>0:
                best=max(best,sum(f[i]*v for i,v in zip(face,x))/variance)
    return best

def component(k, root):
    seen={root}; changed=True
    while changed:
        changed=False
        for n,(a,b) in zip(k,PE):
            if n and ((a in seen) != (b in seen)):
                seen.update([a,b]); changed=True
    return frozenset(seen)

def allocations(total, boundary):
    rows=[]; enumerated=0
    for k in product(*(range(n+1) for n in total)):
        enumerated += 1; parity=set()
        for count,(a,b) in zip(k,PE):
            if count%2: parity.symmetric_difference_update([a,b])
        if parity != set(boundary): continue
        binwt=1; raw=Q(1)
        for n,ki in zip(total,k):
            binwt*=comb(n,ki); raw/=factorial(ki)*factorial(n-ki)
        rows.append((k,binwt,raw))
    return rows,enumerated

rep, nr=allocations([2]*7, [])
adj, na=allocations([1]+[2]*6, PE[0])
assert len(rep)==128 and len(adj)==64
assert all(w==1 for _,w,_ in rep+adj)
assert sum(raw for _,_,raw in rep)==sum(raw for _,_,raw in adj)==1
assert all(k[0]==1 and all(n%2==0 for n in k[1:]) for k,_,_ in adj)
rows=[]; cap_evaluations=mark_component_checks=capacity_bound_checks=partition_checks=tail_probability_checks=0
for q in [Q(6,5),Q(3,2),Q(2)]:
    z,g=spin_data(list(range(8)),q)
    cosh=(q+1/q)/2
    for size in [1,2,4,8]:
        K=set(PATH[:size]); D=[i for i in range(8) if i not in K]
        zd,_=spin_data(D,q); p=zd/z
        touch=sum(a in K or b in K for a,b in EDGES)
        assert q**(-touch)<=p<=cosh**(-(size-1))
        partition_checks+=1
    for sourcebase in [Q(4,5),Q(2,3)]:
        w={i:sourcebase**sum(t*t for t in VTX[i]) for i in range(8)}
        f={i:sum(g[i,j]*w[j] for j in range(8)) for i in range(8)}
        var=sum(w[i]*f[i] for i in range(8)); tau=max(f.values())**2/var
        caps={}
        for l in range(8):
            for r in range(l+1,9):
                a=frozenset(PATH[l:r]); caps[a]=capacity(a,g,f,var); cap_evaluations+=1
                assert caps[a]<=sum(f[i]**2 for i in a)/var
                assert caps[a]<=tau*len(a) and caps[a]<=1
                capacity_bound_checks+=1
        assert caps[frozenset(PATH)]==1
        means=[]; expected=[]; capmeans=[]
        for rootpos,root in enumerate(PATH):
            mass=Q(0); cm=Q(0)
            for k,bw,_ in rep:
                a=component(k,root); mass+=bw*len(a);cm+=bw*caps[a];mark_component_checks+=1
            mass/=128;cm/=128
            formula=3-Q(1,2)**rootpos-Q(1,2)**(7-rootpos)
            assert mass==formula and cm<=tau*mass
            means.append(mass);expected.append(formula);capmeans.append(cm)
        ws=sum(w[i]**2 for i in range(8))
        repmass=sum(w[root]**2*means[j] for j,root in enumerate(PATH))/ws
        repcap=sum(w[root]**2*capmeans[j] for j,root in enumerate(PATH))/ws
        assert repmass<3 and repcap<=tau*repmass
        acm=Q(0);am=Q(0)
        for root in PE[0]:
            for k,bw,_ in adj:
                a=component(k,root); acm+=bw*caps[a];am+=bw*len(a);mark_component_checks+=1
        acm/=128;am/=128
        assert am==3-Q(1,2)**6 and acm<=tau*am
        # Fully contracted original-source coefficients of the record probabilities,
        # with J^(sum total) factored out exactly; sourced G_ab cancels.
        rep_coefficient=ws/(var*z*z)
        adj_coefficient=2*w[PATH[0]]*w[PATH[1]]/(var*z*z)
        assert rep_coefficient>0 and adj_coefficient>0
        # Tail bounds at every integer threshold of actual component size.
        for threshold in range(1,10):
            for root in PATH:
                tail=Q(sum(len(component(k,root))>=threshold for k,_,_ in rep),128)
                assert tail<=Q(threshold+1,2**threshold)
                tail_probability_checks+=1
            tail=Q(sum(len(component(k,PATH[0]))>=threshold for k,_,_ in adj),64)
            assert tail <= (Q(1) if threshold<=2 else Q(1,2**(threshold-2)))
            tail_probability_checks+=1
        rows.append({'exp_J':str(q),'gaussian_base':str(sourcebase),'variance':str(var),
          'tau':str(tau),'rep_mean_size':str(repmass),'rep_mean_capacity':str(repcap),
          'adj_mean_size':str(am),'adj_mean_capacity':str(acm),
          'union_capacity':'1','rep_atom_coefficient':str(rep_coefficient),
          'adj_atom_coefficient':str(adj_coefficient)})
report={'role':'author-side exact fixtures, not independent review',
 'scope':'Full 2x2x2 cube spin interaction (12 positive bonds), two Gaussian source restrictions. Exact rational spins and fixed-total allocations, no current-series truncation. No test of beta_c, infinite volume, all-real asymptotics or annealed comparison.',
 'path':PATH,'graph_vertices':8,'graph_edges':12,
 'counts':{'primary_cube_spin_laws':3,'primary_cube_spin_configurations':768,
 'deleted_graph_partition_laws':12,'deleted_graph_partition_spin_configurations':627,'source_graph_fixtures':6,
 'candidate_allocations_repeated':nr,'candidate_allocations_adjacent':na,
 'legal_allocations_repeated':len(rep),'legal_allocations_adjacent':len(adj),
 'capacity_face_optimized_sets':cap_evaluations,'primary_marked_component_checks':mark_component_checks,
 'deterministic_capacity_bound_checks':capacity_bound_checks,'vacuum_partition_bound_checks':partition_checks,
 'integer_tail_thresholds_per_fixture':9,'tail_probability_comparisons':tail_probability_checks},'fixtures':rows,'status':'PASS'}
(ROOT/'cubic-allocation-capacity-report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':report['status'],'counts':report['counts']},indent=2))
