"""Exact three-terminal current signatures and exterior gluing checks.

Run with uv run --offline python checks/check_three_terminal_current.py.
All current multiplicities are summed in the five edge states. Exploration
with floating-point polynomial programs is not used by this checker.
"""
from __future__ import annotations
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod
from pathlib import Path
import hashlib
import json

from check_source_averaged_current_transfer import induced_data, component_recurrence

UNIT = Path(__file__).resolve().parents[1]
COUNTS = Counter()
PARTITIONS = ((1, 2, 4), (3, 4), (2, 5), (1, 6), (7,))
EVEN = (0, 3, 5, 6)


def require(test, message):
    if not test:
        raise AssertionError(message)


def joins(n, edges):
    labels = list(range(n))
    for u, v in edges:
        a, b = labels[u], labels[v]
        if a != b:
            labels = [a if c == b else c for c in labels]
    return labels


def terminal_partition(labels, ports):
    blocks = defaultdict(int)
    for j, v in enumerate(ports):
        blocks[labels[v]] |= 1 << j
    return tuple(sorted(blocks.values()))


def lift(mask, ports):
    return sum(1 << v for j, v in enumerate(ports) if mask >> j & 1)


def compact(mask, ports):
    return sum(1 << j for j, v in enumerate(ports) if mask >> v & 1)


def edge_records(n, edges, ts, radical_q=None):
    """Raw weights with a common denominator; None denotes sqrt(radical_q)."""
    factors = []
    denominator = 1
    for t in ts:
        if t is None:
            require(radical_q is not None and 0 < radical_q < 1, 'radical input')
            p, d = radical_q.numerator, radical_q.denominator
            denominator *= d-p
            factors.append(((0,0,0,d-p,0), (1,0,0,p,0),
                            (1,1,0,d,1), (1,0,1,d,1), (1,1,1,p,0)))
        else:
            require(0 <= t < 1, 'finite nonnegative coupling')
            p, d = t.numerator, t.denominator
            denominator *= d*d-p*p
            factors.append(((0,0,0,d*d-p*p,0), (1,0,0,p*p,0),
                            (1,1,0,p*d,0), (1,0,1,p*d,0), (1,1,1,p*p,0)))
    for choices in product(*factors):
        a = b = exponent = 0
        integer_weight = 1
        open_edges = []
        for (i,j), (opened,x,y,w,e) in zip(edges, choices):
            integer_weight *= w
            exponent += e
            if x: a ^= (1 << i) | (1 << j)
            if y: b ^= (1 << i) | (1 << j)
            if opened: open_edges.append((i,j))
        COUNTS['five_state_assignments'] += 1
        if integer_weight:
            yield a, b, joins(n, open_edges), Q(integer_weight, denominator), exponent


