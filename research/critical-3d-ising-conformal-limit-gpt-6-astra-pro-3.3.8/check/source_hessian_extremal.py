#!/usr/bin/env python3
"""Targeted finite-graph search; no positive output is proof of an inequality."""
from itertools import combinations, product
import json
from pathlib import Path
import time

import numpy as np
from scipy.linalg import eigh
from scipy.optimize import differential_evolution


def search(n, seed=380802):
    spin = np.array(list(product((-1., 1.), repeat=n)))
    edge = list(combinations(range(n), 2))
    pair = np.array([spin[:, i] * spin[:, j] for i,j in edge]).T
    calls = 0
    best = [float('inf'), None]

    def objective(v):
        nonlocal calls
        calls += 1
        weight = pair @ v[:len(edge)]
        p = np.exp(weight-weight.max()); p /= p.sum()
        h = np.exp(v[len(edge):])
        H = spin @ h
        H /= np.sqrt(p @ H**2)
        G = (spin.T * p) @ spin
        m2, m4 = p @ H**2, p @ H**4
        a = (p*H) @ spin
        b = (p*H**3) @ spin
        A2 = (spin.T * (p*H**2)) @ spin
        A4 = (spin.T * (p*H**4)) @ spin
        M = A4-6*m2*A2-4*(np.outer(a,b)+np.outer(b,a))-m4*G+6*m2*m2*G+24*m2*np.outer(a,a)
        value = float(eigh(M, G, subset_by_index=(0,0))[0][0])
        if value < best[0]: best[:] = [value, v.tolist()]
        return value

    start = time.perf_counter()
    result = differential_evolution(objective, [(0., 1.2)]*len(edge)+[(-2.,2.)]*n,
        seed=seed, maxiter=300, popsize=10, tol=1e-8, polish=True, workers=1)
    return {'n':n,'seed':seed,'evaluations':calls,'edge_order':edge,
        'coupling_bounds':[0.,1.2],'log_positive_source_bounds':[-2.,2.],
        'least_generalized_eigenvalue':best[0],'argmin':best[1],
        'elapsed_seconds':time.perf_counter()-start,
        'scope':'targeted finite-graph numerical minimization; no absence-of-counterexample certificate'}


if __name__ == '__main__':
    result = {'record':[search(4),search(5)]}
    path = Path(__file__).with_name('source-hessian-extremal-result.json')
    path.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
