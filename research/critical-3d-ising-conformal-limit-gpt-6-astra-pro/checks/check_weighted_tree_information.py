"""Exact checks for weighted star information and source-free tree attachments.

Run: uv run --offline python checks/check_weighted_tree_information.py
Add --write-results output/weighted-tree-information-checks.json to save a report.
Finite rational checks supplement, and do not replace, the written proof.
"""
from __future__ import annotations
import argparse
import hashlib
import itertools
import json
import random
from fractions import Fraction as Q
from pathlib import Path

State = tuple[int, ...]
Edge = tuple[int, int, Q]
Table = dict[State, tuple[Q, Q]]


def signs(n: int):
    return itertools.product((-1, 1), repeat=n)


def add(table: Table, key: State, p: Q, h: Q) -> None:
    pp, hh = table.get(key, (Q(0), Q(0)))
    table[key] = pp+p, hh+h


def paths(n: int, edges: tuple[Edge, ...]):
    if n < 1 or len(edges) != n-1:
        raise ValueError('A nonempty tree is required.')
    adj = [[] for _ in range(n)]
    for i, (u,v,t) in enumerate(edges):
        if not (0 <= u < n and 0 <= v < n and u != v and 0 <= t < 1):
            raise ValueError('Invalid finite ferromagnetic tree edge.')
        adj[u].append((v,i)); adj[v].append((u,i))
    result=[]
    for root in range(n):
        found={root:()}; todo=[root]
        for u in todo:
            for v,e in adj[u]:
                if v not in found:
                    found[v]=found[u]+(e,); todo.append(v)
        if len(found)!=n:
            raise ValueError('Disconnected graph.')
        result.append([found[v] for v in range(n)])
    return result


def tree_atoms(n: int, edges: tuple[Edge, ...], w: tuple[Q, ...]):
    paths(n,edges)
    if len(w)!=n or any(x<0 for x in w):
        raise ValueError('Nonnegative source weights are required.')
    atoms=[]
    for sigma in signs(n):
        p=Q(1,2)
        for u,v,t in edges:
            p*=(1+t*sigma[u]*sigma[v])/2
        m=sum((a*b for a,b in zip(w,sigma)),Q(0))
        atoms.append((sigma,p,m))
    assert sum((p for _,p,_ in atoms),Q(0))==1
    return atoms


def direct_tree(n: int, edges: tuple[Edge, ...], w: tuple[Q, ...]) -> Table:
    """Two original spin replicas, without an overlap-polynomial formula."""
    atoms=tree_atoms(n,edges,w); table: Table={}
    for sigma,p,m in atoms:
        for sigma2,p2,_ in atoms:
            add(table,tuple(x*y for x,y in zip(sigma,sigma2)),p*p2,p*p2*m*m)
    return table


def edge_compressed_tree(n: int, edges: tuple[Edge, ...], w: tuple[Q, ...]) -> Table:
    """Independent overlap edges and the complete source-to-source products."""
    pp=paths(n,edges); table: Table={}
    for rho in signs(n):
        p=Q(1,2)
        for u,v,t in edges:
            p*=(1+t*t*rho[u]*rho[v])/2
        h=sum((x*x for x in w),Q(0))
        for x in range(n):
            for y in range(x+1,n):
                g=Q(1)
                for e in pp[x][y]:
                    u,v,t=edges[e]
                    g*=t*(1+rho[u]*rho[v])/(1+t*t)
                h+=2*w[x]*w[y]*g
        table[rho]=(p,p*h)
    return table


def predictions(table: Table,n: int) -> dict[int,Q]:
    mean=sum((h for _,h in table.values()),Q(0)); out={}
    for mask in range(1<<n):
        selected=tuple(i for i in range(n) if mask>>i&1); marginal: Table={}
        for rho,(p,h) in table.items():
            add(marginal,tuple(rho[i] for i in selected),p,h)
        value=sum((h*h/p for p,h in marginal.values() if p),Q(0))-mean*mean
        assert value>=0
        out[mask]=value
    return out


