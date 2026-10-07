"""Exact two-source fourth-cumulant and genuine deleted-field coupling checks.

Run: uv run --offline python checks/check_two_source_deletion_stability.py --output <path>
No current cutoff, floating optimization or critical-size extrapolation.
"""
from __future__ import annotations
import argparse
from collections import defaultdict, deque
from fractions import Fraction as F
from functools import lru_cache
from itertools import product, combinations_with_replacement
from pathlib import Path
import hashlib
import importlib.util
import json
from math import comb

ORACLE_HASH = 'b5a6410041d5229b25a50eff1a87e9673f855a732871e58c455963b5e0362bcc'


def need(ok, message):
    if not ok:
        raise AssertionError(message)


def load_oracle():
    p=Path(__file__).with_name('check_separator_contact_signature.py')
    need(hashlib.sha256(p.read_bytes()).hexdigest()==ORACLE_HASH,'oracle hash before import')
    spec=importlib.util.spec_from_file_location('two_source_current',p)
    need(spec is not None and spec.loader is not None,'import spec')
    module=importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
    return module


class Model:
    def __init__(self,n,edges):
        self.n=n; self.edges=tuple(edges); self.full=(1<<n)-1

    @lru_cache(None)
    def spins(self,remain):
        ids=[x for x in range(self.n) if remain>>x&1]
        raw={}
        for signs in product((-1,1),repeat=len(ids)):
            s=[0]*self.n
            for x,sign in zip(ids,signs): s[x]=sign
            q=F(1)
            for x,y,a,b in self.edges:
                if remain>>x&1 and remain>>y&1:
                    q*= F(a,b) if s[x]==s[y] else F(b,a)
            raw[tuple(s)]=q
        z=sum(raw.values()); return {s:q/z for s,q in raw.items()}

    def moment(self,sources,remain=None):
        if remain is None: remain=self.full
        return sum((p*prod_exact(sum(a*x for a,x in zip(u,s)) for u in sources)
                    for s,p in self.spins(remain).items()),F(0))

    @lru_cache(None)
    def var(self,u): return self.moment((u,u))

    @lru_cache(None)
    def defect(self,a,b,c,d):
        return (self.moment((a,b))*self.moment((c,d))
               +self.moment((a,c))*self.moment((b,d))
               +self.moment((a,d))*self.moment((b,c))-self.moment((a,b,c,d)))

    def scalar_law(self,u,remain=None):
        if remain is None: remain=self.full
        law=defaultdict(F)
        for s,p in self.spins(remain).items(): law[sum(a*x for a,x in zip(u,s))]+=p
        return dict(law)


def prod_exact(values):
    result=F(1)
    for v in values: result*=v
    return result


def qlaw(base,model,u,table,conv):
    z=sum(table[0]); variance=model.var(u); law=defaultdict(F)
    for a,b in product(range(model.n),repeat=2):
        if not u[a]*u[b]: continue
        parity=(1<<a)^(1<<b)
        if parity not in conv:
            conv[parity]=base.or_convolve(table.get(parity,(F(0),)*(1<<len(model.edges))),table[0])
        for support,mass in enumerate(conv[parity]):
            if not mass: continue
            c=next(c for c in base.components(tuple(range(model.n)),model.edges,support) if a in c)
            need(b in c,'ordered repeated marks retained')
            mask=sum(1<<x for x in c)
            law[mask]+=u[a]*u[b]*mass/(variance*z*z)
    need(sum(law.values())==1,'raw current source normalization')
    return dict(law)


