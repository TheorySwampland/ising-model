"""Exact two-port contact signatures, gluing and series/parallel checks.

Run: uv run --offline python checks/check_two_port_contact_closure.py
All decisions are rational/integer. Five-state edge sums include all current
multiplicities. Large parallel families use proved recursions, not enumeration.
"""
from __future__ import annotations
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
from math import prod
from pathlib import Path
import hashlib
import json

from check_source_averaged_current_transfer import induced_data, component_recurrence, subsets
from check_three_terminal_current import edge_records

UNIT = Path(__file__).resolve().parents[1]
COUNTS = Counter()


def require(ok, text):
    if not ok:
        raise AssertionError(text)


def collision(law):
    return sum(p*q for a,p in enumerate(law) for b,q in enumerate(law) if a & b)


def empty_connected(W):
    """Connected EMPTY/EMPTY pair weights by rooted component factorization."""
    c = [Q(0)]*len(W)
    for s in range(1,len(W)):
        root = s & -s
        c[s] = W[s]-sum(c[t]*W[s^t] for t in subsets(s) if t!=s and t&root)
        require(c[s]>=0,'nonnegative connected empty weight')
    return c


def measured(n, edges, ts, ports=(0,1), oracle=False):
    w=[Q(0)]*n;w[ports[0]]=Q(1)
    W,V,G,D=induced_data(n,edges,ts,w)
    full=(1<<n)-1;c=empty_connected(W)
    u,v=ports;g=G[u][v]
    lu=[c[s]*W[full^s]/W[full] if s>>u&1 else Q(0) for s in range(1<<n)]
    lv=[c[s]*W[full^s]/W[full] if s>>v&1 else Q(0) for s in range(1<<n)]
    _,one=component_recurrence(n,W,V)
    require(lu==one,'empty connected vs marked source recurrence')
    pu=[p if not(s>>v&1) else Q(0) for s,p in enumerate(lu)]
    pv=[p if not(s>>u&1) else Q(0) for s,p in enumerate(lv)]
    require(sum(pu)==sum(pv)==1-g*g,'two-port disconnected normalization')
    eta=sum(p*q for s,p in enumerate(pu) for t,q in enumerate(pv) if s&t)/(1-g*g)**2
    require(0<=eta<=1,'contact probability')
    if oracle:
        au=defaultdict(Q);av=defaultdict(Q);norm=Q(0)
        for a,b,labels,weight,exponent in edge_records(n,edges,ts):
            if a or b: continue
            require(exponent==0,'rational model')
            norm+=weight
            if labels[u]==labels[v]: continue
            su=sum(1<<i for i in range(n) if labels[i]==labels[u])
            sv=sum(1<<i for i in range(n) if labels[i]==labels[v])
            au[su]+=weight;av[sv]+=weight
        require([au[s]/norm for s in range(1<<n)]==pu,'independent first-root law')
        require([av[s]/norm for s in range(1<<n)]==pv,'independent second-root law')
        COUNTS['independent_empty_current_oracles']+=1
    COUNTS['measured_blocks']+=1
    return g,eta


def series(x,y):
    g,a=x;h,b=y;p=g*g;q=h*h
    return g*h,(p*q*(1-p)*(1-q)+q*(1-p)**2*a+p*(1-q)**2*b)/(1-p*q)**2


def parallel(x,y):
    g,a=x;h,b=y
    return (g+h)/(1+g*h),a+b-a*b


def combine(left,right,mode):
    """Blocks have terminals 0,1; preserve all parallel edges."""
    n,e,t=left;m,f,s=right
    if mode=='series':
        mapping={0:1,1:n}
        mapping.update({i:n+i-1 for i in range(2,m)})
        total=n+m-1;ports=(0,n)
    elif mode=='parallel':
        mapping={0:0,1:1}
        mapping.update({i:n+i-2 for i in range(2,m)})
        total=n+m-2;ports=(0,1)
    else: raise ValueError(mode)
    return total,e+[(mapping[a],mapping[b]) for a,b in f],t+s,ports


def standard_ports(model,ports):
    n,e,t=model
    order=list(ports)+[i for i in range(n) if i not in ports]
    idx={v:i for i,v in enumerate(order)}
    return n,[(idx[a],idx[b]) for a,b in e],t


def spin_marginal(n,edges,ts,observed):
    raw=[Q(0)]*(1<<len(observed))
    for signs in product((-1,1),repeat=n):
        weight=prod(t.denominator+t.numerator*signs[a]*signs[b] for (a,b),t in zip(edges,ts))
        state=sum(1<<j for j,i in enumerate(observed) if signs[i]==1)
        raw[state]+=weight
    z=sum(raw)
    return [x/z for x in raw]


