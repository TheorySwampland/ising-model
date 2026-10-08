#!/usr/bin/env python3
"""One author finite diagnostic for BI's original NS terminal-graph tilt.

All path probabilities and identities use exact Fraction arithmetic.
Calibration: w_i=1, t=1/5, N in (4,8,16,24), distinct from the main
Gaussian-shaped family. No critical coupling is approximated.
Natural vertex order and right-before-left incident edges make the original
parity query trace exactly the interval between the two physical marks.
The separate cubic BFS fixture checks support and feasibility only.
"""
from collections import Counter, defaultdict, deque
from fractions import Fraction as F
from itertools import product
from math import log, exp
from pathlib import Path
import hashlib
import json


def fs(value):
    return str(value)


def interval_variance(length, t):
    return F(length) + 2 * sum(
        (length - d) * t ** d for d in range(1, length)
    )


def endpoint_potential(left, right, root, t):
    return sum((t ** abs(x - root) for x in range(left, right + 1)), F(0))


def signed_response(N, lo, hi, t):
    # E[sigma_a sigma_b M^2]/G_ab: reweighted bond mean 1/t inside
    # [lo,hi), t outside. This is algebra, not a positive spin law.
    h = F(0)
    total = F(N + 1)
    for edge in range(N):
        bond_mean = 1 / t if lo <= edge < hi else t
        h = bond_mean * (1 + h)
        total += 2 * h
    return total


def terminal_variance(N, lo, hi, t):
    if lo == hi:
        return interval_variance(N + 1, t)
    return (
        interval_variance(lo + 1, t)
        + F(hi - lo - 1)
        + interval_variance(N - hi + 1, t)
    )


def bridge_sums(N, lo, hi, t):
    # An independent SE11 calculation on each actual remaining graph.
    # The initially vacuum color stays vacuum on a tree.
    L1 = F(0)
    L2 = F(0)
    row = []
    for u in range(lo, hi):
        v = u + 1
        left_start = 0 if u == lo else u
        F_U_u = endpoint_potential(left_start, u, u, t)
        F_W_b = endpoint_potential(v, N, hi, t)
        G_W_v_b = t ** (hi - v)
        first = (2 / t) * F_U_u * F_W_b / G_W_v_b
        second = 2 * t * F_U_u * endpoint_potential(v, N, v, t)
        L1 += first
        L2 += second
        row.append((u, first, second))
    return L1, L2, row


def raw_fourth_and_defect(N, t):
    # Every ordered tuple and repeated physical label is included.
    # Direct independent-bond formula for the four-spin expectation,
    # and a separate sorted connected-four-spin formula.
    count_m4 = Counter()
    count_defect = Counter()
    for tup in product(range(N + 1), repeat=4):
        a, b, c, d = sorted(tup)
        count_m4[b - a + d - c] += 1
        count_defect[b - a + 2 * (c - b) + d - c] += 1
    m4 = sum((count * t ** power for power, count in count_m4.items()), F(0))
    deficit = 2 * sum(
        (count * t ** power for power, count in count_defect.items()), F(0)
    )
    return m4, deficit


