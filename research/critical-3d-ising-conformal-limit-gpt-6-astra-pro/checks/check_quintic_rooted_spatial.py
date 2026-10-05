"""Exact finite checks; run uv run --offline python checks/check_quintic_rooted_spatial.py.
No critical simulation or certification of an infinite limiting field is performed.
"""
from __future__ import annotations
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
from math import factorial, prod
from pathlib import Path
import argparse, hashlib, json, random
from check_cubic_spatial_threshold import Law, inv, mv, dot, noisy_moment, direct_noisy_moment, dual_energy
UNIT=Path(__file__).resolve().parents[1]
COUNTS=Counter()
def require(ok,msg):
    if not ok: raise AssertionError(msg)
@lru_cache(None)
def partitions(n):
    if not n:return ((),)
    out=[]
    for p in partitions(n-1):
        out.append(p+((n-1,),))
        for j in range(len(p)):out.append(p[:j]+(p[j]+(n-1,),)+p[j+1:])
    return tuple(out)
class Model(Law):
    @lru_cache(None)
    def wick(self,labels):
        if not labels:return Q(1)
        return sum(self.G[labels[0]][labels[j]]*self.wick(labels[1:j]+labels[j+1:]) for j in range(1,len(labels)))
    @lru_cache(None)
    def cumulant(self,labels):
        return sum((-1)**(len(p)-1)*factorial(len(p)-1)*prod(self.moment(*(labels[i] for i in block)) for block in p) for p in partitions(len(labels)))
    @lru_cache(None)
    def u6(self,labels):
        require(len(labels)==6,'six occurrences')
        return self.moment(*labels)-sum(self.G[labels[i]][labels[j]]*self.moment(*(labels[k] for k in range(6) if k not in (i,j))) for i,j in combinations(range(6),2))+2*self.wick(labels)
    def marked(self,source,labels):
        return sum(source[i]*(self.u4(i,*labels) if len(labels)==3 else self.u6(tuple(sorted((i,*labels))))) for i in range(self.n))
def exact_psd(matrix):
    a=[[Q(v) for v in row] for row in matrix]
    while a:
        require(all(a[i][j]==a[j][i] for i in range(len(a)) for j in range(len(a))),'Gram symmetry')
        d=a[0][0];require(d>=0,'negative rational pivot')
        if not d:
            require(all(v==0 for v in a[0]),'nonzero row at zero pivot');a=[r[1:] for r in a[1:]];COUNTS['zero_gram_pivots']+=1
        else:
            a=[[a[i][j]-a[i][0]*a[0][j]/d for j in range(1,len(a))] for i in range(1,len(a))];COUNTS['positive_gram_pivots']+=1
def root_checks(law):
    for labels in combinations_with_replacement(range(law.n),6):
        u=law.u6(labels);require(u==law.cumulant(labels) and u>=0,'independent sixth partition/sign')
        d=law.wick(labels)-law.moment(*labels)
        full=sum(law.G[labels[i]][labels[j]]*(-law.u4(*(labels[k] for k in range(6) if k not in (i,j)))) for i,j in combinations(range(6),2))
        require(u==full-d,'moment/defect identity');COUNTS['sixth_partition_identities']+=1
        for r in range(6):
            incident=sum(law.G[labels[r]][labels[j]]*(-law.u4(*(labels[k] for k in range(6) if k not in (r,j)))) for j in range(6) if j!=r)
            rec=sum(law.G[labels[r]][labels[j]]*law.moment(*(labels[k] for k in range(6) if k not in (r,j))) for j in range(6) if j!=r)
            require(law.moment(*labels)<=rec and d>=incident and 0<=u<=full-incident,'root-excluded bound');COUNTS['root_excluded_sixth_bounds']+=1
    for w in [[Q(1)]*law.n,[Q(i+1,law.n) for i in range(law.n)]]:
        v,m4,m6=[sum(weight*dot(w,s)**k for s,weight in zip(law.spins,law.weights))/law.Z for k in (2,4,6)]
        d=3*v*v-m4;k6=m6-15*m4*v+30*v**3
        require(k6>=0 and 3*k6*k6<=100*d**3,'Lee-Yang sixth power');COUNTS['lee_yang_sixth_power_bounds']+=1
