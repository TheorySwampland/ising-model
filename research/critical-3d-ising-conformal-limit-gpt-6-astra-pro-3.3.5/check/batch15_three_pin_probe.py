from itertools import product, combinations
from pathlib import Path
import json
import numpy as np

rng = np.random.default_rng(15008)
n = 8
spins = np.array(list(product((-1.,1.), repeat=n)))
triples = list(combinations(range(1,n),3))
choices = np.array([.1,1/3,.5,2/3,.8])
cube = [(i,j) for i in range(n) for j in range(i+1,n) if (i^j) in (1,2,4)]
bipartite = [(i,j) for i in range(4) for j in range(4,8)]
dense = list(combinations(range(n),2))
records = []
best = None
worst_b = None
for family,edges,count in [('cube',cube,200),('bipartite',bipartite,200),('general',dense,300)]:
    max_h=-float('inf')
    min_h=float('inf')
    for rep in range(count):
        ts = choices[rng.integers(len(choices),size=len(edges))]
        if family=='general':
            ts = ts*(rng.random(len(edges))<.5)
        weights = np.ones(len(spins))
        for (i,j),t in zip(edges,ts):
            weights *= 1+t*spins[:,i]*spins[:,j]
        weights /= weights.sum()
        G=spins.T@(weights[:,None]*spins)
        F=G[0]
        for T in triples:
            indices=list(T)
            GT=G[np.ix_(indices,indices)]
            prod3=spins[:,indices].prod(axis=1)
            tv=spins[:,indices].T@(weights*prod3)
            b=np.linalg.solve(GT,F[indices])
            rho=1-tv@np.linalg.solve(GT,tv)
            h=float(weights@(spins[:,0]*prod3)-b@tv)
            max_h=max(max_h,h)
            min_h=min(min_h,h)
            datum=dict(family=family,rep=rep,edges=edges,t=ts.tolist(),triple=T,h=h,rho=float(rho),b=b.tolist(),cubic_coefficient=h/rho)
            if best is None or h>best['h']:
                best=datum
            if worst_b is None or min(b)<min(worst_b['b']):
                worst_b=datum
    records.append(dict(family=family,graphs=count,triples_per_graph=len(triples),max_h=max_h,min_h=min_h))
out=dict(seed=15008,scope='Exploratory floating finite-graph scan; no critical-model conclusion and no exact sign certificate yet.',records=records,maximum_h_record=best,minimum_regression_record=worst_b)
Path('/workspace/scratch/1b6c58997101/batch15-three-pin-probe.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
