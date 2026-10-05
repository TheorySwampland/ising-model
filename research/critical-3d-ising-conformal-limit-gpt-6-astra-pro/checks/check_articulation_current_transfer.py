"""Exact rooted-cube certificate and all-graph articulation identities.

Run: uv run --offline python checks/check_articulation_current_transfer.py
Optional: --certificate /absolute/path/rooted-cube-certificate.json
The high-temperature/component polynomial builder is reconstructed from the
pending all-source cube batch. It is included so this check does not require
that batch to have been published. No floating arithmetic or fit is used.
"""
from __future__ import annotations
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement, permutations, product
from math import comb, factorial, prod
from pathlib import Path
import argparse
import hashlib
import json
from check_source_averaged_current_transfer import induced_data, component_recurrence, direct_current_law

UNIT = Path(__file__).resolve().parents[1]
COUNT = Counter()
def require(ok, message):
    if not ok:
        raise AssertionError(message)

def trim(p: list[int]) -> tuple[int, ...]:
 while len(p)>1 and not p[-1]:p.pop()
 return tuple(p)
def add(a: tuple[int, ...], b: tuple[int, ...], coef: int = 1) -> tuple[int, ...]:
 out=list(a)+[0]*max(0,len(b)-len(a))
 for i,x in enumerate(b):out[i]+=coef*x
 return trim(out)
def mul(a: tuple[int, ...], b: tuple[int, ...]) -> tuple[int, ...]:
 if not any(a) or not any(b):return (0,)
 out=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  if x:
   for j,y in enumerate(b):
    if y:out[i+j]+=x*y
 return trim(out)
def scale(a: tuple[int, ...], c: int) -> tuple[int, ...]:return tuple(c*x for x in a)
def one_minus(k: int) -> tuple[int, ...]:
 out=[0]*(2*k+1)
 for j in range(k+1):out[2*j]=(-1)**j*comb(k,j)
 return tuple(out)
def coeff_binom_transform(p: tuple[int, ...]) -> tuple[int, ...]:
 # (1+x)^d p(x/(1+x)), x>=0 corresponds 0<=t<1
 d=len(p)-1;out=[0]*(d+1)
 for i,c in enumerate(p):
  if c:
   for j in range(i,d+1):out[j]+=c*comb(d-i,j-i)
 return trim(out)
def build(n: int, edges: list[tuple[int, int]]):
 """Return the zero-source polynomial and all cleared source quartic coefficients."""
 require(n > 0 and all(0 <= i < n and 0 <= j < n and i != j for i,j in edges), "valid loop-free graph")
 require(len(set(tuple(sorted(e)) for e in edges)) == len(edges), "no duplicate edges")
 size=1<<n;full=size-1
 E=[(1,)]*size;h=[{} for _ in range(size)];m=[0]*size;fourth={}
 for S in range(1,size):
  vs=[i for i in range(n) if S>>i&1];ins=[(i,j) for i,j in edges if S>>i&1 and S>>j&1];m[S]=len(ins)
  polys=defaultdict(lambda:[0]*(len(ins)+1))
  for sub in range(1<<len(ins)):
   parity=0
   for k,(i,j) in enumerate(ins):
    if sub>>k&1:parity^=(1<<i)|(1<<j)
   polys[parity][sub.bit_count()]+=1
  E[S]=trim(polys[0]);h[S]={}
  for i,j in combinations_with_replacement(vs,2):
   p=trim(polys[(1<<i)^(1<<j)])
   if any(p):h[S][i,j]=scale(p,1 if i==j else 2)
  if S==full:
   for q in combinations_with_replacement(range(n),4):
    parity=0; fac=24
    for v in q:parity^=1<<v
    for count in Counter(q).values():fac//=factorial(count)
    fourth[q]=scale(trim(polys[parity]),fac)
 b=[{} for _ in range(size)];C=[{} for _ in range(size)]
 for S in range(1,size):
  b[S]={p:mul(E[S],x) for p,x in h[S].items()};T=(S-1)&S
  while T:
   cross=m[S]-m[T]-m[S^T]
   factor=mul(mul(E[S^T],E[S^T]),one_minus(cross))
   for p,x in b[T].items():b[S][p]=add(b[S].get(p,(0,)),mul(x,factor),-1)
   T=(T-1)&S
  b[S]={p:x for p,x in b[S].items() if any(x)}
  factor=mul(mul(E[full^S],E[full^S]),one_minus(m[full]-m[S]-m[full^S]))
  C[S]={p:mul(x,factor) for p,x in b[S].items()}
 dis=defaultdict(lambda:(0,))
 for S in range(1,size):
  T=full^S
  while T:
   for p,x in C[S].items():
    for q,y in C[T].items():
     r=tuple(sorted(p+q));dis[r]=add(dis[r],mul(x,y))
   T=(T-1)&(full^S)
 H2sq=defaultdict(lambda:(0,));E2=mul(E[-1],E[-1]);E3=mul(E2,E[-1])
 for p,x in h[-1].items():
  for q,y in h[-1].items():
   r=tuple(sorted(p+q));H2sq[r]=add(H2sq[r],mul(x,y))
 P={r:add(add(scale(mul(H2sq[r],E2),2),mul(fourth[r],E3),-1),dis[r]) for r in fourth}
 return E[-1],P



