"""Exact finite audit of annealed response, cluster couplings, and insertions.

Uses the previously audited six-vertex graph, rational exp(J), and the complete
three-state current support/parity enumeration. Integer current counts are
summed analytically, never truncated. This checks finite identities, not any
critical or infinite-volume assertion.
"""

from collections import defaultdict
from fractions import Fraction as Q
from pathlib import Path
import argparse
import json

from check_current_path_transport import (
    COSH,
    EDGES,
    PARTITION,
    SINH,
    STATES,
    VERTICES,
    check_path,
    cluster,
    cluster_law,
    mul,
    probability,
    sources,
    spin_correlation,
)


EMPTY = frozenset()
A = frozenset((0, 2))
MOVED = frozenset((5, 2))
B = frozenset((3, 4))
ANCHOR = 3
PARTNER = 2


def frac(value):
    return {"exact": str(value), "decimal": float(value)}


def tv(first, second):
    return sum(abs(first.get(k, Q(0)) - second.get(k, Q(0))) for k in first.keys() | second.keys()) / 2


def restriction_law(source, selected):
    out = defaultdict(Q)
    for status, weight in STATES[source]:
        out[tuple(status[e] for e in selected)] += weight / PARTITION[source]
    return dict(out)


def erased_restriction_law(erased_law, selected):
    out = defaultdict(Q)
    for status, mass in erased_law.items():
        out[tuple(status[e] for e in selected)] += mass
    return dict(out)


def h(source, component):
    if not component.isdisjoint(source):
        return Q(0)
    return spin_correlation(source, set(VERTICES) - component) / spin_correlation(source)


def check_windows(reference):
    p = probability(A, B, lambda n, m: ANCHOR in cluster(n, m, PARTNER))
    p_moved = probability(MOVED, B, lambda n, m: ANCHOR in cluster(n, m, PARTNER))
    results = []
    for window in (frozenset((0, 5)), frozenset((0, 1, 5)), frozenset((0, 1, 2, 5))):
        exterior = tuple(i for i, (u, v) in enumerate(EDGES) if not {u, v} <= window)
        # The likelihood ratio of two exterior current laws is constant on each
        # parity class, since the internal partition function sees only parity.
        # Thus this support/parity TV is the exact full integer-current TV.
        epsilon = tv(restriction_law(A, exterior), restriction_law(MOVED, exterior))
        hit = sum(mass for component, mass in reference.items() if not component.isdisjoint(window))
        identities = []
        for source in (A, MOVED):
            truncated = sum(mass * h(source, component) for component, mass in reference.items() if component.isdisjoint(window))
            avoidance = probability(source, B, lambda n, m: cluster(n, m, ANCHOR).isdisjoint(window))
            assert truncated == avoidance
            identities.append(frac(truncated))
        assert abs(p - p_moved) <= epsilon + hit
        if window == frozenset((0, 1, 5)):
            # An explicit regression against omitting the reference-hit term.
            assert PARTNER not in window
            assert abs(p - p_moved) > epsilon
        boundary = {u for u in window if any(u in edge and not set(edge) <= window for edge in EDGES)}
        bound = sum(spin_correlation((z, 3)) * spin_correlation((z, 4)) / spin_correlation((3, 4)) for z in boundary)
        assert hit <= bound
        results.append({
            "window": sorted(window),
            "partner_outside_window": PARTNER not in window,
            "exact_truncated_identities": identities,
            "source_response": frac(abs(p - p_moved)),
            "exterior_total_variation": frac(epsilon),
            "exterior_tv_alone_fails": abs(p - p_moved) > epsilon,
            "reference_hit_probability": frac(hit),
            "boundary_union_bound": frac(bound),
        })
    assert any(row["partner_outside_window"] for row in results)
    return results


