"""Exact finite calibration of baseline-law deletion transport.

Only Python standard-library rational arithmetic is used.  This is a finite
induced cubic graph, not an assertion about the infinite critical lattice.
"""
from fractions import Fraction as Q
from itertools import product
import json

# A square and four source leaves at vertex 0.  Degree(0)=6.
coord = [(0,0,0),(1,0,0),(1,1,0),(0,1,0),
         (-1,0,0),(0,-1,0),(0,0,1),(0,0,-1)]
edge = [(0,1),(1,2),(2,3),(3,0),(0,4),(0,5),(0,6),(0,7)]
source = [4,5,6,7]
window = {1,2,3}
# Vertex 0 takes the tested square edge first, then the three remaining source
# edges.  The initially active source is vertex 4, ordered before vertex 0.
vertex_order = [4,0,1,2,3,5,6,7]
incident = {v: [i for i,e in enumerate(edge) if v in e] for v in range(8)}
incident[0] = [4,0,5,6,7,3]

def stop(r):
    q = [int(v in source) for v in range(8)]
    found = []
    while any(q):
        v = next(v for v in vertex_order if q[v])
        i = next(i for i in incident[v] if i not in found)
        a,b = edge[i]
        found.append(i)
        q[a] = (q[a]+r[i]) % 4
        q[b] = (q[b]-r[i]) % 4
    return frozenset(found)

def flow(t):
    result = []
    h = [0,1,2,1]
    for r in product(range(4), repeat=len(edge)):
        q = [int(v in source) for v in range(8)]
        for (a,b),ri in zip(edge,r):
            q[a] = (q[a]+ri) % 4
            q[b] = (q[b]-ri) % 4
        if any(q):
            continue
        weight = t**sum(h[ri] for ri in r)
        result.append((r,stop(r),weight))
    normalizer = sum(w for _,_,w in result)
    return [(r,F,w/normalizer) for r,F,w in result]

def spin(t,F=frozenset()):
    Z = Q(0); Zp = Q(0)
    num = [[Q(0) for y in range(8)] for x in range(8)]
    nump = [[Q(0) for y in range(8)] for x in range(8)]
    for sig in product([-1,1], repeat=8):
        w = Q(1); score = Q(0)
        for i,(a,b) in enumerate(edge):
            if i in F:
                continue
            z = sig[a]*sig[b]
            w *= 1+t*z
            if i in window:
                score += -t*z/(1+t*z)
        wp = w*score
        Z += w; Zp += wp
        for x in range(8):
            for y in range(8):
                num[x][y] += w*sig[x]*sig[y]
                nump[x][y] += wp*sig[x]*sig[y]
    G = [[num[x][y]/Z for y in range(8)] for x in range(8)]
    Gp = [[nump[x][y]/Z-G[x][y]*Zp/Z for y in range(8)] for x in range(8)]
    return G,Gp

def pairing(G,Gp,e,f):
    x,y=e; a,b=f
    value = G[x][a]*G[y][b] + G[x][b]*G[y][a]
    slope = (Gp[x][a]*G[y][b] + G[x][a]*Gp[y][b]
             + Gp[x][b]*G[y][a] + G[x][b]*Gp[y][a])
    return value,slope

def run(t):
    rows = flow(t)
    assert len(rows)==4
    p0=sum(p for r,F,p in rows if r[0]==0)
    assert p0==1/(1+t**4)**2
    assert all(F==frozenset([0,4,5,6,7]) if r[0]==0 else F==frozenset(range(8)) for r,F,p in rows)
    G,Gp=spin(t)
    kernel = {F:spin(t,F) for r,F,p in rows}
    out=[]
    for x in range(4):
        for y in range(x+1,4):
            D=G[x][y]-sum(p*kernel[F][0][x][y] for r,F,p in rows)
            Dp=Gp[x][y]-sum(p*kernel[F][1][x][y] for r,F,p in rows)
            S=G[x][y]**2-sum(p*kernel[F][0][x][y]**2 for r,F,p in rows)
            Sp=2*G[x][y]*Gp[x][y]-sum(2*p*kernel[F][0][x][y]*kernel[F][1][x][y] for r,F,p in rows)
            if (x,y)==(0,1):
                assert Dp==3*t**5/(1+t**4)**2
            out.append(dict(pair=[x,y],D=str(D),Dprime=str(Dp),S=str(S),Sprime=str(Sp)))
    gammas=[]
    for i in sorted(window):
        for j in sorted(window):
            val,slope=pairing(G,Gp,edge[i],edge[j])
            for r,F,p in rows:
                H,Hp=kernel[F]
                value,derivative=pairing(H,Hp,edge[i],edge[j])
                val-=p*value; slope-=p*derivative
            gammas.append(dict(edge=[i,j],Gamma=str(val),Gamma_prime=str(slope)))
    return dict(t=str(t),p_zero=str(p0),flow_count=len(rows),root_pair=out,Gamma=gammas)

if __name__=='__main__':
    # Verify the graph really is induced in the cubic lattice.
    observed={tuple(sorted(e)) for e in edge}
    expected={(i,j) for i in range(8) for j in range(i+1,8)
              if sum(abs(a-b) for a,b in zip(coord[i],coord[j]))==1}
    assert observed==expected
    print(json.dumps(run(Q(1,5)),indent=2))
