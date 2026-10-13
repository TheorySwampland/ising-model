"""Finite floating-point field probe. No proof or certified counterexample."""
import json
from pathlib import Path
import numpy as np
from explore import subset_spins,solve

def run():
    n=7;trials=120;seed=33581;rng=np.random.default_rng(seed)
    spins=subset_spins(n);full=(1<<n)-1;largest=None;maxmass=0.;negative=0.
    for trial in range(trials):
        J=np.zeros((n,n))
        for i in range(n):J[i,(i+1)%n]=rng.uniform(.03,.9)
        J=np.maximum(J,J.T)
        for i in range(n):
            for j in range(i+2,n):
                if rng.random()<.3:J[i,j]=J[j,i]=rng.uniform(.03,.8)
        w=np.exp(rng.uniform(-5,2,n))
        if trial%3==0:w[:]=.001;w[trial%n]=1.
        z,g,Q,B=solve(J,w,spins)
        maxmass=max(maxmass,float(np.max(abs(Q.sum(1)-1))));negative=min(negative,float(Q.min()))
        zero=np.einsum('kc,cij->kij',Q,B)
        energies=[np.einsum('bi,ij,bj->b',s,J,s)/2 for s in spins]
        for fieldno in range(25):
            scale=[.15,.4,1.,2.,4.][fieldno%5];h=rng.normal(0,scale,n)
            # Include opposing fields on hubs with the remainder weak.
            if fieldno>=20:
                h[:]=rng.normal(0,.05,n);i,j=rng.choice(n,2,replace=False)
                h[i]=scale;h[j]=-scale
            zet=np.array([np.exp(e+s@h).sum()/z[0,m] for m,(e,s) in enumerate(zip(energies,spins))])
            r=zet[np.arange(1<<n)^full]/zet[full]
            field=np.einsum('kc,c,cij->kij',Q,r*r,B)
            ratios=np.where(zero>1e-10,field/np.maximum(zero,1e-300),0)
            index=np.unravel_index(np.argmax(ratios),ratios.shape);value=float(ratios[index])
            if largest is None or value>largest['ratio']:
                largest={'ratio':value,'trial':trial,'fieldno':fieldno,'indices':[int(v) for v in index],
                         'zero_mark':float(zero[index]),'field_mark':float(field[index]),
                         'h':h.tolist(),'J':J.tolist(),'w':w.tolist()}
            if value>1+1e-6:
                return {'status':'UNVERIFIED_NUMERICAL_CANDIDATE','seed':seed,'n':n,'trials_completed':trial+1,
                        'maximum_Q_mass_error':maxmass,'minimum_Q':negative,'largest':largest}
    return {'status':'NO_COUNTEREXAMPLE_IN_FINITE_FLOATING_POINT_PROBE_NOT_PROOF','seed':seed,'n':n,
            'trials_completed':trials,'fields_per_model':25,'maximum_Q_mass_error':maxmass,'minimum_Q':negative,'largest':largest}

if __name__=='__main__':
    result=run();Path(__file__).with_name('global-field-result.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
