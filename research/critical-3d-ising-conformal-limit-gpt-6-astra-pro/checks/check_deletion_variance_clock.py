#!/usr/bin/env python3
"""Independent exact spin/current audit of the genuine deletion clock.

No repository checker or proposed moment identity defines the transition law.
Run with ``uv run --offline python checks/check_deletion_variance_clock.py``.
The default reports go to the sibling output directory; --output changes the
JSON target and places the Markdown report beside it. All acceptance tests
use Fraction arithmetic; decimal values occur only in the human report.
"""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
import json
from pathlib import Path


PINNED_REF = "f245ef496b4de1c8fba44871c6b1f1f2afa9163c"


def bits(mask):
    return tuple(i for i in range(mask.bit_length()) if mask >> i & 1)


def submasks(mask):
    cur = mask
    while True:
        yield cur
        if not cur:
            return
        cur = (cur - 1) & mask


def fs(value):
    value = F(value)
    return str(value.numerator) if value.denominator == 1 else str(value)


class Audit:
    def __init__(self):
        self.counts = Counter()
        self.context = ""

    def check(self, category, condition, detail=""):
        self.counts[category] += 1
        if not condition:
            raise AssertionError(f"{self.context}: {category}: {detail}")

    def eq(self, category, actual, expected, detail=""):
        self.check(category, actual == expected,
                   f"{detail} actual={actual}, expected={expected}")


@dataclass(frozen=True)
class Fixture:
    name: str
    n: int
    edges: tuple  # (left vertex, right vertex, rational exp(K))
    w: tuple
    h: tuple


@dataclass(frozen=True)
class CurrentClass:
    boundary: int
    positive_support: int
    odd_support: int
    weight: F


@dataclass(frozen=True)
class Moments:
    V: F
    m4: F
    m6: F
    D: F
    T: F


