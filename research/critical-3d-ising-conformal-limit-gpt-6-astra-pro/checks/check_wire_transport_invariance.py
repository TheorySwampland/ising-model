"""Exact series-wire and strong-tree transport checks.

Run: uv run --offline python checks/check_wire_transport_invariance.py --output <path>
Integer current multiplicities are summed as total-current count classes, not
truncated. Lattice embeddings below are geometry checks, not spin enumeration.
"""
from __future__ import annotations
import argparse
from collections import defaultdict
from fractions import Fraction as F
from itertools import product, combinations, combinations_with_replacement
from pathlib import Path
import hashlib
import importlib.util
import json

PRIOR_HASH = '84d95e70b58aa94c241238f4c5f7f0f8c22e296c1c88b9d970881c0540281702'
ORACLE_HASH = 'b5a6410041d5229b25a50eff1a87e9673f855a732871e58c455963b5e0362bcc'

def need(ok, text):
    if not ok:
        raise AssertionError(text)

def load_prior():
    path = Path(__file__).with_name('check_source_resolved_transport.py')
    need(hashlib.sha256(path.read_bytes()).hexdigest() == PRIOR_HASH, 'prior hash before import')
    spec = importlib.util.spec_from_file_location('wire_flow_prior', path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

def parts(n, edges, mask):
    parent = list(range(n))
    def root(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a
    for e, (u,v,t) in enumerate(edges):
        if mask >> e & 1:
            a,b = root(u),root(v)
            parent[a] = b
    out = defaultdict(int)
    for a in range(n):
        out[root(a)] |= 1 << a
    return tuple(sorted(out.values()))

def spin(n, edges, roots, w):
    z = 0
    pair = defaultdict(int)
    fourth = defaultdict(int)
    source2 = source4 = F(0)
    for signs in product((-1,1), repeat=n):
        weight=1
        for a,b,t in edges:
            weight *= t.denominator+t.numerator*signs[a]*signs[b]
        z += weight
        M = sum(w[i]*signs[i] for i in range(n))
        source2 += weight*M*M
        source4 += weight*M**4
        for a,b in combinations_with_replacement(roots,2):
            pair[a,b] += weight*signs[a]*signs[b]
        for ab in combinations_with_replacement(roots,2):
            for cd in combinations_with_replacement(roots,2):
                fourth[ab,cd] += weight*signs[ab[0]]*signs[ab[1]]*signs[cd[0]]*signs[cd[1]]
    G={ab:F(v,z) for ab,v in pair.items()}
    m4={abcd:F(v,z) for abcd,v in fourth.items()}
    V=source2/z
    delta=(3*V*V-source4/z)/(2*V*V)
    return G,m4,V,delta

def model(n, edges, roots, w, prior):
    """Direct integer sum of the total sourced-plus-vacuum current."""
    edges=tuple((u,v,F(t)) for u,v,t in edges)
    pairlist=list(combinations_with_replacement(roots,2))
    needed={0}|{(1<<a)^(1<<b) for a,b in pairlist}
    pmap={mask:parts(n,edges,mask) for mask in range(1<<len(edges))}
    table=defaultdict(lambda:defaultdict(int))
    for cls in product(range(3),repeat=len(edges)):
        mask=boundary=0
        weight=1
        for e,((u,v,t),c) in enumerate(zip(edges,cls)):
            a,b=t.numerator,t.denominator
            weight *= (b*b-a*a,2*a*a,2*a*b)[c]
            if c:
                mask |= 1<<e
            if c==2:
                boundary ^= (1<<u)^(1<<v)
        if weight and boundary in needed:
            table[boundary][mask] += weight*(1<<len(pmap[mask]))
    z0=sum(table[0].values())
    G,m4,V,delta=spin(n,edges,roots,w)
    laws={}
    for a,b in pairlist:
        boundary=(1<<a)^(1<<b)
        z=sum(table[boundary].values())
        need(F(z,z0)==G[a,b], 'independent spin/current correlation')
        if not z:
            continue
        law=defaultdict(F)
        for mask,q in table[boundary].items():
            s=next(s for s in pmap[mask] if s>>a&1)
            need(s>>b&1,'both retained marks')
            law[s] += F(q,z)
        laws[a,b]=dict(law)
    masses={ab:(1 if ab[0]==ab[1] else 2)*w[ab[0]]*w[ab[1]]*G[ab]/V for ab in laws}
    joint={(ab,s):masses[ab]*q for ab,law in laws.items() for s,q in law.items() if masses[ab]*q}
    mix=defaultdict(F)
    for (_,s),q in joint.items():mix[s]+=q
    need(sum(mix.values())==1,'source normalizer')
    costs={}
    for ab,cd in combinations_with_replacement(laws,2):
        costs[ab,cd]=costs[cd,ab]=prior.minimum_contact(laws[ab],laws[cd])
        a,b=ab;c,d=cd
        gg=lambda u,v:G[tuple(sorted((u,v)))]
        p=(gg(a,b)*gg(c,d)+gg(a,c)*gg(b,d)+gg(a,d)*gg(b,c)-m4[ab,cd])/(2*gg(a,b)*gg(c,d))
        need(0<=costs[ab,cd]<=p<=1, 'source-channel physical comparison')
    C=sum(masses[ab]*masses[cd]*costs[ab,cd] for ab in laws for cd in laws)
    Cs=F(0)
    for a,b,c,d in product(roots,repeat=4):
        terms=[]
        for xy,zw in (((a,b),(c,d)),((a,c),(b,d)),((a,d),(b,c))):
            ab,cd=tuple(sorted(xy)),tuple(sorted(zw))
            terms.append(G[ab]*G[cd]*costs.get((ab,cd),F(0)))
        Cs+=w[a]*w[b]*w[c]*w[d]*max(terms)/V**2
    theta=sum(q*r for s,q in mix.items() for t,r in mix.items() if s&t)
    return dict(n=n,edges=edges,G=G,laws=laws,masses=masses,joint=joint,mix=dict(mix),
                costs=costs,C=C,Csym=Cs,theta=theta,V=V,delta=delta,
                count_classes=3**len(edges))

def tv(a,b):
    return sum(abs(a.get(k,0)-b.get(k,0)) for k in a.keys()|b.keys())/2

def series_fixture(prior,name,n,paths,w):
    core=[];expanded=[];nextv=n;wires=[]
    for u,v,ts in paths:
        ts=tuple(map(F,ts));p=F(1)
        for t in ts:p*=t
        core.append((u,v,p))
        path=[u]
        for _ in ts[:-1]:path.append(nextv);nextv+=1
        path.append(v)
        expanded += [(path[i],path[i+1],t) for i,t in enumerate(ts)]
        wires.append(path)
    a=model(n,core,tuple(range(n)),list(map(F,w)),prior)
    b=model(nextv,expanded,tuple(range(n)),list(map(F,w))+[F(0)]*(nextv-n),prior)
    need(a['G']==b['G'] and a['V']==b['V'] and a['delta']==b['delta'],'exact retained-spin marginal')
    coremask=(1<<n)-1
    checks=0
    for ab,law in b['laws'].items():
        trace=defaultdict(F)
        for s,p in law.items():trace[s&coremask]+=p
        need(dict(trace)==a['laws'][ab],'entire root-component trace')
        # Conditional one-end decorations must be a truncated Bernoulli wire.
        for wi,(u,v,ts) in enumerate(paths):
            path=wires[wi];ts=list(map(F,ts));ell=len(ts)
            qprod=F(1)
            for t in ts:qprod*=t*t
            trunc=defaultdict(F)
            for bits in product((0,1),repeat=ell):
                if all(bits):continue
                mass=F(1)
                for bit,t in zip(bits,ts):mass*=t*t if bit else 1-t*t
                mask=1<<u
                for j,bit in enumerate(bits):
                    if not bit:break
                    mask|=1<<path[j+1]
                trunc[mask]+=mass/(1-qprod)
            wiremask=sum(1<<x for x in path)
            for S,qs in a['laws'][ab].items():
                if S>>u&1 and not(S>>v&1):
                    got=defaultdict(F)
                    for s,p in law.items():
                        if s&coremask==S:got[s&wiremask]+=p/qs
                    need(dict(got)==dict(trunc),'conditional cut-wire decoration')
                    checks+=1
    need(a['costs']==b['costs'],'all fixed-channel optimal costs invariant')
    need(a['C']==b['C'] and a['Csym']==b['Csym'],'both source contractions invariant')
    need(prior.minimum_contact(a['mix'],a['mix'])==prior.minimum_contact(b['mix'],b['mix']),'unlabelled cost invariant')
    need(b['theta']>=a['theta'],'independent contact need not be invariant')
    if name=='three-edge-wire':need(b['theta']>a['theta'],'negative control: independent contact changes')
    return dict(name=name,core_vertices=n,expanded_vertices=nextv,expanded_edges=len(expanded),
                fixed_channels=len(a['costs']),cut_wire_conditionals=checks,
                delta=str(a['delta']),resolved=str(a['C']),symmetric=str(a['Csym']),
                theta_core=str(a['theta']),theta_expanded=str(b['theta']),
                total_current_classes=a['count_classes']+b['count_classes'])

def split_fixture(prior,r,internal=1):
    # Replace vertex 0 of K4 by the two-vertex tree 0--4.
    t=F(3,5);tj=(r*r-1)/(r*r+1);sech=2*r/(r*r+1)
    edges=[(i,j,t) for i,j in combinations(range(4),2)]
    block=[0]+list(range(4,4+internal))
    if internal==1:
        changed=[(4 if u==0 and v in (2,3) else u,v,t) for u,v,t in edges]
    else:
        changed=[(4 if u==0 and v==2 else 5 if u==0 and v==3 else u,v,t) for u,v,t in edges]
    changed += [(u,v,tj) for u,v in zip(block,block[1:])]
    nv=4+internal
    w=list(map(F,[1,2,1,3]))
    a=model(4,edges,(0,1,2,3),w,prior)
    b=model(nv,changed,(0,1,2,3),w+[F(0)]*internal,prior)
    extra=sum(1<<x for x in block[1:])
    inflate=lambda s:s|(extra if s&1 else 0)
    target={(ab,inflate(s)):q for (ab,s),q in a['joint'].items()}
    e=min(F(1),1-tj**(2*internal)+internal*sech)
    d=tv(target,b['joint'])
    need(d<=e,'uniform joint-source block error')
    need(abs(a['delta']-b['delta'])<=e,'physical current block error')
    need(abs(a['C']-b['C'])<=4*e,'resolved block stability')
    need(abs(a['Csym']-b['Csym'])<=12*e,'symmetric block stability')
    for ab,law in a['laws'].items():
        target1={inflate(s):p for s,p in law.items()}
        need(tv(target1,b['laws'][ab])<=e,'uniform fixed-pair block error')
    # Actual retained spin law, independent full spin enumeration.
    def marginal(n,es):
        out=defaultdict(F)
        for signs in product((-1,1),repeat=n):
            val=1
            for i,j,t in es:val*=t.denominator+t.numerator*signs[i]*signs[j]
            out[signs[:4]]+=val
        z=sum(out.values());return {x:p/z for x,p in out.items()}
    spin_tv=tv(marginal(4,edges),marginal(nv,changed))
    need(spin_tv <= internal*(1-tj)/2,'GKS alignment error')
    # Independent single-current OR convolution, without total-current coloring.
    oracle=prior.load_oracle()
    rawedges=tuple((u,v,int(r) if i>=6 else 2,1) for i,(u,v,_) in enumerate(changed))
    table=oracle.current_table(tuple(range(nv)),rawedges)
    replay=0
    for ab,law in b['laws'].items():
        boundary=(1<<ab[0])^(1<<ab[1])
        union=oracle.or_convolve(table[boundary],table[0]);den=sum(union)
        actual=defaultdict(F)
        for mask,value in enumerate(union):
            if value:
                co=next(c for c in oracle.components(tuple(range(nv)),rawedges,mask) if ab[0] in c)
                actual[sum(1<<x for x in co)]+=F(value,den)
        need(dict(actual)==law,'separate single-current replay')
        replay+=1
    # Keep the complete external count-class record, including its parity.
    direct=defaultdict(lambda:defaultdict(int))
    allowed={0}|{(1<<u)^(1<<v) for u,v in combinations(range(4),2)}
    ri=int(r)
    for cc in product(range(3),repeat=len(changed)):
        boundary=0;raw=1
        for i,((u,v,_),c) in enumerate(zip(changed,cc)):
            rr=ri if i>=6 else 2
            raw*=(2*rr,(rr-1)**2,rr*rr-1)[c]
            if c==2:boundary^=(1<<u)^(1<<v)
        if boundary in allowed:direct[boundary][cc[:6]]+=raw
    external_checks=0
    for cc in product(range(3),repeat=6):
        core_boundary=0;ext_boundary=0;raw=1
        for i,c in enumerate(cc):
            u,v,_=edges[i];uu,vv,_=changed[i]
            raw*=(4,1,3)[c]
            if c==2:core_boundary^=(1<<u)^(1<<v);ext_boundary^=(1<<uu)^(1<<vv)
        if core_boundary not in allowed:continue
        parity=length=0
        for u in reversed(block[1:]):
            parity ^= (ext_boundary>>u)&1
            length += parity
        expected=raw*(ri*ri+1)**internal*tj**length
        need(direct[core_boundary][cc]==expected,'external density factor from unique tree parity')
        external_checks+=1
    return dict(exp_J=str(r),internal_edges=internal,joint_TV=str(d),bound=str(e),spin_TV=str(spin_tv),external_class_checks=external_checks,raw_law_replays=replay,
                delta_change=str(abs(a['delta']-b['delta'])),C_change=str(abs(a['C']-b['C'])),
                Csym_change=str(abs(a['Csym']-b['Csym'])),fixed_pairs=len(a['laws']))

def grid_embedding(n, edges, equalize=False):
    adj=defaultdict(list)
    for eid,(u,v) in enumerate(edges):adj[u].append(eid);adj[v].append(eid)
    need(max(map(len,adj.values()),default=0)<=3,'degree-three input')
    root={i:(10*i,0,0) for i in range(n)}
    half={}
    for i in range(n):
        for slot,eid in enumerate(sorted(adj[i])):
            x=10*i
            if slot==0:half[i,eid]=[(x,0,0),(x-1,0,0),(x-2,0,0)]
            elif slot==1:half[i,eid]=[(x,0,0),(x,1,0),(x,2,0)]
            else:half[i,eid]=[(x,0,0),(x+1,0,0),(x+2,0,0)]
    paths=[]
    for eid,(u,v) in enumerate(edges):
        height=10*(eid+1)
        left=list(half[u,eid]);right=list(half[v,eid])
        def extend(path):
            x,y,z=path[-1]
            path += [(x,y,z1) for z1 in range(1,height+1)]
            path += [(x,y1,height) for y1 in range(y+1,5)]
            return path
        left=extend(left);right=extend(right)
        xa=left[-1][0];xb=right[-1][0];step=1 if xb>xa else -1
        middle=[(x,4,height) for x in range(xa+step,xb,step)]
        path=left+middle+list(reversed(right))
        need(len(set(path))==len(path),'simple routed wire')
        need(all(sum(abs(a-b) for a,b in zip(p,q))==1 for p,q in zip(path,path[1:])),'nearest-neighbor steps')
        paths.append(path)
    if equalize:
        L=max(len(p)-1 for p in paths)
        for k,path in enumerate(paths):
            gap=L-(len(path)-1)
            need(gap%2==0,'all wire lengths have even parity')
            if not gap:continue
            j=next(j for j in range(len(path)-1) if path[j][1]==path[j+1][1]==4 and path[j][2]==path[j+1][2] and path[j][0]!=path[j+1][0])
            x,y,z=path[j];xx=path[j+1][0];d=gap//2
            detour=[(x,yy,z) for yy in range(5,5+d)]+[(xx,4+d,z)]+[(xx,yy,z) for yy in range(3+d,3,-1)]
            paths[k]=path[:j+1]+detour+path[j+2:]
            need(len(paths[k])-1==L,'exact length padding')
        need(all(len(p)-1==L for p in paths),'equal wires')
    rootset=set(root.values());interior=set()
    for path in paths:
        need(len(set(path))==len(path),'simple final wire')
        need(all(sum(abs(a-b) for a,b in zip(p,q))==1 for p,q in zip(path,path[1:])),'nearest-neighbor final wire')
        need(not(rootset&set(path[1:-1])),'no branch vertex in wire interior')
        need(not(interior&set(path[1:-1])),'disjoint wire interiors')
        interior.update(path[1:-1])
    return dict(branch_vertices=n,edges=len(edges),equal_lengths=equalize,lattice_vertices=len(interior)+n,
                longest_wire=max((len(p)-1 for p in paths),default=0),
                scope='geometry only; omitted ambient edges are not interactions')

def run():
    prior=load_prior()
    series=[]
    series.append(series_fixture(prior,'three-edge-wire',2,[(0,1,[F(3,5)]*3)],[1,2]))
    series.append(series_fixture(prior,'unequal-triangle',3,[(0,1,[F(3,5),F(5,13)]),(1,2,[F(3,5)]),(2,0,[F(5,13),F(3,5)])],[1,2,3]))
    series.append(series_fixture(prior,'all-square-edges',4,[(0,1,[F(3,5)]*2),(1,2,[F(3,5)]*2),(2,3,[F(3,5)]*2),(3,0,[F(3,5)]*2)],[1,2,1,2]))
    paths=[(u,v,[F(3,5)]*(2 if (u,v) in [(0,1),(2,3)] else 1)) for u,v in combinations(range(4),2)]
    series.append(series_fixture(prior,'two-K4-wires',4,paths,[1,1,1,1]))
    splits=[split_fixture(prior,F(r)) for r in (2,8,64)]+[split_fixture(prior,F(64),2)]
    embeddings=[grid_embedding(4,list(combinations(range(4),2))),grid_embedding(4,list(combinations(range(4),2)),True)]
    for n in (4,6,8):
        pairs=list(combinations(range(n),2));port={};verts=0
        for i in range(n):
            for j in range(n):
                if i!=j:port[i,j]=verts;verts+=1
        es=[]
        for i in range(n):
            pp=[port[i,j] for j in range(n) if j!=i]
            es+=list(zip(pp,pp[1:]))
        es += [(port[i,j],port[j,i]) for i,j in pairs]
        need(len(es)-len(pairs)==n*(n-2),'strong-edge count')
        embeddings.append(grid_embedding(verts,es))
    return dict(unit='Ising 3.3.1',baseline='4aee7e7c22c3f93252381de6cf5e0e8a3b7bca15',
                scope='Exact finite model checks and routing. Infinite-sequence limits are analytic, not enumerated.',
                series=series,strong_tree=splits,embedding=embeddings,
                negative_control=['Independent augmented contact is not subdivision invariant.',
                                  'The local realization changes geometry, source and couplings; it is not the prescribed critical model.'],
                prior_sha256=PRIOR_HASH,
                checker_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args();report=run()
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
    print(json.dumps(report,indent=2,sort_keys=True))
