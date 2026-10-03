"""Reproduce the CJN auxiliary counterexample and check a monotonicity-free repair.

No test in this file assumes a coupling derivative sign for an Ursell function.
Run locally: uv run --offline python checks/check_cjn_free_repair.py
"""
from __future__ import annotations
import argparse
import hashlib
import itertools
import json
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path

BASELINE = "1840897ac3b1bbfa3254aeeddf0844a6f51a7b25"
COUNTS: Counter[str] = Counter()

def require(test: bool, message: str) -> None:
    if not test:
        raise AssertionError(message)

def parity(edges, mask):
    out = 0
    for e, (i, j) in enumerate(edges):
        if mask >> e & 1:
            out ^= (1 << i) ^ (1 << j)
    return out

def components(n, edges, mask):
    adj = [set() for _ in range(n)]
    for e, (i, j) in enumerate(edges):
        if mask >> e & 1:
            adj[i].add(j); adj[j].add(i)
    labels = [-1]*n
    for i in range(n):
        if labels[i] >= 0:
            continue
        labels[i] = i
        todo = [i]
        while todo:
            u = todo.pop()
            for v in adj[u]:
                if labels[v] < 0:
                    labels[v] = i; todo.append(v)
    return labels

def auxiliary_guard():
    # u,v,j2,j3,j4,a,b; uv is an ambient edge with ZERO current.
    edges = [(0,2),(0,3),(1,4),(0,5),(5,1),(0,6),(6,1)]
    marked = {0,2,3,4}
    jmask = sum(1 << i for i in marked)
    uv = (1 << 0) ^ (1 << 1)
    require(parity(edges,127) == jmask ^ uv, "ambient current parity")
    totals = [[0,0],[0,0]]
    witnesses = []
    for colors in itertools.product(range(3), repeat=7):
        masks = [sum(1 << e for e,c in enumerate(colors) if c == a) for a in range(3)]
        bd = [parity(edges,m) for m in masks]
        restricted = colors[3] != colors[0] and colors[5] != colors[1]
        n1 = (bd == [jmask ^ uv,0,0] and
              components(7,edges,masks[0]|masks[1])[0] != components(7,edges,masks[0]|masks[1])[1])
        # The class containing v is E2, so the first marked pair is distinguished.
        n2 = (bd[0].bit_count() == 2 and bd[0] & ~jmask == 0 and
              bd[1] == (jmask ^ bd[0] ^ uv) and bd[2] == 0 and
              components(7,edges,masks[1]|masks[2])[0] != components(7,edges,masks[1]|masks[2])[1])
        for k, yes in enumerate((n1,n2)):
            if yes:
                totals[0][k] += 1
                if restricted:
                    totals[1][k] += 1
                    witnesses.append({"number_of_marked_blocks": k+1, "edge_colors": colors})
        COUNTS['auxiliary_assignments'] += 1
    require(totals == [[1,3],[1,0]], 'CJN auxiliary counts')
    # A separately reasoned structural witness: all leaf edges in E1, paths in E3.
    require(witnesses == [{"number_of_marked_blocks":1,"edge_colors":(0,0,0,2,2,2,2)}], 'unique restricted partition')
    return {"unconstrained_counts":totals[0],"constrained_counts":totals[1],
            "unconstrained_R":-2,"constrained_R":1,"predicted_signed_quantity":-1,
            "claim_refuted":"CJN v2 Proposition 2 (43), NOT Theorem 1 (7)",
            "unique_witness":witnesses[0]}

class Spins:
    def __init__(self,n,edges,ts,source):
        self.n,self.edges,self.ts,self.w = n,tuple(edges),tuple(ts),tuple(source)
        self.rows=[]
        for spins in itertools.product((-1,1),repeat=n):
            mass=1
            for (i,j),t in zip(edges,ts):
                mass *= t.denominator+t.numerator*spins[i]*spins[j]
            mag=sum((w*s for w,s in zip(source,spins)),F(0))
            self.rows.append((spins,mass,mag))
        self.z=sum(r[1] for r in self.rows)
        COUNTS['spin_configurations'] += len(self.rows)
    def ex(self,fn):
        return sum((F(mass,self.z)*fn(s,m) for s,mass,m in self.rows),F(0))
    @lru_cache(None)
    def moment(self,mask):
        return self.ex(lambda s,m: __import__('math').prod(s[i] for i in range(self.n) if mask>>i&1))
    def g(self,i,j):
        return self.moment((1<<i)^(1<<j))
    def source_data(self):
        v=self.ex(lambda s,m:m*m)
        defect=3*v*v-self.ex(lambda s,m:m**4)
        potentials=[self.ex(lambda s,m,i=i:m*s[i]) for i in range(self.n)]
        qe=[self.ex(lambda s,m,i=i,j=j:m*m*s[i]*s[j])-v*self.g(i,j) for i,j in self.edges]
        return v,defect,potentials,qe

