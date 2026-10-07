"""Pinned mixed-commutator calibration, not proof."""
import itertools,json
from pathlib import Path
import numpy as np

def words(n):return np.array(list(itertools.product((-1.,1.),repeat=n)))
def check(n,h,Jmat,pin,label):
 z=words(n+h);logw=np.einsum('bi,ij,bj->b',z,Jmat,z)/2;wt=np.exp(logw-logw.max());wt/=wt.sum();Gfull=z.T@(wt[:,None]*z)
 mask=np.ones(len(z),bool)
 for u,s in pin.items():mask&=z[:,u]==s
 keep=[u for u in range(n) if u not in pin];m=len(keep)
 x=words(m);mu=np.zeros(2**m)
 for row,p in zip(z[mask],wt[mask]):
  j=0
  for u in keep:j=2*j+int(row[u]>0)
  mu[j]+=p
 mu/=mu.sum();sets=[S for k in range(m+1) for S in itertools.combinations(range(m),k)];deg=np.array([len(S) for S in sets]);raw=np.sqrt(mu)[:,None]*np.array([np.prod(x[:,S],1) if S else np.ones(2**m) for S in sets]).T;UU,_=np.linalg.qr(raw);U=[UU[:,deg==i] for i in range(m+1)];A=[]
 for v in range(m):
  av=[np.zeros((1,0))]+[U[i].T@(x[:,v,None]*U[i-1]) for i in range(1,m+1)]+[np.zeros((0,1))];A.append(av)
 worst=(0.,None)
 for i in range(m+1):
  for u in range(m):
   for v in range(u+1,m):
    K=A[u][i+1].T@A[v][i+1]-A[v][i]@A[u][i].T
    guv=float(Gfull[keep[u],keep[v]])
    if guv<1e-12:continue
    ratio=float(np.linalg.norm(K,2))/guv
    if ratio>worst[0]:worst=(ratio,dict(level=i,u=keep[u],v=keep[v],g=guv,norm=float(np.linalg.norm(K,2))))
 return dict(n=n,h=h,pins=pin,label=label,max_ratio=worst[0],witness=worst[1],q=float(np.max(Gfull[:n,:n].sum(1)-1)),min_probability=float(mu.min()))
rng=np.random.default_rng(7613);data=[]
for j in range(50):
 n=6;h=2;J=np.zeros((n+h,n+h));scale=(.1,.3,.8)[j%3]
 for u in range(n+h):
  for v in range(u+1,n+h):
   if rng.random()<.32:J[u,v]=J[v,u]=scale*(.1+rng.random())
 for pin in ({},{0:1},{0:1,1:-1},{0:1,1:1}):data.append(check(n,h,J,pin,j))
Path(__file__).with_name('mixed-commutator-pins-calibration.json').write_text(json.dumps(data,indent=2)+'\n')
print(json.dumps({'models':len(data),'max_ratio':max(r['max_ratio'] for r in data),'weak_max':max(r['max_ratio'] for r in data if r['q']<=.5),'worst':sorted(data,key=lambda r:r['max_ratio'],reverse=True)[:5]},indent=2))
