"""Exact finite-spin and complete-channel checks for a cubic excess witness."""
from __future__ import annotations
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import prod, lcm
from collections import Counter
from pathlib import Path
import json, hashlib, argparse
COUNTS=Counter()

def require(x, msg):
    if not x: raise AssertionError(msg)

def fwht(a):
    a=list(a); step=1
    while step<len(a):
        for i in range(0,len(a),2*step):
            for j in range(i,i+step):
                x,y=a[j],a[j+step]; a[j],a[j+step]=x+y,x-y
        step*=2
    return a

def dot(a,b): return sum(x*y for x,y in zip(a,b))
def mv(a,v): return [dot(row,v) for row in a]
def inverse(a):
    n=len(a); x=[[Q(v) for v in row]+[Q(i==j) for j in range(n)] for i,row in enumerate(a)]
    for j in range(n):
        k=next((i for i in range(j,n) if x[i][j]),None)
        require(k is not None,'invertible covariance');x[j],x[k]=x[k],x[j]
        z=x[j][j];x[j]=[v/z for v in x[j]]
        for i in range(n):
            if i!=j:
                z=x[i][j];x[i]=[v-z*u for v,u in zip(x[i],x[j])]
    return [row[n:] for row in x]

class Law:
    def __init__(self,n,edges):
        self.n=n;self.s=[tuple(1-2*((x>>i)&1) for i in range(n)) for x in range(1<<n)]
        self.weights=[prod(t.denominator+t.numerator*s[i]*s[j] for i,j,t in edges) for s in self.s]
        self.Z=sum(self.weights);self.mnums=fwht(self.weights)
        self.G=[[self.moment(i,j) for j in range(n)] for i in range(n)]
    def moment(self,*idx):
        a=0
        for i in idx:a^=1<<i
        return Q(self.mnums[a],self.Z)
    def mean(self,vals):return Q(dot(self.weights,vals),self.Z)
    def U(self,i,a,b,c):
        G=self.G
        return self.moment(i,a,b,c)-G[i][a]*G[b][c]-G[i][b]*G[a][c]-G[i][c]*G[a][b]

def check(law,w,r,name,erasure=False):
    n=law.n;G=law.G;q=r*r
    nu=dot(w,w);F=mv(G,w);V=dot(w,F)
    M=[dot(w,s) for s in law.s]
    D=3*V*V-law.mean([x**4 for x in M])
    L=dot([x**3 for x in w],F);S=dot([x*x for x in w],[x*x for x in F])
    D3=sum(-w[i]*w[a]*w[b]*w[c]*law.U(i,a,b,c)
           for i in range(n) for a,b,c in permutations(range(n),3))
    require(D3==D-6*S+4*L,'collision identity')
    require(0<=D3<=D,'nonnegative distinct-third-leg defect')
    require(D>=2*V**3/sum(w)**2,'pinned GHS contraction')
    R=[[(1-q)*Q(i==j)+q*G[i][j] for j in range(n)] for i in range(n)]
    u=mv(R,w);A=dot(w,u);VU=dot(u,mv(G,u))
    lincoef=[r*x for x in F]
    require(mv(R,lincoef)==[r*x for x in mv(G,u)],'linear normal equation')
    denom=lcm(*(x.denominator for x in u));ui=[int(x*denom) for x in u]
    numerator_mom=[sum(ui[j]*law.mnums[a^(1<<j)] for j in range(n)) for a in range(1<<n)]
    factors=[r.numerator**a.bit_count()*r.denominator**(n-a.bit_count()) for a in range(1<<n)]
    ds=fwht([x*y for x,y in zip(factors,law.mnums)])
    ns=fwht([x*y for x,y in zip(factors,numerator_mom)])
    total=(2*r.denominator)**n*law.Z
    require(sum(ds)==total and min(ds)>0,'normalized complete channel')
    prob=[Q(x,total) for x in ds]
    post=[Q(a,b*denom) for a,b in zip(ns,ds)]
    linear=[dot(lincoef,y) for y in law.s]
    T=[dot(w,y) for y in law.s];H=[x**3-3*A*x for x in T]
    risk=dot(prob,[(m-l)**2 for m,l in zip(post,linear)])
    numerator=dot(prob,[(m-l)*h for m,l,h in zip(post,linear,H)])
    expected=-r**3*(1-q)*D3
    require(numerator==expected,'native cubic covariance identity')
    varH=dot(prob,[h*h for h in H])
    require(dot(prob,[x*x for x in T])==A,'output covariance')
    require(dot(prob,[x**6 for x in T])<=15*A**3,'leaf Ising sixth Wick upper')
    require(varH<=18*A**3,'cubic score norm')
    require(risk*varH>=numerator*numerator,'full-posterior Cauchy lower')
    lower=q**3*(1-q)**2*D3**2/(18*A**3)
    require(risk>=lower,'finite excess certificate')
    c=[dot(prob,[y[i]*h for y,h in zip(law.s,H)]) for i in range(n)]
    hc=mv(inverse(R),c)
    HP=[h-dot(hc,y) for h,y in zip(H,law.s)]
    varHP=dot(prob,[x*x for x in HP])
    require(varHP==varH-dot(c,hc) and 0<=varHP<=varH,'orthogonalized score')
    if varHP:
        improved=[l+numerator/varHP*h for l,h in zip(linear,HP)]
        require(dot(prob,[(a-b)**2 for a,b in zip(post,improved)])==risk-numerator**2/varHP,'explicit cubic estimator improvement')
        COUNTS['explicit_cubic_estimator_checks']+=1
    else:require(numerator==0,'zero score numerator')
    COUNTS['complete_binary_outputs']+=len(ds)
    COUNTS['source_channel_cases']+=1
    COUNTS['four_label_contractions']+=n*n*(n-1)*(n-2)
    COUNTS['moment_and_projection_identities']+=11
    er=None
    if erasure:
        # Actual mask probabilities and exact pattern conditioning; no fairness substitution.
        info=Q(0)
        for mask in range(1<<n):
            Sidx=[i for i in range(n) if mask>>i&1]
            pm=q**len(Sidx)*(1-q)**(n-len(Sidx))
            for bits in product((-1,1),repeat=len(Sidx)):
                selected=[k for k,s in enumerate(law.s) if all(s[i]==v for i,v in zip(Sidx,bits))]
                mass=sum(law.weights[k] for k in selected)
                ppat=Q(mass,law.Z)
                mean=Q(sum(law.weights[k]*dot(ui,law.s[k]) for k in selected),mass*denom)
                z=[Q(0)]*n
                for i,v in zip(Sidx,bits):z[i]=Q(v)/r
                lin=dot(lincoef,z)
                info+=pm*ppat*(mean-lin)**2
                COUNTS['complete_erasure_outputs']+=1
        require(info>=risk,'erasure nonlinear excess order at matched linear covariance')
        er=str(info)
    result={'model':name,'r':str(r),'w':[str(x) for x in w], 'D':str(D),'D3':str(D3),'V':str(V),'A':str(A),'target_variance':str(VU),
            'risk':str(risk),'score_covariance':str(numerator),'score_variance':str(varH),'orthogonal_score_variance':str(varHP),'certificate':str(lower)}
    if er:result['erasure_risk']=er
    return result

