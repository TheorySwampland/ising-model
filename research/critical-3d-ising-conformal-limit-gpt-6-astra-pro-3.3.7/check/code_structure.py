"""Exact finite-graph audit for the Ising code/Hodge obstruction.

Run from this unit with:
    uv run --no-project python check/code_structure.py

Only Python's standard library is used. Fractions verify separate spin,
edge-syndrome, and MacWilliams constructions. This is finite verification;
the arbitrary-graph proof is in work/code-structure.md.
"""

from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial
import json
from pathlib import Path


def induced_graph(points):
    points = list(points)
    edges = [(i, j) for i, j in combinations(range(len(points)), 2)
             if sum(abs(a-b) for a, b in zip(points[i], points[j])) == 1]
    return points, edges


def boundary(mask, edges):
    out = 0
    for e, (i, j) in enumerate(edges):
        if mask >> e & 1:
            out ^= (1 << i) | (1 << j)
    return out


def component_count(n, edges, mask):
    parent = list(range(n))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    for e, (i, j) in enumerate(edges):
        if mask >> e & 1:
            parent[find(i)] = find(j)
    return len({find(i) for i in range(n)})


def edge_construction(n, edges, activity):
    coset, value = defaultdict(list), defaultdict(F)
    for mask in range(1 << len(edges)):
        a = boundary(mask, edges)
        weight = F(1)
        for e, t in enumerate(activity):
            if mask >> e & 1:
                weight *= t
        coset[a].append(mask)
        value[a] += weight
    return dict(coset), dict(value)


def spin_transform(n, edges, activity):
    """All spin numerators by an independent Walsh transform."""
    out = []
    for spin in range(1 << n):
        w = F(1)
        for (i, j), t in zip(edges, activity):
            parity = ((spin >> i) ^ (spin >> j)) & 1
            w *= 1 + (-1 if parity else 1) * t
        out.append(w)
    width = 1
    while width < len(out):
        for start in range(0, len(out), 2*width):
            for j in range(start, start+width):
                a, b = out[j], out[j+width]
                out[j], out[j+width] = a+b, a-b
        width *= 2
    return out


def homogenized(mask, m):
    return (m-mask.bit_count(),) + tuple((mask >> e) & 1 for e in range(m))


def no_exchange_witness(masks, m):
    support = {homogenized(mask, m) for mask in masks}
    for alpha in support:
        for beta in support:
            for i in range(m+1):
                if alpha[i] <= beta[i]:
                    continue
                possible = False
                for j in range(m+1):
                    if alpha[j] >= beta[j]:
                        continue
                    moved = list(alpha)
                    moved[i] -= 1
                    moved[j] += 1
                    if tuple(moved) in support:
                        possible = True
                        break
                if not possible:
                    return {"alpha": alpha, "beta": beta, "coordinate": i}
    return None


def check_graph(name, points):
    points, edges = induced_graph(points)
    n, m = len(points), len(edges)
    activity = [F(e+1, e+8) for e in range(m)]
    coset, values = edge_construction(n, edges, activity)
    transformed = spin_transform(n, edges, activity)
    for a in range(1 << n):
        assert transformed[a] == (1 << n)*values.get(a, F(0))

    cuts = set()
    for spin in range(1 << n):
        cut = sum(1 << e for e, (i, j) in enumerate(edges)
                  if ((spin >> i) ^ (spin >> j)) & 1)
        cuts.add(cut)
    dual = {}
    factor = F(1, len(cuts))
    for t in activity:
        factor *= 1+t
    for cut in cuts:
        weight = F(1)
        for e, t in enumerate(activity):
            if cut >> e & 1:
                weight *= (1-t)/(1+t)
        dual[cut] = weight
    for a, masks in coset.items():
        representative = masks[0]
        macwilliams = factor * sum(
            (-weight if (representative & cut).bit_count() % 2 else weight)
            for cut, weight in dual.items())
        assert macwilliams == values[a]

    k = component_count(n, edges, (1 << m)-1)
    dimension = m-n+k
    assert len(coset[0]) == 1 << dimension
    assert len(cuts) == 1 << (n-k)
    for masks in coset.values():
        assert len(masks) == 1 << dimension
    witnesses = [no_exchange_witness(masks, m) for masks in coset.values()]
    if dimension:
        assert all(w is not None for w in witnesses)
    else:
        assert all(w is None for w in witnesses)
    return {
        "graph": name,
        "point": points,
        "edge": edges,
        "cycle_dimension": dimension,
        "nonempty_coset": len(coset),
        "code_minimum_distance": min((a.bit_count() for a in coset[0] if a), default=None),
        "all_spin_coset_identities": 1 << n,
        "all_MacWilliams_coset_identities": len(coset),
        "homogenized_non_M_convex_coset": sum(w is not None for w in witnesses),
        "sample_exchange_failure": next((w for w in witnesses if w), None),
        "FK_cycle_Hessian_witness": fk_cycle_witness(n, edges, coset[0]),
    }


