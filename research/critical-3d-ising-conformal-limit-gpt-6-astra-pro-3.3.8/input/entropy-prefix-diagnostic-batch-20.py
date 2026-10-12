"""Finite enumerative diagnostic only; not a theorem certificate."""
import itertools
import numpy as np

rng = np.random.default_rng(981744)
best_ratio = (0.0, None)
best_clue = (0.0, None)
for trial in range(500):
    n = 7
    spins = np.asarray(list(itertools.product((-1., 1.), repeat=n)))
    candidate = list(itertools.combinations(range(n), 2))
    edge_ids = rng.choice(len(candidate), size=rng.integers(7, 13), replace=False)
    edges = [candidate[k] for k in edge_ids]
    coupling = rng.uniform(.05, .85, len(edges))
    k_ids = rng.choice(len(edges), size=rng.integers(1, min(5,len(edges)-1)), replace=False)
    outside = [i for i in range(len(edges)) if i not in k_ids]
    m = int(rng.integers(1, min(5,len(outside)+1)))
    query = rng.choice(outside, size=m, replace=False)
    energy = sum(j*spins[:,x]*spins[:,y] for j,(x,y) in zip(coupling,edges))
    lower_energy = energy - sum(coupling[i]*spins[:,edges[i][0]]*spins[:,edges[i][1]] for i in k_ids)
    pu = np.exp(energy-energy.max()); pu /= pu.sum()
    pl = np.exp(lower_energy-lower_energy.max()); pl /= pl.sum()
    gu = spins.T @ (pu[:,None]*spins)
    gl = spins.T @ (pl[:,None]*spins)
    shift = -gl.copy()
    opened = [(1-np.exp(-2*coupling[i]))*(spins[:,edges[i][0]]==spins[:,edges[i][1]]) for i in query]
    for bits in itertools.product((0,1), repeat=m):
        lik = np.ones(len(pu))
        for bit,op in zip(bits,opened): lik *= op if bit else 1-op
        zl=(pl*lik).sum(); zu=(pu*lik).sum()
        shift += zu*(spins.T @ ((pl*lik/zl)[:,None]*spins))
    pins = sorted({v for i in query for v in edges[i]})
    ids = ((spins[:,pins]>0)*(1<<np.arange(len(pins)))).sum(axis=1)
    clue = np.zeros((n,n))
    for ident in np.unique(ids):
        take = ids==ident
        mass=pu[take].sum()
        means=(pu[take,None]*spins[take]).sum(axis=0)/mass
        clue += mass*np.outer(means,means)
    weights = rng.exponential(size=(100,n))
    weights *= rng.random((100,n))<.6
    weights = np.vstack([weights,np.eye(n),np.ones(n)])
    for w in weights:
        fm=(gu@w).max()
        if fm==0: continue
        response = w@shift@w
        response_clue = w@clue@w
        ratio = response/(m*fm*fm)
        cratio = response/response_clue if response_clue>1e-10 and response>1e-10 else 0
        data = dict(trial=trial,edges=edges,J=coupling.tolist(),K=k_ids.tolist(),query=query.tolist(),w=w.tolist(),response=float(response),clue=float(response_clue),Fm=float(fm))
        if ratio>best_ratio[0]: best_ratio=(float(ratio),data)
        if cratio>best_clue[0]: best_clue=(float(cratio),data)
print('DIAGNOSTIC ONLY: max R/(m Fmax^2):',best_ratio)
print('DIAGNOSTIC ONLY: max R/upper-spin-clue:',best_clue)
