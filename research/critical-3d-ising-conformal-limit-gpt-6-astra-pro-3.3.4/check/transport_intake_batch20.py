#!/usr/bin/env python3
"""Exact, deliberately small regression check for TI4, TI7, TI10, TI13, TI17-18.

All Gibbs expectations are independently enumerated from rational high-temperature
weights prod_e(1+t_e sigma_x sigma_y).  This is a finite identity/sign check, not a
proof of the all-graph transport theorem or any critical scaling assertion.
Run from this unit with:
    uv run python check/transport_intake_batch20.py
The optional --output argument writes the same JSON report printed to stdout.
"""

from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path


class State:
    def __init__(self, n: int, edges: tuple[tuple[int, int, F], ...]):
        self.n = n
        self.edges = edges
        self.rows = tuple(product((-1, 1), repeat=n))
        raw = []
        for row in self.rows:
            weight = F(1)
            for x, y, t in edges:
                weight *= 1 + t * row[x] * row[y]
            raw.append(weight)
        z = sum(raw)
        self.weights = tuple(weight / z for weight in raw)
        self.spin = tuple(tuple(F(row[x]) for row in self.rows) for x in range(n))

    def source(self, weights: tuple[F, ...]) -> tuple[F, ...]:
        return tuple(sum(w * row[x] for x, w in enumerate(weights)) for row in self.rows)

    def moment(self, *observables: tuple[F, ...]) -> F:
        result = F(0)
        for k, probability in enumerate(self.weights):
            value = probability
            for obs in observables:
                value *= obs[k]
            result += value
        return result

    def covariance(self, a: tuple[F, ...], *observables: tuple[F, ...]) -> F:
        return self.moment(a, *observables) - self.moment(a) * self.moment(*observables)

    def quantities(self, x: int, y: int, source_weights: tuple[tuple[F, ...], ...]):
        sources = tuple(self.source(w) for w in source_weights)
        energy = tuple(a * b for a, b in zip(self.spin[x], self.spin[y]))
        g = self.moment(energy)
        h = tuple(tuple(self.moment(self.spin[z], m) for m in sources) for z in (x, y))
        pairs = ((1, 2), (0, 2), (0, 1))
        v = tuple(self.moment(sources[j], sources[k]) for j, k in pairs)
        e = tuple(self.covariance(energy, sources[j], sources[k]) for j, k in pairs)
        q = tuple(sum(h[r][i] * v[i] for i in range(3))
                  - self.moment(self.spin[z], *sources) for r, z in enumerate((x, y)))
        # Compute the derivative by differentiating each expectation in the
        # cumulant, directly against the Gibbs score sigma_x sigma_y-g.
        derivative = []
        for r, z in enumerate((x, y)):
            value = -self.covariance(energy, self.spin[z], *sources)
            for i in range(3):
                value += self.covariance(energy, self.spin[z], sources[i]) * v[i]
                value += h[r][i] * e[i]
            derivative.append(value)
        return {"g": g, "h": h, "v": v, "e": e, "q": q, "dq": tuple(derivative)}


COUNTS: Counter = Counter()
STRICT: Counter = Counter()


def equality(label: str, a: F, b: F) -> None:
    assert a == b, (label, str(a), str(b))
    COUNTS[label] += 1


def nonnegative(label: str, value: F) -> None:
    assert value >= 0, (label, str(value))
    COUNTS[label] += 1
    if value > 0:
        STRICT[label] += 1


def basis(n: int, x: int) -> tuple[F, ...]:
    return tuple(F(int(i == x)) for i in range(n))


def fixtures():
    # A deleted bridge, cycles, inhomogeneous dense graph, zero edge, and an
    # isolated vertex exercise genuinely different denominator/source cases.
    return (
        ("two_spin", 2, ((0, 1, F(2, 5)),)),
        ("path_with_bridge", 4, ((0, 1, F(1, 3)), (1, 2, F(3, 5)), (2, 3, F(1, 4)))),
        ("cycle_chord", 4, ((0, 1, F(1, 2)), (1, 2, F(2, 7)), (2, 3, F(3, 8)),
                            (0, 3, F(2, 5)), (0, 2, F(1, 6)))),
        ("inhomogeneous_k4", 4, tuple((x, y, F(1 + x + y, 9 + x + 2 * y))
                                      for x in range(4) for y in range(x + 1, 4))),
        ("star", 5, tuple((0, y, F(y, 2 * y + 3)) for y in range(1, 5))),
        ("zero_edge_isolate", 5, ((0, 1, F(1, 3)), (1, 2, F(2, 5)),
                                 (0, 2, F(0)), (2, 3, F(0)))),
    )


