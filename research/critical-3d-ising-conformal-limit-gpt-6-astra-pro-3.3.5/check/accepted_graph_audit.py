"""Author-side reverse audit of AI's graph and generating-function step.

This deliberately does not repeat the prior current-state enumeration.
All reported comparisons are integer or Fraction comparisons.
"""

from collections import Counter, deque
from fractions import Fraction as F
from itertools import combinations, product
import json
import math
from pathlib import Path


def adj_of(n, edges):
    adj = [[] for _ in range(n)]
    for x, y in edges:
        adj[x].append(y)
        adj[y].append(x)
    return adj


def rooted_tree(n, adj, root):
    parent = [-2] * n
    parent[root] = -1
    queue = deque([root])
    edges = []
    while queue:
        x = queue.popleft()
        for y in adj[x]:
            if parent[y] == -2:
                parent[y] = x
                edges.append((x, y))
                queue.append(y)
    if len(edges) != n - 1:
        return None
    deg = [0] * n
    child = [0] * n
    for x, y in edges:
        deg[x] += 1
        deg[y] += 1
        child[x] += 1
    return deg, child


def determinant(a):
    a = [r[:] for r in a]
    n = len(a)
    if n == 0:
        return 1
    previous = 1
    for k in range(n - 1):
        pivot = a[k][k]
        assert pivot > 0
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                numerator = a[i][j] * pivot - a[i][k] * a[k][j]
                assert numerator % previous == 0
                a[i][j] = numerator // previous
        previous = pivot
    return a[-1][-1]


def tree_count(n, adj):
    lap = [[0] * (n - 1) for _ in range(n - 1)]
    for x in range(n - 1):
        lap[x][x] = len(adj[x])
        for y in adj[x]:
            if y < n - 1:
                lap[x][y] = -1
    return determinant(lap)


graphs = 0
connected_graphs = 0
root_checks = 0
plus_one_cases = 0
spanning_tree_bound_checks = 0
for n in range(1, 7):
    ee = list(combinations(range(n), 2))
    for mask in range(1 << len(ee)):
        graphs += 1
        edges = [e for j, e in enumerate(ee) if mask & (1 << j)]
        adj = adj_of(n, edges)
        first = rooted_tree(n, adj, 0)
        if first is None:
            continue
        connected_graphs += 1
        branches = sum(len(row) >= 3 for row in adj)
        excess = len(edges) - n + 1
        assert excess <= 2 * branches + 1
        tau = tree_count(n, adj)
        assert 1 <= tau <= math.comb(n - 1 + excess, excess)
        spanning_tree_bound_checks += 1
        for root in range(n):
            deg, child = rooted_tree(n, adj, root)
            bt = sum(d >= 3 for d in deg)
            bout = sum(c >= 2 for c in child)
            assert bt <= branches
            assert bout == bt + int(deg[root] == 2)
            assert bout <= branches + 1
            plus_one_cases += bout > bt
            root_checks += 1
print("Exhaustive graph-shape phase passed.", flush=True)


def prufer_tree(n, seq):
    deg = [1] * n
    for x in seq:
        deg[x] += 1
    edges = []
    for x in seq:
        leaf = next(i for i in range(n) if deg[i] == 1)
        edges.append((leaf, x))
        deg[leaf] -= 1
        deg[x] -= 1
    if n >= 2:
        leaves = [i for i in range(n) if deg[i] == 1]
        edges.append(tuple(leaves))
    return edges


all_tree_root_checks = 0
all_tree_count = 0
for n in (2, 3, 4, 5, 6, 7):
    for seq in product(range(n), repeat=max(0, n - 2)):
        ee = prufer_tree(n, seq)
        adj = adj_of(n, ee)
        branches = sum(len(row) >= 3 for row in adj)
        leaves = sum(len(row) == 1 for row in adj)
        assert leaves <= 4 * branches + 2
        for root in range(n):
            deg, child = rooted_tree(n, adj, root)
            assert sum(c >= 2 for c in child) == branches + int(deg[root] == 2)
            all_tree_root_checks += 1
        all_tree_count += 1
print("All labelled trees through seven vertices passed.", flush=True)


def convolution(left, right, cap):
    out = Counter()
    for (n1, b1, e1), c1 in left.items():
        for (n2, b2, e2), c2 in right.items():
            if n1 + n2 <= cap:
                out[n1+n2, b1+b2, e1+e2] += c1 * c2
    return out


