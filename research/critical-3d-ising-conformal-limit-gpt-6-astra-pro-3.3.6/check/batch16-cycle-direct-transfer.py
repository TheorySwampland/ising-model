from fractions import Fraction as Q
from math import factorial
n=256;t=Q(31,32)
def add(a,b):return [x+y for x,y in zip(a,b)]
def mul(a,b):return [sum(a[i]*b[k-i] for i in range(k+1)) for k in range(5)]
def matmul(A,B):return [[add(mul(A[i][0],B[0][j]),mul(A[i][1],B[1][j])) for j in range(2)] for i in range(2)]
zero=[Q(0)]*5
T=[[[ (1+t)*Q(1,factorial(j)) for j in range(5)],[1-t]+[Q(0)]*4],[[1-t]+[Q(0)]*4,[(1+t)*Q((-1)**j,factorial(j)) for j in range(5)]]]
M=[[[Q(1)]+[Q(0)]*4,zero],[zero,[Q(1)]+[Q(0)]*4]]
for _ in range(n):M=matmul(M,T)
Z=add(M[0][0],M[1][1]);C=2*Z[2]/Z[0];M4=24*Z[4]/Z[0]
k=(1-t**n)/(1+t**n);q=1-k*k;beta=q/2
G=[(t**j+t**(n-j))/(1+t**n) for j in range(n)]
F=sum(G);sc=sum(x*x for x in G);D=n*F**3;E=n*F**4/sc;K=(3*C*C-M4)/2;R=2*K-E-D
d=(1-t)/(1+t);a=n*d;z=d*d
Kcb=(a*(3-z)/(2*k**3)-Q(3,2)*q*a*a/k**4)*F**4
Ecb=2*a/(k*(1+z)+q*a)*F**4
N=q*(3*k*k-a*k**3-3*q*a*a)+z*(k*k*(1+q)-4*k*q*a)-k*k*z*z
assert C==n*F and K==Kcb and E==Ecb
assert R/F**4==a*N/(k**4*(k*(1+z)+q*a))
assert R<0 and K>0
print('Certified negative original finite Ising remainder')
for label,x in [('K',K),('D0',D),('E',E),('R',R),('R_over_K',R/K),('retained_ratio',(E+D)/K),('R_unit_response',R/F**4),('N',N),('q',q)]:
 print(label,float(x))
print('n',n,'t',t,'source all 1','physical H0F=k>0','direct transfer fourth derivative verified','constant overlap mode inverse verified')
