"""Exact source-sector, full-collision and sparse-interface checks.

Run: uv run --offline python checks/check_sparse_interface_decoupling.py
The inherited current oracles sum all multiplicities in five edge states.
No exploratory floating calculation is used in this report.
"""
from __future__ import annotations
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod, comb, factorial
from pathlib import Path
import hashlib
import json

from check_source_averaged_current_transfer import induced_data, component_recurrence
from check_three_terminal_current import signature_oracle, signature_table, glue, collision, distance

UNIT = Path(__file__).resolve().parents[1]
COUNTS = Counter()

def require(ok, message):
    if not ok:
        raise AssertionError(message)

def spin_data(n, edges, ts, w, ports):
    """Independent spin sums of all boundary moments, not current recursion."""
    size=1<<len(ports); kg=[Q(0)]*size; va=[Q(0)]*size
    norm=Q(0); fourth=Q(0)
    for signs in product((-1,1),repeat=n):
        weight=prod(t.denominator+t.numerator*signs[u]*signs[v]
                    for (u,v),t in zip(edges,ts))
        m=sum(wi*si for wi,si in zip(w,signs))
        norm+=weight;fourth+=weight*m**4
        for a in range(size):
            char=prod(signs[ports[j]] for j in range(len(ports)) if a>>j&1)
            kg[a]+=weight*char;va[a]+=weight*m*m*char
        COUNTS['independent_spin_configurations']+=1
    kg=[x/norm for x in kg];va=[x/norm for x in va]
    return kg,va,3*va[0]**2-fourth/norm

def joined_model(K,J):
    """Both models list their shared ports first, with the same m."""
    nk,ek,tk,w,m=K;nj,ej,tj=J
    require(m<=min(nk,nj) and len(w)==nk,'valid interface')
    mapping={j:j if j<m else nk+j-m for j in range(nj)}
    je=[(mapping[u],mapping[v]) for u,v in ej]
    require(not(set(map(frozenset,ek))&set(map(frozenset,je))),'edge-disjoint blocks')
    return nk+nj-m,ek+je,tk+tj,list(w)+[Q(0)]*(nj-m),list(range(m)),len(ek)

def parity_weight(mask,w):
    if mask==0:return sum(x*x for x in w)
    if mask.bit_count()!=2:return Q(0)
    i,j=[x for x in range(len(w)) if mask>>x&1]
    return 2*w[i]*w[j]

def sector_oracle(n,edges,ts,w,m,cut):
    """Enumerate all current states, retaining J parity independently."""
    factors=[]
    for t in ts:
        p,d=t.numerator,t.denominator
        factors.append(((0,0,d*d-p*p),(0,0,p*p),(1,0,p*d),
                        (0,1,p*d),(1,1,p*p)))
    aug=defaultdict(Q);physical=defaultdict(Q)
    for choices in product(*factors):
        a=b=ja=jb=0;weight=1
        for k,((u,v),(x,y,q)) in enumerate(zip(edges,choices)):
            weight*=q;edge=(1<<u)|(1<<v)
            if x:a^=edge
            if y:b^=edge
            if k>=cut:
                if x:ja^=edge
                if y:jb^=edge
        COUNTS['independent_five_state_assignments']+=1
        if not weight:continue
        aw=parity_weight(a,w)
        if not aw:continue
        if b==0 or parity_weight(b,w)>0:
            require(not((ja|jb)>>m),'interior parity for relevant configurations')
        if (ja|jb)>>m:continue
        if b==0:aug[ja,jb]+=weight*aw
        bw=parity_weight(b,w)
        if bw:physical[ja,jb]+=weight*aw*bw
    z=sum(aug.values());zz=sum(physical.values())
    return {k:v/z for k,v in aug.items()},{k:v/zz for k,v in physical.items()}

def laws(n,edges,ts,w):
    W,V,G,D=induced_data(n,edges,ts,w)
    _,law=component_recurrence(n,W,V)
    return V[-1],D,G,{s:p for s,p in enumerate(law) if p}

