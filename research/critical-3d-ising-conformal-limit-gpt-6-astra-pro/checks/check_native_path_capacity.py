"""Exact finite checks for the native-path fourth-defect lower bound.

Run: uv run --offline python checks/check_native_path_capacity.py --output <path>
The pinned existing Model supplies exact independent spin and current oracles.
Integer currents are summed in zero/positive-even/odd classes, never truncated.
These checks do not certify the critical all-scale theorem.
"""
from __future__ import annotations

import argparse
from collections import defaultdict, deque
from fractions import Fraction as F
import hashlib
import itertools
import json
from pathlib import Path

import check_defect_controlled_hole_neutrality as base

BASE_SHA256 = '44a765d846599cca5ad663df4f6f37945be4004c7eb6a2b0f4c494638cd32dc6'
require = base.require


def dist(x, y):
    return max(abs(a-b) for a, b in zip(x, y))


def path_in_odd(model, odd, a, b):
    parents = {a: None}
    queue = deque([a])
    while queue and b not in parents:
        x = queue.popleft()
        for j, (u, v) in enumerate(model.edges):
            if not (odd >> j & 1):
                continue
            y = v if u == x else u if v == x else None
            if y is not None and y not in parents:
                parents[y] = x
                queue.append(y)
    require(b in parents, 'finite odd source component connects its two marks')
    out, x = [], b
    while x is not None:
        out.append(x)
        x = parents[x]
    return out[::-1]


def transversal(path, positions, radius):
    a = path[0]
    end = next(j for j, x in enumerate(path) if dist(positions[x], positions[a]) == radius)
    prefix = path[:end+1]
    dx = [b-a0 for a0, b in zip(positions[a], positions[prefix[-1]])]
    axis = next(j for j, d in enumerate(dx) if abs(d) == radius)
    sign = 1 if dx[axis] > 0 else -1
    points = []
    for level in range(radius+1):
        x = next(x for x in prefix if sign*(positions[x][axis]-positions[a][axis]) == level)
        points.append(x)
    require(len(set(points)) == radius+1, 'one distinct vertex at every coordinate level')
    for j, x in enumerate(points):
        require(dist(positions[x], positions[a]) <= radius, 'first-exit transversal stays in the local cube')
        for k, y in enumerate(points):
            require(dist(positions[x], positions[y]) >= abs(j-k), 'coordinate separation, not path length')
    return points


