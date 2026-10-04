"""Exact checks of unrestricted-phase transfer on the stated graph class.

Run with uv run --offline python checks/check_series_parallel_phase.py.
Integer complex arithmetic is used for transfer matrices and direct spin sums.
A phase (c,s) means (c+i*s)/sqrt(c*c+s*s); its common positive scale is omitted.
No numerical optimization result or unrestricted-lattice assertion is tested.
"""
from __future__ import annotations
import argparse
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod
from pathlib import Path
import hashlib
import json
import random

UNIT=Path(__file__).resolve().parents[1]
COUNT=Counter()
ONE=(1,0)
ZERO=(0,0)
ANGLES=[(1,0),(0,1),(4,3),(3,-4),(-5,12),(99,-20)]

def require(ok,msg):
    if not ok: raise AssertionError(msg)

def add(a,b): return a[0]+b[0],a[1]+b[1]
def mul(a,b): return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def conj(a): return a[0],-a[1]
def norm(a): return a[0]*a[0]+a[1]*a[1]
def cmul(*args):
    a=ONE
    for b in args: a=mul(a,b)
    return a

def mm(A,B):
    return [[add(mul(A[i][0],B[0][j]),mul(A[i][1],B[1][j])) for j in range(2)] for i in range(2)]
def had(A,B): return [[mul(A[i][j],B[i][j]) for j in range(2)] for i in range(2)]
def D(p): return [[p,ZERO],[ZERO,conj(p)]]

@dataclass
class Node:
    op: str
    x: int
    y: int
    left: Node|None=None
    right: Node|None=None
    v: int|None=None
    t: Q|None=None

class Network:
    def __init__(self,spec):
        self.n=2;self.edges=[]
        self.root=self.build(spec,0,1)
    def build(self,spec,x,y):
        if isinstance(spec,Q):
            require(0<spec<1,'positive finite edge')
            self.edges.append((x,y,spec))
            return Node('edge',x,y,t=spec)
        kind,L,R=spec
        require(kind in ('s','p'),'operation')
        if kind=='s':
            v=self.n;self.n+=1
            a=self.build(L,x,v);b=self.build(R,v,y)
            return Node(kind,x,y,a,b,v)
        return Node(kind,x,y,self.build(L,x,y),self.build(R,x,y))
    def transfer(self,phases,check=True):
        def rec(N):
            if N.op=='edge':
                a=N.t.denominator+N.t.numerator;b=N.t.denominator-N.t.numerator
                A=[[(a,0),(b,0)],[(b,0),(a,0)]]
                return A,A,N.t
            M1,Z1,g1=rec(N.left);M2,Z2,g2=rec(N.right)
            if N.op=='s':
                M=mm(mm(M1,D(phases.get(N.v,ONE))),M2);Z=mm(Z1,Z2);g=g1*g2
            else:
                M=had(M1,M2);Z=had(Z1,Z2);g=(g1+g2)/(1+g1*g2)
            if check:
                quality(M,Z)
                require(g==Q(Z[0][0][0]-Z[0][1][0],Z[0][0][0]+Z[0][1][0]),'origin correlation recursion')
                COUNT[N.op+'_composition_checks']+=1
            return M,Z,g
        return rec(self.root)

def quality(M,Z):
    a,b=M[0];require(M[1]==[conj(b),conj(a)],'spin-flip structure')
    A,B=Z[0][0][0],Z[0][1][0]
    require(A>B>0 and all(v[1]==0 for row in Z for v in row),'positive zero-phase transfer')
    require(norm(a)>norm(b),'positive phase determinant')
    require(norm(b)*A*A<=norm(a)*B*B,'normalized modulus bound')
    COUNT['quality_inequalities']+=1

