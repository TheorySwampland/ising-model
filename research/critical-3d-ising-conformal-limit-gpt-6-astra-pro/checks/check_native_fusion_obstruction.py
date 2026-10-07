#!/usr/bin/env python3
"""Exact finite-current certificates for two failed local fusion bounds.

Only the stronger conditional bound and intrinsic cover bound are refuted.
The general A <= 2 delta and retained-ratio local interface remain open.

All current multiplicities are summed by five joint support/parity states.
B2 and B4 are defined by connected-current sums, never by moment recurrences.
The Q law is obtained by a separate full-domain sum over ordered marked
source pairs, retaining each complete positive-support component. Its
normalizer is computed from that current sum, not supplied by a moment.
Independent spin enumeration then checks moments, source-pair normalizers,
complete-component factorization, and the physical fourth-defect identity.

Standard library only. Run with uv run --offline python <this file>.
The deterministic JSON output is relative to this file's research unit.
"""

from __future__ import annotations

import json
from collections import defaultdict
from dataclasses import dataclass
from fractions import Fraction
from itertools import product
from pathlib import Path


F = Fraction
ZERO = F(0)
ONE = F(1)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def equal(actual, expected, label: str) -> None:
    require(actual == expected, f"{label}: {actual!r} != {expected!r}")


def vertices(mask: int, size: int) -> list[int]:
    return [i for i in range(size) if mask & (1 << i)]


def subsets(mask: int) -> list[int]:
    result = [0]
    value = mask
    while value:
        result.append(value)
        value = (value - 1) & mask
    return sorted(result)


@dataclass(frozen=True)
class Model:
    name: str
    weights: tuple[Fraction, ...]
    edges: tuple[tuple[int, int, Fraction], ...]

    @property
    def size(self) -> int:
        return len(self.weights)

    @property
    def full(self) -> int:
        return (1 << self.size) - 1

    def induced_edges(self, mask: int):
        return [
            (u, v, t)
            for u, v, t in self.edges
            if mask & (1 << u) and mask & (1 << v)
        ]

    def validate(self) -> None:
        require(all(w >= 0 for w in self.weights), "negative source weight")
        require(any(w > 0 for w in self.weights), "zero full source")
        seen = set()
        for u, v, t in self.edges:
            require(0 <= u < v < self.size, "invalid edge endpoints")
            require((u, v) not in seen, "duplicate edge")
            require(0 <= t < 1, "coupling must be finite and ferromagnetic")
            seen.add((u, v))


def edge_states(t: Fraction):
    """(positive union support, first parity, second parity, raw weight)."""
    denominator = 1 - t * t
    return (
        (False, 0, 0, ONE),
        (True, 0, 0, t * t / denominator),
        (True, 1, 0, t / denominator),
        (True, 0, 1, t / denominator),
        (True, 1, 1, t * t / denominator),
    )