def run_model(name, positions, edges, w, v, tangents=None):
    n = len(positions)
    t = list(tangents or [F(3,5)]*len(edges))
    sc = {F(0):F(1), F(3,5):F(4,5), F(5,13):F(12,13), F(8,17):F(15,17)}
    m = base.Model(name, n, edges, t, [sc[x] for x in t], list(map(F,w)), list(map(F,v)))
    require(all(sum(abs(a-b) for a,b in zip(positions[x],positions[y])) == 1 for x,y in edges), 'nearest-neighbor embedding')
    G = [[m.covariance(m.all,x,y) for y in range(n)] for x in range(n)]
    Vw, Vv = m.variance(m.all,m.w), m.variance(m.all,m.v)
    Fv = [sum((m.v[y]*G[x][y] for y in range(n)),F(0)) for x in range(n)]
    C = sum((m.w[x]*m.v[y]*G[x][y] for x in range(n) for y in range(n)),F(0))
    fourth = sum((prob*sum(a*b for a,b in zip(m.w,sig))**2*sum(a*b for a,b in zip(m.v,sig))**2
                  for sig,prob in m.spin(m.all)[0]), F(0))
    delta = (Vw*Vv+2*C*C-fourth)/(2*Vw*Vv)
    native = defaultdict(F)
    for a,b,state,support,prob in m.sourced(m.all,m.w):
        odd = sum(1 << j for j,c in enumerate(state) if c == 2)
        S = m.component(odd,a,m.all)
        native[a,b,S,odd] += prob
    # Independent augmented-component distribution: source v, not w.
    aug = defaultdict(F)
    count_aug = 0
    for a,b,state,support,prob in m.sourced(m.all,m.v):
        for other,os,op in m.empty(m.all):
            aug[m.component(support|os,a,m.all)] += prob*op
            count_aug += 1
    require(sum(native.values(),F(0)) == sum(aug.values(),F(0)) == 1, 'both original source laws normalize')
    for x in range(n):
        one = sum((prob for K,prob in aug.items() if K >> x & 1), F(0))
        require(one == Fv[x]**2/Vv, 'source-averaged one-visit identity')
        for y in range(n):
            two = sum((prob for K,prob in aug.items() if K >> x & 1 and K >> y & 1),F(0))
            require(two <= 2*G[x][y]*Fv[x]*Fv[y]/Vv, 'same-domain two-visit inequality with diagonals')
    theta = sum((pq*pa for (_,_,S,_),pq in native.items() for K,pa in aug.items() if S & K),F(0))
    require(delta <= theta <= 2*delta-delta*delta, 'native/independent-augmented comparison')
    # An independent original two-sourced-current enumeration verifies the physical probability.
    _, _, phys, physical_states = m.initial_native_and_meeting()
    require(phys == delta, 'original physical meeting equals spin fourth defect')

    diam = max(dist(x,y) for x in positions for y in positions)
    kappa = [F(1)] + [max((G[x][y] for x in range(n) for y in range(n)
                          if dist(positions[x],positions[y]) >= d),default=F(0)) for d in range(1,diam+1)]
    energy_checks, capacity_checks, transversals = 0, 0, 0
    average_capacity = F(0)
    for (a,b,S,odd),pq in native.items():
        nodes = [x for x in range(n) if S >> x & 1]
        candidates = [nodes] + [[x] for x in nodes]
        if a != b:
            path = path_in_odd(m,odd,a,b)
            for radius in range(1,dist(positions[a],positions[b])+1):
                points = transversal(path,positions,radius)
                candidates.append(points)
                transversals += 1
                energy = sum((G[x][y] for x in points for y in points), F(0))
                sharp = (radius+1)+2*sum(((radius+1-d)*kappa[d] for d in range(1,radius+1)),F(0))
                loose = (radius+1)*(1+2*sum(kappa[1:radius+1],F(0)))
                require(energy <= sharp <= loose, 'transversal covariance energy bound')
                energy_checks += 1
        hitS = sum((pr for K,pr in aug.items() if K & S),F(0))
        best = F(0)
        for points in candidates:
            numerator = sum((Fv[x] for x in points),F(0))**2
            energy = sum((G[x][y] for x in points for y in points),F(0))
            ratio = numerator/energy
            hitT = sum((pr for K,pr in aug.items() if any(K >> x & 1 for x in points)),F(0))
            require(ratio <= Vv, 'source covariance Cauchy-Schwarz')
            require(ratio/(2*Vv) <= hitT <= hitS, 'trial capacity forces genuine marked contact')
            # Check the second-moment variable c_x/F_v(x), discarding only zero potentials.
            valid = [x for x in points if Fv[x] > 0]
            ex = sum((pr*sum((1/Fv[x] for x in valid if K >> x & 1),F(0)) for K,pr in aug.items()),F(0))
            ex2 = sum((pr*sum((1/Fv[x] for x in valid if K >> x & 1),F(0))**2 for K,pr in aug.items()),F(0))
            require(ex == sum((Fv[x] for x in valid),F(0))/Vv, 'capacity first moment')
            require(ex2 <= 2/Vv*sum((G[x][y] for x in valid for y in valid),F(0)), 'capacity second moment')
            best = max(best,ratio)
            capacity_checks += 1
        average_capacity += pq*best
    require(average_capacity/(2*Vv) <= theta, 'annealed trial-capacity contact bound')
    require(average_capacity/(4*Vv) <= delta, 'original-defect capacity lower bound')
    # Purely two-point finite crossing certificate, independent of path-law expectations.
    crossing_checks = 0
    for radius in range(1,diam+1):
        endpoint_mass = sum((m.w[a]*m.w[b]*G[a][b]/Vw for a in range(n) for b in range(n)
                             if dist(positions[a],positions[b]) >= radius),F(0))
        native_mass = sum((pr for (a,b,S,odd),pr in native.items() if dist(positions[a],positions[b]) >= radius),F(0))
        require(endpoint_mass == native_mass, 'no unweighted endpoint substitution')
        lower = endpoint_mass*min(Fv)**2*(radius+1)/(4*Vv*(1+2*sum(kappa[1:radius+1],F(0))))
        require(lower <= delta, 'finite crossing certificate uses physical denominator')
        crossing_checks += 1
    out = dict(name=name, n=n, edges=len(edges), delta=str(delta), native_augmented_meeting=str(theta),
               trial_capacity_defect_bound=str(average_capacity/(4*Vv)),
               native_records=len(native), augmented_class_states=count_aug,
               original_physical_states=physical_states, transversals=transversals,
               energy_checks=energy_checks, capacity_checks=capacity_checks,
               crossing_checks=crossing_checks, one_two_visit_checks=n+n*n)
    return out, m, G, Fv, Vv


