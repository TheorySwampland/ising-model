"""Exact partition-ratio tests; large clique chains are analytic, not enumerated.

Run: uv run --offline python checks/check_partition_ratio_second_moment.py --output <path>
The unchanged separator oracle independently sums integer currents with no cutoff.
"""
from __future__ import annotations
import argparse
from collections import defaultdict
from fractions import Fraction as F
import hashlib
import importlib.util
from itertools import product
from math import comb
from pathlib import Path
import json

ORACLE_SHA256 = 'b5a6410041d5229b25a50eff1a87e9673f855a732871e58c455963b5e0362bcc'

def require(test, message):
    if not test:
        raise AssertionError(message)

def load_oracle():
    p = Path(__file__).with_name('check_separator_contact_signature.py')
    require(hashlib.sha256(p.read_bytes()).hexdigest() == ORACLE_SHA256, 'unchanged oracle bytes')
    spec = importlib.util.spec_from_file_location('separator_oracle', p)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module

def spin_table(n, edges, w):
    """All induced zero-field spin sums, including their actual current partition."""
    z, var = [F(1)] * (1 << n), [F(0)] * (1 << n)
    for mask in range(1, 1 << n):
        ids = [i for i in range(n) if mask >> i & 1]
        ee = [e for e in edges if mask >> e[0] & 1 and mask >> e[1] & 1]
        zz = vv = F(0)
        for signs in product((-1, 1), repeat=len(ids)):
            s = dict(zip(ids, signs)); weight = F(1)
            for i,j,u,v in ee:
                weight *= F(u, v) if s[i] == s[j] else F(v, u)
            m = sum(w[i] * s[i] for i in ids)
            zz += weight; vv += weight * m*m
        z[mask] = zz / (1 << len(ids))
        var[mask] = vv / zz
    return z, var

def induced_law(n, edges, w):
    z, vv = spin_table(n, edges, w)
    ww = [x*x for x in z]; bb = [F(0)] * (1 << n); full = (1 << n)-1
    for s in range(1, 1 << n):
        value = ww[s] * vv[s]; t = (s-1) & s
        while t:
            value -= bb[t] * ww[s ^ t]
            t = (t-1) & s
        require(value >= 0, 'connected raw weight positive')
        bb[s] = value
    law = {s:bb[s]*ww[full ^ s]/(ww[full]*vv[full]) for s in range(1,1 << n) if bb[s]}
    require(sum(law.values()) == 1, 'component normalization')
    return z, vv, ww, bb, law

def oracle_law(base, n, edges, w):
    vertices = tuple(range(n)); table = base.current_table(vertices, edges)
    z = sum(table[0]); variance = base.spin_moment(vertices, edges, w, 2)
    out = defaultdict(F); conv = {}
    for a,b in product(vertices, repeat=2):
        if not w[a]*w[b]:
            continue
        boundary = (1 << a) ^ (1 << b)
        if boundary not in conv:
            conv[boundary] = base.or_convolve(table.get(boundary,(0,)*(1 << len(edges))),table[0])
        for mask, mass in enumerate(conv[boundary]):
            if mass:
                cc = next(c for c in base.components(vertices, edges, mask) if a in c)
                ss = sum(1 << x for x in cc)
                out[ss] += F(w[a]*w[b]*mass)/(variance*z*z)
    return dict(out), table