def spadd(a,b,c=1):
    out=dict(a)
    for k,p in b.items():out[k]=add(out.get(k,(0,)),p,c)
    return out

def spmul(a,b):
    out={}
    for k,p in a.items():
        for l,q in b.items():
            key=tuple(sorted(k+l));out[key]=add(out.get(key,(0,)),mul(p,q))
    return out

def upmul(a,p,c=1):return {k:scale(mul(q,p),c) for k,q in a.items()}
def power(p,n):
    out=(1,)
    for _ in range(n):out=mul(out,p)
    return out

def transform(p,D):
    require(len(p)<=D+1,'polynomial degree budget')
    return tuple(sum(p[j]*comb(D-j,k-j) for j in range(min(k,len(p)-1)+1)) for k in range(D+1))

def value(p,t):
    y=Q(0)
    for a in reversed(p):y=t*y+a
    return y

def source_value(P,w,t):return sum(value(p,t)*prod(w[i] for i in k) for k,p in P.items())

def permutations_cube(root_fixed=False):
    return [tuple(sum(((v>>axes[j])&1)<<j for j in range(3))^flip for v in range(8))
            for axes in permutations(range(3)) for flip in ([0] if root_fixed else range(8))]

def certify(P,D,group,name):
    rows=[];seen=set()
    for key in sorted(P):
        if key in seen:continue
        orb=sorted({tuple(sorted(g[i] for i in key)) for g in group});seen.update(orb)
        p=P[key];require(all(P[k]==p for k in orb),'complete orbit equality')
        b=transform(p,D);require(all(x>=0 for x in b),name+' coefficient sign')
        COUNT[name+'_orbits']+=1;COUNT[name+'_integers']+=len(b)
        COUNT['orbit_member_equalities']+=len(orb)
        for x in [Q(0),Q(1,3),Q(1),Q(3)]:
            require(value(b,x)==(1+x)**D*value(p,x/(1+x)),'independent coordinate transform')
            COUNT['transform_evaluations']+=1
        rows.append({'representative':key,'orbit':orb,'t':p,'x':b})
    require(len(seen)==len(P),'all monomials certified')
    return rows

