"""Finite analytic-identity screen; floats discover candidates, never certify signs."""
from __future__ import annotations
import itertools, json, math, random, time
from pathlib import Path
import numpy as np

def partitions(n, edges, h):
    z2 = np.ones(1 << n)
    means = np.zeros((1 << n, n))
    covs = np.zeros((1 << n, n, n))
    for s in range(1, 1 << n):
        verts = [i for i in range(n) if s >> i & 1]
        spins = np.array(list(itertools.product((-1., 1.), repeat=len(verts))))
        ix = {v:j for j,v in enumerate(verts)}
        weight = np.ones(len(spins)); factor = 1.
        for a,b,t in edges:
            if a in ix and b in ix:
                weight *= 1 + t*spins[:,ix[a]]*spins[:,ix[b]]
                factor /= 1 - t*t
        for a in verts:
            u = math.tanh(h[a]); weight *= 1 + u*spins[:,ix[a]]
            factor /= 1 - u*u
        norm = weight.sum(); z2[s] = (norm / len(weight))**2 * factor
        mean = weight @ spins / norm
        mat = (spins.T * weight) @ spins / norm - np.outer(mean,mean)
        means[s,verts] = mean
        covs[s][np.ix_(verts,verts)] = mat
    return z2,means,covs

def components(n, edges):
    z2,_,covs=partitions(n,edges,[0.]*n)
    weights=np.zeros_like(covs)
    for k in range(1,n+1):
        for s in range(1,1<<n):
            if s.bit_count()!=k: continue
            w=z2[s]*covs[s]
            a=(s-1)&s
            while a:
                w-=weights[a]*z2[s^a]
                a=(a-1)&s
            weights[s]=w
    assert weights.min()>-1e-8, weights.min()
    return weights

def screen(n, edges, fields, weights):
    z2,means,_=partitions(n,edges,fields); full=(1<<n)-1
    scaled=weights*z2[full ^ np.arange(1<<n),None,None]/z2[full]
    best=(0.,None)
    for i in range(n):
        v=1-means[full,i]**2
        if v<1e-10: continue
        for T in range(1,1<<n):
            curv=np.zeros((n,n))
            for C in range(1,1<<n):
                if not C&T: continue
                if C>>i&1: curv-=scaled[C]
                else: curv+=scaled[C]*(means[full^C,i]-means[full,i])**2/v
            # Positive target cone: unit vectors, pair sums, all ones.
            bs=[np.eye(n)[j] for j in range(n)]
            bs.extend(np.eye(n)[a]+np.eye(n)[b] for a in range(n) for b in range(a+1,n))
            bs.append(np.ones(n))
            for b in bs:
                delta=float(b@curv@b)
                if delta>best[0]: best=(delta,dict(i=i,T=[j for j in range(n) if T>>j&1],b=b.tolist(),fields=fields,edges=edges,delta=delta))
    return best

def main():
    rng=random.Random(150308); best=(0.,None); seen=0; started=time.time()
    for n in (3,4,5):
        possible=list(itertools.combinations(range(n),2))
        for sample in range(60):
            edges=[(a,b,rng.choice((.2,.4,.6,.8))) for a,b in possible if rng.random()<.55]
            if not edges: continue
            ws=components(n,edges)
            for j in range(6):
                fields=[math.atanh(rng.choice((-.8,-.5,0.,.5,.8))) for _ in range(n)]
                got=screen(n,edges,fields,ws); seen+=1
                if got[0]>best[0]: best=got
                if got[0]>1e-8:
                    out=dict(status="candidate_requires_exact_reconstruction",tested_backgrounds=seen,best=best[1],seconds=time.time()-started)
                    Path("batch15-native-curvature-screen.json").write_text(json.dumps(out,indent=2)+"\n")
                    print(json.dumps(out)); return
    out=dict(status="no_positive_candidate_in_finite_screen",tested_backgrounds=seen,best=best[1],seconds=time.time()-started)
    Path("batch15-native-curvature-screen.json").write_text(json.dumps(out,indent=2)+"\n"); print(json.dumps(out))

if __name__=="__main__": main()