def substitute(n,edges,blocks,w,name):
    sig=[measured(*block) for block in blocks]
    coarse_t=[x[0] for x in sig]
    W,V,G,D=induced_data(n,edges,coarse_t,w)
    _,law=component_recurrence(n,W,V)
    nn=n;fine_e=[];fine_t=[]
    for (u,v),(m,be,bt) in zip(edges,blocks):
        mapping={0:u,1:v};mapping.update({i:nn+i-2 for i in range(2,m)})
        nn+=m-2
        fine_e.extend((mapping[a],mapping[b]) for a,b in be);fine_t.extend(bt)
    fw=w+[Q(0)]*(nn-n)
    FW,FV,FG,FD=induced_data(nn,fine_e,fine_t,fw)
    _,flaw=component_recurrence(nn,FW,FV)
    projection=[Q(0)]*(1<<n)
    for s,p in enumerate(flaw): projection[s&((1<<n)-1)]+=p
    require(projection==law,'complete projected marked-cluster law')
    require(spin_marginal(nn,fine_e,fine_t,range(n))==spin_marginal(n,edges,coarse_t,range(n)),'entire retained spin marginal')
    require(FD==D and FV[-1]==V[-1],'source defect and variance')
    gain=Q(0);budget=Q(0)
    for s,p in enumerate(law):
        for t,q in enumerate(law):
            if not p or not q or s&t: continue
            contacts=[eta for (u,v),(_,eta) in zip(edges,sig)
                      if ((s>>u&1) and (t>>v&1)) or ((s>>v&1) and (t>>u&1))]
            gain+=p*q*(1-prod(1-x for x in contacts))
            budget+=p*q*sum(contacts)
            COUNTS['disjoint_contact_products']+=1
    require(collision(flaw)==collision(law)+gain,'full collision including hidden intersections')
    require(gain<=budget,'positive contact budget')
    COUNTS['source_bearing_substitutions']+=1
    COUNTS['projected_probability_equalities']+=len(law)
    return {'name':name,'coarse_vertices':n,'fine_vertices':nn,'g':[str(x[0]) for x in sig],
            'eta':[str(x[1]) for x in sig],'delta':str(D/(2*V[-1]**2)),
            'coarse_collision':str(collision(law)),'full_collision':str(collision(flaw)),
            'gain':str(gain)}


def path_contact(ts):
    qs=[t*t for t in ts];q=prod(qs)
    return prod(ts),q*(sum(1-x for x in qs)-1+q)/(1-q)**2


def chain_formula(n,t,eta):
    potential=[sum(t**abs(i-j) for j in range(n)) for i in range(n)]
    v=sum(potential)
    local=sum(x**3 for x in potential);edge=Q(0);ab4=Q(0)
    for i in range(1,n):
        a=sum(t**k for k in range(i));b=sum(t**k for k in range(n-i))
        edge+=t*(1-t*t)*(a**3*b+a*b**3);ab4+=a*a*b*b
    delta=(local+edge)/(v*v)
    A=delta+2*(t*t*(1-t*t)+eta*(1-t*t)**2)*ab4/(v*v)
    return delta,A


