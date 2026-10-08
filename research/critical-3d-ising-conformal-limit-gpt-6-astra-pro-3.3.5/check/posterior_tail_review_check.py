"""Independent exact reviewer calibration of the fixed-order quotient cancellation."""
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import hashlib,json

def add(a,b):
 out=dict(a)
 for k,v in b.items(): out[k]=out.get(k,F(0))+v
 return {k:v for k,v in out.items() if v}
def mul(a,b):
 out={}
 for i,x in a.items():
  for j,y in b.items(): out[i+j]=out.get(i+j,F(0))+x*y
 return {k:v for k,v in out.items() if v}
def scale(a,t): return {k:v*t for k,v in a.items() if v*t}
def hermite(n):
 return {n-2*j:F((-1)**j,2**j*factorial(j)*factorial(n-2*j)) for j in range(n//2+1)} # H_n/n!
N=8
ell=[hermite(2*j) for j in range(N+1)]
n=[hermite(2*r+1) for r in range(N+1)]
quot=[]
for r in range(N+1):
 q=dict(n[r])
 for j in range(1,r+1): q=add(q,scale(mul(ell[j],quot[r-j]),-1))
 quot.append(q)
# Independent tanh ODE f'=1-f^2 rather than division of sinh/cosh.
tanh={1:F(1)}
for k in range(3,2*N+2,2):
 tanh[k]=-sum(tanh.get(j,F(0))*tanh.get(k-1-j,F(0)) for j in range(1,k-1))/k
assert all(quot[r]=={2*r+1:tanh[2*r+1]} for r in range(N+1))
rows=[]
for m in range(1,N+1):
 for k in range(m):
  residual=dict(n[k])
  for r in range(k+1): residual=add(residual,scale(mul(ell[k-r],quot[r]),-1))
  assert residual=={}
 residual=dict(n[m])
 for r in range(m): residual=add(residual,scale(mul(ell[m-r],quot[r]),-1))
 assert residual==quot[m]
 gm=F(factorial(4*m+2),2**(2*m+1)*factorial(2*m+1))
 leading=tanh[2*m+1]**2*gm
 rows.append({'m':m,'Q_m':{str(k):str(v) for k,v in quot[m].items()},'one_spin_error_over_QT_to_m_limit':str(leading)})
assert rows[1]['one_spin_error_over_QT_to_m_limit']=='84/5'
result={'status':'pass','scope':'independent reviewer exact finite cancellation only; not a proof of the fixed threshold or an infinite-volume theorem','cases':N,'method':'Hermite quotient recursion independently compared with the tanh differential-equation recurrence; all lower residual coefficients vanish exactly','script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'rows':rows}
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:result[k] for k in ['status','cases','method']}))
