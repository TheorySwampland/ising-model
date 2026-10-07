"""Finite numerical calibration, no theorem."""
import itertools,json
from pathlib import Path
import numpy as np

def words(n): return np.array(list(itertools.product((-1.,1.),repeat=n)))
def check(n,h,edges,J,label):
 y=words(n+h);z=sum(J*w*y[:,i]*y[:,j] for i,j,w in edges);p=np.exp(z-z.max());p/=p.sum();mu=p.reshape(2**n,2**h).sum(1);x=words(n)
 G=x.T@(mu[:,None]*x);q=float(np.max(G.sum(1)-1))
 sets=[S for k in range(n+1) for S in itertools.combinations(range(n),k)];degree=np.array([len(S) for S in sets]);M=np.sqrt(mu)[:,None]*np.array([np.prod(x[:,S],1) if S else np.ones(2**n) for S in sets]).T;U,_=np.linalg.qr(M);U=[U[:,degree==i] for i in range(n+1)];A=[[np.empty((0,0)) for i in range(n+2)] for v in range(n)]
 for v in range(n):
  A[v][0]=np.zeros((1,0));A[v][-1]=np.zeros((0,1))
  for i in range(1,n+1):A[v][i]=U[i].T@(x[:,v,None]*U[i-1])
 rows=[]
 for i in range(n+1):
  Ks=[]
  for u in range(n):
   for v in range(u+1,n):
    K=A[u][i+1].T@A[v][i+1]-A[v][i]@A[u][i].T
    norm=float(np.linalg.norm(K,2));rows.append(dict(i=i,u=u,v=v,norm=norm,G=float(G[u,v]),ratio=norm/G[u,v] if G[u,v]>1e-14 else None))
 return dict(n=n,h=h,J=J,label=label,q=q,max_ratio=max(t['ratio'] or 0 for t in rows),rows=rows)
rng=np.random.default_rng(83);data=[]
for n in range(3,7):
 for J in (.04,.12,.3):
  models=[('path',0,[(i,i+1,1.) for i in range(n-1)]),('star',1,[(i,n,1.) for i in range(n)]),('two_hidden',2,[(i,n,1.) for i in range(n)]+[(i,n+1,float(rng.random())) for i in range(n)]+[(n,n+1,1.)]),('random',1,[(i,j,float(rng.random())) for i in range(n+1) for j in range(i+1,n+1) if rng.random()<.5])]
  for label,h,edges in models:data.append(check(n,h,edges,J,label))
Path(__file__).with_name('mixed-commutator-calibration.json').write_text(json.dumps(data,indent=2)+'\n')
print(json.dumps({'models':len(data),'max_ratio':max(r['max_ratio'] for r in data),'max_ratio_q_le_half':max(r['max_ratio'] for r in data if r['q']<=.5),'worst':sorted([{k:r[k] for k in ('n','h','J','label','q','max_ratio')} for r in data],key=lambda r:r['max_ratio'],reverse=True)[:6]},indent=2))
