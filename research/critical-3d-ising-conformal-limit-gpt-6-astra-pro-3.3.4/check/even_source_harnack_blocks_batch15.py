"""Exact finite certificates for HC7--HC15; run with uv run python."""
from collections import Counter, defaultdict
from itertools import combinations, permutations
import json
from hashlib import sha256

def make_poly(n, edges):
    out = {s: [] for s in range(1 << n) if s.bit_count() % 2 == 0}
    for m in range(1 << len(edges)):
        s = code = 0
        for e, (i, j) in enumerate(edges):
            if m >> e & 1:
                s ^= (1 << i) | (1 << j)
                code += 1 << (2 * e)
        out[s].append(code)
    return out

def harnack_poly(n, edges, labels=(0,1,2,3,4)):
    p = make_poly(n, edges)
    x,y,b,c,d=labels
    def s(*v):
        z=0
        for i in v: z ^= 1<<i
        return z
    terms=[(1,(0,s(y,b),s(c,d))),(1,(0,s(y,c),s(b,d))),
           (1,(0,s(y,d),s(b,c))),(-1,(0,0,s(y,b,c,d))),
           (-1,(s(x,y),s(x,b),s(c,d))),(-1,(s(x,y),s(x,c),s(b,d))),
           (-1,(s(x,y),s(x,d),s(b,c))),(1,(s(x,y),0,s(x,b,c,d)))]
    out=Counter()
    for sign,(i,j,k) in terms:
        ij=Counter(a+b for a in p[i] for b in p[j])
        for a,v in ij.items():
            for b in p[k]:out[a+b]+=sign*v
    return {a:v for a,v in out.items() if v}

def reps(n, autos):
    configs={(x,y,*b) for x in range(n) for y in range(n) if x!=y
             for b in combinations([z for z in range(n) if z not in (x,y)],3)}
    todo=set(configs);out=[]
    while todo:
        v=min(todo)
        orb={(p[v[0]],p[v[1]],*sorted(p[z] for z in v[2:])) for p in autos}
        assert orb <= configs and orb <= todo
        out.append((v,len(orb)));todo-=orb
    assert sum(size for _,size in out)==len(configs)
    return out

def bernstein(n,edges,labels):
    poly=harnack_poly(n,edges,labels)
    m=len(edges);groups=defaultdict(lambda:[0]*(1<<m))
    for code,c in poly.items():
        low=high=0
        for j in range(m):
            z=code>>(2*j)&3
            low|=(z&1)<<j;high|=(z>>1)<<j
        groups[low][high]+=c
    negatives=[];pos=zero=0;maxc=0;dig=sha256()
    for low in sorted(groups):
        v=groups[low]
        for j in range(m):
            step=1<<j
            for base in range(0,1<<m,2*step):
                for q in range(step):v[base+step+q]+=v[base+q]
        dig.update((str(low)+':'+','.join(map(str,v))+'\n').encode())
        pos+=sum(a>0 for a in v);zero+=sum(a==0 for a in v)
        maxc=max(maxc,max(v))
        for mask,a in enumerate(v):
            if a<0:negatives.append((low,mask,a))
    return dict(labels=labels,monomial_terms=len(poly),nonzero_parity_groups=len(groups),
                corner_coefficients=len(groups)*(1<<m),positive=pos,zero=zero,
                negative=len(negatives),max=maxc,sha256_ordered_corner_stream=dig.hexdigest(),
                first_negative=negatives[:3])


def polynomial_product(*factors):
    answer={0:1}
    for factor in factors:
        nxt=Counter()
        for a,x in answer.items():
            for b,y in factor.items():
                assert all(((a>>(2*j))&3)+((b>>(2*j))&3)<=3 for j in range(5))
                nxt[a+b]+=x*y
        answer={a:c for a,c in nxt.items() if c}
    return answer

def monomial(powers,coefficient=1):
    return {sum(p<<(2*j) for j,p in enumerate(powers)):coefficient}

def add_polynomials(*terms):
    p=Counter()
    for t in terms:p.update(t)
    return {a:c for a,c in p.items() if c}

