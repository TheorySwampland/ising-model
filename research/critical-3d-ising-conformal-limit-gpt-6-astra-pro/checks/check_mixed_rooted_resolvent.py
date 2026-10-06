"""Exact checks for the mixed-domain rooted Gaussian resolvent bound.

Run with uv run --offline python checks/check_mixed_rooted_resolvent.py.
Spin sums and untruncated mixed-current sums are independent oracles.
The analytic infinite-series/contact bounds require the accompanying proof.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import factorial
from pathlib import Path
import hashlib
import json


def need(condition, message):
    if not condition:
        raise AssertionError(message)


def mm(a, b):
    return [[sum((a[i][k] * b[k][j] for k in range(len(b))), F(0))
             for j in range(len(b[0]))] for i in range(len(a))]


def mv(a, x):
    return [sum((v * z for v, z in zip(row, x)), F(0)) for row in a]


def dot(a, b):
    return sum((v * z for v, z in zip(a, b)), F(0))


def trace(a):
    return sum((a[i][i] for i in range(len(a))), F(0))


def spin_moments(vertices, edges, tangents):
    """All Fourier moments, from integer ferromagnetic spin weights."""
    vertices = tuple(vertices)
    numerators = [0] * (1 << len(vertices))
    for values in product((-1, 1), repeat=len(vertices)):
        spins = dict(zip(vertices, values))
        mass = 1
        for (i, j), t in zip(edges, tangents):
            if i in spins and j in spins:
                mass *= t.denominator + t.numerator * spins[i] * spins[j]
        for mask in range(len(numerators)):
            sign = 1
            for i, value in enumerate(values):
                if mask >> i & 1:
                    sign *= value
            numerators[mask] += mass * sign
    return {frozenset(vertices[i] for i in range(len(vertices)) if mask >> i & 1):
            F(value, numerators[0]) for mask, value in enumerate(numerators)}


def spin_pair(moment, i, j):
    return moment[frozenset((i,)) ^ frozenset((j,))]


def partitions(vertices, occupied_edges):
    parent = {v: v for v in vertices}
    def root(v):
        while parent[v] != v:
            v = parent[v]
        return v
    for i, j in occupied_edges:
        parent[root(i)] = root(j)
    blocks = defaultdict(set)
    for v in vertices:
        blocks[root(v)].add(v)
    return tuple(sorted((frozenset(b) for b in blocks.values()), key=lambda b: tuple(sorted(b))))


def mixed_current_partitions(vertices, domain, edges, tangents):
    """Sum every integer current multiplicity, using parity/support states.

    On an internal edge the five integer weights are proportional to the
    exact even-even empty/present, odd-even, even-odd and odd-odd sums.
    Outside D the first current is zero; second-current support is irrelevant.
    """
    domain = frozenset(domain)
    states = []
    for (i, j), t in zip(edges, tangents):
        n, d = t.numerator, t.denominator
        if i in domain and j in domain:
            options = [(0, 0, False, d*d-n*n), (0, 0, True, n*n),
                       (1, 0, True, n*d), (0, 1, True, n*d),
                       (1, 1, True, n*n)]
        else:
            options = [(0, 0, False, d), (0, 1, False, n)]
        states.append([s for s in options if s[-1]])
    masses = defaultdict(int)
    accepted = 0
    for assignment in product(*states):
        red = blue = 0
        mass = 1
        inside = []
        for (i, j), (r, b, opened, weight) in zip(edges, assignment):
            boundary = (1 << i) ^ (1 << j)
            if r:
                red ^= boundary
            if b:
                blue ^= boundary
            if opened:
                inside.append((i, j))
            mass *= weight
        if red or blue:
            continue
        accepted += 1
        masses[partitions(domain, inside)] += mass
    total = sum(masses.values())
    need(total > 0, 'positive mixed current partition')
    return {blocks: F(mass, total) for blocks, mass in masses.items()}, accepted


def wick_function(cov, index):
    @lru_cache(None)
    def wick(labels):
        if not labels:
            return F(1)
        if len(labels) % 2:
            return F(0)
        first, rest = labels[0], list(labels[1:])
        return sum((cov[index[first]][index[other]] * wick(tuple(sorted(rest[:j]+rest[j+1:])))
                    for j, other in enumerate(rest)), F(0))
    return wick


def matrix_data(domain, root, h, md, mh, degree=3):
    gd = [[spin_pair(md, i, j) for j in domain] for i in domain]
    gh = [[spin_pair(mh, i, j) for j in domain] for i in domain]
    d = [spin_pair(md, root, x) for x in domain]
    b = [spin_pair(mh, root, x) for x in domain]
    # Unweighted similarity of QP avoids square roots in rational arithmetic.
    ghw = [[v*h[j] for j, v in enumerate(row)] for row in gh]
    gdw = [[v*h[j] for j, v in enumerate(row)] for row in gd]
    transfer = mm(ghw, gdw)
    wd = [v*z for v, z in zip(h, d)]
    wb = [v*z for v, z in zip(h, b)]
    a0 = dot(wd, b)
    budget = trace(transfer)
    left_energy = dot(wd, mv(gh, wd))
    right_energy = dot(wb, mv(gd, wb))
    energy = left_energy * right_energy
    need(left_energy <= budget and right_energy <= budget, 'root Schur budgets')
    ck = [a0]
    powers = [transfer]
    vector = b
    for k in range(1, degree+1):
        vector = mv(transfer, vector)
        ck.append(dot(wd, vector))
        if k > 1:
            powers.append(mm(powers[-1], transfer))
        need(ck[k] >= 0, 'positive resolvent coefficient')
        need(ck[k]**2 <= budget**(2*k-1)*energy, 'rooted matrix power estimate')
    determinant = [F(1)]
    for n in range(1, degree+1):
        determinant.append(sum((trace(powers[k-1])*determinant[n-k]
                                for k in range(1, n+1)), F(0))/ (2*n))
    moments = [factorial(2*n+1) * sum((ck[k]*determinant[n-k]
                                     for k in range(n+1)), F(0))
               for n in range(degree+1)]
    need(moments[1] == 3*a0*budget + 6*ck[1], 'cubic expansion')
    return gd, gh, a0, budget, ck, energy, moments


def check_model(name, n, domain, root, edges, tangents, h):
    md = spin_moments(domain, edges, tangents)
    mh = spin_moments(range(n), edges, tangents)
    law, accepted = mixed_current_partitions(range(n), domain, edges, tangents)
    sign_checks = 0
    for mask in range(1 << len(domain)):
        selected = frozenset(domain[i] for i in range(len(domain)) if mask >> i & 1)
        current_moment = sum((mass for blocks, mass in law.items()
                              if all(len(block & selected) % 2 == 0 for block in blocks)), F(0))
        need(current_moment == md[selected]*mh[selected], 'exact mixed component sign law')
        sign_checks += 1
    gd, gh, a0, budget, ck, energy, gaussian_moments = matrix_data(domain, root, h, md, mh)
    index = {x: i for i, x in enumerate(domain)}
    zlaw = defaultdict(F)
    for blocks, mass in law.items():
        block = next(block for block in blocks if root in block)
        zlaw[sum((h[index[x]] for x in block), F(0))] += mass
    zmoments = [sum((mass*z**k for z, mass in zlaw.items()), F(0)) for k in (1,3,5,7)]
    need(zmoments[0] == a0, 'rooted first moment')
    for actual, upper in zip(zmoments, gaussian_moments):
        need(actual <= upper, 'rooted odd moment Gaussian bound')
    wd, wh = wick_function(gd, index), wick_function(gh, index)
    active = [x for x in domain if h[index[x]]]
    wick_checks = 0
    for j, degree in enumerate((1,3,5)):
        exact = F(0)
        for labels in product(active, repeat=degree):
            coefficient = F(1)
            for x in labels:
                coefficient *= h[index[x]]
            ordered = tuple(sorted((root,)+labels))
            exact += coefficient*wd(ordered)*wh(ordered)
        need(exact == gaussian_moments[j], 'independent Gaussian Wick vs resolvent')
        wick_checks += 1
    hit = 1-zlaw.get(F(0), F(0))
    if a0:
        need(a0**2 <= budget, 'first-moment covariance budget')
        need(a0**4 <= hit**2*a0*(3*a0*budget+6*ck[1]), 'cubic contact bound, squared')
    else:
        need(hit == 0, 'zero rooted mass convention')
    if len(domain) == n:
        need(energy <= budget*a0**2, 'same-domain imbalance at most one')
    return {'name':name, 'vertices':n, 'domain':list(domain), 'root':root,
            'accepted_current_states':accepted, 'component_sign_checks':sign_checks,
            'independent_wick_checks':wick_checks, 'A':str(a0), 'B':str(budget),
            'C':str(ck[1]), 'E0':str(energy), 'hit_probability':str(hit),
            'odd_mass_moments':[str(v) for v in zmoments],
            'gaussian_majorants':[str(v) for v in gaussian_moments]}


def run():
    models = [
        ('singleton',1,(0,),0,[],[],[F(1)]),
        ('same_domain_edge',2,(0,1),0,[(0,1)],[F(1,2)],[F(1),F(2)]),
        ('square_three_vertex_domain',4,(0,1,2),0,[(0,1),(1,2),(2,3),(3,0)],
         [F(1,2)]*4,[F(0),F(1),F(2)]),
        ('outside_path_not_allowed',3,(0,2),0,[(0,1),(1,2)],
         [F(1,2)]*2,[F(0),F(1)]),
        ('k4_triangle_domain',4,(0,1,2),0,[(i,j) for i in range(4) for j in range(i+1,4)],
         [F(1,3)]*6,[F(1,2),F(1),F(3,2)]),
        ('rooted_cross_term_guard',6,(0,1,2,3),0,
         [(0,1),(1,2),(2,3),(0,4),(4,3),(1,5),(5,2)],
         [F(1,10),F(1,10),F(1,2)]+[F(9,10)]*4,[F(0),F(1),F(1),F(1)]),
        ('same_domain_square',4,(0,1,2,3),0,[(0,1),(1,2),(2,3),(3,0)],
         [F(1,2)]*4,[F(0),F(1),F(1),F(0)]),
        ('zero_coupling_and_query',3,(0,1),0,[(0,1),(1,2)],
         [F(0),F(2,3)],[F(0),F(0)]),
    ]
    results = [check_model(*model) for model in models]
    guard = next(r for r in results if r['name']=='rooted_cross_term_guard')
    a,b,c=map(F,(guard['A'],guard['B'],guard['C']))
    need(F(109,100)*a*b < c < F(11,10)*a*b, 'exact C <= AB counterexample')
    need(F(guard['E0']) > b*a*a, 'imbalance strictly larger than one')
    outside = next(r for r in results if r['name']=='outside_path_not_allowed')
    need(F(outside['A'])==0, 'outside detour must not create inside connectivity')
    return {'scope':'Exact finite rational regression, not a critical-scale theorem or independent review.',
            'models':results,
            'totals':{key:sum(r[key] for r in results) for key in
                      ('accepted_current_states','component_sign_checks','independent_wick_checks')},
            'cross_term_counterexample':{'C_minus_AB':str(c-a*b),'C_over_AB':str(c/(a*b)),
                                       'rational_bracket':['109/100','11/10']},
            'negative_controls':['C<=AB on nested domains is false',
                                 'outside paths cannot replace paths restricted to D'],
            'guards':['zero source weights','zero couplings','retained isolated roots',
                      'same-domain comparison','untruncated current multiplicities',
                      'repeated labels in Gaussian Wick expansion'],
            'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    result=run()
    text=json.dumps(result,indent=2)+'\n'
    if args.output:
        args.output.parent.mkdir(parents=True,exist_ok=True)
        args.output.write_text(text)
    else:
        print(text,end='')


if __name__=='__main__':
    main()
