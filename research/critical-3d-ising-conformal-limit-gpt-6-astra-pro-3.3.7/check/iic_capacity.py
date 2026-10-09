"""Exact finite checks for the IIC-capacity branch, Ising 3.3.7 batch 009.

No Monte Carlo or current-count cutoff is used.  On every edge, the full
integer-current series is summed into zero / positive-even / odd states.
Choosing exp(J) rational makes their weights exact Fractions.  Spin
correlations are computed independently by summing spin configurations.
This checks only finite identities, not IIC existence or an infinite limit.
"""

from collections import defaultdict
from datetime import datetime, timezone
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations_with_replacement, product
import hashlib
import json
from pathlib import Path
import platform


GRAPHS = [
    ("edge", 2, [(0, 1, Q(2))]),
    ("path3", 3, [(0, 1, Q(2)), (1, 2, Q(3))]),
    ("square", 4, [(0, 1, Q(2)), (1, 2, Q(3)), (2, 3, Q(2)), (3, 0, Q(3))]),
    ("square_tail", 5, [(0, 1, Q(2)), (1, 2, Q(2)), (2, 3, Q(3)), (3, 0, Q(2)), (3, 4, Q(3))]),
]


def analyze(name, vertex_count, edges):
    counts = defaultdict(int)
    all_vertices = (1 << vertex_count) - 1

    @lru_cache(None)
    def spin_table(vertices):
        active = [v for v in range(vertex_count) if vertices >> v & 1]
        numerators = defaultdict(Q)
        partition = Q(0)
        for signs in product((-1, 1), repeat=len(active)):
            sigma = dict(zip(active, signs))
            weight = Q(1)
            for u, v, exp_j in edges:
                if u in sigma and v in sigma:
                    weight *= exp_j if sigma[u] == sigma[v] else 1 / exp_j
            partition += weight
            for source in range(1 << vertex_count):
                if source & ~vertices:
                    continue
                value = 1
                for v in active:
                    if source >> v & 1:
                        value *= sigma[v]
                numerators[source] += weight * value
        return partition / (1 << len(active)), {a: x / partition for a, x in numerators.items()}

    def correlation(vertices, *marks):
        if any(not (vertices >> v & 1) for v in marks):
            return Q(0)
        parity = 0
        for v in marks:
            parity ^= 1 << v
        return spin_table(vertices)[1][parity]

    sectors = defaultdict(lambda: defaultdict(Q))
    for state in product(range(3), repeat=len(edges)):
        # State 0: zero; 1: strictly positive even; 2: odd.
        boundary = support = 0
        weight = Q(1)
        for e, ((u, v, exp_j), value) in enumerate(zip(edges, state)):
            cosine = (exp_j + 1 / exp_j) / 2
            sine = (exp_j - 1 / exp_j) / 2
            weight *= (Q(1), cosine - 1, sine)[value]
            if value:
                support |= 1 << e
            if value == 2:
                boundary ^= (1 << u) | (1 << v)
        sectors[boundary][support] += weight
    partitions = {a: sum(table.values(), Q(0)) for a, table in sectors.items()}
    spin_z, spin_moments = spin_table(all_vertices)
    for source, current_z in partitions.items():
        assert current_z == spin_z * spin_moments[source]
        counts["spin_current_partition_equalities"] += 1

    @lru_cache(None)
    def components(support):
        neighbor = [0] * vertex_count
        for e, (u, v, _) in enumerate(edges):
            if support >> e & 1:
                neighbor[u] |= 1 << v
                neighbor[v] |= 1 << u
        result = []
        for root in range(vertex_count):
            component = frontier = 1 << root
            while frontier:
                old_frontier = frontier
                frontier = 0
                for v in range(vertex_count):
                    if old_frontier >> v & 1:
                        frontier |= neighbor[v] & ~component
                component |= frontier
            result.append(component)
        return tuple(result)

    @lru_cache(None)
    def total_weights(source_one, source_two):
        result = defaultdict(Q)
        for support_one, weight_one in sectors[source_one].items():
            for support_two, weight_two in sectors[source_two].items():
                result[support_one | support_two] += weight_one * weight_two
        return dict(result)

    marked_pairs = list(combinations_with_replacement(range(vertex_count), 2))
    for a, b in marked_pairs:
        source_ab = (1 << a) ^ (1 << b)
        total = total_weights(source_ab, 0)
        normalizer = partitions[source_ab] * partitions[0]
        gab = correlation(all_vertices, a, b)
        for y in range(vertex_count):
            source_ay = (1 << a) ^ (1 << y)
            source_by = (1 << b) ^ (1 << y)
            switched = total_weights(source_ay, source_by)
            for support in total.keys() | switched.keys():
                lhs = total.get(support, Q(0)) if components(support)[a] >> y & 1 else Q(0)
                assert lhs == switched.get(support, Q(0))
                counts["support_resolved_switch_equalities"] += 1
        for y, z in marked_pairs:
            g = correlation(all_vertices, y, z)
            cross = (correlation(all_vertices, a, y) * correlation(all_vertices, b, z)
                     + correlation(all_vertices, a, z) * correlation(all_vertices, b, y)) / gab
            p_yz = e_loss = e_loss_squared = e_outside_loss_squared = Q(0)
            p_y = p_z = Q(0)
            for support, raw in total.items():
                probability = raw / normalizer
                component = components(support)[a]
                in_y = bool(component >> y & 1)
                in_z = bool(component >> z & 1)
                p_y += probability * in_y
                p_z += probability * in_z
                p_yz += probability * (in_y and in_z)
                loss = g - correlation(all_vertices & ~component, y, z)
                assert 0 <= loss <= g
                e_loss += probability * loss
                e_loss_squared += probability * loss * loss
                if not in_y and not in_z:
                    e_outside_loss_squared += probability * loss * loss
            four = correlation(all_vertices, a, b, y, z)
            ursell_deficit = gab * g + gab * cross - four
            assert 2 * gab * e_loss == ursell_deficit
            counts["deletion_first_moment_equalities"] += 1
            assert p_yz == g * cross - e_loss_squared
            counts["squared_remainder_equalities"] += 1
            assert g * cross / 2 <= p_yz <= g * cross
            counts["two_sided_chain_inequalities"] += 1
            assert (1 - g * g) * p_yz == g * cross - g * g * (p_y + p_z) - e_outside_loss_squared
            counts["outside_remainder_equalities"] += 1
    return {"graph": name, "vertices": vertex_count, "edges": len(edges), "counts": dict(counts), "total": sum(counts.values())}


