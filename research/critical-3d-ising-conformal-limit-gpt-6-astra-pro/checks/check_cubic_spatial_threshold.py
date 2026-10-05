"""Exact finite checks for spatially controlled degree-three prediction.

Run from the unit: uv run --offline python checks/check_cubic_spatial_threshold.py
This checks finite identities, not critical exponents or an infinite-volume limit.
"""
from __future__ import annotations
import argparse
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement, product
from math import comb, factorial, prod
from pathlib import Path
import hashlib
import json

UNIT = Path(__file__).resolve().parents[1]
COUNTS = Counter()

def require(ok: bool, message: str) -> None:
    if not ok:
        raise AssertionError(message)

def parity(labels):
    out=0
    for i in labels:
        out ^= 1 << i
    return out

class Law:
    def __init__(self,n,edges,ts):
        require(len(edges)==len(ts),'coupling count')
        require(all(0<=t<1 for t in ts),'finite ferromagnet')
        self.n=n
        self.spins=list(product((-1,1),repeat=n))
        self.weights=[prod(t.denominator+t.numerator*s[i]*s[j]
                           for (i,j),t in zip(edges,ts)) for s in self.spins]
        self.Z=sum(self.weights)
        self.cache={0:Q(1)}
        self.G=[[self.moment(i,j) for j in range(n)] for i in range(n)]
    def moment(self,*labels):
        m=parity(labels)
        if m not in self.cache:
            self.cache[m]=Q(sum(w*prod(s[i] for i in range(self.n) if (m>>i)&1)
                                  for s,w in zip(self.spins,self.weights)),self.Z)
        return self.cache[m]
    def mixed(self,w,labels):
        return sum(w[i]*self.moment(i,*labels) for i in range(self.n))
    def u4(self,i,j,k,l):
        G=self.G
        return self.moment(i,j,k,l)-G[i][j]*G[k][l]-G[i][k]*G[j][l]-G[i][l]*G[j][k]
    def marked_u4(self,w,labels):
        return sum(w[i]*self.u4(i,*labels) for i in range(self.n))

def inv(a):
    n=len(a)
    aug=[[Q(x) for x in row]+[Q(i==j) for j in range(n)] for i,row in enumerate(a)]
    for i in range(n):
        k=next((k for k in range(i,n) if aug[k][i]),None)
        require(k is not None,'singular matrix')
        aug[i],aug[k]=aug[k],aug[i]
        pivot=aug[i][i]; aug[i]=[x/pivot for x in aug[i]]
        for j in range(n):
            if j!=i:
                t=aug[j][i];aug[j]=[x-t*y for x,y in zip(aug[j],aug[i])]
    return [row[n:] for row in aug]

def mv(a,v): return [sum(x*y for x,y in zip(row,v)) for row in a]
def dot(u,v): return sum(x*y for x,y in zip(u,v))

def psd(a):
    a=[[Q(x) for x in row] for row in a]
    while a:
        require(all(a[i][j]==a[j][i] for i in range(len(a)) for j in range(len(a))),'symmetry')
        d=a[0][0]
        require(d>=0,'negative Schur pivot')
        if d==0:
            require(all(x==0 for x in a[0]),'nonzero row at zero pivot')
            a=[r[1:] for r in a[1:]]
            COUNTS['zero_pivots']+=1
        else:
            a=[[a[i][j]-a[i][0]*a[0][j]/d for j in range(1,len(a))]
               for i in range(1,len(a))]
            COUNTS['positive_pivots']+=1

def dual_energy(a,b):
    """Compute b^T a^{-1} b by exact positive Schur elimination."""
    a=[[Q(x) for x in row] for row in a];b=list(b);out=Q(0)
    while a:
        d=a[0][0];require(d>0,'positive Gram pivot')
        out+=b[0]*b[0]/d
        b=[b[i]-a[i][0]*b[0]/d for i in range(1,len(a))]
        a=[[a[i][j]-a[i][0]*a[0][j]/d for j in range(1,len(a))]
           for i in range(1,len(a))]
    return out

def normal_moment(k):
    if k%2:return 0
    return prod(range(1,k,2))

def shifted_moment(k,a):
    return sum(Q(comb(k,j))*a**j*normal_moment(k-j) for j in range(k+1))

