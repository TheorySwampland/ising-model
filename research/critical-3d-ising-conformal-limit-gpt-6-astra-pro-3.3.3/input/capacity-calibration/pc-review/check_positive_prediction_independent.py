"""Independent exact PC checks. No author code or frozen PL helper is executed.

Small graphs use every spin state, every connected observed set, every
ordered physical source pair, and every off-path Bernoulli support pattern.
Larger finite graphs use independent graph-path visits and a finite
branch decomposition. All current multiplicities were analytically summed
through parity. No count cutoff, Monte Carlo, or asymptotic fit is used.
"""

from collections import defaultdict, deque
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import product
from math import sqrt
from pathlib import Path
import json


@dataclass(frozen=True)
class Radical:
    a: F
    d: F
    c: F

    def cast(self, value):
        return value if isinstance(value, Radical) else Radical(F(value), F(0), self.c)

    def __add__(self, other):
        other = self.cast(other)
        assert self.c == other.c
        return Radical(self.a + other.a, self.d + other.d, self.c)

    __radd__ = __add__

    def __neg__(self):
        return Radical(-self.a, -self.d, self.c)

    def __sub__(self, other):
        return self + (-self.cast(other))

    def __rsub__(self, other):
        return self.cast(other) - self

    def __mul__(self, other):
        other = self.cast(other)
        assert self.c == other.c
        return Radical(self.a * other.a + self.c * self.d * other.d,
                       self.a * other.d + self.d * other.a, self.c)

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = self.cast(other)
        denominator = other.a * other.a - self.c * other.d * other.d
        assert denominator != 0
        return self * Radical(other.a / denominator, -other.d / denominator, self.c)

    def __rtruediv__(self, other):
        return self.cast(other) / self

    def __pow__(self, exponent):
        assert isinstance(exponent, int) and exponent >= 0
        result, factor = self.cast(1), self
        while exponent:
            if exponent & 1:
                result = result * factor
            factor = factor * factor
            exponent >>= 1
        return result

    def nonnegative(self):
        a, d, c = self.a, self.d, self.c
        if d == 0:
            return a >= 0
        if a >= 0 and d >= 0:
            return True
        if a <= 0 and d <= 0:
            return False
        if a > 0:
            return a * a >= d * d * c
        return d * d * c >= a * a

    def json(self):
        return {"constant": str(self.a), "sqrt_coefficient": str(self.d),
                "radicand": str(self.c),
                "decimal_for_display_only": float(self.a) + float(self.d) * sqrt(float(self.c))}


def build_tree(branching, depth):
    labels = [()]
    for level in range(1, depth + 1):
        labels.extend(product(range(branching), repeat=level))
    index = {label: i for i, label in enumerate(labels)}
    adjacency = {i: [] for i in range(len(labels))}
    edges = []
    for child, label in enumerate(labels):
        if label:
            parent = index[label[:-1]]
            edge = len(edges)
            edges.append((parent, child))
            adjacency[parent].append((child, edge))
            adjacency[child].append((parent, edge))
    leaves = [i for i, label in enumerate(labels) if len(label) == depth]
    paths = {}
    for start in range(len(labels)):
        previous = {start: None}
        queue = deque([start])
        while queue:
            current = queue.popleft()
            for nxt, edge in adjacency[current]:
                if nxt not in previous:
                    previous[nxt] = (current, edge)
                    queue.append(nxt)
        for finish in range(len(labels)):
            current, record = finish, set()
            while current != start:
                current, edge = previous[current]
                record.add(edge)
            paths[start, finish] = frozenset(record)
    return {"b": branching, "L": depth, "labels": labels, "index": index,
            "edges": edges, "adjacency": adjacency, "leaves": leaves, "paths": paths}


def component(graph, start, open_edges=None, allowed_vertices=None):
    found, queue = {start}, deque([start])
    while queue:
        current = queue.popleft()
        for nxt, edge in graph["adjacency"][current]:
            if open_edges is not None and edge not in open_edges:
                continue
            if allowed_vertices is not None and nxt not in allowed_vertices:
                continue
            if nxt not in found:
                found.add(nxt)
                queue.append(nxt)
    return frozenset(found)


def formula_pc5(graph, observed):
    b, depth = graph["b"], graph["L"]
    c, chi = F(b - 1, b), 1 + F(b - 1, b) * depth
    top = min(observed, key=lambda v: len(graph["labels"][v]))
    d = len(graph["labels"][top])
    return (F(1, b ** d) * (1 + c * d) ** 2
            + c * sum((F(1, b ** len(graph["labels"][v]))
                       for v in observed if v != top), F(0))) / chi