def main():
    started = datetime.now(timezone.utc).isoformat()
    rows = [analyze(*graph) for graph in GRAPHS]
    # A spur of k edges outside an adjacent source pair in a tree.  The
    # source current is even on every spur edge.  Adding one independent
    # vacuum changes each edge's positive-support probability as below.
    cosine = Q(5, 4)
    one = 1 - 1 / cosine
    two = 1 - 1 / (cosine * cosine)
    vacuum_checks = 0
    for k in range(1, 9):
        assert one**k / two**k == Q(5, 9)**k
        vacuum_checks += 1
    result = {
        "status": "PASS",
        "started_utc": started,
        "completed_utc": datetime.now(timezone.utc).isoformat(),
        "python": platform.python_version(),
        "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "method": "exact Fraction spin sums and full-current zero/even-positive/odd support compression; no integer cutoff",
        "graphs": rows,
        "vacuum_removal_spur_equalities": vacuum_checks,
        "total_checks": sum(row["total"] for row in rows) + vacuum_checks,
        "scope": "finite identities only; no IIC, critical exponent, macroscopic connection, or infinite-limit test",
        "execution_history": "first mathematical invocation of this new checker; no old checker run",
    }
    destination = Path(__file__).with_suffix(".json")
    if destination.exists():
        raise FileExistsError("refusing to overwrite an earlier execution record")
    destination.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