def noisy_moment(law,a,labels,w=None):
    cs=Counter(labels)
    factor=prod(shifted_moment(k,a) for k in cs.values())
    odd=[i for i,k in cs.items() if k%2]
    return factor*(law.moment(*odd) if w is None else law.mixed(w,odd))

def direct_noisy_moment(law,a,labels,w):
    cs=Counter(labels)
    result=Q(0)
    for s,weight in zip(law.spins,law.weights):
        m=dot(w,s)
        result+=weight*m*prod(sum(Q(comb(k,j))*(a*s[i])**j*normal_moment(k-j)
                                    for j in range(k+1)) for i,k in cs.items())
    return result/law.Z

def check_model(name,n,edges,ts,full_gram=True):
    law=Law(n,edges,ts)
    for quad in combinations_with_replacement(range(n),4):
        i,j,k,l=quad;d=-law.u4(*quad)
        bounds=[2*law.G[i][j]*law.G[k][l],2*law.G[i][k]*law.G[j][l],2*law.G[i][l]*law.G[j][k]]
        require(0<=d<=min(bounds),'all-pair U4 bound including repetitions')
        COUNTS['all_pair_cumulant_bounds']+=1
    samples=[]
    for a in [Q(1,2),Q(3,2)]:
        s=a*a
        R=[[Q(i==j)+s*law.G[i][j] for j in range(n)] for i in range(n)]
        Ri=inv(R)
        for w in [[Q(1)]*n,[Q((-1)**i*(i+1),n) for i in range(n)]]:
            v=mv(Ri,w);gw=mv(law.G,w);lin=mv(Ri,[a*x for x in gw])
            require(mv(R,v)==w,'resolvent unchanged-source equation')
            triples=list(combinations_with_replacement(range(n),3))
            h=[];cross=[];diag=[]
            for tri in triples:
                cm=[noisy_moment(law,a,(i,*tri)) for i in range(n)]
                val=noisy_moment(law,a,tri,w)-dot(lin,cm)
                require(val==a**3*law.marked_u4(v,tri),'effective-source cubic identity')
                require(noisy_moment(law,a,tri,w)==direct_noisy_moment(law,a,tri,w),'independent Gaussian expansion')
                Fi=mv(law.G,[abs(x) for x in v]);i,j,k=tri
                require(abs(law.marked_u4(v,tri))<=2*min(Fi[i]*law.G[j][k],Fi[j]*law.G[i][k],Fi[k]*law.G[i][j]),'three-leg minimum bound')
                h.append(val);cross.append(cm)
                diag.append(prod(factorial(k) for k in Counter(tri).values()))
                COUNTS['unchanged_source_cubic_identities']+=1
                COUNTS['signed_marked_minimum_bounds']+=1
            tensor_bound=sum(x*x/d for x,d in zip(h,diag))
            ordered=sum(law.marked_u4(v,tri)**2 for tri in product(range(n),repeat=3))
            require(tensor_bound==s**3*ordered/6,'ordered symmetric-tensor factorial')
            COUNTS['ordered_tensor_normalizations']+=1
            if full_gram:
                ric=[mv(Ri,row) for row in cross]
                H=[[noisy_moment(law,a,(*ti,*tj))-dot(cross[i],ric[j])
                    for j,tj in enumerate(triples)] for i,ti in enumerate(triples)]
                psd([[x-(diag[i] if i==j else 0) for j,x in enumerate(row)] for i,row in enumerate(H)])
                gain=dual_energy(H,h)
                require(0<=gain<=tensor_bound,'whole cubic-sector upper bound')
                V=dot(w,gw)
                require(gain<=V,'projection bounded by original target variance')
                samples.append({'signal_amplitude':str(a),'source':list(map(str,w)),
                                'original_variance':str(V),'cubic_gain':str(gain),'tensor_upper':str(tensor_bound)})
                COUNTS['complete_cubic_gram_bounds']+=1
    COUNTS['models']+=1
    return {'name':name,'vertices':n,'examples':samples[:1]}

