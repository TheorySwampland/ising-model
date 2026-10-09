#!/usr/bin/env python3
"""One new exact finite calibration for RS; does not execute older checkers.

The Ising and FK weights are separately enumerated with integer weights
whose common denominators cancel. All comparisons then use Fraction.
The real coupling on an enumerated edge is atanh(the rational parameter).
The Schur routing budget is separately checked with the rational lower
bound tanh(kappa) >= kappa/(1+kappa), not by rounding a transcendental.
"""
from __future__ import annotations

from collections import Counter, defaultdict
from datetime import datetime, timezone
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import platform
import time
import traceback


COUNTS: Counter[str] = Counter()


def require(ok: bool, group: str, detail: object = None) -> None:
    if not ok:
        raise AssertionError((group, detail))
    COUNTS[group] += 1


def spin_tables(n: int, edges: list[tuple[int, int, Q]],
                fields: list[Q]) -> tuple[list[Q], list[tuple[tuple[int, ...], int]]]:
    raw: list[tuple[tuple[int, ...], int]] = []
    totals = [0] * (1 << n)
    for bits in range(1 << n):
        spins = tuple(1 if bits & (1 << i) else -1 for i in range(n))
        weight = 1
        for u, v, r in edges:
            weight *= r.denominator + r.numerator * spins[u] * spins[v]
        for i, r in enumerate(fields):
            weight *= r.denominator + r.numerator * spins[i]
        raw.append((spins, weight))
        for mask in range(1 << n):
            sign = 1
            for i in range(n):
                if mask & (1 << i):
                    sign *= spins[i]
            totals[mask] += weight * sign
    z = sum(w for _, w in raw)
    return [Q(v, z) for v in totals], raw


def fk_tables(n: int, edges: list[tuple[int, int, Q]],
              fields: list[Q]):
    # Always add one fixed ghost. If isolated it contributes no spin weight.
    all_edges = list(edges) + [(i, n, r) for i, r in enumerate(fields) if r]
    p_values = [2 * r / (1 + r) for _, _, r in all_edges]
    raw: list[tuple[int, int, tuple[bool, ...]]] = []
    moment_nums = [0] * (1 << n)
    edge_nums = [0] * len(all_edges)
    joint_nums = [[0] * len(all_edges) for _ in range(1 << n)]
    for bits in range(1 << len(all_edges)):
        parent = list(range(n + 1))

        def root(x: int) -> int:
            while parent[x] != x:
                x = parent[x]
            return x

        weight = 1
        for i, ((u, v, _), p) in enumerate(zip(all_edges, p_values)):
            if bits & (1 << i):
                weight *= p.numerator
                ru, rv = root(u), root(v)
                parent[ru] = rv
            else:
                weight *= p.denominator - p.numerator
        clusters: dict[int, int] = defaultdict(int)
        ghost_root = root(n)
        for u in range(n):
            if root(u) != ghost_root:
                clusters[root(u)] |= 1 << u
        weight *= 2 ** len(clusters)
        flags = tuple(
            all((mask & component).bit_count() % 2 == 0
                for component in clusters.values())
            for mask in range(1 << n)
        )
        raw.append((bits, weight, flags))
        for i in range(len(all_edges)):
            if bits & (1 << i):
                edge_nums[i] += weight
        for mask, flag in enumerate(flags):
            if flag:
                moment_nums[mask] += weight
                for i in range(len(all_edges)):
                    if bits & (1 << i):
                        joint_nums[mask][i] += weight
    z = sum(w for _, w, _ in raw)
    return all_edges, p_values, raw, z, moment_nums, edge_nums, joint_nums


def simple_paths(n: int, backbone: list[tuple[int, int]]) -> list[tuple[int, ...]]:
    adj = [[] for _ in range(n)]
    for u, v in backbone:
        adj[u].append(v)
        adj[v].append(u)
    found: set[tuple[int, ...]] = set()
    for start in range(n):
        stack = [(start,)]
        while stack:
            path = stack.pop()
            if len(path) > 1 and path[0] < path[-1]:
                found.add(path)
            for nxt in adj[path[-1]]:
                if nxt not in path:
                    stack.append(path + (nxt,))
    return sorted(found)


def conditional_spin_moment(raw, mask: int, path: tuple[int, ...]) -> Q:
    num = 0
    den = 0
    for spins, weight in raw:
        if all(spins[v] == spins[path[0]] for v in path):
            den += weight
            product = 1
            for i in range(len(spins)):
                if mask & (1 << i):
                    product *= spins[i]
            num += weight * product
    return Q(num, den)


