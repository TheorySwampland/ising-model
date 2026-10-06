"""Exact nonnegative-source cube margin certificate and finite gluing checks.

Run: uv run --offline python checks/check_cube_star_margin.py --output <path>
Optional --certificate <path> emits the complete rational SOS witness.
Replay requires only Python's standard library and the hash-pinned prior oracle.
Floating optimization was used to discover the recipe, never to verify it.
The all-parameter certificate is finite and does not certify a cubic scaling limit.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import importlib.util
from fractions import Fraction as Q
from itertools import permutations
from math import lcm
from pathlib import Path

UNIT = Path(__file__).resolve().parents[1]
ORACLE_SHA256 = 'e7fa77a12fdc325e2965eb54a20fea9c97ef31f737eea0c69755e2e254d3855c'

def require(ok, message):
    if not ok:
        raise AssertionError(message)

from collections import defaultdict,Counter
from itertools import combinations_with_replacement,product
from functools import lru_cache
from math import comb,factorial


def trim(v):
 while len(v)>1 and not v[-1]:v.pop()
 return tuple(v)
def add(a,b,c=1):
 v=list(a)+[0]*max(0,len(b)-len(a))
 for i,x in enumerate(b):v[i]+=c*x
 return trim(v)
@lru_cache(None)
def mul(a,b):
 if a==(0,) or b==(0,):return (0,)
 v=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  if x:
   for j,y in enumerate(b):
    if y:v[i+j]+=x*y
 return trim(v)
def sc(a,c):return tuple(c*x for x in a)
@lru_cache(None)
def om(k):return tuple((-1)**(i//2)*comb(k,i//2) if i%2==0 else 0 for i in range(2*k+1))
def smul(a,b):
 o={}
 for x,p in a.items():
  for y,q in b.items():
   e=tuple(sorted(x+y));o[e]=add(o.get(e,(0,)),mul(p,q))
 return o
def transf(p,D=48):return tuple(sum(p[j]*comb(D-j,k-j) for j in range(min(k,len(p)-1)+1)) for k in range(D+1))
def build(n,edges):
 # Reconstruct all induced high-temperature partitions and complete-current components.
 require(n > 0 and len(set(edges)) == len(edges), "valid graph")
 sz=1<<n;full=sz-1;E=[(1,)]*sz;h=[{} for _ in range(sz)];m=[0]*sz
 for S in range(1,sz):
  vs=[i for i in range(n) if S>>i&1]; ins=[(i,j) for i,j in edges if S>>i&1 and S>>j&1]; m[S]=len(ins); ps=defaultdict(lambda:[0]*(len(ins)+1))
  for mask in range(1<<len(ins)):
   bd=0
   for k,(i,j) in enumerate(ins):
    if mask>>k&1:bd^=(1<<i)^(1<<j)
   ps[bd][mask.bit_count()]+=1
  E[S]=trim(ps[0]);h[S]={p:sc(trim(ps[(1<<p[0])^(1<<p[1])]),1 if p[0]==p[1] else 2) for p in combinations_with_replacement(vs,2)}
  h[S]={p:v for p,v in h[S].items() if v!=(0,)}
  if S==full:
   pairz={(i,j):trim(ps[(1<<i)^(1<<j)]) for i in range(n) for j in range(n)}
   fourth={}
   for q in combinations_with_replacement(range(n),4):
    bd=0;factor=24
    for a in q:bd^=1<<a
    for c in Counter(q).values():factor//=factorial(c)
    fourth[q]=sc(trim(ps[bd]),factor)
 b=[{} for _ in range(sz)];C=[{} for _ in range(sz)]
 for S in range(1,sz):
  b[S]={k:mul(E[S],v) for k,v in h[S].items()};T=(S-1)&S
  while T:
   fac=mul(mul(E[S^T],E[S^T]),om(m[S]-m[T]-m[S^T]))
   for p,v in b[T].items():b[S][p]=add(b[S].get(p,(0,)),mul(v,fac),-1)
   T=(T-1)&S
  b[S]={p:v for p,v in b[S].items() if v!=(0,)}
  fac=mul(mul(E[full^S],E[full^S]),om(m[full]-m[S]-m[full^S]));C[S]={p:mul(v,fac) for p,v in b[S].items()}
 dis=defaultdict(lambda:(0,))
 for S in range(1,sz):
  comp=full^S;T=comp
  while T:
   for p,x in C[S].items():
    for q,y in C[T].items():
     key=tuple(sorted(p+q));dis[key]=add(dis[key],mul(x,y))
   T=(T-1)&comp
 Z=E[full];Z2=mul(Z,Z);Z3=mul(Z2,Z);h2sq=smul(h[full],h[full]);P={key:add(add(sc(mul(h2sq.get(key,(0,)),Z2),2),mul(v,Z3),-1),dis[key]) for key,v in fourth.items()}
 W=defaultdict(lambda:(0,))
 for a in range(n):
  f={(j,):pairz[a,j] for j in range(n)}
  for key,v in smul(smul(f,f),f).items():
   k=tuple(sorted(key+(a,)));W[k]=add(W[k],mul(v,Z))
 J={key:add(v,W[key],-1) for key,v in P.items()}
 return Z,P,J,C



def evaluate(p, t):
    answer = Q(0)
    for coefficient in reversed(p):
        answer = answer*t + coefficient
    return answer


def source_evaluate(polynomial, w, t):
    answer = Q(0)
    for labels, p in polynomial.items():
        weight = Q(1)
        for i in labels:
            weight *= w[i]
        answer += weight*evaluate(p, t)
    return answer


def cube_group():
    return [tuple(sum(((v >> axes[k]) & 1) << k for k in range(3)) ^ flip
                  for v in range(8))
            for axes in permutations(range(3)) for flip in range(8)]


def square_generator(specification, group):
    i, j, k, l, a, b = specification
    require(all(isinstance(v, int) and 0 <= v < 8 for v in (i,j,k,l)), 'square vertices')
    require(isinstance(a,int) and isinstance(b,int) and a > 0 and b > 0, 'square coefficients')
    out = defaultdict(int)
    for g in group:
        for labels, coefficient in (((i,j,k,k),a*a), ((i,j,k,l),-2*a*b), ((i,j,l,l),b*b)):
            out[tuple(sorted(g[x] for x in labels))] += coefficient
    return dict(out)


def solve_exact(matrix, rhs):
    """Small rational Gaussian elimination; inconsistency/singularity is a failure."""
    n = len(rhs)
    require(len(matrix) == n and all(len(r) == n for r in matrix), 'square linear system')
    a = [list(map(Q,row)) + [Q(value)] for row,value in zip(matrix,rhs)]
    for col in range(n):
        pivot = next((r for r in range(col,n) if a[r][col]), None)
        require(pivot is not None, 'nonsingular recipe system')
        a[col],a[pivot] = a[pivot],a[col]
        scale = a[col][col]
        a[col] = [x/scale for x in a[col]]
        for r in range(n):
            if r != col and a[r][col]:
                scale = a[r][col]
                a[r] = [x-scale*y for x,y in zip(a[r],a[col])]
    return [a[i][-1] for i in range(n)]


def interval_transform(p, left, right, degree):
    """q^D(1+u)^D p((A+B*u)/(q*(1+u))) as an integer coefficient array."""
    q = lcm(left.denominator, right.denominator)
    aa, bb = int(left*q), int(right*q)
    out = [0]*(degree+1)
    require(len(p) <= degree+1, 'coupling degree bound')
    for j, coefficient in enumerate(p):
        if coefficient:
            for k in range(j+1):
                term = coefficient*q**(degree-j)*comb(j,k)*aa**(j-k)*bb**k
                for h in range(degree-j+1):
                    out[k+h] += term*comb(degree-j,h)
    return tuple(out)


def verify_certificate(J, recipe):
    require(recipe['format'] == 'cube-star-margin-sos-recipe-v1', 'recipe format')
    degree = recipe['degree']
    require(degree == 48, 'fixed degree')
    group = cube_group()
    keys = sorted(J)
    require(len(group) == len(set(group)) == 48, 'cube symmetry order')
    require(len(keys) == comb(11,4) == 330, 'all quartic source monomials')
    representative = {key:min(tuple(sorted(g[i] for i in key)) for g in group) for key in keys}
    reps = sorted(set(representative.values()))
    require(reps == [tuple(r) for r in recipe['orbit_representative']], 'complete orbit list')
    for key in keys:
        for g in group:
            require(J[key] == J[tuple(sorted(g[i] for i in key))], 'all orbit member polynomials')
    require([entry['interval'] for entry in recipe['interval']] ==
            [['0','1/4'], ['1/4','1/2'], ['1/2','3/4'], ['3/4','1']], 'full coupling cover')
    generators = {}
    witness = []
    total_squares = total_positive_remainders = total_identities = 0
    for entry in recipe['interval']:
        left,right = map(Q,entry['interval'])
        require(len(entry['recipe']) == degree+1, 'all coupling coefficients')
        transformed = {r:interval_transform(J[r],left,right,degree) for r in reps}
        q = lcm(left.denominator, right.denominator)
        for r in reps:
            for u in (Q(0),Q(1,3),Q(1),Q(3)):
                t = (left+right*u)/(1+u)
                require(evaluate(transformed[r],u) == q**degree*(1+u)**degree*evaluate(J[r],t),
                        'independent coordinate substitution')
        local = []
        for power,index in enumerate(entry['recipe']):
            specification = recipe['recipe'][index]
            specs = [tuple(x) for x in specification['generator']]
            selected_rows = specification['row']
            require(len(specs) == len(selected_rows) and len(set(selected_rows)) == len(selected_rows),
                    'recipe square count')
            for g in specs:
                if g not in generators:
                    generators[g] = square_generator(g,group)
            target = [Q(transformed[r][power]) for r in reps]
            matrix = [[generators[g].get(reps[row],0) for g in specs] for row in selected_rows]
            alpha = solve_exact(matrix,[target[row] for row in selected_rows])
            remainder = [target[row]-sum(alpha[i]*generators[g].get(r,0) for i,g in enumerate(specs))
                         for row,r in enumerate(reps)]
            require(all(x >= 0 for x in alpha), 'exact nonnegative square multipliers')
            require(all(x >= 0 for x in remainder), 'exact nonnegative monomial multipliers')
            rem = dict(zip(reps,remainder))
            for key in keys:
                lhs = sum(alpha[i]*generators[g].get(key,0) for i,g in enumerate(specs)) + rem[representative[key]]
                require(lhs == transformed[representative[key]][power], 'full polynomial reconstruction')
                total_identities += 1
            total_squares += len(alpha)
            total_positive_remainders += sum(x > 0 for x in remainder)
            local.append({'power':power,'recipe':index,'square_multiplier':list(map(str,alpha)),
                          'monomial_multiplier':list(map(str,remainder))})
        witness.append({'interval':entry['interval'],'coefficient':local})
    # Plain coefficientwise positivity really fails; SOS terms are essential.
    bad = [(k,d,x) for k,p in J.items() for d,x in enumerate(transf(p)) if x < 0]
    require(bad, 'retained failure of the coefficientwise shortcut')
    stats = {'source_monomials':330, 'source_orbits':len(reps), 'symmetries':48,
             'coupling_degree':degree, 'intervals':4, 'coefficient_polynomials':196,
             'full_source_coefficient_identities':total_identities, 'recipe_count':len(recipe['recipe']),
             'square_multipliers':total_squares, 'positive_monomial_multipliers':total_positive_remainders,
             'negative_plain_transform_example':{'source':bad[0][0],'power':bad[0][1],'value':str(bad[0][2])}}
    return stats,witness


def load_oracle():
    path = Path(__file__).with_name('check_source_fan_lifting.py')
    require(hashlib.sha256(path.read_bytes()).hexdigest() == ORACLE_SHA256, 'immutable independent oracle hash')
    spec = importlib.util.spec_from_file_location('cube_independent_oracle',path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    class MemoOracle(module.Oracle):
        @lru_cache(None)
        def moment(self, labels):
            return super().moment(labels)
    return MemoOracle


def raw_quadratic_components(oracle):
    """All ordered source weights, obtained by raw integer-current OR convolution."""
    oracle.currents()
    coefficients = {}
    for i,j in combinations_with_replacement(range(oracle.n),2):
        boundary = oracle.boundary((i,j))
        values = defaultdict(int)
        if oracle.zs.get(boundary,0):
            for support,mass in enumerate(oracle.double_support(boundary,0)):
                if mass:
                    values[oracle.component(support,i)] += mass*(1 if i == j else 2)
        coefficients[i,j] = dict(values)
    return coefficients


def raw_margin(oracle, coefficients, source):
    """Compare independent direct spin moments with raw augmented-cluster contact."""
    source = tuple(map(Q,source))
    require(all(x >= 0 for x in source), 'nonnegative source')
    common = lcm(*(x.denominator for x in source))
    integers = [int(x*common) for x in source]
    raw = defaultdict(int)
    for (i,j),law in coefficients.items():
        for subset,mass in law.items():
            raw[subset] += integers[i]*integers[j]*mass
    denominator = common*common*oracle.zs[0]**2
    V = fourth = Q(0)
    potentials = [Q(0)]*oracle.n
    for spins,probability in oracle.spins():
        value = sum(w*s for w,s in zip(source,spins))
        V += probability*value*value
        fourth += probability*value**4
        for i,sigma in enumerate(spins):
            potentials[i] += probability*value*sigma
    require(Q(sum(raw.values()),denominator) == V, 'source-averaged current mass equals original variance')
    contact = Q(sum(a*b for s,a in raw.items() for t,b in raw.items() if s&t),denominator**2)
    D = 3*V*V-fourth
    L = sum(w*x**3 for w,x in zip(source,potentials))
    return {'V':V,'D':D,'N':contact,'L':L,'J':D-contact-L,'potential':potentials}


def finite_checks(Z,J,components):
    Oracle = load_oracle()
    cube_edges = [(i,j) for i in range(8) for j in range(i+1,8) if (i^j).bit_count() == 1]
    cube_rows = []
    for expK in (Q(2),Q(7)):
        oracle = Oracle(8,[(i,j,expK) for i,j in cube_edges])
        raw = raw_quadratic_components(oracle)
        t = (expK*expK-1)/(expK*expK+1)
        z = evaluate(Z,t)
        tested = 0
        for pair,law in raw.items():
            for subset in range(1,256):
                expected = evaluate(components[subset].get(pair,(0,)),t)/(z*z)
                require(Q(law.get(subset,0),oracle.zs[0]**2) == expected,
                        'raw integer currents versus induced polynomial recurrence')
                tested += 1
        profiles = [(1,2,0,1,3,1,0,2), (0,0,0,0,0,0,0,1),
                    (Q(1,2),1,Q(3,2),0,2,1,3,1)]
        values = []
        for w in profiles:
            actual = raw_margin(oracle,raw,w)
            require(actual['J'] == source_evaluate(J,w,t)/z**4, 'independent full physical margin')
            require(actual['J'] >= 0, 'cube regression margin')
            values.append(str(actual['J']))
        cube_rows.append({'t':str(t), 'current_class_states':len(oracle.class_rows),
                          'quadratic_component_equalities':tested, 'source_profiles':len(profiles),
                          'margin':values})
    # General one-vertex gluing, including nonuniform cycles and distinct attachment vertices.
    fixtures = [
        (3,[(0,1,Q(2)),(1,2,Q(3,2)),(2,0,Q(2))],1,(1,Q(1,3),2),
         4,[(0,1,Q(2)),(1,2,Q(2)),(2,3,Q(2)),(3,0,Q(2))],2,(1,0,Q(2,3),3)),
        (5,[(0,1,Q(2)),(1,2,Q(2)),(2,0,Q(2)),(2,3,Q(3,2)),(3,4,Q(3,2)),(4,2,Q(3,2))],
         4,(1,2,0,1,0),3,[(0,1,Q(2)),(1,2,Q(2)),(2,0,Q(2))],0,(0,1,3))
    ]
    glued_rows = []
    for na,ea,ra,wa,nb,eb,rb,wb in fixtures:
        oa,ob = Oracle(na,ea),Oracle(nb,eb)
        ca,cb = raw_quadratic_components(oa),raw_quadratic_components(ob)
        ma,mb = raw_margin(oa,ca,wa),raw_margin(ob,cb,wb)
        a,b = ma['potential'][ra],mb['potential'][rb]
        effa,effb = list(map(Q,wa)),list(map(Q,wb))
        effa[ra] += b; effb[rb] += a
        aa,bb = raw_margin(oa,ca,effa),raw_margin(ob,cb,effb)
        mapping = {rb:ra}; newn = na
        for i in range(nb):
            if i != rb:
                mapping[i] = newn; newn += 1
        edges = ea+[(mapping[i],mapping[j],r) for i,j,r in eb]
        source = list(map(Q,wa))+[Q(0)]*(nb-1)
        for i,w in enumerate(wb):source[mapping[i]] += Q(w)
        whole = Oracle(newn,edges)
        actual = raw_margin(whole,raw_quadratic_components(whole),source)
        y = a+b
        require(actual['D'] == aa['D']+bb['D']-2*y**4, 'exact cumulant source-shift gluing')
        require(actual['N'] == aa['N']+bb['N']-y**4, 'exact augmented-contact source-shift gluing')
        require(actual['L'] == aa['L']+bb['L']-y**4, 'whole source-potential star gluing')
        require(actual['J'] == aa['J']+bb['J'], 'additive full margin')
        glued_rows.append({'vertices':newn,'edges':len(edges),'margin':str(actual['J']),
                           'effective_root_potentials':[str(a),str(b)]})
    # The stronger margin is not an all-graph invariant: actual equal-coupling six-cycle.
    cycle = Oracle(6,[(i,(i+1)%6,Q(7)) for i in range(6)])
    bad = raw_margin(cycle,raw_quadratic_components(cycle),(1,0,0,1,0,0))
    require(bad['J'] < 0 and bad['D']-bad['N'] > 0, 'six-cycle rejects only the stronger invariant')
    edge = Oracle(2,[(0,1,Q(2))])
    er = raw_margin(edge,raw_quadratic_components(edge),(1,Q(1,10)))
    root_only = er['D']-er['N']-er['potential'][0]**4
    require(root_only < 0 and er['J'] >= 0, 'single root fourth power is not the full star functional')
    return {'cube':cube_rows,'gluing':glued_rows,
            'negative_control':{'six_cycle_margin':str(bad['J']),
                                'six_cycle_factor_two_margin':str(bad['D']-bad['N']),
                                'false_single_root_margin':str(root_only)}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,default=UNIT/'output/cube-star-margin-checks.json')
    parser.add_argument('--certificate',type=Path)
    args = parser.parse_args()
    recipe_path = UNIT/'input/certificate/cube-star-margin-recipe.json'
    recipe = json.loads(recipe_path.read_text())
    edges = [(i,j) for i in range(8) for j in range(i+1,8) if (i^j).bit_count() == 1]
    Z,old_margin,J,components = build(8,edges)
    require(Z == (1,0,0,0,6,0,16,0,9), 'cube even partition independently known')
    algebra,witness = verify_certificate(J,recipe)
    regression = finite_checks(Z,J,components)
    report = {'unit':'Ising 3.3.1','certificate':algebra,'finite_regression':regression,
              'scope':'All-source/all-coupling isolated cube certificate, analytic articulation-tree closure; no full cubic-lattice theorem.',
              'oracle_sha256':ORACLE_SHA256,'recipe_sha256':hashlib.sha256(recipe_path.read_bytes()).hexdigest(),
              'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(report,indent=2)+'\n')
    if args.certificate:
        args.certificate.parent.mkdir(parents=True,exist_ok=True)
        args.certificate.write_text(json.dumps({'recipe_sha256':report['recipe_sha256'],'witness':witness},indent=2)+'\n')
    print(json.dumps({'certificate':algebra,'output':str(args.output)},indent=2))


if __name__ == '__main__':
    main()
