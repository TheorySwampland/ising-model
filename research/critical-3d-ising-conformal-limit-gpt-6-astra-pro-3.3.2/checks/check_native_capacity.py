from __future__ import annotations
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import prod
import json


def components(n, edges, active):
    parent=list(range(n))
    def find(i):
        while parent[i]!=i:
            parent[i]=parent[parent[i]]
            i=parent[i]
        return i
    for keep,(a,b) in zip(active,edges):
        if keep:
            a,b=find(a),find(b)
            parent[a]=b
    masks=defaultdict(int)
    for i in range(n):masks[find(i)]|=1<<i
    return tuple(masks[find(i)] for i in range(n))


def model_case(name,n,edges,couplings,weights):
    checks=defaultdict(int)
    def check(key,condition,detail=None):
        if not condition:raise AssertionError((name,key,detail))
        checks[key]+=1
    currents=[]
    for status in product(range(3),repeat=len(edges)):
        parity=0
        for s,(a,b) in zip(status,edges):
            if s==2:parity^=(1<<a)|(1<<b)
        mass=prod((d,c-d,s)[v] for v,(c,s,d) in zip(status,couplings))
        if not mass:continue
        support=sum((1<<j) for j,v in enumerate(status) if v)
        oddcomponents=components(n,edges,[v==2 for v in status])
        marks=[]
        if parity==0:
            marks=[(i,weights[i]**2) for i in range(n) if weights[i]]
        elif parity.bit_count()==2:
            a,b=[i for i in range(n) if parity>>i&1]
            if weights[a]*weights[b]:marks=[(a,2*weights[a]*weights[b])]
        currents.append((mass,parity,support,oddcomponents,marks))
    vac=[x for x in currents if x[1]==0]
    sourced=[x for x in currents if x[4]]
    z0=sum(x[0] for x in vac)
    zs=sum(x[0]*sum(w for _,w in x[4]) for x in sourced)
    corrs={p:sum(x[0] for x in currents if x[1]==p) for p in range(1<<n)}
    G=[[F(corrs[(1<<i)^(1<<j)],z0) for j in range(n)] for i in range(n)]
    V=sum(F(weights[i]*weights[j])*G[i][j] for i in range(n) for j in range(n))
    field=[sum(G[i][j]*weights[j] for j in range(n)) for i in range(n)]
    check('source_normalization',F(zs,z0)==V)
    spinz=spin2=spin4=0
    for spins in product((-1,1),repeat=n):
        mass=prod(c+s*spins[a]*spins[b] for (a,b),(c,s,d) in zip(edges,couplings))
        m=sum(w*s for w,s in zip(weights,spins))
        spinz+=mass;spin2+=mass*m*m;spin4+=mass*m**4
    check('spin_current_partition',spinz==(1<<n)*z0)
    check('spin_current_variance',F(spin2,spinz)==V)
    delta=(3-F(spin4,spinz)/V**2)/2
    native=defaultdict(int)
    for mass,parity,support,odd,marks in sourced:
        for a,w in marks:native[odd[a]]+=mass*w
    check('native_probability',sum(native.values())==zs)
    allcomponents={support:components(n,edges,[(support>>j)&1 for j in range(len(edges))]) for support in range(1<<len(edges))}
    augmented=defaultdict(int)
    for m,p,s,o,marks in sourced:
        for m0,p0,s0,o0,marks0 in vac:
            comp=allcomponents[s|s0]
            for a,w in marks:augmented[comp[a]]+=m*m0*w
    za=zs*z0
    check('augmented_probability',sum(augmented.values())==za)
    physical=0
    for m,p,s,o,marks in sourced:
        for m2,p2,s2,o2,marks2 in sourced:
            comp=allcomponents[s|s2]
            for a,w in marks:
                for c,v in marks2:
                    if comp[a]>>c&1:physical+=m*m2*w*v
    check('physical_fourth_defect',F(physical,zs*zs)==delta)
    theta=F(sum(v*w for S,v in native.items() for K,w in augmented.items() if S&K),zs*za)
    check('native_augmented_comparison',delta<=theta<=2*delta-delta**2)
    for x in range(n):
        q=F(sum(v for K,v in augmented.items() if K>>x&1),za)
        check('one_visit_identity',q==field[x]**2/V,(x,q,field[x]**2/V))
        for y in range(n):
            q2=F(sum(v for K,v in augmented.items() if K>>x&1 and K>>y&1),za)
            check('two_visit_bound',q2<=2*field[x]*field[y]*G[x][y]/V,(x,y,q2))
            sharp=(2*field[x]*field[y]*G[x][y]-G[x][y]**2*max(field[x]**2,field[y]**2))/V
            check('two_visit_corrected_bound',q2<=sharp,(x,y,q2,sharp))
    caplower={}
    caplower_sharp={}
    for S in range(1,1<<n):
        hit=F(sum(v for K,v in augmented.items() if K&S),za)
        best=F(0)
        best_sharp=F(0)
        # v is the source-weighted query, h_x=v_x/F_x. Zero F sites are omitted.
        for kind in range(3):
            vec=[F((1,i+1,weights[i])[kind]) if S>>i&1 and field[i]>0 else F(0) for i in range(n)]
            energy=sum(vec[i]*G[i][j]*vec[j] for i in range(n) for j in range(n))
            if not energy:continue
            gain=sum(vec[i]*field[i] for i in range(n))
            quotient=gain**2/energy
            check('spin_capacity_bound',quotient<=V,(S,kind,quotient,V))
            check('conditional_capacity_hit',hit>=quotient/(2*V),(S,kind,hit,quotient/(2*V)))
            energy_sharp=sum(vec[i]*(2*G[i][j]-G[i][j]**2)*vec[j] for i in range(n) for j in range(n))
            quotient_sharp=gain**2/energy_sharp
            check('conditional_sharp_capacity_hit',hit>=quotient_sharp/V,(S,kind,hit,quotient_sharp/V))
            check('sharp_capacity_improvement',quotient_sharp>=quotient/2)
            best=max(best,quotient)
            best_sharp=max(best_sharp,quotient_sharp)
        caplower[S]=best
        caplower_sharp[S]=best_sharp
    average=sum(F(v,zs)*caplower[S] for S,v in native.items())
    check('adaptive_capacity_average',theta>=average/(2*V))
    check('physical_capacity_bound',delta>=average/(4*V))
    average_sharp=sum(F(v,zs)*caplower_sharp[S] for S,v in native.items())
    check('sharp_adaptive_capacity_average',theta>=average_sharp/V)
    check('sharp_physical_capacity_bound',delta>=average_sharp/(2*V))
    return {'name':name,'vertices':n,'edges':len(edges),'current_classes':len(currents),'source_records':len(sourced),'native_sets':len(native),'augmented_sets':len(augmented),'V':str(V),'delta':str(delta),'theta_native_augmented':str(theta),'adaptive_capacity_quotient':str(average),'checks':dict(checks),'passed':sum(checks.values())}


cases=[
 ('path4_uniform',4,[(0,1),(1,2),(2,3)],[(5,3,4)]*3,[1,1,1,1]),
 ('square_heterogeneous',4,[(0,1),(1,2),(2,3),(3,0)],[(5,3,4),(13,5,12),(5,4,3),(5,3,4)],[1,2,1,3]),
 ('star3_partial_source',4,[(0,1),(0,2),(0,3)],[(5,3,4),(13,5,12),(5,4,3)],[2,0,1,3]),
 ('path3_isolated_zero_source',4,[(0,1),(1,2)],[(5,3,4),(13,5,12)],[1,2,1,0]),
 ('square_zero_coupling',4,[(0,1),(1,2),(2,3),(3,0)],[(1,0,1),(13,5,12),(5,4,3),(5,3,4)],[1,2,0,3]),
]
results=[model_case(*c) for c in cases]
report={'scope':'Exact finite ferromagnetic graphs; current multiplicities are summed by 0/even-positive/odd hyperbolic classes. No critical beta value or scaling limit is tested. Capacity optimization is checked on three explicit nonnegative vectors per set, not numerically solved.','cases':results,'total_passed':sum(x['passed'] for x in results)}
print(json.dumps(report,indent=2)+'\n',end='')
