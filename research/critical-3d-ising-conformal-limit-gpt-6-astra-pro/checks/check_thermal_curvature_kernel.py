"""Exact scalar thermal-curvature and local-energy checks.

Run with: uv run --offline python checks/check_thermal_curvature_kernel.py
Finite rational regressions complement, not replace, the analytic limit proof.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from collections import defaultdict, deque
from fractions import Fraction as Q
from functools import lru_cache
from math import comb
from pathlib import Path

BASELINE = '13fb0448ffbdd40e7627c33f506bc4b407d79aae'
COUNTS: dict[str, int] = defaultdict(int)


def require(value: bool, message: str) -> None:
    if not value:
        raise AssertionError(message)


def product(values):
    result = Q(1)
    for value in values:
        result *= value
    return result


def spins(n, edges, weights):
    rows = []
    for ss in itertools.product((-1, 1), repeat=n):
        mass = 1
        for i, j, t in edges:
            mass *= t.denominator+t.numerator*ss[i]*ss[j]
        magnet = sum((w*s for w, s in zip(weights, ss)), Q(0))
        rows.append((ss, mass, magnet))
    normalizer = sum(p for _, p, _ in rows)
    law = [(ss, Q(p, normalizer), m) for ss, p, m in rows]
    COUNTS['spin_configurations'] += len(rows)
    return law


def expect(law, fn):
    return sum((p*fn(s, m) for s, p, m in law), Q(0))


def hinge_kernel(law, edge):
    i, j, _ = edge
    g = expect(law, lambda s, m: s[i]*s[j])
    signed = defaultdict(Q)
    for s, p, m in law:
        signed[m] += p*(s[i]*s[j]-g)
    require(sum(signed.values()) == 0, 'score has total mass zero')
    require(sum(m*p for m, p in signed.items()) == 0, 'score has first moment zero')
    nodes = sorted(signed)
    values = [sum((p*max(m-x, 0) for m, p in signed.items()), Q(0)) for x in nodes]
    require(all(v >= 0 for v in values), 'all hinge responses nonnegative')
    require(values[0] == values[-1] == 0, 'compact kernel endpoints')
    for x, v in zip(nodes, values):
        require(v == values[nodes.index(-x)], 'symmetric curvature kernel')
    COUNTS['hinge_knots'] += len(nodes)
    return signed, nodes, values


def integral_power(nodes, values, k):
    """Integrate t^k times the linearly interpolated kernel, exactly."""
    answer = Q(0)
    for left, right, vl, vr in zip(nodes, nodes[1:], values, values[1:]):
        slope = (vr-vl)/(right-left)
        intercept = vl-slope*left
        answer += slope*(right**(k+2)-left**(k+2))/(k+2)
        answer += intercept*(right**(k+1)-left**(k+1))/(k+1)
    return answer


def components(n, edges, mask):
    parent = list(range(n))
    def root(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v
    for e, (i, j, _) in enumerate(edges):
        if mask >> e & 1:
            parent[root(i)] = root(j)
    result = defaultdict(list)
    for i in range(n):
        result[root(i)].append(i)
    return tuple(tuple(v) for v in result.values())


def fk(n, edges):
    """Independent q=2 random-cluster weights using p=2*t/(1+t)."""
    masses = {}
    for mask in range(1 << len(edges)):
        c = components(n, edges, mask)
        mass = 2**len(c)
        for e, (_, _, t) in enumerate(edges):
            mass *= 2*t.numerator if mask >> e & 1 else t.denominator-t.numerator
        if mass:
            masses[mask] = mass
    normalizer = sum(masses.values())
    return {s: Q(p, normalizer) for s, p in masses.items()}


def nested_flow(lower, upper):
    """Integer maximum flow for the inclusion coupling, no sampling."""
    den = 1
    import math
    for p in list(lower.values())+list(upper.values()):
        den = math.lcm(den, p.denominator)
    low, high = list(lower), list(upper)
    end = 1+len(low)+len(high)
    graph = [[] for _ in range(end+1)]
    def add(a, b, capacity):
        forward = [b, len(graph[b]), capacity]
        backward = [a, len(graph[a]), 0]
        graph[a].append(forward); graph[b].append(backward)
        return forward
    for i, a in enumerate(low):
        add(0, 1+i, int(den*lower[a]))
    for j, b in enumerate(high):
        add(1+len(low)+j, end, int(den*upper[b]))
    arcs = {}
    for i, a in enumerate(low):
        for j, b in enumerate(high):
            if a & ~b == 0:
                arcs[a, b] = add(1+i, 1+len(low)+j, den)
    total = 0
    while True:
        pred = {0: None}; todo = deque([0])
        while todo and end not in pred:
            a = todo.popleft()
            for j, (b, _, cap) in enumerate(graph[a]):
                if cap and b not in pred:
                    pred[b] = a, j; todo.append(b)
        if end not in pred:
            break
        inc = den; b = end
        while b:
            a, j = pred[b]; inc = min(inc, graph[a][j][2]); b = a
        b = end
        while b:
            a, j = pred[b]; arc = graph[a][j]
            arc[2] -= inc; graph[b][arc[1]][2] += inc; b = a
        total += inc
    require(total == den, 'full monotone FK flow exists')
    atoms = {(a,b): Q(den-arc[2],den) for (a,b),arc in arcs.items() if arc[2] < den}
    require({a:sum(p for (c,d),p in atoms.items() if c==a) for a in low} == lower, 'lower FK marginal')
    require({b:sum(p for (c,d),p in atoms.items() if d==b) for b in high} == upper, 'upper FK marginal')
    COUNTS['nested_fk_atoms'] += len(atoms)
    return atoms


def check_coupling(n, edges, weights):
    low_edges = [(i,j,t/2) for i,j,t in edges]
    atoms = nested_flow(fk(n,low_edges), fk(n,edges))
    upper_spins, lower_spins = defaultdict(Q), defaultdict(Q)
    square_error = Q(0)
    for (lo,hi), mass in atoms.items():
        children, parents = components(n,edges,lo), components(n,edges,hi)
        child_weights = [sum((weights[i] for i in c),Q(0)) for c in children]
        for colors in itertools.product((-1,1), repeat=len(children)):
            tau = tuple(next(colors[k] for k,c in enumerate(children) if i in c) for i in range(n))
            lower_m = sum((weights[i]*tau[i] for i in range(n)),Q(0))
            plus = []
            for par in parents:
                eligible = [k for k,c in enumerate(children) if c[0] in par]
                weight = sum((child_weights[k] for k in eligible),Q(0))
                pp = (sum((child_weights[k] for k in eligible if colors[k]==1),Q(0))/weight
                      if weight else Q(1,2))
                plus.append(pp)
            conditional_mean = Q(0)
            for signs in itertools.product((-1,1),repeat=len(parents)):
                prob = product(plus[k] if s==1 else 1-plus[k] for k,s in enumerate(signs))
                if not prob:
                    continue
                sigma = tuple(next(signs[k] for k,c in enumerate(parents) if i in c) for i in range(n))
                m = sum((weights[i]*sigma[i] for i in range(n)),Q(0))
                conditional_mean += prob*m
                joint = mass*prob/Q(2**len(children))
                upper_spins[sigma] += joint; lower_spins[tau] += joint
                square_error += joint*(m-lower_m)**2
                COUNTS['colored_spin_coupling_atoms'] += 1
            require(conditional_mean == lower_m, 'exact positive-source martingale')
            COUNTS['conditional_source_martingales'] += 1
    highlaw, lowlaw = spins(n,edges,weights),spins(n,low_edges,weights)
    require(dict(upper_spins) == {s:p for s,p,m in highlaw}, 'full upper spin marginal')
    require(dict(lower_spins) == {s:p for s,p,m in lowlaw}, 'full lower spin marginal')
    diff = expect(highlaw,lambda s,m:m*m)-expect(lowlaw,lambda s,m:m*m)
    require(square_error == diff, 'source variance exactly equals transport cost')
    for center in (Q(-2),Q(-1,3),Q(0),Q(2,5),Q(3)):
        fun = lambda s,m:1/(1+(m-center)**2)
        require(abs(expect(highlaw,fun)-expect(lowlaw,fun)) <= diff, 'finite C2 comparison')
        COUNTS['finite_coupling_C2_checks'] += 1
    COUNTS['full_spin_marginal_pairs'] += 1


def check_quadratic_algebra(law,weights,g,defect):
    n=len(weights)
    a=[[weights[i]*weights[j]/(1+abs(i-j)) for j in range(n)] for i in range(n)]
    b=[[(-1)**(i+j)*weights[i]*weights[j]/(2+abs(i-j)) for j in range(n)] for i in range(n)]
    def value(mat,spin):
        return sum((mat[i][j]*spin[i]*spin[j] for i in range(n) for j in range(n)),Q(0))
    cache={}
    def moment(labels):
        mask=0
        for i in labels:mask^=1<<i
        if mask not in cache:
            cache[mask]=expect(law,lambda spin,m:product(spin[i] for i in range(n) if mask>>i&1))
        return cache[mask]
    ursell={}
    for i,j,k,l in itertools.product(range(n),repeat=4):
        u=moment((i,j,k,l))-g[i][j]*g[k][l]-g[i][k]*g[j][l]-g[i][l]*g[j][k]
        require(u<=0,'indexed fourth-Ursell sign')
        ursell[i,j,k,l]=u
        COUNTS['indexed_wick_square_cumulants']+=1
    for mat,other,c1,c2 in ((a,a,Q(1),Q(1)),(a,b,Q(1),Q(1,2)),(b,b,Q(1,2),Q(1,2))):
        ma=expect(law,lambda spin,m:value(mat,spin));mb=expect(law,lambda spin,m:value(other,spin))
        direct=expect(law,lambda spin,m:value(mat,spin)*value(other,spin))-ma*mb
        pairing=2*sum(mat[i][j]*other[k][l]*g[i][k]*g[j][l] for i,j,k,l in itertools.product(range(n),repeat=4))
        connected=sum(mat[i][j]*other[k][l]*u for (i,j,k,l),u in ursell.items())
        require(direct==pairing+connected,'independent quadratic covariance decomposition')
        require(abs(connected)<=c1*c2*defect,'dominated quadratic connected-error bound')
        COUNTS['quadratic_connected_error_checks']+=1
    f=[sum(g[i][j]*weights[j] for j in range(n)) for i in range(n)]
    qf=2*sum(a[i][j]*f[i]*f[j] for i in range(n) for j in range(n))
    response=expect(law,lambda spin,m:m*m*value(a,spin))-expect(law,lambda spin,m:m*m)*expect(law,lambda spin,m:value(a,spin))
    require(0<=qf-response<=defect,'finite mesoscopic source form-factor bound')
    COUNTS['finite_composite_form_factor_checks']+=1


def analyze(name,n,edges,weights):
    law=spins(n,edges,weights)
    variance=expect(law,lambda s,m:m*m)
    defect=3*variance**2-expect(law,lambda s,m:m**4)
    response=[]
    f=[expect(law,lambda s,m,i=i:m*s[i]) for i in range(n)]
    g=[[expect(law,lambda s,m,i=i,j=j:s[i]*s[j]) for j in range(n)] for i in range(n)]
    for edge in edges:
        score,nodes,values=hinge_kernel(law,edge)
        q=sum((mass*m*m for m,mass in score.items()),Q(0));response.append(q)
        require(integral_power(nodes,values,0)==q/2,'total positive response mass')
        for k in range(2,11):
            direct=sum((mass*m**k for m,mass in score.items()),Q(0))
            reconstructed=k*(k-1)*integral_power(nodes,values,k-2)
            require(direct==reconstructed,'polynomial Peano response identity')
            COUNTS['exact_curvature_integrals'] += 1
        for center in (Q(-2),Q(-1,3),Q(0),Q(2,5),Q(3)):
            cov=sum((mass/(1+(m-center)**2) for m,mass in score.items()),Q(0))
            require(abs(cov)<=q,'bounded rational C2 response')
            COUNTS['bounded_C2_response_checks'] += 1
        if q==0:
            require(all(mass==0 for mass in score.values()),'zero response gives scalar independence')
            COUNTS['zero_response_independence_checks'] += 1
        COUNTS['edge_kernel_normalizations'] += 1
    if edges:
        m=len(edges)
        bcov=[[expect(law,lambda s,x,i=i,j=j,k=k,l=l:s[i]*s[j]*s[k]*s[l])-g[i][j]*g[k][l]
               for k,l,_ in edges] for i,j,_ in edges]
        wick=[[g[i][k]*g[j][l]+g[i][l]*g[j][k] for k,l,_ in edges] for i,j,_ in edges]
        for i in range(m):
            for j in range(m):
                require(0<=bcov[i][j]<=wick[i][j],'energy covariance domination')
                COUNTS['bond_covariance_comparisons'] += 1
        signs=list(itertools.product((-1,1),repeat=m)) if m<=7 else [tuple((-1)**(i+j) for i in range(m)) for j in range(2)]
        for sign in signs:
            actual=sum(Q(sign[i]*sign[j])*bcov[i][j] for i in range(m) for j in range(m))
            bound=sum(wick[i][j] for i in range(m) for j in range(m))
            require(0<=actual<=bound,'signed joint energy variance')
            COUNTS['signed_energy_tests'] += 1
        # Recheck the optimized sparse-response consequence with rational row bound.
        amp=[t/2 for i,j,t in edges]
        d=[sum((amp[e] for e,(i,j,t) in enumerate(edges) if x in (i,j)),Q(0)) for x in range(n)]
        kappa=max(d); bubble=max(sum(x*x for x in row) for row in g)
        area=sum(x**4 for x in f)
        energy=sum(amp[e]*max(f[i]**2,f[j]**2)*response[e] for e,(i,j,t) in enumerate(edges))
        if kappa and area and kappa*bubble>=Q(1,8):
            site=2*sum(weights[i]**2*f[i]**2 for i in range(n))
            require(energy**2<=16*kappa**2*bubble*area*(defect-site),'optimized sparse-response certificate')
            COUNTS['optimized_sparse_response_checks'] += 1
    check_quadratic_algebra(law,weights,g,defect)
    return {'name':name,'vertices':n,'edges':len(edges),'variance':str(variance),'D4':str(defect),
            'zero_response_edges':sum(q==0 for q in response)}


@lru_cache(None)
def wick(labels,cov):
    if not labels:return Q(1)
    if len(labels)%2:return Q(0)
    return sum((cov[labels[0]][labels[j]]*wick(labels[1:j]+labels[j+1:],cov)
                for j in range(1,len(labels))),Q(0))


def gaussian_guards():
    cov=((Q(2),Q(1,2),Q(1,3)),(Q(1,2),Q(3),Q(1,4)),(Q(1,3),Q(1,4),Q(4)))
    f=(Q(1),Q(2),Q(1));g=(Q(1),Q(1,2),Q(2))
    v=sum(f[i]*cov[i][j]*f[j] for i in range(3) for j in range(3))
    direct=sum(f[i]*f[j]*g[k]*(wick((i,j,k,k),cov)-cov[i][j]*cov[k][k])
               for i in range(3) for j in range(3) for k in range(3))
    u=[sum(cov[i][j]*f[j] for j in range(3)) for i in range(3)]
    require(direct==2*sum(g[i]*u[i]**2 for i in range(3))>0,'Wick square nonzero source form factor')
    second=sum(g[i]*g[j]*(wick((i,i,j,j),cov)-cov[i][i]*cov[j][j]) for i in range(3) for j in range(3))
    require(second==2*sum(g[i]*g[j]*cov[i][j]**2 for i in range(3) for j in range(3))>0,'Wick-square variance')
    COUNTS['gaussian_wick_square_identities'] += 2
    signed=spins(2,[(0,1,Q(1,2))],[Q(1),Q(-1)])
    qe=expect(signed,lambda s,m:m*m*s[0]*s[1])-expect(signed,lambda s,m:m*m)*Q(1,2)
    require(qe==Q(-3,2),'signed-source response guard')
    # Zero conditional mean need not be independence (a finite analogue).
    rows=[(x,z,z*(1+x),Q(1,4)) for x,z in itertools.product((-1,1),repeat=2)]
    for x in (-1,1):
        require(sum(p*y for a,z,y,p in rows if a==x)==0,'zero conditional mean')
    variance_by_x={str(x):str(2*sum(p*y*y for a,z,y,p in rows if a==x)) for x in (-1,1)}
    require(variance_by_x['-1']!=variance_by_x['1'],'conditional-mean is not independence')
    return {'signed_source_Q_edge':str(qe),'nonindependence_conditional_second_moments':variance_by_x,
            'finite_gaussian_Wick_square_variance':str(second),'finite_gaussian_source_form_factor':str(direct)}


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--write-results',type=Path);args=parser.parse_args()
    models=[
      ('single',1,[],[Q(1)]),
      ('edge',2,[(0,1,Q(1,2))],[Q(1),Q(1)]),
      ('single_source',3,[(0,1,Q(1,2)),(1,2,Q(2,3))],[Q(1),Q(0),Q(0)]),
      ('path',4,[(0,1,Q(1,2)),(1,2,Q(1,3)),(2,3,Q(2,3))],[Q(1),Q(0),Q(2),Q(1,2)]),
      ('triangle',3,[(0,1,Q(1,3)),(1,2,Q(1,2)),(0,2,Q(1,4))],[Q(1),Q(2),Q(1)]),
      ('star',5,[(0,i,Q(1,3)) for i in range(1,5)],[Q(1),Q(2),Q(0),Q(1,2),Q(1)]),
      ('square',4,[(0,1,Q(1,3)),(1,2,Q(1,3)),(2,3,Q(1,3)),(3,0,Q(1,3))],[Q(1)]*4),
      ('square_leaf',5,[(0,1,Q(1,2)),(1,2,Q(1,2)),(2,3,Q(1,2)),(3,0,Q(1,2)),(0,4,Q(1,2))],[Q(1),Q(0),Q(2),Q(1),Q(1)]),
      ('zero_edge',4,[(0,1,Q(0)),(1,2,Q(1,3)),(2,3,Q(1,2))],[Q(1),Q(2),Q(0),Q(1)]),
      ('cube',8,[(i,i^(1<<j),Q(1,3)) for i in range(8) for j in range(3) if i<i^(1<<j)],[Q(1)]*8)
    ]
    examples=[]
    for name,n,edges,weights in models:
        examples.append(analyze(name,n,edges,weights))
        if 0<len(edges)<=5:
            check_coupling(n,edges,weights)
    guards=gaussian_guards()
    result={'all_checks_passed':True,'baseline':BASELINE,'models':len(models),'counts':dict(sorted(COUNTS.items())),
            'examples':examples,'guards':guards,'arithmetic':'Integer/Fraction; exact inclusion flow, spin marginals, hinge integrals and independent Wick moments.',
            'scope':'Finite tests of the scalar thermal response and energy estimates; no critical limit or energy-operator identification is certified.',
            'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    text=json.dumps(result,indent=2,sort_keys=True)+'\n'
    if args.write_results:
        args.write_results.parent.mkdir(parents=True,exist_ok=True);args.write_results.write_text(text)
    print(text,end='')


if __name__=='__main__':main()