def ratio_check(base, n, edges, w, raw=True):
    z, vv, ww, bb, law = induced_law(n, edges, w)
    full = (1 << n)-1; variance = vv[full]
    fourth = base.spin_moment(tuple(range(n)), edges, w, 4)
    delta = (3*variance**2-fourth)/(2*variance**2)
    theta = sum(p*q for s,p in law.items() for t,q in law.items() if s&t)
    first = second = alternate = F(0); marginal = defaultdict(F); rows = []
    for s,p in law.items():
        for t,q in law.items():
            if s&t:
                continue
            rest = full ^ (s|t)
            ratio = ww[full]*ww[rest]/(ww[full^s]*ww[full^t])
            require(ratio >= 1, 'actual induced partition ratio')
            first += p*q*ratio; second += p*q*ratio**2
            alternate += bb[s]*bb[t]*ww[rest]**2/(variance**2*ww[full^s]*ww[full^t])
            marginal[s] += p*q*ratio
            rows.append((p*q,ratio))
    require(first == 1-delta, 'independent spin defect / switched first moment')
    require(second == alternate, 'second-moment cancellation of whole-graph partition')
    for s,p in law.items():
        require(marginal[s] == p*vv[full^s]/variance, 'exact submeasure marginal')
        require(marginal[s] <= p, 'marginal domination')
    require((1-delta)**2 <= (1-theta)*second, 'Cauchy--Schwarz with actual second moment')
    for threshold in (F(1),F(2),F(5),F(100)):
        tail = sum(p*r for p,r in rows if r>threshold)
        truncated = sum(p*r*r for p,r in rows if r<=threshold)
        require((1-delta-tail)**2 <= (1-theta)*truncated, 'truncated Cauchy--Schwarz')
        eps = max(F(0),truncated-1)
        require(theta <= min(F(1),2*delta+2*tail+eps), 'honest truncated sufficient bound')
    channel = 0
    if raw:
        direct, table = oracle_law(base,n,edges,w)
        require(direct == law, 'spin-partition recurrence vs independent integer-current law')
        result = base.physical_and_augmented(tuple(range(n)),edges,w,table)
        require(F(result['defect']) == delta and F(result['augmented_contact']) == theta,'raw contacts')
        channel = result['source_channels']
    return {'n':n,'edges':len(edges),'variance':str(variance),'delta':str(delta),
            'theta':str(theta),'ratio_second_moment':str(second),'component_sets':len(law),
            'disjoint_records':len(rows),'raw_current_checked':raw,'source_channels':channel}, (z,vv,ww,bb,law)

def clique(n):
    return tuple((i,j,2,1) for i in range(n) for j in range(i))

