"""Exact finite checks for source-averaged current augmentation.

Run with uv run --offline python checks/check_source_averaged_current_transfer.py.
All partition/current calculations use rational arithmetic. Current edge weights
are summed by parity and support, never cut off at a maximum multiplicity.
"""
from __future__ import annotations
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod
from pathlib import Path
import hashlib
import json

UNIT = Path(__file__).resolve().parents[1]
COUNTS = Counter()


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def subsets(mask: int):
    sub = mask
    while sub:
        yield sub
        sub = (sub - 1) & mask


def induced_data(n, edges, ts, w):
    """Compute W(S)=Z_empty(S)^2 and source variance in every induced graph."""
    require(len(edges) == len(ts) and len(w) == n, 'input lengths')
    require(all(0 <= t < 1 for t in ts), 'finite nonnegative couplings')
    require(all(x >= 0 for x in w) and any(w), 'positive source')
    size = 1 << n
    W, V = [Q(1)] * size, [Q(0)] * size
    G = [[Q(0) for _ in range(n)] for _ in range(n)]
    fourth = None
    for mask in range(1, size):
        verts = [i for i in range(n) if mask >> i & 1]
        inside = [(i, j, t) for (i, j), t in zip(edges, ts)
                  if mask >> i & 1 and mask >> j & 1]
        z = Q(0)
        second = Q(0)
        fourth_sum = Q(0)
        gsum = [[Q(0) for _ in range(n)] for _ in range(n)]
        for signs in product((-1, 1), repeat=len(verts)):
            spin = dict(zip(verts, signs))
            weight = prod(t.denominator + t.numerator * spin[i] * spin[j]
                          for i, j, t in inside)
            m = sum(w[i] * spin[i] for i in verts)
            z += weight
            second += weight * m * m
            if mask == size - 1:
                fourth_sum += weight * m**4
                for i in range(n):
                    for j in range(n):
                        gsum[i][j] += weight * spin[i] * spin[j]
            COUNTS['induced_spin_configurations'] += 1
        W[mask] = z*z / (4**len(verts) * prod(t.denominator**2 - t.numerator**2
                                            for _, _, t in inside))
        V[mask] = second / z
        if mask == size - 1:
            G = [[x / z for x in row] for row in gsum]
            fourth = fourth_sum / z
    require(fourth is not None, 'nonempty graph')
    return W, V, G, 3*V[-1]**2 - fourth


def component_recurrence(n, W, V):
    A = [Q(0)] * (1 << n)
    for mask in range(1, 1 << n):
        A[mask] = W[mask] * V[mask] - sum(
            A[sub] * W[mask ^ sub] for sub in subsets(mask) if sub != mask)
        require(A[mask] >= 0, 'connected source weight nonnegative')
        COUNTS['connected_component_coefficients'] += 1
    full = (1 << n) - 1
    law = [A[sub] * W[full ^ sub] / (W[full] * V[full]) for sub in range(1 << n)]
    require(sum(law) == 1, 'source cluster normalization')
    return A, law


def direct_current_law(n, edges, ts, w):
    """Independent oracle: five rational states per edge for TWO currents."""
    states = []
    for t in ts:
        c = 1-t*t
        # open, first parity, second parity, unnormalized joint edge weight
        states.append([(0,0,0,Q(1)), (1,0,0,t*t/c), (1,1,0,t/c),
                       (1,0,1,t/c), (1,1,1,t*t/c)])
    law = [Q(0)]*(1 << n)
    for choices in product(*states):
        parity1 = parity2 = 0
        adj = [[] for _ in range(n)]
        weight = Q(1)
        for (u,v), (opened,a,b,p) in zip(edges,choices):
            weight *= p
            if not weight:
                break
            if opened:
                adj[u].append(v); adj[v].append(u)
            if a:
                parity1 ^= (1 << u) | (1 << v)
            if b:
                parity2 ^= (1 << u) | (1 << v)
        COUNTS['five_state_current_assignments'] += 1
        if not weight or parity2 or parity1.bit_count() not in (0,2):
            continue
        def component(x):
            seen = {x}; queue = [x]
            for u in queue:
                for v in adj[u]:
                    if v not in seen:
                        seen.add(v);queue.append(v)
            return sum(1 << i for i in seen)
        if parity1:
            x,y = [i for i in range(n) if parity1 >> i & 1]
            comp = component(x)
            require(comp >> y & 1, 'two odd sources in same union component')
            law[comp] += 2*w[x]*w[y]*weight
        else:
            # Empty parity does not remove the marked repeated endpoint.
            for x in range(n):
                law[component(x)] += w[x]**2*weight
    normalizer = sum(law)
    require(normalizer > 0, 'positive current source normalizer')
    return [p/normalizer for p in law], normalizer


