"""Exact source-preserving contact transport and bounded dual certificates.

Run: uv run --offline python checks/check_contact_transport_certificate.py --output <path>
Uses hash-pinned induced-spin and independent integer-current oracles. No
floating optimization, current-count cutoff, or critical extrapolation occurs.
"""
from __future__ import annotations
import argparse
from collections import defaultdict, deque
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path
import hashlib
import importlib.util
import json

HASHES = {
    'check_partition_ratio_second_moment.py': '2d0b3f6733d196918a926bd094652228bedd6c334ece5141dd582c653b930560',
    'check_separator_contact_signature.py': 'b5a6410041d5229b25a50eff1a87e9673f855a732871e58c455963b5e0362bcc',
}

def require(value, message):
    if not value:
        raise AssertionError(message)

def load_prior():
    directory = Path(__file__).parent
    for name, wanted in HASHES.items():
        require(hashlib.sha256((directory/name).read_bytes()).hexdigest() == wanted,
                'unchanged prior '+name)
    path = directory/'check_partition_ratio_second_moment.py'
    spec = importlib.util.spec_from_file_location('transport_prior', path)
    mod = importlib.util.module_from_spec(spec)
    require(spec.loader is not None, 'module loader')
    spec.loader.exec_module(mod)
    return mod, mod.load_oracle()

def transport(law, permitted=None):
    """Maximum avoiding subcoupling, its cut, and an independent dual check."""
    law = {s:F(p) for s,p in law.items() if p}
    require(law and all(p>0 for p in law.values()) and sum(law.values()) == 1, 'probability law')
    states = sorted(law); n = len(states)
    if permitted is None:
        permitted = lambda s,t: not s&t
    require(all(permitted(s,t) == permitted(t,s) for s in states for t in states), 'symmetric allowed relation')
    src, snk = 2*n, 2*n+1
    cap = {}; adj = [[] for _ in range(2*n+2)]
    def edge(i,j,c):
        require((i,j) not in cap, 'unique network arc')
        cap[i,j] = F(c); cap[j,i] = F(0)
        adj[i].append(j); adj[j].append(i)
    for i,s in enumerate(states):
        edge(src,i,law[s]); edge(n+i,snk,law[s])
    for i,s in enumerate(states):
        for j,t in enumerate(states):
            if permitted(s,t):
                edge(i,n+j,2)  # greater than the entire unit mass
    initial = dict(cap); value = F(0); augmentations = 0
    while True:
        parent = {src:src}; todo = deque([src])
        while todo and snk not in parent:
            i = todo.popleft()
            for j in adj[i]:
                if j not in parent and cap[i,j] > 0:
                    parent[j] = i; todo.append(j)
        if snk not in parent:
            break
        x = snk; amount = F(2)
        while x != src:
            amount = min(amount, cap[parent[x],x]); x = parent[x]
        x = snk
        while x != src:
            cap[parent[x],x] -= amount; cap[x,parent[x]] += amount; x = parent[x]
        value += amount; augmentations += 1
    reach = set(parent)
    cut = sum(c for (i,j),c in initial.items() if i in reach and j not in reach)
    require(cut == value, 'exact primal flow / dual cut equality')
    flow = {(s,t):initial[i,n+j]-cap[i,n+j]
            for i,s in enumerate(states) for j,t in enumerate(states) if permitted(s,t)}
    require(all(x >= 0 for x in flow.values()), 'nonnegative transported masses')
    require(sum(flow.values()) == value, 'flow mass')
    for s in states:
        require(sum(flow.get((s,t),0) for t in states) <= law[s], 'left marginal budget')
        require(sum(flow.get((t,s),0) for t in states) <= law[s], 'right marginal budget')
    aa = {states[i] for i in range(n) if i in reach}
    neighbors = lambda subset: {t for s in subset for t in states if permitted(s,t)}
    nn = neighbors(aa)
    fam = aa-nn; bad = neighbors(fam)
    require(not fam & bad, 'intersecting family / neighbor disjointness')
    require(all(not permitted(s,t) for s in fam for t in fam), 'family pairwise incompatible')
    mass = lambda subset: sum((law[s] for s in subset), F(0))
    deficiency = 1-value
    require(mass(aa)-mass(nn) == deficiency, 'Hall cut deficit')
    require(mass(fam)-mass(bad) == deficiency, 'intersecting-family dual value')
    h = {s:(1 if s in fam else -1 if s in bad else 0) for s in states}
    require(all(h[s]+h[t] <= 0 for s in states for t in states if permitted(s,t)), 'bounded dual constraint')
    # Symmetrize primal flow, then complete its equal residual marginals.
    sym = {(s,t):F(flow.get((s,t),0)+flow.get((t,s),0),2) for s in states for t in states}
    residual = {s:law[s]-sum(sym[s,t] for t in states) for s in states}
    require(all(x >= 0 for x in residual.values()) and sum(residual.values()) == deficiency, 'equal residual mass')
    require(all(not permitted(s,t) for s in states for t in states if residual[s]*residual[t]), 'optimal leftover must meet')
    coupling = {(s,t):sym[s,t]+(residual[s]*residual[t]/deficiency if deficiency else 0)
                for s in states for t in states}
    require(all(sum(coupling[s,t] for t in states) == law[s] for s in states), 'completed left marginal')
    require(all(sum(coupling[t,s] for t in states) == law[s] for s in states), 'completed right marginal')
    require(sum(p for (s,t),p in coupling.items() if not permitted(s,t)) == deficiency, 'minimum contact certificate')
    return deficiency, h, {'states':n,'augmentations':augmentations,'positive_flow_entries':sum(x>0 for x in flow.values()),
                           'family':sorted(fam),'negative_family':sorted(bad)}

