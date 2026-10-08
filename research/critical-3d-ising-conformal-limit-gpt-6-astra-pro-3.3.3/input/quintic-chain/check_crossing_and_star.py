"""Exact supplementary checks of FS crossing partitions and the finite star."""
from fractions import Fraction as F
from itertools import product,combinations
from collections import Counter
from pathlib import Path
import json

def partitions(items):
    if not items:
        yield []
        return
    x,*rest=items
    for blocks in partitions(rest):
        yield [(x,)]+blocks
        for i,b in enumerate(blocks):
            yield blocks[:i]+[(x,)+b]+blocks[i+1:]

counts=Counter()
for blocks in partitions(list(range(8))):
    if all(len(b)%2==0 and any(x<3 for x in b) and any(x>=3 for x in b) for b in blocks):
        counts['+'.join(map(str,sorted(map(len,blocks),reverse=True)))]+=1
assert counts=={'8':1,'6+2':15,'4+4':30,'4+2+2':60}

t=F(1,3);u=t*t
law=[]
for s in product((-1,1),repeat=6):
    p=F(1,64)
    for i in range(1,6):p*=1+t*s[0]*s[i]
    law.append((s,p))
assert sum(p for s,p in law)==1
def chi(s,S):
    out=1
    for i in S:out*=s[i]
    return out
triples=list(combinations(range(1,6),3))
def w3(s,T):return chi(s,T)-u*sum(s[i] for i in T)
def w5(s):return chi(s,range(1,6))-u*sum(chi(s,T) for T in triples)+5*u*u*sum(s[1:])
def expectation(f):return sum(p*f(s) for s,p in law)
b=t/(1+4*u)
def y(s):return s[0]-b*sum(s[1:])
L3=-2*t**4;L5=16*t**6
def psi(s,T):return w3(s,T)-L3/(1+4*u)*sum(s[1:])
raw=expectation(lambda s:w3(s,triples[0])*w5(s))
h=raw-5*L3*L5/(1+4*u)
r3=expectation(lambda s:y(s)*w3(s,triples[0]))
t5=expectation(lambda s:y(s)*w5(s))
rho3=sum(expectation(lambda s,T=T:psi(s,triples[0])*psi(s,T)) for T in triples)
assert raw==-6*t**4+12*t**6-38*t**8
assert h==-2*t**4*(1-u)*(4*u*u+9*u+3)/(1+4*u)
assert r3==-2*t**3*(1-u)/(1+4*u)
assert t5==16*t**5*(1-u)/(1+4*u)
assert rho3>0
correction=10*h*r3/rho3
assert correction>0
out={'scope':'Exact finite enumerations only; analytic symbolic derivations remain in the memo.',
     'crossing_even_partition_counts':dict(counts),'star_t':str(t),
     'star_raw_cross':str(raw),'star_h35':str(h),'star_r3':str(r3),
     'star_t5':str(t5),'star_rho3':str(rho3),'star_complete_cubic_correction':str(correction)}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out))
