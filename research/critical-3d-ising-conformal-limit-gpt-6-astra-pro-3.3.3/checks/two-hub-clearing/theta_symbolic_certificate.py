"""Sparse exact polynomial certificate for all degree-six leaf-source types.

No floating point or external algebra package.  Rational functions use the
positive denominator factors c, c+1, x+1, c+x.  The connected-activity model
and the final algebraic checks are recorded separately.
"""
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import comb, gcd, lcm
from functools import reduce
from pathlib import Path
import json

def pa(*polys):
    d=defaultdict(Q)
    for p in polys:
        for k,v in p.items():d[k]+=v
    return {k:v for k,v in d.items() if v}
def pm(a,b):
    d=defaultdict(Q)
    for (i,j),v in a.items():
        for (k,l),w in b.items():d[i+k,j+l]+=v*w
    return {k:v for k,v in d.items() if v}
def pp(a,n):
    b={(0,0):Q(1)}
    while n:
        if n&1:b=pm(b,a)
        a=pm(a,a);n//=2
    return b
def divide(a,b):
    """Exact multivariate division by one monic positive linear factor."""
    d=dict(a);quo={};rem={};lead=max(b)
    while d:
        k=max(d);v=d[k]
        if k[0]>=lead[0] and k[1]>=lead[1]:
            z=(k[0]-lead[0],k[1]-lead[1]);quo[z]=quo.get(z,Q(0))+v
            for (i,j),w in b.items():
                ij=(i+z[0],j+z[1]);d[ij]=d.get(ij,Q(0))-v*w
                if not d[ij]:d.pop(ij,None)
        else:rem[k]=d.pop(k)
    return None if rem else quo

FACTORS=({(1,0):Q(1)},{(1,0):Q(1),(0,0):Q(1)},
         {(0,1):Q(1),(0,0):Q(1)},{(1,0):Q(1),(0,1):Q(1)})
class R:
    def __init__(self,n=0,d=(0,0,0,0)):
        self.n={(0,0):Q(n)} if isinstance(n,(int,Q)) and n else ({} if not n else dict(n))
        self.d=list(d)
        if not self.n:self.d=[0]*4
        else:
            for i in range(4):
                while self.d[i]:
                    v=divide(self.n,FACTORS[i])
                    if v is None:break
                    self.n=v;self.d[i]-=1
        self.d=tuple(self.d)
    def __add__(a,b):
        b=b if isinstance(b,R) else R(b);d=tuple(max(i,j) for i,j in zip(a.d,b.d))
        an=a.n;bn=b.n
        for i in range(4):
            an=pm(an,pp(FACTORS[i],d[i]-a.d[i]));bn=pm(bn,pp(FACTORS[i],d[i]-b.d[i]))
        return R(pa(an,bn),d)
    __radd__=__add__
    def __neg__(a):return R({k:-v for k,v in a.n.items()},a.d)
    def __sub__(a,b):return a+-R(b) if not isinstance(b,R) else a+-b
    def __rsub__(a,b):return R(b)+-a
    def __mul__(a,b):
        b=b if isinstance(b,R) else R(b)
        return R(pm(a.n,b.n),tuple(i+j for i,j in zip(a.d,b.d)))
    __rmul__=__mul__
    def __pow__(a,n):
        assert n>=0
        return R(pp(a.n,n),tuple(i*n for i in a.d))
    def at(a,c,x):
        n=sum((v*c**i*x**j for (i,j),v in a.n.items()),Q(0))
        for z,e in zip((c,c+1,x+1,c+x),a.d):n/=z**e
        return n
    def lower_m(a):
        assert not a.d[3],('uncancelled c+x factor in Psi',a.d)
        if not a.n:return R()
        k=max(j for i,j in a.n);n={(i+k-j,j):v for (i,j),v in a.n.items()}
        d0=a.d[0]+k-a.d[2]
        if d0<0:n={(i-d0,j):v for (i,j),v in n.items()};d0=0
        return R(n,(d0,a.d[1],0,a.d[2]))
    def shifted(a):
        d=defaultdict(Q)
        for (i,j),v in a.n.items():
            for k in range(i+1):
                for l in range(j+1):d[k,l]+=v*comb(i,k)*comb(j,l)
        return {k:v for k,v in d.items() if v}

c=R({(1,0):Q(1)});x=R({(0,1):Q(1)});one=R(1)
q=R({(1,0):Q(1),(0,0):Q(-1)},(0,1,0,0))
p=R({(1,0):Q(1,2),(0,0):Q(-1,2)},(1,0,0,0))
r=R({(2,0):Q(1),(0,0):Q(-1)},(2,0,0,0))
z=2*p
g=r*x*R(1,(0,0,1,0))
gm=r*x*R(1,(0,0,0,1))
p0=(c+x)**2*R(1,(2,0,2,0))
A0=8*x*R(1,(0,0,2,0))
w1=x**2*R(1,(0,0,2,0));w2=-2*x*R(1,(0,0,2,0))