def current_occupation(model):
    """Analytically sum all multiplicities by 0/positive-even/odd classes.

    Labeled splitting of a doubled current contributes 2^(components-|V|).
    The common 2^(-|V|) cancels in every normalized expression.
    """
    n,edges,ts=model.n,model.edges,model.ts
    A=[(F(1),2*t*t/(1-t*t),2*t/(1-t*t)) for t in ts]
    Ap=[(F(0),4*t/(1-t*t),2*(1+t*t)/(1-t*t)) for t in ts]
    normalizers=defaultdict(F)
    visited=defaultdict(F)
    for classes in itertools.product(range(3),repeat=len(edges)):
        supp=sum(1<<e for e,c in enumerate(classes) if c)
        odd=sum(1<<e for e,c in enumerate(classes) if c==2)
        bd=parity(edges,odd)
        cc=components(n,edges,supp)
        pref=2**len(set(cc))
        mass=F(pref)
        for e,c in enumerate(classes):mass*=A[e][c]
        normalizers[bd]+=mass
        COUNTS['untruncated_current_states'] += 1
        if bd.bit_count() not in (0,2):continue
        pairs=[(i,i) for i in range(n)] if not bd else [tuple(i for i in range(n) if bd>>i&1)]
        if bd:pairs += [(pairs[0][1],pairs[0][0])]
        for e,(c,d) in enumerate(edges):
            marked_mass=F(pref)*Ap[e][classes[e]]
            for h,kind in enumerate(classes):
                if h!=e:marked_mass*=A[h][kind]
            if not marked_mass:continue
            for x,a in pairs:
                if cc[c]==cc[d]==cc[x]:visited[x,a,e]+=marked_mass
    z=normalizers[0]
    for x in range(n):
        for a in range(n):
            require(normalizers[(1<<x)^(1<<a)]/z==model.g(x,a),'current normalizer against spin law')
            for e,(c,d) in enumerate(edges):
                rhs=model.g(x,c)*model.g(a,d)+model.g(x,d)*model.g(a,c)
                require(visited[x,a,e]/z==rhs,'edge occupation identity')
                COUNTS['occupation_identities'] += 1

