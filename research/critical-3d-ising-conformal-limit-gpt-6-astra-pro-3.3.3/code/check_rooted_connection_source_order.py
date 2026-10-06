"""Exact support/parity checks of a rooted two-current source ordering.

For each edge, the two current counts are summed without a cutoff into five
classes: both zero, union present with parity 00, 10, 01, or 11. All weights
are integers when exp(J) is rational. This checker does not establish a
general source monotonicity statement.
"""

from fractions import Fraction
from itertools import combinations, product
from pathlib import Path
import json


def fixture(vertices, edges, exp_j):
    pairs = list(combinations(range(vertices), 2))
    pair_masks = [(1 << u) | (1 << p) for u, p in pairs]
    e_masks = [(1 << u) | (1 << v) for u, v in edges]
    single_weights = []
    double_weights = []
    for q in map(Fraction, exp_j):
        n, d = q.numerator, q.denominator
        zero, even, odd = 2 * n * d, (n - d) ** 2, n * n - d * d
        assert min(zero, even, odd) > 0
        single_weights.append((zero, even, odd))
        double_weights.append((zero * zero, even * (2 * zero + even), odd * (zero + even), odd * (zero + even), odd * odd))

    partitions = [0] * (1 << vertices)
    for states in product(range(3), repeat=len(edges)):
        source, weight = 0, 1
        for state, edge_mask, weights in zip(states, e_masks, single_weights):
            weight *= weights[state]
            if state == 2:
                source ^= edge_mask
        partitions[source] += weight

    clusters = []
    for support in range(1 << len(edges)):
        components = [1 << i for i in range(vertices)]
        for bit, (u, v) in enumerate(edges):
            if support & (1 << bit):
                joined = components[u] | components[v]
                for x in range(vertices):
                    if joined & (1 << x):
                        components[x] = joined
        clusters.append(components)

    targets = {}
    for a in pair_masks:
        for b in [0] + pair_masks:
            if a & b:
                continue
            remaining = [w for w in range(vertices) if not ((a | b) >> w) & 1]
            if remaining:
                targets[a, b] = (a.bit_length() - 1, remaining)
    totals = {key: 0 for key in targets}
    hits = {(a, b, w): 0 for (a, b), (_, rem) in targets.items() for w in rem}
    # Additional exactly normalized B-hit checks use u=0, P={1,2,3}, w=4.
    # Total, root avoids w, K times nonroot hit, nonroot hit,
    # and (K - 1) times root avoids w, all as unnormalized masses.
    all_source_observables = [0, 0, 0, 0, 0]
    paired_error_masses = {1 | (1 << p): 0 for p in (1, 2, 3)}

    def visit(index, a, b, support, weight):
        if index == len(edges):
            if vertices == 5:
                components = clusters[support]
                if a == 0 and b == 15:
                    all_source_observables[0] += weight
                    if not (components[0] & 16):
                        k = (components[0] & 14).bit_count()
                        assert k >= 1 and k % 2 == 1
                        all_source_observables[1] += weight
                        all_source_observables[4] += weight * (k - 1)
                        if components[4] & 14:
                            assert k == 1
                            all_source_observables[2] += weight * k
                            all_source_observables[3] += weight
                if a in paired_error_masses and b == (14 ^ (a ^ 1)):
                    if not (components[0] & 16) and (components[4] & b):
                        paired_error_masses[a] += weight
            target = targets.get((a, b))
            if target is not None:
                root, remaining = target
                totals[a, b] += weight
                component = clusters[support][root]
                for w in remaining:
                    if component & (1 << w):
                        hits[a, b, w] += weight
            return
        edge_mask = e_masks[index]
        support_on = support | (1 << index)
        weights = double_weights[index]
        visit(index + 1, a, b, support, weight * weights[0])
        visit(index + 1, a, b, support_on, weight * weights[1])
        visit(index + 1, a ^ edge_mask, b, support_on, weight * weights[2])
        visit(index + 1, a, b ^ edge_mask, support_on, weight * weights[3])
        visit(index + 1, a ^ edge_mask, b ^ edge_mask, support_on, weight * weights[4])

    visit(0, 0, 0, 0, 1)
    for (a, b), total in totals.items():
        assert total == partitions[a] * partitions[b]
    records = []
    for (a, b, w), numerator in hits.items():
        if not b:
            u, p = [x for x in range(vertices) if a & (1 << x)]
            assert Fraction(numerator, totals[a, 0]) == Fraction(partitions[(1 << u) | (1 << w)] * partitions[(1 << p) | (1 << w)], partitions[a] * partitions[0])
            continue
        probability = Fraction(numerator, totals[a, b])
        vacuum_probability = Fraction(hits[a, 0, w], totals[a, 0])
        records.append({"pair": [x for x in range(vertices) if a & (1 << x)], "even_sources": [x for x in range(vertices) if b & (1 << x)], "target": w, "source_probability": probability, "vacuum_probability": vacuum_probability, "difference": probability - vacuum_probability})
    output = {"vertices": vertices, "edges": edges, "exp_j": exp_j, "compressed_double_configurations": 5 ** len(edges), "comparisons": len(records), "failures": [r for r in records if r["difference"] < 0], "minimum_difference": min(r["difference"] for r in records), "minimum_witness": min(records, key=lambda r: r["difference"])}
    if vertices == 5:
        assert all_source_observables[0] == partitions[0] * partitions[15]
        assert sum(paired_error_masses.values()) == all_source_observables[2]
        g = [Fraction(value, partitions[0]) for value in partitions]
        left = g[15] - g[17] * g[30]
        right = sum((g[1 | (1 << p)] - g[17] * g[16 | (1 << p)]) * g[14 ^ (1 << p)] for p in (1, 2, 3))
        weighted_error = Fraction(all_source_observables[2], partitions[0] ** 2)
        nonroot_hit_error = Fraction(all_source_observables[3], partitions[0] ** 2)
        retained_positive_residual = Fraction(all_source_observables[4] - all_source_observables[2] + all_source_observables[3], partitions[0] ** 2)
        compensated_lower_bound = retained_positive_residual - nonroot_hit_error
        assert left == Fraction(all_source_observables[1], partitions[0] ** 2)
        assert retained_positive_residual >= 0
        assert right - left >= compensated_lower_bound
        assert left <= right + nonroot_hit_error
        output["B_hit_switching"] = {"root": 0, "ports": [1, 2, 3], "observation": 4, "paired_error_masses": paired_error_masses, "all_source_K_times_nonroot_hit_mass": all_source_observables[2], "all_source_nonroot_hit_mass": all_source_observables[3], "all_source_K_minus_1_times_root_avoids_mass": all_source_observables[4], "normalizer_Z0_squared": partitions[0] ** 2, "exact_mass_identity": True, "pinned_covariance_left": left, "pinned_pair_sum_right": right, "K_weighted_error": weighted_error, "nonroot_hit_error": nonroot_hit_error, "retained_positive_residual": retained_positive_residual, "compensated_transport_lower_bound": compensated_lower_bound, "compensated_transport_check": True}
    return output