def monos(n,k):return list(combinations_with_replacement(range(n),k))
def derivative(law,a,labels,gamma):
    ca,cg=Counter(labels),Counter(gamma)
    if any(cg[i]>ca[i] for i in cg):return Q(0)
    coef=prod(Q(factorial(ca[i]),factorial(ca[i]-cg[i])) for i in cg)
    rest=tuple(i for i in range(law.n) for _ in range(ca[i]-cg[i]))
    return coef*noisy_moment(law,a,rest)
def gram_checks(name,law,a,w):
    n=law.n;s=a*a;R=[[Q(i==j)+s*law.G[i][j] for j in range(n)] for i in range(n)];Ri=inv(R);v=mv(Ri,w);lin=[a*x for x in mv(law.G,v)]
    ms={k:monos(n,k) for k in (1,3,5)};features=ms[1]+ms[3]+ms[5];higher=features[n:]
    marks={k:[law.marked(v,g) for g in ms[k]] for k in (3,5)}
    dv={k:[[derivative(law,a,p,g) for g in ms[k]] for p in features] for k in (1,3,5)}
    den={k:[prod(factorial(c) for c in Counter(g).values()) for g in ms[k]] for k in (1,3,5)}
    gram=[[noisy_moment(law,a,(*p,*q)) for q in features] for p in features]
    lower=[[sum(dv[k][i][l]*dv[k][j][l]/den[k][l] for k in (1,3,5) for l in range(len(ms[k]))) for j in range(len(features))] for i in range(len(features))]
    exact_psd([[gram[i][j]-lower[i][j] for j in range(len(features))] for i in range(len(features))])
    cross=[[noisy_moment(law,a,(*p,i)) for i in range(n)] for p in higher];res=[]
    for m,p in enumerate(higher):
        actual=noisy_moment(law,a,p,w)-dot(lin,cross[m]);pred=sum(a**k*marks[k][l]*dv[k][n+m][l]/den[k][l] for k in (3,5) for l in range(len(ms[k])))
        require(actual==pred,'unchanged-source quintic residual');require(noisy_moment(law,a,p,w)==direct_noisy_moment(law,a,p,w),'independent Gaussian expansion')
        res.append(actual);COUNTS['quintic_residual_identities']+=1
    ric=[mv(Ri,row) for row in cross]
    schur=[[gram[n+i][n+j]-dot(cross[i],ric[j]) for j in range(len(higher))] for i in range(len(higher))]
    gain=dual_energy(schur,res);bound=sum(a**(2*k)*sum(x*x/d for x,d in zip(marks[k],den[k])) for k in (3,5))
    nc=len(ms[3]);cgain=dual_energy([row[:nc] for row in schur[:nc]],res[:nc])
    require(0<=cgain<=gain<=bound and gain<=dot(w,mv(law.G,w)),'complete quintic projection');COUNTS['full_quintic_gram_bounds']+=1
    for k in (3,5):
        ordered=sum(law.marked(v,g)**2 for g in product(range(n),repeat=k))
        require(ordered/factorial(k)==sum(x*x/d for x,d in zip(marks[k],den[k])),'ordered multiset convention');COUNTS['tensor_factorial_normalizations']+=1
    return {'model':name,'amplitude':str(a),'source':list(map(str,w)),'cubic_gain':str(cgain),'quintic_gain':str(gain),'tensor_upper':str(bound)}
def mst_geometry(points):
    n=len(points)
    def dist(i,j):return max(abs(x-y) for x,y in zip(points[i],points[j]))
    edges=sorted((dist(i,j),i,j) for i,j in combinations(range(n),2));parent=list(range(n))
    def root(i):
        while i!=parent[i]:i=parent[i]
        return i
    picked=[]
    for d,i,j in edges:
        a,b=root(i),root(j)
        if a!=b:parent[a]=b;picked.append((d,i,j))
    lengths=[x[0] for x in picked];l2,l3=lengths[1:3];r=edges[0][1];left=[i for i in range(n) if i!=r]
    require(all(dist(i,j)>=l2 for i,j in combinations(left,2)),'root deletes closest edge')
    for pair in combinations(left,2):
        triple=[i for i in range(n) if i not in pair];diam=max(dist(i,j) for i,j in combinations(triple,2));d=dist(*pair)
        require(d>=l2 and diam>=l2 and max(d,diam)>=l3 and d*diam>=l2*l3,'pair/triple rank');COUNTS['mst_pair_triple_bounds']+=1
    for omitted in range(n):
        a,b,c,d=[i for i in range(n) if i!=omitted]
        require(max(dist(a,b)*dist(c,d),dist(a,c)*dist(b,d),dist(a,d)*dist(b,c))>=l2*l3,'four-point matching');COUNTS['mst_four_point_matchings']+=1
    COUNTS['five_point_geometries']+=1
