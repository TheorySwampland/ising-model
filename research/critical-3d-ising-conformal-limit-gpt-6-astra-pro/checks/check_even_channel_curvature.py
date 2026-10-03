"""Exact regression checks for the even-channel curvature criterion.

Run: uv run --offline python checks/check_even_channel_curvature.py
Use --write-results output/even-channel-curvature-checks.json to store a report.
The analytic Poincare/channel theorem is proved in the note, not by these tests.
"""
from __future__ import annotations
import argparse
import hashlib
import itertools
import json
import random
from fractions import Fraction as Q
from pathlib import Path

from check_terminal_compression import ising, states, moment, add


def original_table(p, weights):
    table = {}
    values = {x: sum((a*b for a,b in zip(weights,x)),Q(0))**2 for x in p}
    for x,px in p.items():
        for y,py in p.items():
            r=tuple(a*b for a,b in zip(x,y))
            add(table,r,px*py,px*py*values[x])
    return table,values


def reduce_table(table, selected):
    out={}
    for x,(p,h) in table.items():
        add(out,tuple(x[i] for i in selected),p,h)
    return out


def tilt(table, u):
    out={}
    for x,(p,h) in table.items():
        factor=Q(1)
        for xi,ui in zip(x,u):
            factor*=1+xi*ui
        out[x]=(p*factor,h*factor)
    z=sum((p for p,h in out.values()),Q(0))
    if not z: raise ValueError('Tilt has zero mass.')
    return {x:(p/z,h/z) for x,(p,h) in out.items()}


def response(table):
    n=len(next(iter(table)))
    mean=sum((h for p,h in table.values()),Q(0))
    m=[sum((p*x[i] for x,(p,h) in table.items()),Q(0)) for i in range(n)]
    fx=[sum((h*x[i] for x,(p,h) in table.items()),Q(0)) for i in range(n)]
    c=[fx[i]-mean*m[i] for i in range(n)]
    cov=[[sum((p*x[i]*x[j] for x,(p,h) in table.items()),Q(0))-m[i]*m[j]
          for j in range(n)] for i in range(n)]
    hess=[[sum((h*x[i]*x[j] for x,(p,h) in table.items()),Q(0))
           -mean*sum((p*x[i]*x[j] for x,(p,h) in table.items()),Q(0))
           -fx[i]*m[j]-fx[j]*m[i]+2*mean*m[i]*m[j]
          for j in range(n)] for i in range(n)]
    # Exact backward filtering equation: 1/2 Delta f + m dot grad f = 0.
    assert sum((hess[i][i] for i in range(n)),Q(0))/2+sum((a*b for a,b in zip(m,c)),Q(0))==0
    return mean,m,c,cov,hess


