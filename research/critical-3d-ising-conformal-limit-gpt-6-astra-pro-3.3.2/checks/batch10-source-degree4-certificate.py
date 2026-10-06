from fractions import Fraction as F
from itertools import product
from math import prod

T = [F(1,2)] * 3 + [F(9,10)]
d = F(0)
for s in product((-1,1), repeat=4):
    p = prod(1 + t*x for t,x in zip(T,s))
    q = prod(1 - t*x for t,x in zip(T,s))
    d += s[0]*s[1]*s[2]*(p-q)/(p+q)/16
assert d == F(107312,1885609) > 0
print(d)