def direct_spin(n,edges,w):
    z=v=m4=F(0); potentials=[F(0)]*n
    for signs in product((-1,1),repeat=n):
        weight=F(1)
        for i,j,u,d in edges:
            weight *= F(u,d) if signs[i]==signs[j] else F(d,u)
        m=sum(w[i]*signs[i] for i in range(n));z+=weight;v+=weight*m*m;m4+=weight*m**4
        for i in range(n):potentials[i]+=weight*m*signs[i]
    return v/z,m4/z,[x/z for x in potentials]

def physical(prior,base,name,n,edges,w):
    z,vv,ww,bb,law=prior.induced_law(n,edges,w)
    V,m4,potential=direct_spin(n,edges,w); full=(1<<n)-1
    require(V==vv[full], 'independent spin variance')
    delta=(3*V**2-m4)/(2*V**2)
    direct,table=prior.oracle_law(base,n,edges,w)
    require(direct==law,'independent untruncated current law')
    nu={}; residual={s:law[s]*(1-vv[full^s]/V) for s in law}
    for s in law:
        for t in law:
            if not s&t:
                nu[s,t]=law[s]*law[t]*ww[full]*ww[full^(s|t)]/(ww[full^s]*ww[full^t])
    require(sum(nu.values())==1-delta,'switched mass vs independent spin fourth moment')
    require(sum(residual.values())==delta,'source deletion residual')
    for s in law:
        require(sum(nu.get((s,t),0) for t in law)+residual[s]==law[s], 'actual dominated marginal')
    if delta:
        completion={(s,t):nu.get((s,t),0)+residual[s]*residual[t]/delta for s in law for t in law}
        require(all(sum(completion[s,t] for t in law)==law[s] for s in law),'switched completion marginal')
        require(sum(x for (s,t),x in completion.items() if s&t)<=delta,'switched completion contact')
    value,h,certificate=transport(law)
    theta=sum(p*q for s,p in law.items() for t,q in law.items() if s&t)
    require(value<=delta<=theta,'lower certificate versus physical/independent contact')
    require(sum(law[s]*h[s] for s in law)==value,'bounded observable expectation')
    pin=sum(w[i]*potential[i]**3 for i in range(n))/V**2
    hidden=max(x**4 for x in potential)/V**2
    # Coarsen to a certified subset, permitting empty observations.
    for mask in (0,1,(1<<min(n,2))-1,full):
        obs=defaultdict(F)
        for s,p in law.items():obs[s&mask]+=p
        relaxed,_,_=transport(obs)
        require(relaxed<=value,'certified-subset coarsening cannot increase the certificate')
    report={'name':name,'vertices':n,'edges':len(edges),'component_states':len(law),
            'variance':str(V),'delta':str(delta),'theta':str(theta),'transport_deficiency':str(value),
            'source_star_bound':str(pin),'largest_hidden_site_bound':str(hidden),
            'primal_dual':certificate,'raw_current_class_states':3**len(edges)}
    if name=='hidden-square-crown':
        core=(1<<4)-1;count=defaultdict(F)
        for s,p in law.items():count[(s&core).bit_count()]+=p
        majority=sum(p for k,p in count.items() if k>=3)-sum(p for k,p in count.items() if k<=1)
        require(majority==value,'five-state bounded majority witness is optimal in this fixture')
        count_value,_,_=transport(count,lambda i,j:i+j<=4)
        require(count_value==value,'certified count-only coupling optimum')
        require(count_value<=sum(F(k,2)*p for k,p in count.items()),'normalized-count mean bound')
        require(value>pin and value>hidden,'collective witness exceeds both stated simple bounds')
        for s in law:
            want=1 if (s&core).bit_count()>=3 else -1 if (s&core).bit_count()<=1 else 0
            require(h[s]==want,'full dual equals core-count witness')
        report['core_count_law']={str(k):str(v) for k,v in sorted(count.items())}
        report['improvement_over_source_star']=str(value-pin)
        report['improvement_over_hidden_site']=str(value-hidden)
    return report