def run():
    models=[('single',1,[],[]),('independent-three',3,[],[]),('edge',2,[(0,1)],[Q(1,2)]),('path-three',3,[(0,1),(1,2)],[Q(1,3),Q(1,2)]),('triangle',3,[(0,1),(0,2),(1,2)],[Q(1,4),Q(1,3),Q(2,3)]),('square',4,[(0,1),(1,2),(2,3),(3,0)],[Q(1,3)]*4),('star-four',4,[(0,1),(0,2),(0,3)],[Q(1,2)]*3),('K4',4,list(combinations(range(4),2)),[Q(1,3)]*6)]
    rows=[]
    for name,n,e,t in models:
        law=Model(n,e,t);root_checks(law)
        if n<=3:
            for a in [Q(1,2),Q(1)]:
                for w in [[Q(1)]*n,[Q((-1)**i*(i+1),n) for i in range(n)]]:rows.append(gram_checks(name,law,a,w))
        COUNTS['finite_models']+=1
    parent=Model(5,[(0,3),(1,3),(2,4),(3,4),(0,4)],[Q(1,3)]*5)
    class Marginal(Model):
        def __init__(self):
            self.n=3;self.spins=list(product((-1,1),repeat=3));self.weights=[sum(w for s,w in zip(parent.spins,parent.weights) if s[:3]==a) for a in self.spins];self.Z=sum(self.weights);self.cache={0:Q(1)};self.G=[[self.moment(i,j) for j in range(3)] for i in range(3)]
    hidden=Marginal();root_checks(hidden);rows.append(gram_checks('hidden-five',hidden,Q(1,2),[Q(1),Q(-1),Q(2)]));COUNTS['finite_models']+=1
    for xs in product(range(4),repeat=5):mst_geometry([(Q(x),Q(0),Q(0)) for x in xs])
    rng=random.Random(38140)
    for _ in range(512):mst_geometry([tuple(Q(rng.randrange(-8,9),4) for _ in range(3)) for _ in range(5)])
    exponents=[]
    for a in [Q(4,5),Q(1),Q(6,5),Q(7,5),Q(10,7),Q(149,100)]:
        beta=3-a;theta=3*(4*a-3)/(2*(2*a+3));p=Q(3,2)/(2*a+3)
        require(Q(3,2)<beta<Q(9,4) and 4*a-3>0,'integrability interval');require(p*(4*a-3)==Q(3,2)+p*(2*a-6)==theta,'balanced powers');require(Q(4,3)*beta<3,'Young exponent');require(9-4*beta==4*a-3,'MST tail power');COUNTS['spatial_exponent_checks']+=1
        exponents.append({'a':str(a),'theta3':str(2*a/(a+3)),'theta5':str(theta)})
    require(2*Q(7,5)/(Q(7,5)+3)==Q(7,11),'chosen cubic power');require(3*(4*Q(7,5)-3)/(2*(2*Q(7,5)+3))==Q(39,58)>Q(7,11),'chosen sixth power')
    edge=Model(2,[(0,1)],[Q(1,4)]);bad=edge.u6((0,0,0,1,1,1));require(bad==Q(19,16)>16*Q(1,4)**3,'sixth min-pair guard');require(9-4*(3-Q(3,4))==0,'endpoint logarithm')
    return {'all_exact_checks_passed':True,'arithmetic':'Integer Gibbs sums, exact partitions, rational Gaussian moments/Gram elimination and rational MST geometry; no floating signs or critical simulation.','counts':dict(sorted(COUNTS.items())),'examples':rows[::4],'spatial_powers':exponents,'negative_controls':{'six_point_min_pairing':str(bad),'endpoint_a':'3/4: the stated MST majorant is marginal, not a proved Ising necessity','full_posterior':'Only the polynomial linear span of degree <=5 is controlled, not all measurable predictors.'},'scope':'Finite tests only. General spatial and critical results depend on the written proof and primary inputs; no independent-agent or formal certification.','proof_sha256':hashlib.sha256((UNIT/'work/quintic-rooted-spatial-control.md').read_bytes()).hexdigest(),'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=UNIT/'output/quintic-rooted-spatial-checks.json');args=parser.parse_args();report=run();args.output.parent.mkdir(parents=True,exist_ok=True);args.output.write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report['counts'],sort_keys=True))