def current_sum(model: Model, mask: int) -> dict:
    """Direct all-multiplicity current oracle on one induced domain."""
    if not mask:
        return {
            "W": ONE, "B2": ZERO, "B4": ZERO,
            "component_raw": {}, "pair_raw": {},
            "source_raw": ZERO, "meeting_raw": ZERO,
        }
    sites = vertices(mask, model.size)
    edges = model.induced_edges(mask)
    marked_pairs = defaultdict(list)
    for a, b in product(sites, repeat=2):
        coefficient = model.weights[a] * model.weights[b]
        if coefficient:
            marked_pairs[(1 << a) ^ (1 << b)].append((a, b, coefficient))
    pair_mass = {
        parity: sum((entry[2] for entry in entries), ZERO)
        for parity, entries in marked_pairs.items()
    }
    W = B2 = B4 = meeting_raw = ZERO
    component_raw = defaultdict(F)
    pair_raw = defaultdict(F)
    for state_tuple in product(*(edge_states(t) for _, _, t in edges)):
        parity1 = parity2 = 0
        coefficient = ONE
        adjacency = {v: [] for v in sites}
        for (u, v, _), (present, odd1, odd2, weight) in zip(edges, state_tuple):
            coefficient *= weight
            if odd1:
                parity1 ^= (1 << u) | (1 << v)
            if odd2:
                parity2 ^= (1 << u) | (1 << v)
            if present:
                adjacency[u].append(v)
                adjacency[v].append(u)
        if not coefficient:
            continue
        component_of = {}
        for start in sites:
            if start in component_of:
                continue
            reached = {start}
            queue = [start]
            for u in queue:
                for v in adjacency[u]:
                    if v not in reached:
                        reached.add(v)
                        queue.append(v)
            component = sum(1 << v for v in reached)
            component_of.update({v: component for v in reached})
        connected = component_of[sites[0]] == mask
        if parity1 == parity2 == 0:
            W += coefficient
        first_pairs = marked_pairs.get(parity1, ())
        second_pairs = marked_pairs.get(parity2, ())
        if connected:
            if parity2 == 0:
                B2 += coefficient * pair_mass.get(parity1, ZERO)
            B4 += (
                coefficient
                * pair_mass.get(parity1, ZERO)
                * pair_mass.get(parity2, ZERO)
            )
        # This full-domain Q computation has no spanning-support restriction.
        if parity2 == 0:
            for a, b, source_weight in first_pairs:
                equal(component_of[a], component_of[b], "first source parity")
                raw = coefficient * source_weight
                component_raw[component_of[a]] += raw
                pair_raw[a, b] += raw
        # The physical meeting computation also permits exterior components.
        for a, b, source_weight1 in first_pairs:
            equal(component_of[a], component_of[b], "first marked component")
            for c, d, source_weight2 in second_pairs:
                equal(component_of[c], component_of[d], "second marked component")
                if component_of[a] == component_of[c]:
                    meeting_raw += coefficient * source_weight1 * source_weight2
    return {
        "W": W,
        "B2": B2,
        "B4": B4,
        "component_raw": dict(component_raw),
        "pair_raw": dict(pair_raw),
        "source_raw": sum(component_raw.values(), ZERO),
        "meeting_raw": meeting_raw,
    }


def spin_sum(model: Model, mask: int) -> dict:
    """Independent Ising spin oracle using rational tanh-polynomial weights."""
    sites = vertices(mask, model.size)
    edges = model.induced_edges(mask)
    partition = second = fourth = ZERO
    pair_raw = {(a, b): ZERO for a, b in product(sites, repeat=2)}
    for signs in product((-1, 1), repeat=len(sites)):
        sigma = dict(zip(sites, signs))
        coefficient = ONE
        for u, v, t in edges:
            coefficient *= 1 + t * sigma[u] * sigma[v]
        magnetization = sum(
            (model.weights[v] * sigma[v] for v in sites), ZERO
        )
        partition += coefficient
        second += coefficient * magnetization**2
        fourth += coefficient * magnetization**4
        for a, b in pair_raw:
            pair_raw[a, b] += coefficient * sigma[a] * sigma[b]
    V = second / partition
    M4 = fourth / partition
    hyperbolic_denominator = ONE
    for _, _, t in edges:
        hyperbolic_denominator *= 1 - t * t
    return {
        "W": (partition / (2 ** len(sites))) ** 2 / hyperbolic_denominator,
        "V": V,
        "M4": M4,
        "D": 3 * V * V - M4,
        "G": {pair: raw / partition for pair, raw in pair_raw.items()},
    }