def inspect_model(name, n, edges, ts, w, brute=False, forest=False):
    W,V,G,D = induced_data(n,edges,ts,w)
    A,law = component_recurrence(n,W,V)
    full = (1 << n)-1
    delta = D/(2*V[-1]**2)
    deletion = sum(law[S]*(1-V[full ^ S]/V[-1]) for S in range(1 << n))
    require(deletion == delta, 'exact source deletion identity')
    disjoint = compensation = physical_disjoint = Q(0)
    for S in subsets(full):
        for T in subsets(full ^ S):
            R = W[full]*W[full ^ S ^ T]/(W[full ^ S]*W[full ^ T])
            require(R >= 1, 'induced partition supermodularity ratio')
            disjoint += law[S]*law[T]
            compensation += law[S]*law[T]*(R-1)
            physical_disjoint += A[S]*A[T]*W[full ^ S ^ T]/(W[full]*V[-1]**2)
            COUNTS['disjoint_partition_ratios'] += 1
    collision = 1-disjoint
    require(1-delta == physical_disjoint, 'two connected source blocks identity')
    require(collision-delta == compensation, 'exact augmentation compensation')
    F = [sum(w[j]*G[i][j] for j in range(n)) for i in range(n)]
    for i in range(n):
        require(sum(law[S] for S in subsets(full) if S >> i & 1) == F[i]**2/V[-1],
                'source averaged one visit')
        COUNTS['one_visit_identities'] += 1
    if brute:
        other,Z = direct_current_law(n,edges,ts,w)
        require(other == law, 'independent parity/support oracle')
        require(Z == W[-1]*V[-1], 'untruncated joint current normalization')
        COUNTS['independent_current_oracles'] += 1
    result = {'name':name,'vertices':n,'edges':len(edges),'delta':str(delta),
              'augmented_collision':str(collision),'compensation':str(compensation)}
    if forest:
        adj = [[] for _ in range(n)]
        for e,(i,j) in enumerate(edges):
            adj[i].append((j,e));adj[j].append((i,e))
        def side_and_potential(root, blocked):
            potential = Q(0); queue = [(root,-1,Q(1))];seen=set()
            for v,parent,corr in queue:
                require(v not in seen,'forest topology')
                seen.add(v);potential += w[v]*corr
                for z,e in adj[v]:
                    if e != blocked and z != parent:
                        queue.append((z,v,corr*ts[e]))
            return seen,potential
        edgeD = gap = Q(0)
        for e,((i,j),t) in enumerate(zip(edges,ts)):
            left,a = side_and_potential(i,e);right,b = side_and_potential(j,e)
            require(not left & right,'cut components disjoint')
            edgeD += 2*t*(1-t*t)*(a**3*b+a*b**3)
            gap += 2*t*t*(1-t*t)*a*a*b*b/V[-1]**2
            COUNTS['tree_edge_potential_terms'] += 1
        localD = 2*sum(wi*fi**3 for wi,fi in zip(w,F))
        require(D == localD+edgeD, 'positive cavity fourth cumulant formula')
        require(gap == collision-delta, 'tree averaged connector correction')
        tmax = max(ts,default=Q(0))
        require(gap <= tmax*delta, 'uniform source averaged tree transfer')
        require(delta <= collision <= (1+tmax)*delta,'tree bounds')
        # A second, directly recursive third-derivative calculation.
        def cavity(v,parent):
            a=w[v];b=Q(0)
            for z,e in adj[v]:
                if z == parent:continue
                az,bz=cavity(z,v);t=ts[e]
                a+=t*az;b+=t*bz+t*(1-t*t)*az**3
            return a,b
        recursiveD = Q(0)
        for i in range(n):
            a,b=cavity(i,-1);require(a==F[i],'cavity first derivative')
            recursiveD+=2*w[i]*(a**3+b)
        require(recursiveD==D,'cavity third derivative vs direct moments')
        COUNTS['tree_transfer_models']+=1
        result['tree_local_D']=str(localD);result['tree_edge_D']=str(edgeD)
        result['proved_transfer_factor']=str(1+tmax)
    COUNTS['models']+=1
    return result


