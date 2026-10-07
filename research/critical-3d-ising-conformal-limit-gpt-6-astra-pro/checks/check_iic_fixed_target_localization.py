#!/usr/bin/env python3
"""Exact finite verification of fixed-target total-current localization.

Currents are built from independent zero/positive-even/odd multiplicity sums.
The spin oracle is independent. Neither switched probabilities nor their
normalizers are defined using the identity under test. This checks finite
normalization and event scope, not critical IIC convergence or nonpercolation.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from collections import defaultdict
from dataclasses import dataclass
from fractions import Fraction as F
from functools import lru_cache
from itertools import permutations, product
from pathlib import Path


@dataclass(frozen=True)
class Graph:
    name: str
    n: int
    edges: tuple[tuple[int, int, F], ...]  # Third coordinate is exp(K), not tanh K.


class Audit:
    def __init__(self):
        self.count = 0
        self.context = ""

    def check(self, statement, condition):
        self.count += 1
        if not condition:
            raise AssertionError(f"{self.context}: {statement}")

    def eq(self, statement, left, right):
        self.check(f"{statement}: {left} == {right}", left == right)


class Model:
    def __init__(self, graph: Graph, audit: Audit):
        self.graph = graph
        self.audit = audit
        self.full = (1 << graph.n) - 1
        self.currents = defaultdict(lambda: defaultdict(F))
        choices = []
        for u, v, r in graph.edges:
            audit.check("finite positive pair coupling", 0 <= u < v < graph.n and r > 1)
            cosh, sinh = (r + 1 / r) / 2, (r - 1 / r) / 2
            choices.append(((0, 0, F(1)), (1, 0, cosh - 1), (1, 1, sinh)))
        # Each edge entry is (positive support, odd parity, exact raw mass).
        for row in product(*choices):
            boundary, support, weight = 0, 0, F(1)
            for edge, ((u, v, _), (positive, odd, mass)) in enumerate(zip(graph.edges, row)):
                weight *= mass
                if positive:
                    support |= 1 << edge
                if odd:
                    boundary ^= (1 << u) | (1 << v)
            if weight:
                self.currents[boundary][support] += weight
        self.Z = {b: sum(s.values(), F(0)) for b, s in self.currents.items()}

        # Separate spin enumeration, using actual exp(K sigma_u sigma_v).
        partition = F(0)
        sums = {b: F(0) for b in range(1 << graph.n) if b.bit_count() % 2 == 0}
        for signs in product((-1, 1), repeat=graph.n):
            weight = F(1)
            for u, v, r in graph.edges:
                weight *= r if signs[u] == signs[v] else 1 / r
            partition += weight
            for b in sums:
                spin_product = 1
                for v in range(graph.n):
                    if b & (1 << v):
                        spin_product *= signs[v]
                sums[b] += weight * spin_product
        audit.eq("spin-current partition", partition, (2 ** graph.n) * self.Z[0])
        self.correlation = {b: value / partition for b, value in sums.items()}
        for b, corr in self.correlation.items():
            audit.eq("spin-current source normalizer", corr, self.Z.get(b, F(0)) / self.Z[0])

    @lru_cache(None)
    def component(self, root: int, support: int, window: int) -> int:
        if not window & (1 << root):
            return 0
        found = 1 << root
        while True:
            new = found
            for i, (u, v, _) in enumerate(self.graph.edges):
                if not support & (1 << i):
                    continue
                edge_vertices = (1 << u) | (1 << v)
                if edge_vertices & window != edge_vertices:
                    continue
                if edge_vertices & found:
                    new |= edge_vertices
            if new == found:
                return found
            found = new

    @lru_cache(None)
    def joint(self, first: int, second: int):
        raw = defaultdict(F)
        for support1, weight1 in self.currents[first].items():
            for support2, weight2 in self.currents[second].items():
                raw[support1 | support2] += weight1 * weight2
        normalizer = sum(raw.values(), F(0))
        self.audit.eq("independent joint-current raw normalizer",
                      normalizer, self.Z[first] * self.Z[second])
        probabilities = {support: weight / normalizer for support, weight in raw.items()}
        self.audit.eq("joint-current probability", sum(probabilities.values(), F(0)), F(1))
        return probabilities

    def connected(self, law, x, y, window):
        return sum((prob for support, prob in law.items()
                    if self.component(x, support, window) & (1 << y)), F(0))

    def single_local(self, boundary, x, y, window):
        return sum((mass for support, mass in self.currents[boundary].items()
                    if self.component(x, support, window) & (1 << y)), F(0)) / self.Z[boundary]

    def single_escape(self, boundary, x, window):
        return sum((mass for support, mass in self.currents[boundary].items()
                    if self.component(x, support, self.full) & ~window), F(0)) / self.Z[boundary]

    def run(self):
        a = self.audit
        observations = []
        negative = None
        strict_count = 0
        for x, y, p in permutations(range(self.graph.n), 3):
            xy = (1 << x) ^ (1 << y)
            yp = (1 << y) ^ (1 << p)
            xp = (1 << x) ^ (1 << p)
            c = self.correlation[xy] * self.correlation[yp] / self.correlation[xp]
            original = self.joint(xp, 0)
            switched = self.joint(xy, yp)
            a.context = f"{self.graph.name}, x={x}, y={y}, p={p}"
            a.check("positive bounded GKS factor", 0 < c <= 1)
            global_original = self.connected(original, x, y, self.full)
            global_switched = self.connected(switched, x, y, self.full)
            a.eq("finite global one-visit formula", global_original, c)
            a.eq("switched source paths guarantee connection", global_switched, F(1))
            short_full = self.single_local(xy, x, y, self.full)
            a.eq("single short-source path", short_full, F(1))
            windows = []
            for window in range(1 << self.graph.n):
                if window & xy != xy:
                    continue
                local_original = self.connected(original, x, y, window)
                local_switched = self.connected(switched, x, y, window)
                short_escape = self.single_escape(xy, x, window)
                error_original = global_original - local_original
                error_switched = global_switched - local_switched
                a.eq("LOCAL total-current switching", local_original, c * local_switched)
                a.eq("missing-local-connection switching", error_original, c * error_switched)
                a.check("short-current escape controls local failure",
                        0 <= error_switched <= short_escape <= 1)
                a.check("normalized sharp localization bound",
                        0 <= error_original <= c * short_escape <= short_escape)
                a.check("local lower and upper sandwich",
                        c * (1 - short_escape) <= local_original <= c)
                if window == self.full:
                    a.eq("complete window has no error", error_original, F(0))
                if 0 < error_original < c * short_escape:
                    strict_count += 1
                # This is a deliberately different, color-specific observable.
                # It need not be preserved by total-current source switching.
                wrong_left = self.single_local(xp, x, y, window)
                wrong_right = c * self.single_local(xy, x, y, window)
                if wrong_left != wrong_right and negative is None:
                    negative = {
                        "x": x, "y": y, "p": p, "window_mask": window,
                        "first_current_local_original": wrong_left,
                        "c_times_first_current_local_switched": wrong_right,
                        "nonzero_difference": wrong_left - wrong_right,
                        "scope": "Reject treating a color-specific event as invariant under total-current switching."
                    }
                windows.append({
                    "mask": window, "contains_partner": bool(window & (1 << p)),
                    "Q_xp_vacuum_local": local_original,
                    "Q_xy_yp_local": local_switched,
                    "single_xy_escape": short_escape,
                    "Q_xp_vacuum_global_but_not_local": error_original,
                    "upper_c_times_escape": c * short_escape,
                })
            observations.append({
                "x": x, "y": y, "p": p, "c": c,
                "Q_xp_vacuum_global": global_original,
                "windows": windows,
            })
        a.context = self.graph.name
        a.check("color-specific negative control exists", negative is not None)
        return {
            "name": self.graph.name, "vertices": self.graph.n,
            "edges": [{"u": u, "v": v, "exp_K": r} for u, v, r in self.graph.edges],
            "single_edge_class_assignments": 3 ** len(self.graph.edges),
            "spin_assignments": 2 ** self.graph.n,
            "ordered_distinct_triples": len(observations),
            "window_instances": sum(len(row["windows"]) for row in observations),
            "strict_nontrivial_bound_instances": strict_count,
            "negative_control": negative,
            "observations": observations,
        }


def encode(value):
    if isinstance(value, F):
        return str(value)
    if isinstance(value, dict):
        return {str(k): encode(v) for k, v in value.items()}
    if isinstance(value, (tuple, list)):
        return [encode(v) for v in value]
    return value


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).resolve().parents[1] / "output/iic-fixed-target-localization-checks.json")
    args = parser.parse_args()
    fixtures = [
        Graph("triangle", 3, ((0, 1, F(2)), (1, 2, F(3, 2)), (0, 2, F(5, 4)))),
        Graph("four-vertex path", 4, ((0, 1, F(2)), (1, 2, F(3, 2)), (2, 3, F(4, 3)))),
        Graph("unequal square", 4, ((0, 1, F(2)), (1, 2, F(3, 2)), (2, 3, F(2)), (0, 3, F(5, 4)))),
        Graph("complete four-vertex graph", 4,
              tuple((u, v, F(2)) for u in range(4) for v in range(u + 1, 4))),
    ]
    audit = Audit()
    results = []
    for graph in fixtures:
        audit.context = graph.name
        results.append(Model(graph, audit).run())
    report = {
        "status": "PASS",
        "scope": "Exact finite Ising spin/current/source-switching calculation only. No IIC or critical-limit simulation.",
        "current_method": "All multiplicities summed in zero/positive-even/odd classes, then two independent currents combined by their complete positive support.",
        "spin_method": "Independent exact spin enumeration at rational exp(K); all even source normalizers compared.",
        "checker_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "assertions": audit.count,
        "graphs": len(results),
        "ordered_distinct_triples": sum(r["ordered_distinct_triples"] for r in results),
        "window_instances": sum(r["window_instances"] for r in results),
        "strict_nontrivial_bound_instances": sum(r["strict_nontrivial_bound_instances"] for r in results),
        "models": results,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(encode(report), ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({k: report[k] for k in (
        "status", "graphs", "assertions", "ordered_distinct_triples",
        "window_instances", "strict_nontrivial_bound_instances"
    )}))


if __name__ == "__main__":
    main()