def fk_cycle_witness(n, edges, cycle_code):
    """Differentiate the full FK expansion; check a two-positive-direction minor."""
    nonzero = [mask for mask in cycle_code if mask]
    if not nonzero:
        return None
    cycle = min(nonzero, key=int.bit_count)
    edge_indices = [e for e in range(len(edges)) if cycle >> e & 1]
    remaining = edge_indices[:2]
    pair = sum(1 << e for e in remaining)
    contract = cycle ^ pair
    m = len(edges)
    M = m-contract.bit_count()
    n_contracted = component_count(n, edges, contract)
    q = F(2)
    scale = q**(n_contracted-2)*factorial(M-2)
    derivative = defaultdict(F)
    for mask in range(1 << m):
        if mask & contract != contract:
            continue
        after_edge_derivative = mask ^ contract
        if after_edge_derivative & ~pair:
            continue  # Other variables are specialized to zero in the quadratic.
        z_power = m-mask.bit_count()
        if z_power < M-2:
            continue
        exponent = (z_power-(M-2),) + tuple(int(bool(mask & (1 << e))) for e in remaining)
        coefficient = q**component_count(n, edges, mask)
        coefficient *= factorial(z_power)//factorial(z_power-(M-2))
        derivative[exponent] += coefficient/scale
    expected = {(2, 0, 0): q*q*M*(M-1)/2, (1, 1, 0): q*(M-1),
                (1, 0, 1): q*(M-1), (0, 1, 1): q}
    assert dict(derivative) == expected
    a, b = q*q*M*(M-1), q*(M-1)
    positive_block_determinant = a*q-2*b*b
    assert positive_block_determinant == q*q*(M-1)*(q*M-2*(M-1)) > 0
    return {"cycle_edge": edge_indices, "contract_edge": [e for e in edge_indices if e not in remaining],
            "remaining_edge_count": M, "normalized_Hessian":
            [[str(a), str(b), str(b)], [str(b), "0", str(q)], [str(b), str(q), "0"]],
            "positive_block_determinant": str(positive_block_determinant),
            "positive_block_trace": str(a+q), "antisymmetric_eigenvalue": str(-q)}