def inspect(name,K,J,oracle=False):
    nk,ek,tk,w,m=K;nj,ej,tj=J
    ports=list(range(m));even=[a for a in range(1<<m) if a.bit_count()%2==0]
    gj,_,_=spin_data(nj,ej,tj,[Q(0)]*nj,ports)
    kg,va,dk=spin_data(nk,ek,tk,w,ports)
    v=va[0];s=sum((gj[a] for a in even if a),Q(0))
    zz=sum(gj[a]*kg[a] for a in even);vv=sum(gj[a]*va[a] for a in even)
    aug={(a,b):gj[a]*gj[b]*va[a]*kg[b]/(vv*zz) for a in even for b in even}
    phy={(a,b):gj[a]*gj[b]*va[a]*va[b]/vv**2 for a in even for b in even}
    require(sum(aug.values())==sum(phy.values())==1,'sector normalization')
    for a,b in aug:
        require(0<=aug[a,b]<=gj[a]*gj[b] and 0<=phy[a,b]<=gj[a]*gj[b],'sector domination')
        COUNTS['sector_probability_bounds']+=2
    require(aug[0,0]>=(1+s)**-2 and phy[0,0]>=(1+s)**-2,'empty sector budgets')
    H=joined_model(K,J);nh,eh,th,wh,_,cut=H
    if oracle:
        oa,op=sector_oracle(nh,eh,th,wh,m,cut)
        require(oa=={k:p for k,p in aug.items() if p},'augmented sectors from independent current sums')
        require(op=={k:p for k,p in phy.items() if p},'physical sectors from independent current sums')
        COUNTS['independent_sector_oracles']+=1
    vh,dh,gh,lh=laws(nh,eh,th,wh)
    vk,dd,_,lk=laws(nk,ek,tk,w)
    require(vh==vv/zz and dd==dk,'partition-source and fourth normalization')
    require(1<=vh/vk<=1+s,'relative source variance')
    wj=[Q(0)]*nj;wj[0]=Q(1)
    _,_,GJ,_=laws(nj,ej,tj,wj)
    q=sum(gj[(1<<i)|(1<<j)]**2 for i,j in combinations(ports,2))
    trace=sum(GJ[i][x]**2*GJ[j][x]**2 for i in ports for j in ports if i!=j for x in range(m,nj))
    ed=1-max(Q(0),1-q)/(1+s)**2
    ea=1-max(Q(0),1-2*q-trace)/(1+s)**4
    deltah=dh/(2*vh*vh);deltak=dk/(2*vk*vk)
    ah=collision(lh);ak=collision(lk)
    require(abs(deltah-deltak)<=ed,'physical defect decoupling')
    require(abs(dh-dk)/(2*vh*vh)<=ed+1-(1+s)**-2,'original H denominator')
    require(abs(ah-ak)<=ea,'complete augmented collision decoupling')
    projected=defaultdict(Q)
    for mask,p in lh.items():projected[mask&((1<<nk)-1)]+=p
    require(distance(dict(projected),lk)<=ed,'projected marked law decoupling')
    gap=ah-collision(dict(projected))
    require(0<=gap<=min(Q(1),1-(1+s)**-4+trace),'full hidden overlap budget')
    if m==2:
        z0=[Q(int(i==0)) for i in range(nj)];z1=[Q(int(i==1)) for i in range(nj)]
        _,_,_,p0=laws(nj,ej,tj,z0);_,_,_,p1=laws(nj,ej,tj,z1)
        h=sum((p*r for S,p in p0.items() for T,r in p1.items()
               if not(S&2) and not(T&1) and S&T),Q(0))/(1-gj[3]**2)**2
        require(h<=trace/(2*(1-gj[3]**2)**2),'conditional two-port contact bound')
        COUNTS['conditional_contact_bounds']+=1
    COUNTS['finite_exterior_tests']+=1
    return {'name':name,'ports':m,'vertices':nh,'b':str(s),'pair_join_budget':str(q),
            'interior_contact_budget':str(trace),'delta_H':str(deltah),'delta_K':str(deltak),
            'physical_error':str(abs(deltah-deltak)),'physical_bound':str(ed),
            'full_collision_error':str(abs(ah-ak)),'full_collision_bound':str(ea),
            'hidden_collision':str(gap),'empty_sector_augmented':str(aug[0,0]),
            'empty_sector_physical':str(phy[0,0])}

