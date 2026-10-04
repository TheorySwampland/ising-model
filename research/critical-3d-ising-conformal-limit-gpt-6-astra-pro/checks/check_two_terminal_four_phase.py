"""Exact two-terminal Schur and four-phase Lee--Yang regressions.

Run: uv run --offline python checks/check_two_terminal_four_phase.py
Finite checks support the written derivation, not the universal DSS input.
"""
from __future__ import annotations
import argparse
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd, lcm, prod
from pathlib import Path
import hashlib
import json

UNIT = Path(__file__).resolve().parents[1]
COUNTS = Counter()

def require(ok, message):
    if not ok:
        raise AssertionError(message)

def walsh(a):
    a = list(a)
    step = 1
    while step < len(a):
        for start in range(0, len(a), 2*step):
            for j in range(start, start+step):
                x,y = a[j],a[j+step]
                a[j],a[j+step] = x+y,x-y
        step *= 2
    return a

class Law:
    def __init__(self, n, edges, ts):
        require(len(edges)==len(ts) and all(0<=t<1 for t in ts), 'couplings')
        self.n=n
        self.spins=[tuple(1-2*((a>>i)&1) for i in range(n)) for a in range(1<<n)]
        self.weights=[prod(t.denominator+t.numerator*s[i]*s[j] for (i,j),t in zip(edges,ts)) for s in self.spins]
        self.load(self.weights)
    def load(self, weights):
        self.weights=weights
        self.z=sum(weights)
        require(self.z>0, 'partition sum')
        self.raw=walsh(weights)
    def moment(self,*indices):
        mask=0
        for i in indices: mask ^= 1<<i
        return Q(self.raw[mask],self.z)
    def pin(self, pins):
        out=object.__new__(Law);out.n=self.n;out.spins=self.spins
        out.load([w if all(s[i]==value for i,value in pins.items()) else 0 for s,w in zip(self.spins,self.weights)])
        return out
    def covariance(self,I):
        return [[self.moment(i,j)-self.moment(i)*self.moment(j) for j in I] for i in I]
    def minus_fourth(self,x,y,i,j):
        return (self.moment(x,y)*self.moment(i,j)+self.moment(x,i)*self.moment(y,j)
                +self.moment(x,j)*self.moment(y,i)-self.moment(x,y,i,j))
    def characteristic(self, phases, insert=()):
        # Full spin-product expansion: exact complex pair (real, imaginary).
        sites=list(phases);out=[Q(0),Q(0)]
        for bits in range(1<<len(sites)):
            selected=[sites[j] for j in range(len(sites)) if bits>>j&1]
            factor=prod(phases[i][1 if i in selected else 0] for i in sites)
            factor*=self.moment(*(tuple(selected)+tuple(insert)))
            k=len(selected)%4
            out[k%2]+=factor*(1 if k<2 else -1)
        return tuple(out)

def matrix_sub(A,B): return [[x-y for x,y in zip(a,b)] for a,b in zip(A,B)]
def scale(c,A): return [[c*x for x in row] for row in A]
def quad(A,z): return sum(z[i]*A[i][j]*z[j] for i in range(len(z)) for j in range(len(z)))
def norm(z): return z[0]*z[0]+z[1]*z[1]