def check_square_fk():
    points, edges = induced_graph(product(range(2), range(2), [0]))
    assert len(edges) == 4
    q = F(2)
    derivative = defaultdict(F)
    for mask in range(16):
        if mask & 12 != 12:
            continue
        exponent = (4-mask.bit_count(), int(bool(mask & 1)), int(bool(mask & 2)))
        derivative[exponent] += q**component_count(4, edges, mask)
    assert dict(derivative) == {(2, 0, 0): F(4), (1, 1, 0): F(2),
                                (1, 0, 1): F(2), (0, 1, 1): F(2)}
    hessian = [[F(8), F(2), F(2)], [F(2), F(0), F(2)], [F(2), F(2), F(0)]]
    det = (hessian[0][0]*(hessian[1][1]*hessian[2][2]-hessian[1][2]*hessian[2][1])
           - hessian[0][1]*(hessian[1][0]*hessian[2][2]-hessian[1][2]*hessian[2][0])
           + hessian[0][2]*(hessian[1][0]*hessian[2][1]-hessian[1][1]*hessian[2][0]))
    assert det == -16
    # The (x1-x2) direction has eigenvalue -2; the complementary block
    # has characteristic polynomial lambda^2 - 10 lambda + 8.
    assert all(sum(hessian[i][j]*[0, 1, -1][j] for j in range(3))
               == -2*[0, 1, -1][i] for i in range(3))
    return {"q": "2", "hessian": [[str(x) for x in row] for row in hessian],
            "determinant": str(det), "eigenvalue": ["-2", "5-sqrt(17)", "5+sqrt(17)"],
            "positive_eigenvalue_count": 2}


def check_source_loss():
    t = F(1, 3)
    path, path_edges = induced_graph([(i, 0, 0) for i in range(5)])
    star, star_edges = induced_graph([(0, 0, 0), (1, 0, 0), (-1, 0, 0),
                                     (0, 1, 0), (0, -1, 0)])
    summary = {}
    for name, points, edges, selected, expected in [
        ("path", path, path_edges, [0, 1, 3, 4], -2*t**6),
        ("star", star, star_edges, [1, 2, 3, 4], -2*t**4),
    ]:
        transform = spin_transform(5, edges, [t]*4)
        moment = lambda a: transform[sum(1 << i for i in a)]/transform[0]
        a, b, c, d = selected
        u4 = (moment(selected)-moment([a, b])*moment([c, d])
              -moment([a, c])*moment([b, d])-moment([a, d])*moment([b, c]))
        variance = F(5)+2*sum(moment([i, j]) for i, j in combinations(range(5), 2))
        assert u4 == expected
        assert edge_construction(5, edges, [t]*4)[1][0] == 1
        summary[name] = {"activity": str(t), "variance_total_spin": str(variance),
                         "selected_source": selected, "four_point_cumulant": str(u4)}
    assert summary["path"]["variance_total_spin"] != summary["star"]["variance_total_spin"]
    # A one-column binary parity-check matrix with column 1111 preserves
    # generic code/MacWilliams structure but is a four-body, not pair, interaction.
    weight = []
    for spin in range(16):
        weight.append(1 + t*(-1 if spin.bit_count() % 2 else 1))
    total = sum(weight)
    pair = sum(w*(-1 if (spin & 3).bit_count() % 2 else 1)
               for spin, w in enumerate(weight))/total
    fourth = sum(w*(-1 if spin.bit_count() % 2 else 1)
                 for spin, w in enumerate(weight))/total
    assert pair == 0 and fourth == t
    summary["four_body_code"] = {"pair_moment": str(pair), "four_point_cumulant": str(fourth)}
    return summary


def main():
    graph = [
        check_graph("path5", [(i, 0, 0) for i in range(5)]),
        check_graph("star5", [(0, 0, 0), (1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0)]),
        check_graph("square4", product(range(2), range(2), [0])),
        check_graph("ladder6", product(range(3), range(2), [0])),
        check_graph("cube8", product(range(2), repeat=3)),
    ]
    report = {"status": "passed", "arithmetic": "exact rational",
              "graph": graph, "square_FK": check_square_fk(), "source_loss": check_source_loss()}
    target = Path(__file__).with_suffix(".json")
    target.write_text(json.dumps(report, indent=2)+"\n", encoding="utf-8")
    print(json.dumps({"status": "passed", "graph": len(graph),
                      "spin_coset_identity": sum(g["all_spin_coset_identities"] for g in graph),
                      "MacWilliams_coset_identity": sum(g["all_MacWilliams_coset_identities"] for g in graph),
                      "non_M_convex_coset": sum(g["homogenized_non_M_convex_coset"] for g in graph),
                      "report": str(target)}, indent=2))


if __name__ == "__main__":
    main()