def three_color_count(vertices, edges, source_masks, root, target, freeze_first=None):
    counts = [0, 0, 0]
    for colors in product(range(3), repeat=len(edges)):
        if freeze_first is not None and {i for i, color in enumerate(colors) if color == 0} != freeze_first:
            continue
        sources = [0, 0, 0]
        for (x, y), color in zip(edges, colors):
            sources[color] ^= (1 << x) | (1 << y)
        if sources != source_masks:
            continue

        def connects(omitted_color):
            cluster = {root}
            for _ in range(vertices - 1):
                for (x, y), color in zip(edges, colors):
                    if color != omitted_color and (x in cluster or y in cluster):
                        cluster.update((x, y))
            return target in cluster

        counts[0] += 1
        counts[1] += connects(2)
        counts[2] += connects(1)
    return counts


def conditional_counterweight():
    # b=0,c=1,u=2,p=3,w=4. The first edge is u-p.
    edges = [(2, 3)] + [(x, y) for x in (0, 1) for y in (2, 3, 4)]
    restricted = three_color_count(5, edges, [12, 3, 0], 2, 4, {0})
    total = three_color_count(5, edges, [12, 3, 0], 2, 4)
    assert restricted == [4, 1, 2]
    assert total == [13, 10, 6]
    return {"edges": edges, "sources": [[2, 3], [0, 1], []], "target": 4, "all_total_occupations": 1, "frozen_first_current_edges": [0], "restricted_counts_total_source_vacuum": restricted, "restricted_probability_difference": Fraction(-1, 4), "unrestricted_counts_total_source_vacuum": total, "unrestricted_probability_difference": Fraction(4, 13), "scope": "the conditional ordering fails; this is not a counterexample to the unconditioned source ordering"}


