"""Optional stopped exploration, Ising 3.3.7 batch 004.

Explicitly running this file repeats its original scan. It is not part of the
default checker. A numerical absence of a witness does not prove an inequality.
Only source-path portability was changed when archiving; random draw order,
loop order, thresholds and model calculation are the original ones.
"""
from pathlib import Path
exec(Path(__file__).with_name('mixed_response_probe.py').read_text().split('maximum=(-float')[0])
maximum=(-float('inf'),None);checked=0
for name,(n,edges) in graphs.items():
  samples=[np.full(len(edges),j) for j in (.1,.3,.6,1.2,2.4)]
  samples += [np.exp(rng.uniform(-4,1.5,len(edges))) for _ in range(30 if n<8 else 5)]
  triples=list(combinations_with_replacement(range(n),3))
  for couplings in samples:
    states,mu,rates,flips,lam,vec,sqrtmu=tr.model(n,edges,couplings)
    pair=states.T@(mu[:,None]*states)
    fs=[]
    for i,j,k in triples:
      fs.append(states[:,i]*states[:,j]*states[:,k]-pair[i,j]*states[:,k]-pair[i,k]*states[:,j]-pair[j,k]*states[:,i])
    hf=np.array(fs)*mu[None,:]
    for rep in range(10):
      f=states.copy();seq=[]
      for step in range(50):
        vertex=int(rng.integers(n));seq.append(vertex)
        f=f+rates[:,vertex,None]*(f[flips[:,vertex]]-f)
        matrix=hf@f
        flat=int(matrix.argmax());val=float(matrix.flat[flat]);ti,future=np.unravel_index(flat,matrix.shape)
        checked+=len(triples)*n
        if val>maximum[0]:maximum=(val,dict(graph=name,couplings=couplings.tolist(),triple=triples[ti],future=int(future),update_sequence=seq.copy(),value=val))
        if val>1e-7:
          print('WITNESS',checked,maximum,flush=True);quit()
  print('DONE',name,checked,maximum,flush=True)