def fk_response_checks() -> dict[str, object]:
    # Generic finite-graph tests: triangles are not called cubic-lattice graphs.
    specs = [
        (3, [(0, 1), (1, 2)], []),
        (3, [(0, 1), (1, 2)], [(0, 2)]),
        (4, [(0, 1), (1, 2), (2, 3), (0, 3)], [(0, 2)]),
        (5, [(0, 1), (1, 2), (2, 3), (3, 4)], [(0, 2), (1, 4)]),
    ]
    records = []
    for graph_id, (n, backbone, extras) in enumerate(specs):
        paths = simple_paths(n, backbone)
        ordered_edges = backbone + extras
        for field_id in range(3):
            edge_data = [
                (u, v, Q(1 + ((i + graph_id) % 3), 5 + ((i + field_id) % 3)))
                for i, (u, v) in enumerate(ordered_edges)
            ]
            fields = (
                [Q(0)] * n if field_id == 0 else
                [Q(1, 4) if i % 2 == 0 else Q(0) for i in range(n)]
                if field_id == 1 else
                [Q(1 + i % 2, 6) for i in range(n)]
            )
            moments, spin_raw = spin_tables(n, edge_data, fields)
            fedges, ps, fk_raw, z, nums, enum, joint = fk_tables(n, edge_data, fields)
            edge_index = {tuple(sorted((u, v))): i
                          for i, (u, v, _) in enumerate(fedges)}
            physical_index = {tuple(sorted((u, v))): i
                              for i, (u, v, _) in enumerate(edge_data)}
            for mask in range(1 << n):
                require(moments[mask] == Q(nums[mask], z),
                        "spin_fk_parity_identity", (graph_id, field_id, mask))
                for i, (u, v, _) in enumerate(edge_data):
                    pair_mask = (1 << u) | (1 << v)
                    derivative = moments[mask ^ pair_mask] - moments[mask] * moments[pair_mask]
                    cov_fk = Q(joint[mask][i], z) - Q(nums[mask] * enum[i], z * z)
                    require(cov_fk == ps[i] * derivative / 2,
                            "fk_edge_derivative_identity", (graph_id, field_id, mask, i))
                    require(derivative >= 0, "physical_gks_derivative",
                            (graph_id, field_id, mask, i))
            for path in paths:
                pindices = [physical_index[tuple(sorted((u, v)))]
                            for u, v in zip(path, path[1:])]
                selected = sum(1 << i for i in pindices)
                qden = sum(w for bits, w, _ in fk_raw if bits & selected == selected)
                qnums = [
                    sum(w for bits, w, flags in fk_raw
                        if bits & selected == selected and flags[mask])
                    for mask in range(1 << n)
                ]
                open_probability = Q(qden, z)
                rho_product = Q(1)
                for i in pindices:
                    rho_product *= edge_data[i][2]
                require(open_probability >= rho_product, "path_open_probability",
                        (graph_id, field_id, path))
                pair_mask = (1 << path[0]) | (1 << path[-1])
                for mask in range(1 << n):
                    ga = moments[mask]
                    gxy = moments[pair_mask]
                    derivative = moments[mask ^ pair_mask] - ga * gxy
                    end_cond = conditional_spin_moment(spin_raw, mask, (path[0], path[-1]))
                    path_cond = conditional_spin_moment(spin_raw, mask, path)
                    fk_cond = Q(qnums[mask], qden)
                    require(end_cond - ga == derivative / (1 + gxy),
                            "infinite_endpoint_tilt_identity",
                            (graph_id, field_id, mask, path))
                    require(path_cond == fk_cond, "fk_path_spin_constraint_identity",
                            (graph_id, field_id, mask, path))
                    require(end_cond <= path_cond, "endpoint_to_path_constraint_order",
                            (graph_id, field_id, mask, path))
                    prod_cov = Q(qnums[mask], z) - ga * open_probability
                    sum_cov = sum((Q(joint[mask][i], z) - ga * Q(enum[i], z)
                                   for i in pindices), Q(0))
                    require(prod_cov <= sum_cov, "fkg_sum_minus_product_covariance",
                            (graph_id, field_id, mask, path))
                    ds = []
                    for i in pindices:
                        u, v, _ = edge_data[i]
                        emask = (1 << u) | (1 << v)
                        ds.append(moments[mask ^ emask] - ga * moments[emask])
                    strong_upper = (1 + gxy) * sum(
                        (ps[i] * d for i, d in zip(pindices, ds)), Q(0)
                    ) / (2 * open_probability)
                    route_upper = 2 * sum(
                        (d * edge_data[i][2] / rho_product
                         for i, d in zip(pindices, ds)), Q(0)
                    )
                    require(derivative <= strong_upper, "pre_relaxation_path_response",
                            (graph_id, field_id, mask, path))
                    require(strong_upper <= route_upper, "hyperbolic_path_relaxation",
                            (graph_id, field_id, mask, path))
                    require(derivative <= route_upper, "final_path_response",
                            (graph_id, field_id, mask, path))
            records.append({
                "graph": graph_id,
                "vertices": n,
                "physical_edges": len(edge_data),
                "positive_ghost_edges": sum(bool(h) for h in fields),
                "field_profile": field_id,
                "parity_sources": 1 << n,
                "simple_background_paths": len(paths),
                "spin_configurations": len(spin_raw),
                "fk_configurations": len(fk_raw),
            })
    return {"scenarios": records, "count": len(records)}