def cube_certificate():
    edges=[(i,i^(1<<b)) for i in range(8) for b in range(3) if i<(i^(1<<b))]
    z,P=build(8,edges)
    require(z==(1,0,0,0,6,0,16,0,9) and len(P)==330,'cube base normalization')
    base=certify(P,48,permutations_cube(),'base')
    require(len(base)==19,'base orbit count')
    for i in range(8):require(P[i,i,i,i]==power(z,4),'diagonal source margin')
    # Independently enumerate parity characters for the root-to-site two-point numerators.
    nums=defaultdict(lambda:[0]*13)
    for mask in range(1<<12):
        boundary=0
        for j,(a,b) in enumerate(edges):
            if mask>>j&1:boundary^=(1<<a)|(1<<b)
        nums[boundary][mask.bit_count()]+=1
    m={(j,):trim(nums[1^(1<<j)]) for j in range(1,8)}
    f1={k[1:]:p for k,p in P.items() if k.count(0)==1}
    f2={k[2:]:p for k,p in P.items() if k.count(0)==2}
    m2=spmul(m,m);m3=spmul(m2,m)
    U=spadd(f1,upmul(m3,z),-1)
    A=spadd(f2,upmul(m2,power(z,2),3),-1)
    V=spadd(upmul(spmul(m,U),power(z,3),4),spmul(A,A),-1)
    uc=certify(U,48,permutations_cube(True),'root_U')
    vc=certify(V,96,permutations_cube(True),'root_V')
    require(len(uc)==23 and len(vc)==51,'root stabilizer orbit counts')
    require(len(U)==84 and len(V)==210,'complete rooted source monomials')
    # The middle coefficient can be negative: the proof really uses the PSD quadratic.
    require(value(A[(7,7)],Q(1,10))<0,'not a coefficientwise root-load proof')
    COUNT['negative_middle_coefficient_guards']+=1
    for t in [Q(1,4),Q(2,3)]:
        for w in [[Q(0)]+[Q(1)]*7,[Q(0),Q(1),Q(0),Q(2),Q(0),Q(1),Q(0),Q(3)]]:
            pr=profile(8,edges,[t]*12,w,0)
            mn=source_value(m,w,t);den=value(z,t)
            require(pr['m']==mn/den,'root moment independently enumerated')
            a=pr['f2']-3*pr['m']**2;b=pr['f1']-pr['m']**3
            require(source_value(U,w,t)==b*den**4,'U matched to independent cluster law')
            require(source_value(V,w,t)==(4*pr['m']*b-a*a)*den**8,'V matched to independent cluster law')
            for load in [Q(0),Q(1,3),Q(2),Q(7)]:
                inc=pr['f1']*load+pr['f2']*load**2+4*pr['m']*load**3+load**4
                require(inc>=load*(load+pr['m'])**3,'root-source increment guard')
                COUNT['root_increment_evaluations']+=1
            COUNT['independent_root_profiles']+=1
    return {'base_degree':48,'root_U_degree':48,'root_V_degree':96,'z':z,
            'base':base,'root_U':uc,'root_V':vc,'scope':'Exact isolated-cube rooted inequality, all positive sources and all 0<=t<1.'}

def overlap(a,b):return sum(x*y for s,x in enumerate(a) for t,y in enumerate(b) if s&t)

def profile(n,edges,ts,w,r):
    W,V,G,D=induced_data(n,edges,ts,w);_,law=component_recurrence(n,W,V)
    shifted=[]
    for c in [1,2]:
        ww=[a+c*int(i==r) for i,a in enumerate(w)]
        _,VV,_,_=induced_data(n,edges,ts,ww);_,ll=component_recurrence(n,W,VV)
        shifted.append([x*VV[-1] for x in ll])
    raw=[x*V[-1] for x in law]
    root=[(c-2*b+a)/2 for a,b,c in zip(raw,*shifted)]
    mixed=[(b-a-c)/2 for a,b,c in zip(raw,shifted[0],root)]
    require(all(a>=0 for a in root+mixed),'positive polarized source measures')
    m=sum(w[i]*G[i][r] for i in range(n))
    require(sum(root)==1 and sum(mixed)==m,'root and one-mark normalization')
    require(sum(raw[s] for s in range(1<<n) if s>>r&1)==m*m,'root visit mass')
    norm=third=Q(0)
    for spins in product((-1,1),repeat=n):
        p=prod(t.denominator+t.numerator*spins[i]*spins[j] for (i,j),t in zip(edges,ts))
        M=sum(w[i]*spins[i] for i in range(n));norm+=p;third+=p*spins[r]*M**3
    T=3*V[-1]*m-third/norm;J=overlap(raw,mixed);k=overlap(raw,root)
    F=D-overlap(raw,raw);f1=4*(T-J);f2=8*m*m-2*k
    return {'m':m,'v':V[-1],'D':D,'N':overlap(raw,raw),'f0':F,'f1':f1,'f2':f2,
            'a':f2-6*m*m,'b':f1-2*m*f2+8*m**3,'c':F-m*f1+m*m*f2-3*m**4,
            'J':J,'k':k,'T':T,'law':law}

