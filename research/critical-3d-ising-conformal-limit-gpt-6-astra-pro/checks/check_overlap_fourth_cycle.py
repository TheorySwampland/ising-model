"""Exact checks for the overlap fourth-cumulant cycle bounds.

Run: uv run --offline python checks/check_overlap_fourth_cycle.py
Finite checks supplement the written proof; no critical scaling assertion is certified.
"""
from __future__ import annotations
import argparse
from fractions import Fraction as Q
from functools import lru_cache
import hashlib
import itertools as it
import json
from math import prod
from pathlib import Path
from check_polynomial_cumulant_hierarchy import Moments, ising, psd


def matmul(a, b):
    return [[sum((x*y for x,y in zip(row,col)), Q(0)) for col in zip(*b)] for row in a]


def spin_moments(n, edges, ts):
    states=tuple(it.product((-1,1),repeat=n))
    raw=[prod((1+t*x[i]*x[j] for (i,j),t in zip(edges,ts)),start=Q(1)) for x in states]
    z=sum(raw,Q(0)); masses=[p/z for p in raw]
    @lru_cache(None)
    def moment(labels):
        return sum((p*prod(x[i] for i in labels) for x,p in zip(states,masses)),Q(0))
    return moment


def cumulant4_from_output(mom, labels, amplitude):
    n=mom.n
    def a(ls):return tuple(ls.count(i) for i in range(n))
    i,j,k,l=labels
    return mom.out(a(labels),amplitude)-sum((mom.out(a(x),amplitude)*mom.out(a(y),amplitude)
        for x,y in (((i,j),(k,l)),((i,k),(j,l)),((i,l),(j,k)))),Q(0))


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--write-results',type=Path);args=parser.parse_args()
    cases=[(1,(),()),(2,((0,1),),(Q(1,2),)),
           (3,((0,1),(1,2)),(Q(0),Q(3,4))),
           (3,((0,1),(1,2),(2,0)),(Q(1,3),)*3),
           (4,((0,1),(1,2),(2,3),(3,0)),(Q(1,3),)*4),
           (4,((0,1),(1,2),(2,3),(3,0)),(Q(1,5),Q(2,3),Q(1,4),Q(3,4))),
           (4,((0,1),(0,2),(0,3)),(Q(1,2),Q(3,4),Q(1,3))),
           (5,((0,1),(1,2),(2,3),(3,0),(3,4)),(Q(1,4),)*5),
           (6,((0,1),(1,2),(2,3),(3,0),(2,4),(4,5),(5,3)),(Q(1,3),)*7)]
    entries=matrices=noise=replicas=0;samples=[]
    for number,(n,edges,ts) in enumerate(cases):
        m=spin_moments(n,edges,ts);G=[[m((i,j)) for j in range(n)] for i in range(n)]
        C=[[x*x for x in row] for row in G];C2=matmul(C,C)
        trace4=sum((x*x for row in C2 for x in row),Q(0))
        pairs=list(it.product(range(n),repeat=2));K=[];frobenius=Q(0)
        for i,j in pairs:
            row=[]
            for k,l in pairs:
                T=m((i,j,k,l));a=G[i][j]*G[k][l];b=G[i][k]*G[j][l];c=G[i][l]*G[j][k]
                value=T*T-a*a-b*b-c*c
                assert max(a,b,c)<=T<=a+b+c
                assert abs(value)<=2*(a*b+a*c+b*c)
                row.append(value);frobenius+=value*value;entries+=1
            K.append(row)
        assert frobenius<=36*trace4
        v=[Q(1)]*n
        for _ in range(3):v=[sum((C[i][j]*v[j] for j in range(n)),Q(0)) for i in range(n)]
        lower=sum((v[i]*C[i][j]*v[j] for i in range(n) for j in range(n)),Q(0))/sum(x*x for x in v)
        # A lower Rayleigh bound gives a stronger finite test than the true B.
        for sign in (-1,1):
            matrix=[[6*lower*lower*(i==j)+sign*K[i][j] for j in range(n*n)] for i in range(n*n)]
            assert psd(matrix);matrices+=1
        if n<=4:
            table=ising(n,edges,ts,(Q(1),)*n);mom=Moments(table)
            for i,j,k,l in it.product(range(n),repeat=4):
                alpha=tuple((i,j,k,l).count(v) for v in range(n))
                assert mom.m(alpha)==m((i,j,k,l))**2;replicas+=1
                for amplitude in (Q(1,3),Q(2,3)):
                    expected=amplitude**4*K[i*n+j][k*n+l]
                    assert cumulant4_from_output(mom,(i,j,k,l),amplitude)==expected;noise+=1
        samples.append({'vertices':n,'fourth_tensor_norm_squared':str(frobenius),
                        'trace_C4':str(trace4),'ratio_to_trace_bound':str(frobenius/(36*trace4))})
    # Exact finite-volume tests of the conditional three-dimensional kernel bound.
    scale=[]
    for L in (1,2,3):
        pts=list(it.product(range(L),repeat=3))
        C=[[Q(1,(1+max(abs(a-b) for a,b in zip(x,y)))**2) for y in pts] for x in pts]
        C2=matmul(C,C);trace4=sum((v*v for row in C2 for v in row),Q(0))
        assert trace4<=24*1320**2*L**4
        for i,x in enumerate(pts):
            for j,y in enumerate(pts):
                assert C2[i][j]<=Q(1320,1+max(abs(a-b) for a,b in zip(x,y)))
        scale.append({'side':L,'trace_over_L4':str(trace4/L**4)})
    report={'arithmetic':'Exact rational Ising moments, Gaussian moments, PSD elimination and lattice sums.',
            'models':len(cases),'ordered_four_index_bounds':entries,'signed_operator_PSD_certificates':matrices,
            'original_replica_moment_checks':replicas,'Gaussian_output_cumulant_checks':noise,
            'finite_kernel_boxes':len(scale),'samples':samples,'kernel_samples':scale,'all_checks_passed':True,
            'scope':'The written convolution proof supplies all sizes. No pointwise critical exponent or full information bound is inferred.',
            'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'helper_sha256':hashlib.sha256(Path(__file__).with_name('check_polynomial_cumulant_hierarchy.py').read_bytes()).hexdigest()}
    text=json.dumps(report,indent=2)+'\n';print(text,end='')
    if args.write_results:args.write_results.write_text(text)

if __name__=='__main__':main()
