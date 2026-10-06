"""Exact connected-set/tree-decomposition and Ising current contact checks.

Run: uv run --offline python checks/check_tree_decomposition_contact.py --output <path>
Independent spin sums and integer current support sums use an immutable oracle.
Finite checks do not certify a critical scaling limit or optimal Ising exponent.
"""
from __future__ import annotations

import argparse
from collections import defaultdict, deque
from fractions import Fraction as Q
import hashlib
import importlib.util
from itertools import combinations, product
import json
from pathlib import Path

ORACLE_SHA256 = 'e7fa77a12fdc325e2965eb54a20fea9c97ef31f737eea0c69755e2e254d3855c'


def require(value, label):
    if not value:
        raise AssertionError(label)


def adjacency(n, edges):
    out = [set() for _ in range(n)]
    for a, b in edges:
        require(0 <= a < n and 0 <= b < n and a != b, 'valid edge')
        out[a].add(b)
        out[b].add(a)
    return out


def connected(mask, adj):
    if not mask:
        return False
    root = (mask & -mask).bit_length()-1
    seen, stack = {root}, [root]
    while stack:
        v = stack.pop()
        for u in adj[v]:
            if mask >> u & 1 and u not in seen:
                seen.add(u)
                stack.append(u)
    return len(seen) == mask.bit_count()


def tree_depth(n, edges, root=0):
    adj = adjacency(n, edges)
    require(len(edges) == n-1, 'tree edge count')
    depths = {root: 0}
    queue = deque([root])
    while queue:
        v = queue.popleft()
        for u in adj[v]:
            if u not in depths:
                depths[u] = depths[v]+1
                queue.append(u)
    require(len(depths) == n, 'connected host tree')
    return adj, depths


def phi(b):
    return 2*b-b*b


def integral_min(b, x):
    """The exact integral from 0 to x of min(b,s)."""
    return x*x/2 if x <= b else b*x-b*b/2


def tree_law_check(law, n, edges, root=0):
    """Full pair sum, gate identity, and weighted elimination are separate checks."""
    require(sum(law.values()) == 1 and all(p > 0 for p in law.values()), 'probability law')
    adj, depth = tree_depth(n, edges, root)
    require(all(connected(s, adj) for s in law), 'connected nonempty subtree')
    gate = {}
    for s in law:
        ds = [(depth[v], v) for v in range(n) if s >> v & 1]
        best = min(x[0] for x in ds)
        candidates = [v for d,v in ds if d == best]
        require(len(candidates) == 1, 'unique nearest-root gate')
        gate[s] = candidates[0]
    hit = [sum((p for s,p in law.items() if s >> v & 1), Q(0)) for v in range(n)]
    b = max(hit)
    collision = sum((p*q for s,p in law.items() for t,q in law.items() if s&t), Q(0))
    pg = [sum((p for s,p in law.items() if gate[s] == v), Q(0)) for v in range(n)]
    require(collision == 2*sum((p*h for p,h in zip(pg,hit)), Q(0))-sum((p*p for p in pg), Q(0)),
            'exact gate membership identity')
    order = sorted(law, key=lambda s: (-depth[gate[s]], s))
    bound = Q(0)
    total = Q(0)
    for i,s in enumerate(order):
        p = law[s]
        tail = sum((law[t] for t in order[i+1:]), Q(0))
        later = [t for t in order[i+1:] if s&t]
        require(all(t >> gate[s] & 1 for t in later), 'later neighbors share gate')
        neighbors = sum((law[t] for t in later), Q(0))
        require(p+neighbors <= b, 'clique occupancy budget')
        term = p*p+2*p*min(tail,b-p)
        integ = 2*(integral_min(b,tail+p)-integral_min(b,tail))
        require(term <= integ, 'weighted elimination integral')
        bound += term
        total += integ
    require(collision <= bound <= total == phi(b), 'sharp subtree contact envelope')
    return b, collision, len(order)


def validate_decomposition(n, edges, bags, tree_edges):
    adj,_ = tree_depth(len(bags),tree_edges)
    full = (1 << n)-1
    require(all(0 <= b <= full for b in bags), 'bag vertex range')
    require(__import__('functools').reduce(int.__or__,bags,0) == full, 'vertex cover')
    for u,v in edges:
        require(any(b >> u & 1 and b >> v & 1 for b in bags), 'edge covered by a bag')
    for v in range(n):
        trace = sum(1 << i for i,b in enumerate(bags) if b >> v & 1)
        require(connected(trace,adj), 'running intersection')
    return adj


def source_law(model, w, variance):
    law = defaultdict(Q)
    for a,wa in enumerate(w):
        for b,wb in enumerate(w):
            if wa*wb:
                g = model.moment((a,b))
                if g:
                    mass = wa*wb*g/variance
                    for s,p in model.rootlaw((a,b)).items():
                        law[s] += mass*p
    require(sum(law.values()) == 1, 'original source law normalization')
    return dict(law)