def averaged_information(values: dict[int,Q],q: tuple[Q,...]) -> Q:
    if any(p<0 or p>1 for p in q):
        raise ValueError('Invalid sampling probability.')
    value=Q(0)
    for mask,information in values.items():
        p=Q(1)
        for i,qi in enumerate(q):
            p*=qi if mask>>i&1 else 1-qi
        value+=p*information
    return value


def correlations(n: int,edges: tuple[Edge,...]):
    pp=paths(n,edges); G=[[Q(1) for _ in range(n)] for _ in range(n)]
    for x in range(n):
        for y in range(n):
            for e in pp[x][y]: G[x][y]*=edges[e][2]
    return G


def spectral_bracket(G,q: tuple[Q,...]) -> tuple[Q,Q]:
    """Exact Rayleigh lower bound and similar-matrix row-sum upper bound.

    The tested RHS uses the LOWER bound, so acceptance certifies the claimed
    spectral inequality without rounded eigenvalues or an acceptance tolerance.
    """
    support=[i for i,qi in enumerate(q) if qi]
    if not support: return Q(0),Q(0)
    rayleigh=sum((q[i]*q[j]*G[i][j]**2 for i in support for j in support),Q(0))/sum(q,Q(0))
    lower=max(max(q),rayleigh)
    upper=max(sum((G[i][j]**2*q[j] for j in support),Q(0)) for i in support)
    assert lower<=upper
    return lower,upper


def psd_exact(matrix) -> bool:
    """PSD test using exact Schur complements, including zero pivots."""
    a=[row[:] for row in matrix]
    while a:
        if any(a[i][i]<0 for i in range(len(a))): return False
        pivot=next((i for i in range(len(a)) if a[i][i]>0),None)
        if pivot is None: return all(x==0 for row in a for x in row)
        i=pivot; ids=[j for j in range(len(a)) if j!=i]
        a=[[a[j][k]-a[j][i]*a[i][k]/a[i][i] for k in ids] for j in ids]
    return True


def components(n,edges,core):
    cs=set(core); adj=[[] for _ in range(n)]
    for u,v,_ in edges:
        if u in cs and v in cs: continue
        adj[u].append(v); adj[v].append(u)
    result={}
    for root in core:
        reached={root}; todo=[root]
        for u in todo:
            for v in adj[u]:
                if v not in reached: reached.add(v); todo.append(v)
        assert reached&cs=={root}
        result[root]=sorted(reached)
    assert sorted(v for block in result.values() for v in block)==list(range(n))
    return result