def union_covers(model: Model, currents: dict, union: int) -> dict:
    """All nonzero ordered overlap covers, retaining the original ambient H."""
    W = lambda mask: currents[mask]["W"]
    B2 = lambda mask: currents[mask]["B2"]
    full = model.full
    rows = []
    by_size = {}
    for first, second in product(subsets(union), repeat=2):
        intersection = first & second
        activity_product = B2(first) * B2(second)
        if first | second != union or not intersection or not activity_product:
            continue
        ambient = (
            W(full ^ first) * W(full ^ second) / (W(full) * W(full ^ union))
        )
        intermediate = W(full ^ intersection) / W(full)
        intrinsic_ratio = 1 / W(intersection)
        require(
            ambient <= intermediate <= intrinsic_ratio,
            "two-step partition comparison in tested fixture",
        )
        intrinsic = activity_product * intrinsic_ratio
        retained = activity_product * ambient
        rows.append({
            "S": vertices(first, model.size),
            "T": vertices(second, model.size),
            "intersection": vertices(intersection, model.size),
            "B2_S": B2(first),
            "B2_T": B2(second),
            "W_intersection": W(intersection),
            "ambient_ratio": ambient,
            "intermediate_ratio": intermediate,
            "intrinsic_contribution": intrinsic,
            "retained_contribution": retained,
        })
        size = intersection.bit_count()
        if size not in by_size:
            by_size[size] = {"ordered_count": 0, "intrinsic": ZERO, "retained": ZERO}
        by_size[size]["ordered_count"] += 1
        by_size[size]["intrinsic"] += intrinsic
        by_size[size]["retained"] += retained
    return {
        "ordered_count": len(rows),
        "intrinsic": sum((row["intrinsic_contribution"] for row in rows), ZERO),
        "retained": sum((row["retained_contribution"] for row in rows), ZERO),
        "by_intersection_size": by_size,
        "ordered_covers": rows,
    }


def inspect_model(model: Model) -> dict:
    model.validate()
    masks = range(model.full + 1)
    currents = {mask: current_sum(model, mask) for mask in masks}
    spins = {mask: spin_sum(model, mask) for mask in masks}
    for mask in masks:
        current = currents[mask]
        spin = spins[mask]
        W = current["W"]
        equal(W, spin["W"], "current/spin W")
        equal(current["source_raw"] / W, spin["V"], "current/spin V")
        equal(2 * current["meeting_raw"] / W, spin["D"], "physical fourth defect")
        for (a, b), correlation in spin["G"].items():
            equal(
                current["pair_raw"].get((a, b), ZERO) / W,
                model.weights[a] * model.weights[b] * correlation,
                "ordered endpoint normalizer",
            )
        for component in subsets(mask):
            equal(
                current["component_raw"].get(component, ZERO),
                currents[component]["B2"] * currents[mask ^ component]["W"],
                "direct marked Q versus intrinsic component factorization",
            )
        equal(
            2 * sum(
                (currents[s]["B4"] * currents[mask ^ s]["W"] for s in subsets(mask)),
                ZERO,
            ) / W,
            spin["D"],
            "induced quartic activity formula versus independent spin defect",
        )
    full = model.full
    source_raw = currents[full]["source_raw"]
    q = {
        mask: currents[full]["component_raw"].get(mask, ZERO) / source_raw
        for mask in masks
    }
    equal(sum(q.values(), ZERO), ONE, "direct current Q total probability")
    V = spins[full]["V"]
    D = spins[full]["D"]
    delta = D / (2 * V * V)
    collision = sum(
        (q[s] * q[t] for s, t in product(masks, repeat=2) if s & t), ZERO
    )
    losses = {s: 1 - spins[full ^ s]["V"] / V for s in masks}
    hits = {s: sum((q[t] for t in masks if s & t), ZERO) for s in masks}
    equal(sum((q[s] * losses[s] for s in masks), ZERO), delta, "deletion identity")
    equal(sum((q[s] * hits[s] for s in masks), ZERO), collision, "collision average")
    covers = {u: union_covers(model, currents, u) for u in range(1, full + 1)}
    equal(
        sum(
            (currents[full ^ u]["W"] * covers[u]["retained"] for u in covers),
            ZERO,
        ) / currents[full]["W"],
        V * V * collision,
        "exact ambient union grouping",
    )
    require(delta <= collision <= 2 * delta, "factor-two check on finite forest fixture")
    max_t = max((t for _, _, t in model.edges), default=ZERO)
    require(collision <= (1 + max_t) * delta, "existing forest upper bound fixture")
    return {
        "model": model,
        "currents": currents,
        "spins": spins,
        "Q": q,
        "losses": losses,
        "hits": hits,
        "V": V,
        "D": D,
        "delta": delta,
        "A": collision,
        "covers": covers,
    }