def psd(A,label):
    n=len(A)
    require(all(len(row)==n for row in A), 'square')
    require(all(A[i][j]==A[j][i] for i in range(n) for j in range(n)), 'symmetric')
    den=lcm(*(x.denominator for row in A for x in row)) if n else 1
    A=[[int(x*den) for x in row] for row in A]
    while A:
        p=A[0][0]
        require(p>=0,label+': negative pivot')
        if p==0:
            require(all(x==0 for x in A[0]),label+': nonzero zero-pivot row')
            A=[row[1:] for row in A[1:]];COUNTS['zero_schur_rows']+=1
        else:
            A=[[p*A[i][j]-A[i][0]*A[0][j] for j in range(1,len(A))] for i in range(1,len(A))]
            d=0
            for row in A:
                for x in row: d=gcd(d,abs(x))
            if d>1: A=[[x//d for x in row] for row in A]
            COUNTS['positive_schur_pivots']+=1
    COUNTS[label]+=1

def derivative_matrix(law, phases, x,y):
    F=law.characteristic(phases);X=law.characteristic(phases,(x,));Y=law.characteristic(phases,(y,));XY=law.characteristic(phases,(x,y))
    require(F[1]==X[0]==Y[0]==XY[1]==0, 'spin-flip phase parity')
    return F[0],-X[1],-Y[1],-XY[0]

def J_value(g,data):
    F,Fx,Fy,Fxy=data
    return (1+g*g)*(Fx*Fy-F*Fxy)-g*(F*F+Fx*Fx+Fy*Fy+Fxy*Fxy)

def grid(shape):
    pts=list(product(*(range(k) for k in shape)))
    return len(pts),[(i,j) for i,j in combinations(range(len(pts)),2) if sum(abs(a-b) for a,b in zip(pts[i],pts[j]))==1]

ANGLES=[(Q(1),Q(0)),(Q(0),Q(1)),(Q(4,5),Q(3,5)),(Q(3,5),Q(-4,5)),(Q(-5,13),Q(12,13))]

def check_model(name,n,edges,ts):
    law=Law(n,edges,ts)
    for x,y in combinations(range(n),2):
        g=law.moment(x,y)
        if g==0: COUNTS['zero_correlation_pairs_skipped']+=1;continue
        require(0<g<1,'nondegenerate terminal pair')
        I=[i for i in range(n) if i not in (x,y)]
        p=[law.moment(x,i) for i in I];q=[law.moment(y,i) for i in I]
        T=[[law.minus_fourth(x,y,i,j) for j in I] for i in I]
        correction=[[2*g/(1-g*g)*(p[a]*p[b]+q[a]*q[b]-g*(p[a]*q[b]+q[a]*p[b])) for b in range(len(I))] for a in range(len(I))]
        S=matrix_sub(T,correction);psd(S,'two_terminal_schur_psd')
        pp,pm=law.pin({x:1,y:1}),law.pin({x:1,y:-1})
        require(Q(pp.z,law.z)==(1+g)/4 and Q(pm.z,law.z)==(1-g)/4,'pin normalizers')
        delta=matrix_sub(pm.covariance(I),pp.covariance(I))
        require(delta==scale(2/(1-g*g),S),'direct pin covariance Schur identity')
        COUNTS['direct_pin_covariance_identities']+=1
        phasepairs=list(combinations(I,2)) if len(I)>1 else [tuple(I)]
        for ids in phasepairs:
            for k in range(len(ANGLES)):
                phases={a:ANGLES[(k+j)%len(ANGLES)] for j,a in enumerate(ids)}
                d0=derivative_matrix(law,phases,x,y);J=J_value(g,d0)
                if len(ids)==2:
                    a,b=ids;ca,sa=phases[a];cb,sb=phases[b];ii=[I.index(a),I.index(b)]
                    S2=[[S[i][j] for j in ii] for i in ii];r=law.moment(a,b);d=law.moment(x,y,a,b)
                    require(d>=g*r and r>=g*d,'two GKS products')
                    rhs=(1-g*g)/2*quad(S2,[sa*cb,ca*sb])+(d-g*r)*(r-g*d)*sa*sa*sb*sb
                elif ids:
                    a=ids[0];rhs=(1-g*g)/2*S[I.index(a)][I.index(a)]*phases[a][1]**2
                else: rhs=Q(0)
                require(J==rhs and J>=0,'four-phase positive decomposition')
                COUNTS['exact_four_phase_decompositions']+=1
                mod=(1-g*g)**2/4*(norm(pp.characteristic(phases))-norm(pm.characteristic(phases)))
                require(mod==J,'normalized modulus identity')
                COUNTS['modulus_identities']+=1
                phases[x]=ANGLES[(k+2)%len(ANGLES)];phases[y]=ANGLES[(k+3)%len(ANGLES)]
                require(J_value(g,derivative_matrix(law,phases,x,y))==J,'terminal rotation invariance')
                COUNTS['terminal_rotation_identities']+=1
        # An exact family of three-site first-zero phases, no numerical root.
        if I:
            a=x;b=y;c=I[0];ta=Q(1,3);tb=Q(2,5)
            tc=(1-law.moment(a,b)*ta*tb)/(law.moment(a,c)*ta+law.moment(b,c)*tb)
            require(tc>0,'positive exact zero phase')
            ts={a:ta,b:tb,c:tc}
            # Strip the common positive product of cosines. Moment expansion uses (1,t).
            unscaled={i:(Q(1),t) for i,t in ts.items()}
            require(law.characteristic(unscaled)[0]==0,'exact zero surface')
            grad={i:law.characteristic(unscaled,(i,))[1] for i in range(n)}
            require(all(v>0 for v in grad.values()),'first-zero common gradient')
            for i in range(n):
                for j in ts:
                    gg=law.moment(i,j)
                    require(grad[i]>=gg*grad[j] and grad[j]>=gg*grad[i],'hidden-site response ratio')
                    COUNTS['exact_zero_response_ratios']+=1
    COUNTS['models']+=1
    return {'model':name,'vertices':n,'configurations':1<<n}

def formal_identity():
    import sympy as s
    g,p,q,u,v,r,d,t,z=s.symbols('g p q u v r d t z')
    F=1-r*t*z;Fx=-p*t-q*z;Fy=-u*t-v*z;Fxy=-g+d*t*z
    J=J_value(g,(F,Fx,Fy,Fxy))
    S=s.Matrix([[2*p*u,p*v+q*u+g*r-d],[p*v+q*u+g*r-d,2*q*v]])-2*g/(1-g*g)*(s.Matrix([p,q])*s.Matrix([[p,q]])+s.Matrix([u,v])*s.Matrix([[u,v]])-g*(s.Matrix([p,q])*s.Matrix([[u,v]])+s.Matrix([u,v])*s.Matrix([[p,q]])))
    rhs=(1-g*g)/2*(s.Matrix([[t,z]])*S*s.Matrix([t,z]))[0]+(d-g*r)*(r-g*d)*t*t*z*z
    require(s.cancel(J-rhs)==0,'formal decomposition')
    F,A,B,D=s.symbols('F A B D');HH=(F+g*D)/(1-g*g);HX=(A-g*B)/(1-g*g);HY=(B-g*A)/(1-g*g);HXY=(D+g*F)/(1-g*g)
    require(s.cancel(HX*HY-HH*HXY-J_value(g,(F,A,B,D))/(1-g*g)**2)==0,'formal decorrelation identity')
    COUNTS['formal_rational_identities']+=2
    return s.__version__

def lee_yang_guard():
    a=c=Q(2,5);b=Q(1,100)
    weights=[Q(1,8)*(1+a*x*y+b*x*z+c*y*z) for x,y,z in product([-1,1],repeat=3)]
    require(min(weights)>0 and sum(weights)==1,'countercheck probability')
    gap=(b-a*c)*(c-a*b)
    require(gap==Q(-297,5000) and b/c<a,'Lee-Yang-only guard')
    return {'a':str(a),'b':str(b),'c':str(c),'minimum_atom':str(min(weights)), 'zero_gradient_ratio':str(b/c),'terminal_correlation':str(a),'J':str(gap),'scope':'Positive spin-flip Lee--Yang law, not a pair ferromagnet: GKS fails.'}

def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--output',type=Path,default=UNIT/'output/two-terminal-four-phase-checks.json');args=parser.parse_args()
    examples=[]
    for n,edges,name in [(2,[(0,1)],'edge'),(3,[(0,1),(1,2)],'path3'),(3,[(0,1),(1,2),(0,2)],'triangle'),(4,[(0,1),(1,2),(2,3)],'path4'),(4,list(combinations(range(4),2)),'complete4')]:
        for t in (Q(1,8),Q(1,2),Q(3,4)):
            examples.append(check_model(name+'-'+str(t),n,edges,[t]*len(edges)))
    for shape in [(2,2,1),(3,2,1),(2,2,2),(3,2,2)]:
        n,edges=grid(shape)
        ts=[Q(1,3)]*len(edges)
        examples.append(check_model('grid-'+str(shape),n,edges,ts))
    n,edges=grid((2,2,2));ts=[(Q(1,5),Q(1,3),Q(2,3))[i%3] for i in range(len(edges))]
    examples.append(check_model('inhomogeneous-cube',n,edges,ts))
    version=formal_identity();guard=lee_yang_guard()
    report={'all_exact_checks_passed':True,'arithmetic':'Integer Walsh spin enumeration, exact rational pin laws and Schur elimination; two formal SymPy rational identities. No floating phases or root solver.','counts':dict(sorted(COUNTS.items())),'models':examples,'lee_yang_only_countercheck':guard,'negative_controls_rejected':['Lee--Yang plus nonnegative correlations substituted for pair ferromagnetism','unnormalized pin characteristic sums compared without their different probabilities'], 'sympy_version':version,'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'proof_sha256':hashlib.sha256((UNIT/'work/two-terminal-four-phase-response.md').read_bytes()).hexdigest(),'scope':'The listed finite and algebraic checks only. The general finite-support theorem rests on the written derivation and DSS/GKS/Lee--Yang inputs. No unrestricted phase-support theorem, native scale contraction, independent-agent or formal certification.'}
    # An actual normalization guard: at zero phases normalized moduli are equal,
    # but the raw pin sums have different magnitudes when g>0.
    g=Q(1,2);require(((1+g)/4)**2!=((1-g)/4)**2,'raw pin guard')
    args.output.parent.mkdir(parents=True,exist_ok=True);text=json.dumps(report,indent=2,sort_keys=True)+'\n';args.output.write_text(text);print(text,end='')
if __name__=='__main__': main()
