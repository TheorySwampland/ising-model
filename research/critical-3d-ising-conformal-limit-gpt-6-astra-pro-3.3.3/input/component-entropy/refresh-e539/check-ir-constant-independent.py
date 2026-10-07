from math import comb
from fractions import Fraction
from hashlib import sha256
N=1024
numer=0;den=1
for n in range(N+1):
 c=1;s=0
 for j in range(n+1):
  s+=c*c*comb(2*j,j)
  if j<n:c=c*(n-j)//(j+1)
 term=comb(2*n,n)*s
 if n: numer*=36;den*=36
 numer+=term
assert numer*500 < 751*den
b=Fraction(13,50)
assert 5**100*b**99*(1-b*b)**400<1
assert Fraction(751,500)+Fraction(1023,17920)==Fraction(698471,448000)<Fraction(39,25)
print('finite_sum_strict_pass',True)
print('numerator_sha256',sha256(str(numer).encode()).hexdigest())
print('denominator', '36^1024')
print('q_gap_rational_pass',True)
