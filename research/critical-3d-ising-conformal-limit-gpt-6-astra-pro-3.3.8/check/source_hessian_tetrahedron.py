#!/usr/bin/env python3
"""Exact six-label partition check for the exchangeable tetrahedron result.

This is finite algebra verification, not a computation of critical correlations.
Only the standard library is used. No batch-01 implementation is imported.
"""
from fractions import Fraction as F
from itertools import product, permutations
import json
import math
from pathlib import Path


def partition(items):
    if not items:
        yield ()
        return
    first, *rest = items
    for p in partition(rest):
        yield ((first,),) + p
        for i, block in enumerate(p):
            yield p[:i] + ((first,) + block,) + p[i + 1:]


PARTITION = list(partition(list(range(6))))
assert len(PARTITION) == 203
SPIN = list(product((-1, 1), repeat=4))


def moments(g, q, z):
    p = [(1 + g * sum(s[i]*s[j] for i in range(4) for j in range(i+1,4))
          + q * math.prod(s))/16 for s in SPIN]
    assert sum(p) == 1 and min(p) >= 0
    H = [sum(s) for s in SPIN]
    Z = [sum(a*b for a,b in zip(z,s)) for s in SPIN]
    def E(a): return sum(x*y for x,y in zip(p,a))
    A, V = E([a*a for a in Z]), E([a*a for a in H])
    m4, m6 = E([a**4 for a in H]), E([a**6 for a in H])
    K = F(0)
    argument = [Z,Z,H,H,H,H]
    for parts in PARTITION:
        term = F((-1)**(len(parts)-1)*math.factorial(len(parts)-1))
        for block in parts:
            term *= E([math.prod(argument[i][k] for i in block) for k in range(16)])
        K += term
    # Independently obtain the normalized derivative from series arithmetic.
    def add(a,b): return [a[i]+b[i] for i in range(3)]
    def scale(a,b): return [b*x for x in a]
    def mul(a,b): return [sum(a[j]*b[i-j] for j in range(i+1)) for i in range(3)]
    def power(a,n):
        out = [F(1),F(0),F(0)]
        for _ in range(n): out = mul(out,a)
        return out
    def divide(a,b):
        out = []
        for i in range(3): out.append((a[i]-sum(b[j]*out[i-j] for j in range(1,i+1)))/b[0])
        return out
    def mt(n):
        return [F(math.comb(n,k))*E([H[i]**(n-k)*Z[i]**k for i in range(16)]) for k in range(3)]
    v, m4s, m6s = mt(2),mt(4),mt(6)
    c4 = add(scale(power(v,2),3),scale(m4s,-1))
    c6 = add(add(m6s,scale(mul(m4s,v),-15)),scale(power(v,3),30))
    b4 = divide(c4,power(v,2))
    b6 = divide(c6,power(v,3))
    return {'A':A,'V':V,'m4':m4,'m6':m6,'K':K,'C6':c6[0],
            'B4prime':b4[1],'B4second':2*b4[2],
            'B6prime':b6[1],'B6second':2*b6[2],
            'p_zero':E([F(h==0) for h in H])}


def parity_obstruction():
    epsilon = F(1,3)
    spin = list(product((-1,1),repeat=6))
    p = [(1+epsilon*math.prod(s))/64 for s in spin]
    def E(f): return sum(w*f(s) for s,w in zip(spin,p))
    def marked(*marks): return E(lambda s:math.prod(s[i] for i in marks))
    matrices = 0
    for a in range(6):
        for b in range(6):
            for i in range(6):
                for j in range(6):
                    D = (-marked(i,j,a,b)+marked(i,j)*marked(a,b)
                         +marked(i,a)*marked(j,b)+marked(i,b)*marked(j,a))
                    assert D == (2 if a==b==i==j else 0)
            matrices += 1
    def subset_moment(mask):
        if mask==0: return F(1)
        if mask==63: return epsilon
        return F(0)
    for a in range(64):
        for b in range(64):
            assert subset_moment(a^b) >= subset_moment(a)*subset_moment(b)
    argument = [lambda s:s[4]-s[5],lambda s:s[4]-s[5]]+[lambda s:sum(s[:4])]*4
    K = F(0)
    for parts in PARTITION:
        term = F((-1)**(len(parts)-1)*math.factorial(len(parts)-1))
        for block in parts:
            term *= E(lambda s:math.prod(argument[i](s) for i in block))
        K += term
    assert K == -48*epsilon
    return {'epsilon':str(epsilon),'sixth_hessian':str(K),
        'fourth_PSD_matrices_equal_to_independent_spin_case':matrices,
        'GKS_subset_covariance_comparisons':64*64,
        'scope':'six-body interaction, not original pair-Ising; obstruction to deductions from the complete fourth-order family alone'}


def main():
    count = 0
    examples = []
    sources = [(1,-1,0,0),(1,1,-1,-1),(1,2,-3,4),(1,1,1,1),(-2,3,1,0)]
    for k in range(9):
        g = F(k,8)
        low, high = g*g, min(F(1),3*g*g)
        for q in sorted(set([low,(low+high)/2,high])):
            for z in sources:
                a = F(sum(z),4)
                norm = sum((F(x)-a)**2 for x in z)
                r = moments(g,q,z)
                assert r['V'] == 4+12*g
                assert r['m4'] == 40+192*g+24*q
                assert r['m6'] == 544+3072*g+480*q
                assert q-2*g+1 == F(8,3)*r['p_zero']
                c6 = 32*(2+51*g+540*g*g+1620*g**3-(30+135*g)*q)
                P = ((2+21*g)*(q-2*g+1)+6*g*(1-g)*(18*g+1))
                assert r['C6'] == c6
                assert r['K'] == a*a*c6+8*norm*P
                assert r['K'] >= 16*r['A']
                L4 = (1-g)*(1+6*g-3*g*g)+3*(1+g)*(q-g*g)
                L6 = 4*(1-g)*(2+26*g+75*g*g-45*g**3)+20*(2+12*g+9*g*g)*(q-g*g)
                assert r['B4prime'] == r['B6prime'] == 0
                assert r['B4second'] == 64*norm*L4/r['V']**3 >= 0
                assert r['B6second'] == 192*norm*L6/r['V']**4 >= 0
                count += 1
                if (g,q,z) in [(F(0),F(0),sources[0]),(F(1,2),F(1,4),sources[2]),(F(1),F(1),sources[1])]:
                    examples.append({'g':str(g),'q':str(q),'z':list(z),
                                     'value':{key:str(value) for key,value in r.items()}})

    # Check that every permutation of the four marks is a lattice isometry.
    tetra = [(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]
    actions = set()
    for perm in permutations(range(3)):
        for sign in product((-1,1),repeat=3):
            if math.prod(sign) != 1: continue
            image = [tuple(sign[i]*v[perm[i]] for i in range(3)) for v in tetra]
            actions.add(tuple(tetra.index(v) for v in image))
    assert actions == set(permutations(range(4)))

    record = {'status':'PASS','exchangeable_law_and_signed_source_cases':count,
        'partitions_per_sixth_check':len(PARTITION),'tetrahedral_permutation_count':len(actions),
        'examples':examples,'parity_obstruction':parity_obstruction(),
        'scope':'exact rational algebra at sampled feasible g,q; theorem follows from manuscript proof, not sample coverage'}
    out = json.dumps(record,indent=2)+'\n'
    Path(__file__).with_name('source-hessian-tetrahedron-result.json').write_text(out)
    print(out,end='')


if __name__ == '__main__': main()
