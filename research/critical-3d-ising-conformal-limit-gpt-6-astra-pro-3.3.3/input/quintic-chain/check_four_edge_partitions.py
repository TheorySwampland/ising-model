"""Exact finite expansion check only; not a proof of uniform analytic bounds."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json

def word(path):
    names={}
    return ''.join(names.setdefault(i,chr(97+len(names))) for i in path)

patterns={word(p) for p in product(range(5),repeat=5)
          if all(p[j]!=p[j+1] for j in range(4))}
expected={
    'abcde':'k4',
    **dict.fromkeys(('abacd','abcad','abcbd','abcda','abcdb','abcdc'),'k2b2'),
    **dict.fromkeys(('ababc','abcbc'),'kb3'),
    **dict.fromkeys(('abaca','abacb','abcab','abcac','abcba'),'b2sq'),
    'ababa':'b4',
}
assert patterns==set(expected)
n=5
pi=[F(1,7),F(2,9),F(3,11),F(4,13),F(5,17)]
target=[F(i+1,i+3) for i in range(n)]
C=[[F(0) if i==j else F(1+(i+j)%3,40) for j in range(n)] for i in range(n)]
total=F(0)
for bits in product((0,1),repeat=n):
    mass=F(1)
    for i,b in enumerate(bits): mass*=pi[i] if b else 1-pi[i]
    v=[sum(C[i][j]*target[j]*bits[j] for j in range(n)) if bits[i] else F(0) for i in range(n)]
    u=[sum(C[i][j]*v[j]*bits[j] for j in range(n)) if bits[i] else F(0) for i in range(n)]
    total+=mass*sum(x*x for x in u)
partition={p:F(0) for p in patterns}
for path in product(range(n),repeat=5):
    if any(path[j]==path[j+1] for j in range(4)): continue
    a=target[path[0]]*target[path[-1]]
    for j in range(4): a*=C[path[j]][path[j+1]]
    for i in set(path): a*=pi[i]
    partition[word(path)]+=a
assert sum(partition.values())==total
out={
    'scope':'Exact equality-pattern enumeration and rational Bernoulli expansion; no spectral or Ising extrapolation.',
    'patterns':[{ 'pattern':p,'bound_type':expected[p],'exact_mass':str(partition[p])} for p in sorted(patterns)],
    'number_of_patterns':len(patterns),
    'direct_mask_expectation':str(total),
    'partition_sum':str(sum(partition.values())),
    'equal':True,
    'matrix_row_max':str(max(sum(row) for row in C)),
}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'patterns':len(patterns),'equal':True,'exact_expectation':str(total)}))