def run():
    models=[]
    for n in [1,2,3,5]:models.append((f'independent-{n}',Law(n,[])))
    for t in [Q(1,4),Q(1,2),Q(3,4)]:
        models += [(f'edge-{t}',Law(2,[(0,1,t)])),(f'path3-{t}',Law(3,[(0,1,t),(1,2,t)])),(f'star4-{t}',Law(4,[(0,j,t) for j in (1,2,3)]))]
    models += [('square',Law(4,[(0,1,Q(1,2)),(1,2,Q(1,3)),(2,3,Q(2,3)),(3,0,Q(1,4))])),
               ('overlapping-triangles',Law(5,[(0,1,Q(1,2)),(1,2,Q(1,3)),(2,0,Q(1,4)),(1,3,Q(2,3)),(2,3,Q(1,3)),(3,4,Q(1,2))])),
               ('disjoint-edges',Law(4,[(0,1,Q(1,2)),(2,3,Q(1,3))]))]
    pts=list(product(range(2),repeat=3));edges=[(i,j,Q(1,3)) for i,j in combinations(range(8),2) if sum(abs(x-y) for x,y in zip(pts[i],pts[j]))==1]
    models.append(('cube8',Law(8,edges)))
    results=[]
    for name,law in models:
        ws=[[Q(1)]*law.n,[Q(i+1,law.n) for i in range(law.n)]]
        for w in ws:
            for r in [Q(1,4),Q(1,2),Q(3,4)]:
                res=check(law,w,r,name,erasure=(law.n<=5 and r==Q(1,2)))
                if name.startswith('independent') or name in ['disjoint-edges']:
                    require(res['D3']=='0' and res['risk']=='0','microscopic nonGaussian negative control')
                if name=='path3-1/2' and w==[Q(1)]*3 and r==Q(1,2):
                    require(Q(res['risk'])*Q(res['orthogonal_score_variance'])==Q(res['score_covariance'])**2,'three-output sharp cubic projection')
                    results.append(res)
                if name=='independent-3' and w==[Q(1)]*3 and r==Q(1,2): results.append(res)
                if name=='cube8' and r==Q(1,2):results.append(res)
        COUNTS['models']+=1
    return {'all_exact_checks_passed':True,'arithmetic':'integer Walsh transforms and rational moments, complete conditional probabilities and exact covariance inversion',
            'counts':dict(COUNTS),'examples':results,
            'negative_controls':['raw D substituted for D3: independent spins have D>0 but exactly zero binary nonlinear excess',
                                 'one/two observed spin blocks have D3=0; no cubic signal is invented'],
            'scope':'Finite algebra and exact full-record risks only. The universal inequalities and actual critical-scale passage use the written proof; no simulation of beta_c, all-history, independent-agent or formal certification.'}
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--output');args=ap.parse_args()
    out=run()
    proof=Path(__file__).resolve().parents[1]/"work/cubic-nonlinear-excess.md"
    out["proof_sha256"]=hashlib.sha256(proof.read_bytes()).hexdigest()
    out["script_sha256"]=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    text=json.dumps(out,indent=2,sort_keys=True)+'\n'
    if args.output:Path(args.output).write_text(text)
    else: print(text,end='')