def cycle_identities():
    edges=[(i,(i+1)%5) for i in range(5)]
    a2={0:1,1<<1:-1}
    de2={0:1,(2<<(2*3))+(2<<(2*4)):-1}
    b2={0:1,2<<(2*1):-1}
    e2={0:1,2<<(2*4):-1}
    first=polynomial_product(monomial((0,1,1,0,0),2),a2,de2,
        add_polynomials(monomial((1,1,0,0,1)),monomial((0,0,1,1,0))))
    adjacent=harnack_poly(5,edges,(0,1,2,3,4))
    assert first==adjacent
    second=add_polynomials(first,polynomial_product(
        monomial((1,0,1,1,0),2),b2,e2,
        add_polynomials(monomial((0,0,0,1,1)),monomial((1,1,1,0,0)))))
    separated=harnack_poly(5,edges,(0,2,1,3,4))
    assert second==separated
    badcode=sum(p<<(2*j) for j,p in enumerate((3,2,1,0,1)))
    assert adjacent[badcode]==-2
    return dict(adjacent_full_polynomial_identity=True,
                one_intervening_mark_full_polynomial_identity=True,
                adjacent_monomial_terms=len(adjacent),
                adjacent_negative_terms=sum(c<0 for c in adjacent.values()),
                separated_monomial_terms=len(separated),
                negative_example_powers=[3,2,1,0,1],negative_example_coefficient=-2)

def spin_calibration(n,edges):
    # One exact, nonuniform, strictly positive rational vector for this graph.
    m=len(edges);den=2*m+3;nums=list(range(1,m+1))
    parts=make_poly(n,edges)
    spins=[tuple(1 if mask>>i&1 else -1 for i in range(n)) for mask in range(1<<n)]
    weights=[]
    for s in spins:
        w=1
        for e,(i,j) in enumerate(edges):w*=den+nums[e]*s[i]*s[j]
        weights.append(w)
    checks=0
    for source,terms in parts.items():
        high_temp=0
        for code in terms:
            v=1
            for j in range(m):v*=nums[j] if code>>(2*j)&1 else den
            high_temp+=v
        direct=0
        for s,w in zip(spins,weights):
            sign=1
            for j in range(n):
                if source>>j&1:sign*=s[j]
            direct+=w*sign
        assert direct==(1<<n)*high_temp
        checks+=1
    return dict(n=n,edges=edges,tanh_numerators=nums,tanh_denominator=den,
                spin_configurations=len(spins),source_partition_identities=checks,
                all_exact=True)

def main():
    k33=[]
    for p in permutations(range(3)):
        for q in permutations(range(3,6)):
            k33.append((*p,*q));k33.append(tuple(z+3 for z in p)+tuple(z-3 for z in q))
    cube=[]
    for p in permutations(range(3)):
        for v in range(8):cube.append(tuple(sum(((x>>j)&1)<<p[j] for j in range(3))^v for x in range(8)))
    graphs=[('K5',5,list(combinations(range(5),2)),list(permutations(range(5)))),
            ('K3,3',6,[(i,j) for i in range(3) for j in range(3,6)],k33),
            ('cube',8,[(i,i^(1<<j)) for i in range(8) for j in range(3) if i<(i^(1<<j))],cube)]
    results=[]
    for name,n,edges,autos in graphs:
        es={tuple(sorted(e)) for e in edges}
        assert len(set(autos))==len(autos)
        for p in autos:
            assert sorted(p)==list(range(n))
            assert {tuple(sorted((p[i],p[j]))) for i,j in edges}==es
        rs=[]
        for labels,size in reps(n,autos):
            r=bernstein(n,edges,labels);r['orbit_size']=size;rs.append(r)
            assert r['negative'] == 0
        results.append(dict(graph=name,n=n,edges=edges,automorphisms=len(autos),orbits=len(rs),
                            configurations=sum(r['orbit_size'] for r in rs),certificates=rs))
    return results

if __name__=='__main__':
    certificates=main()
    calibrations=[spin_calibration(g['n'],g['edges']) for g in certificates]
    result=dict(schema='even-source-harnack-blocks-batch15-v1',
                arithmetic='unbounded Python integers; no floating point',
                cycle=cycle_identities(),blocks=certificates,
                independent_spin_calibrations=calibrations)
    print(json.dumps(result,indent=2))