def tensor_fixture(base,name,n,edges,sources):
    model=Model(n,edges); sources=tuple(tuple(F(x) for x in s) for s in sources)
    table=base.current_table(tuple(range(n)),model.edges); conv={}
    laws={u:qlaw(base,model,u,table,conv) for u in sources}
    ds={u:model.defect(u,u,u,u) for u in sources}
    delta={u:ds[u]/(2*model.var(u)**2) for u in sources}
    holder=0; mixed=0; strict=0
    for ids in combinations_with_replacement(range(len(sources)),4):
        us=[sources[i] for i in ids]
        d=model.defect(*us)
        need(0<=d and d**4<=prod_exact(ds[u] for u in us),'four-source Holder, exact fourth powers')
        holder+=1
    for u,v in product(sources,repeat=2):
        A=ds[u]; B=model.defect(u,u,u,v); C=model.defect(u,u,v,v)
        D=model.defect(u,v,v,v); E=ds[v]
        need(B*B<=A*C and C*C<=B*D and D*D<=C*E,'three separate PSD slice inequalities')
        need(C*C<=A*E,'two-source geometric mean')
        actual=sum((p*(1-model.moment((v,v),model.full^s)/model.var(v))
                    for s,p in laws[u].items()),F(0))
        reverse=sum((p*(1-model.moment((u,u),model.full^s)/model.var(u))
                    for s,p in laws[v].items()),F(0))
        need(actual==reverse==C/(2*model.var(u)*model.var(v)),'separate currents / actual free deletion / reciprocity')
        need(actual**2<=delta[u]*delta[v],'normalized geometric mean loss')
        if u==v: need(actual==delta[u],'same-source original fourth defect')
        strict+=int(actual**2<delta[u]*delta[v]); mixed+=1
    return {'name':name,'vertices':n,'edges':len(edges),'sources':len(sources),
            'holder_quadruples':holder,'mixed_deletion_pairs':mixed,'strict_pairs':strict,
            'component_records':sum(len(l) for l in laws.values())}


def partition(model,omega):
    parent=list(range(model.n))
    def root(x):
        while parent[x]!=x:
            parent[x]=parent[parent[x]]; x=parent[x]
        return x
    for e,(x,y,_,_) in enumerate(model.edges):
        if omega>>e&1: parent[root(x)]=root(y)
    groups=defaultdict(list)
    for x in range(model.n): groups[root(x)].append(x)
    return tuple(sorted(tuple(g) for g in groups.values()))


def fk_law(model,deleted):
    active=[e for e,(x,y,_,_) in enumerate(model.edges) if not ((deleted>>x&1) or (deleted>>y&1))]
    raw={}
    for bits in product((0,1),repeat=len(active)):
        om=0; weight=F(1)
        for e,bit in zip(active,bits):
            if bit:
                _,_,a,b=model.edges[e]; weight*=F(a*a-b*b,b*b); om|=1<<e
        if weight: raw[om]=weight*2**len(partition(model,om))
    z=sum(raw.values()); return {s:p/z for s,p in raw.items()}


def subset_coupling(lower,upper):
    """Exact max flow, independently checked for marginals and permitted arcs."""
    ls=sorted(lower); us=sorted(upper); ni=len(ls); nj=len(us)
    src=ni+nj; sink=src+1; count=sink+1
    residual=[{} for _ in range(count)]; initial={}
    def arc(a,b,c):
        residual[a][b]=c; residual[b].setdefault(a,F(0)); initial[a,b]=c
    for i,s in enumerate(ls): arc(src,i,lower[s])
    for j,t in enumerate(us): arc(ni+j,sink,upper[t])
    for i,s in enumerate(ls):
        for j,t in enumerate(us):
            if s&t==s: arc(i,ni+j,F(2))
    value=F(0)
    while True:
        prev={src:None}; queue=deque([src])
        while queue and sink not in prev:
            a=queue.popleft()
            for b,c in residual[a].items():
                if c>0 and b not in prev: prev[b]=a; queue.append(b)
        if sink not in prev: break
        b=sink; flow=F(2)
        while prev[b] is not None:
            a=prev[b]; flow=min(flow,residual[a][b]); b=a
        b=sink
        while prev[b] is not None:
            a=prev[b]; residual[a][b]-=flow; residual[b][a]+=flow; b=a
        value+=flow
    need(value==1,'monotone FK coupling exists, exact flow mass one')
    joint={}
    for i,s in enumerate(ls):
        for j,t in enumerate(us):
            if (i,ni+j) in initial:
                mass=initial[i,ni+j]-residual[i][ni+j]
                if mass: joint[s,t]=mass
    need(all(sum(p for (s,t),p in joint.items() if s==x)==q for x,q in lower.items()),'lower FK marginal')
    need(all(sum(p for (s,t),p in joint.items() if t==x)==q for x,q in upper.items()),'upper FK marginal')
    return joint


