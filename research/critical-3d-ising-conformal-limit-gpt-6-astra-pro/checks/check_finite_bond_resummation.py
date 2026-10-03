"""Exact finite-bond response, cumulant budget, and branching-source checks.

Run locally: uv run --offline python checks/check_finite_bond_resummation.py
The CJN monotonicity theorem is an external input, not proved by these tests.
"""
from __future__ import annotations
import argparse
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
import hashlib
import json
from pathlib import Path

BASELINE = '13fb0448ffbdd40e7627c33f506bc4b407d79aae'
COUNTS = Counter()

def require(ok, msg):
    if not ok:
        raise AssertionError(msg)


def table(n, edges, weights):
    rows = []
    for signs in product((-1, 1), repeat=n):
        mass = 1
        for i, j, t in edges:
            mass *= t.denominator + t.numerator * signs[i] * signs[j]
        m = sum(w*x for w, x in zip(weights, signs))
        rows.append((signs, mass, m))
    norm = sum(p for _, p, _ in rows)
    def mean(fn):
        return sum((Q(p, norm)*fn(s,m) for s,p,m in rows),Q(0))
    v = mean(lambda s,m:m*m)
    fourth = mean(lambda s,m:m**4)
    f = [mean(lambda s,m,i=i:m*s[i]) for i in range(n)]
    g = [[mean(lambda s,m,i=i,j=j:s[i]*s[j]) for j in range(n)] for i in range(n)]
    return mean,v,3*v*v-fourth,f,g


def current_law(n,edges,weights,v,g):
    # Exact summation of all multiplicities into zero/positive-even/odd states.
    totals=defaultdict(int); marked=defaultdict(Q)
    for labels in product(range(3),repeat=len(edges)):
        parent=list(range(n)); boundary=0; mass=1
        def root(i):
            while parent[i]!=i:
                i=parent[i]
            return i
        for kind,(i,j,t) in zip(labels,edges):
            a,b=t.numerator,t.denominator
            mass *= (b*b-a*a,2*a*a,2*a*b)[kind]
            if kind: parent[root(i)]=root(j)
            if kind==2: boundary^=(1<<i)|(1<<j)
        if mass==0: continue
        comp=defaultdict(int)
        for i in range(n): comp[root(i)]|=1<<i
        mass*=2**len(comp);totals[boundary]+=mass
        if boundary==0:
            for i in range(n):marked[comp[root(i)]]+=mass*weights[i]**2
        elif boundary.bit_count()==2:
            i,j=[i for i in range(n) if boundary>>i&1]
            require(root(i)==root(j),'source connection')
            marked[comp[root(i)]]+=2*mass*weights[i]*weights[j]
        COUNTS['untruncated_current_states']+=1
    for i in range(n):
        for j in range(n):
            require(Q(totals[(1<<i)^(1<<j)],totals[0])==g[i][j],'current normalizer')
    law={s:mass/(totals[0]*v) for s,mass in marked.items() if mass}
    require(sum(law.values())==1,'marked law')
    return law