def abstract_checks():
    laws=[]
    for size in range(1,4):
        allsets=list(range(1<<size))
        for states in combinations(allsets,min(5,len(allsets))):
            weights=[1+(i%3) for i in range(len(states))];total=sum(weights)
            laws.append(dict(zip(states,[F(x,total) for x in weights])))
    # Include laws with missing singleton atoms and with empty observations.
    brute=0
    for law in laws:
        d,h,_=transport(law);ss=list(law)
        maximum=F(0)
        for mask in range(1<<len(ss)):
            aa=[ss[i] for i in range(len(ss)) if mask>>i&1]
            nn={t for s in aa for t in ss if not s&t}
            value=sum((law[s] for s in aa),F(0))-sum((law[t] for t in nn),F(0))
            maximum=max(maximum,value);brute+=1
        require(maximum==d,'exhaustive Hall objective versus independent augmenting paths')
    # Sharp factor two for total-variation continuity.
    law={1:F(1,2),2:F(1,2)};changed={1:F(3,5),2:F(2,5)}
    d,_,_=transport(law);e,_,_=transport(changed)
    tv=sum(abs(law[s]-changed[s]) for s in law)/2
    require(e-d==2*tv,'sharp TV continuity constant')
    # A coupled pair must not be mistaken for independent sampling.
    rows=[sum(1<<(i*4+j) for j in range(4)) for i in range(4)]
    cols=[sum(1<<(i*4+j) for i in range(4)) for j in range(4)]
    grid={s:F(1,8) for s in rows+cols}; d,_,_=transport(grid)
    independent=sum(p*q for s,p in grid.items() for t,q in grid.items() if s&t)
    require(d==0 and independent==F(5,8),'connected-set dependence guard')
    # A large intersecting family with exact transport lower bound, not an Ising claim.
    triangle={3:F(1,3),5:F(1,3),6:F(1,3)};d,_,_=transport(triangle)
    require(d==1,'pairwise intersecting family with no common vertex')
    sparse_intersecting=[]
    for m in (5,9,16):
        vertices=list(combinations(range(m),2));number={pair:i for i,pair in enumerate(vertices)}
        family=[sum(1<<number[tuple(sorted((i,j)))] for j in range(m) if j!=i) for i in range(m)]
        edges=set()
        for f in family:
            path=[i for i in range(len(vertices)) if f>>i&1]
            edges.update(tuple(sorted((a,b))) for a,b in zip(path,path[1:]))
        degree=[sum(i in e for e in edges) for i in range(len(vertices))]
        require(max(degree)<=4,'bounded-degree intersecting-family host')
        geom={f:F(1,m) for f in family};gd,_,_=transport(geom)
        require(gd==1 and all((a&b).bit_count()==1 for a,b in combinations(family,2)), 'all geometric states intersect')
        require(all(sum(p for f,p in geom.items() if f>>i&1)==F(2,m) for i in range(len(vertices))), 'small individual visits')
        count={m-1:F(1)};count_d,_,_=transport(count,lambda a,b:a+b<=len(vertices))
        require(count_d==0,'count-only observation loses this full certificate')
        sparse_intersecting.append({'families':m,'vertices':len(vertices),'maximum_degree':max(degree),
                                   'individual_visit':str(F(2,m)),'geometric_deficiency':'1','count_deficiency':'0'})
    return {'sparse_intersecting_connected_law':sparse_intersecting,
            'probability_laws':len(laws),'exhaustive_Hall_subsets':brute,
            'TV_epsilon':str(tv),'TV_certificate_change':str(e),
            'row_column_deficiency':'0','row_column_independent_contact':str(independent),
            'pairwise_intersecting_abstract_deficiency':str(d),
            'scope':'Abstract examples are not asserted to be Ising component laws.'}

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,required=True);args=parser.parse_args()
    prior,base=load_prior()
    fixtures=[
        ('independent',3,(),[1,1,1]),
        ('single-source',2,((0,1,2,1),),[1,0]),
        ('edge',2,((0,1,2,1),),[1,1]),
        ('unequal-square',4,((0,1,2,1),(1,2,3,2),(2,3,4,3),(3,0,2,1)),[1,2,0,1]),
        ('shared-edge-triangles',4,((0,1,2,1),(1,2,3,2),(2,0,2,1),(1,3,4,3),(3,0,2,1)),[1,0,1,2]),
        ('zero-edge',4,((0,1,1,1),(1,2,2,1),(2,3,3,2)),[1,1,0,1]),
        ('hidden-square-crown',8,tuple((i,(i+1)%4,4,1) for i in range(4))+tuple((i,i+4,4,1) for i in range(4)),[0]*4+[1]*4),
    ]
    reports=[physical(prior,base,*fixture) for fixture in fixtures]
    abstract=abstract_checks()
    out={'unit':'Ising 3.3.1','baseline':'49de38a5dab790eb44688f978bf5aa303f2bb6f2',
         'finite_model':reports,'abstract':abstract,'dependency_sha256':HASHES,
         'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
         'scope':'Exact finite source/current laws and primal-dual certificates. No critical positive deficit or continuum limit certified.'}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
    print(json.dumps({'models':len(reports),'component_states':sum(x['component_states'] for x in reports),
                      'abstract_laws':abstract['probability_laws'],'status':'passed'},sort_keys=True))
if __name__=='__main__':
    main()