def hermite_coefficient(table):
    n=len(next(iter(table)));mean=sum((h for p,h in table.values()),Q(0))
    k=[[sum(((h-mean*p)*x[i]*x[j] for x,(p,h) in table.items()),Q(0))
        for j in range(n)] for i in range(n)]
    assert all(k[i][i]==0 for i in range(n))
    # Independent standard Gaussian fourth moments, with the means removed.
    direct=Q(0)
    for i,j,a,b in itertools.product(range(n),repeat=4):
        wick=int(i==a and j==b)+int(i==b and j==a)
        direct+=k[i][j]*k[a][b]*wick/4
    coefficient=sum((v*v for row in k for v in row),Q(0))/2
    assert direct==coefficient
    return k,coefficient


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--write-results',type=Path);args=ap.parse_args()
    rng=random.Random(20261003)
    graphs=[
        (1,[],[],[Q(2)],True),
        (2,[(0,1)],[Q(1,2)],[Q(1),Q(2)],True),
        (4,[(0,1),(1,2),(2,3)],[Q(0),Q(1,2),Q(3,4)],[Q(1),Q(0),Q(2),Q(1)],True),
        (5,[(0,1),(0,2),(0,3),(0,4)],[Q(1,3)]*4,[Q(1),Q(2),Q(0),Q(1),Q(3)],True),
        (6,[(0,1),(1,2),(1,3),(3,4),(3,5)],[Q(1,3),Q(4,5),Q(1,2),Q(0),Q(3,4)],
         [Q(1),Q(0),Q(3),Q(2),Q(1),Q(1)],True),
        (3,[(0,1),(1,2),(2,0)],[Q(1,4)]*3,[Q(2),Q(1),Q(1)],False),
        (4,[(0,1),(1,2),(2,3),(3,0)],[Q(1,5)]*4,[Q(1)]*4,False),
        (6,[(0,1),(1,2),(3,4),(4,5),(0,3),(1,4),(2,5)],[Q(1,3)]*7,
         [Q(1),Q(2),Q(0),Q(1),Q(3),Q(1)],False),
    ]
    counts={'original_replica_table_models':0,'selected_source_and_hermite_checks':0,
            'posterior_filtering_and_parity_checks':0,'tree_marginal_identities':0,
            'tree_field_entrywise_comparisons':0,'finite_defect_bounds':0,
            'generic_symmetric_prior_checks':0,'gaussian_even_benchmarks':0}
    bound_samples=[]
    field_choices=[Q(-4,5),Q(-1,3),Q(0),Q(1,2),Q(3,4)]
    for n,edges,t,w,is_tree in graphs:
        p=ising(n,edges,t);table,h=original_table(p,w);counts['original_replica_table_models']+=1
        if is_tree:
            squared=ising(n,edges,[a*a for a in t])
            assert all(table[x][0]==squared[x] for x in table)
            counts['tree_marginal_identities']+=1
        V=sum((p[x]*h[x] for x in p),Q(0));D4=3*V*V-sum((p[x]*h[x]**2 for x in p),Q(0))
        assert D4>=0
        F=[sum((p[x]*sum((wi*xi for wi,xi in zip(w,x)),Q(0))*x[i] for x in p),Q(0)) for i in range(n)]
        for selected in dict.fromkeys([tuple(range(n)),tuple(range(0,n,2)),(0,)]):
            tab=reduce_table(table,selected);d=len(selected)
            base=response(tab);K,coefficient=hermite_coefficient(tab)
            for i,vi in enumerate(selected):
                for j,vj in enumerate(selected):
                    g=moment(p,(vi,vj))
                    source_cov=sum((p[x]*(h[x]-V)*x[vi]*x[vj] for x in p),Q(0))
                    assert K[i][j]==g*source_cov
                    assert base[3][i][j]==g*g
            assert all(base[2][i]==0 for i in range(d))
            counts['selected_source_and_hermite_checks']+=1
            B_row=max(sum(row,Q(0)) for row in base[3]);A=sum((F[i]**4 for i in selected),Q(0))
            assert A<=B_row*V*V
            L=B_row if is_tree else Q(d)
            bound=A*A/(128*L*L*V*V)
            assert D4>=bound
            counts['finite_defect_bounds']+=1
            if len(selected)==n:
                bound_samples.append({'n':n,'tree':is_tree,'L':str(L),'defect':str(D4),'lower_bound':str(bound)})
            for trial in range(12):
                u=tuple(rng.choice(field_choices) for _ in selected)
                plus=response(tilt(tab,u));minus=response(tilt(tab,tuple(-v for v in u)))
                assert plus[0]==minus[0]
                assert plus[1]==[-v for v in minus[1]]
                assert plus[2]==[-v for v in minus[2]]
                assert plus[3]==minus[3]
                assert plus[4]==minus[4]
                # Hess U_s=I-s C_h: trace/coordinate checks are rational.
                s=Q(1,10*d)
                hess=[[Q(int(i==j))-s*plus[3][i][j] for j in range(d)] for i in range(d)]
                assert sum(hess[i][i] for i in range(d))>=d-s*d
                counts['posterior_filtering_and_parity_checks']+=1
                if is_tree:
                    assert all(0<=plus[3][i][j]<=base[3][i][j] for i in range(d) for j in range(d))
                    counts['tree_field_entrywise_comparisons']+=1
    # Even non-Ising laws and arbitrary signed even target masses.
    for n in (2,3,4):
        xs=list(states(n))
        for _ in range(5):
            raw={};target={}
            for x in xs:
                if x in raw: continue
                neg=tuple(-a for a in x);mass=Q(rng.randrange(1,20));value=Q(rng.randrange(-7,8),3)
                raw[x]=raw[neg]=mass;target[x]=target[neg]=value
            z=sum(raw.values(),Q(0));tab={x:(raw[x]/z,raw[x]*target[x]/z) for x in xs}
            u=tuple(rng.choice(field_choices) for _ in range(n))
            a=response(tilt(tab,u));b=response(tilt(tab,tuple(-v for v in u)))
            assert a[0]==b[0] and a[2]==[-v for v in b[2]]
            hermite_coefficient(tab);counts['generic_symmetric_prior_checks']+=1
    # Gaussian scalar benchmark: exact information ratio for the even target X^2.
    # It lies below x^2 <= x^2 exp(2(1-x)) for 0<=x<=1.
    for x in (Q(0),Q(1,100),Q(1,5),Q(1,2),Q(1)):
        ratio=(x/(1+x))**2
        assert ratio<=x*x
        counts['gaussian_even_benchmarks']+=1
    # Entrywise DSS cannot be transferred from an Ising spin law to its overlap law.
    p=ising(4,[(0,1),(1,2),(2,3),(3,0)],[Q(1,5)]*4)
    tab,_=original_table(p,[Q(1)]*4)
    c0=response(tab)[3][0][1]
    ch=response(tilt(tab,(Q(0),Q(0),Q(1,2),Q(1,2))))[3][0][1]
    assert c0==Q(4225,97969) and ch==Q(6847580025,156896002201)
    assert ch-c0==Q(7964958170000,15370944439629769)>0
    report={'arithmetic':'Exact Fraction enumeration; no Gaussian quadrature, Monte Carlo, or numerical eigenvalue acceptance.',
            **counts,'finite_defect_samples':bound_samples,
            'cyclic_overlap_DSS_guard':{'t':'1/5','tanh_fields':['0','0','1/2','1/2'],
                                       'zero_field_covariance_01':str(c0),'tilted_covariance_01':str(ch),
                                       'increase':str(ch-c0),
                                       'scope':'Entrywise domination fails. This does not refute an operator-norm bound.'},
            'all_checks_passed':True,
            'scope':'Exact checks of finite identities and guards. The global/local analytic theorems rely on their written Poincare and filtering proofs; no critical-cubic curvature bound is certified.',
            'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'helper_sha256':hashlib.sha256(Path(__file__).with_name('check_terminal_compression.py').read_bytes()).hexdigest()}
    text=json.dumps(report,indent=2)+'\n';print(text,end='')
    if args.write_results:
        args.write_results.parent.mkdir(parents=True,exist_ok=True);args.write_results.write_text(text)


if __name__=='__main__': main()