def run_model(name,n,edges,weights):
    ex,v,raw,f,g=table(n,edges,weights);m=len(edges)
    energy=[ex(lambda s,x,i=i,j=j:x*x*s[i]*s[j])-v*g[i][j] for i,j,_ in edges]
    grad_d=[6*v*q-(ex(lambda s,x,i=i,j=j:x**4*s[i]*s[j])-(3*v*v-raw)*g[i][j])
            for (i,j,_),q in zip(edges,energy)]
    pker=[[Q(0) for _ in edges] for _ in edges]
    for e,(i,j,_) in enumerate(edges):
        for jx,(k,l,_) in enumerate(edges):
            pker[e][jx]=f[i]*f[k]*g[j][l]+f[i]*f[l]*g[j][k]+f[j]*f[k]*g[i][l]+f[j]*f[l]*g[i][k]
    law=current_law(n,edges,weights,v,g)
    rker=[[sum((f[x]*g[x][y]*f[y] for x in edges[e][:2] for y in edges[h][:2]),Q(0))
           for h in range(m)] for e in range(m)]
    onsite=2*sum(w*w*x*x for w,x in zip(weights,f))
    results=[]
    for div in (1,2):
        drops=[t/div for _,_,t in edges] # drops are tanh(a_e), NOT a_e.
        upper_a=[r/(1-r*r) for r in drops] # rigorous rational upper bound on atanh(r).
        @lru_cache(None)
        def at(mask):
            es=[(i,j,(t-drops[e])/(1-t*drops[e]) if mask>>e&1 else t)
                for e,(i,j,t) in enumerate(edges)]
            return table(n,es,weights)
        losses=[]
        for e,(i,j,t) in enumerate(edges):
            r=drops[e];loss=v-at(1<<e)[1]
            require(loss==r*energy[e]/(1-r*g[i][j]),'exact rational bond update')
            require(raw-at(1<<e)[2]>=3*loss*loss,'raw-defect response square')
            require(grad_d[e]>=6*loss*energy[e],'differential response square')
            lex,lv,ld,lf,lg=at(1<<e)
            lq=lex(lambda s,x,i=i,j=j:x*x*s[i]*s[j])-lv*lg[i][j]
            lgrad=6*lv*lq-(lex(lambda s,x,i=i,j=j:x**4*s[i]*s[j])-(3*lv*lv-ld)*lg[i][j])
            require((raw-ld-3*loss*loss)*lq==lgrad*loss,'exact response parabola remainder')
            COUNTS['response_parabola_equalities']+=1
            # The derivative and weights are held at the original model.
            losses.append(loss);COUNTS['single_bond_identities']+=1
        for mask in range(1<<m):
            penalty=sum(upper_a[e]*upper_a[h]*pker[e][h] for e in range(m) for h in range(m)
                        if e!=h and mask>>e&1 and mask>>h&1)
            lower=sum(losses[e] for e in range(m) if mask>>e&1)-penalty
            require(v-at(mask)[1]>=lower,'finite response subset lower bound')
            COUNTS['multi_bond_subsets']+=1
        # Endpoint-square budgets along different genuine edge-removal orders.
        for order in (tuple(range(m)),tuple(reversed(range(m)))):
            mask=0;budget=Q(0)
            for e in order:
                old=at(mask);mask|=1<<e;new=at(mask)
                loss=old[1]-new[1];require(loss>=0,'ferromagnetic variance order')
                require(old[2]-new[2]>=3*loss*loss,'sequential edge square budget')
                budget+=loss*loss;COUNTS['sequential_budget_steps']+=1
            require(3*budget<=raw-at(mask)[2],'telescoped edge square budget')
        hit=[sum((prob for s,prob in law.items() if s&((1<<i)|(1<<j))),Q(0)) for i,j,_ in edges]
        hit2=[[sum((prob for s,prob in law.items() if s&((1<<edges[e][0])|(1<<edges[e][1]))
                    and s&((1<<edges[h][0])|(1<<edges[h][1]))),Q(0)) for h in range(m)] for e in range(m)]
        for probs in ([Q(0)]*m,[Q(1,100)]*m,[Q(1,8)]*m,[Q(1)]*m,[Q(e+1,m+1) for e in range(m)]):
            exact_geom=onsite+2*v*sum(p*h*d for p,h,d in zip(probs,hit,losses))-2*v*sum(
                probs[e]*probs[h]*upper_a[e]*upper_a[h]*hit2[e][h]*pker[e][h]
                for e in range(m) for h in range(m) if e!=h)
            corr=onsite+2*sum(probs[e]*max(f[i]**2,f[j]**2)*losses[e] for e,(i,j,_) in enumerate(edges))-4*sum(
                probs[e]*probs[h]*upper_a[e]*upper_a[h]*pker[e][h]*rker[e][h]
                for e in range(m) for h in range(m) if e!=h)
            require(raw>=exact_geom>=corr,'complete probability minorants')
            COUNTS['full_probability_minorants']+=1
        results.append({'tanh_amplitude_divisor':div,'sum_single_bond_losses':str(sum(losses))})
    return {'name':name,'variance':str(v),'raw_defect':str(raw),'profiles':results}