def public_model_report(result: dict) -> dict:
    model = result["model"]
    return {
        "model": {
            "name": model.name,
            "vertices": list(range(model.size)),
            "edges": [{"u": u, "v": v, "tanh_K": t} for u, v, t in model.edges],
            "source_weights": list(model.weights),
            "joint_edge_state_assignments_on_full_graph": 5 ** len(model.edges),
            "spin_assignments_on_full_graph": 2 ** model.size,
        },
        "V": result["V"],
        "M4": result["spins"][model.full]["M4"],
        "D": result["D"],
        "delta": result["delta"],
        "A": result["A"],
        "V_squared_A": result["V"] ** 2 * result["A"],
        "original_factor_two_margin_D_minus_V_squared_A":
            result["D"] - result["V"] ** 2 * result["A"],
        "original_factor_two_violated_in_this_fixture": False,
        "direct_current_Q": [
            {
                "vertices": vertices(mask, model.size),
                "probability": probability,
                "variance_loss": result["losses"][mask],
                "independent_Q_hit_probability": result["hits"][mask],
            }
            for mask, probability in result["Q"].items()
            if mask
        ],
        "induced_activity_table": [
            {
                "vertices": vertices(mask, model.size),
                "W": current["W"],
                "B2": current["B2"],
                "B4": current["B4"],
                "independent_spin_V": result["spins"][mask]["V"],
                "independent_spin_D": result["spins"][mask]["D"],
            }
            for mask, current in result["currents"].items()
        ],
    }


