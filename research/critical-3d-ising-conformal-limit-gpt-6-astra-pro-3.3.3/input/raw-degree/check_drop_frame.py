"""Numerical calibration of the exact drop frame; not a proof."""
import itertools,json
from pathlib import Path
import numpy as np

def words(n):
    return np.array(list(itertools.product((-1.,1.),repeat=n)))

def check(n,h,edges,J,label):
    y=words(n+h); logw=sum(J*w*y[:,i]*y[:,j] for i,j,w in edges)
    full=np.exp(logw-logw.max());full/=full.sum()
    mu=full.reshape(2**n,2**h).sum(1);x=words(n); W=np.sqrt(mu)
    G=x.T@(mu[:,None]*x); q=float(np.max(np.sum(G-np.eye(n),axis=1)))
    if q>.5+1e-10:return None
    sets=[S for d in range(n+1) for S in itertools.combinations(range(n),d)]
    deg=np.array([len(S) for S in sets])
    M=W[:,None]*np.array([np.prod(x[:,S],axis=1) if S else np.ones(2**n) for S in sets]).T
    U,_=np.linalg.qr(M)
    data=[]
    for i in range(1,n+1):
        Ui=U[:,deg==i]; F=np.zeros((Ui.shape[1],Ui.shape[1]))
        for v in range(n):
            A=Ui.T@M[:,[j for j,S in enumerate(sets) if len(S)==i and v in S]]
            Q,R=np.linalg.qr(A,mode="reduced")
            assert np.linalg.svd(R,compute_uv=False).min()>1e-10
            F+=Q@Q.T
        high=float(np.linalg.eigvalsh(F)[-1]); data.append(dict(degree=i,frame_norm=high,ratio=high/i,one_plus_q=1+q))
    return dict(n=n,h=h,label=label,J=J,q=q,levels=data)

rng=np.random.default_rng(21);rows=[]
for n in range(3,8):
    for J in (.04,.08,.12,.18):
        models=[("star",1,[(i,n,1.) for i in range(n)]),
                ("path",1,[(i,i+1,1.) for i in range(n)]+[(i,n,.4) for i in range(0,n,2)]),
                ("two_hidden",2,[(i,n,1.) for i in range(n)]+[(i,n+1,float(rng.random())) for i in range(n)]+[(n,n+1,1.)])]
        for label,h,edges in models:
            row=check(n,h,edges,J,label)
            if row:rows.append(row)
out=Path(__file__).with_name("drop-frame-calibration.json")
out.write_text(json.dumps(rows,indent=2)+"\n")
print(json.dumps(dict(cases=len(rows),max_ratio=max(t["ratio"] for r in rows for t in r["levels"]),max_over_one_plus_q=max(t["ratio"]/(1+r["q"]) for r in rows for t in r["levels"]))))
