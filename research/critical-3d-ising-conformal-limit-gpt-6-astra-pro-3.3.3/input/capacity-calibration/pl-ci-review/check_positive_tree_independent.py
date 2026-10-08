"""Independent exact graph/path checks of PL and the CI20 allocation example.

No author checker is imported or executed. In the PL tree calculation every
positive-even current count is summed analytically before graph enumeration;
exact coefficients lie in Q(sqrt((b-1)/b)). The CI20 calculation exhausts all
allocations conditional on the declared total N_e=2. Neither calculation is
a truncation of an unconditional current-count law or a numerical fit.
"""

from collections import Counter, deque
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import product
from math import comb, sqrt
from pathlib import Path
import json


@dataclass(frozen=True)
class Quad:
    a: F
    d: F
    c: F

    def cast(self, other):
        return other if isinstance(other, Quad) else Quad(F(other), F(0), self.c)

    def __add__(self, other):
        other = self.cast(other)
        assert self.c == other.c
        return Quad(self.a + other.a, self.d + other.d, self.c)

    __radd__ = __add__

    def __neg__(self):
        return Quad(-self.a, -self.d, self.c)

    def __sub__(self, other):
        return self + (-self.cast(other))

    def __rsub__(self, other):
        return self.cast(other) - self

    def __mul__(self, other):
        other = self.cast(other)
        assert self.c == other.c
        return Quad(self.a * other.a + self.c * self.d * other.d,
                    self.a * other.d + self.d * other.a, self.c)

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = self.cast(other)
        denominator = other.a * other.a - self.c * other.d * other.d
        assert denominator != 0
        return self * Quad(other.a / denominator, -other.d / denominator, self.c)

    def __rtruediv__(self, other):
        return self.cast(other) / self

    def __pow__(self, exponent):
        assert isinstance(exponent, int) and exponent >= 0
        out = self.cast(1)
        factor = self
        while exponent:
            if exponent & 1:
                out = out * factor
            factor = factor * factor
            exponent >>= 1
        return out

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
    vertices = [()]
    for level in range(1, depth + 1):
        vertices.extend(product(range(branching), repeat=level))
    adjacency = {v: [] for v in vertices}
    for edge, child in enumerate(v for v in vertices if v):
        parent = child[:-1]
        adjacency[parent].append((child, edge))
        adjacency[child].append((parent, edge))
    leaves = [v for v in vertices if len(v) == depth]
    paths = {}
    for root in leaves:
        parent = {root: None}
        queue = deque([root])
        while queue:
            v = queue.popleft()
            for nxt, edge in adjacency[v]:
                if nxt not in parent:
                    parent[nxt] = (v, edge)
                    queue.append(nxt)
        for leaf in leaves:
            edges = set()
            at = leaf
            while at != root:
                at, edge = parent[at]
                edges.add(edge)
            paths[root, leaf] = frozenset(edges)
    return leaves, paths


def source_sector(x, y, depth):
    if x == y:
        return None
    k = 0
    while k < depth and x[k] == y[k]:
        k += 1
    return k


def formula_pl7(branching, h, k, q):
    c = F(branching - 1, branching)
    r, z = branching * q, branching * q * q
    return (2 + 2 * c * sum((r ** j for j in range(1, h)), q.cast(0))
            + F(branching - 2, branching) * r ** h
            + c * r ** h * sum((z ** ell for ell in range(1, k + 1)), q.cast(0)))


def formula_rep(branching, depth, q):
    c = F(branching - 1, branching)
    z = branching * q * q
    return 1 + c * sum((z ** ell for ell in range(1, depth + 1)), q.cast(0))