def encode(value):
    if isinstance(value, Fraction):
        return str(value)
    if isinstance(value, dict):
        return {str(key): encode(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [encode(item) for item in value]
    return value


def main() -> None:
    edge = inspect_model(Model(
        "one_edge_t_half_source_1_6",
        (F(1), F(6)),
        ((0, 1, F(1, 2)),),
    ))
    equal(edge["V"], F(43), "one-edge V")
    equal(edge["Q"][1], F(3, 172), "one-edge singleton probability")
    equal(edge["losses"][1], F(7, 43), "one-edge conditional loss")
    equal(edge["hits"][1], F(16, 43), "one-edge conditional hit")
    conditional_margin = edge["hits"][1] - 2 * edge["losses"][1]
    equal(conditional_margin, F(2, 43), "conditional counterexample margin")
    for mask, p, q in ((1, F(1), F(6)), (2, F(6), F(1))):
        t = F(1, 2)
        equal(edge["Q"][mask], p * p * (1 - t * t) / edge["V"], "edge Q formula")
        equal(edge["losses"][mask], (p * p + 2 * t * p * q) / edge["V"], "edge loss formula")
        equal(edge["hits"][mask], (p + t * q) ** 2 / edge["V"], "edge hit formula")

    path = inspect_model(Model(
        "four_vertex_path_t_half_unit_source",
        (F(1), F(1), F(1), F(1)),
        ((0, 1, F(1, 2)), (1, 2, F(1, 2)), (2, 3, F(1, 2))),
    ))
    expected_activities = {
        1: (F(1), F(1)),
        2: (F(2), F(8)),
        3: (F(19, 9), F(181, 9)),
        4: (F(16, 9), F(280, 9)),
    }
    for mask, activity in path["currents"].items():
        sites = vertices(mask, 4)
        connected = bool(sites) and sites == list(range(sites[0], sites[-1] + 1))
        expected = expected_activities[len(sites)] if connected else (ZERO, ZERO)
        equal((activity["B2"], activity["B4"]), expected, "path activity table")
        equal(
            activity["W"],
            F(4, 3) ** len(path["model"].induced_edges(mask)),
            "path induced partition",
        )
    cover = path["covers"][15]
    equal(cover["ordered_count"], 25, "nonzero ordered cover count")
    expected_cover_groups = {
        1: (12, F(280, 9), F(113, 6)),
        2: (8, F(1225, 54), F(1417, 96)),
        3: (4, F(76, 9), F(19, 3)),
        4: (1, F(4, 3), F(4, 3)),
    }
    for size, expected in expected_cover_groups.items():
        group = cover["by_intersection_size"][size]
        equal(
            (group["ordered_count"], group["intrinsic"], group["retained"]),
            expected,
            f"intersection-size {size} cover contribution",
        )
    rhs = 2 * path["currents"][15]["B4"]
    equal(cover["intrinsic"], F(3433, 54), "intrinsic cover total")
    equal(rhs, F(560, 9), "quartic local capacity")
    equal(rhs - cover["intrinsic"], F(-73, 54), "intrinsic counterexample margin")
    equal(cover["retained"], F(3961, 96), "retained cover total")
    equal(rhs - cover["retained"], F(6037, 288), "retained local margin")
    equal(path["V"], F(33, 4), "path V")
    equal(path["spins"][15]["M4"], F(114), "path M4")
    equal(path["D"], F(1443, 16), "path D")
    equal(path["V"] ** 2 * path["A"], F(6309, 128), "path collision numerator")
    equal(path["D"] - path["V"] ** 2 * path["A"], F(5235, 128), "path factor-two margin")
    equal(path["delta"], F(481, 726), "path delta")
    equal(path["A"], F(701, 968), "path A")
    require(path["delta"] > F(1, 2), "path lies in trivial original factor-two regime")

    edge_report = public_model_report(edge)
    edge_report["conditional_obstruction"] = {
        "first_component": [0],
        "positive_first_component_probability": edge["Q"][1],
        "h_minus_2_loss": conditional_margin,
        "stronger_pointwise_bound_refuted": True,
    }
    path_report = public_model_report(path)
    path_report["full_union_cover_obstruction"] = {
        "union": [0, 1, 2, 3],
        "twice_B4": rhs,
        "intrinsic_margin_twice_B4_minus_I": rhs - cover["intrinsic"],
        "retained_margin_twice_B4_minus_Lambda": rhs - cover["retained"],
        "stronger_intrinsic_bound_refuted": True,
        "retained_local_interface_violated_for_this_union": False,
        "original_factor_two_trivial_because_delta_exceeds_half": True,
        **cover,
    }
    report = {
        "check": "native-fusion-obstruction",
        "schema_version": 1,
        "status": "passed",
        "arithmetic": "exact fractions.Fraction; all current multiplicities resummed",
        "method": [
            "Direct five-state current enumeration on every induced domain",
            "Direct full-domain ordered marked-source computation of Q",
            "Direct physical two-sourced-current meeting computation",
            "Independent spin enumeration for W, V, G, M4, and D",
            "Exact enumeration of all 25 nonzero ordered full-path covers",
        ],
        "scope": {
            "general_A_le_2_delta": "open; no proof or counterexample supplied",
            "general_retained_Lambda_le_2_B4": "open; no proof or counterexample supplied",
            "refuted_bounds": [
                "Uniform conditional h(S) <= 2 loss(S)",
                "Intrinsic cover sum I_U <= 2 B4(U)",
            ],
            "no_critical_lattice_or_scaling_limit_conclusion": True,
            "floating_probe_rerun": False,
        },
        "one_edge": edge_report,
        "four_vertex_path": path_report,
    }
    output = Path(__file__).resolve().parents[1] / "output" / "native-fusion-obstruction-checks.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(encode(report), indent=2, sort_keys=True) + "\n")
    print(json.dumps({
        "status": "passed",
        "output": "output/native-fusion-obstruction-checks.json",
        "conditional_h_minus_2_loss": str(conditional_margin),
        "intrinsic_fusion_margin": str(rhs - cover["intrinsic"]),
        "retained_fusion_margin": str(rhs - cover["retained"]),
        "original_path_factor_two_margin": str(path["D"] - path["V"] ** 2 * path["A"]),
        "nonzero_ordered_path_covers": cover["ordered_count"],
    }, sort_keys=True))


if __name__ == "__main__":
    main()
