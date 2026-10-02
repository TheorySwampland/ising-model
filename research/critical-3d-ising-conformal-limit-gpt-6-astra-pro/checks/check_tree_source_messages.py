"""Check exact five-response tree recursion against original spin replicas.

Run: uv run --offline python checks/check_tree_source_messages.py
This checks identities for arbitrary tree source support, not a uniform
information inequality. The helper is used only by the direct enumeration.
"""
from __future__ import annotations
import argparse
from dataclasses import dataclass
from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path
import random
from check_weighted_tree_information import tree_atoms, signs


@dataclass(frozen=True)
class Message:
    p: Q
    m: Q
    h: Q
    k: Q
    a: Q
    b: Q

    def masses(self) -> tuple[Q,...]:
        return (self.p,)+(tuple(self.p*x for x in (self.m,self.h,self.k,self.a,self.b)))


def glue(L: Message,R: Message,t: Q) -> Message:
    """Root stays on the left; both probes are included in the new probe."""
    if not 0 <= t < 1: raise ValueError('Finite ferromagnetic bridge required.')
    z=1+t*t*L.m*R.m
    assert z>0
    return Message(L.p*R.p*z,
        (L.m+t*t*R.m)/z,
        (L.h+R.h+t*t*(L.k*R.m+L.m*R.k)+2*t*(L.a*R.a+L.b*R.b))/z,
        (L.k+L.m*R.h+t*t*(L.h*R.m+R.k)+2*t*(L.b*R.a+L.a*R.b))/z,
        (L.a+t*t*L.b*R.m+t*R.a+t*L.m*R.b)/z,
        (L.b+t*t*L.a*R.m+t*R.b+t*L.m*R.a)/z)


def tree_message(n,edges,w,observed,root=0) -> Message:
    """Linear number of arithmetic operations for ONE fixed reveal outcome.

    observed[v]=0 means unobserved; +/-1 is its revealed overlap. This
    function does not claim linear complexity for averaging all outcomes.
    """
    if n<1 or len(edges)!=n-1 or len(w)!=n or len(observed)!=n:
        raise ValueError('Invalid tree data.')
    if any(x not in (-1,0,1) for x in observed): raise ValueError('Invalid observation.')
    adj=[[] for _ in range(n)]
    for u,v,t in edges:
        if not (0<=u<n and 0<=v<n and u!=v and 0<=t<1): raise ValueError('Invalid edge.')
        adj[u].append((v,t)); adj[v].append((u,t))
    parent={root:None}; order=[root]
    for u in order:
        for v,t in adj[u]:
            if v!=parent[u]:
                if v in parent: raise ValueError('Cycle.')
                parent[v]=u; order.append(v)
    if len(order)!=n: raise ValueError('Disconnected graph.')
    result={}
    for v in reversed(order):
        m=Q(observed[v]); p=Q(1,2) if observed[v] else Q(1)
        msg=Message(p,m,w[v]**2,w[v]**2*m,w[v],w[v]*m)
        for child,t in adj[v]:
            if parent.get(child)==v: msg=glue(msg,result[child],t)
        result[v]=msg
    return result[root]



@dataclass(frozen=True)
class Sectors:
    # Coordinates are (-1,+1): likelihood, aligned first moment, second moment.
    pi: tuple[Q,Q]
    u: tuple[Q,Q]
    v: tuple[Q,Q]

    def check_cone(self) -> None:
        for p,a,h in zip(self.pi,self.u,self.v):
            assert p>=0 and a>=0 and h>=0 and a*a<=p*h

    def masses(self) -> tuple[Q,...]:
        return (sum(self.pi),self.pi[1]-self.pi[0],sum(self.v),
                self.v[1]-self.v[0],sum(self.u),self.u[1]-self.u[0])


def sector_glue(L: Sectors,R: Sectors,t: Q) -> Sectors:
    # Polynomial update, independently coded without the normalized formulas.
    pp=[]; uu=[]; vv=[]
    for i,e in enumerate((-1,1)):
        p=a=h=Q(0)
        for j,d in enumerate((-1,1)):
            A=1+t*t*e*d; B=t*(1+e*d)
            p+=A*L.pi[i]*R.pi[j]
            a+=A*L.u[i]*R.pi[j]+B*L.pi[i]*R.u[j]
            h+=A*(L.v[i]*R.pi[j]+L.pi[i]*R.v[j])+2*B*L.u[i]*R.u[j]
        pp.append(p); uu.append(a); vv.append(h)
    out=Sectors(tuple(pp),tuple(uu),tuple(vv))
    out.check_cone()
    return out


def tree_sectors(n,edges,w,observed,root=0) -> Sectors:
    adj=[[] for _ in range(n)]
    for u,v,t in edges:
        adj[u].append((v,t)); adj[v].append((u,t))
    def visit(v,parent):
        pi=tuple(Q(1,2) if observed[v] in (0,e) else Q(0) for e in (-1,1))
        result=Sectors(pi,tuple(w[v]*p for p in pi),tuple(w[v]**2*p for p in pi))
        result.check_cone()
        for child,t in adj[v]:
            if child!=parent: result=sector_glue(result,visit(child,v),t)
        return result
    return visit(root,-1)


