#!/usr/bin/env python3
"""Exact original-law linear-overlap checks, reusing the frozen RL fixtures.

The two-dimensional last calibration is sharp only for the abstract operator
constraints. No claim is made that an Ising model realizes that calibration.
"""
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path
import json
from replica_recovery_ceiling_batch20 import spin_law

COUNT = defaultdict(int)


def dot(x, y):
    return sum(a*b for a,b in zip(x,y))


def quad(a, matrix):
    return sum(a[i]*a[j]*matrix[i][j] for i in range(len(a)) for j in range(len(a)))


def positive_pivots(matrix, strict=False):
    a = [row[:] for row in matrix]
    for k in range(len(a)):
        pivot = a[k][k]
        assert pivot >= 0 and (not strict or pivot > 0)
        if not pivot:
            assert all(a[k][j] == 0 for j in range(k,len(a)))
            COUNT['zero_semidefinite_pivots'] += 1
            continue
        for i in range(k+1,len(a)):
            for j in range(i,len(a)):
                a[i][j] -= a[i][k]*a[k][j]/pivot
                a[j][i] = a[i][j]
        COUNT['positive_pivots'] += 1


def solve_spd(matrix, rhs):
    positive_pivots(matrix, strict=True)
    a, b = [row[:] for row in matrix], list(rhs)
    for k in range(len(a)):
        for i in range(k+1,len(a)):
            factor = a[i][k]/a[k][k]
            for j in range(k,len(a)):
                a[i][j] -= factor*a[k][j]
            b[i] -= factor*b[k]
    x = [F(0)]*len(a)
    for i in reversed(range(len(a))):
        x[i] = (b[i]-dot(a[i][i+1:],x[i+1:]))/a[i][i]
    return x


def one_source(n, edges, w):
    law = [(s,p,dot(w,s)) for s,p in spin_law(n,edges)]
    c = sum(p*x*x for s,p,x in law)
    fourth = sum(p*x**4 for s,p,x in law)
    delta = (3*c*c-fourth)/(2*c*c)
    g = [[sum(p*s[i]*s[j] for s,p,x in law) for j in range(n)] for i in range(n)]
    h = [sum(p*x*s[i] for s,p,x in law) for i in range(n)]
    m = [[sum(p*x*x*s[i]*s[j] for s,p,x in law) for j in range(n)] for i in range(n)]
    q = [[c*g[i][j]+2*h[i]*h[j]-m[i][j] for j in range(n)] for i in range(n)]
    b = [[g[i][j]*m[i][j]/c for j in range(n)] for i in range(n)]
    k = [x*x/c for x in h]
    direct_b = [[F(0) for j in range(n)] for i in range(n)]
    direct_k = [F(0)]*n
    for s,p,x in law:
        for t,r,y in law:
            overlap = [s[i]*t[i] for i in range(n)]
            mass, signed = p*r*(x*x+y*y)/(2*c), p*r*x*y/c
            for i in range(n):
                direct_k[i] += signed*overlap[i]
                for j in range(n):
                    direct_b[i][j] += mass*overlap[i]*overlap[j]
            COUNT['replica_atoms'] += 1
    assert direct_b == b and direct_k == k
    positive_pivots(q)
    positive_pivots([[m[i][j]-h[i]*h[j] for j in range(n)] for i in range(n)])
    optimal = solve_spd(b,k)
    theta_opt = dot(k,optimal)
    assert quad(optimal,b) == theta_opt
    assert 0 < theta_opt <= (1+delta)/(3-delta)
    balanced = [w[i]/h[i] if h[i] else F(0) for i in range(n)]
    observers = [balanced, optimal, [F((-1)**i,i+1) for i in range(n)]]
    for index,a in enumerate(observers):
        signal, response = dot(a,k), quad(a,b)
        e = sum(a[i]*a[j]*g[i][j]**2 for i in range(n) for j in range(n))
        jterm = sum(a[i]*a[j]*h[i]*h[j]*g[i][j]/c for i in range(n) for j in range(n))
        f = sum(a[i]*a[j]*g[i][j]*q[i][j]/c for i in range(n) for j in range(n))
        z2, perp = jterm-signal*signal, e-2*jterm+signal*signal
        assert z2 >= 0 and perp >= 0
        assert response == e+2*jterm-f == 3*signal*signal+4*z2+perp-f
        assert response*(1+delta) >= (3-delta)*signal*signal
        if index == 0:
            assert signal == jterm == 1 and e >= 1
            assert response >= 3-2*delta
            support = [i for i in range(n) if w[i] > 0]
            transition = {(i,j):g[i][j]*w[j]/h[i] for i in support for j in support}
            assert all(sum(transition[i,j] for j in support) == 1 for i in support)
            assert all(w[i]*h[i]*transition[i,j] == w[j]*h[j]*transition[j,i]
                       for i in support for j in support)
            assert e == sum(transition[i,j]*transition[j,i] for i in support for j in support)
            assert e <= sum(balanced)
        COUNT['observer_gram_and_bound'] += 1
    COUNT['sources'] += 1
    return {'w':list(map(str,w)), 'delta':str(delta), 'theta_opt':str(theta_opt),
            'theta_balanced':str(1/quad(balanced,b)),
            'upper_all_linear':str((1+delta)/(3-delta))}


def abstract_calibration():
    cases = []
    for t in (F(0),F(1,3),F(1,2),F(1),F(2)):
        delta, off = 2*t*t/(1+2*t*t), 2*t/(1+2*t*t)
        a = 3-2*delta
        w = [[a,off],[off,delta]]
        positive_pivots([[a-1,off],[off,delta]])
        positive_pivots([[3-a,-off],[-off,1-delta]])
        z, bb = -off/(1+delta), (a-1)/(1+delta)
        matrix = [[F(1),z],[z,bb]]
        square = [[sum(matrix[i][k]*matrix[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
        response = sum(w[i][j]*square[j][i] for i in range(2) for j in range(2))
        assert response == (3-delta)/(1+delta)
        cases.append({'delta':str(delta),'minimum_response':str(response)})
    return cases


def main():
    here = Path(__file__).parent
    fixtures = json.loads((here/'replica_recovery_ceiling_batch20_result.json').read_text())['case']
    cases = []
    for case in fixtures:
        edges = [(u,v,F(t)) for u,v,t in case['edges_tanh']]
        sources = [one_source(case['vertices'],edges,list(map(F,s['source']))) for s in case['sources']]
        cases.append({'name':case['name'],'sources':sources})
    abstract = abstract_calibration()
    result = {'status':'PASS','arithmetic':'exact Fraction; original tilted replica law and rational SPD solve',
              'graph_count':len(cases),'count':dict(COUNT),'case':cases,'abstract_operator_calibration':abstract,
              'scope':'Finite diagnostic only. Abstract sharpness is not an Ising realization or critical recovery claim.'}
    target = here/'linear_overlap_schur_batch20_result.json'
    target.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'status':'PASS','graph_count':len(cases),'count':dict(COUNT),'output':str(target)}))


if __name__ == '__main__':
    main()
