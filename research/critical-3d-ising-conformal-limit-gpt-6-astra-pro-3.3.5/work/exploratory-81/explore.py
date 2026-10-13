"""Exploratory floating-point diagnostic, not an accepted proof.

Full-source complete double-current component law is reconstructed from the
accepted polarized covariance identity by Laurent coefficients. For T containing
root k, b[T] = 2 Z_T(2J) (G_T(2J) w)_k
              - sum_{C proper subset T, k in C} b[C] Z_{T-C}(2J).
Then Q_k(C)=b[C] Z_{V-C}(J)^2 /(Z_V(J)^2 F_k).
Finite spin sums evaluate Z and G. Every original source coordinate is retained.
No binary-parity approximation or finite-current cutoff is made. Arithmetic
rounding remains, so a putative counterexample needs separate certification.
"""
import json, itertools, time
from pathlib import Path
import numpy as np

def subset_spins(n):
    out=[]
    for m in range(1<<n):
        ids=[i for i in range(n) if m>>i&1]
        s=np.zeros((1<<len(ids),n))
        if ids:s[:,ids]=np.array(list(itertools.product([-1.,1.],repeat=len(ids))))
        out.append(s)
    return out

def solve(J,w,spins):
    n=len(w); full=(1<<n)-1
    z=np.empty((2,full+1));g=np.empty((2,full+1,n,n))
    for m,s in enumerate(spins):
        e=np.einsum('bi,ij,bj->b',s,J,s)/2
        for d in range(2):
            wt=np.exp((d+1)*e);z[d,m]=wt.sum()
            g[d,m]=(s.T*wt)@s/z[d,m]
    F=g[0,full]@w; qs=np.zeros((n,full+1));
    for k in range(n):
        b=np.zeros(full+1)
        for t in range(1,full+1):
            if not(t>>k&1):continue
            val=2*z[1,t]*(g[1,t]@w)[k]
            c=(t-1)&t
            while c:
                if c>>k&1:val-=b[c]*z[1,t^c]
                c=(c-1)&t
            b[t]=val
            qs[k,t]=val*z[0,full^t]**2/(z[0,full]**2*F[k])
    B=np.array([g[0,full]-g[0,full^c] for c in range(full+1)])
    return z,g,qs,B

def diagnostic(seed=33580,trials=240,n=6):
    rng=np.random.default_rng(seed);spins=subset_spins(n);worst=None
    masserr=0.;negativeprob=0.;covcheck=0.
    for a in range(trials):
        J=np.triu(rng.uniform(.04,1.05,(n,n))*(rng.random((n,n))<.65),1)
        # Retain a connected cycle, with additional random chords.
        for i in range(n):
            j=(i+1)%n;lo,hi=sorted((i,j));J[lo,hi]=rng.uniform(.03,.85)
        J+=J.T
        w=np.exp(rng.uniform(-5,2,n))
        if a%3==0:w[:]=.002;w[a%n]=1.
        z,g,Q,B=solve(J,w,spins)
        masserr=max(masserr,float(np.max(abs(Q.sum(1)-1))))
        negativeprob=min(negativeprob,float(Q.min()))
        # Independent all-real-field covariance identity at one random h.
        h=rng.normal(0,.7,n);s=spins[-1];wt=np.exp(np.einsum('bi,ij,bj->b',s,J,s)/2+s@h)
        prob=wt/wt.sum();mu=prob@s;cov=(s.T*prob)@s-np.outer(mu,mu)
        zeta=[]
        for c,sc in enumerate(spins):
            zeta.append(float(np.exp(np.einsum('bi,ij,bj->b',sc,J,sc)/2+sc@h).sum()/z[0,c]))
        F=g[0,-1]@w;rv=np.array(zeta)[np.arange(1<<n)^((1<<n)-1)]/zeta[-1]
        covcheck=max(covcheck,float(np.max(abs(F*(Q@(rv**2))-cov@w))))
        for k in range(n):
            for i in range(n):
                for j in range(i,n):
                    M=np.einsum('c,c,cab->ab',Q[k],B[:,i,j],B)
                    eig,v=np.linalg.eigh(M);scale=max(1e-12,float(np.trace(M)))
                    ratio=float(eig[0]/scale)
                    if worst is None or ratio<worst['relative_minimum']:
                        worst={'trial':a,'root':k,'mark':[i,j],'relative_minimum':ratio,
                               'eigenvalue':float(eig[0]),'trace':float(np.trace(M)),
                               'vector':v[:,0].tolist(),'J':J.tolist(),'w':w.tolist()}
        if worst['relative_minimum']< -1e-7:break
    return {'status':'EXPLORATORY_FLOATING_POINT_NOT_PROOF','seed':seed,'trials_completed':a+1,
            'n':n,'maximum_Q_mass_error':masserr,'minimum_Q':negativeprob,
            'maximum_random_field_covariance_identity_error':covcheck,'worst':worst}

if __name__=='__main__':
    result=diagnostic();p=Path(__file__).with_name('diagnostic-result.json')
    p.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