def run_checks() -> dict:
    rng=random.Random(20261003)
    ts=(Q(0),Q(1,100),Q(1,3),Q(1,2),Q(3,4),Q(99,100))
    probs=(Q(0),Q(1,1000),Q(1,10),Q(1,2),Q(9,10),Q(1))
    models=[]
    for leaves in range(5):
        for rep in range(2):
            n=leaves+1; edges=tuple((0,i,rng.choice(ts)) for i in range(1,n))
            w=tuple(Q(rng.randrange(5),3) for _ in range(n))
            models.append((f'star-{leaves}-{rep}',n,edges,w,tuple(range(n))))
    designs=[
        (7,((0,1),(0,2),(0,3),(1,4),(1,5),(5,6)),(0,1,2,3)),
        (7,((0,1),(0,2),(0,3),(1,4),(4,5),(2,6)),(0,1,2,3)),
        (7,((0,1),(0,2),(0,3),(3,4),(4,5),(4,6)),(0,1,2,3)),
        (6,((0,1),(0,2),(0,3),(2,4),(4,5)),(0,1,2,3)),
        (5,((0,1),(1,2),(1,3),(3,4)),(0,)),
        (6,((0,1),(0,2),(2,3),(1,4),(4,5)),(0,1)),
    ]
    for number,(n,pairs,core) in enumerate(designs):
        edges=tuple((u,v,rng.choice(ts)) for u,v in pairs)
        w=tuple(Q(rng.randrange(1,5),3) if i in core else Q(0) for i in range(n))
        models.append((f'attached-{number}',n,edges,w,core))
    checks=messages=compressions=0; maximum=Q(0); sample=None
    for label,n,edges,w,core in models:
        direct=direct_tree(n,edges,w)
        assert direct==edge_compressed_tree(n,edges,w),('conditional table',label)
        vals=predictions(direct,n)
        assert all(vals[1<<i]==0 for i in range(n))
        G=correlations(n,edges); atoms=tree_atoms(n,edges,w)
        for i in range(n):
            for j in range(n):
                assert G[i][j]==sum((p*sigma[i]*sigma[j] for sigma,p,_ in atoms),Q(0))
        F=[sum((G[i][j]*w[j] for j in range(n)),Q(0)) for i in range(n)]
        blocks=components(n,edges,core); owner={d:v for v,block in blocks.items() for d in block}
        for d in range(n): assert F[d]==G[d][owner[d]]*F[owner[d]]
        residual=[[G[i][j]**2-G[i][owner[i]]**2*G[owner[i]][owner[j]]**2*G[j][owner[j]]**2
                   for j in range(n)] for i in range(n)]
        assert psd_exact(residual),('covariance compression',label)
        compressions+=1
        root_values={v:predictions({rho:(p,p*rho[v]) for rho,(p,_) in direct.items()},n) for v in core}
        q_cases=[(Q(0),)*n,(Q(1),)*n,(Q(1,10),)*n]
        q_cases += [tuple(rng.choice(probs) for _ in range(n)) for _ in range(7)]
        for q in q_cases:
            value=averaged_information(vals,q); lo,hi=spectral_bracket(G,q)
            response=sum((q[i]*F[i]**4 for i in range(n)),Q(0))/4
            bound=32*lo*response
            assert value<=bound,(label,q,value,bound)
            checks+=1
            if bound: maximum=max(maximum,value/bound)
            for v,block in blocks.items():
                qblock=tuple(q[d] if d in block else Q(0) for d in range(n))
                actual=averaged_information(root_values[v],qblock)
                A=sum((q[d]*G[d][v]**4 for d in block),Q(0))
                assert actual<=A,('root fraction',label,v,q,actual,A)
                messages+=1
            if label=='attached-0' and q==q_cases[2]:
                sample={'vertices':n,'core':list(core),'edges':[[u,v,str(t)] for u,v,t in edges],
                        'weights':list(map(str,w)),'sampling':list(map(str,q)),
                        'information_interval_1e12':[str(Q(value.numerator*10**12//value.denominator,10**12)),str(Q(value.numerator*10**12//value.denominator+1,10**12))],'lambda_interval':[str(lo),str(hi)],
                        'weighted_response':str(response),'certified_rhs':str(bound)}
    # Reject projection of a source-bearing observed branch to its attachment.
    edges=((0,1,Q(1,2)),(1,2,Q(1,2)))
    guard=predictions(direct_tree(3,edges,(Q(0),Q(1),Q(1))),3)[6]
    assert guard==Q(3,5)
    return {'arithmetic':'fractions.Fraction; exact enumeration and spectral certificates',
            'seed':20261003,'models':len(models),'full_table_identities':len(models),
            'weighted_information_checks':checks,'root_channel_checks':messages,
            'exact_psd_compression_checks':compressions,
            'max_lhs_over_certified_lower_spectral_rhs':str(maximum),
            'branched_attachment_sample':sample,
            'invalid_source_projection_guard':{'actual_information':str(guard),'projected_information':'0'},
            'all_checks_passed':True,
            'scope':'Weighted stars and source-free tree attachments; not arbitrary tree source support.',
            'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}


def main() -> None:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write-results',type=Path)
    args=parser.parse_args(); report=run_checks()
    text=json.dumps(report,indent=2,ensure_ascii=False)+'\n'; print(text,end='')
    if args.write_results:
        args.write_results.parent.mkdir(parents=True,exist_ok=True)
        args.write_results.write_text(text,encoding='utf-8')


if __name__=='__main__': main()
