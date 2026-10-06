"""Exact normalization checks for the pair-in-target transport proof.

One fixed five-cycle is used. Native current counts are summed exactly into
zero/positive-even/odd single-current states and five double-current states.
Independent direct spin sums check all port subsets and selected repeated
lists at zero and nonuniform nonnegative fields, including the ghost parity.
There is no current cutoff, floating arithmetic, or graph search.
"""

from collections import defaultdict
from fractions import Fraction
from itertools import product
from pathlib import Path
import json


VERTICES = 5
EDGES = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)]
EXP_J = ["2", "3/2", "5/4", "7/5", "4/3"]


def mask_of(labels):
    mask = 0
    for vertex in labels:
        mask ^= 1 << vertex
    return mask


def labels_of(mask, vertices=VERTICES):
    return [vertex for vertex in range(vertices) if mask & (1 << vertex)]


def single_edge_weights(q):
    q = Fraction(q)
    n, d = q.numerator, q.denominator
    assert n >= d > 0
    # These are (1, cosh(J)-1, sinh(J)) times the common factor 2nd.
    return 2 * n * d, (n - d) ** 2, n * n - d * d


def current_partitions(vertices, edges, exp_j):
    partitions = [0] * (1 << vertices)
    for states in product(range(3), repeat=len(edges)):
        sources, weight = 0, 1
        for state, (x, y), q in zip(states, edges, exp_j):
            weight *= single_edge_weights(q)[state]
            if state == 2:
                sources ^= (1 << x) | (1 << y)
        partitions[sources] += weight
    return partitions


def components(vertices, edges, support):
    out = [1 << x for x in range(vertices)]
    for edge_index, (x, y) in enumerate(edges):
        if support & (1 << edge_index):
            joined = out[x] | out[y]
            for vertex in range(vertices):
                if joined & (1 << vertex):
                    out[vertex] = joined
    return out


def spin_table(vertices, edges, exp_j, exp_h):
    edge_numbers = [Fraction(q) for q in exp_j]
    field_numbers = [Fraction(q) for q in exp_h]
    assert all(q >= 1 for q in edge_numbers + field_numbers)
    moments = [0] * (1 << vertices)
    for minus_spins in range(1 << vertices):
        weight = 1
        for (x, y), q in zip(edges, edge_numbers):
            different = ((minus_spins >> x) ^ (minus_spins >> y)) & 1
            weight *= q.denominator ** 2 if different else q.numerator ** 2
        for x, q in enumerate(field_numbers):
            weight *= q.denominator ** 2 if (minus_spins >> x) & 1 else q.numerator ** 2
        for mask in range(1 << vertices):
            moments[mask] += weight * (-1 if (mask & minus_spins).bit_count() % 2 else 1)
    assert moments[0] > 0
    return [Fraction(value, moments[0]) for value in moments]


def deficit(moments, root, ports):
    return sum(
        moments[mask_of([root, port])]
        * moments[mask_of(ports[:i] + ports[i + 1:])]
        for i, port in enumerate(ports)
    ) - moments[mask_of([root] + ports)]


