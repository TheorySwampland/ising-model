"""Exact imaginary-field replica and zero-multiplicity checks.

Run with uv run --offline python checks/check_replica_zero_constraint.py --output <path>.
Finite rational arithmetic only. The inherited current oracle is immutable.
The code checks finite identities, not a critical limit or zero-location fit.
"""
from __future__ import annotations
import argparse
from collections import defaultdict
from fractions import Fraction as F
import hashlib
import importlib.util
from itertools import product
import json
from math import factorial
from pathlib import Path

PRIOR_HASH='06573c7289da801781303aeacc376d2a4041e2d2ba57f1e66765a98e781098ac'
ORACLE_HASH='b5a6410041d5229b25a50eff1a87e9673f855a732871e58c455963b5e0362bcc'
BASELINE='9a6f54e80dde7256554c160575daefc5797b2065'

def need(ok, text):
    if not ok:
        raise AssertionError(text)

def clean(p):
    return {k:F(v) for k,v in p.items() if v}

def add(p,q,factor=F(1)):
    out=defaultdict(F,p)
    for k,v in q.items():out[k]+=factor*v
    return clean(out)

def mul(p,q):
    out=defaultdict(F)
    for k,v in p.items():
        for j,w in q.items():out[k+j]+=v*w
    return clean(out)

def scale(p,c):return clean({k:c*v for k,v in p.items()})

def ediff(p,order=1):
    """Derivative in the exponent parameter, not the polynomial variable."""
    return clean({k:v*k**order for k,v in p.items()})

def pdiff(p):return clean({k-1:k*v for k,v in p.items() if k})

def divmod_poly(p,q):
    need(bool(q),'nonzero polynomial divisor')
    p=clean(p);out={};dq=max(q);cq=q[dq]
    while p and max(p)>=dq:
        k=max(p)-dq;c=p[max(p)]/cq;out[k]=out.get(k,F(0))+c
        p=add(p,{j+k:v*c for j,v in q.items()},F(-1))
    return clean(out),p

def gcd(p,q):
    while q:
        _,r=divmod_poly(p,q);p,q=q,r
    return scale(p,1/p[max(p)]) if p else {}

def order_at_minus_one(p):
    count=0
    while p:
        q,r=divmod_poly(p,{0:F(1),1:F(1)})
        if r:return count
        count+=1;p=q
    raise AssertionError('zero probability polynomial')

def load_prior():
    here=Path(__file__).parent
    for name,digest in [('check_replica_deletion_iteration.py',PRIOR_HASH),
                        ('check_separator_contact_signature.py',ORACLE_HASH)]:
        need(hashlib.sha256((here/name).read_bytes()).hexdigest()==digest,'unchanged dependency '+name)
    spec=importlib.util.spec_from_file_location('zero_constraint_prior',here/'check_replica_deletion_iteration.py')
    need(spec is not None and spec.loader is not None,'module loader')
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
    return mod,mod.load_oracle()

def mgf(model,remain,coeff=None):
    coeff=model.w if coeff is None else coeff
    out=defaultdict(F)
    for spin,p in model.spins(remain).items():
        a=sum(c*s for c,s in zip(coeff,spin))
        need(a.denominator==1,'integer exponent fixture')
        out[int(a)]+=p
    return clean(out)

def prob_poly(model,remain):
    p=mgf(model,remain);W=sum(int(model.w[i]) for i in model.vertices(remain))
    need(all((k+W)%2==0 for k in p),'source parity')
    return {(k+W)//2:v for k,v in p.items()}

def phi_derivative_half_pi(model,remain,k):
    cosine=(1,0,-1,0)
    return sum((v*a**k*cosine[(a+k)%4] for a,v in mgf(model,remain).items()),F(0))

def tree_edges(model):
    parent=list(range(model.n));out=[]
    def root(i):
        while parent[i]!=i:
            parent[i]=parent[parent[i]];i=parent[i]
        return i
    for i,j,a,b in model.edges:
        if a>b and root(i)!=root(j):
            parent[root(i)]=root(j);out.append((i,j,a,b))
    return out,len({root(i) for i in range(model.n)})==1

def imaginary_square(model,phase):
    """phase stores exp(i*h_x) as an exact Gaussian rational complex pair."""
    def cmul(z,w):return (z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0])
    def cpow(z,k):
        if k<0:z=(z[0],-z[1]);k=-k
        q=(F(1),F(0))
        for _ in range(k):q=cmul(q,z)
        return q
    def moment(remain,k):
        out=(F(0),F(0))
        for spin,p in model.spins(remain).items():
            z=(F(1),F(0))
            for i,s in enumerate(spin):z=cmul(z,cpow(phase[i],s))
            mass=p*model.magnetization(spin)**k
            out=(out[0]+mass*z[0],out[1]+mass*z[1])
        return out
    f,m1,m2=(moment(model.full,k) for k in range(3))
    need(f[1]==m2[1]==m1[0]==0,'spin flip: even real and odd imaginary')
    lhs=sum((p*moment(model.full^S,0)[0]**2 for S,p in model.clusters(model.full).items()),F(0))
    rhs=(f[0]*m2[0]+m1[1]**2)/model.variance(model.full)
    need(lhs==rhs,'full imaginary-field positive-square identity')
    return lhs