def clique_size_calculation(n):
    """Exchangeability recurrence, with exact spin sums for every induced size."""
    ww=[F(1)]; vv=[F(0)]; bb=[F(0)]
    for s in range(1,n+1):
        mass=[F(comb(s,j))*F(2)**(((s-2*j)**2-s)//2) for j in range(s+1)]
        z=sum(mass)
        ww.append((z/(1 << s))**2)
        vv.append(sum(x*(s-2*j)**2 for j,x in enumerate(mass))/z)
        bb.append(ww[s]*vv[s]-sum(comb(s,j)*bb[j]*ww[s-j] for j in range(1,s)))
    answer=sum(F(comb(n,s)*comb(n-s,t))*bb[s]*bb[t]*ww[n-s-t]**2/
               (vv[n]**2*ww[n-s]*ww[n-t])
               for s in range(1,n) for t in range(1,n-s+1))
    return answer

def chain_edges(n,m):
    ee=[]
    for b in range(m):
        ee.extend((b*n+i,b*n+j,2,1) for i in range(n) for j in range(i))
    ee.extend((b*n,(b+1)*n,2,1) for b in range(m-1))
    return tuple(ee)

def block_spin_check(n,m):
    edges=chain_edges(n,m); moments=defaultdict(F); z=F(0)
    powers=[a for a in product(range(5),repeat=m) if sum(a)<=4]
    for signs in product((-1,1),repeat=n*m):
        mass=F(1)
        for i,j,u,v in edges:
            mass *= F(u,v) if signs[i]==signs[j] else F(v,u)
        x=[sum(signs[n*b:n*(b+1)]) for b in range(m)]
        z+=mass
        for a in powers:
            term=mass
            for j,k in enumerate(a):term*=x[j]**k
            moments[a]+=term
    moments={a:x/z for a,x in moments.items()}
    nu=[F(0)]*5; zz=F(0)
    for signs in product((-1,1),repeat=n):
        mass=F(1)
        for i,j,u,v in clique(n):mass*=F(u,v) if signs[i]==signs[j] else F(v,u)
        a=signs[0]*sum(signs);zz+=mass
        for k in range(5):nu[k]+=mass*a**k
    nu=[x/zz for x in nu]; t=F(3,5)
    for a in powers:
        odd=[i for i,x in enumerate(a) if x%2]
        prediction=F(0) if len(odd)%2 else t**sum(odd[i+1]-odd[i] for i in range(0,len(odd),2))
        for k in a:prediction*=nu[k]
        require(prediction==moments[a],'independent root chain and block amplitude factorization')
    def get(labels):
        a=[0]*m
        for i in labels:a[i]+=1
        return moments[tuple(a)]
    for a,b,c,d in product(range(m),repeat=4):
        value=get((a,b,c,d))-get((a,b))*get((c,d))-get((a,c))*get((b,d))-get((a,d))*get((b,c))
        require(abs(value)<=4*n**4*t**(max(a,b,c,d)-min(a,b,c,d)),'all repetition patterns cumulant bound')
    return {'clique_size':n,'blocks':m,'spin_configurations':1 << (n*m),
            'mixed_moments':len(powers),'ordered_cumulants':m**4}

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,required=True);args=parser.parse_args()
    base=load_oracle()
    fixtures=[('isolated',3,(),(1,2,1)),
              ('path',4,((0,1,2,1),(1,2,3,2),(2,3,2,1)),(1,2,0,1)),
              ('square',4,((0,1,2,1),(1,2,3,2),(2,3,2,1),(3,0,2,1)),(1,1,2,0)),
              ('K4',4,clique(4),(1,1,1,1)),
              ('two_triangles',6,chain_edges(3,2),(1,)*6),
              ('disconnected_triangles',6,tuple(e for e in chain_edges(3,2) if e[:2]!=(0,3)),(1,)*6)]
    records=[]; saved={}
    for name,n,edges,w in fixtures:
        result, arrays=ratio_check(base,n,edges,w)
        result['name']=name;records.append(result);saved[name]=arrays
    complete, arr=ratio_check(base,6,clique(6),(1,)*6,raw=False)
    h2=F(complete['ratio_second_moment'])
    require(h2==clique_size_calculation(6),'subset vs exchangeability second moment')
    require(h2>F(6,5),'exact K6 second moment exceeds 6/5')
    # Exact bridge partition cancellation in a real connected graph.
    z,vv,ww,bb,law=saved['two_triangles']; n=3;m=2;full=(1 << (n*m))-1; checked=0
    for b in range(m):
        block=((1 << n)-1) << (b*n);s=(block-1)&block
        while s:
            t=block^s;rest=full^block
            actual=bb[s]*bb[t]*ww[rest]**2/(vv[full]**2*ww[full^s]*ww[full^t])
            degree=int(b>0)+int(b+1<m)
            predicted=(bb[s]/ww[s])*(bb[t]/ww[t])/(vv[full]**2*F(5,4)**(2*degree))
            require(actual==predicted,'incident bridges retain cosh factors')
            if actual:
                wrong=(bb[s]/ww[s])*(bb[t]/ww[t])/vv[full]**2
                require(actual < wrong, 'dropping incident-bridge factor is rejected')
            checked+=1
            s=(s-1)&block
    # Disjoint-union identity, independently evaluated as a six-vertex graph.
    small,_=ratio_check(base,3,clique(3),(1,)*3,raw=False)
    dis=next(r for r in records if r['name']=='disconnected_triangles')
    require(F(dis['ratio_second_moment'])==F(1,2)+F(small['ratio_second_moment'])/2,'dilution identity')
    require(F(dis['delta'])==F(small['delta'])/2 and F(dis['theta'])==F(small['theta'])/2,'true common-source dilution')
    u32=32*F(4,5)**32
    require(u32<F(1,4) and F(33,32)*F(4,5)<1,'all-size percolation connectivity proof base and monotonicity')
    t=F(3,5); c=(1+t)/(1-t)
    require(t*t/(64*c*c*F(5,4)**4)==F(9,62500),'connected-chain moment lower constant')
    require(48/(t*t*(1-t)**3)==F(6250,3),'defect upper constant')
    require((2*c+c*c)/t==40,'block hitting upper constant')
    family=[]
    for n in (64,80,128):
        m=1 << (n//2)
        lower=F(9*comb(n,n//2),62500*m)
        weak=F(9*m,62500*(n+1))
        require(lower>=weak,'central binomial lower bound')
        family.append({'clique_size':n,'block_count':str(m),'delta_upper':str(F(6250,3*m)),
                       'theta_upper':str(F(1600,m)),'H2_lower':str(lower),
                       'scope':'evaluation of proved bounds, not graph or current enumeration'})
    report={'unit':'Ising 3.3.1','baseline':'5d18557b32d0670bddf6dac2cd4627ec33c070d1',
            'finite_fixture':records,'K6_exact_counterexample':complete,'bridge_cancellations':checked,
            'block_spin_check':[block_spin_check(3,2),block_spin_check(3,3)],
            'percolation_u32':str(u32),'analytic_family_bounds':family,
            'negative_control':['K6 rejects H2<=1, independently of any conjectured contact bound.',
                                'Dropping the incident-bridge cosh factors changes the exact term.',
                                'Large graph bounds are not reported as finite enumerations.'],
            'scope':'Written general proof plus exact finite regression; no critical-lattice counterexample or general contact modulus.',
            'oracle_sha256':ORACLE_SHA256,'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
    print(json.dumps({'models':len(records),'K6_H2':str(h2),'bridge_checks':checked,'output':str(args.output)}))
if __name__=='__main__':main()