def responses(model):
    n,edges=model.n,model.edges
    v,D,Fv,Q=model.source_data()
    G=[[model.g(i,j) for j in range(n)] for i in range(n)]
    P=[[F(0)]*len(edges) for _ in edges]
    R=[[F(0)]*len(edges) for _ in edges]
    for e,(i,j) in enumerate(edges):
        require(0<=Q[e]<=2*Fv[i]*Fv[j],'ordinary four-point bound')
        for d,(k,l) in enumerate(edges):
            P[e][d]=Fv[i]*Fv[k]*G[j][l]+Fv[i]*Fv[l]*G[j][k]+Fv[j]*Fv[k]*G[i][l]+Fv[j]*Fv[l]*G[i][k]
            R[e][d]=sum((Fv[x]*G[x][y]*Fv[y] for x in (i,j) for y in (k,l)),F(0))
            ge,gd=G[i][j],G[k][l]
            hess=(model.ex(lambda s,m:m*m*s[i]*s[j]*s[k]*s[l])
                  -model.ex(lambda s,m:m*m*s[i]*s[j])*gd
                  -model.ex(lambda s,m:m*m*s[k]*s[l])*ge
                  -v*model.ex(lambda s,m:s[i]*s[j]*s[k]*s[l])+2*v*ge*gd)
            require(hess<=2*P[e][d],'direct current Hessian upper bound')
            if e==d:require(hess==-2*ge*Q[e]<=0,'same-edge curvature')
            COUNTS['source_hessian_checks'] += 1
    # A stronger independent check retains arbitrary repeated external spin labels.
    for x in range(n):
        for y in range(n):
            xy=(1<<x)^(1<<y)
            for e,(i,j) in enumerate(edges):
                ab=(1<<i)^(1<<j)
                for d,(k,l) in enumerate(edges):
                    cd=(1<<k)^(1<<l)
                    hess=(model.moment(xy^ab^cd)-model.moment(xy^ab)*model.moment(cd)
                          -model.moment(xy^cd)*model.moment(ab)-model.moment(ab^cd)*model.moment(xy)
                          +2*model.moment(xy)*model.moment(ab)*model.moment(cd))
                    chain=F(0)
                    for a,b in ((i,j),(j,i)):
                        for c,dv in ((k,l),(l,k)):
                            chain+=G[x][a]*G[b][c]*G[dv][y]+G[x][c]*G[dv][a]*G[b][y]
                    require(hess<=chain,'eight-chain bound with repeated labels')
                    COUNTS['indexed_hessian_checks'] += 1
    # Same-constant sparse certificate, now with the repaired (not CJN) Hessian.
    amps=[t/2 for t in model.ts]
    degree=[sum(amps[e] for e,edge in enumerate(edges) if i in edge) for i in range(n)]
    kappa=max(degree,default=F(0))
    A=sum(f**4 for f in Fv)
    B=max((sum(g*g for g in row) for row in G),default=F(1))
    site=2*sum(w*w*f*f for w,f in zip(model.w,Fv))
    E=sum(amps[e]*max(Fv[i]**2,Fv[j]**2)*Q[e] for e,(i,j) in enumerate(edges))
    cross=sum(amps[e]*amps[d]*P[e][d]*R[e][d] for e in range(len(edges)) for d in range(len(edges)) if e!=d)
    require(cross<=4*kappa*kappa*B*A,'unchanged bubble compression')
    for p in (F(0),F(1,100),F(1,8),F(1,2),F(1)):
        fine=site+2*p*E-4*p*p*cross
        coarse=site+2*p*E-16*p*p*kappa*kappa*B*A
        require(D>=fine>=coarse,'repaired full-probability sparse certificate')
        COUNTS['repaired_sparse_checks']+=1
    # The inherited clipped-selector adaptive inequality uses no cumulant monotonicity.
    for rates in ([F(1)]*len(edges),[F(e%2) for e in range(len(edges))]):
        if not any(rates):continue
        # K_e >= tanh K_e, so this exact rational lambda is a SAFE upper bound.
        lam=max(q/t for q,t in zip(rates,model.ts))
        rate=sum(q*x for q,x in zip(rates,Q))
        diagram=sum(rates[e]*rates[d]*sum(G[x][y] for x in edges[e] for y in edges[d])**2
                    for e in range(len(edges)) for d in range(len(edges)))
        require(rate*rate<=D*(lam*sum(rates)+4*diagram),'adaptive rate square bound')
        COUNTS['adaptive_certificates']+=1
    return {'vertices':n,'edges':len(edges),'D4':str(D),'source_variance':str(v)}

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--write-results',type=Path)
    args=parser.parse_args()
    require(__debug__,'do not run with optimization')
    guard=auxiliary_guard()
    spec=[('edge',2,[(0,1)],[F(1,2)],[F(1),F(2)]),
          ('path',3,[(0,1),(1,2)],[F(1,3),F(1,2)],[F(1),F(0),F(2)]),
          ('triangle',3,[(0,1),(1,2),(0,2)],[F(1,3)]*3,[F(1)]*3),
          ('square',4,[(0,1),(1,2),(2,3),(3,0)],[F(1,2)]*4,[F(1),F(0),F(2),F(1)]),
          ('square_leaf',5,[(0,1),(1,2),(2,3),(3,0),(0,4)],[F(1,3)]*5,[F(0),F(1),F(1),F(0),F(2)]),
          ('tetrahedron',4,list(itertools.combinations(range(4),2)),[F(1,3)]*6,[F(1),F(2),F(0),F(1)]),
          ('disconnected_hidden',5,[(0,1),(1,2),(3,4)],[F(1,4),F(2,5),F(1,3)],[F(1),F(1),F(0),F(0),F(0)])]
    examples=[]
    for name,n,edges,ts,w in spec:
        model=Spins(n,edges,ts,w)
        current_occupation(model)
        examples.append({'name':name,**responses(model)})
    ds,de=F('0.518148806'),F('1.41262528')
    scale={'spin_dimension':str(ds),'energy_dimension':str(de),
           'old_response_power':str(2*ds-de),'thermal_rg_power':str(3-de),
           'susceptibility_power':str(3-2*ds),
           'scope':'Algebra conditional on a lattice-to-CFT operator matching, not a lattice theorem; published bootstrap central values only.'}
    require(2*ds-de==F('-0.376327668'),'dimension arithmetic')
    report={'baseline':BASELINE,'all_checks_passed':True,
            'arithmetic':'Integer/Fraction only; no Ursell coupling-monotonicity premise in the repaired checks.',
            'counterexample':guard,'counts':dict(sorted(COUNTS.items())),
            'examples':examples,'thermal_scale_diagnostic':scale,
            'limitations':['The auxiliary counterexample does not refute CJN Theorem 1.','Finite Hessian checks supplement the component/switching proof, not replace it.','No critical non-Gaussianity, asymptotic response lower bound or CFT construction is certified.'],
            'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    text=json.dumps(report,indent=2,sort_keys=True)+'\n'
    if args.write_results:
        args.write_results.parent.mkdir(parents=True,exist_ok=True)
        args.write_results.write_text(text)
    print(text,end='')

if __name__=='__main__':main()
