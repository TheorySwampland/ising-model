"""A larger finite screen of the unresolved CL18 sign; no proof by search."""
from batch15_native_curvature_search import partitions, components
import itertools, json, math, random, time
from pathlib import Path
import numpy as np

def search(n,edges,fields,weights):
    z2,means,_=partitions(n,edges,fields); full=(1<<n)-1
    scaled=weights*z2[full ^ np.arange(1<<n),None,None]/z2[full]
    maximum=(-1e99,None)
    for i in range(n):
        v=1-means[full,i]**2
        if v<1e-9: continue
        increments=scaled.copy()
        for C in range(1,1<<n):
            increments[C]*=-1 if C>>i&1 else (means[full^C,i]-means[full,i])**2/v
        zeta=increments.copy()
        for bit in range(n):
            for s in range(1<<n):
                if s>>bit&1:zeta[s]+=zeta[s^(1<<bit)]
        for T in range(1,1<<n):
            mat=zeta[full]-zeta[full^T]
            a,b=np.unravel_index(np.argmax(mat),mat.shape)
            entry=float(mat[a,b])
            if entry>maximum[0]: maximum=(entry,dict(i=i,T=[j for j in range(n) if T>>j&1],entry=[int(a),int(b)],curvature_entry=entry,diagonal=[float(mat[a,a]),float(mat[b,b])],fields=fields,edges=edges))
            if entry>1e-8:
                # Exact positive-cone two-coordinate quadratic check.
                if a==b: coeff=np.eye(n)[a]
                elif mat[a,a]<0: coeff=np.eye(n)[b]+np.eye(n)[a]*(-mat[a,b]/mat[a,a])
                else: coeff=np.eye(n)[a]+np.eye(n)[b]*1e-3
                delta=float(coeff@mat@coeff)
                if delta>1e-8:return dict(kind="positive_source_candidate",b=coeff.tolist(),delta=delta,**maximum[1])
    return dict(kind="screen_maximum",**(maximum[1] or {}))

def main():
    rng=random.Random(151018); records=[];start=time.time();count=0;maxentry=-1e99
    for n,ns in [(4,40),(5,60),(6,50),(7,20)]:
        for sample in range(ns):
            edges=[(a,b,rng.choice((.05,.2,.4,.6,.85))) for a,b in itertools.combinations(range(n),2) if rng.random()<.48]
            if not edges:continue
            ws=components(n,edges)
            for j in range(8):
                fields=[math.atanh(rng.choice((-.95,-.8,-.3,0.,.3,.8,.95))) for _ in range(n)]
                got=search(n,edges,fields,ws);count+=1
                if got.get("curvature_entry",-1e99)>maxentry:maxentry=got["curvature_entry"];records.append(got)
                if got["kind"]=="positive_source_candidate":
                    out=dict(status=got["kind"],cases=count,candidate=got,seconds=time.time()-start);Path("batch15-native-curvature-fast-result.json").write_text(json.dumps(out,indent=2)+"\n");print(json.dumps(out));return
    out=dict(status="no_positive_source_candidate",cases=count,maxentry=maxentry,records=records,seconds=time.time()-start);Path("batch15-native-curvature-fast-result.json").write_text(json.dumps(out,indent=2)+"\n");print(json.dumps(out))
if __name__=="__main__":main()