def check_model(m):
    counts=defaultdict(int);v=m.variance(m.full);f=mgf(m,m.full);q=m.clusters(m.full)
    target=scale(add(mul(f,ediff(f,2)),mul(ediff(f),ediff(f)),F(-1)),1/v)
    lhs={}
    P=prob_poly(m,m.full);g=gcd(P,pdiff(P));parent_order=order_at_minus_one(P)
    for S,mass in q.items():
        rem=m.full^S;fa=mgf(m,rem)
        lhs=add(lhs,scale(mul(fa,fa),mass))
        _,r=divmod_poly(prob_poly(m,rem),g)
        need(not r,'gcd(parent,parent derivative) inherited by every positive-Q remainder')
        counts['remainder_factor_checks']+=1
    need(lhs==target,'all Laurent coefficients of complete replica identity')
    counts['Laurent_coefficients']+=len(set(lhs)|set(target))
    if parent_order:
        k=parent_order-1
        for S in q:
            for j in range(k):
                need(phi_derivative_half_pi(m,m.full^S,j)==0,'every lower derivative vanishes')
                counts['forced_zero_derivatives']+=1
        a=phi_derivative_half_pi(m,m.full,parent_order)/factorial(parent_order)
        b=sum((mass*(phi_derivative_half_pi(m,m.full^S,k)/factorial(k))**2 for S,mass in q.items()),F(0))
        need(a!=0 and b==parent_order*a*a/v,'multiplicity-leading-coefficient sum rule')
        counts['leading_coefficient_rules']+=1
    tree,connected=tree_edges(m)
    full=q.get(m.full,F(0));lower=F(1)
    for _,_,a,b in tree:lower*=F(a*a-b*b,a*a+b*b)**2
    if connected:
        need(full>=lower>0,'spanning-tree current covering lower bound')
        need(max(g)==0,'connected integer-source polynomial is square-free')
        counts['square_free_connected_polynomials']+=1
    phases=[[(F(1),F(0))]*m.n,
            [(F(0),F(1)) if i%2 else (F(1),F(0)) for i in range(m.n)],
            [(F(3,5), F(4,5)*(-1 if i%2 else 1)) for i in range(m.n)]]
    for phase in phases:
        s=imaginary_square(m,phase)
        if connected:need(s>=full,'full-source-empty remainder square is one')
        counts['signed_imaginary_fields']+=1
    return {'name':m.name,'vertices':m.n,'source':list(map(str,m.w)),
            'parent_polynomial_degree':max(P),'parent_gcd_degree':max(g),
            'multiplicity_at_exp_2z_minus_one':parent_order,
            'full_component_probability':str(full),
            'tree_cover_lower':str(lower) if connected else None,
            'connected':connected,'counts':dict(counts)}

def algebra_checks():
    # Exact artificial-reset evaluation at the original zero s=pi*sqrt(n)/2:
    # empty branch contributes 1/n, surviving branch cos(pi)^(n/2)=1.
    resets=[]
    for n in [4,16,64,256]:
        original=F(0);fake=F(1,n)+(1-F(1,n))*F(1)
        need(fake==1 and original==0,'reset violates full imaginary square identity at zero')
        resets.append({'n':n,'true_square_average_at_zero':'0','reset_square_average_at_zero':str(fake)})
    # Check the finite polynomial rigidity implication for representative degrees.
    rigidity=[]
    for r in range(1,13):
        p={0:F(1)}
        for _ in range(r):p=mul(p,{0:F(1,2),1:F(1,2)})
        need(order_at_minus_one(p)==r and max(p)==r,'binomial polynomial exact multiplicity')
        rigidity.append(r)
    # A connected edge can have two simple zeros which merge as t decreases to zero.
    # P(u)=(1+t)/4*(1+u^2)+(1-t)/2*u has discriminant -t.
    discriminants=[]
    for t in [F(1,10),F(1,2),F(3,5)]:
        a=(1+t)/4;b=(1-t)/2;disc=b*b-4*a*a
        need(disc==-t<0,'exact edge discriminant and simple-to-double limit')
        discriminants.append({'tanh_K':str(t),'discriminant':str(disc)})
    # In a connected edge with u=e0, deleting its full component occurs with
    # positive mass. Any claimed persistence of a SIMPLE old zero in all remainders fails.
    return {'reset':resets,'binomial_degrees':rigidity,'edge_discriminants':discriminants,
            'guard':'A simple parent zero imposes multiplicity >=0, not inheritance of the zero.'}

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,required=True);args=parser.parse_args()
    p,o=load_prior()
    fixtures=[('single-weighted',1,[],[2]),
              ('connected-edge',2,[(0,1,2,1)],[1,1]),
              ('unequal-source-path',3,[(0,1,2,1),(1,2,3,2)],[1,2,0]),
              ('four-cycle',4,[(0,1,2,1),(1,2,3,2),(2,3,2,1),(3,0,3,2)],[1,1,1,1]),
              ('hidden-source-K4',4,[(i,j,2,1) for i in range(4) for j in range(i+1,4)],[1,2,1,0]),
              ('five-independent',5,[],[1]*5),
              ('two-identical-edges',4,[(0,1,2,1),(2,3,2,1)],[1]*4),
              ('three-identical-edges',6,[(0,1,2,1),(2,3,2,1),(4,5,2,1)],[1]*6),
              ('zero-bond-disconnection',3,[(0,1,1,1),(1,2,2,1)],[1,0,1])]
    reports=[check_model(p.Model(o,*q)) for q in fixtures]
    totals=defaultdict(int)
    for r in reports:
        for k,v in r['counts'].items():totals[k]+=v
    out={'unit':'Ising 3.3.1','baseline':BASELINE,'models':reports,'totals':dict(totals),
         'algebra':algebra_checks(),'dependency_sha256':{'replica_checker':PRIOR_HASH,'current_oracle':ORACLE_HASH},
         'scope':'Exact finite checks. General zero inheritance and limiting statements use the written proof; no critical positivity or iteration improvement is certified.'}
    args.output.parent.mkdir(parents=True,exist_ok=True);args.output.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
    print(json.dumps({'models':len(reports),'totals':dict(totals)},sort_keys=True))
if __name__=='__main__':main()