def check_kernel(reference):
    delta = {}
    incident = {}
    for component in reference:
        incident[component] = tuple(i for i, edge in enumerate(EDGES) if not set(edge).isdisjoint(component))
        delta[component] = sum(weight for status, weight in STATES[EMPTY] if all(status[i] == 0 for i in incident[component])) / PARTITION[EMPTY]
        assert delta[component] > 0

    def kernel(status):
        return sum(mass / delta[component] for component, mass in reference.items() if all(status[i] == 0 for i in incident[component]))

    density_law = {status: weight * kernel(status) / PARTITION[EMPTY] for status, weight in STATES[EMPTY]}
    assert sum(density_law.values()) == 1
    erased_law = defaultdict(Q)
    z_pair = PARTITION[EMPTY] * PARTITION[B]
    for n, wn in STATES[EMPTY]:
        for m, wm in STATES[B]:
            component = cluster(n, m, ANCHOR)
            erased = tuple(0 if i in incident[component] else code for i, code in enumerate(n))
            erased_law[erased] += wn * wm / z_pair
    assert all(erased_law.get(status, Q(0)) == mass for status, mass in density_law.items())
    assert set(erased_law) <= set(density_law)

    for source in (A, MOVED):
        mass = sum(weight * kernel(status) for status, weight in STATES[source]) / PARTITION[source]
        p = probability(source, B, lambda n, m: ANCHOR in cluster(n, m, PARTNER))
        assert mass == 1 - p

    projections = []
    for selected in ((0,), (1,), (5, 6), (0, 1, 5, 6)):
        vertex_support = {v for e in selected for v in EDGES[e]}
        hit = sum(mass for component, mass in reference.items() if not component.isdisjoint(vertex_support))
        distance = tv(erased_restriction_law(erased_law, selected), restriction_law(EMPTY, selected))
        assert distance <= hit
        projections.append({"selected_edges": [EDGES[e] for e in selected], "projected_total_variation": frac(distance), "reference_hit_probability": frac(hit)})
    vacuum = {status: weight / PARTITION[EMPTY] for status, weight in STATES[EMPTY]}
    return {
        "exact_erasure_density_checked": True,
        "source_kernel_expectations_checked": True,
        "reference_cluster_sets": len(reference),
        "maximum_density": frac(max(kernel(status) for status, _ in STATES[EMPTY])),
        "global_total_variation": frac(tv(density_law, vacuum)),
        "local_projections": projections,
    }


def check_source_current_coupling(reference):
    selections = ((0,), (1,), (5, 6), (0, 1, 5, 6))
    disagreement = {selected: Q(0) for selected in selections}
    first_marginal = defaultdict(Q)
    second_marginal = defaultdict(Q)
    state_weights = {source: dict(STATES[source]) for source in (EMPTY, B)}
    normalization = PARTITION[EMPTY] * PARTITION[B]
    pairs_checked = 0
    for n, wn in STATES[EMPTY]:
        for m, wm in STATES[B]:
            component = cluster(n, m, ANCHOR)
            outside = tuple(set(edge).isdisjoint(component) for edge in EDGES)
            n_prime = tuple(m[e] if outside[e] else n[e] for e in range(len(EDGES)))
            m_prime = tuple(n[e] if outside[e] else m[e] for e in range(len(EDGES)))
            assert sources(n_prime) == EMPTY
            assert sources(m_prime) == B
            assert cluster(n_prime, m_prime, ANCHOR) == component
            assert state_weights[EMPTY][n_prime] * state_weights[B][m_prime] == wn * wm
            assert tuple(m_prime[e] if outside[e] else n_prime[e] for e in range(len(EDGES))) == n
            assert tuple(n_prime[e] if outside[e] else m_prime[e] for e in range(len(EDGES))) == m
            mass = wn * wm / normalization
            first_marginal[n_prime] += mass
            second_marginal[m_prime] += mass
            for selected in selections:
                if any(n[e] != m_prime[e] for e in selected):
                    disagreement[selected] += mass
            pairs_checked += 1
    assert dict(first_marginal) == {status: weight / PARTITION[EMPTY] for status, weight in STATES[EMPTY]}
    assert dict(second_marginal) == {status: weight / PARTITION[B] for status, weight in STATES[B]}
    projections = []
    for selected in selections:
        vertex_support = {v for e in selected for v in EDGES[e]}
        hit = sum(mass for component, mass in reference.items() if not component.isdisjoint(vertex_support))
        distance = tv(restriction_law(B, selected), restriction_law(EMPTY, selected))
        # Conditional on the support/parity status, the distribution of each
        # integer count is independent of the source set. Thus this projected
        # TV is the exact full count-law TV, not only a parity lower bound.
        assert distance <= disagreement[selected] <= hit
        projections.append({
            "selected_edges": [EDGES[e] for e in selected],
            "source_vacuum_total_variation": frac(distance),
            "coupling_status_disagreement": frac(disagreement[selected]),
            "reference_hit_probability": frac(hit),
        })
    return {
        "joint_support_parity_pairs_checked": pairs_checked,
        "exchange_is_source_preserving_weight_preserving_involution": True,
        "exact_marginals_checked": True,
        "local_projections": projections,
    }