class FiniteModel:
    def __init__(self, spec, audit):
        self.spec = spec
        self.audit = audit
        self.full = (1 << spec.n) - 1
        self.w = tuple(map(F, spec.w))
        self.h = tuple(map(F, spec.h))
        templates = ((1, 0, 1, 0), (0, 2, 1, 0),
                     (1, 1, 0, 2), (0, 1, 1, 1))
        self.mixed = tuple(tuple(map(F, row[:spec.n])) for row in templates)
        self.states = {}
        self.component_cache = {}
        for active in range(self.full + 1):
            self.states[active] = self.make_state(active)
        for active, state in self.states.items():
            state["Q"] = self.native_kernel(active)

    def components(self, active, support):
        key = active, support
        if key in self.component_cache:
            return self.component_cache[key]
        unseen = active
        out = {}
        while unseen:
            root = (unseen & -unseen).bit_length() - 1
            component = 1 << root
            while True:
                enlarged = component
                for e, (u, v, _) in enumerate(self.spec.edges):
                    if support >> e & 1 and component & ((1 << u) | (1 << v)):
                        enlarged |= (1 << u) | (1 << v)
                if enlarged == component:
                    break
                component = enlarged
            for vertex in bits(component):
                out[vertex] = component
            unseen &= ~component
        self.component_cache[key] = out
        return out

    def make_state(self, active):
        vertices = bits(active)
        edges = [(e, u, v, F(r)) for e, (u, v, r) in enumerate(self.spec.edges)
                 if active >> u & 1 and active >> v & 1]
        spin_rows = []
        partition = F(0)
        for signs in product((-1, 1), repeat=len(vertices)):
            spin = [0] * self.spec.n
            for i, s in zip(vertices, signs):
                spin[i] = s
            weight = F(1)
            for _, u, v, r in edges:
                weight *= r if spin[u] == spin[v] else 1 / r
            partition += weight
            spin_rows.append((tuple(spin), weight))

        def expect(fn):
            return sum((weight * fn(spin) for spin, weight in spin_rows), F(0)) / partition

        def moments(source):
            values = [(sum((source[i] * spin[i] for i in vertices), F(0)), weight)
                      for spin, weight in spin_rows]
            m2, m4, m6 = [sum((weight * value ** p for value, weight in values), F(0))
                          / partition for p in (2, 4, 6)]
            return Moments(m2, m4, m6, 3 * m2 ** 2 - m4,
                           m6 - 15 * m2 * m4 + 30 * m2 ** 3)

        G = {(u, v): expect(lambda spin, u=u, v=v: spin[u] * spin[v])
             for u in vertices for v in vertices}
        mixed_variables = [lambda spin, h=h: sum((h[i] * spin[i] for i in vertices), F(0))
                           for h in self.mixed]
        pair_mixed = {(i, j): expect(lambda spin, i=i, j=j:
                                    mixed_variables[i](spin) * mixed_variables[j](spin))
                      for i in range(4) for j in range(i + 1, 4)}
        fourth_mixed = expect(lambda spin: self.product_values(fn(spin) for fn in mixed_variables))
        Dmixed = (pair_mixed[0, 1] * pair_mixed[2, 3]
                  + pair_mixed[0, 2] * pair_mixed[1, 3]
                  + pair_mixed[0, 3] * pair_mixed[1, 2] - fourth_mixed)

        # These three classes sum *all* integer multiplicities exactly.
        edge_classes = [(F(1), (r + 1 / r) / 2 - 1, (r - 1 / r) / 2)
                        for _, _, _, r in edges]
        currents = []
        by_boundary = defaultdict(lambda: defaultdict(F))
        odd_by_boundary = defaultdict(lambda: defaultdict(F))
        Z = defaultdict(F)
        for classes in product((0, 1, 2), repeat=len(edges)):
            boundary = support = odd_support = 0
            weight = F(1)
            for (e, u, v, _), cls, class_weights in zip(edges, classes, edge_classes):
                weight *= class_weights[cls]
                if cls:
                    support |= 1 << e
                if cls == 2:
                    odd_support |= 1 << e
                    boundary ^= (1 << u) | (1 << v)
            if not weight:
                continue
            currents.append(CurrentClass(boundary, support, odd_support, weight))
            by_boundary[boundary][support] += weight
            odd_by_boundary[boundary][odd_support] += weight
            Z[boundary] += weight

        state = dict(active=active, spin_rows=spin_rows, spin_partition=partition,
                     G=G, w=moments(self.w), h=moments(self.h), Dmixed=Dmixed,
                     currents=currents, by_boundary=dict(by_boundary),
                     odd_by_boundary=dict(odd_by_boundary), Z=dict(Z), W=Z[0] ** 2)

        def activity_pair(left, right):
            coeff = defaultdict(F)
            for u in vertices:
                for v in vertices:
                    coeff[(1 << u) ^ (1 << v)] += left[u] * right[v]
            sums = defaultdict(F)
            for current in currents:
                sums[current.positive_support] += current.weight * coeff[current.boundary]
            return {support: weight for support, weight in sums.items() if weight}

        weighted_w = activity_pair(self.w, self.w)
        weighted_h = activity_pair(self.h, self.h)
        weighted_12 = activity_pair(self.mixed[0], self.mixed[1])
        weighted_34 = activity_pair(self.mixed[2], self.mixed[3])

        def connected_product(left, right):
            if not active:
                return F(0)
            root = vertices[0]
            return sum((p * q for s, p in left.items() for t, q in right.items()
                        if self.components(active, s | t)[root] == active), F(0))

        state["B2"] = connected_product(weighted_w, state["by_boundary"].get(0, {}))
        state["B4w"] = connected_product(weighted_w, weighted_w)
        state["B4h"] = connected_product(weighted_h, weighted_h)
        state["B4mixed"] = connected_product(weighted_12, weighted_34)
        return state

    @staticmethod
    def product_values(values):
        answer = F(1)
        for value in values:
            answer *= value
        return answer

    def native_kernel(self, active, odd_only=False):
        state = self.states[active]
        V = state["w"].V
        if not V:
            return {active: F(1)}
        classes = state["odd_by_boundary"] if odd_only else state["by_boundary"]
        vacuum = classes[0]
        Q = defaultdict(F)
        for u in bits(active):
            for v in bits(active):
                endpoint_probability = self.w[u] * self.w[v] * state["G"][u, v] / V
                if not endpoint_probability:
                    continue
                boundary = (1 << u) ^ (1 << v)
                sourced = classes[boundary]
                current_normalizer = state["Z"][boundary] * state["Z"][0]
                for support1, p1 in sourced.items():
                    for support2, p2 in vacuum.items():
                        component = self.components(active, support1 | support2)[u]
                        remainder = active & ~component
                        Q[remainder] += endpoint_probability * p1 * p2 / current_normalizer
        return dict(Q)

    def transition_stat(self, active):
        state = self.states[active]
        V = state["w"].V
        mean = sum((p * (V - self.states[b]["w"].V) for b, p in state["Q"].items()), F(0))
        second = sum((p * (V - self.states[b]["w"].V) ** 2
                      for b, p in state["Q"].items()), F(0))
        return mean, second, second - mean ** 2

    def paths(self, horizon):
        paths = [((self.full,), F(1))]
        for _ in range(horizon):
            paths = [(history + (b,), probability * p)
                     for history, probability in paths
                     for b, p in self.states[history[-1]]["Q"].items()]
        return paths

    def audit_states(self):
        a = self.audit
        rows = []
        for active, state in self.states.items():
            a.context = f"{self.spec.name}, induced={active:0{self.spec.n}b}"
            W = state["W"]
            V, D, T = state["w"].V, state["w"].D, state["w"].T
            a.eq("spin-current partition", state["spin_partition"],
                 (2 ** active.bit_count()) * state["Z"][0])
            for boundary in submasks(active):
                if boundary.bit_count() % 2:
                    continue
                numerator = sum((weight * self.product_values(spin[i] for i in bits(boundary))
                                 for spin, weight in state["spin_rows"]), F(0))
                spin_correlation = numerator / state["spin_partition"]
                a.eq("spin-current correlations", spin_correlation,
                     state["Z"].get(boundary, F(0)) / state["Z"][0], f"boundary={boundary}")
            a.check("nonnegative cumulants", V >= 0 and D >= 0 and T >= 0)
            a.check("Lee-Yang sixth bound", 3 * T ** 2 <= 100 * D ** 3)
            a.eq("native kernel normalization", sum(state["Q"].values(), F(0)), 1)
            a.check("native kernel positivity", all(p > 0 for p in state["Q"].values()))
            for b in submasks(active):
                a.check("induced variance monotonicity", 0 <= self.states[b]["w"].V <= V)
                if V and D:
                    p = self.states[b]["w"].D / D
                    t = 3 * T * V / (10 * D ** 2) * (1 - self.states[b]["w"].V / V)
                    # sqrt(p)+sqrt(t)>=1 is exactly equivalent to the g-bound.
                    ok = p >= 0 and t >= 0 and (p + t >= 1 or 4 * p * t >= (1 - p - t) ** 2)
                    a.check("peer magnetic comparison", ok, f"remainder={b}, p={p}, t={t}")
            total_b2 = sum((self.states[k]["B2"] * self.states[active ^ k]["W"]
                            for k in submasks(active) if k), F(0))
            a.eq("intrinsic B2 identity", total_b2, V * W)
            for source, field in (("w", "B4w"), ("h", "B4h"), ("mixed", "B4mixed")):
                observeD = state["Dmixed"] if source == "mixed" else state[source].D
                total_b4 = sum((self.states[s][field] * self.states[active ^ s]["W"]
                               for s in submasks(active) if s), F(0))
                a.eq("intrinsic B4 identity", 2 * total_b4, observeD * W, source)
                annealed = sum((p * (self.states[b]["Dmixed"] if source == "mixed"
                                     else self.states[b][source].D)
                                for b, p in state["Q"].items()), F(0))
                a.check("annealed supermartingale", 0 <= annealed <= observeD, source)
                if V:
                    exchanged = 2 * sum((self.states[s][field]
                                         * self.states[active ^ s]["w"].V
                                         * self.states[active ^ s]["W"]
                                         for s in submasks(active) if s), F(0)) / (V * W)
                    a.eq("B2/B4 exchange", annealed, exchanged, source)
            if not V:
                a.eq("extinction absorption", state["Q"], {active: F(1)})
                continue
            for k in submasks(active):
                if k:
                    factored = self.states[k]["B2"] * self.states[active ^ k]["W"] / (V * W)
                    a.eq("native versus intrinsic Q", state["Q"].get(active ^ k, F(0)), factored)
            loss1, loss2, conditional_var = self.transition_stat(active)
            nextD = sum((p * self.states[b]["w"].D for b, p in state["Q"].items()), F(0))
            a.eq("conditional drift", loss1, D / (2 * V))
            a.eq("sixth exact balance", T, 12 * V * loss2 + 2 * V * (D - nextD))
            a.check("sixth squared-loss bound", 12 * V * loss2 <= T)
            a.check("squared-loss versus drift", 27 * loss2 ** 2 <= 25 * D * loss1 ** 2)
            a.check("conditional bracket bound", 108 * V ** 2 * conditional_var ** 2 <= 25 * D ** 3)
            a.check("conditional variance nonnegative", conditional_var >= 0)
            rows.append(dict(active=active, V=fs(V), D=fs(D), T=fs(T),
                             kernel={str(b): fs(p) for b, p in sorted(state["Q"].items())},
                             drift=fs(loss1), loss_second=fs(loss2),
                             conditional_variance=fs(conditional_var)))
        return rows

    def audit_paths(self):
        a = self.audit
        initial = self.states[self.full]["w"]
        V, D, T = initial.V, initial.D, initial.T
        delta = D / (2 * V ** 2)
        magnetic_a = 3 * T * V / (10 * D ** 2)
        stats = {active: self.transition_stat(active) for active in self.states}
        summaries = []
        stopping_checks = 0
        crossing_witness = None
        for horizon in range(self.spec.n + 2):
            paths = self.paths(horizon)
            a.context = f"{self.spec.name}, horizon={horizon}"
            a.eq("path probability", sum((p for _, p in paths), F(0)), 1)
            B = min(F(1), 2 * horizon * delta)
            expected_loss = sum((p * (1 - self.states[history[-1]]["w"].V / V)
                                 for history, p in paths), F(0))
            a.check("peer mean loss budget", expected_loss <= B)

            # Several adapted rules, including one using the first deleted label.
            stop_rules = [lambda history, j: False]
            for q in (F(0), F(1, 4), F(1, 2), F(3, 4)):
                stop_rules.append(lambda history, j, q=q:
                                  self.states[history[j]]["w"].D <= q ** 2 * D)
                probability = sum((p for history, p in paths
                                   if any(self.states[b]["w"].D <= q ** 2 * D for b in history)), F(0))
                a.check("peer relative downside", probability * (1 - q) ** 2 <= magnetic_a * B)
            for epsilon in (F(1, 4), F(1, 2), F(3, 4)):
                stop_rules.append(lambda history, j, epsilon=epsilon:
                                  abs(self.states[history[j]]["w"].D / D - 1) >= epsilon)
                probability = sum((p for history, p in paths
                                   if any(abs(self.states[b]["w"].D / D - 1) >= epsilon
                                          for b in history)), F(0))
                a.check("peer relative maximal probability",
                        probability ** 2 * epsilon ** 2 <= 16 * magnetic_a * B)
            stop_rules.append(lambda history, j: j > 0 and (history[0] ^ history[1]) & 1 and j >= 2)
            for rule in stop_rules:
                stopped = []
                for history, p in paths:
                    tau = next((j for j in range(horizon + 1) if rule(history, j)), horizon)
                    stopped.append((history[tau], p))
                ED = sum((p * self.states[b]["w"].D for b, p in stopped), F(0))
                Eabs = sum((p * abs(self.states[b]["w"].D / D - 1) for b, p in stopped), F(0))
                a.check("peer optional supermartingale", ED <= D)
                a.check("peer optional relative L1", Eabs ** 2 <= 16 * magnetic_a * B)
                stopping_checks += 1

            for v in (F(1, 4), F(2, 3), F(9, 10)):
                for upper_M in (F(1), F(3, 2), F(3)):
                    a.context = f"{self.spec.name}, m={horizon}, v={v}, M={upper_M}"
                    enriched = []
                    omitted_crossing_mean = F(0)
                    crossing_probability = F(0)
                    for history, probability in paths:
                        stop = next((j for j, b in enumerate(history)
                                     if self.states[b]["w"].V < v * V
                                     or self.states[b]["w"].D > upper_M * D), horizon + 1)
                        martingales, brackets, active_D = [F(0)], [F(0)], [F(0)]
                        drift_sum = bracket_sum = source_mass = F(0)
                        for k in range(1, horizon + 1):
                            j = k - 1
                            if j < stop:
                                b = history[j]
                                mean, second, variance = stats[b]
                                current = self.states[b]["w"]
                                drift_sum += current.D / (2 * V * current.V) if current.V else F(0)
                                bracket_sum += variance / V ** 2
                                source_mass += self.states[b]["w"].D
                            time_index = min(k, stop)
                            loss = 1 - self.states[history[time_index]]["w"].V / V
                            martingales.append(loss - drift_sum)
                            brackets.append(bracket_sum)
                            active_D.append(source_mass)
                        if 1 <= stop <= horizon:
                            before = history[stop - 1]
                            after = history[stop]
                            if self.states[after]["w"].V < v * V:
                                crossing_probability += probability
                                omitted_crossing_mean += probability * stats[before][0] / V
                                a.check("crossing last step included",
                                        self.states[before]["w"].V >= v * V)
                        enriched.append((history, probability, martingales, brackets, active_D))

                    for k in range(horizon + 1):
                        EM = sum((p * ms[k] for _, p, ms, _, _ in enriched), F(0))
                        EM2 = sum((p * ms[k] ** 2 for _, p, ms, _, _ in enriched), F(0))
                        Ebracket = sum((p * bs[k] for _, p, _, bs, _ in enriched), F(0))
                        active_mass = sum((p * ds[k] for _, p, _, _, ds in enriched), F(0))
                        a.eq("stopped clock mean", EM, 0)
                        a.eq("predictable bracket identity", EM2, Ebracket)
                        a.check("stopped source mass", active_mass <= k * D)
                        a.check("bracket mass intermediate bound",
                                Ebracket ** 2 * 108 * v ** 2 * V ** 6
                                <= 25 * upper_M * D * active_mass ** 2)
                        # C=5 sqrt(2)/(3 sqrt(3)); square nonnegative sides only.
                        a.check("stopped clock L2 bound",
                                EM2 ** 2 <= F(50, 27) * upper_M / v ** 2 * k ** 2 * delta ** 3)

                    for eta in (F(1, 10), F(1, 3), F(1, 2)):
                        tail = sum((p for _, p, ms, _, _ in enriched if max(map(abs, ms)) >= eta), F(0))
                        EM2 = sum((p * ms[-1] ** 2 for _, p, ms, _, _ in enriched), F(0))
                        a.check("clock Doob maximal concentration", tail * eta ** 2 <= EM2)
                        stopped_mean = stopped_square = stopped_bracket = F(0)
                        for _, p, ms, bs, _ in enriched:
                            tau = next((k for k, value in enumerate(ms) if abs(value) >= eta), horizon)
                            stopped_mean += p * ms[tau]
                            stopped_square += p * ms[tau] ** 2
                            stopped_bracket += p * bs[tau]
                        a.eq("clock optional mean", stopped_mean, 0)
                        a.eq("clock optional bracket", stopped_square, stopped_bracket)
                        stopping_checks += 1

                    if crossing_probability and not crossing_witness:
                        a.check("negative control omitted crossing", omitted_crossing_mean > 0)
                        crossing_witness = dict(horizon=horizon, v=fs(v), M=fs(upper_M),
                                                crossing_probability=fs(crossing_probability),
                                                incorrect_clock_mean=fs(omitted_crossing_mean))
                    if horizon == self.spec.n and v == F(2, 3) and upper_M == F(3, 2):
                        EM2 = sum((p * ms[-1] ** 2 for _, p, ms, _, _ in enriched), F(0))
                        summaries.append(dict(horizon=horizon, paths=len(paths), v=fs(v), M=fs(upper_M),
                                              expected_clock_bracket=fs(EM2),
                                              expected_loss=fs(expected_loss)))
        return dict(delta=fs(delta), magnetic_a=fs(magnetic_a),
                    stopping_rule_instances=stopping_checks, clock_samples=summaries,
                    crossing_negative_control=crossing_witness)

    def audit_full_lifecycle_clock(self):
        """Main new audit: no lower-variance cutoff, including inverse clocks."""
        audit = self.audit
        initial = self.states[self.full]["w"]
        V, D = initial.V, initial.D
        delta = D / (2 * V ** 2)
        lifetime_bound = sum(weight > 0 for weight in self.w)
        stats = {active: self.transition_stat(active) for active in self.states}
        report = {"positive_source_count": lifetime_bound, "lifetime_samples": [],
                  "direct_lifetime_sample": None, "direct_lifetime_events": [],
                  "inverse_clock_terminal_below_one": False,
                  "inverse_clock_terminal_above_one": False}

        def inverse_clock_sup(history, ells, clocks):
            extinction = next(j for j, b in enumerate(history) if not self.states[b]["w"].V)
            values = [F(0)]
            # On (C_(j-1), C_j], rho(t)=j. Both endpoint limits determine
            # the exact supremum; the left limit need not be attained.
            for j in range(1, extinction + 1):
                left, right = clocks[j - 1], min(F(1), clocks[j])
                if left < 1 and right > left:
                    values.extend((abs(ells[j] - left), abs(ells[j] - right)))
            if clocks[extinction] < 1:
                # Extinction is used when the clock never reaches t.
                values.append(1 - clocks[extinction])
            return max(values), clocks[extinction]

        for horizon in range(lifetime_bound + 1):
            paths = self.paths(horizon)
            B = min(F(1), 2 * horizon * delta)
            enriched = []
            for history, probability in paths:
                ells = [1 - self.states[b]["w"].V / V for b in history]
                clocks, martingales, brackets, real_qv, drift_qv = [[F(0)] for _ in range(5)]
                drifts, jumps = [], []
                for j, b in enumerate(history[:-1]):
                    current = self.states[b]["w"]
                    drift = current.D / (2 * V * current.V) if current.V else F(0)
                    jump = ells[j + 1] - ells[j]
                    audit.context = f"{self.spec.name}, full clock, state={b}"
                    audit.check("predictable drift square bound", 2 * V ** 2 * drift ** 2 <= current.D)
                    audit.check("nonnegative actual jump", jump >= 0)
                    drifts.append(drift)
                    jumps.append(jump)
                    clocks.append(clocks[-1] + drift)
                    martingales.append(ells[j + 1] - clocks[-1])
                    brackets.append(brackets[-1] + stats[b][2] / V ** 2)
                    real_qv.append(real_qv[-1] + jump ** 2)
                    drift_qv.append(drift_qv[-1] + drift ** 2)
                inverse_error = None
                if horizon == lifetime_bound:
                    audit.check("source-count lifetime bound", self.states[history[-1]]["w"].V == 0)
                    inverse_error, terminal_clock = inverse_clock_sup(history, ells, clocks)
                    report["inverse_clock_terminal_below_one"] |= terminal_clock < 1
                    report["inverse_clock_terminal_above_one"] |= terminal_clock > 1
                    audit.check("inverse clock uniform deterministic bound",
                                inverse_error <= max(map(abs, martingales)) + max(drifts, default=F(0)))
                enriched.append(dict(history=history, p=probability, ell=ells, clock=clocks,
                                     mart=martingales, bracket=brackets, real_qv=real_qv,
                                     drift_qv=drift_qv, drifts=drifts, jumps=jumps,
                                     inverse_error=inverse_error))
            audit.context = f"{self.spec.name}, full clock, horizon={horizon}"
            Eell = sum((row["p"] * row["ell"][-1] for row in enriched), F(0))
            Eclock = sum((row["p"] * row["clock"][-1] for row in enriched), F(0))
            EM2 = sum((row["p"] * row["mart"][-1] ** 2 for row in enriched), F(0))
            Ebracket = sum((row["p"] * row["bracket"][-1] for row in enriched), F(0))
            Ereal_qv = sum((row["p"] * row["real_qv"][-1] for row in enriched), F(0))
            Edrift_qv = sum((row["p"] * row["drift_qv"][-1] for row in enriched), F(0))
            # Pull sqrt(D_j) through conditional expectation by comparing the
            # exact rational coefficient of each distinct radical sqrt(d).
            conditional_coefficients = defaultdict(F)
            actual_coefficients = defaultdict(F)
            maximum_law = defaultdict(F)
            maximum_loss_law = defaultdict(F)
            for row in enriched:
                maximum_D = max(self.states[b]["w"].D for b in row["history"])
                maximum_law[maximum_D] += row["p"]
                maximum_loss_law[maximum_D] += row["p"] * row["ell"][-1]
                for j, b in enumerate(row["history"][:-1]):
                    d = self.states[b]["w"].D
                    conditional_coefficients[d] += row["p"] * stats[b][0] / V
                    actual_coefficients[d] += row["p"] * row["jumps"][j]
            audit.eq("radical-grouped conditional sum identity",
                     dict(conditional_coefficients), dict(actual_coefficients))
            # Every weighted layer-cake tail is constant between these finite
            # rational levels. Checking its value at each right endpoint
            # certifies the entire bound E[ell 1_{sqrt(H)>t}] <= min(Eell,D/t^2).
            for level in sorted(maximum_law):
                probability = sum((p for h, p in maximum_law.items() if h >= level), F(0))
                weighted_probability = sum((p for h, p in maximum_loss_law.items() if h >= level), F(0))
                audit.check("full maximum Ville tail nodes", level * probability <= D)
                audit.check("weighted layer-cake tail nodes", weighted_probability <= Eell
                            and level * weighted_probability <= D)
            audit.eq("lifecycle clock mean", Eclock, Eell)
            audit.eq("lifecycle bracket identity", EM2, Ebracket)
            audit.eq("real and predictable quadratic variation", Ereal_qv, Ebracket + Edrift_qv)
            audit.check("lifecycle mean loss budget", Eell <= B)
            # Stronger unstopped bound obtained independently during this audit:
            # layer-cake + Ville gives E[ell_m sqrt(max D)] <= 2 sqrt(D Eell_m).
            audit.check("unstopped square-loss weighted budget", 27 * Ereal_qv ** 2 <= 200 * delta * Eell)
            audit.check("unstopped clock weighted L2 budget", 27 * EM2 ** 2 <= 200 * delta * Eell)
            audit.check("unstopped clock coarse L2 budget", 27 * EM2 ** 2 <= 200 * delta * B)
            if horizon == lifetime_bound:
                report["direct_lifetime_sample"] = dict(
                    horizon=horizon, paths=len(paths), expected_loss=fs(Eell),
                    expected_clock=fs(Eclock), expected_bracket=fs(Ebracket),
                    expected_real_quadratic_variation=fs(Ereal_qv),
                    expected_drift_quadratic_variation=fs(Edrift_qv))

            for upper_M in (F(1), F(3, 2), F(3), F(10)):
                stopped = []
                Dtail = F(0)
                for row in enriched:
                    tau = next((j for j, b in enumerate(row["history"])
                                if self.states[b]["w"].D > upper_M * D), horizon + 1)
                    Dtail += row["p"] * (tau <= horizon)
                    stopped.append((row, min(tau, horizon)))
                Eell_stop = sum((row["p"] * row["ell"][tau] for row, tau in stopped), F(0))
                Eclock_stop = sum((row["p"] * row["clock"][tau] for row, tau in stopped), F(0))
                EM2_stop = sum((row["p"] * row["mart"][tau] ** 2 for row, tau in stopped), F(0))
                Ebracket_stop = sum((row["p"] * row["bracket"][tau] for row, tau in stopped), F(0))
                Ereal_stop = sum((row["p"] * row["real_qv"][tau] for row, tau in stopped), F(0))
                Edrift_stop = sum((row["p"] * row["drift_qv"][tau] for row, tau in stopped), F(0))
                ED_stop = sum((row["p"] * self.states[row["history"][tau]]["w"].D
                               for row, tau in stopped), F(0))
                audit.eq("D-stopped clock mean", Eclock_stop, Eell_stop)
                audit.eq("D-stopped bracket identity", EM2_stop, Ebracket_stop)
                audit.eq("D-stopped real quadratic variation", Ereal_stop, Ebracket_stop + Edrift_stop)
                audit.check("D-stopped optional supermartingale", ED_stop <= D)
                audit.check("D stopping tail", upper_M * Dtail <= 1)
                audit.check("D-stopped mean loss budget", Eell_stop <= B)
                audit.check("lifecycle square-loss budget",
                            27 * Ereal_stop ** 2 <= 50 * upper_M * delta * Eell_stop ** 2)
                audit.check("lifecycle clock L2 budget",
                            27 * EM2_stop ** 2 <= 50 * upper_M * delta * Eell_stop ** 2)
                audit.check("lifecycle clock coarse L2 budget",
                            27 * EM2_stop ** 2 <= 50 * upper_M * delta * B ** 2)

                for epsilon in (F(1, 10), F(1, 3), F(2, 3), F(9, 10)):
                    error_tail = sum((row["p"] for row in enriched
                                      if max(map(abs, row["mart"])) >= epsilon), F(0))
                    jump_tail = sum((row["p"] for row in enriched
                                     if max(row["jumps"], default=F(0)) >= epsilon), F(0))
                    for label, tail, second in (("error", error_tail, EM2_stop),
                                                ("jump", jump_tail, Ereal_stop)):
                        audit.check(f"lifecycle {label} exact tail decomposition",
                                    tail * epsilon ** 2 <= Dtail * epsilon ** 2 + second)
                        remainder = max(F(0), tail - 1 / upper_M)
                        audit.check(f"lifecycle {label} unoptimized tail bound",
                                    27 * remainder ** 2 * epsilon ** 4
                                    <= 50 * upper_M * delta * B ** 2)

                if horizon == lifetime_bound and upper_M == F(3, 2):
                    report["lifetime_samples"].append(dict(horizon=horizon, paths=len(paths), M=fs(upper_M),
                                                          expected_loss=fs(Eell_stop),
                                                          expected_clock=fs(Eclock_stop),
                                                          expected_bracket=fs(Ebracket_stop),
                                                          expected_real_quadratic_variation=fs(Ereal_stop),
                                                          expected_drift_quadratic_variation=fs(Edrift_stop)))

            for epsilon in (F(1, 10), F(1, 3), F(2, 3), F(9, 10)):
                error_tail = sum((row["p"] for row in enriched
                                  if max(map(abs, row["mart"])) >= epsilon), F(0))
                jump_tail = sum((row["p"] for row in enriched
                                 if max(row["jumps"], default=F(0)) >= epsilon), F(0))
                drift_tail = sum((row["p"] for row in enriched
                                  if max(row["drifts"], default=F(0)) >= epsilon), F(0))
                audit.check("lifecycle predictable maximum tail", drift_tail * epsilon ** 2 <= delta)
                for label, tail in (("error", error_tail), ("jump", jump_tail)):
                    audit.check(f"lifecycle {label} optimized cubic bound",
                                2 * tail ** 3 * epsilon ** 4 <= 25 * delta * B ** 2)
                    exact_second = EM2 if label == "error" else Ereal_qv
                    audit.check(f"unstopped {label} exact tail bound", tail * epsilon ** 2 <= exact_second)
                    audit.check(f"unstopped {label} square-root tail bound",
                                27 * tail ** 2 * epsilon ** 4 <= 200 * delta * B)
                if horizon == lifetime_bound:
                    audit.check("lifecycle jump non-Gaussianity criterion",
                                2 * epsilon ** 4 * jump_tail ** 3 <= 25 * delta)
                    audit.check("stronger lifecycle jump criterion",
                                27 * epsilon ** 4 * jump_tail ** 2 <= 200 * delta)
                    inverse_tail = sum((row["p"] for row in enriched
                                        if row["inverse_error"] >= epsilon), F(0))
                    half_error_tail = sum((row["p"] for row in enriched
                                           if max(map(abs, row["mart"])) >= epsilon / 2), F(0))
                    half_drift_tail = sum((row["p"] for row in enriched
                                           if max(row["drifts"], default=F(0)) >= epsilon / 2), F(0))
                    audit.check("inverse clock event inclusion", inverse_tail <= half_error_tail + half_drift_tail)
                    report["direct_lifetime_events"].append(dict(
                        epsilon=fs(epsilon), clock_error_tail=fs(error_tail), actual_jump_tail=fs(jump_tail),
                        predictable_drift_tail=fs(drift_tail), inverse_clock_tail=fs(inverse_tail)))
        return report