def rational_weight(weight, exponent, radical_q):
    require(exponent % 2 == 0, 'all surviving radical exponents even')
    return weight * (radical_q ** (exponent//2) if exponent else 1)


def signature_oracle(n, edges, ts, ports, radical_q=None):
    raw = defaultdict(Q)
    boundary = sum(1 << i for i in ports)
    for a,b,labels,weight,exponent in edge_records(n, edges, ts, radical_q):
        if (a | b) & ~boundary or a.bit_count()%2 or b.bit_count()%2:
            continue
        key = compact(a,ports), compact(b,ports), terminal_partition(labels,ports)
        raw[key] += rational_weight(weight, exponent, radical_q)
    norm = sum(v for (a,b,p),v in raw.items() if a == b == 0)
    require(norm > 0, 'positive empty-source normalization')
    return {k:v/norm for k,v in raw.items() if v}, norm


def signature_table(g, tau):
    """g uses pair masks 3,5,6. Entries are divided by Z_empty squared."""
    out = {}
    def put(a,b,p,value):
        require(value >= 0, 'nonnegative signature entry')
        if value: out[a,b,tuple(sorted(p))] = value
    put(0,0,(1,2,4),1-sum(x*x for x in g.values())+2*tau)
    for pair in EVEN[1:]:
        third = 7 ^ pair
        put(0,0,(pair,third),g[pair]**2-tau)
    put(0,0,(7,),tau)
    for pair in EVEN[1:]:
        third = 7 ^ pair
        i,j = [1 << k for k in range(3) if pair >> k & 1]
        h = g[i|third]*g[j|third]
        for a,b in ((pair,0),(0,pair)):
            put(a,b,(pair,third),g[pair]-h)
            put(a,b,(7,),h)
        put(pair,pair,(pair,third),g[pair]**2-tau)
        put(pair,pair,(7,),tau)
    for a in EVEN[1:]:
        for b in EVEN[1:]:
            if a != b: put(a,b,(7,),g[a]*g[b])
    return out


def source_weights(parity, w):
    if not parity:
        return [(i,x*x) for i,x in enumerate(w) if x]
    if parity.bit_count() == 2:
        i,j = [k for k in range(len(w)) if parity >> k & 1]
        return [(i,2*w[i]*w[j])] if w[i]*w[j] else []
    return []


def source_oracle(n, edges, ts, w, projection=None, radical_q=None):
    """Actual marked source-pair mixture, with repeated marks retained."""
    out = defaultdict(Q)
    projection = (1 << n)-1 if projection is None else projection
    for a,b,labels,weight,exponent in edge_records(n,edges,ts,radical_q):
        if b: continue
        marks = source_weights(a,w)
        if not marks: continue
        weight = rational_weight(weight,exponent,radical_q)
        for root,raw in marks:
            mask = sum(1 << i for i in range(n) if labels[i] == labels[root]) & projection
            out[mask] += raw*weight
    norm = sum(out.values())
    require(norm > 0, 'nonzero source normalization')
    return {k:v/norm for k,v in out.items() if v}


def source_formula(g, tau, w):
    mu = {}
    for i in range(3):
        j,k = [v for v in range(3) if v != i]
        a,b,c = g[(1<<i)|(1<<j)],g[(1<<i)|(1<<k)],g[(1<<j)|(1<<k)]
        mu[1<<i] = w[i]**2*(1-a*a-b*b+tau)
        pair = (1<<j)|(1<<k)
        mu[pair] = (w[j]**2+w[k]**2)*(c*c-tau)+2*w[j]*w[k]*(c-a*b)
    mu[7] = tau*sum(x*x for x in w)+2*sum(
        w[i]*w[j]*g[(1<<i)|(1<<k)]*g[(1<<j)|(1<<k)]
        for i,j,k in ((0,1,2),(0,2,1),(1,2,0)))
    v = sum(x*x for x in w)+2*sum(w[i]*w[j]*g[(1<<i)|(1<<j)] for i,j in combinations(range(3),2))
    require(sum(mu.values()) == v and all(x>=0 for x in mu.values()), 'projected source masses')
    return {k:x/v for k,x in mu.items() if x}, mu, v


def collision(law):
    return sum(p*q for s,p in law.items() for t,q in law.items() if s&t)


def distance(p,q):
    return sum(abs(p.get(k,0)-q.get(k,0)) for k in p.keys() | q.keys())/2


def projected_margin(g,tau,w):
    """Direct expansion of F=D-v^2 A on three marked boundary vertices."""
    total = sum(x**4 for x in w)
    for i,j in combinations(range(3),2):
        k=3-i-j
        a,b,c=g[(1<<i)|(1<<j)],g[(1<<i)|(1<<k)],g[(1<<j)|(1<<k)]
        coefficient = 4*a*a+2*a**4-2*(b*b-tau)*(c*c-tau)
        require(coefficient >= 0, 'two-two source coefficient')
        total += 4*a*(w[i]**3*w[j]+w[i]*w[j]**3)+coefficient*w[i]**2*w[j]**2
    for i in range(3):
        j,k=[v for v in range(3) if v!=i]
        a,b,c=g[(1<<i)|(1<<j)],g[(1<<i)|(1<<k)],g[(1<<j)|(1<<k)]
        coefficient=4*(3*a*b-(a*a+b*b-tau)*(c-a*b))
        require(coefficient >= 0, 'two-one-one source coefficient')
        total += coefficient*w[i]**2*w[j]*w[k]
    return total


def terminal_fourth(g,w):
    v = sum(x*x for x in w)+2*sum(w[i]*w[j]*g[(1<<i)|(1<<j)] for i,j in combinations(range(3),2))
    fourth = Q(0)
    for spins in product((-1,1),repeat=3):
        probability=(1+sum(g[(1<<i)|(1<<j)]*spins[i]*spins[j] for i,j in combinations(range(3),2)))/8
        require(probability >= 0, 'boundary spin probability')
        fourth += probability*sum(x*s for x,s in zip(w,spins))**4
    return v,3*v*v-fourth


def glue(n, edges, ts, ports, table, w):
    """Positive signature contraction with an arbitrary source-bearing exterior."""
    law=defaultdict(Q)
    for a,b,labels,weight,exponent in edge_records(n,edges,ts):
        require(exponent==0,'rational exterior')
        for (A,B,partition),p in table.items():
            if b ^ lift(B,ports): continue
            marks = source_weights(a ^ lift(A,ports),w)
            if not marks: continue
            extra=[]
            for block in partition:
                points=[ports[j] for j in range(3) if block>>j&1]
                extra.extend((points[0],z) for z in points[1:])
            base=[(i,j) for i in range(n) for j in range(i) if labels[i]==labels[j]]
            merged=joins(n,base+extra)
            for root,raw in marks:
                mask=sum(1<<i for i in range(n) if merged[i]==merged[root])
                law[mask]+=weight*p*raw
                COUNTS['positive_exterior_contractions']+=1
    norm=sum(law.values())
    return {k:v/norm for k,v in law.items() if v}


def inspect(name,n,edges,ts,ports=(0,1,2)):
    table,norm=signature_oracle(n,edges,ts,ports)
    w=[Q(int(i==ports[0])) for i in range(n)]
    W,V,G,D=induced_data(n,edges,ts,w)
    _,rootlaw=component_recurrence(n,W,V)
    tau=sum(p for mask,p in enumerate(rootlaw) if all(mask>>v&1 for v in ports))
    g={(1<<i)|(1<<j):G[ports[i]][ports[j]] for i,j in combinations(range(3),2)}
    expected=signature_table(g,tau)
    require(table==expected and norm==W[-1],'all 80 parity/partition entries and normalization')
    COUNTS['signature_entries']+=80
    require(tau>=prod(g.values()) and tau<=min(x*x for x in g.values()),'star minimum and pair maximum')
    COUNTS['triple_bounds']+=1
    for source in [(1,1,1),(1,2,3),(1,0,2),(0,1,0)]:
        source=list(map(Q,source));sourcefull=[Q(0)]*n
        for i,v in enumerate(ports):sourcefull[v]=source[i]
        law,mu,v=source_formula(g,tau,source)
        WW,VV,GG,DD=induced_data(n,edges,ts,sourcefull)
        _,full=component_recurrence(n,WW,VV)
        projected=defaultdict(Q)
        for mask,p in enumerate(full):
            if p:projected[compact(mask,ports)]+=p
        require(dict(projected)==law,'source formula independently from induced partitions')
        vv,defect=terminal_fourth(g,source)
        require(vv==v and defect==DD,'all boundary source fourth moments')
        margin=defect-v*v*collision(law)
        require(margin==projected_margin(g,tau,source) and margin>=sum(x**4 for x in source),'projected source margin')
        lower=prod(g.values())
        lowlaw,lowmu,_=source_formula(g,lower,source)
        delta=tau-lower
        expected_drop=2*delta*sum(source[i]**2*mu[7^(1<<i)] for i in range(3)) + 2*delta**2*sum(source[i]**2*source[j]**2 for i,j in combinations(range(3),2))
        require(v*v*(collision(lowlaw)-collision(law))==expected_drop>=0,'exact monotone collision difference')
        COUNTS['source_profiles']+=1
    COUNTS['finite_models']+=1
    return {'model':name,'g':{str(k):str(v) for k,v in g.items()},'tau':str(tau),'star_minimum':str(prod(g.values()))}


def run():
    rows=[]
    cases=[('empty',3,[],[]),('edge-and-isolate',3,[(0,1)],[Q(1,3)]),
           ('path',3,[(0,1),(1,2)],[Q(1,2),Q(2,3)]),
           ('triangle',3,[(0,1),(1,2),(2,0)],[Q(1,3)]*3),
           ('inhomogeneous-triangle',3,[(0,1),(1,2),(2,0)],[Q(1,4),Q(1,2),Q(2,3)]),
           ('hidden-star',4,[(0,3),(1,3),(2,3)],[Q(1,2),Q(1,3),Q(2,3)]),
           ('square',4,[(0,1),(1,2),(2,3),(3,0)],[Q(1,3)]*4),
           ('overlapping-cycles',4,[(0,1),(0,2),(1,2),(1,3),(2,3)],[Q(1,2)]*5),
           ('complete-four',4,list(combinations(range(4),2)),[Q(1,3)]*6)]
    for c in cases:
        rows.append(inspect(*c))
        name,n,edges,ts0=c
        two,norm=signature_oracle(n,edges,ts0,(0,1))
        W,V,G,D=induced_data(n,edges,ts0,[Q(int(i==0)) for i in range(n)])
        t=G[0][1]
        expected={(0,0,(1,2)):1-t*t,(0,0,(3,)):t*t,
                  (3,0,(3,)):t,(0,3,(3,)):t,(3,3,(3,)):t*t}
        expected={k:v for k,v in expected.items() if v}
        require(two==expected and norm==W[-1], 'complete two-port effective-edge signature')
        COUNTS['two_port_signatures']+=1
    q=Q(3,7);g={3:q,5:q,6:q};ts=Q(27,343);tt=Q(5,49)
    star_edges=[(0,3),(1,3),(2,3)]
    ss,_=signature_oracle(4,star_edges,[None]*3,(0,1,2),q)
    require(ss==signature_table(g,ts),'rationalized radical star signature')
    tri,_=signature_oracle(3,[(0,1),(1,2),(2,0)],[Q(1,3)]*3,(0,1,2))
    require(tri==signature_table(g,tt),'triangle signature')
    # Spin marginal equality uses the finite Fourier expansion on the three ports.
    for spins in product((-1,1),repeat=3):
        spinpoly=(1+q*sum(spins[i]*spins[j] for i,j in combinations(range(3),2)))/8
        triweight=prod(3+spins[i]*spins[j] for i,j in combinations(range(3),2))
        triz=sum(prod(3+s[i]*s[j] for i,j in combinations(range(3),2)) for s in product((-1,1),repeat=3))
        require(spinpoly==Q(triweight,triz),'entire star-triangle spin marginal')
        COUNTS['matched_spin_probabilities']+=1
    slaw=source_oracle(4,star_edges,[None]*3,[Q(1)]*3+[Q(0)],radical_q=q)
    splaw=defaultdict(Q)
    for S,p in slaw.items():splaw[S&7]+=p
    tlaw,_,v=source_formula(g,tt,[Q(1)]*3)
    _,D=terminal_fourth(g,[Q(1)]*3)
    require(ts!=tt and collision(splaw)!=collision(tlaw),'physical marginal does not fix projected current collision')
    pair_sensitivity=[]
    for A in EVEN:
        for B in EVEN:
            mass=(g[A] if A else 1)*(g[B] if B else 1)
            p={P:ss.get((A,B,P),Q(0))/mass for P in PARTITIONS}
            r={P:tri.get((A,B,P),Q(0))/mass for P in PARTITIONS}
            exact=3*(tt-ts) if A==B==0 else (tt-ts)/g[A]**2 if A==B else Q(0)
            require(distance(p,r)==exact,'all conditional signature TV norms')
            pair_sensitivity.append(str(exact));COUNTS['sector_tv_norms']+=1
    external_rows=[]
    for name,n,edges,ts_ext,w in [
       ('source-bearing-three-port-star',4,[(0,3),(1,3),(2,3)],[Q(1,2),Q(1,3),Q(2,3)],[Q(1),Q(2),Q(1),Q(3)]),
       ('two-exterior-source-sites',5,[(0,3),(1,3),(2,4)],[Q(1,2)]*3,[Q(0),Q(1),Q(0),Q(2),Q(3)]),
       ('looped-exterior',4,[(0,3),(1,3),(0,1)],[Q(1,3)]*3,[Q(1),Q(0),Q(2),Q(1)])]:
        ls=glue(n,edges,ts_ext,(0,1,2),ss,w)
        lt=glue(n,edges,ts_ext,(0,1,2),tri,w)
        exact_tri=source_oracle(n,edges+[(0,1),(1,2),(2,0)],ts_ext+[Q(1,3)]*3,w)
        exact_star=source_oracle(n+1,edges+[(0,n),(1,n),(2,n)],ts_ext+[None]*3,w+[Q(0)],(1<<n)-1,q)
        require(ls==exact_star and lt==exact_tri,'independent complete exterior-current gluing')
        tv=distance(ls,lt);epsilon=max(Q(3),*(1/x**2 for x in g.values()))*(tt-ts)
        require(tv<=epsilon and abs(collision(ls)-collision(lt))<=2*epsilon,'uniform external TV and projected collision bounds')
        external_rows.append({'model':name,'projected_tv':str(tv),'bound':str(epsilon)})
        COUNTS['external_gluings']+=1
    return {'all_exact_checks_passed':True,'arithmetic':'Integer five-state multiplicity sums, rational partition recurrences, and exact radical cancellation. No floating signs.',
            'counts':dict(sorted(COUNTS.items())),'models':rows,'external_examples':external_rows,
            'star_triangle':{'spoke_t_squared':str(q),'triangle_t':'1/3','g_ij':str(q),'tau_star':str(ts),'tau_triangle':str(tt),'tau_gap':str(tt-ts),
                            'same_physical_delta':str(D/(2*v*v)),'star_projected_collision':str(collision(splaw)),
                            'triangle_collision':str(collision(tlaw)),'star_full_collision':str(collision(slaw)),
                            'projected_collision_drop':str(collision(splaw)-collision(tlaw))},
            'scope':'Complete three-port double-current parity/connectivity signature, its positive contraction with source-bearing exteriors, and projected-only source inequalities. No full hidden-vertex collision transfer or critical scaling theorem.'}


if __name__=='__main__':
    result=run()
    proof=UNIT/'work/three-terminal-current-signature.md'
    result['proof_sha256']=hashlib.sha256(proof.read_bytes()).hexdigest() if proof.exists() else None
    result['script_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    out=UNIT/'output/three-terminal-current-checks.json';out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(result['counts'],sort_keys=True))
    print(json.dumps(result['star_triangle'],sort_keys=True))