def erase_loops(walk: tuple[int, ...]) -> tuple[int, ...]:
    path: list[int] = []
    for v in walk:
        if v in path:
            path = path[:path.index(v) + 1]
        else:
            path.append(v)
    return tuple(path)


def routing_count_checks() -> dict[str, object]:
    point_sets = [
        [(0, 0, 0), (1, 0, 0), (2, 0, 0)],
        [(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0)],
        [(0, 0, 0), (1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, 0, 1)],
    ]
    parameters = [(Q(16), Q(1, 5)), (Q(30), Q(2, 7)), (Q(40), Q(1, 2))]
    records = []
    for graph_id, points in enumerate(point_sets):
        n = len(points)
        edges = [(i, j) for i, j in combinations(range(n), 2)
                 if sum(abs(a - b) for a, b in zip(points[i], points[j])) == 1]
        eidx = {edge: i for i, edge in enumerate(edges)}
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        incidence = defaultdict(Counter)
        routed = Counter()
        walk_counts = {}
        layer = [(i,) for i in range(n)]
        for length in range(1, 8):
            layer = [walk + (v,) for walk in layer for v in adj[walk[-1]]]
            walk_counts[length] = len(layer)
            endpoint = Counter()
            for walk in layer:
                for u, v in zip(walk, walk[1:]):
                    incidence[length][eidx[tuple(sorted((u, v)))]] += 1
                endpoint[(walk[0], walk[-1])] += 1
                path = erase_loops(walk)
                require(path[0] == walk[0] and path[-1] == walk[-1] and
                        len(path) == len(set(path)),
                        "loop_erased_endpoints_and_simplicity",
                        (graph_id, length, walk))
                walk_edges = Counter(tuple(sorted(e)) for e in zip(walk, walk[1:]))
                require(all(tuple(sorted(e)) in walk_edges
                            for e in zip(path, path[1:])),
                        "loop_erased_edges_are_walk_steps",
                        (graph_id, length, walk))
                if walk[0] != walk[-1] and length >= 2:
                    m = len(path) - 1
                    for e in zip(path, path[1:]):
                        routed[length, m, eidx[tuple(sorted(e))]] += 1
            require(sum(incidence[length].values()) == length * len(layer),
                    "total_walk_step_incidence", (graph_id, length))
            for edge_id in range(len(edges)):
                require(incidence[length][edge_id] <= 2 * length * 6 ** (length - 1),
                        "cubic_fixed_edge_incidence_bound",
                        (graph_id, length, edge_id))
            for (x, y), value in endpoint.items():
                require(value == endpoint[y, x], "walk_reversal_endpoint_count",
                        (graph_id, length, x, y))
            require(2 * sum(v for (x, y), v in endpoint.items() if x < y) ==
                    sum(v for (x, y), v in endpoint.items() if x != y),
                    "unordered_endpoint_half_factor", (graph_id, length))
        budget_records = []
        for t, beta in parameters:
            q = t + 6 * beta
            kappa = t * beta / q
            rho = kappa / (1 + kappa)
            r = 6 * beta / (q * rho)
            delta = 2 * kappa * ((1 - r) ** -2 - 1)
            require(r == 6 * (1 + kappa) / t and 0 < r < 1,
                    "rational_background_budget_parameter", (graph_id, t, beta))
            max_route = Q(0)
            for edge_id in range(len(edges)):
                route_load = sum(
                    (t * (beta / q) ** length * rho ** (1 - m) * count
                     for (length, m, e), count in routed.items() if e == edge_id),
                    Q(0)
                )
                coarse_load = sum(
                    (t * (beta / q) ** length * rho ** (1 - length) *
                     incidence[length][edge_id]
                     for length in range(2, 8)), Q(0)
                )
                partial_max = 2 * kappa * sum(
                    (length * r ** (length - 1) for length in range(2, 8)), Q(0)
                )
                require(route_load <= coarse_load <= partial_max <= delta,
                        "routed_walk_load_to_closed_budget", (graph_id, t, beta, edge_id))
                max_route = max(max_route, route_load)
            budget_records.append({
                "t": str(t), "beta": str(beta), "rational_rho": str(rho),
                "closed_delta": str(delta), "max_truncated_route_load": str(max_route)
            })
        records.append({
            "graph": graph_id, "points": points, "edges": len(edges),
            "oriented_walk_counts_by_length": walk_counts,
            "budgets": budget_records,
        })
    return {"cubic_graphs": records, "maximum_walk_length": 7}


