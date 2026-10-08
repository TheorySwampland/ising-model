"""Independent exact checks for the finite K2m leaf-source sign certificate.

Run with `uv run python check_theta_clearing.py`.  This module only uses the
standard library.  Its finite-graph evaluator sums original Ising spin
weights and reconstructs all connected double-current activities on every
induced domain.  It does not truncate integer current multiplicities.
"""
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import comb, factorial, prod
from pathlib import Path
import importlib.util
import json

BASE=Path(__file__).resolve().parent

def submasks(h):
    s=h
    while s:
        yield s;s=(s-1)&h

class ExactGraph:
    """Independent general finite graph spin/connected-activity calculation.

    The partition recursion follows the existing 3.3.3 scratch finite
    current evaluator, rewritten here with exact arithmetic only so this
    deliverable has no dependency on an external scratch path.
    """
    def __init__(self,n,edges):
        self.n=n;self.full=(1<<n)-1
        self.xi=[Q(1)]*(1<<n);self.G=[None]*(1<<n);self.connected=[Q(0)]*(1<<n)
        self.G[0]=[[Q(0)]*n for _ in range(n)]
        for h in range(1,1<<n):
            vs=[i for i in range(n) if h>>i&1]
            es=[(i,j,t) for i,j,t in edges if h>>i&1 and h>>j&1]
            partition=Q(0);moments=[[Q(0)]*n for _ in range(n)]
            for spins in product((-1,1),repeat=len(vs)):
                sigma=dict(zip(vs,spins));weight=prod(1+t*sigma[i]*sigma[j] for i,j,t in es)
                partition+=weight
                for i in vs:
                    for j in vs:moments[i][j]+=weight*sigma[i]*sigma[j]
            self.G[h]=[[v/partition for v in row] for row in moments]
            self.xi[h]=(partition/(1<<len(vs)))**2/prod(1-t*t for i,j,t in es)
            root=h&-h
            self.connected[h]=self.xi[h]-sum(self.connected[s]*self.xi[h^s] for s in submasks(h) if s!=h and s&root)
        self.probabilities=[{} for _ in range(1<<n)]
        for h in range(1,1<<n):
            self.probabilities[h]={s:self.connected[s]*self.xi[h^s]/self.xi[h] for s in submasks(h) if self.connected[s]}
    def B(self,f):
        mass=[Q(0)]*(1<<self.n);variance=[Q(0)]*(1<<self.n);psi=[Q(0)]*(1<<self.n)
        for h in range(1,1<<self.n):
            mass[h]=sum(f[i] for i in range(self.n) if h>>i&1)
            variance[h]=sum(f[i]*f[j]*self.G[h][i][j] for i in range(self.n) for j in range(self.n))
            psi[h]=sum(p*mass[s]*(variance[h]-variance[h^s])**2 for s,p in self.probabilities[h].items())
        h=self.full
        return mass[h]*psi[h]-sum(p*mass[s]*psi[h^s] for s,p in self.probabilities[h].items())

class UniformActivity:
    """Original connected-activity subset sums, specialized to unit leaf sources."""
    def __init__(self,t):self.q=t*t;self.c=(1+self.q)/(1-self.q)
    @lru_cache(None)
    def xi(self,h,n):
        if h==0:return Q(1)
        if h==1:return (1-self.q)**(-n)
        return (1+self.c**n)**2/4
    @lru_cache(None)
    def connected(self,h,n):
        if h==0:return Q(n==1)
        if h==1:return (self.q/(1-self.q))**n
        if n==0:return Q(0)
        return ((self.c*self.c-1)**n-2*(self.c-1)**n)/4
    @lru_cache(None)
    def variance(self,h,a,b):
        g=Q(0) if h==0 else (self.q if h==1 else 4*self.q/(1+self.q)**2*self.c**(a+b)/(1+self.c**(a+b)))
        return a+a*(a-1)*g
    @lru_cache(None)
    def components(self,h,a,b):
        rows=[]
        if a:rows.append((0,1,0,a*self.xi(h,a+b-1)/self.xi(h,a+b)))
        for hc in range(1,h+1):
            for ac in range(1,a+1):
                for bc in range(b+1):
                    p=comb(h,hc)*comb(a,ac)*comb(b,bc)*self.connected(hc,ac+bc)*self.xi(h-hc,a+b-ac-bc)/self.xi(h,a+b)
                    if p:rows.append((hc,ac,bc,p))
        return tuple(rows)
    @lru_cache(None)
    def psi(self,h,a,b):
        v=self.variance(h,a,b)
        return sum(p*ac*(v-self.variance(h-hc,a-ac,b-bc))**2 for hc,ac,bc,p in self.components(h,a,b))
    def B(self,a,b):
        return a*self.psi(2,a,b)-sum(p*ac*self.psi(2-hc,a-ac,b-bc) for hc,ac,bc,p in self.components(2,a,b))