def path_check(N, t):
    n = N + 1
    V = interval_variance(n, t)
    V_pair = sum((t ** abs(a - b) for a in range(n) for b in range(n)), F(0))
    assert V_pair == V
    m4, connected = raw_fourth_and_defect(N, t)
    assert 3 * V * V - m4 == connected
    delta = connected / (2 * V * V)
    chi = (1 + t) / (1 - t)
    assert F(n) <= V <= chi * n

    prior = defaultdict(F)
    tilted_raw = defaultdict(F)
    pair_count = Counter()
    mean_A = F(0)
    l = F(0)
    mean_R = F(0)
    rare_pair_P = F(0)
    rare_pair_raw_Q = F(0)
    pairs_checked = 0
    bridges_checked = 0
    max_A = F(0)
    for a in range(n):
        for b in range(n):
            lo, hi = sorted((a, b))
            d = hi - lo
            probability = t ** d / V
            R_ab = signed_response(N, lo, hi, t)
            V_H = terminal_variance(N, lo, hi, t)
            A = (R_ab - V_H) / V
            bridge_1, bridge_2, bridge_rows = bridge_sums(N, lo, hi, t)
            assert bridge_1 == R_ab - V_H
            assert bridge_2 == V - V_H
            assert A >= 0 and 0 < V_H <= V
            if d == 0:
                assert A == 0 and R_ab == V
            else:
                assert A >= 2 / (V * t ** d) - 1
            mask = ((1 << d) - 1) << lo
            assert mask.bit_count() == d
            prior[mask] += probability
            tilted_raw[mask] += probability * A
            pair_count[mask] += 1
            mean_A += probability * A
            l += probability * (1 - V_H / V)
            mean_R += probability * R_ab
            max_A = max(max_A, A)
            pairs_checked += 1
            bridges_checked += len(bridge_rows)
            if lo <= N // 4 and hi >= (3 * N + 3) // 4:
                rare_pair_P += probability
                rare_pair_raw_Q += probability * A

    assert sum(prior.values(), F(0)) == 1
    assert mean_R == m4 / V
    assert 0 <= l <= delta
    assert mean_A == 2 - 2 * delta + l
    assert 0 < mean_A <= 2
    assert sum(tilted_raw.values(), F(0)) == mean_A
    selected = {mask: tilted_raw[mask] / mean_A for mask in prior}
    assert sum(selected.values(), F(0)) == 1
    assert all(q >= 0 and prior[mask] > 0 for mask, q in selected.items())

    rare_pair_Q = rare_pair_raw_Q / mean_A
    rare_H_P = sum((p for mask, p in prior.items() if 2 * mask.bit_count() >= N), F(0))
    rare_H_Q = sum((selected[mask] for mask in prior if 2 * mask.bit_count() >= N), F(0))
    assert rare_H_Q >= rare_pair_Q
    assert rare_H_P >= rare_pair_P
    # Exact uniform-source versions of BI7/BI10/BI15.
    c0_uniform = 1 / (4 * chi * chi)
    c_uniform = c0_uniform / 4
    assert rare_pair_P <= n * t ** (N // 2)
    assert rare_pair_raw_Q >= c0_uniform - rare_pair_P
    assert rare_pair_Q >= (c0_uniform - rare_pair_P) / 2
    assert rare_H_P <= n * t ** (N // 2 - 2)
    if rare_pair_P <= c0_uniform / 2:
        assert rare_pair_Q >= c_uniform
        assert rare_H_Q >= c_uniform

    kl = sum(
        float(q) * log(float(q / prior[mask]))
        for mask, q in selected.items() if q
    )
    chi2 = sum((q * q / prior[mask] for mask, q in selected.items()), F(0)) - 1
    third = sum((q ** 3 / prior[mask] ** 2 for mask, q in selected.items()), F(0))
    assert chi2 >= rare_H_Q ** 2 / rare_H_P - 1
    assert third >= rare_H_Q ** 3 / rare_H_P ** 2
    event_kl_lower = float(rare_H_Q) * log(1 / float(rare_H_P)) - log(2)
    assert kl + 1e-12 >= event_kl_lower
    c_BI = exp(-2) / (16 * float(chi * chi))
    displayed_BI17 = c_BI * ((N / 2 - 2) * log(1 / float(t)) - log(exp(1) * n)) - log(2)
    if float(rare_pair_P) <= exp(-2) / (8 * float(chi * chi)):
        assert kl + 1e-12 >= displayed_BI17

    pushforward = []
    for mask in sorted(prior):
        p, q = prior[mask], selected[mask]
        pushforward.append({
            "deleted_edge_mask_hex": hex(mask),
            "deleted_edge_count": mask.bit_count(),
            "ordered_pair_count": pair_count[mask],
            "P_exact": fs(p),
            "Q_exact": fs(q),
            "dQ_dP_exact": fs(q / p),
        })
    return {
        "N": N, "vertices": n, "t_exact": fs(t), "weight": "w_i = 1",
        "ordered_pairs_checked": pairs_checked,
        "ordered_four_tuples_checked": n ** 4,
        "bridge_identities_checked": bridges_checked,
        "terminal_graph_atoms": len(prior),
        "V_exact": fs(V), "m4_exact": fs(m4),
        "connected_fourth_defect_exact": fs(connected),
        "delta_exact": fs(delta), "delta_float": float(delta),
        "ordinary_loss_l_exact": fs(l), "ordinary_loss_l_float": float(l),
        "response_mass_m_exact": fs(mean_A), "response_mass_m_float": float(mean_A),
        "max_record_A_exact": fs(max_A),
        "rare_pair_P_exact": fs(rare_pair_P), "rare_pair_P_float": float(rare_pair_P),
        "rare_pair_Q_exact": fs(rare_pair_Q), "rare_pair_Q_float": float(rare_pair_Q),
        "rare_terminal_P_exact": fs(rare_H_P), "rare_terminal_P_float": float(rare_H_P),
        "rare_terminal_Q_exact": fs(rare_H_Q), "rare_terminal_Q_float": float(rare_H_Q),
        "uniform_source_c0_exact": fs(c0_uniform),
        "uniform_source_c_exact": fs(c_uniform),
        "KL_Q_terminal_to_P_terminal_float": kl,
        "binary_event_KL_lower_float": event_kl_lower,
        "displayed_BI17_lower_float": displayed_BI17,
        "chi_square_exact": fs(chi2), "chi_square_float": float(chi2),
        "third_likelihood_moment_exact": fs(third),
        "exact_probability_and_identity_check": "PASS",
        "terminal_pushforward": pushforward,
    }


def edge_key(a, b):
    return tuple(sorted((tuple(a), tuple(b))))


def components(vertices, edges):
    adj = {v: [] for v in vertices}
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)
    todo = set(vertices)
    out = []
    while todo:
        root = min(todo)
        todo.remove(root)
        found = {root}
        queue = deque([root])
        while queue:
            v = queue.popleft()
            for u in adj[v]:
                if u in todo:
                    todo.remove(u)
                    found.add(u)
                    queue.append(u)
        out.append(found)
    return out


def feasible(source, comps):
    return all(len(source & comp) % 2 == 0 for comp in comps)


def boundary(counts):
    result = set()
    for (a, b), count in counts.items():
        if count % 2:
            result.symmetric_difference_update((a, b))
    return result


def cubic_witness():
    vertices = set(product(range(-2, 14), range(-4, 5), range(-2, 3)))
    edges = set()
    for v in vertices:
        for axis in range(3):
            nxt = list(v)
            nxt[axis] += 1
            nxt = tuple(nxt)
            if nxt in vertices:
                edges.add(edge_key(v, nxt))
    a, x, b, y = (0, 0, 0), (1, 0, 0), (10, 0, 0), (11, 0, 0)
    tree_a = [(0, -j, 0) for j in range(4)]
    tree_b = [(10, j, 0) for j in range(4)]
    counts_1 = {edge_key(a, x): 1, edge_key(b, y): 1}
    for branch in (tree_a, tree_b):
        for u, v in zip(branch, branch[1:]):
            counts_1[edge_key(u, v)] = 2
    assert set(counts_1) <= edges
    counts_2 = {}
    assert boundary(counts_1) == {a, b, x, y}
    assert not boundary(counts_2)
    support_comps = components(vertices, {e for e, n in counts_1.items() if n})
    Ca = next(comp for comp in support_comps if a in comp)
    Cb = next(comp for comp in support_comps if b in comp)
    assert x in Ca and y in Cb and not (Ca & Cb)
    assert len(Ca) == 5 and len(Cb) == 5

    original_nominal = {a, b}
    actual_remaining = {a, b, x, y}
    current_edges = set(edges)
    queried = []
    rank = {a: 0, x: 1, b: 2}
    while True:
        prior_comps = components(vertices, current_edges)
        assert feasible(original_nominal, prior_comps)
        origin = min(original_nominal, key=lambda v: (rank.get(v, 3), v))
        eligible = [edge for edge in current_edges if origin in edge]
        edge = min(eligible, key=lambda e: (0 if origin == a and e == edge_key(a, x) else 1, e))
        bit_1 = counts_1.get(edge, 0) % 2
        assert counts_2.get(edge, 0) % 2 == 0
        current_edges.remove(edge)
        next_nominal = set(original_nominal)
        if bit_1:
            next_nominal.symmetric_difference_update(edge)
            actual_remaining.symmetric_difference_update(edge)
        after_comps = components(vertices, current_edges)
        assert feasible(actual_remaining, after_comps)
        killed = not feasible(next_nominal, after_comps)
        queried.append({
            "query_number": len(queried) + 1,
            "origin": list(origin), "edge": [list(v) for v in edge],
            "parity": [bit_1, 0], "original_feasible_after_answer": not killed,
            "actual_changed_feasible_after_answer": True,
            "remaining_component_sizes": sorted(map(len, after_comps)),
        })
        if killed:
            break
        original_nominal = next_nominal
        assert len(queried) <= 6

    assert len(queried) == 6
    assert {edge_key(*q["edge"]) for q in queried} == {edge for edge in edges if x in edge}
    after_comps = components(vertices, current_edges)
    finite_child = next(comp for comp in after_comps if x in comp)
    assert finite_child == {x}
    assert len(after_comps) == 2
    assert not Ca <= finite_child and not Cb <= finite_child
    assert bool(Ca & finite_child) and bool(Ca - finite_child)
    C = Ca | Cb
    touched = {edge for edge in edges if bool(set(edge) & C)}
    return {
        "fixture": "finite cubic box, counted decorations, no coupling substitution",
        "box_vertex_count": len(vertices), "box_edge_count": len(edges),
        "marks": {"a": a, "x": x, "b": b, "y": y},
        "source_sector": ["a xor b xor x xor y", "empty"],
        "nominal_source_sector": ["a xor b", "empty"],
        "complete_component_sizes": [len(Ca), len(Cb)],
        "positive_edges_count_one": sum(n == 1 for n in counts_1.values()),
        "positive_edges_count_two": sum(n == 2 for n in counts_1.values()),
        "total_integer_degree": sum(counts_1.values()),
        "W_int_symbolic": "J^14 / (2!)^6",
        "edges_touching_C": len(touched),
        "positive_cylinder_bound_symbolic": "W_int * exp(-2*J*M)",
        "coupling_scope": "any J>0; analytic application sets J=beta_c exactly",
        "first_killed_query": len(queried),
        "finite_child": [list(v) for v in sorted(finite_child)],
        "Ca_straddles_finite_cut": True,
        "Cb_is_outside_finite_child": True,
        "support_and_BFS_check": "PASS",
        "query": queried,
        "limitation": "one finite fixture; no probability simulation, no critical or averaged-clock test",
    }


def main():
    t = F(1, 5)
    results = [path_check(N, t) for N in (4, 8, 16, 24)]
    result = {
        "purpose": "single targeted author finite diagnostic, not an independent review or critical proof",
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "path_calibration": {
            "source": "uniform w_i=1; deliberately different from BI1's Gaussian-shaped source",
            "validity": "within the explicit e^-1/2 <= w_i <= 1 generalization",
            "coupling": "exact t=tanh J=1/5, no beta_c approximation",
            "query_order": "natural vertex order; right incident edge before left",
            "current_magnitudes": "integrated out exactly; tree vacuum parity is zero",
            "arithmetic": "Fraction for every probability, moment, bridge identity and pushforward; float only for logs",
        },
        "path": results,
        "cubic": cubic_witness(),
        "all_checks": "PASS",
    }
    output = Path(__file__).with_name("p25-terminal-graph-check.json")
    output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({
        "output": str(output),
        "all_checks": result["all_checks"],
        "path": [{
            k: r[k] for k in (
                "N", "delta_float", "response_mass_m_float",
                "rare_terminal_P_float", "rare_terminal_Q_float",
                "KL_Q_terminal_to_P_terminal_float", "chi_square_float"
            )
        } for r in results],
        "cubic_first_kill": result["cubic"]["first_killed_query"],
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