def heavy_source_calibration(audit):
    rows = []
    for k in (2, 3, 5, 8, 16, 32):
        horizon = k
        unit_count = k ** 3
        V = F(k ** 2 + unit_count)
        D = F(2 * (k ** 4 + unit_count))
        T = F(16 * (k ** 6 + unit_count))
        delta = D / (2 * V ** 2)
        audit.context = f"independent heavy source k={k}"
        audit.eq("heavy source exact delta", delta, F(1, k * (k + 1)))
        magnetic_a = 3 * T * V / (10 * D ** 2)
        audit.eq("heavy source magnetic coefficient", magnetic_a, F(6, 5) * (k - 1 + F(1, k)))
        # No edges: the only integer current is empty. Repeated roots are
        # sampled with their squared source weights. Keep a two-type exact DP.
        states = {(True, unit_count): F(1)}
        for _ in range(horizon):
            nxt = defaultdict(F)
            for (heavy_alive, light_left), probability in states.items():
                total = (k ** 2 if heavy_alive else 0) + light_left
                if heavy_alive:
                    nxt[False, light_left] += probability * F(k ** 2, total)
                if light_left:
                    nxt[heavy_alive, light_left - 1] += probability * F(light_left, total)
                if not total:
                    nxt[heavy_alive, light_left] += probability
            states = dict(nxt)
        survival = sum((p for (alive, _), p in states.items() if alive), F(0))
        product_survival = FiniteModel.product_values(F(unit_count - j, unit_count + k ** 2 - j)
                                                       for j in range(horizon))
        audit.eq("heavy source current DP", survival, product_survival)
        tail = sum((p for (alive, left), p in states.items()
                    if abs(F(2 * ((k ** 4 if alive else 0) + left), 1) / D - 1) >= F(1, 2)), F(0))
        audit.eq("heavy source half-defect tail", tail, 1 - survival)
        rows.append(dict(k=k, horizon=horizon, delta=fs(delta),
                         m_delta=fs(horizon * delta),
                         m_sqrt_delta_squared=fs(horizon ** 2 * delta),
                         heavy_hit_probability=fs(1 - survival),
                         heavy_hit_decimal=round(float(1 - survival), 9)))
    return rows


