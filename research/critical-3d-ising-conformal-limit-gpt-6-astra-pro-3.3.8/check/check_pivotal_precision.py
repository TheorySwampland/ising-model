#!/usr/bin/env python3
"""Batch 05: exact native interface Gram and color/geometry precision checks.

Only new claims are asserted.  This is a finite Edwards--Sokal dictionary
check, with inhomogeneous rational edge probabilities and mixed observed
boundary signs; it is not a critical asymptotic computation.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product
import hashlib
import json
from pathlib import Path


counts = defaultdict(int)


def check(label, condition):
    counts[label] += 1
    assert condition, label


def zero(d):
    return [[F(0) for _ in range(d)] for _ in range(d)]


def add(a, b, factor=F(1)):
    return [[x + factor*y for x, y in zip(ar, br)] for ar, br in zip(a, b)]


def mul(a, b):
    return [[sum(x*y for x, y in zip(ar, bc)) for bc in zip(*b)] for ar in a]


def outer(a, b=None):
    if b is None:
        b = a
    return [[x*y for y in b] for x in a]


def scale(a, c):
    return [[c*x for x in row] for row in a]


def determinant(a):
    a = [r[:] for r in a]
    ans = F(1)
    for i in range(len(a)):
        j = next((j for j in range(i, len(a)) if a[j][i]), None)
        if j is None:
            return F(0)
        if j != i:
            a[i], a[j] = a[j], a[i]
            ans = -ans
        pivot = a[i][i]
        ans *= pivot
        for j in range(i+1, len(a)):
            ratio = a[j][i]/pivot
            for k in range(i+1, len(a)):
                a[j][k] -= ratio*a[i][k]
    return ans


def inverse(a):
    n = len(a)
    b = [row[:] + [F(i == j) for j in range(n)] for i, row in enumerate(a)]
    for i in range(n):
        pivot = next(j for j in range(i, n) if b[j][i])
        b[i], b[pivot] = b[pivot], b[i]
        q = b[i][i]
        b[i] = [x/q for x in b[i]]
        for j in range(n):
            if j != i:
                q = b[j][i]
                b[j] = [x-q*y for x, y in zip(b[j], b[i])]
    return [row[n:] for row in b]


def psd(label, a):
    for k in range(1, len(a)+1):
        for inds in combinations(range(len(a)), k):
            check(label, determinant([[a[i][j] for j in inds] for i in inds]) >= 0)


def equal(label, a, b):
    for ar, br in zip(a, b):
        for x, y in zip(ar, br):
            check(label, x == y)


def covariance(values, probs):
    d = len(values[0])
    mean = [sum(w*x[i] for w, x in zip(probs, values)) for i in range(d)]
    matrix = [[sum(w*x[i]*x[j] for w, x in zip(probs, values))-mean[i]*mean[j]
               for j in range(d)] for i in range(d)]
    return mean, matrix


def covariance_cross(xs, ys, probs):
    d = len(xs[0])
    mx = [sum(w*x[i] for w, x in zip(probs, xs)) for i in range(d)]
    my = [sum(w*y[i] for w, y in zip(probs, ys)) for i in range(d)]
    return [[sum(w*x[i]*y[j] for w, x, y in zip(probs, xs, ys))-mx[i]*my[j]
             for j in range(d)] for i in range(d)]


def gram_record(name, q, k, b, pis, zs, edges, probs, cell):
    d = len(cell)
    full = zero(d)
    boundary = zero(d)
    diagonal = zero(d)
    for e, ((u, v), p) in enumerate(zip(edges, probs)):
        c = p/(4*(1-p)*pis[e])
        term = scale(outer(zs[e]), c)
        full = add(full, term)
        if (u in cell) != (v in cell):
            boundary = add(boundary, term)
            inside = u if u in cell else v
            diagonal[cell.index(inside)][cell.index(inside)] += c
            equal("boundary_interface_column", [zs[e]], [k[cell.index(inside)]])
    qi, ki = inverse(q), inverse(k)
    parallel = add(k, mul(mul(k, qi), k), -1)
    psd("interface_Gram_below_coin_variance", add(b, full, -1))
    psd("coin_variance_below_parallel_matrix", add(parallel, b, -1))
    psd("internal_color_minus_coin_variance", add(k, b, -1))
    psd("total_variance_minus_four_coin_variance", add(q, b, -4))
    psd("full_interface_precision_bound", add(add(ki, qi, -1), mul(mul(ki, full), ki), -1))
    psd("boundary_precision_bound", add(add(ki, qi, -1), diagonal, -1))
    resolvent = inverse(add(qi, diagonal))
    psd("native_resolvent_bound", add(resolvent, k, -1))
    # The Woodbury formula is evaluated through a full nonsingular inverse;
    # diagonal can have zeros away from the inner boundary.
    woodbury_gap = add(q, resolvent, -1)
    psd("geometry_above_resolvent_gap", add(add(q, k, -1), woodbury_gap, -1))
    qm, km, bm = map(lambda m: sum(map(sum, m)), (q, k, b))
    jm = qm-km
    em, eb = sum(map(sum, full)), sum(map(sum, boundary))
    check("scalar_harmonic_budget", bm*qm <= km*jm)
    check("scalar_quarter_budget", 4*em <= qm)
    check("interior_edges_strictly_improve_boundary_budget", em > eb)
    return {"record": name, "Q_mass": str(qm), "K_mass": str(km),
            "J_mass": str(jm), "B_mass": str(bm),
            "all_edge_interface_energy": str(em), "boundary_interface_energy": str(eb),
            "agreement_probabilities": [str(x) for x in pis],
            "boundary_precision_diagonal": [str(diagonal[i][i]) for i in range(d)]}


def run_graph(name, n, edges, boundary, probs):
    cell = tuple(v for v in range(n) if v not in boundary)
    d = len(cell)
    rows = []
    by_sigma, by_tau = defaultdict(list), defaultdict(list)
    for bits in product((0, 1), repeat=len(edges)):
        parent = list(range(n))

        def find(x):
            while parent[x] != x:
                x = parent[x]
            return x

        weight = F(1)
        for bit, (u, v), p in zip(bits, edges, probs):
            weight *= p if bit else 1-p
            if bit:
                parent[find(u)] = find(v)
        groups = defaultdict(set)
        for x in range(n):
            groups[find(x)].add(x)
        clusters = list(groups.values())
        root = {x: i for i, cl in enumerate(clusters) for x in cl}
        seen = [bool(cl.intersection(boundary)) for cl in clusters]
        kval = [[F(root[x] == root[y] and not seen[root[x]]) for y in cell] for x in cell]
        zval = []
        for u, v in edges:
            cu, cv = root[u], root[v]
            if cu == cv or seen[cu] == seen[cv]:
                zval.append([F(0)]*d)
            else:
                hidden = cv if seen[cu] else cu
                zval.append([F(root[x] == hidden) for x in cell])
        for signs in product((-1, 1), repeat=len(clusters)):
            sigma = tuple(signs[root[x]] for x in range(n))
            bval = [F(sigma[x] if seen[root[x]] else 0) for x in cell]
            row = {"weight": weight, "sigma": sigma, "bits": bits,
                   "b": bval, "k": kval, "z": zval}
            rows.append(row)
            by_sigma[sigma].append(row)
            by_tau[tuple(sigma[v] for v in boundary)].append(row)
    norm = sum(row["weight"] for row in rows)
    beta, coin, ivecs = {}, {}, {}
    for sigma, sr in by_sigma.items():
        z = sum(row["weight"] for row in sr)
        weights = [row["weight"]/z for row in sr]
        beta[sigma], coin[sigma] = covariance([row["b"] for row in sr], weights)
        ivecs[sigma] = []
        for e, ((u, v), p) in enumerate(zip(edges, probs)):
            if sigma[u] != sigma[v]:
                ivecs[sigma].append([F(0)]*d)
            else:
                ivecs[sigma].append([sigma[u]*sum(w*row["b"][i]*(row["bits"][e]-p)
                                                   for w, row in zip(weights, sr))/(p*(1-p))
                                      for i in range(d)])
    records = []
    aq, ak, ab = zero(d), zero(d), zero(d)
    az = [[F(0)]*d for _ in edges]
    apis = [F(0)]*len(edges)
    for tau, tr in by_tau.items():
        z = sum(row["weight"] for row in tr)
        weights = [row["weight"]/z for row in tr]
        spinvec = [[F(row["sigma"][x]) for x in cell] for row in tr]
        betavec = [beta[row["sigma"]] for row in tr]
        _, q = covariance(spinvec, weights)
        _, j = covariance([row["b"] for row in tr], weights)
        k = [[sum(w*row["k"][i][j] for w, row in zip(weights, tr))
              for j in range(d)] for i in range(d)]
        b = [[sum(w*coin[row["sigma"]][i][j] for w, row in zip(weights, tr))
              for j in range(d)] for i in range(d)]
        cross = covariance_cross(spinvec, betavec, weights)
        equal("cross_covariance_spin_beta_equals_geometry", cross, j)
        diff = [[x-y for x, y in zip(s, t)] for s, t in zip(spinvec, betavec)]
        doubled = [[x-2*y for x, y in zip(s, t)] for s, t in zip(spinvec, betavec)]
        equal("color_minus_coin_is_residual_covariance", add(k, b, -1), covariance(diff, weights)[1])
        equal("quarter_identity_is_residual_covariance", add(q, b, -4), covariance(doubled, weights)[1])
        zs = [[sum(w*row["z"][e][i] for w, row in zip(weights, tr))
               for i in range(d)] for e in range(len(edges))]
        pis = [sum(w*F(row["sigma"][u] == row["sigma"][v]) for w, row in zip(weights, tr))
               for u, v in edges]
        for e, p in enumerate(probs):
            lhs = [(1-p)*sum(w*ivecs[row["sigma"]][e][i] for w, row in zip(weights, tr))
                   for i in range(d)]
            equal("all_edge_half_color_identity", [lhs], [[x/2 for x in zs[e]]])
        records.append(gram_record(str(tau), q, k, b, pis, zs, edges, probs, cell))
        wt = z/norm
        aq, ak, ab = add(aq, scale(q, wt)), add(ak, scale(k, wt)), add(ab, scale(b, wt))
        for e in range(len(edges)):
            apis[e] += wt*pis[e]
            az[e] = [x+wt*y for x, y in zip(az[e], zs[e])]
    records.append(gram_record("annealed: inverse after averaging", aq, ak, ab, apis, az,
                               edges, probs, cell))
    return {"graph": name, "vertices": n, "edges": edges, "observed_vertices": boundary,
            "edge_probabilities": [str(p) for p in probs], "joint_ES_states": len(rows),
            "records": records}


graphs = [
    ("five-site path, homogeneous", 5, [(i, i+1) for i in range(4)], (0, 4), [F(1, 2)]*4),
    ("five-site path, inhomogeneous", 5, [(i, i+1) for i in range(4)], (0, 4),
     [F(1, 3), F(2, 3), F(1, 2), F(3, 5)]),
    ("square, inhomogeneous", 4, [(0, 1), (1, 2), (2, 3), (3, 0)], (0,),
     [F(1, 3), F(1, 2), F(2, 3), F(3, 5)]),
    ("ladder, inhomogeneous", 6,
     [(0, 1), (1, 2), (3, 4), (4, 5), (0, 3), (1, 4), (2, 5)], (0, 5),
     [F(1, 3), F(2, 3), F(1, 2), F(3, 5), F(2, 5), F(1, 4), F(3, 4)]),
]
reports = [run_graph(*g) for g in graphs]
result = {"status": "passed", "scope": "Exact finite ES identities with actual observed-spin law; no critical rate",
          "exact_assertions": sum(counts.values()), "assertion_classes": dict(sorted(counts.items())),
          "graphs": reports, "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
Path(__file__).with_name("pivotal-precision-result.json").write_text(json.dumps(result, indent=2)+"\n")
print(json.dumps({k: v for k, v in result.items() if k != "graphs"}, indent=2))
