"""Optional stopped exploration, Ising 3.3.7 batch 004.

Explicitly running this file repeats its original scan. It is not part of the
default checker. A numerical absence of a witness does not prove an inequality.
Only source-path portability was changed when archiving; random draw order,
loop order, thresholds and model calculation are the original ones.
"""
from itertools import product, combinations
import numpy as np
rng=np.random.default_rng(337004)
graphs={
 'cube':(8,[(i,j) for i in range(8) for j in range(i+1,8) if (i^j).bit_count()==1]),
 'complete5':(5,list(combinations(range(5),2))),
 'complete6':(6,list(combinations(range(6),2))),
 'octahedron':(6,[(i,j) for i,j in combinations(range(6),2) if i//2!=j//2]),
 'ladder6':(12,[(i,i+1) for i in range(5)]+[(i,i+1) for i in range(6,11)]+[(i,i+6) for i in range(6)]),
}
maximum=(0,None);checked=0
for name,(n,edges) in graphs.items():
 states=np.array(list(product((-1,1),repeat=n)),float)
 pairs=list(combinations(range(n),2));pairf=np.array([states[:,i]*states[:,j] for i,j in pairs]).T
 edgef=np.array([states[:,i]*states[:,j] for i,j in edges]).T
 for rep in range(200):
  couplings=np.exp(rng.uniform(-5,2,len(edges)))
  js=np.zeros((n,n))
  for (i,j),b in zip(edges,couplings):js[i,j]=js[j,i]=b
  logw=edgef@couplings;raw=np.exp(logw-logw.max());mu=raw/raw.sum()
  m=np.tanh(states@js);vi=1-m*m
  cov=vi.T@(mu[:,None]*pairf)-(mu@vi)[:,None]*(mu@pairf)[None,:]
  ix=np.unravel_index(cov.argmax(),cov.shape);val=float(cov[ix]);checked+=cov.size
  if val>maximum[0]:maximum=(val,dict(graph=name,edges=edges,couplings=couplings.tolist(),site=int(ix[0]),pair=pairs[ix[1]],cov_v_pair=val))
  if val>1e-8:
   print('WITNESS',checked,maximum,flush=True);quit()
 print('DONE',name,checked,maximum,flush=True)