def enumerate_transfer(n,edges,x,y,phases):
    I=[i for i in range(n) if i not in (x,y)]
    M=[[ZERO,ZERO],[ZERO,ZERO]]
    for spins in product((1,-1),repeat=n):
        w=prod(t.denominator+t.numerator*spins[i]*spins[j] for i,j,t in edges)
        z=(w,0)
        for v in I:
            c,s=phases.get(v,ONE);z=mul(z,(c,s*spins[v]))
        ix=(1-spins[x])//2;iy=(1-spins[y])//2
        M[ix][iy]=add(M[ix][iy],z)
        COUNT['direct_spin_configurations']+=1
    return M

def terminal_data(M,px,py):
    a,b=M[0];A=cmul(px,py,a);B=cmul(px,conj(py),b)
    # Scaled F and phase derivatives, all divided by the same Z and phase norm.
    return 2*(A[0]+B[0]),-2*(A[1]+B[1]),-2*(A[1]-B[1]),-2*(A[0]-B[0])

def check_terminals(M,Z,g):
    for px,py in [(ANGLES[k],ANGLES[(k+2)%len(ANGLES)]) for k in range(len(ANGLES))]:
        F,X,Y,XY=terminal_data(M,px,py)
        J=(1+g*g)*(X*Y-F*XY)-g*(F*F+X*X+Y*Y+XY*XY)
        rhs=4*((1-g)**2*norm(M[0][0])-(1+g)**2*norm(M[0][1]))*norm(px)*norm(py)
        require(J==rhs and J>=0,'scaled full-phase J identity')
        require(X*Y-F*XY==4*(norm(M[0][0])-norm(M[0][1]))*norm(px)*norm(py),'Rayleigh determinant')
        COUNT['terminal_phase_identities']+=1
    # A rational, nonzero scaled phase puts F exactly at zero.
    a,b=M[0];u,v=add(a,b);require(u*u+v*v>0,'nonzero row sum')
    F,X,Y,XY=terminal_data(M,(v,u),ONE)
    require(F==0 and X*Y>0,'engineered real zero')
    ratio=Q(X,Y)
    require(g<=ratio<=1/g,'exact zero ratio')
    require((X-g*Y)*(Y-g*X)>=g*XY*XY,'strong exact zero inequality')
    COUNT['exact_zero_ratios']+=1

T=[Q(1,8),Q(1,3),Q(1,2),Q(3,4)]
def path(n,t=Q(1,2)):
    if n==1:return t
    return ('s',t,path(n-1,t))
def ladder(rungs,t=Q(1,2)):
    if rungs==1:return t
    return ('p',t,('s',t,('s',ladder(rungs-1,t),t)))
def random_spec(rng,leaves):
    if leaves==1:return rng.choice(T)
    left=rng.randint(1,leaves-1)
    return (rng.choice(['s','p']),random_spec(rng,left),random_spec(rng,leaves-left))

def finite_networks():
    rng=random.Random(412109)
    specs=[('edge',T[0]),('inhomogeneous-parallel',('p',T[0],T[3]))]
    specs += [('path-'+str(n),path(n,T[n%4])) for n in range(2,9)]
    specs += [('ladder-'+str(n),ladder(n)) for n in range(2,6)]
    specs += [('random-'+str(k),random_spec(rng,7+k%6)) for k in range(12)]
    records=[]
    for name,spec in specs:
        net=Network(spec);require(net.n<=13,'enumeration size guard')
        Zdirect=enumerate_transfer(net.n,net.edges,0,1,{})
        for k in range(6):
            phases={v:ANGLES[(v+k)%len(ANGLES)] for v in range(2,net.n)}
            M,Z,g=net.transfer(phases)
            require(Z==Zdirect,'direct zero-phase transfer')
            require(M==enumerate_transfer(net.n,net.edges,0,1,phases),'direct complex transfer')
            check_terminals(M,Z,g)
            COUNT['direct_network_cases']+=1
        records.append({'name':name,'vertices':net.n,'edges':len(net.edges),'g':str(g)})
    return records