def raw_response_table(atoms,root):
    """Direct original-replica probability and FIVE target-mass tables."""
    table={}
    for sigma,p,M in atoms:
        for sigma2,p2,_ in atoms:
            rho=tuple(x*y for x,y in zip(sigma,sigma2)); prob=p*p2
            values=(Q(1),Q(rho[root]),M*M,M*M*rho[root],M*sigma[root],M*sigma2[root])
            old=table.get(rho,(Q(0),)*6)
            table[rho]=tuple(a+prob*b for a,b in zip(old,values))
    return table


def marginals(table,mask,n):
    result={}
    for rho,values in table.items():
        key=tuple(rho[i] if mask>>i&1 else 0 for i in range(n))
        old=result.get(key,(Q(0),)*6)
        result[key]=tuple(a+b for a,b in zip(old,values))
    return result


def graph_atoms(n,edges,w):
    """General graph enumeration for the single-bridge cyclic-block check."""
    raw=[]
    for sigma in signs(n):
        mass=Q(1)
        for u,v,t in edges: mass*=1+t*sigma[u]*sigma[v]
        M=sum((wi*si for wi,si in zip(w,sigma)),Q(0))
        raw.append((sigma,mass,M))
    Z=sum((p for _,p,_ in raw),Q(0))
    return [(s,p/Z,M) for s,p,M in raw]


def as_message(values):
    p=values[0]
    return Message(p,*(x/p for x in values[1:]))


def run_checks():
    rng=random.Random(20261004)
    designs=[(1,()),(2,((0,1),)),(3,((0,1),(1,2))),
             (4,((0,1),(0,2),(0,3))),
             (6,((0,1),(0,2),(0,3),(1,4),(1,5))),
             (7,((0,1),(0,2),(1,3),(1,4),(2,5),(2,6))),
             (7,((0,1),(1,2),(2,3),(3,4),(4,5),(5,6))),
             (6,((0,1),(1,2),(1,3),(3,4),(3,5)))]
    ts=(Q(0),Q(1,5),Q(1,2),Q(3,4),Q(99,100))
    cases=0; root_checks=0
    for n,pairs in designs:
        edges=tuple((u,v,rng.choice(ts)) for u,v in pairs)
        w=tuple(Q(rng.randrange(1,5),3) for _ in range(n))
        atoms=tree_atoms(n,edges,w); table=raw_response_table(atoms,0)
        for mask in range(1<<n):
            for obs,values in marginals(table,mask,n).items():
                answer=tree_message(n,edges,w,obs)
                assert answer.masses()==values,('five-message identity',edges,w,obs,answer,values)
                assert tree_sectors(n,edges,w,obs).masses()==values,('positive sectors',edges,w,obs)
                cases+=1
        # Root change must preserve the likelihood and conditional square.
        for _ in range(8):
            obs=tuple(rng.choice((-1,0,1)) for _ in range(n))
            A=tree_message(n,edges,w,obs,0)
            B=tree_message(n,edges,w,obs,n-1)
            assert (A.p,A.h)==(B.p,B.h)
            root_checks+=1
    # A triangle joined by a genuine bridge to a two-vertex block.
    le=((0,1,Q(1,3)),(1,2,Q(1,2)),(0,2,Q(2,3))); lw=(Q(1),Q(2),Q(3))
    re=((0,1,Q(3,4)),); rw=(Q(2),Q(1)); t=Q(2,5)
    left=raw_response_table(graph_atoms(3,le,lw),0)
    right=raw_response_table(graph_atoms(2,re,rw),0)
    full_edges=le+((3,4,Q(3,4)),(0,3,t))
    full=raw_response_table(graph_atoms(5,full_edges,lw+rw),0)
    bridge_checks=0
    for lm in range(8):
        for rm in range(4):
            lt=marginals(left,lm,3); rt=marginals(right,rm,2)
            ft=marginals(full,lm|(rm<<3),5)
            for lo,lv in lt.items():
                for ro,rv in rt.items():
                    assert glue(as_message(lv),as_message(rv),t).masses()==ft[lo+ro]
                    bridge_checks+=1
    # Scalar component information is zero but joining creates even information.
    w=(Q(1),Q(1)); e=((0,1,Q(1,2)),)
    J=Q(0); V=Q(3)
    for obs in signs(2):
        msg=tree_message(2,e,w,obs)
        J+=msg.p*(msg.h-V)**2
    assert J==Q(3,5)
    return {'arithmetic':'fractions.Fraction; original two-replica target-mass equality',
            'seed':20261004,'tree_models':len(designs),
            'complete_probability_and_five_response_checks':cases,
            'positive_sector_recursion_checks':cases,
            'root_independence_checks':root_checks,'cyclic_blocks_single_bridge_checks':bridge_checks,
            'scalar_only_induction_guard':{'separate_components_information':'0','joined_information':str(J)},
            'all_checks_passed':True,
            'scope':'Exact recursion for arbitrary source support; no general-tree information bound is claimed.',
            'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'enumeration_helper_sha256':hashlib.sha256(Path(__file__).with_name('check_weighted_tree_information.py').read_bytes()).hexdigest()}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write-results',type=Path)
    args=parser.parse_args(); report=run_checks()
    text=json.dumps(report,indent=2,ensure_ascii=False)+'\n'; print(text,end='')
    if args.write_results:
        args.write_results.parent.mkdir(parents=True,exist_ok=True)
        args.write_results.write_text(text,encoding='utf-8')


if __name__=='__main__': main()