def window_and_failure_checks() -> dict[str, object]:
    for r in [Q(1, 8), Q(1, 4), Q(1, 3), Q(1, 2), Q(3, 4)]:
        for length in range(2, 21):
            partial = sum((k * r ** (k - 1) for k in range(2, length + 1)), Q(0))
            tail = r ** length * ((length + 1) - length * r) / (1 - r) ** 2
            require(partial + tail == (1 - r) ** -2 - 1 and tail > 0,
                    "infinite_route_series_exact_remainder", (r, length))
    f = lambda r: 2 * (1 - r) ** -2 - 1
    windows = []
    for c in [Q(1, 6), Q(1, 5), Q(1, 4), Q(1, 3), Q(1, 2)]:
        abar = 6 * (1 + c)
        for multiple in [Q(3, 2), Q(2), Q(3), Q(5)]:
            t = multiple * abar
            lo = c / (f(abar / t) - 6 * c / t)
            hi = c * t / (t + 1 - 6 * c)
            kappa = t * lo / (t + 6 * lo)
            rr = 6 * (1 + kappa) / t
            require(kappa == c / f(abar / t),
                    "explicit_window_inverse_identity", (c, t))
            require(0 < rr < 1 and kappa * f(rr) <= c,
                    "rational_window_comparison_curve", (c, t))
            require(0 < lo < c <= hi, "formal_endpoint_order", (c, t))
            require(f(abar / t) > 1 + 4 * abar / t,
                    "window_denominator_positive_margin", (c, t))
            windows.append({"formal_c": str(c), "t": str(t),
                            "lower": str(lo), "upper": str(hi)})
    witnesses = []
    for u in [Q(1, 2), Q(1, 3), Q(1, 5), Q(1, 20), Q(1, 100)]:
        chain, _ = spin_tables(3, [(0, 1, u), (1, 2, u)], [Q(0)] * 3)
        long, _ = spin_tables(3, [(0, 2, u)], [Q(0)] * 3)
        a = 5
        dlong = chain[0] - chain[a] ** 2
        dsum = sum(
            (chain[a ^ e] - chain[a] * chain[e] for e in [3, 6]), Q(0)
        )
        require(long[a] == u and chain[a] == u * u and long[a] > chain[a],
                "equal_strength_energy_shortcut_counterexample", u)
        require(dlong == 1 - u ** 4 and dsum == 2 * u * (1 - u * u),
                "zero_background_derivative_identity", u)
        require(dlong / dsum == (1 + u * u) / (2 * u),
                "necessary_background_cost_ratio", u)
        witnesses.append({"u": str(u), "long_correlation": str(long[a]),
                          "same_strength_chain_correlation": str(chain[a]),
                          "derivative_ratio": str(dlong / dsum)})
    return {"formal_windows": windows, "failed_shortcut_witnesses": witnesses}


def main() -> None:
    source = Path(__file__)
    output = source.with_suffix(".json")
    if output.exists():
        raise SystemExit("Saved execution record already exists; no unrequested rerun performed.")
    code = source.read_bytes()
    started = datetime.now(timezone.utc).isoformat()
    record: dict[str, object] = {
        "unit": "Ising 3.3.7", "batch": "009", "status": "RUNNING",
        "started_utc": started, "python": platform.python_version(),
        "source_bytes": len(code), "source_sha256": sha256(code).hexdigest(),
        "arithmetic": "exact integer weights and fractions.Fraction",
        "execution_policy": "One new run; no old checker import or execution.",
        "scope": "Finite calibration only; universal and thermodynamic claims use the manuscript proofs.",
    }
    output.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
    before = time.monotonic()
    try:
        record["fk_response"] = fk_response_checks()
        record["routing_counts"] = routing_count_checks()
        record["windows_and_failures"] = window_and_failure_checks()
        record["status"] = "PASS"
    except BaseException:
        record["status"] = "FAIL"
        record["traceback"] = traceback.format_exc()
        record["complete_failed_source_utf8"] = code.decode("utf-8")
        raise
    finally:
        record["counts"] = dict(COUNTS)
        record["checked_assertions"] = sum(COUNTS.values())
        record["finished_utc"] = datetime.now(timezone.utc).isoformat()
        record["elapsed_seconds"] = time.monotonic() - before
        output.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
        print(json.dumps({k: record[k] for k in
                          ["status", "started_utc", "finished_utc", "checked_assertions",
                           "source_sha256"]}, indent=2))


if __name__ == "__main__":
    main()