def large_networks():
    records=[]
    for rungs in [8,16,32,64,128]:
        net=Network(ladder(rungs))
        phases={v:ANGLES[2+(v%4)] for v in range(2,net.n)}
        M,Z,g=net.transfer(phases)
        check_terminals(M,Z,g)
        records.append({'rungs':rungs,'vertices':net.n,'phased_interior_vertices':net.n-2,
                        'transfer_entry_max_bits':max(abs(z).bit_length() for row in M for c in row for z in c),
                        'method':'exact recursive transfer, not direct spin enumeration'})
    return records

def cactus_tests():
    graphs=[('two-squares',7,[(0,1),(1,2),(2,3),(3,0),(3,4),(4,5),(5,6),(6,3)]),
            ('cycle-with-branches',8,[(0,1),(1,2),(2,3),(3,0),(1,4),(4,5),(3,6),(3,7)]),
            ('three-triangles',7,[(0,1),(1,2),(2,0),(2,3),(3,4),(4,2),(4,5),(5,6),(6,4)])]
    for name,n,edges in graphs:
        E=[(a,b,T[(i+1)%4]) for i,(a,b) in enumerate(edges)]
        for x,y in combinations(range(n),2):
            Z=enumerate_transfer(n,E,x,y,{})
            g=Q(Z[0][0][0]-Z[0][1][0],Z[0][0][0]+Z[0][1][0])
            for k in [0,2,4]:
                phases={v:ANGLES[(v+k)%len(ANGLES)] for v in range(n)}
                M=enumerate_transfer(n,E,x,y,phases)
                quality(M,Z);check_terminals(M,Z,g)
                COUNT['cactus_all_pair_cases']+=1

def mixed_module_tests():
    # Each complete K4 module has exactly two internal phase sites; it is not an
    # edge-built SP graph, but the inherited four-phase theorem certifies it.
    local=[(i,j,T[k%4]) for k,(i,j) in enumerate(combinations(range(4),2))]
    Z0=enumerate_transfer(4,local,0,1,{})
    g0=Q(Z0[0][0][0]-Z0[0][1][0],Z0[0][0][0]+Z0[0][1][0])
    for op in ['s','p']:
        maps=([0,2,3,4],[2,1,5,6]) if op=='s' else ([0,1,2,3],[0,1,4,5])
        n=7 if op=='s' else 6
        E=[(vmap[i],vmap[j],t) for vmap in maps for i,j,t in local]
        for k in range(6):
            phases={v:ANGLES[(v+k)%len(ANGLES)] for v in range(2,n)}
            mats=[]
            for vmap in maps:
                ph={j:phases.get(vmap[j],ONE) for j in [2,3]}
                M=enumerate_transfer(4,local,0,1,ph);quality(M,Z0);mats.append(M)
            if op=='s':
                M=mm(mm(mats[0],D(phases[2])),mats[1]);Z=mm(Z0,Z0);g=g0*g0
            else:
                M=had(*mats);Z=had(Z0,Z0);g=2*g0/(1+g0*g0)
            require(M==enumerate_transfer(n,E,0,1,phases),'module phase counting')
            require(Z==enumerate_transfer(n,E,0,1,{}),'module zero normalization')
            quality(M,Z);check_terminals(M,Z,g);COUNT['non_SP_certified_module_compositions']+=1