def full_spin_projection_checks(graph):
    b, depth, leaves = graph["b"], graph["L"], graph["leaves"]
    size = len(graph["labels"])
    t = Radical(F(0), F(1), F(1, b))
    zero = t.cast(0)
    spin_states = []
    for signs in product((-1, 1), repeat=size):
        weight = t.cast(F(1, 2))
        for u, v in graph["edges"]:
            weight *= (1 + t * signs[u] * signs[v]) / 2
        spin_states.append((signs, weight, sum(signs[v] for v in leaves)))
    assert sum((weight for _, weight, _ in spin_states), zero) == t.cast(1)
    V = sum((weight * value * value for _, weight, value in spin_states), zero)
    assert V == t.cast(len(leaves) * (1 + F(b - 1, b) * depth))
    F_actual = [sum((weight * value * signs[v] for signs, weight, value in spin_states), zero)
                for v in range(size)]
    covariance = [[sum((weight * signs[u] * signs[v] for signs, weight, _ in spin_states), zero)
                   for v in range(size)] for u in range(size)]
    for u in range(size):
        for v in range(size):
            assert covariance[u][v] == t ** len(graph["paths"][u, v])
    capacities = {}
    conditional_groups_checked = 0
    for mask in range(1, 1 << size):
        observed = frozenset(v for v in range(size) if mask & (1 << v))
        if component(graph, min(observed), allowed_vertices=observed) != observed:
            continue
        order = sorted(observed)
        groups = defaultdict(lambda: [zero, zero])
        for signs, weight, value in spin_states:
            key = tuple(signs[v] for v in order)
            groups[key][0] += weight
            groups[key][1] += weight * value
        # The spin-state oracle has not used PC4/PC5.
        prediction = sum((numerator * numerator / probability
                          for probability, numerator in groups.values()), zero)
        alpha = {v: zero for v in order}
        for leaf in leaves:
            distances = {v: len(graph["paths"][leaf, v]) for v in order}
            shortest = min(distances.values())
            gates = [v for v in order if distances[v] == shortest]
            assert len(gates) == 1
            alpha[gates[0]] += t ** shortest
        assert all(value.nonnegative() for value in alpha.values())
        for key, (probability, numerator) in groups.items():
            linear = sum((alpha[v] * sign for v, sign in zip(order, key)), zero)
            assert numerator / probability == linear
            conditional_groups_checked += 1
        covariance_with_X = sum((alpha[v] * F_actual[v] for v in order), zero)
        linear_variance = sum((alpha[u] * alpha[v] * covariance[u][v]
                               for u in order for v in order), zero)
        assert covariance_with_X == linear_variance == prediction
        quotient = covariance_with_X ** 2 / (V * linear_variance)
        normalized = prediction / V
        assert quotient == normalized
        assert normalized == t.cast(formula_pc5(graph, observed))
        assert normalized.d == 0
        capacities[observed] = normalized.a
    return capacities, {"spin_states": len(spin_states),
                        "connected_observed_sets": len(capacities),
                        "conditional_spin_groups": conditional_groups_checked,
                        "all_full_nonlinear_projections_and_PC5_match": True}


def mrca_depth(graph, a, other):
    x, y = graph["labels"][a], graph["labels"][other]
    k = 0
    while k < graph["L"] and x[k] == y[k]:
        k += 1
    return k


def J_value(b, d):
    c = F(b - 1, b)
    return F(1, b ** d) * ((1 + c * d) ** 2 - c)


def finite_branch_W(graph, k, repeated, q):
    b, depth = graph["b"], graph["L"]
    c = F(b - 1, b)
    zero = q.cast(0)
    def sides(j, unused):
        return F(1, b ** j) * (
            1 + F(unused, b) * sum((q ** m for m in range(1, depth - j + 1)), zero))
    if repeated:
        answer = q.cast(F(1, b ** depth))
    else:
        answer = sides(k, b - 2)
        answer += 2 * sum((sides(j, b - 1) for j in range(k + 1, depth + 1)), zero)
    answer += sum((q ** ell * sides(k - ell, b - 1)
                   for ell in range(1, k + 1)), zero)
    return answer


def graph_path_functional(graph, a, other, q):
    b, depth = graph["b"], graph["L"]
    c, chi = F(b - 1, b), 1 + F(b - 1, b) * depth
    forced = graph["paths"][a, other]
    visits = [q ** len(graph["paths"][a, v] - forced)
              for v in range(len(graph["labels"]))]
    weighted = sum((F(1, b ** len(graph["labels"][v])) * visit
                    for v, visit in enumerate(visits)), q.cast(0))
    # A top depth is the first included original-root ancestor of a.
    # Its distribution is obtained by differencing graph-derived visits.
    previous, top_cost = q.cast(0), q.cast(0)
    top_probabilities = []
    for d in range(depth + 1):
        vertex = graph["index"][graph["labels"][a][:d]]
        probability = visits[vertex] - previous
        assert probability.nonnegative()
        top_probabilities.append(probability)
        top_cost += J_value(b, d) * probability
        previous = visits[vertex]
    assert sum(top_probabilities, q.cast(0)) == q.cast(1)
    k = mrca_depth(graph, a, other)
    assert top_probabilities[0] == q ** k
    for d in range(1, depth + 1):
        expected = (1 - q) * q ** (k - d) if d <= k else q.cast(0)
        assert top_probabilities[d] == expected
    assert weighted == finite_branch_W(graph, k, a == other, q)
    if a != other:
        A0 = 1 + c * q / (1 - q)
        B0 = 1 + F(b - 2, b) * q / (1 - q)
        infinite_weighted = F(1, b ** k) * (
            B0 + 2 * A0 / (b - 1)
            + A0 * sum(((b * q) ** ell for ell in range(1, k + 1)), q.cast(0)))
        assert (infinite_weighted - weighted).nonnegative()
    return (c * weighted + top_cost) / chi, weighted, top_probabilities