def partitions(n,bound=None):
    if not n:yield ();return
    for k in range(min(n,bound or n),1-1,-1):
        for tail in partitions(n-k,k):yield (k,)+tail

def evaluate(row,c,x):
    out=sum((Q(v)*c**i*x**j for i,j,v in row['numerator']),Q(0))
    for f,k in zip((c,c+1,1+x,c+x),row['denominator_powers']):out/=f**k
    return out

def main():
    spec=importlib.util.spec_from_file_location('theta_symbolic',BASE/'theta_symbolic_certificate.py')
    symbolic=importlib.util.module_from_spec(spec);spec.loader.exec_module(symbolic)
    artifact=json.loads((BASE/'theta-all-partition-certificates.json').read_text());rows=artifact['coefficients']
    assert {tuple(r['partition']) for r in rows}==set(partitions(6))
    for row in rows:
        alpha=tuple(row['partition']);computed=symbolic.B_coefficient(alpha)
        assert row['numerator']==symbolic.serialize(computed.n)
        assert row['denominator_powers']==list(computed.d)
        assert row['shifted_numerator']==symbolic.serialize(computed.shifted())
        assert not row['shifted_negative'] and all(v>=0 for v in computed.shifted().values())
        assert row['positive_factorization']==symbolic.positive_factorization(computed)
    exact=[]
    for t,m in ((Q(1,4),6),(Q(1,2),6),(Q(3,4),6),(Q(1,2),7)):
        graph=ExactGraph(m+2,[(h,j,t) for h in (0,1) for j in range(2,m+2)])
        cache={};c=(1+t*t)/(1-t*t);x=c**m
        for row in rows:
            alpha=tuple(row['partition']);coefficient=Q(0)
            for k in product(*(range(i+1) for i in alpha)):
                f=tuple(sorted(k+(0,)*(m-len(k)),reverse=True))
                if f not in cache:cache[f]=graph.B([Q(0),Q(0)]+list(f))
                coefficient+=(-1)**(6-sum(k))*prod(comb(i,j) for i,j in zip(alpha,k))*cache[f]
            coefficient/=prod(factorial(i) for i in alpha)
            assert coefficient==evaluate(row,c,x),(t,m,alpha)
            exact.append(dict(tangent=str(t),leaves=m,partition=alpha,coefficient=str(coefficient)))
        print(json.dumps(dict(verified_original_graph=dict(tangent=str(t),leaves=m),profiles=len(cache),partitions=len(rows))),flush=True)
    high=[]
    bypart={tuple(r['partition']):r for r in rows}
    for t in (Q(1,10),Q(1,4),Q(1,2),Q(3,4),Q(9,10)):
        model=UniformActivity(t);c=model.c
        for m in (6,7,8,12,20):
            values=[model.B(k,m-k) for k in range(7)]
            c6=sum((-1)**(6-k)*comb(6,k)*values[k] for k in range(7))
            c5=sum((-1)**(5-k)*comb(5,k)*values[k] for k in range(6))/5
            assert c6==evaluate(bypart[(1,)*6],c,c**m)
            assert c5==evaluate(bypart[(2,1,1,1,1)],c,c**m)
            high.append(dict(tangent=str(t),leaves=m,five=str(c5),six=str(c6)))
    result=dict(status='PASS',scope='Finite uniform K2m only; hubs have zero source/query weight.',symbolic_partition_certificates=len(rows),independent_original_graph_coefficient_checks=exact,high_support_activity_checks=high)
    (BASE/'theta-clearing-check-output.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(dict(status='PASS',symbolic_partitions=len(rows),original_graph_coefficient_checks=len(exact),high_support_coefficient_checks=2*len(high))),flush=True)
if __name__=='__main__':main()
