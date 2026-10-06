"""Exact exchangeable source-channel transport and critical-window calibration.

Run: uv run --offline python checks/check_exchangeable_transport_gap.py --output <path>
Finite fixtures use rational tanh(K). Canonical K=1/n limits are analytic.
"""
from __future__ import annotations
import argparse
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import comb
from pathlib import Path
import hashlib
import importlib.util
import json

HASH = '84d95e70b58aa94c241238f4c5f7f0f8c22e296c1c88b9d970881c0540281702'

def need(test, msg):
    if not test:
        raise AssertionError(msg)

def load_prior():
    path = Path(__file__).with_name('check_source_resolved_transport.py')
    need(hashlib.sha256(path.read_bytes()).hexdigest() == HASH, 'immutable prior transport checker')
    spec = importlib.util.spec_from_file_location('prior_resolved', path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod, mod.load_oracle()

def clique(n, t):
    """Binomial spin sums on induced cliques, retaining the original t."""
    W,v,g,m4 = {0:F(1)}, {0:F(0)}, {0:F(0),1:F(0)}, {0:F(0)}
    for s in range(1,n+1):
        e=s*(s-1)//2
        weights=[F(comb(s,j))*(1+t)**(e-j*(s-j))*(1-t)**(j*(s-j)) for j in range(s+1)]
        z=sum(weights)
        v[s]=sum(q*(2*j-s)**2 for j,q in enumerate(weights))/z
        m4[s]=sum(q*(2*j-s)**4 for j,q in enumerate(weights))/z
        W[s]=(z/2**s)**2/(1-t*t)**e
        if s>=2:
            g[s]=(v[s]-s)/(s*(s-1))
    B={}
    for s in range(2,n+1):
        B[s]=W[s]*g[s]-sum(F(comb(s-2,j-2))*B[j]*W[s-j] for j in range(2,s))
        need(B[s]>0,'positive connected two-source weight')
    return W,v,g,m4,B

def marked_law(n,ab,data):
    W,v,g,m4,B=data
    forced=(1<<ab[0])|(1<<ab[1])
    need(ab[0]!=ab[1],'distinct source pair')
    law={s:B[s.bit_count()]*W[n-s.bit_count()]/(W[n]*g[n])
         for s in range(1<<n) if s&forced==forced}
    need(sum(law.values())==1,'entire marked component law')
    return law

def size_mass(n,data):
    W,v,g,m4,B=data
    return [F(comb(n-4,j))*B[j+2]*W[n-j-2]/(W[n]*g[n]) for j in range(n-3)]

def size_cost(alpha):
    m,a=len(alpha)-1,sum(alpha)
    d=max([F(0)]+[sum(alpha[k:])-sum(alpha[:max(0,m-k+1)]) for k in range(m+2)])
    return 1-a+d

def full_count_source(n,g,c):
    V=n*(1+(n-1)*g)
    repeated=F(n)*(1+4*(n-1)*g+3*(n-1)*(2*n-3)*g*g)/(V*V)
    distinct=F(n*(n-1)*(n-2)*(n-3))*g*g/(V*V)
    return repeated+distinct*c,repeated,distinct

def direct_spins(n,t):
    z=m2=m4=F(0);corr=defaultdict(F)
    for spins in product((-1,1),repeat=n):
        wt=F(1)
        for a,b in combinations(range(n),2):
            wt*=1+t*spins[a]*spins[b]
        total=sum(spins);z+=wt;m2+=wt*total**2;m4+=wt*total**4
        for mask in range(1<<n):
            val=1
            for a in range(n):
                if mask>>a&1:
                    val*=spins[a]
            corr[mask]+=wt*val
    return m2/z,m4/z,{s:p/z for s,p in corr.items()}

def raw_law(oracle,n,expK,ab):
    edges=tuple((a,b,expK.numerator,expK.denominator) for a,b in combinations(range(n),2))
    table=oracle.current_table(tuple(range(n)),edges)
    union=oracle.or_convolve(table[(1<<ab[0])^(1<<ab[1])],table[0])
    total=sum(union);law=defaultdict(F)
    for mask,p in enumerate(union):
        if p:
            s=next(c for c in oracle.components(tuple(range(n)),edges,mask) if ab[0] in c)
            law[sum(1<<x for x in s)]+=F(p,total)
    return dict(law)

def symmetric_fixture(prior,oracle,n,t,raw=False):
    data=clique(n,t);W,v,g,m4,B=data
    alpha=size_mass(n,data);cost=size_cost(alpha)
    left,right=marked_law(n,(0,1),data),marked_law(n,(2,3),data)
    direct=prior.minimum_contact(left,right)
    need(cost==direct,'size Hall vs full vertex-set optimal transport')
    if raw:
        expK={F(3,5):F(2),F(5,13):F(3,2)}[t]
        need(raw_law(oracle,n,expK,(0,1))==left,'independent untruncated current law')
    sv,sm4,corr=direct_spins(n,t)
    need(v[n]==sv and m4[n]==sm4,'full-spin vs binomial moments')
    for x in range(2,n):
        need(sum(q for s,q in left.items() if s>>x&1)==g[n],'one-visit formula')
    visits=0
    for x,y in combinations(range(2,n),2):
        need(sum(q for s,q in left.items() if s>>x&1 and s>>y&1)<=2*g[n]**2,'two-visit bound')
        visits+=1
    bad=1-sum(alpha)
    need(2*g[n]-2*g[n]**2<=bad<=2*g[n],'root-hit union bounds')
    need(bad<=cost<=bad+sum(alpha[(n-4)//2+1:]),'synchronous-size coupling')
    if n>=6:
        need(2*g[n]-2*g[n]**2<=cost<=2*g[n]+8*g[n]**2,'small-g squeeze')
    C,repeated,A=full_count_source(n,g[n],cost)
    delta=(3*sv*sv-sm4)/(2*sv*sv)
    ph=(3*g[n]**2-corr[15])/(2*g[n]**2)
    need(repeated+A*ph==delta,'all source labels retained')
    need(0<=C<=delta and 0<=repeated<=F(6,n),'full-source certificate')
    repeated_sum=F(0);count=0
    for a,b,c,d in product(range(n),repeat=4):
        if len({a,b,c,d})==4:
            continue
        G=lambda x,y:F(1) if x==y else g[n]
        mask=(1<<a)^(1<<b)^(1<<c)^(1<<d)
        d4=G(a,b)*G(c,d)+G(a,c)*G(b,d)+G(a,d)*G(b,c)-corr[mask]
        repeated_sum+=d4/(2*sv*sv);count+=1
    need(repeated_sum==repeated,'independent multiplicity enumeration')
    return {'n':n,'tanh_K':str(t),'raw_current_replayed':raw,'component_states_each':len(left),
            'g':str(g[n]),'conditional_cost':str(cost),'conditional_physical':str(ph),
            'delta':str(delta),'C':str(C),'bad_mass':str(bad),'size_mass':[str(x) for x in alpha],
            'two_visit_checks':visits,'repeated_quadruples':count}

def abstract_check(prior):
    count=0
    for m in range(6):
        n=m+4;full=(1<<n)-1
        for seed in range(5):
            weights=[(j+2)*(seed+1)%7+1 for j in range(m+1)]
            denom=sum(weights)+seed+2
            alpha=[F(x,denom) for x in weights];bad=1-sum(alpha)
            left={full:bad};right={full:bad}
            for bits in range(1<<m):
                k=bits.bit_count();mask=bits<<4
                left[3|mask]=alpha[k]/comb(m,k)
                right[12|mask]=alpha[k]/comb(m,k)
            c=prior.minimum_contact(left,right)
            need(c==size_cost(alpha),'abstract full-set vs size flow')
            need(c<=bad+sum(alpha[m//2+1:]),'counter-position upper bound')
            count+=1
    left={3|16:F(1)};right={12|16:F(1)}
    c=prior.minimum_contact(left,right)
    false=size_cost([F(0),F(1),F(0),F(0),F(0)])
    need(c==1 and false==0,'exchangeability cannot be discarded')
    return {'laws':count,'nonexchangeable_contact':str(c),'false_size_only_cost':str(false)}

def rational_sequence(n):
    # K=atanh(1/n), not K=1/n. The analytic proof treats both separately.
    t=F(1,n);data=clique(n,t);W,v,g,m4,B=data
    alpha=size_mass(n,data);c=size_cost(alpha)
    C,rep,A=full_count_source(n,g[n],c)
    delta=(3*v[n]**2-m4[n])/(2*v[n]**2)
    need(2*g[n]-2*g[n]**2<=c<=2*g[n]+8*g[n]**2,'rational critical-window squeeze')
    need(C<=delta and rep<=F(6,n),'rational full-source bounds')
    from decimal import Decimal,localcontext
    def dec(q):
        with localcontext() as ctx:
            ctx.prec=18
            return str(Decimal(q.numerator)/Decimal(q.denominator))
    return {'n':n,'coupling':'atanh(1/n)','delta_display':dec(delta),'C_display':dec(C),
            'C_over_g_display':dec(C/g[n]),'conditional_over_g_display':dec(c/g[n]),
            'exact_checks':True,'scope':'Finite exact evaluation, not proof of a limit.'}

def deletion_check():
    answer=[]
    for n in (12,20,32):
        removed=3 if n==12 else (4 if n==20 else 5)
        m=n-removed
        original=clique(n,F(1,n))
        retuned=clique(m,F(1,m))
        inherited_g=original[2][m]
        retuned_g=retuned[2][m]
        need(inherited_g<retuned_g,'deletion cannot retune the surviving coupling')
        answer.append({'n':n,'removed':removed,'surviving_tanh_K':str(F(1,n)),
            'correlation_ratio':str(inherited_g/original[2][n]),
            'variance_ratio':str(original[1][m]/original[1][n]),
            'incorrect_retuning_ratio':str(retuned_g/original[2][n])})
    return answer

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path,required=True);args=ap.parse_args()
    prior,oracle=load_prior()
    fixtures=[symmetric_fixture(prior,oracle,n,t,raw) for n,t,raw in
              [(4,F(3,5),True),(5,F(5,13),True),(6,F(1,6),False),(7,F(1,7),False),(8,F(1,8),False)]]
    report={'unit':'Ising 3.3.1','fixture':fixtures,'abstract':abstract_check(prior),
            'rational_critical_window':[rational_sequence(n) for n in (8,12,20,32)],
            'deletion':deletion_check(),
            'negative_control':['Exchangeability required for size compression.',
                'Finite K=atanh(1/n) fixtures are not labeled exact K=1/n.',
                'Counter-position transport is not independent physical currents.',
                'Non-Gaussian limits are analytic, not inferred from finite values.'],
            'verification':'Exact finite spin/current and full-set primal-dual transport; no critical lattice certification.',
            'prior_sha256':HASH,'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
    print(json.dumps({'fixtures':len(fixtures),'abstract_laws':report['abstract']['laws'],
                      'rational_sequence':report['rational_critical_window']},indent=2))

if __name__=='__main__':
    main()
