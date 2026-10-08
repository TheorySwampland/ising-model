"""Independent symbolic audit; no imports from the author's checker."""
from collections import defaultdict
from fractions import Fraction
from itertools import product
import json

names = ['x1','x2','x3','g12','g13','g23','s1','s2','s3','A','D12','D13','D23','d']
n = len(names)
zero = (0,)*n
class P:
    def __init__(self, value=0):
        self.c = dict(value) if isinstance(value, dict) else ({zero:Fraction(value)} if value else {})
    def __add__(self, other):
        other = other if isinstance(other,P) else P(other)
        z=defaultdict(Fraction, self.c)
        for m,c in other.c.items(): z[m]+=c
        return P({m:c for m,c in z.items() if c})
    __radd__=__add__
    def __neg__(self): return P({m:-c for m,c in self.c.items()})
    def __sub__(self, other): return self+-P(other) if not isinstance(other,P) else self+-other
    def __rsub__(self, other): return P(other)+-self
    def __mul__(self, other):
        other=other if isinstance(other,P) else P(other)
        z=defaultdict(Fraction)
        for a,c in self.c.items():
            for b,d in other.c.items(): z[tuple(i+j for i,j in zip(a,b))]+=c*d
        return P({m:c for m,c in z.items() if c})
    __rmul__=__mul__
    def __pow__(self,k):
        z=P(1)
        for _ in range(k): z=z*self
        return z
    def __eq__(self, other): return self.c==(other.c if isinstance(other,P) else P(other).c)

def var(name):
    k=names.index(name); m=list(zero); m[k]=1; return P({tuple(m):Fraction(1)})
x=[var(f'x{i+1}') for i in range(3)]
s=[var(f's{i+1}') for i in range(3)]
pairs=[(0,1),(0,2),(1,2)]
g={ij:var('g'+str(ij[0]+1)+str(ij[1]+1)) for ij in pairs}
D={ij:var('D'+str(ij[0]+1)+str(ij[1]+1)) for ij in pairs}
A=var('A'); d=var('d')

def spin_multiply(U,V):
    out=defaultdict(P)
    for mask,a in U.items():
        for mask2,b in V.items(): out[mask^mask2]=out[mask^mask2]+a*b
    return {m:p for m,p in out.items() if p.c}
H={1<<i:x[i] for i in range(3)}
hpowers=[{0:P(1)}]
for degree in range(1,5): hpowers.append(spin_multiply(hpowers[-1], H))
def moment(Hpoly, zpower):
    answer=P()
    for mask,coefficient in Hpoly.items():
        indices=[i for i in range(3) if mask>>i&1]
        if zpower==0:
            ev=1 if not indices else g[tuple(indices)]
        elif zpower==1:
            ev=s[indices[0]] if len(indices)==1 else sum(g[ij]*s[next(k for k in range(3) if k not in ij)] for ij in pairs)-d
        else:
            if not indices: ev=A
            else:
                i,j=indices; ev=g[i,j]*A+2*s[i]*s[j]-D[i,j]
        answer+=coefficient*ev
    return answer
V=moment(hpowers[2],0); c=moment(hpowers[1],1)
lhs=moment(hpowers[4],2)-6*V*moment(hpowers[2],2)-8*c*moment(hpowers[3],1)-A*moment(hpowers[4],0)+6*A*V**2+24*c**2*V
T=sum(g[ij]*x[ij[0]]*x[ij[1]] for ij in pairs)
rhs=sum(8*x[i]*x[j]*(x[i]**2+x[j]**2+3*T)*D[i,j] for i,j in pairs)
rhs+=48*x[0]*x[1]*x[2]*c*d+16*sum(x[i]**4*s[i]**2 for i in range(3))
rhs+=48*sum(g[i,j]*x[i]*x[j]*(x[i]**2*s[i]**2+x[j]**2*s[j]**2+x[i]*x[j]*s[i]*s[j]) for i,j in pairs)
assert lhs==rhs, 'three-site sixth identity'

# Multiply the claimed loss bound by its nonnegative denominator, then show
# the residue is an explicit sum of positive terms and one square.
completion_checks=0
for i,j in pairs:
    k=next(k for k in range(3) if k not in (i,j))
    gik=g[tuple(sorted((i,k)))]; gjk=g[tuple(sorted((j,k)))]
    u=gik*x[i]+gjk*x[j]
    Aij=x[i]**2+x[j]**2+3*T
    loss_residue=12*x[k]**3*u*Aij-144*x[i]*x[j]*x[k]**4*gik*gjk
    explicit=12*x[k]**3*(u*(x[i]**2+x[j]**2+3*g[i,j]*x[i]*x[j])+3*x[k]*(gik*x[i]-gjk*x[j])**2)
    assert loss_residue==explicit, (i,j)
    completion_checks+=1

# Independent cumulant partitions on 6 formal labels: two spins A,B with
# symmetric marginal and pair correlation rho. Formal polynomial in rho.
def parts(items):
    if not items: yield []; return
    first,*rest=items
    for partition in parts(rest):
        yield [(first,)]+partition
        for k in range(len(partition)):
            yield partition[:k]+[(first,)+partition[k]]+partition[k+1:]
def moment_two(labels):
    a=labels.count('a')%2; b=labels.count('b')%2
    if a!=b: return []
    return [1] if a==0 else [0,1]
def addpoly(a,b):
    out=[Fraction(0)]*max(len(a),len(b))
    for i,v in enumerate(a): out[i]+=v
    for i,v in enumerate(b): out[i]+=v
    while out and not out[-1]: out.pop()
    return out
def mulpoly(a,b):
    if not a or not b: return []
    out=[Fraction(0)]*(len(a)+len(b)-1)
    for i,x0 in enumerate(a):
        for j,y0 in enumerate(b): out[i+j]+=x0*y0
    return out
from math import factorial
def cumulant(labels):
    ans=[]
    for part in parts(list(range(len(labels)))):
        q=[Fraction(((-1)**(len(part)-1))*factorial(len(part)-1))]
        for block in part: q=mulpoly(q,moment_two([labels[i] for i in block]))
        ans=addpoly(ans,q)
    return ans
ka=cumulant(list('aaaabb'))
kb=cumulant(list('aabbbb'))
kc=cumulant(list('aaabbb'))
polarized=addpoly(addpoly(ka,kb),[-2*c for c in kc])
assert ka==[0,0,16]
assert kb==[0,0,16]
assert kc==[0,4,0,12]
assert polarized==[0,-8,32,-24]
record={
  'status':'PASS',
  'method':'Independent stdlib polynomial ring and spin-parity expansion; no author-checker imports',
  'three_site_identity':True,
  'identity_monomials':len(lhs.c),
  'completion_residue_sum_of_squares_checks':completion_checks,
  'sixth_partitions_enumerated':sum(1 for _ in parts(list(range(6)))),
  'kappa_aaaa_bb':[int(z) for z in ka],
  'kappa_aaa_bbb':[int(z) for z in kc],
  'signed_polarized_sixth_coefficients':[int(z) for z in polarized],
  'signed_polarized_sixth_factored':'8 rho (1-rho) (3rho-1)',
}
print(json.dumps(record,indent=2))