def finite_model(base, name, n, edges, weights, bag_vertices, tree_edges):
    model = base.Oracle(n,edges)
    w = tuple(map(Q,weights))
    require(all(x >= 0 for x in w) and any(w), 'nonnegative nonzero source')
    positive = [(u,v) for u,v,r in edges if r > 1]
    bags = [sum(1 << v for v in bag) for bag in bag_vertices]
    tadj = validate_decomposition(n,positive,bags,tree_edges)
    variance,_,_,delta,theta = model.mixed(w,w)
    law = source_law(model,w,variance)
    f = [sum((w[j]*model.moment((i,j)) for j in range(n)),Q(0)) for i in range(n)]
    influence = [x*x/variance for x in f]
    for i in range(n):
        visit = sum((p for s,p in law.items() if s >> i & 1),Q(0))
        require(visit == influence[i], 'independent current one-visit / spin potential')
        require(influence[i]**2 <= delta, 'DSS hidden-site bound')
    lifted = defaultdict(Q)
    for s,p in law.items():
        trace = sum(1 << i for i,b in enumerate(bags) if b&s)
        require(connected(trace,tadj), 'connected component lifts to connected subtree')
        lifted[trace] += p
    beta,lifted_collision,rows = tree_law_check(dict(lifted),len(bags),tree_edges)
    require(theta <= lifted_collision <= phi(beta), 'original contact inclusion')
    bag_cost = max(sum((influence[v] for v in range(n) if bag >> v & 1),Q(0)) for bag in bags)
    capped = min(Q(1),bag_cost)
    size = max(b.bit_count() for b in bags)
    require(beta <= capped and theta <= phi(capped), 'original weighted bag bound')
    require(bag_cost**2 <= size*size*delta, 'treewidth-to-defect conversion')
    require(delta <= theta, 'physical disentangling lower comparison')
    return {'name':name,'vertices':n,'positive_edges':len(positive),'bag_size_bound':size,
            'delta':str(delta),'Theta':str(theta),'subtree_collision':str(lifted_collision),
            'maximum_bag_hit':str(beta),'bag_source_cost':str(bag_cost),
            'geometric_upper':str(phi(beta)),'weighted_upper':str(phi(capped)),
            'component_records':len(law),'subtree_records':rows,
            'current_class_states':len(model.class_rows)}


def all_prufer_trees(n):
    if n == 1:
        yield []
        return
    for sequence in product(range(n),repeat=n-2):
        degree = [1]*n
        for v in sequence:
            degree[v] += 1
        edges = []
        for v in sequence:
            u = next(i for i,d in enumerate(degree) if d == 1)
            edges.append((u,v))
            degree[u] -= 1
            degree[v] -= 1
        u,v = [i for i,d in enumerate(degree) if d == 1]
        yield edges+[(u,v)]


def geometry_checks():
    families = records = 0
    for n in range(1,6):
        for edges in all_prufer_trees(n):
            adj = adjacency(n,edges)
            sets = [s for s in range(1,1 << n) if connected(s,adj)]
            for mode in (0,1):
                values = {s:Q(1 if mode == 0 else 1+(7*s+3*s.bit_count())%11) for s in sets}
                z = sum(values.values())
                law = {s:p/z for s,p in values.items()}
                _,_,count = tree_law_check(law,n,edges,root=n-1 if mode else 0)
                families += 1
                records += count
    # The geometric envelope is sharp over connected-set laws, not asserted sharp for Ising.
    extremal = []
    for leaves in (2,5,20):
        alpha = Q(2,5)
        edges = [(0,i) for i in range(1,leaves+1)]
        law = {(1 << (leaves+1))-1:alpha}
        law.update({1 << i:(1-alpha)/leaves for i in range(1,leaves+1)})
        b,c,_ = tree_law_check(law,leaves+1,edges)
        require(b == alpha+(1-alpha)/leaves, 'sharp family occupancy')
        require(c == 2*alpha-alpha*alpha+(1-alpha)**2/leaves, 'sharp family collision')
        require(phi(b)-c == (1-alpha)**2*(leaves-1)/leaves**2, 'sharp family exact gap')
        extremal.append({'leaves':leaves,'b':str(b),'collision':str(c),'gap':str(phi(b)-c)})
    # Dropping connectedness: three pair-sets on a three-node path all intersect.
    false_law = {3:Q(1,3),5:Q(1,3),6:Q(1,3)}
    require(Q(1) > phi(Q(2,3)), 'connectedness negative control is a strict failure')
    try:
        tree_law_check(false_law,3,[(0,1),(1,2)])
    except AssertionError:
        pass
    else:
        raise AssertionError('disconnected support not rejected')
    # A triangle covered by a path of its three edge bags violates running intersection.
    try:
        validate_decomposition(3,[(0,1),(1,2),(0,2)],[3,6,5],[(0,1),(1,2)])
    except AssertionError:
        pass
    else:
        raise AssertionError('invalid decomposition not rejected')
    require(Q(1) > phi(Q(1,5)), 'identical coupled singleton samples are not independent')
    return {'tree_laws':families,'weighted_subtree_records':records,'sharpness_family':extremal,
            'negative_control':{'disconnected_contact':'1','false_bound':'8/9',
                                'dependent_singleton_contact':'1','false_independent_bound':'9/25',
                                'invalid_running_intersection':'rejected'}}