def branching_check():
    t=Q(9,10);q=2*t*t;z=2*t**4
    vstar=t*t/(q-1);thirdstar=3*vstar/(4*t*t-1)
    fourthstar=(4*t*t*thirdstar+3*vstar*vstar)/(8*t**4-1)
    delta=(3*vstar*vstar-fourthstar)/(2*vstar*vstar)
    ratio=(2*t**4-1)/(2*t*t-1)**2
    require(delta==Q(112437,148708) and ratio==Q(1561,1922),'branching exact limits')
    require(delta>Q(3,4) and ratio>Q(4,5),'nondegenerate limiting source')
    m2=m3=m4=Q(1)
    hist={1:Q(1)}
    data=[]
    for depth in range(1,7):
        old2,old3,old4=m2,m3,m4
        m2=old2/(2*t*t)+Q(1,2)
        m3=(old3+3*old2)/(4*t*t)
        m4=(old4+4*t*t*old3+3*old2*old2)/(8*t**4)
        signed=defaultdict(Q)
        for x,p in hist.items():
            signed[x]+=p*(1+t)/2;signed[-x]+=p*(1-t)/2
        next_hist=defaultdict(Q)
        for x,p in signed.items():
            for y,r in signed.items(): next_hist[x+y]+=p*r
        hist=next_hist
        w=(2*t)**(-depth)
        for k,expected in ((1,Q(1)),(2,m2),(3,m3),(4,m4)):
            got=sum((p*(w*x)**k for x,p in hist.items()),Q(0))
            require(got==expected,'conditional broadcast histogram moments')
            COUNTS['independent_tree_histogram_moments']+=1
        fl=m2*t**depth;fp=(fl-w*(1-t*t))/t
        if depth>=2:require(fp>=fl,'eventual bottom parent source potential')
        response=2*w*(1-t*t)*(fp-w*t)
        gamma=max(fp*fp,fl*fl)*response/(fp**4+2*fl**4)
        h=1+sum(z**j/2 for j in range(1,depth))
        # The exact Perron quotient is h vv^T+diag(0,1-t^4).
        blo=(1+2*t**4)*h;bhi=blo+1-t**4
        a=2**(depth-1)*(fp**4+2*fl**4)
        lower_ratio=a/(bhi*m2*m2);upper_ratio=a/(blo*m2*m2)
        data.append({'depth':depth,'vertices':2**(depth+1)-1,'gamma':str(gamma),
                     'source_ratio_lower':str(lower_ratio),'source_ratio_upper':str(upper_ratio)})
        # ALL original bonds, same weakening amplitude: no subset optimization loophole.
        vars_by_depth=[Q(1)]
        for d in range(1,depth+1):vars_by_depth.append(vars_by_depth[-1]/q+Q(1,2))
        potentials=[vd*t**d for d,vd in enumerate(vars_by_depth)]
        all_A=sum(2**d*potentials[d]**4 for d in range(depth+1))
        all_E_over_a=sum(2**d*max(potentials[d-1]**2,potentials[d]**2)
            *2*(1-t*t)*(2*t)**(-d)*(potentials[d-1]-t*(2*t)**(-d))
            for d in range(1,depth+1))
        require(all_E_over_a<=2*vstar**3/t,'all-bond energy numerator bounded')
        require(all_A>=m2**4*z**depth,'all-bond source fourth profile grows')
        if depth>=2:
            all_gamma=all_E_over_a/(3*all_A)
            require(all_gamma<=2*vstar**3/(3*t)*z**(-depth),'all-bond efficiency decay')
            # sqrt(2)>7/5 provides a fully rational Schur-factor upper bound on B.
            r_minus_one_lower=Q(7,5)*t*t-1
            all_B_upper=z**(depth+1)/(r_minus_one_lower*r_minus_one_lower)
            all_R_lower=all_A/(all_B_upper*m2*m2)
            require(all_R_lower>=m2*m2*r_minus_one_lower**2/z,'all-bond positive ratio lower')
            data[-1].update({'all_bond_gamma':str(all_gamma),'all_bond_source_ratio_lower':str(all_R_lower)})
            COUNTS['all_bond_tree_bounds']+=4
        if depth<=2:
            n=2**(depth+1)-1;es=[((j-1)//2,j,t) for j in range(1,n)]
            ws=[Q(0) if j<2**depth-1 else w for j in range(n)]
            ex,v,raw,f,g=table(n,es,ws)
            require(v==m2 and raw==3*m2*m2-m4,'direct tree spin moments')
            leaves=list(range(2**depth-1,n));parents=sorted({(j-1)//2 for j in leaves})
            for i in leaves:require(f[i]==fl,'leaf potential')
            for i in parents:require(f[i]==fp,'parent potential')
            for i in range(n):
                d=(i+1).bit_length()-1
                require(f[i]==potentials[d],'all-level source potential')
            for i,j,_ in es:
                d=(j+1).bit_length()-1
                pred=2*(1-t*t)*(2*t)**(-d)*(potentials[d-1]-t*(2*t)**(-d))
                qe=ex(lambda s,x,i=i,j=j:x*x*s[i]*s[j])-v*t
                require(qe==pred,'all-level edge derivative')
                COUNTS['all_level_direct_derivatives']+=1
            for i in parents:
                require(sum(g[i][j]**2 for j in parents)==h,'parent quotient row')
                require(sum(g[i][j]**2 for j in leaves)==2*t*t*h,'parent leaf quotient row')
            for j in leaves:
                i=(j-1)//2
                qe=ex(lambda s,x,i=i,j=j:x*x*s[i]*s[j])-v*t
                require(qe==response,'bottom edge response from raw spins')
                COUNTS['direct_tree_response_checks']+=1
    return {'tanh_K':str(t),'limit_variance':str(vstar),'limit_delta':str(delta),
            'limit_source_ratio':str(ratio),
            'all_bond_source_ratio_liminf_lower':str(Q(4489,192200)),
            'finite_depths':data}


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--write-results',type=Path);args=ap.parse_args()
    models=[('isolated',1,[],[Q(2)]),('edge',2,[(0,1,Q(1,2))],[1,1]),
      ('one_source',2,[(0,1,Q(3,4))],[0,1]),
      ('path',3,[(0,1,Q(1,2)),(1,2,Q(1,3))],[1,0,2]),
      ('triangle',3,[(0,1,Q(1,3)),(1,2,Q(1,2)),(0,2,Q(1,4))],[1,2,1]),
      ('star',4,[(0,j,Q(1,2)) for j in (1,2,3)],[1,1,2,1]),
      ('square',4,[(i,j,Q(1,3)) for i,j in ((0,1),(1,2),(2,3),(3,0))],[1]*4),
      ('square_leaf',5,[(i,j,Q(1,3)) for i,j in ((0,1),(1,2),(2,3),(3,0),(3,4))],[1,0,1,2,1]),
      ('shared_squares',6,[(i,j,Q(1,3)) for i,j in ((0,1),(1,2),(2,3),(3,0),(2,4),(4,5),(5,3))],[1,1,0,1,2,1]),
      ('zero_bridge',4,[(0,1,Q(1,2)),(1,2,Q(0)),(2,3,Q(1,3))],[1,1,2,0])]
    examples=[run_model(*item) for item in models]
    tree=branching_check()
    data={'baseline':BASELINE,'all_checks_passed':True,'models':len(models),
          'arithmetic':'Integer/Fraction; exact tanh reweighting, no quadrature or rounded eigenvalues.',
          'counts':dict(sorted(COUNTS.items())),'examples':examples,'branching_guard':tree,
          'scope':'Finite identities and conditional bounds; no positive critical response estimate. The branching tree is not the prescribed cubic lattice.',
          'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    encoded=json.dumps(data,indent=2,sort_keys=True)+'\n'
    if args.write_results:
        args.write_results.parent.mkdir(parents=True,exist_ok=True);args.write_results.write_text(encoded)
    print(encoded)

if __name__=='__main__':main()