def guards():
    net=Network(path(3));E=net.edges
    # build(path) labels internal vertices 2,3, so use physical path 0-1-2-3 independently.
    E=[(0,1,Q(1,2)),(1,2,Q(1,2)),(2,3,Q(1,2))]
    Z=enumerate_transfer(4,E,0,3,{})
    g=Q(Z[0][0][0]-Z[0][1][0],Z[0][0][0]+Z[0][1][0]);zn=2*(Z[0][0][0]+Z[0][1][0])
    values=[]
    for ph in [{1:(4,3)},{1:(4,3),2:(99,-20)}]:
        M=enumerate_transfer(4,E,0,3,ph)
        F,X,Y,XY=terminal_data(M,ONE,ONE)
        J=((1+g*g)*(X*Y-F*XY)-g*(F*F+X*X+Y*Y+XY*XY))/(zn*zn*prod(norm(z) for z in ph.values()))
        values.append(J)
    require(values==[Q(81,2560),Q(712809,26114560)] and values[1]<values[0],'phase decrease')
    verts=list(product(range(2),repeat=3))
    sets=[{(0,0,0)},{(0,0,1),(0,1,1)},{(0,1,0),(1,1,0)},{(1,0,0),(1,0,1),(1,1,1)}]
    edge=lambda u,v:sum(a!=b for a,b in zip(u,v))==1
    require(set.union(*sets)==set(verts) and sum(map(len,sets))==8,'minor partition')
    def connected(S):
        seen={next(iter(S))}
        while True:
            new=seen|{v for v in S if any(edge(u,v) for u in seen)}
            if new==seen:return seen==S
            seen=new
    require(all(connected(S) for S in sets),'connected minor branch sets')
    joins=[]
    for i,j in combinations(range(4),2):
        uv=next(((u,v) for u in sorted(sets[i]) for v in sorted(sets[j]) if edge(u,v)),None)
        require(uv is not None,'K4 pair adjacency');joins.append({'branches':[i,j],'edge':uv})
    # Incorrectly reusing one path as two independent parallel children changes g already at zero.
    true_g=Q(1,4);false_g=2*true_g/(1+true_g*true_g)
    require(false_g>true_g,'overlap composition guard')
    A=[[(5,0),(3,0)],[(3,0),(5,0)]];B=[[(3,4),(3,0)],[(3,0),(3,-4)]]
    quality(A,A);quality(B,A)
    M=[[add(A[i][j],B[i][j]) for j in range(2)] for i in range(2)]
    Z=[[add(A[i][j],A[i][j]) for j in range(2)] for i in range(2)]
    require(norm(M[0][0])-norm(M[0][1])==44,'sum still has positive determinant')
    require(Q(norm(M[0][1]),norm(M[0][0]))==Q(9,20)>Q(9,25),'positive-sum closure fails')
    F,X,Y,XY=terminal_data(M,ONE,ONE);g=Q(1,4)
    sumJ=((1+g*g)*(X*Y-F*XY)-g*(F*F+X*X+Y*Y+XY*XY))/32**2
    require(sumJ==Q(-45,1024),'sum-calibrated J')
    return {'phase_decrease':{'before':str(values[0]),'after':str(values[1])},'cube_K4_minor_edges':joins,'positive_sum_guard':{'phase_ratio_squared':'9/20','origin_ratio_squared':'9/25','J':str(sumJ),'physical_Ising_counterexample':False},
            'shared_interior_guard':{'actual_two_edge_path_g':str(true_g),'false_duplicated_parallel_g':str(false_g)}}

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--write-results',type=Path);args=parser.parse_args()
    require(__debug__,'debug checks required')
    models=finite_networks();large=large_networks();cactus_tests();mixed_module_tests();negative=guards()
    proof=UNIT/'work/series-parallel-phase-transfer.md'
    report={'all_listed_exact_checks_passed':True,'arithmetic':'Integer complex transfers and spin sums; exact rational comparison. No floating signs or eigensolver.',
            'counts':dict(sorted(COUNT.items())),'models':models,'large_ladders':large,'negative_controls':negative,
            'proof_sha256':hashlib.sha256(proof.read_bytes()).hexdigest(),'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'scope':'Only the stated series-parallel/cactus and algebraic checks. Large cases use recursion, not full enumeration. Universal graph-class proof is written separately; no unrestricted cubic-lattice, critical-limit, independent-agent or formal certification.'}
    text=json.dumps(report,indent=2,sort_keys=True)+'\n'
    if args.write_results:args.write_results.parent.mkdir(parents=True,exist_ok=True);args.write_results.write_text(text)
    print(text,end='')
if __name__=='__main__':main()
