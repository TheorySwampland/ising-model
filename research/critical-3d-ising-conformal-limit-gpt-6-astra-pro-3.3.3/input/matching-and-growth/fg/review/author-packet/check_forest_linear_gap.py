"""One exact finite fixture for FG; no parameter search and no external helpers."""
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path


def mul(values):
    out = F(1)
    for x in values:
        out *= x
    return out


def matmul(a, b):
    return [[sum((a[i][k] * b[k][j] for k in range(len(b))), F(0))
             for j in range(len(b[0]))] for i in range(len(a))]


def transpose(a):
    return [list(x) for x in zip(*a)]


def main():
    # One seven-vertex nonuniform forest. All sums include zero-weight vertices
    # and all ordered source pairs, including repeated marks.
    n = 7
    edges = [(0, 1, F(1, 5)), (1, 2, F(1, 4)), (1, 3, F(2, 7)),
             (3, 4, F(1, 3)), (5, 6, F(0))]
    w = [F(1), F(0), F(2), F(3, 2), F(1, 3), F(4, 5), F(0)]
    adjacency = [[] for _ in range(n)]
    for e, (a, b, g) in enumerate(edges):
        adjacency[a].append((b, e))
        adjacency[b].append((a, e))
    degree = max(map(len, adjacency))
    branching = max(1, degree - 1)
    gmax = max(g for _, _, g in edges)
    assert gmax ** 4 * branching ** 3 < 1

    paths = {}
    for root in range(n):
        paths[root, root] = []
        stack = [(root, -1)]
        while stack:
            v, parent = stack.pop()
            for z, e in adjacency[v]:
                if z != parent:
                    paths[root, z] = paths[root, v] + [e]
                    stack.append((z, v))
    G = [[mul(edges[e][2] for e in paths[i, j]) if (i, j) in paths else F(0)
          for j in range(n)] for i in range(n)]
    potential = [sum((G[i][j] * w[j] for j in range(n)), F(0)) for i in range(n)]
    V = sum((w[i] * potential[i] for i in range(n)), F(0))

    spins = []
    for bits in range(1 << n):
        spin = [1 - 2 * ((bits >> i) & 1) for i in range(n)]
        probability = F(1, 1 << n) * mul(1 + g * spin[a] * spin[b]
                                       for a, b, g in edges)
        X = sum((w[i] * spin[i] for i in range(n)), F(0))
        spins.append((bits, probability, X))
    assert sum(p for _, p, _ in spins) == 1
    assert sum(p * X ** 2 for _, p, X in spins) == V
    fourth = sum(p * X ** 4 for _, p, X in spins)
    K = 3 * V ** 2 - fourth
    defect = K / (2 * V ** 2)
    qmass = [F(0) for _ in range(1 << n)]
    qnumer = [F(0) for _ in range(1 << n)]
    for bits, p, X in spins:
        for bits2, p2, Y in spins:
            q = bits ^ bits2
            joint = p * p2
            qmass[q] += joint
            qnumer[q] += joint * (X ** 2 + Y ** 2) / 2
    assert sum(qmass) == 1
    for bits in range(1 << n):
        q = [1 - 2 * ((bits >> i) & 1) for i in range(n)]
        Z = [2 * g / (1 + g * g) if q[a] == q[b] else F(0)
             for a, b, g in edges]
        M = sum((w[i] * w[j] * mul(Z[e] for e in path)
                 for (i, j), path in paths.items()), F(0))
        assert qnumer[bits] == qmass[bits] * M
    varM = sum(qnumer[q] ** 2 / qmass[q] for q in range(1 << n)) - V ** 2

    def masses(bonds, omit=None):
        parent = list(range(n))

        def find(a):
            while parent[a] != a:
                a = parent[a]
            return a

        for e, (a, b, _) in enumerate(edges):
            if bonds[e] and e != omit:
                parent[find(a)] = find(b)
        byroot = {}
        for i in range(n):
            r = find(i)
            byroot[r] = byroot.get(r, F(0)) + w[i]
        return [byroot[find(i)] for i in range(n)], sum(x * x for x in byroot.values())

    H = [F(0) for _ in range(n)]
    cutH = [[F(0), F(0)] for _ in edges]
    EQ = EQ2 = bond_total = F(0)
    raw_edge_energy = F(0)
    for bonds in product((0, 1), repeat=len(edges)):
        probability = mul(g if bonds[e] else 1 - g for e, (_, _, g) in enumerate(edges))
        bond_total += probability
        R, Q = masses(bonds)
        EQ += probability * Q
        EQ2 += probability * Q ** 2
        for v in range(n):
            H[v] += probability * R[v] ** 2
        for e, (a, b, g) in enumerate(edges):
            Rcut, _ = masses(bonds, omit=e)
            cutH[e][0] += probability * Rcut[a] ** 2
            cutH[e][1] += probability * Rcut[b] ** 2
            raw_edge_energy += probability * g * (1 - g) * (2 * Rcut[a] * Rcut[b]) ** 2
    assert bond_total == 1 and EQ == V
    varQ = EQ2 - EQ ** 2
    assert varM <= varQ

    def side_potential(v, omitted):
        return sum((w[x] * G[v][x] for x in range(n)
                    if (v, x) in paths and omitted not in paths[v, x]), F(0))

    for v in range(n):
        exact = potential[v] ** 2
        for z in range(n):
            if z != v and (v, z) in paths:
                e = paths[v, z][-1]
                exact += G[v][z] * (1 - edges[e][2]) * side_potential(z, e) ** 2
        assert exact == H[v]
        assert H[v] <= sum(G[v][z] * potential[z] ** 2 for z in range(n))
    energy = 4 * sum(g * (1 - g) * cutH[e][0] * cutH[e][1]
                     for e, (_, _, g) in enumerate(edges))
    assert energy == raw_edge_energy
    assert varQ <= energy
    gamma = gmax * (1 - gmax) if gmax <= F(1, 2) else F(1, 4)
    local_ceiling = 2 * degree * gamma * sum(h * h for h in H)
    assert energy <= local_ceiling

    cavityK = 2 * sum(w[i] * potential[i] ** 3 for i in range(n))
    for e, (a, b, g) in enumerate(edges):
        ca, cb = side_potential(a, e), side_potential(b, e)
        cavityK += 2 * g * (1 - g * g) * (ca ** 3 * cb + ca * cb ** 3)
    assert cavityK == K
    assert K >= 2 * sum(x ** 4 for x in w)

    # Leaf roots keep every child count at most max(1, Delta-1).
    roots = [0, 5]
    parent = [None] * n
    parent_edge = [None] * n
    children = [[] for _ in range(n)]
    for root in roots:
        parent[root] = root
        stack = [root]
        while stack:
            v = stack.pop()
            for z, e in adjacency[v]:
                if parent[z] is None:
                    parent[z], parent_edge[z] = v, e
                    children[v].append(z)
                    stack.append(z)
    assert max(map(len, children)) <= branching
    U = [[F(0) for _ in range(n)] for _ in range(n)]
    D0 = [[F(0) for _ in range(n)] for _ in range(n)]
    for v in range(n):
        if v in roots:
            D0[v][v] = 1
        else:
            g = edges[parent_edge[v]][2]
            U[v][parent[v]] = g
            D0[v][v] = 1 - g * g
    inverse = [[F(i == j) for j in range(n)] for i in range(n)]
    power = [row[:] for row in inverse]
    for _ in range(1, n):
        power = matmul(power, U)
        inverse = [[inverse[i][j] + power[i][j] for j in range(n)] for i in range(n)]
    assert matmul(matmul(inverse, D0), transpose(inverse)) == G

    result = {
        "status": "PASS",
        "scope": "One fixed finite rational fixture; no graph or parameter scan; author check, not independent review.",
        "vertices": n,
        "edges": [[a, b, str(g)] for a, b, g in edges],
        "weights": list(map(str, w)),
        "max_degree": degree,
        "b": branching,
        "gmax": str(gmax),
        "gap_condition_g4_b3": str(gmax ** 4 * branching ** 3),
        "original_spin_states": len(spins),
        "ordered_replica_pairs": len(spins) ** 2,
        "allocation_atoms_checked": len(qmass),
        "bond_configurations": 1 << len(edges),
        "V": str(V),
        "K": str(K),
        "delta": str(defect),
        "Var_M": str(varM),
        "Var_Q": str(varQ),
        "Var_m": str(varM / V ** 2),
        "Efron_Stein_energy": str(energy),
        "local_H_ceiling": str(local_ceiling),
        "root_H": list(map(str, H)),
        "checks": ["direct original spin and replica conditioning equals allocation polynomial",
                   "single-bond comparison Var(M) <= Var(Q)",
                   "all seven exact root-cluster second-moment identities",
                   "all seven H <= G(F squared) inequalities",
                   "cut-side independence and exact edge resampling energy",
                   "Efron-Stein and degree ceiling",
                   "old cavity identity equals direct original fourth cumulant",
                   "original K >= 2 sum(w fourth)",
                   "leaf-root covariance factorization G=B D0 B transpose"]
    }
    output = Path(__file__).with_name("forest-linear-gap-checks.json")
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"status": result["status"], "fixture_count": 1,
                      "ordered_replica_pairs": len(spins) ** 2,
                      "output": str(output)}, indent=2))


if __name__ == "__main__":
    main()