def gap_checks():
    examples=[]
    for L in range(1,7):
        for q in [Q(1,16),Q(1,4),Q(49,64)]:
            qs=[q]*L
            if q==Q(1,16):qs=[Q(1,(i+2)**2) for i in range(L)]
            direct=Q(0)
            for left in product((0,1),repeat=L):
                pl=prod(q if bit else 1-q for q,bit in zip(qs,left))
                reach=0
                while reach<L and left[reach]:reach+=1
                for right in product((0,1),repeat=L):
                    pr=prod(q if bit else 1-q for q,bit in zip(qs,right))
                    rreach=L
                    while rreach>0 and right[rreach-1]:rreach-=1
                    if reach>=rreach:direct+=pl*pr
                    COUNTS['independent_gap_percolation_assignments']+=1
            bare=prod(qs)
            require(direct==bare*(1+sum(1-q for q in qs)), 'exact fixed-pair connector formula')
            COUNTS['fixed_pair_path_formulas']+=1
    for L in [1,2,4,16,64,256]:
        q=Q(1,4);ratio=1+L*(1-q)
        examples.append({'gap_edges':L,'tanh_coupling':'1/2','bare_probability':str(q**L),
                         'ratio_augmented_to_bare':str(ratio)})
    return examples


def main():
    models=[]
    graphs=[('single',1,[],True),('independent-four',4,[],True),
            ('edge',2,[(0,1)],True),('path-four',4,[(0,1),(1,2),(2,3)],True),
            ('star-five',5,[(0,i) for i in range(1,5)],True),
            ('binary-tree-seven',7,[(i,(i-1)//2) for i in range(1,7)],True),
            ('triangle',3,[(0,1),(1,2),(0,2)],False),
            ('square',4,[(0,1),(1,2),(2,3),(0,3)],False),
            ('diamond',4,[(0,1),(1,2),(2,3),(0,3),(0,2)],False),
            ('complete-four',4,list(combinations(range(4),2)),False),
            ('cubic-cell',8,[(i,j) for i,j in combinations(range(8),2) if (i^j).bit_count()==1],False)]
    for name,n,edges,forest in graphs:
        for variation in range(2):
            ts=[Q(1,2) if variation==0 else Q(1+(e%3),5) for e in range(len(edges))]
            w=[Q(1) if variation==0 else (Q(0) if i%3==1 else Q(i+1,2)) for i in range(n)]
            models.append(inspect_model(name+('-uniform' if not variation else '-inhomogeneous'),
                                        n,edges,ts,w,brute=len(edges)<=5,forest=forest))
    require(models[4]['delta']=='5/6' and models[4]['augmented_collision']=='7/8',
            'predecessor one-edge regression')
    path=gap_checks()
    # No source-averaged theorem on graphs with loops is silently certified.
    report={'all_exact_checks_passed':True,'arithmetic':'Exact rational spin partitions and finite parity/support sums, with no current multiplicity cutoff or floating sign test.',
            'counts':dict(sorted(COUNTS.items())), 'models':models,'fixed_pair_unbounded_ratio_family':path,
            'negative_controls':['coefficient-one same-source transfer rejected by one edge',
                                 'any uniform fixed-four-source linear reverse rejected by homogeneous paths',
                                 'empty source parity is not an absent marked vertex'],
            'scope':'General finite recurrence and listed algebra checks; the written forest proof supplies an all-size source-averaged factor below two. No general-loop reverse inequality, infinite-volume current tightness, original critical defect lower bound, or independent/formal certification.',
            'proof_sha256':hashlib.sha256((UNIT/'work/source-averaged-current-transfer.md').read_bytes()).hexdigest(),
            'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    print(json.dumps(report,indent=2,sort_keys=True))

if __name__=='__main__':main()