def three_port_checks():
    examples=[]
    for t in (Q(1,20),Q(1,10),Q(1,3)):
        edges=[(0,1),(0,2),(1,2)]
        tab,_=signature_oracle(3,edges,[t]*3,[0,1,2])
        # Spin sums separately determine all g.
        g,_,_=spin_data(3,edges,[t]*3,[Q(0)]*3,[0,1,2])
        pairs={a:g[a] for a in (3,5,6)}
        tau=tab.get((0,0,(7,)),Q(0));low=prod(pairs.values());delta=tau-low
        require(low<=tau<=2*low,'star lower and two-visit upper')
        star=signature_table(pairs,low)
        require(sum(abs(tab.get(k,0)-star.get(k,0)) for k in tab.keys()|star.keys())/2==6*delta,
                'unnormalized signature norm exactly six times loop excess')
        for w in ([Q(1)]*4,[Q(0),Q(0),Q(0),Q(1)],[Q(1),Q(2),Q(0),Q(3)]):
            ext=[(0,3),(1,3),(2,3)];ets=[Q(1,5),Q(1,3),Q(1,4)]
            p=glue(4,ext,ets,[0,1,2],tab,w)
            pp=glue(4,ext,ets,[0,1,2],star,w)
            tv=distance(p,pp)
            require(tv<=6*delta,'source averaged three-port TV without inverse correlation')
            COUNTS['three_port_exterior_comparisons']+=1
        examples.append({'triangle_t':str(t),'g':str(pairs[3]),'tau':str(tau),
                         'star_tau':str(low),'new_uniform_TV_bound':str(6*delta),
                         'old_uniform_TV_bound':str(max([Q(3)]+[x**-2 for x in pairs.values()])*delta)})
    # Zero sectors: no singular inverse or division appears in the new norm.
    tab,_=signature_oracle(3,[(0,1)],[Q(1,2)],[0,1,2])
    require(tab==signature_table({3:Q(1,2),5:Q(0),6:Q(0)},Q(0)),'zero-sector guard')
    COUNTS['zero_sector_guards']+=1
    return examples