def main():
    examples=[]
    models=[('single',1,[],[]),('independent-three',3,[],[]),
            ('edge',2,[(0,1)],[Q(1,2)]),
            ('path-three',3,[(0,1),(1,2)],[Q(1,3),Q(1,2)]),
            ('triangle',3,[(0,1),(0,2),(1,2)],[Q(1,4),Q(1,3),Q(2,3)]),
            ('square',4,[(0,1),(1,2),(2,3),(3,0)],[Q(1,3)]*4),
            ('four-star',4,[(0,1),(0,2),(0,3)],[Q(1,2)]*3),
            ('K4',4,list(combinations(range(4),2)),[Q(1,3)]*6)]
    for args in models:examples.append(check_model(*args))
    edges=[(i,j) for i,j in combinations(range(8),2) if (i^j).bit_count()==1]
    examples.append(check_model('cube',8,edges,[Q(1,3)]*12,full_gram=False))
    for a in [Q(1,4),Q(1,2),Q(1),Q(5,4),Q(7,5),Q(3,2),Q(7,4)]:
        m=1
        while m*a<=Q(3,2):m+=1
        p=Q(2*m,2*m-1)
        require(p*(3-a)<3,'Young integrability threshold')
        require(Q(m,1)/p-(m-1)==Q(1,2),'convolution Young exponents')
        theta=2*a/(a+3)
        require(2*a/(a+3)==1+(a-3)/(a+3),'near/far optimal split powers')
        require(theta>0,'positive modulus exponent')
        COUNTS['spatial_exponent_identities']+=1
    for r in range(1,41):
        shell=(2*r+1)**6-(2*r-1)**6
        require(shell==384*r**5+320*r**3+24*r,'six-dimensional shell identity')
        require(shell<=728*r**5,'uniform shell majorant')
        COUNTS['six_dimensional_shell_counts']+=1
    for x in [Q(1,8),Q(1,4),Q(1,2),Q(1),Q(2),Q(4)]:
        for z in [Q(1,8),Q(1),Q(8)]:
            for a in [1,2]:
                b=3
                ratio=(x**a+z*x**b)/(1+z)
                require(ratio <= (x**a if x<=1 else x**b),'two-power selector inequality')
                COUNTS['selector_checks']+=1
    # A precise guard against copying the four-point pairing minimum to order six.
    t=Q(1,4)
    law=Law(2,[(0,1)],[t])
    def partitions(items):
        if not items:
            yield []
        else:
            first,*rest=items
            for tail in partitions(rest):
                yield [[first]]+[b[:] for b in tail]
                for i in range(len(tail)):
                    out=[b[:] for b in tail];out[i]=[first]+out[i];yield out
    labels=[0,0,0,1,1,1]
    k6=sum(Q((-1)**(len(P)-1)*factorial(len(P)-1))*prod(law.moment(*(labels[i] for i in block)) for block in P)
           for P in partitions(list(range(6))))
    require(k6==4*t+12*t**3==Q(19,16),'sixth mixed cumulant guard')
    require(k6>16*t**3,'no unproved all-pair extension at degree five')
    proof=UNIT/'work/cubic-spatial-threshold.md'
    report={'all_exact_checks_passed':True,
            'arithmetic':'Integer spin weights, exact Gaussian moments, rational resolvents and Schur complements. No fitted critical exponent or floating sign test.',
            'counts':dict(sorted(COUNTS.items())), 'models':examples,
            'negative_controls':{
                'noiseless_single_spin_cubic_equals_linear':True,
                'single_spin_full_posterior_is_not_cubic':'tanh(a y) has nonzero fifth Taylor coefficient 2*a^5/15 for a>0',
                'sixth_cumulant':str(k6),'invalid_sixth_pairing_bound':str(16*t**3),
                'marginal_covariance_vs_three_leg_kernel':'a=3/2: pair squared integral has log divergence; triple-diameter squared integral has exponent 2a=3>0'},
            'scope':'Finite polynomial projection and cumulant identities, tensor multiplicities, spatial power algebra and selector algebra. Critical-scale existence uses the cited bubble divergence and the written selection proof. No positive critical response, full-posterior upper bound, independent-agent or formal certification.',
            'proof_sha256':hashlib.sha256(proof.read_bytes()).hexdigest() if proof.exists() else None,
            'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path)
    args=parser.parse_args();text=json.dumps(report,indent=2,ensure_ascii=False)+'\n'
    if args.output:args.output.write_text(text)
    else:print(text,end='')
if __name__=='__main__':main()
