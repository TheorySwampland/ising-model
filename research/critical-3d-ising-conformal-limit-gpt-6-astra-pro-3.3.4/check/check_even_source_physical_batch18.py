"""Exact physical-spin regression, independent of the flow/coset representations."""
from itertools import combinations, product
from random import Random
import json


def moments(n, edge_tangent):
    weights = []
    for bits in range(1 << n):
        w = 1
        for i, j, numerator, denominator in edge_tangent:
            w *= denominator + numerator * (1 if ((bits >> i) ^ (bits >> j)) & 1 == 0 else -1)
        weights.append(w)
    transform = weights[:]
    h = 1
    while h < len(transform):
        for start in range(0, len(transform), 2*h):
            for i in range(start, start+h):
                a, b = transform[i], transform[i+h]
                transform[i], transform[i+h] = a+b, a-b
        h *= 2
    return transform


def test():
    rng = Random(180018)
    edges = list(combinations(range(6), 2))
    parameters = []
    for k in range(32):
        sample=[]
        for u,v in edges:
            den=rng.randrange(2, 12)
            num=den-1 if k==0 else (0 if k==1 else rng.randrange(den))
            sample.append((u,v,num,den))
        parameters.append(sample)
    checks=zeros=0
    for e in parameters:
        z=moments(6,e)
        def pair(a,b): return z[(1<<a)^(1<<b)]
        def fourth(a,b,c,d):
            return (pair(a,b)*pair(c,d)+pair(a,c)*pair(b,d)+pair(a,d)*pair(b,c)
                    -z[(1<<a)^(1<<b)^(1<<c)^(1<<d)]*z[0])
        for x,y,b,c,d in product(range(6),repeat=5):
            numerator=z[0]*fourth(y,b,c,d)-pair(x,y)*fourth(x,b,c,d)
            if numerator < 0:
                raise AssertionError((e,(x,y,b,c,d),numerator))
            checks+=1
            zeros+=numerator==0
    return {'sample_graphs':32,'couplings':'rational tanh J in [0,1), fixed deterministic seed 180018',
            'all_mark_tuples_per_graph':6**5,'physical_inequalities_checked':checks,
            'zeros':zeros,'negative':0,'role':'regression only; not the all-coupling proof'}

if __name__=='__main__':
    print(json.dumps(test(),indent=2))
