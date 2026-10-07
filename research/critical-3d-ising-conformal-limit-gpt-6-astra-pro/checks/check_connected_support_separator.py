"""Exact all-multiplicity checks for the connected-support port obstruction.

Research certificate. No spin/current multiplicity truncation and no random probe.
Every edge parameter is exp(J), a rational > 1. The two independent current
activities are reconstructed in two different ways: three edge classes on
the specified full graph, and the closed cycle formula followed by a leaf factor.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json


def eo(r):
    r = F(r)
    return (r*r + 1/(r*r))/2 - 1, (r*r - 1/(r*r))/2


def kernel(n, edges):
    weights = [(F(1), *eo(r)) for a, b, r in edges]
    out = [[F(0) for _ in range(n)] for _ in range(n)]
    diagonal = F(0)
    for states in product(range(3), repeat=len(edges)):
        parents = list(range(n))
        parity, weight = 0, F(1)

        def find(a):
            while parents[a] != a:
                a = parents[a]
            return a

        for state, (a, b, r), edge_weights in zip(states, edges, weights):
            weight *= edge_weights[state]
            if state:
                parents[find(a)] = find(b)
            if state == 2:
                parity ^= (1 << a) | (1 << b)
        if len({find(a) for a in range(n)}) != 1:
            continue
        if not parity:
            diagonal += weight
        elif parity.bit_count() == 2:
            a, b = [a for a in range(n) if parity >> a & 1]
            out[a][b] += weight
            out[b][a] += weight
    factor = F(1, 2**(n-1))
    for a in range(n):
        out[a][a] = diagonal
        for b in range(n):
            out[a][b] *= factor
    return out


def ratio(kernel, u, v, ports):
    ap = sum((kernel[a][b] for a in ports for b in ports), F(0))
    up = sum((kernel[u][a] for a in ports), F(0))
    vp = sum((kernel[v][a] for a in ports), F(0))
    uv = kernel[u][v]
    return uv*ap/(2*up*vp), (uv, ap, up, vp)


def prod(items):
    p = F(1)
    for item in items:
        p *= item
    return p


def cycle_kernel(vertices, edge_parameters):
    """The ith parameter joins vertices[i] to vertices[(i+1) % n]."""
    n = len(vertices)
    weights = list(map(eo, edge_parameters))
    even = [x[0] for x in weights]
    odd = [x[1] for x in weights]
    scale = F(1, 2**(n-1))
    diagonal = scale * (prod(even)*(1 + sum((1/e for e in even), F(0)))
                        + prod(odd))
    out = {}
    for i, a in enumerate(vertices):
        out[a, a] = diagonal
        for j in range(i+1, n):
            b = vertices[j]
            first = set(range(i, j))
            second = set(range(n)) - first
            value = F(0)
            for path, complement in [(first, second), (second, first)]:
                value += (prod(odd[e] for e in path)
                          * prod(even[e] for e in complement)
                          * (1 + sum((1/even[e] for e in complement), F(0))))
            out[a, b] = out[b, a] = scale * value
    return out


def add_leaf(cycle, leaf, attach, parameter):
    vertices = sorted({a for a, b in cycle})
    even, odd = eo(parameter)
    out = {(a, b): even/2 * cycle[a, b] for a in vertices for b in vertices}
    for a in vertices:
        out[a, leaf] = out[leaf, a] = odd/2 * cycle[a, attach]
    out[leaf, leaf] = even/2 * cycle[attach, attach]
    return out


def poly_add(a, b):
    out = [F(0)] * max(len(a), len(b))
    for i, c in enumerate(a):
        out[i] += c
    for i, c in enumerate(b):
        out[i] += c
    return out


def poly_scale(a, b):
    return [b*c for c in a]


def poly_mul(a, b):
    out = [F(0)] * (len(a)+len(b)-1)
    for i, c in enumerate(a):
        for j, d in enumerate(b):
            out[i+j] += c*d
    return out


def interval_check():
    # h_d = 2 q^2 times the cycle kernel after division by its common factor.
    # For a ten-cycle and d <= 4 all h_d are genuine polynomials.
    hs = []
    for d in range(5):
        h = [F(0)]*13
        if d == 0:
            h[2], h[10], h[12] = 2, 10, -8
        else:
            for distance in (d, 10-d):
                h[distance] += distance
                h[distance+2] += 2-distance
        hs.append(h)
    ap = poly_scale(hs[0], 4)
    for d in range(1, 4):
        ap = poly_add(ap, poly_scale(hs[d], 2*(4-d)))
    au, av = [F(0)], [F(0)]
    for h in hs[1:]:
        au = poly_add(au, h)
    for h in hs[:-1]:
        av = poly_add(av, h)
    polynomial = poly_add(poly_mul(hs[1], ap), poly_scale(poly_mul(au, av), -2))
    coefficients = {i: int(c) for i, c in enumerate(polynomial) if c}
    expected = {2: 4, 3: 4, 4: -14, 5: -40, 6: -50, 7: -28,
                8: -32, 9: -100, 10: -82, 11: 4, 12: 28, 13: -76,
                14: -178, 15: -116, 16: -32, 17: 260, 18: 590,
                19: 216, 20: -462, 21: -364, 22: 100, 23: 112}
    assert coefficients == expected
    endpoint = F(1, 3)
    lower_coefficient = 4 + sum(F(c)*endpoint**(i-2)
                                for i, c in coefficients.items() if c < 0)
    assert lower_coefficient == F(148175762, 1162261467) > 0
    return {
        "variable": "q=tanh(J)",
        "interval": "0 < q <= 1/3",
        "difference_polynomial_coefficients": coefficients,
        "proof": "Retain the constant 4 in P/q^2, discard all other positive terms, and evaluate every negative term at q=1/3.",
        "P_over_q_squared_lower_bound": str(lower_coefficient),
        "strictly_positive": True,
        "critical_temperature_input_not_checked_by_this_program": "A separately established beta_c < 13/50 implies tanh(beta_c) < 1/3.",
    }


def check(name, edges, u, v, ports, direct, positions=None):
    n = 1 + max(max(a, b) for a, b, r in edges)
    enumerated = kernel(n, edges)
    assert len(direct) == n*n
    assert all(enumerated[a][b] == direct[a, b]
               for a in range(n) for b in range(n))
    r, values = ratio(enumerated, u, v, ports)
    assert r > 1
    # Independently check whether the ports separate the two source vertices.
    reached, todo = {u}, [u]
    while todo:
        a = todo.pop()
        for x, y, _ in edges:
            b = y if x == a else x if y == a else None
            if b is not None and b not in ports and b not in reached:
                reached.add(b)
                todo.append(b)
    separating = v not in reached
    if positions is not None:
        assert ports == sorted(a for a, pos in positions.items() if pos[2] == 0)
        actual = {frozenset((a, b)) for a, b, _ in edges}
        induced = {frozenset((a, b)) for a in range(n) for b in range(a+1, n)
                   if sum(abs(x-y) for x, y in zip(positions[a], positions[b])) == 1}
        assert actual == induced
        assert positions[u][2] > 0 > positions[v][2]
        assert separating
    return {
        "name": name,
        "edges_exp_J": edges,
        "u": u, "v": v, "ports": ports,
        "ports_separate_sources": separating,
        "positions": positions,
        "cycle_formula_equals_full_current_class_sum": True,
        "activities_order": ["A_uv", "A_p", "A_up", "A_vp"],
        "activities": list(map(str, values)),
        "ratio_Auv_Ap_over_2Aup_Avp": str(r),
        "factor_two_inequality": False,
        "exact_matrix_entries_checked": n*n,
    }


def main():
    cycle4 = cycle_kernel([0, 1, 2, 3], ["101/100", "3/2", "101/100", "3/2"])
    edges4 = [(0, 1, "101/100"), (1, 2, "3/2"),
              (2, 3, "101/100"), (3, 0, "3/2")]
    c4leaf = add_leaf(cycle4, 4, 1, "2")
    cycle8 = cycle_kernel([0, 5, 7, 1, 2, 3, 8, 6],
                         ["10", "10", "101/100", "3/2", "101/100", "3/2", "10", "10"])
    edges8 = [(0, 5, "10"), (5, 7, "10"), (7, 1, "101/100"),
              (1, 2, "3/2"), (2, 3, "101/100"), (3, 8, "3/2"),
              (8, 6, "10"), (6, 0, "10"), (1, 4, "2")]
    positions = {0: (1, 0, 2), 1: (0, 0, 0), 2: (1, 0, 0),
                 3: (2, 0, 0), 4: (0, 0, -1), 5: (0, 0, 2),
                 6: (2, 0, 2), 7: (0, 0, 1), 8: (2, 0, 1)}
    reports = [
        check("C4_nonseparating", edges4, 0, 1, [2, 3], cycle4),
        check("C4_with_leaf_separating", edges4 + [(1, 4, "2")],
              0, 4, [1, 2, 3], c4leaf),
        check("induced_cubic_subgraph_plane_separator", edges8, 0, 4, [1, 2, 3],
              add_leaf(cycle8, 4, 1, "2"), positions),
        check("uniform_cubic_support_reflected_roots",
              [(a, b, "5/4") for a, b, _ in edges8], 7, 4, [1, 2, 3],
              add_leaf(cycle_kernel([0, 5, 7, 1, 2, 3, 8, 6], ["5/4"]*8),
                       4, 1, "5/4"), positions),
    ]
    positions10 = {0: (0, 0, 0), 1: (1, 0, 0), 2: (2, 0, 0),
                   3: (3, 0, 0), 4: (3, 0, 1), 5: (3, 0, 2),
                   6: (2, 0, 2), 7: (1, 0, 2), 8: (0, 0, 2),
                   9: (0, 0, 1), 10: (0, 0, -1)}
    edges10 = [(i, (i+1) % 10, "5/4") for i in range(10)] + [(0, 10, "5/4")]
    reports.append(check("ten_cycle_uniform_reflected_roots_interval_witness",
                         edges10, 9, 10, [0, 1, 2, 3],
                         add_leaf(cycle_kernel(list(range(10)), ["5/4"]*10),
                                  10, 0, "5/4"), positions10))
    report = {
        "scope": "Exact finite zero-field ferromagnets, including a uniform-coupling induced cubic support with reflected roots; the symbolic interval covers beta_c once the separately proved beta_c bound is supplied.",
        "color_count_factor": "2^(1-|S|)",
        "all_integer_multiplicities_summed": True,
        "edge_classes": ["zero", "positive even", "odd"],
        "full_kernel_entry_equalities": sum(x["exact_matrix_entries_checked"] for x in reports),
        "examples": reports,
        "uniform_interval_proof": interval_check(),
    }
    destination = Path(__file__).resolve().parents[1] / "output" / "connected-support-separator-checks.json"
    destination.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({"checked_kernel_entries": report["full_kernel_entry_equalities"],
                      "examples": len(reports), "all_exact_checks_passed": True}))


if __name__ == "__main__":
    main()