def check_updates(n: int, edges: tuple[tuple[int, int, F], ...]) -> None:
    state = State(n, edges)
    full = tuple(F(i + 1, i + 2) for i in range(n))
    for edge_index, (x, y, t_edge) in enumerate(edges):
        z = (y + 1) % n
        overlap = tuple(F(2) * basis(n, x)[i] + F(1, 3) * basis(n, z)[i] for i in range(n))
        triples = (
            (full, full, full),
            (overlap, basis(n, y), full),
            (basis(n, x), basis(n, x), basis(n, y)),
            (basis(n, n - 1),) * 3,
        )
        deleted_edges = edges[:edge_index] + edges[edge_index + 1:]
        deleted = State(n, deleted_edges)
        for triple in triples:
            lower = state.quantities(x, y, triple)
            erased = deleted.quantities(x, y, triple)
            g, h, e, q = (lower[key] for key in ("g", "h", "e", "q"))
            alpha = (1 - t_edge * t_edge) / (1 + t_edge * erased["g"]) ** 2
            c = t_edge / (1 - t_edge * g)
            for r in range(2):
                other = 1 - r
                slack = q[other] - g * q[r]
                s = sum((h[other][i] - g * h[r][i]) * e[i] for i in range(3))
                nonnegative("TI1_Harnack", slack)
                equality("TI4_derivative_identity", lower["dq"][r],
                         slack + sum(h[r][i] * e[i] for i in range(3)))
                nonnegative("TI4_incident_derivative_lower_bound",
                            lower["dq"][r] - sum(h[r][i] * e[i] for i in range(3)))
                equality("TI13_exact_deleted_remainder", slack - c * s,
                         alpha * (erased["q"][other] - erased["g"] * erased["q"][r]))
                nonnegative("TI13_deletion_strengthening", slack - c * s)
                nonnegative("TI14_endpoint_deletion", q[r] - sum(
                    h[r][i] * (lower["v"][i] - erased["v"][i]) for i in range(3)))
            for i in range(3):
                equality("TI12_deletion_identity", lower["v"][i] - erased["v"][i], c * e[i])
            for increment in (F(1, 5), F(2, 3)):
                updated_edges = list(edges)
                updated_edges[edge_index] = (x, y, (t_edge + increment) / (1 + t_edge * increment))
                updated = State(n, tuple(updated_edges)).quantities(x, y, triple)
                denominator = 1 + increment * g
                for r in range(2):
                    right = (q[r] + increment * q[1 - r]) / denominator
                    right += sum(updated["h"][r][i] * (updated["v"][i] - lower["v"][i])
                                 for i in range(3))
                    equality("TI7_three_source_update", updated["q"][r], right)
                    nonnegative("TI7_rooted_finite_monotonicity", updated["q"][r] - q[r])
                if triple[0] == triple[1] == triple[2]:
                    hx, hy = h[0][0], h[1][0]
                    if hx == 0 or hy == 0:
                        COUNTS["vanishing_h_denominator_free_case"] += 1
                        continue
                    a = (q[0] / hx, q[1] / hy)
                    updated_a = tuple(updated["q"][r] / updated["h"][r][0] for r in range(2))
                    dv = updated["v"][0] - lower["v"][0]
                    for r, hr, ho in ((0, hx, hy), (1, hy, hx)):
                        equality("TI8_positive_mixture", updated_a[r],
                                 (hr * a[r] + increment * ho * a[1 - r]) / (hr + increment * ho)
                                 + 3 * dv)
                    factor = (1 - increment * increment) * hx * hy / (
                        (hx + increment * hy) * (hy + increment * hx))
                    equality("TI10_quotient_contraction", updated_a[0] - updated_a[1],
                             factor * (a[0] - a[1]))
                    nonnegative("TI10_factor_lower_bound", factor)
                    nonnegative("TI10_factor_upper_bound", 1 - factor)
                    if a[0] != a[1]:
                        COUNTS["nonzero_quotient_difference_case"] += 1


def check_budgets(n: int, edges: tuple[tuple[int, int, F], ...]) -> None:
    state = State(n, edges)
    degree = [sum(x == z or y == z for x, y, _ in edges) for z in range(n)]
    d = max(degree)
    for w in (tuple(F(i + 1, i + 2) for i in range(n)),
              tuple(F(2) * basis(n, 0)[i] + F(1, 3) * basis(n, n - 1)[i] for i in range(n))):
        m = state.source(w)
        variance = state.moment(m, m)
        fourth = 3 * variance ** 2 - state.moment(m, m, m, m)
        h = tuple(state.moment(s, m) for s in state.spin)
        q = tuple(3 * hz * variance - state.moment(s, m, m, m)
                  for hz, s in zip(h, state.spin))
        equality("TI16_source_contraction", fourth, sum(wz * qz for wz, qz in zip(w, q)))
        nonnegative("TI16_deficit_lower_bound", fourth)
        nonnegative("TI16_deficit_upper_bound", 2 * variance ** 2 - fourth)
        allocated_total = F(0)
        uniform_total = F(0)
        totals = [sum(1 + (k + z) % 3 for k, (x, y, _) in enumerate(edges) if z in (x, y))
                  for z in range(n)]
        for k, (x, y, _) in enumerate(edges):
            deleted = State(n, edges[:k] + edges[k + 1:])
            loss = variance - deleted.moment(m, m)
            nonnegative("budget_deletion_loss", loss)
            bx = w[x] * F(1 + (k + x) % 3, totals[x])
            by = w[y] * F(1 + (k + y) % 3, totals[y])
            allocated_total += (bx * h[x] + by * h[y]) * loss
            uniform_total += (w[x] * h[x] + w[y] * h[y]) * loss
        nonnegative("TI17_nonuniform_incidence_budget", fourth / 3 - allocated_total)
        nonnegative("TI18_degree_budget", F(d, 3) * fourth - uniform_total)
        if uniform_total > 0:
            COUNTS["positive_budget_left_hand_side_case"] += 1


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    cases = fixtures()
    for _, n, edges in cases:
        check_updates(n, edges)
        check_budgets(n, edges)
    report = {
        "status": "PASS",
        "method": "independent complete spin enumeration with exact rational Gibbs weights",
        "fixtures": [{"name": name, "vertices": n, "interactions": len(edges)} for name, n, edges in cases],
        "checks": dict(sorted(COUNTS.items())),
        "strictly_positive_slacks": dict(sorted(STRICT.items())),
        "scope": "TI4, TI7-10, TI12-14, TI16-18 on the listed small finite fixtures only; no critical-limit claim",
        "source_cases": "rational weighted sources, three overlapping sources, repeated endpoint ports, isolated-site source, full positive source",
    }
    encoded = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
    if args.output:
        args.output.write_text(encoded, encoding="utf-8")
    print(encoded, end="")


if __name__ == "__main__":
    main()