def native_current_check():
    u, w, ports = 0, 4, [1, 2, 3]
    port_mask = mask_of(ports)
    au, aw, pair = mask_of([u] + ports), mask_of([w] + ports), mask_of([u, w])
    sectors = {"root_u": (0, au), "base_w": (aw, 0), "augmented_w": (aw, pair)}
    retained = {sector: [] for sector in sectors.values()}
    all_masses = defaultdict(int)
    cluster_table = [components(VERTICES, EDGES, support) for support in range(1 << len(EDGES))]
    double_weights = []
    for q in EXP_J:
        zero, even, odd = single_edge_weights(q)
        double_weights.append((
            zero * zero, even * (2 * zero + even),
            odd * (zero + even), odd * (zero + even), odd * odd,
        ))
    for states in product(range(5), repeat=len(EDGES)):
        first, second, support, weight = 0, 0, 0, 1
        for index, (state, (x, y), weights) in enumerate(zip(states, EDGES, double_weights)):
            edge_mask = (1 << x) | (1 << y)
            weight *= weights[state]
            if state:
                support |= 1 << index
            if state in (2, 4):
                first ^= edge_mask
            if state in (3, 4):
                second ^= edge_mask
        all_masses[first, second] += weight
        if (first, second) in retained:
            retained[first, second].append((weight, cluster_table[support]))

    z = current_partitions(VERTICES, EDGES, EXP_J)
    for first in range(1 << VERTICES):
        for second in range(1 << VERTICES):
            assert all_masses[first, second] == z[first] * z[second]
    g = [Fraction(value, z[0]) for value in z]
    assert g == spin_table(VERTICES, EDGES, EXP_J, ["1"] * VERTICES)

    def expectation(name, observable):
        sector = sectors[name]
        numerator = sum(weight * observable(cluster) for weight, cluster in retained[sector])
        return Fraction(numerator, z[sector[0]] * z[sector[1]])

    def root_count(cluster, root):
        return (cluster[root] & port_mask).bit_count()

    for weight, cluster in retained[sectors["root_u"]]:
        assert root_count(cluster, u) in (1, 3)
    for weight, cluster in retained[sectors["base_w"]]:
        assert root_count(cluster, w) in (1, 3)
    for weight, cluster in retained[sectors["augmented_w"]]:
        assert cluster[u] & (1 << w)
        assert root_count(cluster, u) == root_count(cluster, w)

    omega_u = expectation("root_u", lambda c: root_count(c, u))
    omega_w = expectation("base_w", lambda c: root_count(c, w))
    omega_aug = expectation("augmented_w", lambda c: root_count(c, w))
    nonroot_mean = expectation("base_w", lambda c: root_count(c, u) if not c[u] & (1 << w) else 0)
    root_avoid_mean = expectation("root_u", lambda c: (root_count(c, u) - 1) if not c[u] & (1 << w) else 0)
    root_connect_mean = expectation("root_u", lambda c: (root_count(c, u) - 1) if c[u] & (1 << w) else 0)
    q_u = expectation("root_u", lambda c: int(bool(c[u] & (1 << w))))

    deleted_pair_correlations = {}
    component_records = []
    hit_records = []
    for port in ports:
        base_hit = expectation("base_w", lambda c: int(bool(c[port] & pair)))
        augmented_hit = expectation("augmented_w", lambda c: int(bool(c[port] & pair)))
        assert augmented_hit >= base_hit
        hit_records.append({"port": port, "base_hit": base_hit, "augmented_hit": augmented_hit, "gamma": augmented_hit - base_hit})
        records = {}
        for name in ("base_w", "augmented_w"):
            masses = defaultdict(int)
            sector = sectors[name]
            for weight, cluster in retained[sector]:
                if not cluster[port] & pair:
                    masses[cluster[port]] += weight
            records[name] = {
                s: Fraction(mass, z[sector[0]] * z[sector[1]])
                for s, mass in masses.items()
            }
        component_gamma = Fraction(0)
        for s in sorted(set(records["base_w"]) | set(records["augmented_w"])):
            if s not in deleted_pair_correlations:
                kept = [i for i, edge in enumerate(EDGES) if not mask_of(edge) & s]
                outside_z = current_partitions(
                    VERTICES, [EDGES[i] for i in kept], [EXP_J[i] for i in kept]
                )
                deleted_pair_correlations[s] = Fraction(outside_z[pair], outside_z[0])
            deleted_g = deleted_pair_correlations[s]
            base_probability = records["base_w"].get(s, Fraction(0))
            augmented_probability = records["augmented_w"].get(s, Fraction(0))
            ratio = deleted_g / g[pair]
            assert 0 <= ratio <= 1
            assert augmented_probability == base_probability * ratio
            assert aw & s  # The fixed first current has nonempty inside sources.
            component_gamma += base_probability * (1 - ratio)
            component_records.append({
                "port": port, "component": labels_of(s),
                "fixed_first_sources_inside": labels_of(aw & s),
                "base_probability": base_probability,
                "augmented_probability": augmented_probability,
                "deleted_pair_correlation": deleted_g, "record_ratio": ratio,
            })
        assert component_gamma == augmented_hit - base_hit
    assert component_records
    gamma_sum = sum(record["gamma"] for record in hit_records)
    assert sum(record["base_hit"] for record in hit_records) == omega_w + nonroot_mean
    assert sum(record["augmented_hit"] for record in hit_records) == omega_aug
    assert omega_aug - omega_w == nonroot_mean + gamma_sum

    fu, fw, guw = g[au], g[aw], g[pair]
    du, dw = deficit(g, u, ports), deficit(g, w, ports)
    assert du == fu * (omega_u - 1)
    assert dw == fw * (omega_w - 1)
    assert q_u == guw * fw / fu
    assert fu * root_connect_mean == guw * fw * (omega_aug - 1)
    three_terms = [fu * root_avoid_mean, guw * fw * nonroot_mean, guw * fw * gamma_sum]
    assert all(term >= 0 for term in three_terms)
    assert du - guw * dw == sum(three_terms)

    return {
        "vertices": VERTICES, "edges": EDGES, "exp_j": EXP_J,
        "compressed_single_configurations": 3 ** len(EDGES),
        "compressed_double_configurations": 5 ** len(EDGES),
        "root": u, "target_root": w, "ports": ports,
        "fixed_first_sources": labels_of(aw), "added_pair": labels_of(pair),
        "shared_source": labels_of(aw & pair),
        "all_source_partition_products_verified": (1 << VERTICES) ** 2,
        "source_normalizers": {name: z[a] * z[b] for name, (a, b) in sectors.items()},
        "spin_current_all_moments_agree": True,
        "component_record_checks": component_records, "pair_target_hit_checks": hit_records,
        "omega_u": omega_u, "omega_w": omega_w, "omega_augmented": omega_aug,
        "base_nonroot_port_mean": nonroot_mean, "sum_gamma": gamma_sum,
        "q_u": q_u, "source_ratio_normalizer": guw * fw / fu,
        "weighted_K_minus_1_switch_left": fu * root_connect_mean,
        "weighted_K_minus_1_switch_right": guw * fw * (omega_aug - 1),
        "deficit_transport": du - guw * dw,
        "three_nonnegative_remainder_terms": three_terms,
    }