def combine_children(polys, degree_exponent, cap):
    # k is the number of distinct forward neighbour slots used.
    by_k = {0: Counter({(0, 0, 0): 1})}
    for poly in polys:
        nxt = {k: val.copy() for k, val in by_k.items()}
        for k, val in by_k.items():
            addition = convolution(val, poly, cap - 1)
            nxt.setdefault(k+1, Counter()).update(addition)
        by_k = nxt
    out = Counter()
    for k, poly in by_k.items():
        for (n, b, e), count in poly.items():
            out[n+1, b+int(k >= 2), e+degree_exponent] += count
    return out


def tree_polynomial(n, edges):
    """Exact embedded tree count by root,size,out-branch count,ambient degrees."""
    adj = adj_of(n, edges)
    edge_set = {tuple(sorted(e)) for e in edges}
    out = [Counter() for _ in range(n)]
    for size in range(1, n+1):
        for vv in combinations(range(n), size):
            exponent = sum(len(adj[v]) - 2 for v in vv)
            if size == 1:
                out[vv[0]][1, 0, exponent] += 1
                continue
            for seq in product(range(size), repeat=size-2):
                ee = [(vv[a], vv[b]) for a, b in prufer_tree(size, seq)]
                if not all(tuple(sorted(e)) in edge_set for e in ee):
                    continue
                td = {v: 0 for v in vv}
                for a, b in ee:
                    td[a] += 1
                    td[b] += 1
                bt = sum(d >= 3 for d in td.values())
                for root in vv:
                    out[root][size, bt + int(td[root] == 2), exponent] += 1
    return out


q = F(13, 50)
lam = 5*q*(1-q*q)**4
gap = 1-lam
aa = (1-q*q)**(-2)
uu = 1+gap/4
bb = 4*aa/gap
zz = 1/(4*(1+q*bb)**5)
croot = uu*aa*(1+6*q*bb+zz*(1+q*bb)**6)

def weight_sum(poly):
    return sum(F(count) * q**(n-1) * (1-q*q)**e * uu**n * zz**b
               for (n, b, e), count in poly.items())

selected = {
    "isolated": (1, []),
    "single_edge": (2, [(0, 1)]),
    "path7": (7, [(i, i+1) for i in range(6)]),
    "cycle3": (3, [(0, 1), (1, 2), (0, 2)]),
    "cycle7": (7, [(i, (i+1) % 7) for i in range(7)]),
    "star6": (7, [(0, i) for i in range(1, 7)]),
    "theta": (6, [(0, 1), (1, 5), (0, 2), (2, 3), (3, 5), (0, 4), (4, 5)]),
    "lollipop": (7, [(0, 1), (1, 2), (2, 0), (2, 3), (3, 4), (4, 5), (5, 6)]),
    "K33": (6, [(a, b) for a in range(3) for b in range(3, 6)]),
    "K7": (7, list(combinations(range(7), 2))),
}
polynomial_checks = []
for name, (n, edges) in selected.items():
    adj = adj_of(n, edges)
    actual = tree_polynomial(n, edges)
    # Separate derivation via forward-neighbour slot recursion.
    message = {(v, p): Counter({(1, 0, len(adj[v])-2): 1})
               for v in range(n) for p in adj[v]}
    for _ in range(n-1):
        message = {
            (v, p): combine_children(
                [message[w, v] for w in adj[v] if w != p], len(adj[v])-2, n)
            for v in range(n) for p in adj[v]
        }
    checked = 0
    max_ratio = F(0)
    for root in range(n):
        abstract = combine_children([message[w, root] for w in adj[root]],
                                    len(adj[root])-2, n)
        for key, count in actual[root].items():
            assert count <= abstract[key], (name, root, key, count, abstract[key])
            checked += 1
        actual_weight = weight_sum(actual[root])
        abstract_weight = weight_sum(abstract)
        assert actual_weight <= abstract_weight <= croot
        max_ratio = max(max_ratio, actual_weight / croot)
    polynomial_checks.append({
        "graph": name, "vertices": n, "edges": len(edges),
        "coefficientwise_comparisons": checked,
        "max_actual_weight_over_root_bound": str(max_ratio),
    })
print("Rooted slot-polynomial domination passed.", flush=True)

