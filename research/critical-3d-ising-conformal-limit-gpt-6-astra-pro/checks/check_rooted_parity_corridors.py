"""Exact rooted parity/corridor and local-cycle checks. Run with uv run.

Integer/Fraction acceptance; source endpoints are fully averaged; no current
multiplicity cutoff. General proofs: work/rooted-parity-corridors.md.
"""
from __future__ import annotations
import argparse
from collections import Counter, defaultdict
from fractions import Fraction as Q
import hashlib
import itertools
import json
import math
from pathlib import Path

BASELINE='c5f5a1bbdbbd72bb07e620e0f8ff601186905777'
COUNTS=Counter()


def require(v,why):
    if not v: raise AssertionError(why)


def bits(mask):
    while mask:
        b=mask&-mask
        yield b.bit_length()-1
        mask^=b


def subsets(mask):
    s=mask
    while True:
        yield s
        if s==0: break
        s=(s-1)&mask


def components(n,edges,mask):
    parent=list(range(n))
    def root(i):
        while parent[i]!=i:
            parent[i]=parent[parent[i]];i=parent[i]
        return i
    for e in bits(mask):
        i,j=edges[e];parent[root(i)]=root(j)
    return tuple(root(i)for i in range(n))


def boundary(edges,mask):
    b=0
    for e in bits(mask):
        i,j=edges[e];b^=(1<<i)^(1<<j)
    return b


def spin_data(n,edges,t,source):
    p,q=t.numerator,t.denominator;rows=[]
    for s in itertools.product((-1,1),repeat=n):
        mass=math.prod(q+p*s[i]*s[j]for i,j in edges)
        x=sum(a*b for a,b in zip(source,s));rows.append((s,mass,x))
    z=sum(r[1]for r in rows)
    def ex(fn): return sum((Q(m,z)*fn(s,x)for s,m,x in rows),Q(0))
    G=[[ex(lambda s,x,i=i,j=j:s[i]*s[j])for j in range(n)]for i in range(n)]
    F=[ex(lambda s,x,i=i:x*s[i])for i in range(n)]
    V=ex(lambda s,x:x*x);D=3*V*V-ex(lambda s,x:x**4)
    COUNTS['spin_configurations']+=len(rows)
    require(0<=D<=2*sum(f**4 for f in F),'tree bound, finite regression')
    COUNTS['tree_bound_regressions']+=1
    return G,V,D


def short_paths(edges,base,ca,cb,comp):
    """Exact maximum count of optional-edge-disjoint paths of length <=2.

    Length is measured after contracting EVERY mandatory component. For unequal
    couplings this canonical packing remains valid, but is not weight-optimal.
    """
    direct=[];left=defaultdict(list);right=defaultdict(list)
    for e,(i,j)in enumerate(edges):
        if base>>e&1: continue
        a,b=comp[i],comp[j]
        if a==b: continue
        if {a,b}=={ca,cb}: direct.append((e,))
        elif ca in(a,b): left[b if a==ca else a].append(e)
        elif cb in(a,b): right[b if a==cb else a].append(e)
    paths=direct[:]
    for c in sorted(left.keys()&right.keys()):
        paths+=list(zip(sorted(left[c]),sorted(right[c])))
    used=[e for path in paths for e in path]
    require(len(set(used))==len(used),'disjoint optional edges')
    require(all(not(base>>e&1)for e in used),'only optional edges charged')
    return paths,len(direct),len(paths)-len(direct)


def cycle_orbits(edges,t,cycles,weights):
    if not cycles:return
    used=0;pivots=[]
    for cycle in cycles:
        require(boundary(edges,cycle)==0,'cycle boundary')
        require(not used&cycle,'edge-disjoint cycles')
        used|=cycle;pivots.append(next(bits(cycle)))
    k=len(cycles);groups=defaultdict(dict)
    for eta,mass in weights.items():
        rep=eta;code=0
        for j,(cycle,e)in enumerate(zip(cycles,pivots)):
            if eta>>e&1:rep^=cycle;code|=1<<j
        groups[boundary(edges,eta),rep][code]=mass
    for table in groups.values():
        require(len(table)==1<<k,'entire affine cycle orbit')
        z=sum(table.values())
        probs=[Q(sum(m for c,m in table.items()if c>>j&1),z)for j in range(k)]
        for j,prob in enumerate(probs):
            r=t**cycles[j].bit_count();low=r/(1+r)
            require(low<=prob<=1-low,'cycle odds bounds')
        for code,mass in table.items():
            prod=math.prod(probs[j]if code>>j&1 else 1-probs[j]for j in range(k))
            require(Q(mass,z)==prod,'conditional orbit factorization')
            COUNTS['cycle_orbit_factorizations']+=1
        COUNTS['cycle_orbits']+=1


