"""Diagnostic only: original-component one-coordinate curvature on increasing marks.

This new scratch program does not modify any frozen artifact. It loads only the
class definition from the frozen FiniteModel file, never its __main__ block.
Floating-point current recursion and min-cut results are not proof certificates.
"""
from pathlib import Path
import runpy, json, itertools
import numpy as np
from collections import deque

BASE = Path('/workspace/scratch/d781838df207/actual_average_research')
FiniteModel = runpy.run_path(str(BASE/'mass_curl_cycle_probe.py'),
                            run_name='library_only')['FiniteModel']

def arrays(model, fields):
    ns = 1 << model.n
    zz = np.empty((len(fields), ns))
    means = np.empty((len(fields), ns, model.n))
    for mask in model.masks:
        ww = np.exp(fields @ model.sigma[mask].T) * model.prior[mask][None, :]
        zz[:, mask] = ww.sum(axis=1)
        means[:, mask, :] = ww @ model.sigma[mask] / zz[:, mask, None]
    comp = [model.full ^ c for c in model.masks]
    rr = (zz[:, comp]/zz[:, model.full, None])**2
    delta = means[:, model.full, None, :] - means[:, comp, :]
    inc = np.array([[bool(c & (1 << i)) for i in range(model.n)] for c in model.masks])
    g = model.Q[None, :, :, None] * rr[:, None, :, None] * (
        inc[None, None, :, :] - delta[:, None, :, :]**2)
    return rr, delta, g

def min_upset(coeff, n, k):
    masks = [c for c in range(1 << n) if c & (1 << k)]
    # Maximize sum(-coeff) over an upward-closed set, by maximum closure.
    scale = max(float(np.abs(coeff).sum()), 1e-200)
    b = -coeff/scale
    src, sink = 1 << n, (1 << n) + 1
    graph = [[] for _ in range((1 << n) + 2)]
    def add(a, z, cap):
        forward = [z, len(graph[z]), cap]
        backward = [a, len(graph[a]), 0.0]
        graph[a].append(forward)
        graph[z].append(backward)
    for c in masks:
        if b[c] > 0:
            add(src, c, float(b[c]))
        elif b[c] < 0:
            add(c, sink, float(-b[c]))
        for j in range(n):
            if not (c & (1 << j)):
                add(c, c | (1 << j), 10.0)
    # Dinic flow with scaled floating capacities. Any reported negative is
    # additionally checked by directly summing a verified upward-closed set.
    eps = 1e-14
    while True:
        level = [-1]*len(graph)
        level[src] = 0
        queue = deque([src])
        while queue:
            a = queue.popleft()
            for z, _, cap in graph[a]:
                if cap > eps and level[z] < 0:
                    level[z] = level[a] + 1
                    queue.append(z)
        if level[sink] < 0:
            break
        cursor = [0]*len(graph)
        def push(a, amount):
            if a == sink:
                return amount
            while cursor[a] < len(graph[a]):
                edge = graph[a][cursor[a]]
                z, reverse, cap = edge
                if cap > eps and level[z] == level[a]+1:
                    sent = push(z, min(amount,cap))
                    if sent > eps:
                        edge[2] -= sent
                        graph[z][reverse][2] += sent
                        return sent
                cursor[a] += 1
            return 0.0
        while push(src,10.0) > eps:
            pass
    side = {src}
    queue = deque([src])
    while queue:
        a = queue.popleft()
        for z, _, cap in graph[a]:
            if cap > eps and z not in side:
                side.add(z)
                queue.append(z)
    upset = sorted(c for c in masks if c in side)
    assert all((c | (1 << j)) in side for c in upset for j in range(n))
    actual = float(coeff[upset].sum())
    return actual, upset, scale

def main():
    rng = np.random.default_rng(71300421)
    data = []
    worst = None
    tested = 0
    for n in (4, 5, 6, 7):
        for case in range(6):
            J = np.zeros((n,n))
            edges = [(i,(i+1)%n) for i in range(n)]
            if case % 3 == 1:
                edges = list(itertools.combinations(range(n),2))
            elif case % 3 == 2:
                edges += [(i,j) for i,j in itertools.combinations(range(n),2)
                          if rng.random() < .3]
            for i,j in edges:
                J[i,j] = J[j,i] = rng.uniform(.05,1.1)
            w = np.exp(rng.uniform(-2,2,n))
            model = FiniteModel(J,w)
            fields = rng.normal(size=(120,n))*rng.choice([.3,.8,1.6,3.0],size=(120,1))
            rr, delta, g = arrays(model,fields)
            Gmarked = np.einsum('akci,cuv->akiuv',g,model.B,optimize=True)
            denom = model.U0[None,:,None,:,:]
            ratios = Gmarked/np.maximum(denom,1e-200)
            idx = np.unravel_index(np.argmin(ratios),ratios.shape)
            record = dict(n=n, case=case, min_B_relative=float(ratios[idx]),
                          B_index=[int(v) for v in idx], q=model.q.tolist(),
                          q_law_error=model.q_law_error)
            # Distinct site/root pairs. Test arbitrary increasing marks, not only hit sets.
            for f in range(0,len(fields),4):
                k = int(rng.integers(n))
                i = int((k+1+rng.integers(n-1))%n)
                coeff = g[f,k,:,i]
                value,upset,scale = min_upset(coeff,n,k)
                tested += 1
                relative = value / max(float(model.Q[k] @ np.array([
                    bool(c & (1 << i)) for c in model.masks])),1e-200)
                if worst is None or relative < worst['relative']:
                    worst = dict(relative=relative,value=value,scale=scale,n=n,
                                 case=case,field_index=f,k=k,i=i,upset=upset,
                                 field=fields[f].tolist(),J=J.tolist(),w=w.tolist(),
                                 q=model.q.tolist(),coeff=coeff.tolist(),
                                 scalar_sum=float(coeff.sum()))
                if relative < -1e-8:
                    out = dict(status='floating candidate only; requires exact validation',
                               seed=71300421,tests=tested,worst=worst,completed=data+[record])
                    path=BASE/'marked-curvature-upset-diagnostic.json'
                    path.write_text(json.dumps(out,indent=2)+'\n')
                    print(json.dumps(out),flush=True)
                    return
            data.append(record)
            print(json.dumps(record),flush=True)
    out=dict(status='floating diagnostic only; no negative found above tolerance',
             seed=71300421,tests=tested,worst=worst,completed=data)
    (BASE/'marked-curvature-upset-diagnostic.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(dict(tests=tested,worst=worst,status=out['status'])),flush=True)

if __name__ == '__main__':
    main()