def sign_selector_joint(n,upper,lower,deleted,v):
    children=[c for c in lower if not any(deleted>>x&1 for x in c)]
    result=defaultdict(F)
    for low_sign in product((-1,1),repeat=len(children)):
        tau=[0]*n
        for child,sign in zip(children,low_sign):
            for x in child: tau[x]=sign
        probabilities=[]
        for cluster in upper:
            mass=sum(v[x] for x in cluster)
            if not mass:
                probabilities.append(F(1,2)); continue
            plus=F(0); retained=F(0)
            for child,sign in zip(children,low_sign):
                if child[0] in cluster:
                    b=sum(v[x] for x in child); retained+=b
                    if sign==1: plus+=b/mass
            plus+=(mass-retained)/(2*mass)
            need(0<=plus<=1,'actual sign-selector probability')
            probabilities.append(plus)
        for top_sign in product((-1,1),repeat=len(upper)):
            p=F(1,2**len(children)); sigma=[0]*n
            for cluster,sign,plus in zip(upper,top_sign,probabilities):
                p*=plus if sign==1 else 1-plus
                for x in cluster: sigma[x]=sign
            if p: result[tuple(sigma),tuple(tau)]+=p
    need(sum(result.values())==1,'conditional selector mass')
    return dict(result)


def coupling_fixture(name,n,edges,v,deletions):
    model=Model(n,edges); v=tuple(F(x) for x in v); upper=fk_law(model,0)
    total_states=0; kernel_entries=0; probes=0; records=[]
    for deleted in deletions:
        lower=fk_law(model,deleted); geometry=subset_coupling(lower,upper)
        joint=defaultdict(F)
        for (lo,hi),p in geometry.items():
            uc=partition(model,hi); lc=partition(model,lo)
            conditional=sign_selector_joint(n,uc,lc,deleted,v)
            matrix=[[sum(q*(s[x]-t[x])*(s[y]-t[y]) for (s,t),q in conditional.items())
                     for y in range(n)] for x in range(n)]
            need(all(c>=0 for row in matrix for c in row),'conditional error kernel nonnegative')
            qhi=sum(sum(v[x] for x in c)**2 for c in uc)
            qlo=sum(sum(v[x] for x in c)**2 for c in lc if not any(deleted>>x&1 for x in c))
            err=sum(q*sum(v[x]*(s[x]-t[x]) for x in range(n))**2 for (s,t),q in conditional.items())
            need(err==qhi-qlo,'exact nested cluster envelope cost')
            kernel_entries+=n*n; total_states+=len(conditional)
            for st,q in conditional.items(): joint[st]+=p*q
        top=defaultdict(F); bot=defaultdict(F)
        for (s,t),p in joint.items(): top[s]+=p; bot[t]+=p
        need(dict(top)==model.spins(model.full),'full upper Ising marginal remains exact')
        need(dict(bot)==model.spins(model.full^deleted),'full true-deleted Ising marginal remains exact')
        cost=sum(p*sum(v[x]*(s[x]-t[x]) for x in range(n))**2 for (s,t),p in joint.items())
        loss=model.var(v)-model.moment((v,v),model.full^deleted)
        need(cost==loss,'actual signed-spin coupling envelope variance difference')
        for signs in product((-1,1),repeat=n):
            # The rule may depend on the actual deleted set, but the envelope does not.
            h=tuple(v[x]*signs[x]*(-1 if deleted>>x&1 else 1) for x in range(n))
            hc=sum(p*sum(h[x]*(s[x]-t[x]) for x in range(n))**2 for (s,t),p in joint.items())
            need(hc<=loss,'all finite signed envelope rules')
            probes+=1
        records.append({'deleted':deleted,'geometry_pairs':len(geometry),'spin_pairs':len(joint),
                        'variance_loss':str(loss),'coupling_cost':str(cost)})
    return {'name':name,'deletion_records':records,'conditional_spin_pairs':total_states,
            'conditional_error_entries':kernel_entries,'signed_probe_checks':probes}


def wasserstein2_line(p,q):
    """Squared monotone one-dimensional transport cost; fractions only."""
    xs=sorted(p); ys=sorted(q); i=j=0; a=p[xs[0]]; b=q[ys[0]]; cost=F(0)
    while i<len(xs) and j<len(ys):
        mass=min(a,b); cost+=mass*(xs[i]-ys[j])**2; a-=mass; b-=mass
        if not a:
            i+=1
            if i<len(xs): a=p[xs[i]]
        if not b:
            j+=1
            if j<len(ys): b=q[ys[j]]
    return cost