def five_vertex_simple_total_fibers():
    all_edges = list(combinations(range(5), 2))
    records = []
    for support in range(1 << len(all_edges)):
        edges = [edge for i, edge in enumerate(all_edges) if support & (1 << i)]
        boundary = 0
        for x, y in edges:
            boundary ^= (1 << x) | (1 << y)
        if boundary != 15:
            continue
        counts = three_color_count(5, edges, [3, 12, 0], 0, 4)
        records.append({"edges": edges, "counts_total_source_vacuum": counts, "difference": counts[1] - counts[2]})
    assert len(records) == 64
    assert sum(r["counts_total_source_vacuum"][0] for r in records) == 352
    return {"total_simple_graphs": len(records), "admissible_graphs": sum(r["counts_total_source_vacuum"][0] > 0 for r in records), "admissible_colorings": 352, "negative_fibers": [r for r in records if r["difference"] < 0], "scope": "all five-vertex simple total graphs, no parallel copies or higher source sets"}


def explicit_record_checks():
    z0 = 5**5 + 3**5
    z_pair = 3 * 5**4 + 5 * 3**4
    vacuum_record = Fraction(15 * 9 * 25 * 16**2, z_pair * z0)
    sourced_record = Fraction(15 * 9 * 15 * 16**2, z_pair**2)
    assert vacuum_record == Fraction(900, 7999)
    assert sourced_record == Fraction(36, 361)
    assert sourced_record / vacuum_record == Fraction(421, 475)
    full_cycle_vacuum = Fraction(1 + 3**4, 5**4 + 3**4)
    full_cycle_sourced = Fraction(2 * 3**2, 2 * 3**2 * 5**2)
    assert full_cycle_sourced < full_cycle_vacuum
    return {"cycle5": {"edges": [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)], "all_exp_j": 2, "pair": [0, 1], "added_sources": [3, 4], "root_cluster": [0, 1, 2], "vacuum_probability": vacuum_record, "source_probability": sourced_record, "ratio": sourced_record / vacuum_record}, "cycle4_full_support": {"all_exp_j": 2, "vacuum_probability": full_cycle_vacuum, "opposite_pair_source_probability": full_cycle_sourced}}


def main():
    fixtures = [
        ("cycle5", [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)]),
        ("cycle5_chord", [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (0, 2)]),
        ("bipartite_2_3", [(u, v) for u in (0, 1) for v in (2, 3, 4)]),
        ("house", [(0, 1), (1, 2), (2, 3), (3, 0), (2, 4), (3, 4)]),
        ("wheel", [(0, 1), (1, 2), (2, 3), (3, 0), (4, 0), (4, 1), (4, 2), (4, 3)]),
    ]
    output = []
    for name, edges in fixtures:
        item = fixture(5, edges, ["2"] * len(edges))
        item["name"] = name
        output.append(item)
        print(json.dumps({"name": name, "comparisons": item["comparisons"], "failures": len(item["failures"]), "minimum_difference": str(item["minimum_difference"])}), flush=True)
    report = {"date": "2026-10-06", "status": "unconditioned ordering unresolved; exact conditional counterweight", "double_current_fixtures": output, "conditional_counterweight": conditional_counterweight(), "simple_total_fibers": five_vertex_simple_total_fibers(), "record_checks": explicit_record_checks()}
    destination = Path(__file__).resolve().parents[1] / "output" / "rooted-connection-source-order-checks.json"
    destination.write_text(json.dumps(report, indent=2, default=str) + "\n")


if __name__ == "__main__":
    main()
