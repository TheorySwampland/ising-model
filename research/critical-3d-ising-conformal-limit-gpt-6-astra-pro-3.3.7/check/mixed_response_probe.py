"""Optional stopped exploration, Ising 3.3.7 batch 004.

Explicitly running this file repeats its original scan. It is not part of the
default checker. A numerical absence of a witness does not prove an inequality.
Only source-path portability was changed when archiving; random draw order,
loop order, thresholds and model calculation are the original ones.
"""
from pathlib import Path
import importlib.util
from itertools import combinations_with_replacement, combinations
import numpy as np

p=Path(__file__).with_name('time_response.py')
spec=importlib.util.spec_from_file_location('tr',p); tr=importlib.util.module_from_spec(spec); spec.loader.exec_module(tr)
graphs={
 'star3':(4,[(0,1),(0,2),(0,3)]),
 'star4':(5,[(0,1),(0,2),(0,3),(0,4)]),
 'star5':(6,[(0,1),(0,2),(0,3),(0,4),(0,5)]),
 'double_star':(6,[(0,1),(0,2),(0,3),(1,4),(1,5)]),
 'cube':(8,[(i,j) for i in range(8) for j in range(i+1,8) if (i^j).bit_count()==1]),
}
rng=np.random.default_rng(337004)
times=np.r_[0.,np.geomspace(.001,100,80)]
maximum=(-float('inf'),None); checked=0
for name,(n,edges) in graphs.items():
    samples=[np.full(len(edges),j) for j in (.1,.3,.6,1.2,2.4)]
    samples += [np.exp(rng.uniform(-4,1.5,len(edges))) for _ in range(20 if n<8 else 5)]
    triples=list(combinations_with_replacement(range(n),3))
    for couplings in samples:
        states,mu,rates,flips,lam,vec,sqrtmu=tr.model(n,edges,couplings)
        pair=states.T@(mu[:,None]*states)
        fs=[]
        for i,j,k in triples:
            fs.append(states[:,i]*states[:,j]*states[:,k]-pair[i,j]*states[:,k]-pair[i,k]*states[:,j]-pair[j,k]*states[:,i])
        f=np.array(fs).T
        hf=vec.T@(sqrtmu[:,None]*f)
        hs=vec.T@(sqrtmu[:,None]*states)
        for t in times:
            matrix=(hf.T*np.exp(-lam*t))@hs
            flat=int(matrix.argmax()); val=float(matrix.flat[flat]); ti,vertex=np.unravel_index(flat,matrix.shape)
            checked+=len(triples)*n
            if val>maximum[0]:maximum=(val,dict(graph=name,couplings=couplings.tolist(),triple=triples[ti],future=int(vertex),time=float(t),value=val))
            if val>1e-7:
                print('WITNESS',checked,maximum,flush=True);quit()
    print('DONE',name,checked,maximum,flush=True)