def field_spin_checks():
    fixtures = [
        ("zero", ["1"] * VERTICES),
        ("nonuniform_nonnegative", ["3/2", "1", "5/4", "4/3", "2"]),
    ]
    subsets = [labels_of(mask) for mask in range(1 << VERTICES)]
    repeated_lists = [[0, 0, 1], [0, 1, 1, 2], [0, 0, 1, 2, 2]]
    outputs = []
    for name, exp_h in fixtures:
        moments = spin_table(VERTICES, EDGES, EXP_J, exp_h)
        ghost = VERTICES
        enlarged = spin_table(
            VERTICES + 1, EDGES + [(ghost, x) for x in range(VERTICES)],
            EXP_J + exp_h, ["1"] * (VERTICES + 1),
        )
        for mask in range(1 << VERTICES):
            ghost_mask = mask ^ ((1 << ghost) if mask.bit_count() % 2 else 0)
            assert moments[mask] == enlarged[ghost_mask]
        counts = {"even": 0, "odd": 0}
        minimum = {"even": None, "odd": None}
        repeat_records = []
        for root in range(VERTICES):
            for index, ports in enumerate(subsets + repeated_lists):
                port_mask = mask_of(ports)
                covariance = moments[port_mask ^ (1 << root)] - moments[1 << root] * moments[port_mask]
                pair_sum = Fraction(0)
                for i, port in enumerate(ports):
                    pair_covariance = moments[(1 << root) ^ (1 << port)] - moments[1 << root] * moments[1 << port]
                    pair_sum += pair_covariance * moments[mask_of(ports[:i] + ports[i + 1:])]
                assert 0 <= covariance <= pair_sum
                if len(ports) <= 1:
                    assert covariance == pair_sum
                odd_ports = ports if len(ports) % 2 else ports + [ghost]
                ghost_transport = deficit(enlarged, root, odd_ports) - enlarged[(1 << root) | (1 << ghost)] * deficit(enlarged, ghost, odd_ports)
                assert ghost_transport == pair_sum - covariance
                parity = "odd" if len(ports) % 2 else "even"
                counts[parity] += 1
                witness = {"root": root, "ports": ports, "slack": pair_sum - covariance}
                if minimum[parity] is None or witness["slack"] < minimum[parity]["slack"]:
                    minimum[parity] = witness
                if index >= len(subsets):
                    repeat_records.append({
                        **witness, "covariance": covariance, "pair_sum": pair_sum,
                        "ghost_transport": ghost_transport,
                    })
        outputs.append({
            "name": name, "exp_h": exp_h,
            "physical_spin_configurations": 1 << VERTICES,
            "ghost_spin_configurations": 1 << (VERTICES + 1),
            "all_subset_lists_checked_for_each_root": len(subsets),
            "additional_repeated_lists_checked_for_each_root": repeated_lists,
            "comparisons_by_parity": counts, "minimum_slack_by_parity": minimum,
            "all_ghost_correspondences_exact": True, "repeated_list_records": repeat_records,
        })
    return outputs


def main():
    report = {
        "date": "2026-10-06",
        "scope": "one fixed graph; exact native source normalizations and direct-spin ghost parity checks",
        "status": "all exact checks passed; the finite general theorem rests on the written proof",
        "native_current": native_current_check(),
        "field_spin": field_spin_checks(),
    }
    destination = Path(__file__).resolve().parents[1] / "output" / "exact-singleton-product-transport-checks.json"
    destination.write_text(json.dumps(report, indent=2, default=str) + "\n")
    print(json.dumps({
        "native_compressed_states": report["native_current"]["compressed_double_configurations"],
        "component_records": len(report["native_current"]["component_record_checks"]),
        "field_comparisons": sum(sum(item["comparisons_by_parity"].values()) for item in report["field_spin"]),
        "transport": str(report["native_current"]["deficit_transport"]),
        "status": report["status"],
    }))


if __name__ == "__main__":
    main()