def check_even_parity_insertions(reference):
    tanh = tuple(sinh / cosh for sinh, cosh in zip(SINH, COSH))
    results = []
    for selected in ((0,), (0, 1), (5, 6), (0, 5, 6)):
        boundary = set()
        for e in selected:
            boundary.symmetric_difference_update(EDGES[e])
        boundary = frozenset(boundary)
        assert boundary.isdisjoint(B)

        def insertion(status):
            return mul(tanh[e] ** (1 - 2 * int(status[e] == 2)) for e in selected)

        expectations = {}
        for source in (EMPTY, B):
            expectation = sum(weight * insertion(status) for status, weight in STATES[source]) / PARTITION[source]
            ratio = PARTITION[source ^ boundary] / PARTITION[source]
            assert expectation == ratio
            assert ratio == spin_correlation(source ^ boundary) / spin_correlation(source)
            expectations[source] = expectation
        oscillation = mul(1 / tanh[e] for e in selected) - mul(tanh[e] for e in selected)
        response = abs(expectations[B] - expectations[EMPTY])
        vertex_support = {v for e in selected for v in EDGES[e]}
        hit = sum(mass for component, mass in reference.items() if not component.isdisjoint(vertex_support))
        distance = tv(restriction_law(B, selected), restriction_law(EMPTY, selected))
        assert response <= oscillation * distance <= oscillation * hit
        results.append({
            "selected_edges": [EDGES[e] for e in selected],
            "inserted_even_source_set": sorted(boundary),
            "vacuum_expectation": frac(expectations[EMPTY]),
            "remote_source_expectation": frac(expectations[B]),
            "absolute_normalized_spin_response": frac(response),
            "oscillation_times_local_tv": frac(oscillation * distance),
            "oscillation_times_reference_hit": frac(oscillation * hit),
        })
    return {"exact_parity_toggle_and_spin_identity_checked": True, "insertions": results}


def check_path_counterexamples():
    # exp(J)=3, hence cosh(J)=5/3, tanh(J)=4/5. A source current
    # joining the ends of a tree path uses every edge with odd count.
    length = 8
    cosh = Q(5, 3)
    delta = cosh ** (-length)
    density = 1 / delta
    second_moment = delta * density * density
    assert delta * density == 1
    assert second_moment == density
    # Separate finite plus-boundary example: exp(J)=3/2, tanh(J)=5/13.
    radius = 4
    a = Q(5, 13)
    g_zs, g_zt, g_st = a**radius, a**radius, a ** (2 * radius)
    rooted_ratio = g_zs * g_zt / g_st
    wired_magnetization = 2 * a**radius / (1 + a ** (2 * radius))
    assert rooted_ratio == 1 > wired_magnetization > wired_magnetization**2
    return {
        "path_length": length,
        "zero_current_probability": frac(delta),
        "maximum_and_second_moment_density": frac(density),
        "global_total_variation": frac(1 - delta),
        "magnetization_counterexample_radius": radius,
        "rooted_ratio": frac(rooted_ratio),
        "plus_boundary_magnetization": frac(wired_magnetization),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="Write the complete JSON audit to this path.")
    args = parser.parse_args()
    reference = cluster_law(EMPTY, B, ANCHOR)
    output = {
        "all_checks_exact": True,
        "integer_current_counts_truncated": False,
        "graph_vertices": len(VERTICES),
        "graph_edges": len(EDGES),
        "window_checks": check_windows(reference),
        "one_edge_factorial_response": check_path((0, 5)),
        "erasure_kernel": check_kernel(reference),
        "source_current_coupling": check_source_current_coupling(reference),
        "even_parity_insertions": check_even_parity_insertions(reference),
        "finite_path_counterchecks": check_path_counterexamples(),
    }
    serialized = json.dumps(output, indent=2) + "\n"
    if args.output:
        args.output.write_text(serialized)
        print(f"Exact audit passed; wrote {args.output}")
    else:
        print(serialized, end="")


if __name__ == "__main__":
    main()
