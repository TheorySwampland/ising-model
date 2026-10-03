"""Exact loop reweighting, output-form comparison and cyclic gap checks.

Run: uv run --offline python checks/check_loop_gap_comparison.py
The imported rational helper and this script are both hashed in the report.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from fractions import Fraction as Q
from pathlib import Path
from check_discrete_bochner import (
    states, mul, spin_law, replica_law, noised, marginal, gram, psd, pair_fibers,
)


def loop_data(n, edges):
    even = []
    for mask in range(1 << len(edges)):
        parity = [0] * n
        weight = Q(1)
        chosen = []
        for k, (i, j, t) in enumerate(edges):
            if mask >> k & 1:
                parity[i] ^= 1
                parity[j] ^= 1
                weight *= 2*t/(1+t*t)
                chosen.append((i, j))
        if not any(parity):
            even.append((chosen, weight))
    xi = sum((w for chosen, w in even), Q(0))
    factors = {x: sum((w for chosen, w in even if all(x[i] == x[j] for i,j in chosen)), Q(0))
               for x in states(n)}
    return xi, factors, len(even)


def corr(p):
    n = len(next(iter(p)))
    return [[sum((w*x[i]*x[j] for x,w in p.items()), Q(0)) for j in range(n)] for i in range(n)]


def difference_psd(a, b, fa=Q(1), fb=Q(1)):
    assert psd([[fa*a[i][j]-fb*b[i][j] for j in range(len(a))] for i in range(len(a))])


def check_model(n, edges, selected):
    spin = spin_law(n, edges)
    actual = replica_law(spin)
    base = spin_law(n, [(i,j,t*t) for i,j,t in edges])
    xi, w, loops = loop_data(n, edges)
    z = sum((base[x]*w[x] for x in base), Q(0))
    assert all(1 <= v <= xi for v in w.values())
    assert all(actual[x] == base[x]*w[x]/z for x in actual)
    c0, c1 = corr(base), corr(actual)
    assert all(c0[i][j] <= c1[i][j] for i in range(n) for j in range(n))
    theta = [Q(1,8) if i % 2 == 0 else Q(1,9) for i in range(len(selected))]
    pa = noised(marginal(actual, selected), theta)
    pb = noised(marginal(base, selected), theta)
    assert all(pb[x]/z <= pa[x] <= xi*pb[x]/z for x in pa)
    lam_up = max((sum(theta[i]*theta[j]*c1[selected[i]][selected[j]] for j in range(len(selected)))
                  for i in range(len(selected))), default=Q(0))
    eps = lam_up/(1-max(theta))**3
    assert eps < 1
    for parity in (0,1):
        ca, ea = gram(pa, parity)
        cb, eb = gram(pb, parity)
        fac = 2 if parity == 0 else 1
        # Three independent form certificates, not numerical eigenvalues.
        difference_psd(ea, eb, Q(1), 1/z)
        difference_psd(cb, ca, xi/z, Q(1))
        difference_psd(ea, ca, Q(1), fac*(1-eps)/xi)
    return len(actual), n*n, 2*len(pa), 6, {
        'vertices': n, 'edges': len(edges), 'observed': len(selected),
        'even_edge_subsets': loops, 'Xi': str(xi), 'Lambda_upper': str(lam_up),
        'even_gap_lower': str(2*(1-eps)/xi),
    }


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--write-results',type=Path)
    args=ap.parse_args()
    sq=[(0,1),(1,2),(2,3),(3,0)]
    ds=sq+[(2,4),(4,5),(5,3)]
    cube=[(i,j) for i in range(8) for j in range(i+1,8) if (i^j).bit_count()==1]
    cases=[
        (2, [(0,1,Q(1,2))], [0,1]),
        (3, [(0,1,Q(1,3)),(1,2,Q(1,3)),(2,0,Q(1,3))], [0,1,2]),
        (4, [(i,j,Q(1,4)) for i,j in sq], [0,1,2,3]),
        (4, [(i,j,Q(1,3)) for i,j in sq], [0,1,2,3]),
        (5, [(i,j,Q(1,3)) for i,j in sq]+[(0,4,Q(99,100))], [0,1,2,3,4]),
        (6, [(i,j,Q(1,3)) for i,j in sq]+[(0,4,Q(3,4)),(4,5,Q(2,3))], [0,2,4,5]),
        (6, [(i,j,Q(1,3)) for i,j in ds], [0,1,2,3,4,5]),
        (6, [(i,j,Q(1,3)) for i,j in ds], [0,2,4]),
        (4, [(i,j,Q(1,2)) for i in range(4) for j in range(i+1,4)], [0,1,2,3]),
        (8, [(i,j,Q(1,4)) for i,j in cube], [0,1,2,3]),
        (3, [(0,1,Q(0)),(1,2,Q(1,2)),(2,0,Q(1,3))], [0,1,2]),
    ]
    totals=[0,0,0,0]
    examples=[]
    for n,edges,selected in cases:
        *counts, record=check_model(n,edges,selected)
        totals=[a+b for a,b in zip(totals,counts)]
        examples.append(record)
    # The exact loop budget ignores every bridge, regardless of its strength.
    expected_single=1+Q(3,5)**4
    assert all(Q(examples[i]['Xi'])==expected_single for i in (3,4,5))
    xi_double=1+2*Q(3,5)**4+Q(3,5)**6
    assert xi_double==Q(20404,15625)==Q(examples[6]['Xi'])
    gap=Q(46,27)/xi_double
    assert gap==Q(359375,275454)>1
    # Sharp tree covariance domination already fails at punctured binary fields.
    t,theta=Q(1,4),Q(1,4)
    spin=spin_law(4,[(i,j,t) for i,j in sq])
    overlap=replica_law(spin)
    actual=noised(overlap,[theta]*4)
    a,b=Q(4624,66049),Q(1024,66049)
    q=theta*theta
    predicted=(a-2*q*a*b+q*(b-b*b)+q*q*a*b)/(1+q*a)**2
    candidate=None
    for mass,law,xs in pair_fibers(actual,0,1):
        if all(x[2]==x[3]==1 for x in xs.values()):
            m=sum((u*w for (u,v),w in law.items()),Q(0))
            z=sum((v*w for (u,v),w in law.items()),Q(0))
            r=sum((u*v*w for (u,v),w in law.items()),Q(0))
            candidate=(r-m*z)/q
    assert candidate==predicted>a
    assert b-b*b-2*a*a-2*a*b>0 and b-a*a>0
    # A PSD witness verifies the actual even gap is still healthy on that square.
    ca,ea=gram(actual,0)
    eps=q*(1+2*a+b)/(1-theta)**3
    xi=1+(2*t/(1+t*t))**4
    difference_psd(ea,ca,Q(1),2*(1-eps)/xi)
    report={
        'arithmetic':'fractions.Fraction; independent replica and even-subgraph enumeration',
        'models':len(cases),'exact_overlap_density_atoms':totals[0],
        'entrywise_base_correlation_checks':totals[1],
        'output_density_bounds':totals[2],'full_parity_form_certificates':totals[3],
        'examples':examples,
        'bridge_invariance_cases':3,
        'shared_edge_squares':{'Xi':str(xi_double),'Lambda_limit':'1/16','even_gap_lower':str(gap)},
        'punctured_square_guard':{'t':str(t),'theta':str(theta),'zero_field_covariance':str(a),
            'punctured_covariance':str(predicted),'positive_gap':str(predicted-a),
            'leading_amplification_coefficient':str(b-b*b-2*a*a-2*a*b),
            'actual_even_gap_lower':str(2*(1-eps)/xi)},
        'all_checks_passed':True,
        'scope':'Finite exact checks. The total loop budget is not volume-uniform on critical cubic boxes.',
        'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'helper_sha256':hashlib.sha256(Path(__file__).with_name('check_discrete_bochner.py').read_bytes()).hexdigest(),
    }
    text=json.dumps(report,indent=2)+'\n'
    print(text,end='')
    if args.write_results:
        args.write_results.parent.mkdir(parents=True,exist_ok=True)
        args.write_results.write_text(text)


if __name__=='__main__':
    main()