def check_tree(branching, depth):
    leaves, paths = build_tree(branching, depth)
    count = len(leaves)
    c = F(branching - 1, branching)
    s = Quad(F(0), F(1), c)
    q = 1 - s
    r, z = branching * q, branching * q * q
    assert r == 1 / (1 + s)
    assert z == (1 - s) / (1 + s)
    limit = 2 + 2 * s
    chi = 1 + c * depth
    q_power = [q ** j for j in range(2 * depth + 1)]
    source_total = F(0)
    native_numerator = F(0)
    positive_numerator = q.cast(0)
    augmented_numerator = F(0)
    sector_weights = Counter()
    max_conditional_checked = 0
    for x in leaves:
        for y in leaves:
            forced = paths[x, y]
            distance = len(forced)
            assert distance % 2 == 0
            spin_pair = F(1, branching ** (distance // 2))
            sector = source_sector(x, y, depth)
            source_total += spin_pair
            sector_weights[sector] += spin_pair
            # The oracle uses paths in the generated finite graph, never PL7.
            distances = Counter(len(paths[x, observer] - forced) for observer in leaves)
            conditional = sum((multiplicity * q_power[d] for d, multiplicity in distances.items()), q.cast(0))
            conditional_aug = sum((F(multiplicity, branching ** d) for d, multiplicity in distances.items()), F(0))
            conditional_native = distances[0]
            expected = formula_rep(branching, depth, q) if sector is None else formula_pl7(branching, depth - sector, sector, q)
            assert conditional == expected, (branching, depth, x, y)
            assert (limit - conditional).nonnegative()
            assert conditional_native == (1 if x == y else 2)
            native_numerator += spin_pair * conditional_native
            positive_numerator += spin_pair * conditional
            augmented_numerator += spin_pair * conditional_aug
            if sector is not None:
                h, k = depth - sector, sector
                remainder = r ** h * (F(branching - 2, branching) - 2 * c / (1 - r)
                                        + c * sum((z ** ell for ell in range(1, k + 1)), q.cast(0)))
                assert expected - limit == remainder
            max_conditional_checked += 1
    assert source_total == count * chi
    assert sector_weights[None] / source_total == 1 / chi
    assert all(sector_weights[k] / source_total == c / chi for k in range(depth))
    average = positive_numerator / source_total
    closed_average = (formula_rep(branching, depth, q)
                      + c * sum((formula_pl7(branching, h, depth - h, q) for h in range(1, depth + 1)), q.cast(0))) / chi
    assert average == closed_average
    assert native_numerator / source_total == 2 - 1 / chi
    assert augmented_numerator / source_total == chi
    return {"branching": branching, "depth": depth, "leaves": count,
            "ordered_source_pairs_checked": max_conditional_checked,
            "conditional_observer_paths_checked": count ** 3,
            "positive_mean": average.json(),
            "odd_mean": str(native_numerator / source_total),
            "augmented_mean": str(chi),
            "uniform_bound": limit.json(),
            "passed": True}


def check_total_two_path(length):
    total_weight = 0
    visits = [0] * (length + 1)
    pairs = [[0] * (length + 1) for _ in range(length + 1)]
    feasible = 0
    for counts in product(range(3), repeat=length):
        parity = [0] * (length + 1)
        weight = 1
        for edge, value in enumerate(counts):
            parity[edge] ^= value & 1
            parity[edge + 1] ^= value & 1
            weight *= comb(2, value)
        if any(parity):
            continue
        feasible += 1
        total_weight += weight
        marked = {0}
        for edge, value in enumerate(counts):
            if edge in marked and value > 0:
                marked.add(edge + 1)
        for i in marked:
            visits[i] += weight
            for j in marked:
                pairs[i][j] += weight
    assert feasible == total_weight == 2 ** length
    for i in range(length + 1):
        assert F(visits[i], total_weight) == F(1, 2 ** i)
        for j in range(length + 1):
            assert F(pairs[i][j], total_weight) == F(1, 2 ** max(i, j))
    return {"path_length": length, "candidate_allocations": 3 ** length,
            "feasible_weight": total_weight,
            "all_one_and_two_visit_probabilities_match_CI20": True}


fixtures = [(2, depth) for depth in range(1, 6)]
fixtures += [(3, depth) for depth in range(1, 4)]
fixtures += [(4, depth) for depth in range(1, 4)]
fixtures += [(5, depth) for depth in range(1, 3)]
trees = [check_tree(b, depth) for b, depth in fixtures]
allocation = [check_total_two_path(length) for length in range(1, 7)]
report = {
    "role": "Independent reviewer exact calculation; no author helper used.",
    "PL_tree_fixtures": trees,
    "CI20_allocation_fixtures": allocation,
    "scope": "Finite graph/path enumeration and exact quadratic-field arithmetic. For PL, all integer-current counts are analytically integrated through parity. For CI20, all allocations of the declared fixed total N_e=2 are exhausted. Neither calculation truncates an unconditional current-count law. This is not an infinite-volume or asymptotic numerical proof.",
    "total_ordered_source_pairs": sum(row["ordered_source_pairs_checked"] for row in trees),
    "total_conditional_observer_paths": sum(row["conditional_observer_paths_checked"] for row in trees),
    "all_passed": True,
}
destination = Path(__file__).with_name("positive-tree-exact-report.json")
destination.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps({key: report[key] for key in ["total_ordered_source_pairs", "total_conditional_observer_paths", "all_passed"]}))