# Long cycles: closed formula, not current-state enumeration.
cycle_formula_checks = 0
for t in (F(1, 5), F(9, 41), F(13, 50)):
    s2 = t*t/(1-t*t)
    sc = t/(1-t*t)
    exp2b = (1+t)/(1-t)
    for n in range(3, 65):
        activity_sum = F(0)
        for d in range(n):
            if d == 0:
                ww = n*s2**(n-1) + 2*s2**n*(1+t**(-n))
            else:
                ww = (s2**(n-1)*(d*t**(-(n-d))+(n-d)*t**(-d))
                      + 2*s2**n*(t**(-d)+t**(-(n-d))))
            assert ww <= n*exp2b*sc**(n-1)
            activity_sum += ww
            cycle_formula_checks += 1
        z02 = (1-t*t)**(-n) * (1+t**n)**2
        variance = n*sum((t**d+t**(n-d))/(1+t**n) for d in range(n))
        q_whole = n*activity_sum/(variance*z02)
        atom_rhs = (1-t*t)**2/variance*n*n*n*(1-t)**(-2)*t**(n-1)
        assert q_whole <= atom_rhs
print("Long-cycle activity formula phase passed.", flush=True)

# Periodic geometry that saturates g <= 2B+1 at degree six.
torus_vertices = list(product(range(3), repeat=3))
torus_index = {x: j for j, x in enumerate(torus_vertices)}
torus_edges = set()
for x in torus_vertices:
    for axis in range(3):
        y = list(x)
        y[axis] = (y[axis]+1) % 3
        torus_edges.add(tuple(sorted((torus_index[x], torus_index[tuple(y)]))))
torus_adj = adj_of(len(torus_vertices), torus_edges)
assert all(len(row) == 6 for row in torus_adj)
torus_branches = len(torus_vertices)
torus_excess = len(torus_edges) - len(torus_vertices) + 1
assert torus_excess == 2*torus_branches + 1

# Counterexamples to tempting, but unclaimed, simplifications.
assert 6*q*(1-q*q)**4 > 1  # Root cannot use the nonroot linear contraction.
false_full_collar_ratio = 2/(1+q)*(1-q*q)**10
assert false_full_collar_ratio < 1  # Would undershoot Q(full edge)=q.
report = {
    "status": "passed",
    "kind": "Author-side reverse audit; not an author-external independent review.",
    "scope": "Graph combinatorics, rooted slot generating polynomial and closed long-cycle activity formula. Prior current-state enumeration was not repeated.",
    "all_small_graphs": {"labelled_simple_graphs_n_le_6": graphs,
        "connected_graphs": connected_graphs,
        "canonical_root_branch_checks": root_checks,
        "root_degree_two_plus_one_cases": plus_one_cases,
        "cycle_excess_and_tree_count_checks": spanning_tree_bound_checks},
    "all_labelled_trees": {"n_2_through_7": all_tree_count,
        "all_root_checks": all_tree_root_checks},
    "exact_rooted_polynomial_comparison": polynomial_checks,
    "long_cycle_activity_checks": cycle_formula_checks,
    "periodic_degree_six_saturation": {"graph": "3 by 3 by 3 simple torus",
        "vertices": len(torus_vertices), "edges": len(torus_edges),
        "cycle_excess": torus_excess, "induced_branch_vertices": torus_branches},
    "rejected_simplifications": [
        "P3 rooted at its middle has B_tree=0 but b_out=1; the +1 is necessary.",
        "A Hamilton path spanning K4 has B_tree=0, while the induced K4 has cycle excess 3; cycle excess must use induced-graph B, not chosen-tree B.",
        "At a degree-six root the raw linear coefficient is >1 at t=13/50; root is handled once by C_root, not by the nonroot contraction.",
        "Assigning a full cubic collar to a finite single-edge graph is false; its resulting AI17 bound would undershoot Q(full edge) at t=13/50.",
    ],
    "fake_collar_AI17_ratio_to_actual_single_edge_Q": str(false_full_collar_ratio),
    "new_theorem_claim": False,
}
out = Path(__file__).with_suffix(".json")
out.write_text(json.dumps(report, indent=2) + "\n")
print(json.dumps({k: v for k, v in report.items() if k != "exact_rooted_polynomial_comparison"}, indent=2))
