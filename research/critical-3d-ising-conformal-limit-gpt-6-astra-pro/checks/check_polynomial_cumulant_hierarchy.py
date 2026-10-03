"""Exact finite checks for the polynomial cumulant hierarchy.

Run from the unit with uv run --offline python checks/check_polynomial_cumulant_hierarchy.py.
No numerical integration or floating-point acceptance is used.
"""
from __future__ import annotations
import argparse
from fractions import Fraction as Q
from functools import lru_cache
import hashlib
import itertools as it
import json
from math import comb, factorial, prod
from pathlib import Path


def indices(n: int, degree: int):
    if n == 1:
        yield (degree,)
    else:
        for a in range(degree + 1):
            for tail in indices(n - 1, degree - a):
                yield (a,) + tail


def subindices(a):
    return it.product(*(range(v + 1) for v in a))


def fact(a):
    return prod(factorial(v) for v in a)


def binom(a, b):
    return prod(comb(x, y) for x, y in zip(a, b))


def minus(a, b):
    return tuple(x-y for x, y in zip(a, b))


def plus(a, b):
    return tuple(x+y for x, y in zip(a, b))


def gaussian(a):
    return prod(0 if v % 2 else factorial(v)//(2**(v//2)*factorial(v//2)) for v in a)


def ising(n, edges, ts, weights):
    states = tuple(it.product((-1, 1), repeat=n))
    masses = {x: prod((1+t*x[i]*x[j] for (i,j),t in zip(edges,ts)), start=Q(1)) for x in states}
    total = sum(masses.values(), Q(0)); p = {x: v/total for x,v in masses.items()}
    h = {x: sum((w*v for w,v in zip(weights,x)), Q(0))**2 for x in states}
    table = {}
    for x,px in p.items():
        for y,py in p.items():
            z = tuple(a*b for a,b in zip(x,y)); q0,h0=table.get(z,(Q(0),Q(0)))
            table[z]=(q0+px*py,h0+px*py*h[x])
    return table


class Moments:
    def __init__(self, table):
        self.table=table; self.n=len(next(iter(table))); self.zero=(0,)*self.n
        self.mean=sum((v for p,v in table.values()),Q(0))
    @lru_cache(None)
    def m(self,a):
        return sum((p*prod(xi**ai for xi,ai in zip(x,a)) for x,(p,h) in self.table.items()),Q(0))
    @lru_cache(None)
    def d(self,a):
        return sum(((h-self.mean*p)*prod(xi**ai for xi,ai in zip(x,a)) for x,(p,h) in self.table.items()),Q(0))
    @lru_cache(None)
    def gamma(self,a):
        if not any(a): return Q(0)
        value=self.d(a)
        for b in subindices(a):
            if not any(b) or b==a: continue
            value-=binom(a,b)*self.gamma(b)*self.m(minus(a,b))
        return value
    @lru_cache(None)
    def out(self,a,amplitude):
        return sum((binom(a,b)*amplitude**sum(b)*self.m(b)*gaussian(minus(a,b)) for b in subindices(a)),Q(0))
    @lru_cache(None)
    def out_d(self,a,amplitude):
        return sum((binom(a,b)*amplitude**sum(b)*self.d(b)*gaussian(minus(a,b)) for b in subindices(a)),Q(0))


def psd(matrix):
    a=[row[:] for row in matrix]; n=len(a)
    assert all(a[i][j]==a[j][i] for i in range(n) for j in range(n))
    for k in range(n):
        if a[k][k]<0:return False
        if a[k][k]==0:
            if any(a[k][j] for j in range(k+1,n)):return False
            continue
        pivot=a[k][k]
        for i in range(k+1,n):
            for j in range(i,n):
                a[j][i]=a[i][j]=a[i][j]-a[i][k]*a[k][j]/pivot
    return True


def solve(a,b):
    rows=[row[:]+[v] for row,v in zip(a,b)]; n=len(rows)
    for k in range(n):
        assert rows[k][k]>0
        pivot=rows[k][k]
        for j in range(k,n+1):rows[k][j]/=pivot
        for i in range(k+1,n):
            fac=rows[i][k]
            for j in range(k,n+1):rows[i][j]-=fac*rows[k][j]
    out=[Q(0)]*n
    for i in reversed(range(n)):out[i]=rows[i][-1]-sum((rows[i][j]*out[j] for j in range(i+1,n)),Q(0))
    return out


def check_features(m, degree, amplitude):
    features=[a for k in range(2,degree+1,2) for a in indices(m.n,k)]
    derivatives=[]
    for b in features:
        derivatives.append([Q(binom(a,b)*fact(b))*m.out(minus(a,b),amplitude) if all(x>=y for x,y in zip(a,b)) else Q(0) for a in features])
    cov=[m.out_d(a,amplitude) for a in features]
    for j,a in enumerate(features):
        rhs=sum((amplitude**sum(b)*m.gamma(b)*derivatives[i][j]/fact(b) for i,b in enumerate(features)),Q(0))
        assert rhs==cov[j]
    gram=[[m.out(plus(a,b),amplitude)-m.out(a,amplitude)*m.out(b,amplitude) for b in features] for a in features]
    lower=[[sum((derivatives[k][i]*derivatives[k][j]/fact(a) for k,a in enumerate(features)),Q(0)) for j in range(len(features))] for i in range(len(features))]
    assert psd([[gram[i][j]-lower[i][j] for j in range(len(features))] for i in range(len(features))])
    exact=sum((a*b for a,b in zip(cov,solve(gram,cov))),Q(0))
    upper=sum((amplitude**(2*sum(a))*m.gamma(a)**2/fact(a) for a in features),Q(0))
    assert Q(0)<=exact<=upper
    return len(features),exact,upper


def convolution(a,b,order):
    out=[Q(0)]*(order+1)
    for i,x in enumerate(a):
        for j,y in enumerate(b[:order-i+1]):out[i+j]+=x*y
    return out


@lru_cache(None)
def hermite(a):
    # Sparse coefficient table for the multivariate probabilists' Hermite polynomial.
    out={}
    for b in subindices(tuple(v//2 for v in a)):
        power=tuple(x-2*y for x,y in zip(a,b))
        out[power]=Q((-1)**sum(b)*fact(a),2**sum(b)*fact(b)*fact(power))
    return out


def polyadd(out,p,scale=Q(1)):
    for a,v in p.items():
        out[a]=out.get(a,Q(0))+scale*v
        if not out[a]:del out[a]


def polymul(p,q):
    out={}
    for a,x in p.items():
        for b,y in q.items():out[plus(a,b)]=out.get(plus(a,b),Q(0))+x*y
    return {a:v for a,v in out.items() if v}


def full_information_series(m,order):
    zero=m.zero; P=[{} for _ in range(order+1)]; N=[{} for _ in range(order+1)]
    for k in range(order+1):
        for a in indices(m.n,k):
            polyadd(P[k],hermite(a),m.m(a)/fact(a))
            polyadd(N[k],hermite(a),m.d(a)/fact(a))
    inverse=[{} for _ in range(order+1)];inverse[0]={zero:Q(1)}
    for k in range(1,order+1):
        for j in range(1,k+1):polyadd(inverse[k],polymul(P[j],inverse[k-j]),Q(-1))
    target2=[{} for _ in range(order+1)]
    for k in range(order+1):
        for j in range(k+1):polyadd(target2[k],polymul(N[j],N[k-j]))
    coeff=[]
    for k in range(order+1):
        result={}
        for j in range(k+1):polyadd(result,polymul(target2[j],inverse[k-j]))
        coeff.append(sum((v*gaussian(a) for a,v in result.items()),Q(0)))
    return coeff


def projected_series(m,degree,order):
    feats=[a for k in range(2,degree+1,2) for a in indices(m.n,k)]; n=len(feats)
    g=[[[Q(0)]*n for _ in range(n)] for _ in range(order+1)]
    for i,a in enumerate(feats):
        for j,b in enumerate(feats):
            for c in subindices(tuple(min(x,y) for x,y in zip(a,b))):
                r=minus(plus(a,b),tuple(2*x for x in c));k=sum(r)
                if k<=order:g[k][i][j]+=binom(a,c)*binom(b,c)*fact(c)*m.m(r)
            k=sum(a)+sum(b)
            if k<=order:g[k][i][j]-=m.m(a)*m.m(b)
    b=[[Q(0)]*n for _ in range(order+1)]
    for i,a in enumerate(feats):b[sum(a)][i]=m.d(a)
    v=[[Q(0)]*n for _ in range(order+1)]
    for k in range(order+1):
        for i,a in enumerate(feats):
            v[k][i]=(b[k][i]-sum((g[j][i][r]*v[k-j][r] for j in range(1,k+1) for r in range(n)),Q(0)))/fact(a)
    return [sum((b[j][i]*v[k-j][i] for j in range(k+1) for i in range(n)),Q(0)) for k in range(order+1)]


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--write-results',type=Path);args=ap.parse_args()
    specs=[(1,[],[],[Q(1)]),(2,[(0,1)],[Q(1,2)],[Q(1),Q(2)]),(3,[(0,1),(1,2)],[Q(1,3),Q(2,3)],[Q(1),Q(0),Q(2)]),(3,[(0,1),(1,2),(0,2)],[Q(1,3)]*3,[Q(1)]*3),(4,[(0,1),(1,2),(2,3),(3,0)],[Q(1,3)]*4,[Q(1),Q(0),Q(2),Q(1)])]
    cases=[Moments(ising(*s)) for s in specs]
    # A non-Ising sign-symmetric law with a signed, even target.
    tab={x:(Q(1,8)*(1+Q(1,3)*x[0]*x[1]),Q(1,8)*(1+Q(1,3)*x[0]*x[1])*(x[0]*x[2]-2*x[1]*x[2])) for x in it.product((-1,1),repeat=3)}
    cases.append(Moments(tab));count=0;features=0;samples=[]
    for m in cases:
        for degree in (2,4):
            for amplitude in (Q(1,5),Q(2,3)):
                nf,ex,up=check_features(m,degree,amplitude);count+=1;features+=nf
                samples.append({'n':m.n,'degree':degree,'amplitude':str(amplitude),'information':str(ex),'upper_bound':str(up)})
    # Degree six is also checked without any asymptotic substitution.
    for m in cases[:2]:
        nf,ex,up=check_features(m,6,Q(1,3));count+=1;features+=nf
    asymptotic=0
    for t in (Q(1,3),Q(1,2)):
        m=Moments(ising(2,[(0,1)],[t],[Q(1),Q(1)]));full=full_information_series(m,12)
        for degree in (2,4):
            projected=projected_series(m,degree,12);leading=2*(degree+2)
            assert all(full[k]==projected[k] for k in range(leading))
            tensor=sum((m.gamma(a)**2/fact(a) for a in indices(2,degree+2)),Q(0))
            assert full[leading]-projected[leading]==tensor;asymptotic+=1
    # One mixed repeated-index direction generates tanh, not a convergent Fock norm.
    tanh=[Q(0)]*40;tanh[1]=Q(1)
    for n in range(1,39):tanh[n+1]=-sum((tanh[k]*tanh[n-k] for k in range(n+1)),Q(0))/(n+1)
    m=Moments(ising(2,[(0,1)],[Q(1,2)],[Q(1),Q(1)]));d=Q(3,4)
    for k in range(1,15):assert m.gamma((2*k-1,1))==d*factorial(2*k-1)*tanh[2*k-1]
    # Two-coordinate BMS resummation. Each uniform-input channel randomly chooses a reliability.
    two_checks=0
    for t in (Q(1,10),Q(1,3),Q(4,5)):
        c=t*t;d=2*t*(1-t*t)
        for theta in ((Q(1,4),Q(3,4)),(Q(0),Q(1)),(Q(1,3),Q(1,3))):
            atoms=[(sign*r,Q(1,4)) for r in theta for sign in (-1,1)]
            q=sum((p*z*z for z,p in atoms),Q(0))
            exact=sum((p*pp*d*d*z*z*zz*zz/(1+c*z*zz) for z,p in atoms for zz,pp in atoms),Q(0))
            paired=sum((p*pp*d*d*z*z*zz*zz/(1-c*c*z*z*zz*zz) for z,p in atoms for zz,pp in atoms),Q(0))
            assert exact==paired and d*d*q*q<=exact<=d*d*q*q/(1-c*c)
            for order in (0,1,3,7):
                partial=d*d*sum((c**(2*k)*sum((p*z**(2*k+2) for z,p in atoms),Q(0))**2 for k in range(order+1)),Q(0))
                assert 0<=exact-partial<=d*d*q*q*c**(2*order+2)/(1-c*c);two_checks+=1
    report={'arithmetic':'Exact rational moments, polynomial identities, PSD elimination and power series; no floating-point acceptance.',
            'models_including_non_Ising':len(cases),'polynomial_projection_checks':count,'basis_cumulant_identities':features,
            'noise_Gram_PSD_certificates':count,'fixed_volume_leading_remainder_certificates':asymptotic,
            'repeated_index_tanh_identities':14,'two_coordinate_resummation_and_tail_checks':two_checks,
            'sample_projections':samples[:8],'all_checks_passed':True,
            'scope':'Finite checks supplement the general proofs. No critical-volume remainder bound or full spectral gap is certified.',
            'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    text=json.dumps(report,indent=2)+'\n';print(text,end='')
    if args.write_results:args.write_results.parent.mkdir(parents=True,exist_ok=True);args.write_results.write_text(text)

if __name__=='__main__':main()