def current_mixture_checks(graph, q, capacities=None):
    b, depth, leaves = graph["b"], graph["L"], graph["leaves"]
    chi = 1 + F(b - 1, b) * depth
    variance = len(leaves) * chi
    source_sum = F(0)
    average, from_patterns = q.cast(0), q.cast(0)
    patterns_checked = 0
    all_edges = set(range(len(graph["edges"])))
    for a in leaves:
        for other in leaves:
            forced = graph["paths"][a, other]
            assert len(forced) % 2 == 0
            source_weight = F(1, b ** (len(forced) // 2)) / variance
            source_sum += source_weight
            expected, expected_W, expected_top = graph_path_functional(graph, a, other, q)
            average += source_weight * expected
            if capacities is None:
                continue
            free = sorted(all_edges - forced)
            conditional, mass, actual_W = q.cast(0), q.cast(0), q.cast(0)
            actual_top = [q.cast(0) for _ in range(depth + 1)]
            for mask in range(1 << len(free)):
                chosen = {edge for pos, edge in enumerate(free) if mask & (1 << pos)}
                probability = q ** len(chosen) * (1 - q) ** (len(free) - len(chosen))
                observed = component(graph, a, open_edges=forced | chosen)
                conditional += probability * capacities[observed]
                mass += probability
                actual_W += probability * sum(
                    (F(1, b ** len(graph["labels"][v])) for v in observed), F(0))
                d = min(len(graph["labels"][v]) for v in observed)
                actual_top[d] += probability
                patterns_checked += 1
            assert mass == q.cast(1)
            assert actual_W == expected_W and actual_top == expected_top
            assert conditional == expected
            from_patterns += source_weight * conditional
    assert source_sum == 1
    if capacities is not None:
        assert from_patterns == average
    assert average.nonnegative() and (1 - average).nonnegative()
    return {"ordered_source_pairs": len(leaves) ** 2,
            "conditional_vertex_paths": len(leaves) ** 2 * len(graph["labels"]),
            "off_path_support_patterns": patterns_checked,
            "mean_normalized_prediction_equals_capacity": average.json(),
            "chi_squared_times_mean": (chi * chi * average).json(),
            "passed": True}


small = [(2, 1), (2, 2), (3, 1), (5, 1)]
larger = [(2, 3), (3, 2), (4, 2)]
rows = []
for b, depth in small + larger:
    graph = build_tree(b, depth)
    capacities, spin_report = (full_spin_projection_checks(graph)
                               if (b, depth) in small else (None, None))
    s = Radical(F(0), F(1), F(b - 1, b))
    modes = {"odd_boundary_q0": s.cast(0),
             "single_positive": 1 - s,
             "augmented_r_equals_1": s.cast(F(1, b))}
    checks = {mode: current_mixture_checks(graph, q, capacities)
              for mode, q in modes.items()}
    rows.append({"branching": b, "depth": depth,
                 "vertices": len(graph["labels"]), "leaves": len(graph["leaves"]),
                 "full_spin_enumeration": spin_report, "current_laws": checks})

report = {
    "schema": "ising333-pc-independent-exact-check-v1",
    "reviewer": "new_unit_intake",
    "scope": "Seven finite tree graphs; three exact padding laws each. Four graphs use full spin-state / all connected-set / all source-pair / all off-path-support enumeration. Three larger graphs compare independent graph paths with a finite branch sum. No author code or frozen PL helper is executed. Limits are proved analytically in the review, not inferred from these values.",
    "total_graph_fixtures": len(rows),
    "full_spin_graph_fixtures": len(small),
    "current_law_graph_fixtures": sum(len(row["current_laws"]) for row in rows),
    "total_connected_observed_sets": sum(row["full_spin_enumeration"]["connected_observed_sets"]
                                          for row in rows if row["full_spin_enumeration"]),
    "total_conditional_spin_groups": sum(row["full_spin_enumeration"]["conditional_spin_groups"]
                                         for row in rows if row["full_spin_enumeration"]),
    "total_ordered_source_pair_checks": sum(law["ordered_source_pairs"]
                                            for row in rows for law in row["current_laws"].values()),
    "total_off_path_support_patterns": sum(law["off_path_support_patterns"]
                                           for row in rows for law in row["current_laws"].values()),
    "all_passed": True,
    "graphs": rows,
}
(Path(__file__).parent / "positive-prediction-exact-report.json").write_bytes(
    (json.dumps(report, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))
print(json.dumps({key: value for key, value in report.items() if key not in ["scope", "graphs"]}))