def fixtures():
    return (
        Fixture("one marked spin", 1, (), (F(3, 2),), (2,)),
        Fixture("one unequal weighted edge", 2, ((0, 1, F(3, 2)),), (1, 2), (0, F(3, 2))),
        Fixture("unequal chain, zero deletion coordinate", 3,
                ((0, 1, F(3, 2)), (1, 2, F(5, 4))),
                (1, 0, 2), (0, F(3, 2), F(1, 2))),
        Fixture("unequal triangle", 3,
                ((0, 1, F(2)), (1, 2, F(3, 2)), (2, 0, F(5, 4))),
                (1, 2, F(1, 2)), (2, 0, 3)),
        Fixture("unequal four-cycle", 4,
                ((0, 1, F(3, 2)), (1, 2, F(4, 3)),
                 (2, 3, F(5, 4)), (3, 0, F(7, 6))),
                (1, 0, 2, F(1, 3)), (0, 3, 1, 0)),
        Fixture("disconnected, observing source survives extinction", 4,
                ((0, 1, F(5, 3)), (2, 3, F(7, 5))),
                (1, 2, 0, 0), (0, 1, 3, 2)),
        Fixture("unequal complete four-vertex graph", 4,
                ((0, 1, F(3, 2)), (0, 2, F(5, 4)), (0, 3, F(7, 6)),
                 (1, 2, F(4, 3)), (1, 3, F(6, 5)), (2, 3, F(8, 7))),
                (1, F(1, 2), 2, F(3, 2)), (0, 1, 3, 2)),
    )