def geometric_regressions():
    # Exhaust all nearest-neighbor walks up to length six; loops and backtracking stay.
    steps = [(1,0,0),(-1,0,0),(0,1,0),(0,-1,0)]
    count = 0
    for length in range(1,7):
        for sequence in itertools.product(steps, repeat=length):
            positions=[(0,0,0)]
            for d in sequence:
                positions.append(tuple(x+y for x,y in zip(positions[-1],d)))
            far = max(dist(p,positions[0]) for p in positions)
            for radius in range(1,far+1):
                transversal(list(range(len(positions))),positions,radius)
                count += 1
    return count


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    basehash=hashlib.sha256(Path(base.__file__).read_bytes()).hexdigest()
    require(basehash == BASE_SHA256, 'pinned oracle has not been changed')
    cases=[
      ('edge',[(0,0,0),(1,0,0)],[(0,1)],[1,1],[1,1],None),
      ('path-five',[(x,0,0) for x in range(5)],[(x,x+1) for x in range(4)],[2,1,0,1,2],[1,2,1,2,1],None),
      ('square-tail',[(0,0,0),(1,0,0),(1,1,0),(0,1,0),(2,1,0)],[(0,1),(1,2),(2,3),(3,0),(2,4)],
       [1,0,2,1,1],[1,2,1,1,2],[F(3,5),F(5,13),F(8,17),F(3,5),F(3,5)]),
      ('three-dimensional-bend',[(0,0,0),(1,0,0),(1,1,0),(1,1,1)],[(0,1),(1,2),(2,3)],[1,2,1,2],[2,1,2,1],None),
      ('hidden-center-star',[(0,0,0),(1,0,0),(-1,0,0),(0,1,0),(0,0,1)],[(0,i) for i in range(1,5)],
       [0,1,1,1,1],[1,1,2,1,1],None),
      ('disjoint-sources',[(0,0,0),(1,0,0),(3,0,0),(4,0,0)],[(0,1),(2,3)],[1,1,0,0],[0,0,1,1],None),
      ('zero-coupling',[(x,0,0) for x in range(4)],[(0,1),(1,2),(2,3)],[1,2,1,1],[1,1,2,1],[F(3,5),F(0),F(5,13)]),
      ('repeated-source',[(x,0,0) for x in range(4)],[(0,1),(1,2),(2,3)],[1,0,0,0],[1,1,1,1],None),
    ]
    results=[]
    edge=None
    for case in cases:
        result,m,G,potential,Vv=run_model(*case)
        results.append(result)
        if case[0]=='edge': edge=(m,G,potential,Vv)
    m,G,potential,Vv=edge
    # Negative control: dropping the covariance diagonal makes a probability lower bound exceed one.
    fake=sum(potential)**2/(2*Vv*(G[0][1]+G[1][0]))
    require(fake > 1, 'diagonal-omission negative control fails as required')
    # Negative control: a winding path cannot use vertex index as Euclidean separation.
    square=base.Model('square-guard',4,[(0,1),(1,2),(2,3),(3,0)],[F(3,5)]*4,[F(4,5)]*4,[F(1)]*4,[F(1)]*4)
    SG=[[square.covariance(square.all,x,y) for y in range(4)] for x in range(4)]
    actual=sum((v for row in SG for v in row),F(0))
    k1=max(SG[x][y] for x in range(4) for y in range(4) if x!=y)
    fake_energy=4+6*k1 # all distinct square vertices are at max-norm distance one.
    require(actual > fake_energy, 'path-length substitution negative control fails as required')
    # Negative control: ordered original endpoint law is not an independent w/W draw.
    correct=m.w[0]*m.w[1]*G[0][1]/m.variance(m.all,m.w)
    fake_pair=m.w[0]*m.w[1]/sum(m.w)**2
    require(correct!=fake_pair,'unweighted endpoint substitution rejected')
    walk_count=geometric_regressions()
    sums=['native_records','augmented_class_states','original_physical_states','transversals','energy_checks',
          'capacity_checks','crossing_checks','one_two_visit_checks']
    report={'unit':'Ising 3.3.1','models':results,
            'totals':{k:sum(r[k] for r in results) for k in sums},
            'walk_transversals':walk_count,
            'negative_controls':{'diagonal_omission_probability':str(fake),
                                 'winding_path_actual_energy':str(actual),'winding_path_false_energy':str(fake_energy),
                                 'correct_ordered_pair_mass':str(correct),'false_independent_pair_mass':str(fake_pair)},
            'guards':['original source weights and variance','native odd versus augmented support',
                      'first-hit coordinate transversal','repeated marks','zero potentials and couplings',
                      'disconnected sources','no unproved all-order visit-chain bound'],
            'base_checker_sha256':basehash,'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    text=json.dumps(report,indent=2,ensure_ascii=False)+'\n'
    if args.output:
        args.output.parent.mkdir(parents=True,exist_ok=True)
        args.output.write_text(text)
    print(text)


if __name__=='__main__':
    main()