def analyze(name,n,edges,t,source,cycles=()):
    m=len(edges);allmask=(1<<m)-1;p,q=t.numerator,t.denominator
    comps=[components(n,edges,mask)for mask in range(1<<m)]
    weights={s:p**s.bit_count()*q**(m-s.bit_count())for s in range(1<<m)}
    tables=defaultdict(list)
    for s,mass in weights.items():tables[boundary(edges,s)].append((s,mass))
    z0=sum(m for _,m in tables[0]);G,V,D=spin_data(n,edges,t,source)
    rows=[]
    for src,table in tables.items():
        if src.bit_count()not in(0,2):continue
        for mask,mass in table:
            if src==0:
                byroot=defaultdict(int)
                for i,w in enumerate(source):byroot[comps[mask][i]]+=w*w
                rows.extend((mask,r,mass*w)for r,w in byroot.items()if w)
            else:
                i,j=list(bits(src));w=2*source[i]*source[j]
                if w:rows.append((mask,comps[mask][i],mass*w))
    norm=sum(r[2]for r in rows)
    require(Q(norm,z0)==V,'complete same-source normalization')
    for i in range(n):
        for j in range(n):
            require(Q(sum(v for _,v in tables[(1<<i)^(1<<j)]),z0)==G[i][j],'parity/spin pair equality')
            COUNTS['pair_normalizers']+=1
    cycle_orbits(edges,t,cycles,weights)
    groups=defaultdict(int);raw=Counter();odd=0
    piv=sum(1<<next(bits(c))for c in cycles)
    for eta,a,wa in rows:
        for zet,c,wc in rows:
            mass=wa*wc;base=eta|zet;cc=comps[base]
            raw[(eta&zet&piv).bit_count()]+=mass
            ra,rc=sorted((cc[a],cc[c]))
            if ra==rc:odd+=mass
            else:groups[base,ra,rc]+=mass
    COUNTS['source_parity_pair_states']+=len(rows)**2
    theta=Q(odd,norm*norm);delta=D/(2*V*V)
    require(2*delta<=3*theta<=3*delta,'same-source comparison')
    COUNTS['same_source_comparisons']+=1
    if cycles:
        ell=cycles[0].bit_count()
        require(all(c.bit_count()==ell for c in cycles),'common cycle length')
        prob=(t**ell/(1+t**ell))**2;k=len(cycles)
        for j in range(k+1):
            tail=sum(math.comb(k,i)*prob**i*(1-prob)**(k-i)for i in range(j,k+1))
            got=Q(sum(m for i,m in raw.items()if i>=j),norm*norm)
            require(got>=tail,'common-edge binomial tail domination')
            COUNTS['background_binomial_checks']+=1
    aa,bb=p*p,q*q;common=bb**m
    decor=0;corr=0;c1=0;c2=0
    for(base,ra,rc),mass in groups.items():
        paths,k1,k2=short_paths(edges,base,ra,rc,comps[base]);used=k1+2*k2
        gscaled=(bb**used-(bb-aa)**k1*(bb*bb-aa*aa)**k2)*bb**(m-used)
        missing=allmask^base;r=missing.bit_count();rel=0
        for selected in subsets(missing):
            cc=comps[base|selected]
            if cc[ra]==cc[rc]:
                j=selected.bit_count();rel+=aa**j*(bb-aa)**(r-j)
        relscaled=rel*bb**(m-r)
        require(0<=gscaled<=relscaled<=common,'conditional reliability minorant')
        for path in paths:
            cc=comps[base|sum(1<<e for e in path)]
            require(cc[ra]==cc[rc],'corridor really joins marked cores')
        decor+=mass*relscaled;corr+=mass*gscaled;c1+=mass*k1;c2+=mass*k2
        COUNTS['conditional_reliability_certificates']+=1
    full=theta+Q(decor,norm*norm*common);C=Q(corr,norm*norm*common)
    require(full==delta,'decorated parity identity equals direct spin defect')
    require(delta>=theta+C and delta>=3*C,'source-averaged corridor bound')
    COUNTS['physical_current_identities']+=1;COUNTS['rooted_source_bounds']+=1
    return dict(model=name,vertices=n,edges=m,tanhK=str(t),delta=str(delta),theta_odd=str(theta),corridor_C=str(C),lower_3C=str(3*C),mean_direct_edges=str(Q(c1,norm*norm)),mean_two_step_paths=str(Q(c2,norm*norm)))