def tube_decomposition(width, length):
    # Genuine full nearest-neighbor square-cross-section tube; no edge is removed.
    require(width >= 1 and length >= 2,'tube size')
    idx = lambda x,y,z:(z*width+y)*width+x
    n = width*width*length
    edges = []
    for z in range(length):
        for y in range(width):
            for x in range(width):
                for dx,dy,dz in ((1,0,0),(0,1,0),(0,0,1)):
                    if x+dx < width and y+dy < width and z+dz < length:
                        edges.append((idx(x,y,z),idx(x+dx,y+dy,z+dz)))
    bags = [sum(1 << idx(x,y,k) for k in (z,z+1) for y in range(width) for x in range(width))
            for z in range(length-1)]
    te = [(j,j+1) for j in range(len(bags)-1)]
    validate_decomposition(n,edges,bags,te)
    require(max(b.bit_count() for b in bags) == 2*width*width,'tube bag size')
    return {'width':width,'length':length,'vertices':n,'edges':len(edges),'maximum_bag_size':2*width*width,
            'scope':'combinatorial decomposition check only; no large Ising enumeration'}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,required=True)
    args = parser.parse_args()
    oracle_path = Path(__file__).with_name('check_source_fan_lifting.py')
    require(hashlib.sha256(oracle_path.read_bytes()).hexdigest() == ORACLE_SHA256,'immutable oracle hash')
    spec = importlib.util.spec_from_file_location('pinned_source_fan_oracle',oracle_path)
    base = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(base)
    edge = lambda u,v,r=Q(2):(u,v,r)
    fixture = [
        ('isolated-source',4,[],[1,2,0,3],[[0],[1],[2],[3]],[(0,1),(1,2),(2,3)]),
        ('unequal-ladder',6,[edge(0,1),edge(2,3,Q(3,2)),edge(4,5,Q(4,3)),edge(0,2,Q(5,4)),
                            edge(1,3),edge(2,4,Q(3,2)),edge(3,5)],
          [1,0,2,Q(1,3),1,1],[[0,1,2],[1,2,3],[2,3,4],[3,4,5]],[(0,1),(1,2),(2,3)]),
        ('source-bearing-shared-edge-book',6,[edge(0,1,Q(3,2))]+[edge(j,i,Q(5,4)) for i in range(2,6) for j in (0,1)],
          [0,1,1,2,1,3],[[0,1,i] for i in range(2,6)],[(0,1),(1,2),(2,3)]),
        ('tetrahedron',4,[edge(i,j,Q(4,3)) for i,j in combinations(range(4),2)],
          [1,2,1,0],[[0,1,2,3]],[]),
        ('cycle-and-isolated-source',6,[edge(i,(i+1)%5,Q(5,4)) for i in range(5)]+[edge(4,5,Q(1))],
          [1,1,1,1,1,2],[[0,1,2],[0,2,3],[0,3,4],[5]],[(0,1),(1,2),(2,3)]),
        ('hidden-center',6,[edge(0,i,Q(3,2)) for i in range(1,6)],
          [0,1,1,1,1,1],[[0,i] for i in range(1,6)],[(i,i+1) for i in range(4)])]
    models = []
    for fixture_row in fixture:
        models.append(finite_model(base,*fixture_row))
        print('checked',fixture_row[0],flush=True)
    geometry = geometry_checks()
    tubes = [tube_decomposition(b,l) for b,l in ((1,20),(2,3),(2,20),(3,8))]
    report = {'unit':'Ising 3.3.1','models':models,'geometry':geometry,'tube_decomposition':tubes,
              'theorem_scope':'Original finite free ferromagnets with a common nonnegative source; a tree decomposition is an analysis of connected sets, not a change of Gibbs law.',
              'verification':'Exact finite spin/current/subtree checks; the general theorem is the written proof. No independent-agent or formal certification.',
              'oracle_sha256':ORACLE_SHA256,'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'models':len(models),'component_records':sum(m['component_records'] for m in models),
                      'tree_laws':geometry['tree_laws'],'tree_records':geometry['weighted_subtree_records']}))


if __name__ == '__main__':
    main()