def calibration():
    exact=[]
    for n in range(2,13):
        p={2*k-n:F(comb(n,k),2**n) for k in range(n+1)}
        q={2*k-(n-1):F(comb(n-1,k),2**(n-1)) for k in range(n)}
        need(set(p).isdisjoint(q),'opposite parity scalar supports')
        cost=wasserstein2_line(p,q)/n
        need(cost==F(1,n),'sharp common-source W2 squared')
        exact.append({'n':n,'normalized_W2_squared':str(cost),'TV':'1'})
    for k in range(1,9):
        prob=F(1,k+1); delta=F(1,k*(k+1))
        p={-1:F(1,2),1:F(1,2)}; q={-1:(1-prob)/2,0:prob,1:(1-prob)/2}
        need(wasserstein2_line(p,q)==prob,'sharp spike-source cost')
        need(prob*prob/delta==F(k,k+1),'asymptotically sharp square-root exponent')
    edge=Model(2,((0,1,2,1),)); u=((F(1),F(0)),(F(0),F(1)),(F(1),F(1)))
    d=[[edge.defect(a,a,b,b) for b in u] for a in u]
    z=(2,2,-1); negative=sum(z[i]*d[i][j]*z[j] for i in range(3) for j in range(3))
    need(negative==F(-32,25),'full positive-source-pair response is not PSD')
    return {'common_source_sharpness':exact,'source_tensor_negative_quadratic':str(negative),
            'spike_sequence':'k^3+1 independent spins; delta_u=1/[k(k+1)], W2^2=1/(k+1)',
            'naive_color_guard':'Forcing both independent lower child signs to equal the upper sign changes their zero correlation to one.'}


def main():
    parser=argparse.ArgumentParser(); parser.add_argument('--output',type=Path,required=True); args=parser.parse_args()
    base=load_oracle()
    fixtures=[
        ('independent',3,[],[(1,1,1),(2,1,0),(1,0,0),(0,1,1)]),
        ('one-edge',2,[(0,1,2,1)],[(1,1),(1,0),(0,1),(3,1)]),
        ('unequal-path',3,[(0,1,2,1),(1,2,3,2)],[(1,1,1),(1,0,0),(0,0,1),(2,0,1)]),
        ('hidden-square',4,[(0,1,2,1),(1,2,3,2),(2,3,5,3),(3,0,1,1)],[(1,0,2,0),(0,1,0,0),(1,1,1,1),(0,0,1,2)]),
        ('K4',4,[(x,y,2,1) for x in range(4) for y in range(x+1,4)],[(1,1,1,1),(1,0,0,0),(0,2,1,0),(1,0,1,2)]),
        ('five-cycle',5,[(j,(j+1)%5,3,2) for j in range(5)],[(1,1,1,1,1),(1,0,0,0,0),(0,1,0,1,0),(2,0,1,0,1)])]
    physical=[tensor_fixture(base,*case) for case in fixtures]
    couplings=[
        coupling_fixture('edge',2,[(0,1,2,1)],(1,2),range(4)),
        coupling_fixture('path',3,[(0,1,2,1),(1,2,3,2)],(1,0,2),range(8)),
        coupling_fixture('square',4,[(0,1,2,1),(1,2,3,2),(2,3,2,1),(3,0,3,2)],(1,2,0,1),[0,1,3,5,15]),
        coupling_fixture('K4',4,[(x,y,2,1) for x in range(4) for y in range(x+1,4)],(1,1,1,1),[0,1,3,15])]
    report={'unit':'Ising 3.3.1','baseline':'62d02f30e66973ca54c4914bea6a494c4d6db4e5',
            'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'oracle_sha256':ORACLE_HASH,'physical':physical,'FK_coupling':couplings,'calibration':calibration(),
            'totals':{'models':len(physical),'Holder_quadruples':sum(x['holder_quadruples'] for x in physical),
                      'mixed_deletion_pairs':sum(x['mixed_deletion_pairs'] for x in physical),
                      'FK_deletions':sum(len(x['deletion_records']) for x in couplings),
                      'signed_coupling_probes':sum(x['signed_probe_checks'] for x in couplings)},
            'scope':'Exact finite calculations and independently checked marginals; no independent mathematical review or critical simulation.'}
    args.output.parent.mkdir(parents=True,exist_ok=True); args.output.write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
    print(json.dumps(report['totals'],sort_keys=True))


if __name__=='__main__': main()