def fibers():
    tests=[('even_path',4,[(0,1),(1,2),(2,3)],[2,2,2],[0,0,3,3]),
           ('odd_star',4,[(0,1),(0,2),(0,3)],[1,1,1],[0,1,2,3]),
           ('cycle_repeated',4,[(0,1),(1,2),(2,3),(3,0)],[1,1,1,1],[0,0,2,2]),
           ('mixed_cycle',4,[(0,1),(1,2),(2,3),(3,0)],[2,1,2,1],[0,1,2,3])]
    out=[]
    for name,n,edges,counts,marks in tests:
        links=[e for e,k in enumerate(counts)for _ in range(k)]
        mask=sum(1<<e for e,c in enumerate(counts)if c)
        N=2**(len(links)-n+len(set(components(n,edges,mask))))
        fs=[];hs=[]
        for i,j,k,l in[(0,1,2,3),(0,2,1,3),(0,3,1,2)]:
            f=h=0
            for colors in itertools.product((0,1),repeat=len(links)):
                red=[0]*len(edges)
                for e,c in zip(links,colors):red[e]+=c
                m1=sum(1<<e for e,r in enumerate(red)if r%2)
                m2=sum(1<<e for e,(r,t)in enumerate(zip(red,counts))if(t-r)%2)
                if boundary(edges,m1)!=((1<<marks[i])^(1<<marks[j])):continue
                f+=1;cc=components(n,edges,m1|m2);h+=cc[marks[i]]==cc[marks[k]]
            require(f==N,'raw source allocation fiber sizes');fs.append(f);hs.append(h)
            COUNTS['raw_fiber_channels']+=1
        require(2*N<=sum(hs)<=3*N,'fiberwise comparison')
        out.append(dict(case=name,fiber_sizes=fs,odd_counts=hs))
    return out


def guards():
    p=Q(1,4);actual=2*p**3-p**5;false=2*p**3-p**6
    require(false-actual==Q(3,4096),'shared optional edge guard')
    require(3*p>p,'fixed aa|bb channel does not support factor three')
    t=Q(1,8);chi=1+6*t/(1-5*t)
    require(chi==3 and chi**4==81,'fixed cubic high-temperature constants')
    cs=[]
    for L in range(2,10):
        squares=[]
        for z in range(L):
            for x in range(0,L-1,2):
                for y in range(0,L-1,2):
                    v=[(x,y,z),(x+1,y,z),(x+1,y+1,z),(x,y+1,z)]
                    squares.append({tuple(sorted((v[j],v[(j+1)%4])))for j in range(4)})
        flat=[e for c in squares for e in c]
        require(len(flat)==len(set(flat)),'cubic edge-disjoint squares')
        require(len(squares)==L*(L//2)**2,'cubic exact square count');cs.append([L,len(squares)])
    COUNTS['all_size_algebra_guards']+=3;COUNTS['cubic_count_checks']+=len(cs)
    return dict(shared_corridor_overstatement=str(false-actual),fixed_channel_physical=str(p),invalid_fixed_channel_bound=str(3*p),high_temperature_tanhK='1/8',susceptibility_bound='3',uniform_source_delta_bound='81/n',cycle_bit_lower=str(t**4/(1+t**4)),common_edge_lower=str((t**4/(1+t**4))**2),cubic_cycle_counts=cs)


def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--write-results',type=Path);args=parser.parse_args()
    square=[(0,1),(1,2),(2,3),(3,0)]
    ladder=[(0,1),(2,3),(4,5),(0,2),(1,3),(2,4),(3,5)]
    cube=[(i,j)for i in range(8)for j in range(i+1,8)if(i^j).bit_count()==1]
    faces=tuple(sum(1<<e for e,(i,j)in enumerate(cube)if i//4==j//4==bit)for bit in(0,1))
    models=[('edge',2,[(0,1)],Q(1,2),[1,1],()),('hidden_path',4,[(0,1),(1,2),(2,3)],Q(1,3),[1,0,0,2],()),('square',4,square,Q(1,3),[1]*4,(15,)),('square_leaf',5,square+[(3,4)],Q(1,4),[0,1,2,0,1],(15,)),('shared_squares',6,ladder,Q(1,4),[1,2,1,1,0,1],()),('independent_squares',8,square+[(4,5),(5,6),(6,7),(7,4)],Q(1,3),[1]*8,(15,240)),('cube',8,cube,Q(1,4),[1]*8,faces),('cube_high_temperature',8,cube,Q(1,8),[1]*8,faces)]
    examples=[analyze(*row)for row in models];f=fibers();g=guards()
    report=dict(all_checks_passed=True,baseline=BASELINE,arithmetic='Integer/Fraction; full spin/parity sums and Bernoulli reliability; no multiplicity cutoff.',counts=dict(sorted(COUNTS.items())),examples=examples,raw_fiber_checks=f,guards=g,scope=['Finite tests supplement the written proofs.','The high-temperature cubic family is not the critical state.','No critical rooted corridor abundance is proved.','The old optimal-cut theorem is not re-certified here.'],script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    text=json.dumps(report,indent=2,sort_keys=True)+'\n'
    if args.write_results:args.write_results.parent.mkdir(parents=True,exist_ok=True);args.write_results.write_text(text)
    print(text,end='')


if __name__=='__main__':main()