def subunit(beta,j):
    b=list(beta);b[j]-=1;return tuple(b)
def keypair(k,i,j):
    a=[0]*k;a[i]+=1;a[j]+=1;return tuple(a)
def square_coefficient(quad,beta):
    out=R()
    for a,v in quad.items():
        b=tuple(i-j for i,j in zip(beta,a))
        if all(i>=0 for i in b) and b in quad:out+=v*quad[b]
    return out
def singleton_part(beta,G,H):
    k=len(beta);out=R()
    for root in range(k):
        quad={keypair(k,root,root):one}
        for i in range(k):
            for j in range(i+1,k):quad[keypair(k,i,j)]=2*(G if root in (i,j) else H)
        out+=square_coefficient(quad,subunit(beta,root))
    return out
def bernoulli_part(beta,prob,G,Qcomplement=R()):
    k=len(beta);out=R()
    for bits in product((0,1),repeat=k):
        count=sum(bits)
        if not count:continue
        quad={keypair(k,i,i):one for i in range(k) if bits[i]}
        for i in range(k):
            for j in range(i+1,k):
                quad[keypair(k,i,j)]=2*(G-(Qcomplement if not bits[i] and not bits[j] else R()))
        coef=sum((square_coefficient(quad,subunit(beta,i)) for i in range(k) if bits[i]),R())
        out+=prob**count*(1-prob)**(k-count)*coef
    return out

@lru_cache(None)
def psi(beta):
    assert all(b>0 for b in beta) and sum(beta)==5
    return p0*singleton_part(beta,g,g-gm)+A0*bernoulli_part(beta,p,g,q)+w1*bernoulli_part(beta,r,g)+w2*bernoulli_part(beta,z,g)
@lru_cache(None)
def star_psi(beta):
    assert all(b>0 for b in beta) and sum(beta)==5
    return (1-q)*singleton_part(beta,q,R())+bernoulli_part(beta,q,q)

def B_coefficient(alpha):
    out=R();k=len(alpha)
    for i in range(k):
        beta=tuple(sorted((b for b in subunit(alpha,i) if b),reverse=True))
        out+=psi(beta)
        if alpha[i]==1:out-=p0*psi(beta).lower_m()+A0*p*(1-p)**(k-1)*star_psi(beta)
    if alpha==(5,1):out-=w1*r*(1-r)+w2*z*(1-z)
    return out

PARTITIONS=((6,),(5,1),(4,2),(4,1,1),(3,3),(3,2,1),(3,1,1,1),(2,2,2),(2,2,1,1),(2,1,1,1,1),(1,1,1,1,1,1))
def serialize(poly):return [[i,j,str(v)] for (i,j),v in sorted(poly.items())]
def positive_factorization(coefficient):
    num=dict(coefficient.n);powers=[]
    for factor in ({(1,0):Q(1),(0,0):Q(-1)},FACTORS[1],{(0,1):Q(1)}):
        n=0
        while (quo:=divide(num,factor)) is not None:num=quo;n+=1
        powers.append(n)
    denominator=reduce(lcm,(v.denominator for v in num.values()),1)
    common=Q(reduce(gcd,(int(v*denominator) for v in num.values())),denominator)
    num={k:v/common for k,v in num.items()}
    shifted=R(num).shifted()
    assert all(v>0 for v in shifted.values())
    return dict(constant=str(common),factors=['c-1','c+1','x'],factor_powers=powers,remainder=serialize(num),shifted_remainder=serialize(shifted))
def main():
    rows=[]
    for alpha in PARTITIONS:
        coefficient=B_coefficient(alpha);shifted=coefficient.shifted();negative={k:v for k,v in shifted.items() if v<0}
        row=dict(partition=alpha,denominator_factors=['c','c+1','1+x','c+x'],denominator_powers=coefficient.d,numerator=serialize(coefficient.n),shifted_numerator=serialize(shifted),shifted_negative=serialize(negative),positive_factorization=positive_factorization(coefficient))
        rows.append(row)
        print(json.dumps(dict(partition=alpha,denominator=coefficient.d,terms=len(coefficient.n),shifted_terms=len(shifted),negative_terms=len(negative))),flush=True)
    Path(__file__).with_name('theta-all-partition-certificates.json').write_text(json.dumps(dict(scope='Formal finite K2m leaf-source coefficient computation; denominator factors positive for c>1,x>=1.',coefficients=rows),indent=2)+'\n')
if __name__=='__main__':main()