def join(A,B):
    n,e,t,w=A;nb,eb,tb,wb=B;mapping=[0]+list(range(n,n+nb-1))
    return (n+nb-1,e+[(mapping[i],mapping[j]) for i,j in eb],t+tb,[w[0]+wb[0]]+w[1:]+wb[1:])

def finite_gluing():
    edge=(2,[(0,1)],[Q(1,2)],[Q(0),Q(1)])
    triangle=(3,[(0,1),(1,2),(2,0)],[Q(1,3)]*3,[Q(1),Q(2),Q(1)])
    path=(3,[(0,1),(1,2)],[Q(1,2),Q(2,3)],[Q(0),Q(1),Q(3)])
    square=(4,[(0,1),(1,2),(2,3),(3,0)],[Q(1,2)]*4,[Q(0),Q(1),Q(0),Q(2)])
    pairs=[(edge,edge),(triangle,edge),(triangle,path),(square,edge),(square,path),(triangle,triangle)]
    results=[]
    for A,B in pairs:
        pa=profile(*A,0);pb=profile(*B,0);H=join(A,B);ph=profile(*H,0)
        m=pa['m']+pb['m']
        predicted=m**4+(pa['a']+pb['a'])*m*m+(pa['b']+pb['b'])*m+pa['c']+pb['c']
        require(ph['f0']==predicted and ph['m']==m,'whole gluing polynomial')
        for k in ['a','b','c']:require(ph[k]==pa[k]+pb[k],'centered root charge additivity')
        N=pa['N']+pb['N']+4*pb['m']*pa['J']+4*pa['m']*pb['J']
        N+=2*pa['m']**2*pb['k']+2*pb['m']**2*pa['k']+2*pa['m']**2*pb['m']**2
        require(ph['N']==N,'all endpoint sector counts')
        if len(H[1])<=6:
            oracle,_=direct_current_law(*H)
            require(oracle==ph['law'],'independent five-state current gluing oracle')
            COUNT['current_oracle_gluings']+=1
        COUNT['exact_glued_graphs']+=1
        results.append({'vertices':H[0],'edges':len(H[1]),'margin':str(ph['f0'])})
    triple=join(join(edge,edge),edge);p=profile(*triple,0);e=profile(*edge,0)
    require(p['a']==3*e['a'] and p['b']==3*e['b'] and p['c']==3*e['c'],'three-block associativity')
    # Two sourced clusters may meet through only one root-containing branch.
    q=Q(1,4);hit=2*q*q*(2-q)-q*q
    H=join(edge,edge)
    pl=profile(H[0],H[1],H[2],[Q(0),Q(1),Q(0)],0)
    pr=profile(H[0],H[1],H[2],[Q(0),Q(0),Q(1)],0)
    require(overlap(pl['law'],pr['law'])==hit,'independent induced-cluster shortcut check')
    require(hit==Q(5,32) and hit-q*q==Q(3,32),'naive both-root shortcut refuted')
    COUNT['missed_attachment_counterchecks']+=1
    return results

def main():
    require(__debug__,'Python optimization flags would disable this guard')
    args=argparse.ArgumentParser();args.add_argument('--certificate',type=Path);opt=args.parse_args()
    cert=cube_certificate();examples=finite_gluing()
    encoded=(json.dumps(cert,sort_keys=True,separators=(',',':'))+'\n').encode()
    if opt.certificate:opt.certificate.write_bytes(encoded)
    proof=UNIT/'work/articulation-current-transfer.md'
    report={'all_exact_checks_passed':True,'arithmetic':'Integer polynomials and rational spin/current sums; no floating signs.',
            'counts':dict(COUNT),'gluing_examples':examples,'certificate_sha256':hashlib.sha256(encoded).hexdigest(),
            'certificate_bytes':len(encoded),'proof_sha256':hashlib.sha256(proof.read_bytes()).hexdigest(),
            'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'scope':'All-graph one-vertex gluing identity; computer-assisted homogeneous rooted cube inequality and arbitrary one-root cube bouquets. No multiple-terminal gluing, critical positive lower bound, or independent/formal verification.'}
    (UNIT/'output/articulation-current-transfer-checks.json').write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
    print(json.dumps(report,indent=2,sort_keys=True))
if __name__=='__main__':main()
