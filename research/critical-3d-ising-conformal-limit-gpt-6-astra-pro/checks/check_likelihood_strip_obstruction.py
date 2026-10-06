"""Exact likelihood identities and fixed-width strip obstruction checks.

Run: uv run --offline python checks/check_likelihood_strip_obstruction.py --output <path>
All checks use integers and fractions. Large-strip limits are proved in the
manuscript, not inferred from these finite fixtures. No critical claim is tested.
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

PRIOR_SHA = '2d0b3f6733d196918a926bd094652228bedd6c334ece5141dd582c653b930560'
ORACLE_SHA = 'b5a6410041d5229b25a50eff1a87e9673f855a732871e58c455963b5e0362bcc'


def require(ok: bool, message: str) -> None:
    if not ok:
        raise AssertionError(message)


def load_prior():
    path = Path(__file__).with_name('check_partition_ratio_second_moment.py')
    oracle = Path(__file__).with_name('check_separator_contact_signature.py')
    require(hashlib.sha256(path.read_bytes()).hexdigest() == PRIOR_SHA, 'unchanged induced-spin checker')
    require(hashlib.sha256(oracle.read_bytes()).hexdigest() == ORACLE_SHA, 'unchanged raw-current oracle')
    spec = importlib.util.spec_from_file_location('prior_ratio', path)
    require(spec is not None and spec.loader is not None, 'load prior module')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module, module.load_oracle()


def strip(m: int, r: F = F(7)):
    require(m >= 1 and r >= 1, 'finite ferromagnetic strip')
    ee = []
    for j in range(m):
        ee.extend((3*j+i, 3*j+i+1, r.numerator, r.denominator) for i in range(2))
        if j+1 < m:
            ee.extend((3*j+i, 3*(j+1)+i, r.numerator, r.denominator) for i in range(3))
    return tuple(ee)


def likelihood_check(prior, base, n, ee, w, raw: bool):
    z, v, W, B, Q = prior.induced_law(n, ee, w)
    full = (1 << n)-1
    variance = v[full]
    fourth = base.spin_moment(tuple(range(n)), ee, w, 4)
    delta = (3*variance**2-fourth)/(2*variance**2)
    theta = sum(p*q for s,p in Q.items() for t,q in Q.items() if s&t)
    mu = {(s,t):p*q for s,p in Q.items() for t,q in Q.items()}
    nu = {}
    R = {}
    for (s,t), weight in mu.items():
        if not s&t:
            rr = W[full]*W[full^(s|t)]/(W[full^s]*W[full^t])
            require(rr >= 1, 'vacuum partition ratio')
            R[s,t] = rr
            nu[s,t] = weight*rr
    require(sum(nu.values()) == 1-delta, 'switched first moment equals spin deficit')
    excess = theta-delta
    require(excess == sum(mu[k]*(rr-1) for k,rr in R.items()), 'exact augmentation excess')
    l1 = sum(abs(nu.get(k,0)-x) for k,x in mu.items())
    require(l1 == 2*theta-delta, 'unnormalized density exact L1')
    marginal = defaultdict(F)
    for (s,t), mass in nu.items():
        marginal[s] += mass
    for s,p in Q.items():
        require(marginal[s] == p*v[full^s]/variance, 'original deleted-source marginal')
        require(marginal[s] <= p, 'subprobability marginal domination')
    normalized_tv = marginal_tv = None
    if delta < 1:
        normalized = {k:x/(1-delta) for k,x in nu.items()}
        normalized_tv = sum(abs(normalized.get(k,0)-x) for k,x in mu.items())/2
        require(normalized_tv == theta, 'normalized switched pair exact TV')
        qhat = {s:marginal[s]/(1-delta) for s in Q}
        marginal_tv = sum(abs(qhat[s]-Q[s]) for s in Q)/2
        require(marginal_tv <= delta, 'both marginals within delta')
        own_product_tv = sum(abs(normalized.get((s,t),0)-qhat[s]*qhat[t])
                             for s in Q for t in Q)/2
        product_error = 2*marginal_tv-marginal_tv**2
        require(abs(own_product_tv-theta) <= product_error, 'actual marginal product comparison')
    else:
        require(theta == 1 and not nu, 'zero normalization handled separately')
    tails=[]
    weighted_tail_guard=None
    for L in (F(3,2),F(2),F(4),F(10)):
        u=sum(mu[k]*rr for k,rr in R.items() if rr>L)
        vL=sum(mu[k]*rr**2 for k,rr in R.items() if rr<=L)
        require(u <= L*excess/(L-1), 'tail controlled by exact excess')
        require(1-delta-u <= vL <= 1-delta-u+L*excess, 'truncated moment two-sided budget')
        require((1-delta-u)**2 <= (1-theta)*vL, 'truncated Cauchy Schwarz')
        tail_probability=sum(mu[k] for k,rr in R.items() if rr>L)
        if u:
            require(u > tail_probability, 'weighted tail is not ordinary tail probability')
            weighted_tail_guard={'threshold':str(L),'weighted':str(u),'unweighted':str(tail_probability)}
        eps=max(F(0),vL-1)
        require(theta <= 2*delta+2*u+eps, 'retained sufficient condition')
        tails.append({'threshold':str(L),'weighted_tail':str(u),'second_truncation':str(vL)})
    if raw:
        direct,table=prior.oracle_law(base,n,ee,w)
        require(direct == Q, 'induced-spin law versus independent raw currents')
    h2=sum(mu[k]*rr**2 for k,rr in R.items())
    record={'vertices':n,'edges':len(ee),'variance':str(variance),'delta':str(delta),
            'theta':str(theta),'H2':str(h2),'component_records':len(Q),'disjoint_records':len(R),
            'normalized_pair_TV':str(normalized_tv),'marginal_TV':str(marginal_tv),
            'raw_current_checked':raw,'threshold':tails,'weighted_tail_guard':weighted_tail_guard}
    return record,(z,v,W,B,Q,R)


def strip_partition_check(prior,base,m: int,raw: bool):
    n=3*m; ee=strip(m); full=(1 << n)-1; r=F(7)
    t=(r*r-1)/(r*r+1); p=t*t
    rec, arrays=likelihood_check(prior,base,n,ee,(1,)*n,raw)
    z,v,W,B,Q,R=arrays
    partial=F(0); rows=[]
    top=sum(1 << (3*j) for j in range(m))
    selected=[]
    for signs in product((0,1),repeat=m):
        S=top | sum(signs[j] << (3*j+1) for j in range(m))
        T=full^S
        for U in (S,T):
            vertices=tuple(i for i in range(n) if U >> i & 1)
            induced=tuple(e for e in ee if U >> e[0] & 1 and U >> e[1] & 1)
            cc=base.components(vertices,induced,(1 << len(induced))-1)
            require(len(cc) == 1,'every binary split has two connected induced sides')
            require(B[U]/W[U] >= U.bit_count()*p**(U.bit_count()-1),
                    'full-multiplicity Bernoulli spanning lower bound')
        cut=sum(bool((S >> i & 1) != (S >> j & 1)) for i,j,_,_ in ee)
        require(cut == m+sum(signs[j] != signs[j+1] for j in range(m-1)), 'exact cross-edge count')
        require(cut <= 2*m-1, 'uniform cut size')
        rr=W[full]/(W[S]*W[T])
        require(rr == R[S,T] and 1 <= rr <= r**(2*cut), 'retained whole-cover partition ratio')
        exact=Q[S]*Q[T]*rr**2
        canceled=B[S]*B[T]/(W[S]*W[T]*v[full]**2)
        require(exact == canceled,'H2 cancellation on complete two-part partitions')
        lower=F(m*m)*p**(3*m-2)/v[full]**2
        require(exact >= lower,'each term lower bound')
        # For q=39/20, raising positive quantities to the twentieth power
        # checks the fractional-moment lower comparison without roots/floats.
        require(exact**20/rr >= lower**20/r**(2*cut),'39/20 moment term with exact powers')
        partial+=exact
        selected.append((S,T))
        rows.append({'middle_assignment':''.join(map(str,signs)),'cut_edges':cut})
    require(len(set(selected)) == 2**m,'distinct ordered bipartitions; no spurious factor two')
    require(F(rec['H2']) >= partial >= F(2**m*m*m)*p**(3*m-2)/v[full]**2,'exponential family sub-sum')
    degree=max(sum(i==x or j==x for i,j,_,_ in ee) for x in range(n))
    require(degree <= 4,'bounded-degree induced strip')
    coordinates={3*j+i:(j,i,0) for j in range(m) for i in range(3)}
    expected={tuple(sorted((i,j))) for i in range(n) for j in range(i)
              if sum(abs(a-b) for a,b in zip(coordinates[i],coordinates[j]))==1}
    require({tuple(sorted((i,j))) for i,j,_,_ in ee} == expected,'all induced cubic nearest-neighbor edges retained')
    rec['cover_terms']=len(rows);rec['retained_H2_subsum']=str(partial);rec['maximum_degree']=degree
    return rec


def column_moments(m: int,r: F=F(7)):
    states=list(product((-1,1),repeat=3))
    vertical=lambda s:s[0]*s[1]+s[1]*s[2]
    initial={s:[r**vertical(s)*sum(s)**k for k in range(5)] for s in states}
    old=initial
    for _ in range(1,m):
        new={s:[F(0)]*5 for s in states}
        for s in states:
            for t in states:
                weight=r**(sum(x*y for x,y in zip(s,t))+vertical(t))
                for k in range(5):
                    new[t][k]+=weight*sum(F(comb(k,j))*sum(t)**(k-j)*old[s][j] for j in range(k+1))
        old=new
    z=sum(a[0] for a in old.values())
    moments=[sum(a[k] for a in old.values())/z for k in range(5)]
    # Independent exact Doeblin check, retaining finite-volume future messages.
    back=[None]*m;back[-1]={s:F(1) for s in states}
    for i in range(m-2,-1,-1):
        back[i]={s:sum(r**(sum(x*y for x,y in zip(s,t))+vertical(t))*back[i+1][t] for t in states)
                 for s in states}
    eps=r**(-6);count=0
    for i in range(m-1):
        masses={t:r**vertical(t)*back[i+1][t] for t in states};total=sum(masses.values())
        for s in states:
            for t in states:
                actual=r**sum(x*y for x,y in zip(s,t))*masses[t]/back[i][s]
                require(actual >= eps*masses[t]/total,'same minorizing distribution for every previous column')
                count+=1
    return z,moments,count


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,required=True);args=parser.parse_args()
    prior,base=load_prior()
    cases=[('source_extinction',1,(),(1,)),('isolated',3,(),(1,2,1)),
           ('unequal_square',4,((0,1,2,1),(1,2,3,2),(2,3,2,1),(3,0,2,1)),(1,1,2,0)),
           ('hidden_center',4,((0,1,2,1),(0,2,2,1),(0,3,2,1)),(0,1,2,1))]
    records=[]
    for name,n,ee,w in cases:
        rec,_=likelihood_check(prior,base,n,ee,w,True);rec['name']=name;records.append(rec)
    strips=[strip_partition_check(prior,base,m,m<=2) for m in (1,2,3)]
    require(any(r['weighted_tail_guard'] is not None for r in records+strips), 'strict weighted-tail guard exercised')
    require(F(strips[-1]['H2']) > 3, 'exact nine-vertex strip witness H2>3')
    transfer=[];doeblin=0
    for m in (1,2,3,8,16):
        z,moments,count=column_moments(m);doeblin+=count
        require(moments[1]==moments[3]==0,'zero-field odd moments')
        variance=moments[2];delta=(3*variance**2-moments[4])/(2*variance**2)
        require(3*m <= variance <= 36*7**6*m,'uniform all-length variance bounds')
        require(0 <= delta <= min(F(1),F(40824*7**18,m)),'explicit all-length defect bound')
        if m<=3:
            ee=strip(m);n=3*m
            for k in (2,4):
                direct=base.spin_moment(tuple(range(n)),ee,(1,)*n,k)
                require(direct==moments[k],'eight-state transfer vs independent full spin sum')
            old=next(row for row in strips if row['vertices']==n)
            require(F(old['delta'])==delta and F(old['variance'])==variance,'induced/current vs moment transfer')
        transfer.append({'columns':m,'variance':str(variance),'delta':str(delta),
                         'direct_spin_replay':m<=3,'scope':'finite transfer values, not asymptotic inference'})
    t=F(24,25);p=t*t;growth=2*p**3;eps=F(1,7**6)
    require(growth>F(3,2),'H2 exponential base exceeds 3/2')
    require(growth**5>7,'39/20 exponential base exceeds one by exact fifth power')
    require(1-(F(1)-eps) >= 0,'Doeblin parameter range')
    report={'unit':'Ising 3.3.1','baseline':'6a427f00b537682e2eef2cadf3c0a1dd7f38467f',
            'finite_likelihood':records,'strip_fixture':strips,'column_transfer':transfer,
            'Doeblin_entry_checks':doeblin,'analytic_constant':{
                'edge_exp_K':'7','t':str(t),'p':str(p),'Doeblin_epsilon':str(eps),
                'H2_exponential_base':str(growth),'fractional_exponent':'39/20',
                'fractional_base_fifth_power':str(growth**5/7),
                'H2_lower_prefactor':str(eps**2/(1296*p**2)),
                'variance_upper_coefficient':str(36*7**6),
                'delta_upper_coefficient':str(40824*7**18),
                'theta_upper_coefficient':str(6912*7**24)},
            'negative_control':[
                'At delta=1 the switched probability is undefined; no division is made.',
                'Pair TV is theta, even though its two marginal TVs are bounded by delta.',
                'Dropping R from the truncated tail changes the retained identity.',
                'Small-strip fixtures alone are not evidence for the infinite-length limits.'
            ],
            'scope':'Fixed finite-coupling induced width-three strips, not the full critical cubic lattice. General statements use the written proof.',
            'verification':'Exact finite regressions plus analytic self-review, not independent-agent or formal certification.',
            'prior_sha256':PRIOR_SHA,'oracle_sha256':ORACLE_SHA,
            'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
    print(json.dumps({'fixtures':len(records)+len(strips),'Doeblin_checks':doeblin,
                      'strip_cover_terms':sum(r['cover_terms'] for r in strips),'output':str(args.output)}))

if __name__=='__main__':
    main()