def combinatorial_checks():
    for m in range(2,21):
        M=m*(m-1)//2
        for k in range(m//2+1):
            match=factorial(m)//(factorial(m-2*k)*2**k*factorial(k))
            require(match*factorial(k)<=M**k,'matching count used in exponential budget')
            COUNTS['matching_count_bounds']+=1
    for r in range(1,101):
        require((2*r+1)**3-(2*r-1)**3==24*r*r+2,'maximum norm shell count')
        COUNTS['lattice_shell_identities']+=1
    for t in (Q(1,10),Q(1,3),Q(4,5)):
        require(t/(1+t)<=t<1,'fixed-mark versus proper source-mixture guard')
        COUNTS['fixed_mark_counterguards']+=1
    # Four ports need their fourth moment, not only a pair sum in b.
    tabg,_,_=spin_data(4,[(0,1),(2,3)],[Q(1,2)]*2,[Q(0)]*4,[0,1,2,3])
    require(tabg[15]==Q(1,4)>0,'four-terminal moment retained')
    require(sum(tabg[a] for a in range(1,16) if a.bit_count()%2==0)==Q(5,4),'b includes higher even sectors')
    COUNTS['higher_sector_guards']+=1

def run():
    cases=[]
    # Arbitrary source-bearing exterior; J interiors carry exactly zero source.
    cases.append(('two-port-weak', (3,[(0,2),(1,2)],[Q(1,3),Q(1,4)],[Q(1),Q(2),Q(3)],2),
                  (3,[(0,2),(2,1)],[Q(1,5),Q(1,4)]),True))
    cases.append(('two-port-single-source', (3,[(0,2),(1,2)],[Q(1,3),Q(1,4)],[Q(0),Q(0),Q(1)],2),
                  (3,[(0,2),(2,1)],[Q(1,5),Q(1,4)]),True))
    cases.append(('looped-three-port',(4,[(0,3),(1,3),(2,3)],[Q(1,2)]*3,[Q(1),Q(0),Q(2),Q(1)],3),
                  (3,[(0,1),(0,2),(1,2)],[Q(1,10)]*3),True))
    cases.append(('hidden-three-port',(4,[(0,3),(1,3)],[Q(1,3),Q(1,4)],[Q(0),Q(0),Q(0),Q(1)],3),
                  (4,[(0,3),(1,3),(2,3)],[Q(1,4),Q(1,5),Q(1,3)]),True))
    cases.append(('disconnected-zero-sector',(3,[],[],[Q(1),Q(2),Q(3)],3),
                  (4,[(0,3),(1,3)],[Q(1,2),Q(1,4)]),True))
    cases.append(('strong-clipped-bound',(4,[(0,3),(1,3),(2,3)],[Q(1,2)]*3,[Q(1),Q(1),Q(1),Q(1)],3),
                  (3,[(0,1),(0,2),(1,2)],[Q(4,5)]*3),True))
    cases.append(('four-port-hidden-star',(4,[(0,1),(2,3)],[Q(1,3),Q(1,4)],[Q(1),Q(0),Q(2),Q(3)],4),
                  (5,[(i,4) for i in range(4)],[Q(1,5)]*4),True))
    cases.append(('one-port-source-free-decoration',(2,[(0,1)],[Q(1,2)],[Q(1),Q(3)],1),
                  (3,[(0,1),(1,2),(2,0)],[Q(2,3)]*3),True))
    cases.append(('source-only-interface',(3,[],[],[Q(1),Q(1),Q(1)],3),
                  (4,[(0,3),(1,3),(2,3)],[Q(1,3)]*3),True))
    cases.append(('two-port-fixed-mark-guard',(2,[],[],[Q(1),Q(1)],2),
                  (2,[(0,1)],[Q(1,3)]),True))
    cases.append(('wheatstone-with-exterior',(3,[(0,2),(1,2)],[Q(1,3),Q(1,4)],[Q(1),Q(2),Q(3)],2),
                  (4,[(0,2),(2,1),(0,3),(3,1),(2,3)],
                   [Q(1,5),Q(1,4),Q(1,3),Q(1,5),Q(1,4)]),True))
    cube=[(i,i^(1<<b)) for i in range(8) for b in range(3) if i<(i^(1<<b))]
    cases.append(('four-port-cube',(4,[],[],[Q(1),Q(2),Q(0),Q(3)],4),
                  (8,cube,[Q(1,5)]*12),False))
    rows=[inspect(*case) for case in cases]
    require(rows[7]['physical_error']=='0' and rows[7]['full_collision_error']=='0','exact one-port invariance')
    tris=three_port_checks();combinatorial_checks()
    return {'all_exact_checks_passed':True,'counts':dict(sorted(COUNTS.items())),
            'arithmetic':'Rational spin sums and independently enumerated complete current parity/support states. No current cutoff or floating sign test.',
            'finite_examples':rows,'three_port_examples':tris,
            'scope':'Source-averaged sector domination, finite physical/full collision decoupling, signature stability and combinatorial algebra. Critical O(m^2/R) bounds use the written infrared/convolution proof, not simulation.',
            'not_proved':['all-graph h<=g','all-graph A<=2delta','dense-interface critical source lower bound','any completed original CFT obligation'],
            'proof_sha256':hashlib.sha256((UNIT/'work/sparse-interface-current-decoupling.md').read_bytes()).hexdigest(),
            'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}

if __name__=='__main__':
    print(json.dumps(run(),indent=2,sort_keys=True))