def write_report(report, json_path):
    json_path = json_path.resolve()
    json_path.parent.mkdir(parents=True, exist_ok=True)
    json_path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    md_path = json_path.with_suffix(".md")
    lines = [
        "# Independent exact audit: actual random-current deletion clock", "",
        "Status: **PASS**. This is finite computational evidence, not a proof of the all-size theorem.", "",
        f"Peer baseline inspected at `{PINNED_REF}`. Script SHA-256: `{report['script_sha256']}`.", "",
        "## Independent construction", "",
        "The checker imports no repository checker. It constructs each genuine induced Gibbs model by enumerating its spins with Boltzmann weight `product r_e^(sigma_u sigma_v)`, where `r_e=exp(K_e)` is a positive rational at least one. The second, fourth and sixth moments, covariance entries, and a mixed four-source cumulant are computed directly from those spin probabilities.", "",
        "A separate current enumeration sums every integer multiplicity exactly into zero, positive-even and odd classes with weights `1`, `(r+1/r)/2-1`, `(r-1/r)/2`. No current cutoff is present. Ordered endpoints use the defining `w_u w_v G_uv/V` law; independent source and vacuum currents are normalized by their separately enumerated current partitions. The deleted set is the complete positive-support union component containing the marked first endpoint. Repeated endpoints keep their marked isolated root. The subsequent graph retains the original induced couplings and restricted weights.", "",
        "The B2 and B4 activities are independently enumerated on each intrinsic induced set through connected unions. They are not defined from V, D, a moment identity, or the sampled kernel. The factorization and exchange formulas are then compared with the native kernel and independently computed spin moments.", "",
        "## Scope and principal checks", "",
        f"Seven fixtures on 1–4 vertices cover a singleton, an edge, an unequal chain, a triangle, a four-cycle, a disconnected graph, and a complete four-vertex graph. All {report['induced_states']} induced states are checked. Deletion and observing weights differ, with zeros in both, and the disconnected fixture retains an observing source after deletion-source extinction.", "",
        "For every native one-step transition the audit checks the exact drift `E Delta = D/(2V)`, exact sixth balance `T = 12 V E Delta^2 + 2 V (D-E D_next)`, nonnegative supermartingale contraction, the sixth squared-loss bound, and the Lee–Yang scalar bound. It also compares all even-boundary spin/current correlations and the mixed nonnegative four-source B2/B4 exchange.", "",
        "### Main result under audit: the complete deletion lifetime", "",
        "The main clock audit has no stopping cutoff. At every enumerated history it separately accumulates the actual squared jumps, the predictable conditional variances, and the squared predictable drifts. Exact expectations satisfy `E clock_m = E ell_m`, `E mart_m^2 = E bracket_m`, and `E real_QV_m = E bracket_m + E drift_QV_m`.", "",
        "The local comparison `E Delta_j^2 <= [5/(3 sqrt(3))] sqrt(D_j) E Delta_j` is checked independently against native transitions. The conditional-expectation identity after weighting by sqrt(D_j) is checked by grouping each distinct D_j and comparing its exact rational coefficient on the conditional and realized sides. For `H=max_(j<=m) D_j`, the entire weighted layer-cake tail bound `E[ell_m 1_(sqrt(H)>t)] <= min(E ell_m,D_0/t^2)` is certified at every support jump of the finite H distribution; between jumps the tail is constant and the reciprocal bound is decreasing.", "",
        "This gives the stronger direct, unstopped estimate `E real_QV_m <= 2 c0 sqrt(delta E ell_m) <= 2 c0 sqrt(delta B_m)`, with `c0=5 sqrt(2)/(3 sqrt(3))` and `B_m=min(1,2m delta)`. The same bound holds for the bracket expectation and martingale second moment. Each concrete consequence is compared by exact rational squaring, e.g. `27 (E real_QV_m)^2 <= 200 delta E ell_m`. Native whole-history error and actual jump probabilities are checked against their exact Doob/Markov bounds and `P <= min(1,2 c0 sqrt(delta B_m)/epsilon^2)`.", "",
        "Every path is followed to the deterministic bound given by the number of positive source coordinates. The source is then extinct. The main complete-lifetime jump criterion is `delta >= (27/200) epsilon^4 p^2`. The audit also checks the predictable drift maximum bound `P(max a_j >= epsilon)<=delta/epsilon^2`. It computes the exact supremum of the inverse-clock error over all real `0<=t<=1`, including left endpoint limits and extinction before the clock reaches t. The deterministic comparison `sup_t |ell_(rho(t))-t| <= max_j |mart_j| + max_j a_j` and its event inclusion are checked path by path.", "",
        "### Alternative regression: an upper fourth-defect stop", "",
        "The earlier upper-stop route is preserved as a separate regression. For `tau_M = first j with D_j > M D_0`, the checker tests the sharper intermediate stopped budget `E real_QV_stop <= c0 sqrt(M delta) E ell_stop`, all optional mean/bracket identities, the tail `P(tau_M<=m)<=1/M`, the unoptimized tail decomposition, and the optimized cubic bound `P <= min(1,[25 delta B_m^2/(2 epsilon^4)]^(1/3))`. The cubic jump criterion is superseded here by the stronger direct square-root tail and quadratic probability criterion.", "",
        "### Secondary regression: a lower variance cutoff", "",
        "For every enumerated history at horizons 0 through n+1, and each v in {1/4,2/3,9/10} and M in {1,3/2,3}, define sigma as the first j with `V_j < v V_0` or `D_j > M D_0`. The stopped clock is `L_k = 1-V_(k wedge sigma)/V_0 - sum_(j<k wedge sigma) D_j/(2 V_0 V_j)`. The step crossing the lower variance threshold is included. The exact predictable bracket sums the native conditional variance of Delta divided by `V_0^2`.", "",
        "The audit checks `E L_k=0`, `E L_k^2=E bracket_k`, the intermediate bracket estimate using the expected stopped sum of D_j, and `E L_k^2 <= [5 sqrt(2)/(3 sqrt(3))] sqrt(M)/v * k delta^(3/2)`. Square-root comparisons are squared only after nonnegativity is established. It also checks actual maximal-event probabilities against the Doob L2 bound, and optional mean/bracket identities at adapted clock hitting times. These are finite exact path probabilities, not Monte Carlo estimates.", "",
        "The peer relative-D magnetic comparison, optional L1, downside and maximal-event bounds are retained as prerequisite regressions. They are already peer results, not claimed as new findings here. The heavy-source independent-spin example is evaluated separately by exact two-type current deletion and an independent product survival formula.", "",
        "## Negative controls", "",
        "An odd-support-only deletion kernel differs from the native full-support kernel on the edge fixture, so positive even currents are observably active in this audit. Deliberately omitting the step that crosses the variance threshold makes the supposed centered clock have strictly positive mean; the report records an exact witness for each fixture.", "",
        "## Counts", "", "| Check category | Exact comparisons |", "|---|---:|",
    ]
    lines.extend(f"| {key} | {value} |" for key, value in sorted(report["checks"].items()))
    lines += ["", "## Complete-lifetime clock samples", "",
              "| Fixture | Lifetime bound | Histories | Expected bracket | Expected actual squared jumps |",
              "|---|---:|---:|---:|---:|"]
    for fixture in report["fixtures"]:
        row = fixture["lifecycle_audit"]["direct_lifetime_sample"]
        lines.append(f"| {fixture['name']} | {row['horizon']} | {row['paths']} | {float(F(row['expected_bracket'])):.12g} | {float(F(row['expected_real_quadratic_variation'])):.12g} |")
    lines += ["", "These displayed decimals are only for readability; the checker compares exact fractions. Complete-lifetime expected loss and expected clock are both exactly one in these samples.", "",
              "## Secondary cutoff clock samples", "",
              "| Fixture | Horizon | Histories | Expected bracket (decimal display only) |",
              "|---|---:|---:|---:|"]
    for fixture in report["fixtures"]:
        for row in fixture["path_audit"]["clock_samples"]:
            lines.append(f"| {fixture['name']} | {row['horizon']} | {row['paths']} | {float(F(row['expected_clock_bracket'])):.12g} |")
    lines += ["", "The JSON companion preserves all displayed quantities as exact fractions, including every nonextinct native kernel and its conditional drift/variance.", "",
              "## Heavy-source calibration already available in the peer route", "",
              "There is one spin of weight k and k^3 unit-weight spins, all independent. Exactly `delta=1/[k(k+1)]` and `a=(6/5)(k-1+1/k)`. At m=k, the probability that the heavy spin is deleted equals one minus `product_(j=0)^(k-1) (k^3-j)/(k^3+k^2-j)`. It is also exactly the probability that the relative D deficit reaches 1/2 in this range.", "",
              "| k | m | m delta | Heavy deletion probability |", "|---:|---:|---:|---:|"]
    lines.extend(f"| {row['k']} | {row['horizon']} | {row['m_delta']} | {row['heavy_hit_decimal']} |" for row in report["heavy_source"])
    lines += ["", "For m=floor(c k), each conditional heavy-deletion hazard is `k^2/(k^3+k^2-j)=k^(-1)(1+O(k^(-1)))`, uniformly up to m. The product therefore tends to exp(-c), while `m delta` tends to zero and `m sqrt(delta)` tends to c. This explains the sharp relative-D horizon; it is a direct independent-spin argument, not an extrapolation of the numerical rows.", "",
              "## Limits", "",
              "Finite checks cannot prove all-size switching, Lee–Yang, supermartingale optional sampling, Doob's inequality, the asymptotic macrotime theorem, or any critical three-dimensional lower bound. The optimized universal bound is often capped at one for these small fixtures; the exact bracket identities, conditional bounds, pathwise inverse-clock comparison and uncoarsened tail decompositions carry the meaningful normalization and indexing checks. The selected fixtures exhibit no upward D transition, so their maximum-D distributions have a single support point. The layer-cake nodes are exact but do not exercise a rare upward excursion; no deterministic-domain monotonicity claim follows. The checker deliberately tests concrete finite consequences and catches parity, marking, induced-coupling, and stopping-index errors. It does not invoke CJN arXiv:2207.12247v2 Theorem 1(7) or auxiliary equation (43). No existing checker or repository file is imported or modified.", ""]
    md_path.write_text("\n".join(lines))
    return json_path, md_path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).resolve().parent.parent / "output" / "deletion-variance-clock-checks.json",
                        help="JSON report target; Markdown uses the same path with .md suffix")
    args = parser.parse_args()
    audit = Audit()
    fixture_reports = []
    induced_states = 0
    for spec in fixtures():
        audit.context = spec.name
        model = FiniteModel(spec, audit)
        state_rows = model.audit_states()
        path_report = model.audit_paths()
        lifecycle_report = model.audit_full_lifecycle_clock()
        negative = None
        if spec.name == "one unequal weighted edge":
            wrong = model.native_kernel(model.full, odd_only=True)
            actual = model.states[model.full]["Q"]
            audit.check("negative control odd-support kernel", wrong != actual)
            negative = dict(actual={str(b): fs(p) for b, p in sorted(actual.items())},
                            odd_only={str(b): fs(p) for b, p in sorted(wrong.items())})
        induced_states += len(model.states)
        fixture_reports.append(dict(name=spec.name, n=spec.n,
                                    edges=[[u, v, fs(r)] for u, v, r in spec.edges],
                                    w=list(map(fs, spec.w)), h=list(map(fs, spec.h)),
                                    state_audit=state_rows, path_audit=path_report,
                                    lifecycle_audit=lifecycle_report,
                                    odd_support_negative_control=negative))
        print(f"PASS {spec.name}: {len(model.states)} induced states", flush=True)
    heavy = heavy_source_calibration(audit)
    report = dict(status="PASS", pinned_peer_ref=PINNED_REF,
                  script_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                  arithmetic="fractions.Fraction; no floating-point acceptance tests",
                  current_multiplicity_cutoff=None, imports_repository_oracles=False,
                  induced_states=induced_states, checks=dict(sorted(audit.counts.items())),
                  exact_check_total=sum(audit.counts.values()),
                  fixtures=fixture_reports, heavy_source=heavy)
    paths = write_report(report, args.output)
    print(json.dumps({"status": "PASS", "checks": report["exact_check_total"],
                      "induced_states": induced_states, "sha256": report["script_sha256"],
                      "reports": list(map(str, paths))}, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