def run():
    edge=(2,[(0,1)],[Q(1,3)])
    path=(3,[(0,2),(2,1)],[Q(1,2),Q(2,3)])
    triangle=(3,[(0,1),(0,2),(2,1)],[Q(1,4),Q(1,2),Q(1,3)])
    wheatstone=(4,[(0,2),(2,1),(0,3),(3,1),(2,3)],[Q(1,3),Q(2,5),Q(1,2),Q(1,4),Q(1,3)])
    k4=(4,[(i,j) for i in range(4) for j in range(i+1,4)],[Q(1,3)]*6)
    blocks=[edge,path,triangle,wheatstone,k4,(3,[(0,2)],[Q(1,2)])]
    measured_rows=[]
    for j,block in enumerate(blocks):
        g,eta=measured(*block,oracle=True)
        measured_rows.append({'block':j,'g':str(g),'eta':str(eta)})
    closure=[]
    for i,j in [(0,1),(1,2),(2,3),(1,4),(2,2)]:
        left,right=blocks[i],blocks[j]
        a=measured(*left);b=measured(*right)
        for mode,fn in [('series',series),('parallel',parallel)]:
            n,e,t,ports=combine(left,right,mode)
            actual=measured(n,e,t,ports,oracle=len(e)<=6)
            predicted=fn(a,b)
            require(actual==predicted,'all-graph block composition '+mode)
            if mode=='series' and a[0] and b[0]:
                L=lambda gh:1-gh[0]**2+(1-gh[0]**2)**2*gh[1]/gh[0]**2
                require(L(actual)==L(a)+L(b),'additive series coordinate')
                COUNTS['additive_contact_coordinate']+=1
            COUNTS['series_parallel_composition_equalities']+=1
            closure.append({'mode':mode,'blocks':[i,j],'g':str(actual[0]),'eta':str(actual[1])})
    rows=[]
    rows.append(substitute(3,[(0,1),(1,2)],[wheatstone,edge],[Q(1),Q(0),Q(2)],'looped-block-with-exterior-source'))
    rows.append(substitute(3,[(0,1),(1,2),(2,0)],[triangle,path,edge],[Q(1),Q(2),Q(3)],'multiple-blocks-on-looped-core'))
    rows.append(substitute(4,[(0,1),(0,2),(1,3),(2,3)],[k4,edge,edge,edge],[Q(0),Q(0),Q(1),Q(2)],'all-sources-outside-replaced-block'))
    rows.append(substitute(4,[(0,1),(1,2),(2,3)],[path]*3,[Q(1)]*4,'homogeneous-chain-calibration'))
    d,A=chain_formula(4,Q(1,3),measured(*path)[1])
    require(str(d)==rows[-1]['delta'] and str(A)==rows[-1]['full_collision'],'finite decorated chain formula')
    # A series/parallel bound follows from explicit nonnegative algebra.
    for x in [Q(1,10),Q(1,3),Q(1,2),Q(4,5),Q(9,10)]:
        for y in [Q(1,7),Q(2,5),Q(3,4),Q(19,20)]:
            p,q=x*x,y*y
            P=(1-x*y)**2+x*y*(x-y)**2+x*x*y*y*(1+x)*(1+y)
            diff=x*y-series((x,x),(y,y))[1]
            require(diff==x*y*(1-x)*(1-y)*P/(1-x*x*y*y)**2 and diff>0,'series positive-factor identity')
            require((x+y)/(1+x*y)-(x+y-x*y)==x*y*(1-x)*(1-y)/(1+x*y),'parallel positive-factor identity')
            COUNTS['SP_contact_bound_certificates']+=2
    # Conditioning is essential: the original unconditioned prefix law differs.
    require(path_contact([Q(1,2)]*2)==(Q(1,4),Q(1,25)), 'serial conditioning guard')
    unconditioned=Q(1,16)*(1+2*Q(3,4))
    require(unconditioned==Q(5,32) and unconditioned!=Q(1,25),'do not omit both separation conditions')
    # Exact looped example breaks the serial-path-only half cap.
    branch=path_contact([Q(9,10)]*3)
    loop=parallel(parallel(branch,branch),branch)
    require(loop[1]>Q(1,2) and loop[1]<loop[0], 'parallel hidden contact exceeds one half')
    # Same example independently via all-subset current calculation: 8 vertices, 9 edges.
    e=[];ts=[]
    for k in range(3):
        a,b=2+2*k,3+2*k;e.extend([(0,a),(a,b),(b,1)]);ts.extend([Q(9,10)]*3)
    require(measured(8,e,ts)==loop,'independent theta-graph contact')
    # Constant one is sharp for the class: p identical two-edge branches.
    sharp=[]
    for p in [1,2,4,16,64]:
        g=((Q(5,3))**p-1)/((Q(5,3))**p+1)
        eta=1-Q(24,25)**p
        computed=(Q(0),Q(0))
        for _ in range(p): computed=parallel(computed,(Q(1,4),Q(1,25)))
        require(computed==(g,eta) and eta<g,'parallel sharpness family')
        sharp.append({'branches':p,'g':str(g),'eta':str(eta)})
    # The hypothetical large-contact counterexample criterion is only algebra,
    # not a claim that a ferromagnetic block realizes the required contact.
    for t in [Q(1,20),Q(1,10),Q(1,5),Q(1,3),Q(2,3)]:
        for eta in [Q(0),Q(1,5),Q(1,2),Q(1)]:
            limit=1+2*(t*t+eta*(1-t*t))/(1+4*t+t*t)
            critical=(1+4*t-t*t)/(2*(1-t*t))
            require((limit>2)==(eta>critical),'factor-two chain criterion')
            COUNTS['chain_limit_algebra']+=1
    result={'all_exact_checks_passed':True,'arithmetic':'Exact rational partitions, five-state current sums and polynomial identities. No Monte Carlo or floating sign decisions.',
            'counts':dict(sorted(COUNTS.items())),'blocks':measured_rows,'compositions':closure,'substitutions':rows,
            'theta_half_cap_counterexample':{'g':str(loop[0]),'eta':str(loop[1]),'eta_minus_half':str(loop[1]-Q(1,2))},
            'parallel_sharpness_family':sharp,
            'scope':'Full exterior collision closure for arbitrary two-terminal source-free blocks; all-graph series/parallel rules; eta<=g only for edge-built series-parallel blocks. The chain failure criterion is conditional, not a realized counterexample. No original critical CFT obligation is completed.',
            'proof_sha256':hashlib.sha256((UNIT/'work/two-port-contact-closure.md').read_bytes()).hexdigest(),
            'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    print(json.dumps(result,indent=2,sort_keys=True))

if __name__=='__main__': run()
