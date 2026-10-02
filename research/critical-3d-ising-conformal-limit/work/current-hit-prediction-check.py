#!/usr/bin/env python3
"""Exact finite-graph checks for current-hit-prediction.md and
reflected-current-screen.md.

Provenance: written for the finite-volume current/prediction identity on
2026-10-02. This checks the stated fixtures, not the infinite-volume claim.
Run from the repository root:
    uv run python research/critical-3d-ising-conformal-limit/work/current-hit-prediction-check.py
Expected final line:
    PASS: exact current, clearing, prediction, and reflection checks.

Each edge stores rational q = exp(J) >= 1. Normalized spin partitions
Z_U = 2**(-|U|) sum_sigma exp(H_U) and all compared quantities are rational.
Connected-current weights are obtained by a zero-field component recursion
and independently checked by enumerating five parity/support states per edge.
The conditional-spin calculation also checks arbitrary signed fields induced
by boundary spins. Sourceless component partitions independently check the
clearing representation K_B = E_00[G_R], where R retains the components
not meeting B; exact Schur complements check that H_B = G - K_B is PSD.
Mirrored fixtures check Walsh coefficient positivity, the averaged deletion
ratio inequality, and both the strong and factor-two reflection bounds.
General Hellinger square roots are not tested here.
Only the standard library is required; this script writes no output file.
"""

from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
from fractions import Fraction
from functools import cache
from itertools import combinations_with_replacement, product
from math import lcm, prod


ZERO = Fraction(0)
ONE = Fraction(1)


def vertices(mask: int) -> tuple[int, ...]:
    return tuple(v for v in range(mask.bit_length()) if mask & (1 << v))


def subsets(mask: int):
    submask = mask
    while True:
        yield submask
        if not submask:
            break
        submask = (submask - 1) & mask


def equal(label: str, actual, expected) -> None:
    if actual != expected:
        raise AssertionError(f"{label}: {actual} != {expected}")


def at_least(label: str, actual, lower=ZERO) -> None:
    if actual < lower:
        raise AssertionError(f"{label}: {actual} < {lower}")


def positive_semidefinite(label: str, matrix: list[list[Fraction]]) -> None:
    """Exact symmetric elimination, including singular zero pivots."""
    remainder = [row.copy() for row in matrix]
    for index in range(len(remainder)):
        pivot = remainder[index][index]
        at_least(f"{label}: Schur pivot", pivot)
        if not pivot:
            for column in range(index + 1, len(remainder)):
                equal(f"{label}: zero-pivot row", remainder[index][column], ZERO)
            continue
        for row in range(index + 1, len(remainder)):
            for column in range(index + 1, len(remainder)):
                remainder[row][column] -= remainder[row][index] * remainder[index][column] / pivot


@dataclass(frozen=True)
class Graph:
    name: str
    order: int
    edges: tuple[tuple[int, int, Fraction], ...]

    @property
    def full(self) -> int:
        return (1 << self.order) - 1

    @property
    def pairs(self) -> tuple[tuple[int, int], ...]:
        return tuple(combinations_with_replacement(range(self.order), 2))


class Spin:
    def __init__(self, graph: Graph):
        self.graph = graph
        self.zero_field = (ONE,) * graph.order

    def configurations(self, mask: int):
        active = vertices(mask)
        for signs in product((-1, 1), repeat=len(active)):
            spin = [0] * self.graph.order
            for v, sign in zip(active, signs):
                spin[v] = sign
            yield tuple(spin)

    def weight(self, mask: int, spin: tuple[int, ...], field: tuple[Fraction, ...]):
        edge_weight = prod(
            q ** (spin[a] * spin[b])
            for a, b, q in self.graph.edges
            if mask & (1 << a) and mask & (1 << b)
        )
        return edge_weight * prod(field[v] ** spin[v] for v in vertices(mask))

    @cache
    def partition(self, mask: int, source: int = 0, field=None) -> Fraction:
        """Normalized partition with a parity source and retained local fields."""
        if source & ~mask:
            raise ValueError("Source lies outside the induced graph")
        field = self.zero_field if field is None else field
        numerator = sum(
            self.weight(mask, spin, field) * prod(spin[v] for v in vertices(source))
            for spin in self.configurations(mask)
        )
        return numerator * Fraction(1, 1 << mask.bit_count())

    @cache
    def connected(self, mask: int, x: int, y: int) -> Fraction:
        """W_xy(C), with source empty when x=y, by root-component recursion."""
        required = (1 << x) | (1 << y)
        if required & ~mask:
            return ZERO
        source = (1 << x) ^ (1 << y)
        result = self.partition(mask, source) * self.partition(mask)
        for component in subsets(mask):
            if component != mask and component & required == required:
                result -= self.connected(component, x, y) * self.partition(mask ^ component) ** 2
        at_least(f"{self.graph.name}: W({mask}, {x}, {y})", result)
        return result

    def conditional(self, boundary: int):
        """Group full-volume spins directly, without the field/component formula."""
        mass = defaultdict(Fraction)
        first = defaultdict(lambda: [ZERO] * self.graph.order)
        second = defaultdict(lambda: {pair: ZERO for pair in self.graph.pairs})
        for spin in self.configurations(self.graph.full):
            eta = tuple(spin[v] for v in vertices(boundary))
            weight = self.weight(self.graph.full, spin, self.zero_field)
            mass[eta] += weight
            for x in range(self.graph.order):
                first[eta][x] += weight * spin[x]
            for x, y in self.graph.pairs:
                second[eta][x, y] += weight * spin[x] * spin[y]
        total = sum(mass.values())
        return {
            eta: (
                value / total,
                tuple(moment / value for moment in first[eta]),
                {pair: moment / value for pair, moment in second[eta].items()},
            )
            for eta, value in mass.items()
        }

    def boundary_field(self, boundary: int, eta: tuple[int, ...]):
        signs = dict(zip(vertices(boundary), eta))
        field = [ONE] * self.graph.order
        boundary_weight = Fraction(1, 1 << boundary.bit_count())
        for a, b, q in self.graph.edges:
            if a in signs and b in signs:
                boundary_weight *= q ** (signs[a] * signs[b])
            elif a in signs:
                field[b] *= q ** signs[a]
            elif b in signs:
                field[a] *= q ** signs[b]
        return boundary_weight, tuple(field)


def support_components(graph: Graph, support: int) -> tuple[int, ...]:
    parent = list(range(graph.order))

    def root(v):
        while parent[v] != v:
            v = parent[v]
        return v

    for index, (a, b, _) in enumerate(graph.edges):
        if support & (1 << index):
            parent[root(a)] = root(b)
    component = defaultdict(int)
    for v in range(graph.order):
        component[root(v)] |= 1 << v
    return tuple(component.values())


def current_component_mass(graph: Graph):
    """Sum source-root masses and sourceless full component partitions.

    The five states are (closed,00), (open,00), (open,11), (open,10),
    (open,01). Their weights are 1, sinh(J)^2, sinh(J)^2,
    sinh(J)cosh(J), sinh(J)cosh(J). Integer scaling avoids Fraction
    arithmetic in the enumeration; no current-occupation cutoff is used.
    """
    edge_weight = []
    denominator = 1
    for _, _, q in graph.edges:
        sinh = (q - 1 / q) / 2
        cosh = (q + 1 / q) / 2
        values = (ONE, cosh**2 - 1, sinh**2, sinh * cosh, sinh * cosh)
        scale = lcm(*(value.denominator for value in values))
        denominator *= scale
        edge_weight.append(tuple(int(value * scale) for value in values))
    components = [support_components(graph, support) for support in range(1 << len(graph.edges))]
    first_parity = (0, 0, 1, 1, 0)
    second_parity = (0, 0, 1, 0, 1)
    result = defaultdict(int)
    sourceless = defaultdict(int)
    for states in product(range(5), repeat=len(graph.edges)):
        source1 = source2 = support = 0
        weight = 1
        for index, ((a, b, _), state) in enumerate(zip(graph.edges, states)):
            weight *= edge_weight[index][state]
            if state:
                support |= 1 << index
            if first_parity[state]:
                source1 ^= (1 << a) | (1 << b)
            if second_parity[state]:
                source2 ^= (1 << a) | (1 << b)
        if not weight or source2 or source1.bit_count() not in (0, 2):
            continue
        if source1:
            x, y = vertices(source1)
            component = next(c for c in components[support] if c & (1 << x))
            equal("Two sources lie in one component", component & source1, source1)
            result[x, y, component] += weight
        else:
            sourceless[tuple(sorted(components[support]))] += weight
            for component in components[support]:
                for x in vertices(component):
                    result[x, x, component] += weight
    return (
        {key: Fraction(value, denominator) for key, value in result.items()},
        {key: Fraction(value, denominator) for key, value in sourceless.items()},
    )


def check_graph(graph: Graph) -> tuple[int, int, int]:
    spin = Spin(graph)
    partition = spin.partition(graph.full)
    mass, sourceless_partition = current_component_mass(graph)
    equal("Sourceless partition normalization", sum(sourceless_partition.values()), partition**2)
    pair_component = {}
    correlation = {}
    for x, y in graph.pairs:
        source = (1 << x) ^ (1 << y)
        correlation[x, y] = spin.partition(graph.full, source) / partition
        pair_component[x, y] = {}
        for component in subsets(graph.full):
            if component & (1 << x) and component & (1 << y):
                value = spin.connected(component, x, y) * spin.partition(graph.full ^ component) ** 2
                equal(f"{graph.name}: independent component mass", mass.get((x, y, component), ZERO), value)
                pair_component[x, y][component] = value
        equal("Current source normalization", sum(pair_component[x, y].values()), correlation[x, y] * partition**2)
    for x in range(graph.order):
        equal("Diagonal singleton W=1", spin.connected(1 << x, x, x), ONE)

    checks = strict_remainders = zero_correlations = 0
    saw_mixed_field = False
    # Repeated labels and zero coefficients are deliberate; diagonal terms
    # must use two sourceless currents, and repeated labels must be retained.
    terms = ((0, ONE), (0, Fraction(1, 2))) + tuple(
        (v, Fraction(v, v + 1)) for v in range(graph.order)
    )
    for boundary in subsets(graph.full):
        interior = graph.full ^ boundary
        retained_mass = defaultdict(Fraction)
        for components, value in sourceless_partition.items():
            # Components are disjoint, so their mask sum is their union.
            retained = sum(component for component in components if not component & boundary)
            retained_mass[retained] += value
        equal("Cleared-domain mass normalization", sum(retained_mass.values()), partition**2)
        conditional = spin.conditional(boundary)
        ratio = {}
        for eta, (probability, mean, second) in conditional.items():
            boundary_weight, field = spin.boundary_field(boundary, eta)
            interior_partition = spin.partition(interior, field=field)
            equal("Actual boundary marginal", probability, boundary_weight * interior_partition / partition)
            saw_mixed_field |= any(field[v] > 1 for v in vertices(interior)) and any(
                field[v] < 1 for v in vertices(interior)
            )
            ratio[eta] = {
                component: spin.partition(interior ^ component, field=field) / interior_partition
                for component in subsets(interior)
            }
            for x, y in graph.pairs:
                components = [c for c in pair_component[x, y] if not c & boundary]
                covariance = second[x, y] - mean[x] * mean[y]
                right = sum(spin.connected(c, x, y) * ratio[eta][c] ** 2 for c in components)
                equal("Signed-field conditional covariance identity", covariance, right)
                at_least("Conditional ferromagnetic covariance", covariance)

        for component in subsets(interior):
            equal(
                "Boundary average of deletion ratio",
                sum(probability * ratio[eta][component] for eta, (probability, _, _) in conditional.items()),
                spin.partition(graph.full ^ component) / partition,
            )

        hit = {}
        for x, y in graph.pairs:
            checks += 1
            components = [c for c in pair_component[x, y] if not c & boundary]
            avoid = sum(pair_component[x, y][c] for c in components) / partition**2
            cleared_correlation = sum(
                value * spin.partition(retained, (1 << x) ^ (1 << y)) / spin.partition(retained)
                for retained, value in retained_mass.items()
                if retained & (1 << x) and retained & (1 << y)
            ) / partition**2
            equal("Sourceless component-clearing representation", avoid, cleared_correlation)
            hit[x, y] = sum(value for c, value in pair_component[x, y].items() if c & boundary) / partition**2
            predicted = sum(probability * mean[x] * mean[y] for probability, mean, _ in conditional.values())
            covariance = sum(probability * (second[x, y] - mean[x] * mean[y]) for probability, mean, second in conditional.values())
            remainder = ZERO
            for component in components:
                average = sum(probability * ratio[eta][component] for eta, (probability, _, _) in conditional.items())
                variance = sum(probability * ratio[eta][component] ** 2 for eta, (probability, _, _) in conditional.items()) - average**2
                at_least("Deletion-ratio variance", variance)
                remainder += spin.connected(component, x, y) * variance
            equal("Exact nonnegative remainder", covariance, avoid + remainder)
            equal("Total covariance", predicted + covariance, correlation[x, y])
            equal("Prediction slack", hit[x, y] - predicted, remainder)
            at_least("Prediction bound", hit[x, y], predicted)
            if graph.name == "three-vertex-path" and boundary == 5 and x == y == 1:
                equal("Path central-target prediction", predicted, Fraction(53, 125))
                equal("Path central-target current hit", hit[x, y], Fraction(1921, 4225))
                equal("Path central-target strict slack", remainder, Fraction(648, 21125))
            strict_remainders += remainder > 0
            if not correlation[x, y]:
                zero_correlations += 1
                equal("Zero-source mass (no normalized current law)", sum(pair_component[x, y].values()), ZERO)
                equal("Zero-correlation prediction", predicted, ZERO)
                equal("Zero-correlation hit mass", hit[x, y], ZERO)
            else:
                at_least("Current hit probability", hit[x, y] / correlation[x, y])
                at_least("Current hit probability at most one", ONE, hit[x, y] / correlation[x, y])
            if boundary.bit_count() == 1:
                b = vertices(boundary)[0]
                expected = correlation[tuple(sorted((x, b)))] * correlation[tuple(sorted((y, b)))]
                equal("Singleton boundary prediction", predicted, expected)
                equal("Singleton boundary current equality", hit[x, y], expected)
                equal("Singleton boundary remainder vanishes", remainder, ZERO)
            if boundary in (0, graph.full) or boundary & ((1 << x) | (1 << y)):
                equal("Empty/full/observed endpoint equality", remainder, ZERO)

        positive_semidefinite(
            "Current hit kernel H_B",
            [[hit[tuple(sorted((x, y)))] for y in range(graph.order)] for x in range(graph.order)],
        )
        target_prediction = sum(
            probability * sum(weight * mean[x] for x, weight in terms) ** 2
            for probability, mean, _ in conditional.values()
        )
        target_bound = sum(wx * wy * hit[tuple(sorted((x, y)))] for x, wx in terms for y, wy in terms)
        at_least("Nonnegative target bound with repeated labels", target_bound, target_prediction)
        expanded_prediction = sum(
            wx * wy * sum(probability * mean[x] * mean[y] for probability, mean, _ in conditional.values())
            for x, wx in terms for y, wy in terms
        )
        equal("Repeated-label expansion", target_prediction, expanded_prediction)

    if graph.name == "cycle-mixed-boundary":
        equal("Mixed boundary fields exercised", saw_mixed_field, True)
        at_least("Strict remainder exercised", strict_remainders, 1)
    if graph.name == "disconnected-zero-edge":
        at_least("Zero correlation exercised", zero_correlations, 1)
    print(f"{graph.name}: {checks} boundary/pair checks, {strict_remainders} strict remainders, {zero_correlations} zero correlations")
    return checks, strict_remainders, zero_correlations


def check_reflection(graph: Graph, half: int, boundary: int, theta: tuple[int, ...]) -> int:
    """Check the finite reflection theorem, including the g_D=0 branch."""
    reflected_half = sum(1 << theta[x] for x in vertices(half))
    equal("Reflected vertex decomposition", half | boundary | reflected_half, graph.full)
    equal("Disjoint reflected halves", half & reflected_half, 0)
    equal("Half avoids boundary", (half | reflected_half) & boundary, 0)
    for x in range(graph.order):
        equal("Reflection involution", theta[theta[x]], x)
        if boundary & (1 << x):
            equal("Boundary fixed pointwise", theta[x], x)
    coupling = {tuple(sorted((x, y))): q for x, y, q in graph.edges}
    for (x, y), q in coupling.items():
        equal("Reflection preserves coupling", coupling.get(tuple(sorted((theta[x], theta[y]))), ONE), q)
        equal("No edges between reflected halves", bool(half & (1 << x) and reflected_half & (1 << y)), False)
        equal("No reverse edges between reflected halves", bool(half & (1 << y) and reflected_half & (1 << x)), False)

    spin = Spin(graph)
    partition = spin.partition(graph.full)
    half_partition = spin.partition(half)
    conditional = spin.conditional(boundary)
    current_mass, _ = current_component_mass(graph)
    half_data = {}
    saw_mixed_field = False
    for eta, (probability, _, _) in conditional.items():
        boundary_weight, field = spin.boundary_field(boundary, eta)
        half_field_partition = spin.partition(half, field=field)
        equal("Squared boundary marginal", probability, boundary_weight * half_field_partition**2 / partition)
        half_data[eta] = (boundary_weight, field, half_field_partition)
        saw_mixed_field |= any(field[x] > 1 for x in vertices(half)) and any(
            field[x] < 1 for x in vertices(half)
        )

    def walsh(values: dict[tuple[int, ...], Fraction], monomial: int) -> Fraction:
        return sum(
            value * prod(sign for x, sign in zip(vertices(boundary), eta) if monomial & (1 << x))
            for eta, value in values.items()
        ) / (1 << boundary.bit_count())

    ratio_moment = {}
    strict_ratio = nonconstant_coefficients = 0
    for removed in subsets(half):
        retained = half ^ removed
        ratio0 = spin.partition(retained) / half_partition
        normalized_half = {}
        normalized_retained = {}
        ratio = {}
        for eta, (_, field, half_field_partition) in half_data.items():
            retained_partition = spin.partition(retained, field=field)
            normalized_half[eta] = half_field_partition / half_partition
            normalized_retained[eta] = retained_partition / spin.partition(retained)
            ratio[eta] = retained_partition / half_field_partition
        difference = {eta: normalized_half[eta] - value for eta, value in normalized_retained.items()}
        polynomial_product = {eta: normalized_retained[eta] * difference[eta] for eta in conditional}
        for monomial in subsets(boundary):
            at_least("Retained partition Walsh coefficient", walsh(normalized_retained, monomial))
            coefficient = walsh(difference, monomial)
            at_least("Partition-difference Walsh coefficient", coefficient)
            at_least("Product Walsh coefficient", walsh(polynomial_product, monomial))
            nonconstant_coefficients += bool(monomial and coefficient > 0)
        average = sum(probability * ratio[eta] for eta, (probability, _, _) in conditional.items())
        square = sum(probability * ratio[eta] ** 2 for eta, (probability, _, _) in conditional.items())
        equal("Reflected deletion-ratio average", average, spin.partition(graph.full ^ removed) / partition)
        at_least("Reflected averaged-ratio comparison", ratio0 * average, square)
        strict_ratio += ratio0 * average > square
        ratio_moment[removed] = (average, square, ratio0)

    pairs = tuple(combinations_with_replacement(vertices(half), 2))
    zero_half_positive_full = strict_hit_prediction = 0
    for x, y in pairs:
        source = (1 << x) ^ (1 << y)
        correlation = spin.partition(graph.full, source) / partition
        half_correlation = spin.partition(half, source) / half_partition
        reflected = spin.partition(graph.full, (1 << x) ^ (1 << theta[y])) / partition
        prediction = sum(probability * mean[x] * mean[y] for probability, mean, _ in conditional.values())
        equal("Reflection conditional-independence identity", reflected, prediction)
        hit = sum(value for (a, b, component), value in current_mass.items() if (a, b) == (x, y) and component & boundary) / partition**2
        avoid = sum(value for (a, b, component), value in current_mass.items() if (a, b) == (x, y) and not component & boundary) / partition**2
        equal("Reflected current normalization", hit + avoid, correlation)
        component_covariance = component_avoidance = component_free = ZERO
        for component in subsets(half):
            if not component & (1 << x) or not component & (1 << y):
                continue
            weight = spin.connected(component, x, y)
            average, square, ratio0 = ratio_moment[component]
            component_covariance += weight * square
            component_avoidance += weight * average**2
            component_free += weight * ratio0**2
        equal("Reflected covariance component formula", component_covariance, correlation - prediction)
        equal("Reflected avoidance component formula", component_avoidance, avoid)
        equal("Free-half component formula", component_free, half_correlation)
        at_least("Strong reflected current comparison", half_correlation * avoid, (correlation - reflected) ** 2)
        at_least("Reflected current factor-two bound", 2 * reflected, hit)
        at_least("Reflected current dominates prediction", hit, prediction)
        strict_hit_prediction += hit > prediction
        at_least("Half-domain correlation monotonicity", correlation, half_correlation)
        if half_correlation:
            at_least("Strong divided reflection bound", correlation - (correlation - reflected) ** 2 / half_correlation, hit)
        else:
            equal("Zero-half-correlation avoidance", avoid, ZERO)
            equal("Zero-half-correlation reflection", reflected, correlation)
            equal("Zero-half-correlation hit", hit, correlation)
            zero_half_positive_full += correlation > 0
        if correlation:
            at_least("Quadratic reflection bound", 2 * reflected - reflected**2 / correlation, hit)
        else:
            equal("Zero full-correlation reflection", reflected, ZERO)
            equal("Zero full-correlation hit", hit, ZERO)

    if graph.name == "mirrored-mixed-field":
        equal("Reflection mixed fields exercised", saw_mixed_field, True)
        at_least("Nonconstant Walsh coefficient exercised", nonconstant_coefficients, 1)
        at_least("Strict reflected ratio comparison exercised", strict_ratio, 1)
        at_least("Strict reflected hit/prediction gap exercised", strict_hit_prediction, 1)
    if graph.name == "mirrored-boundary-path":
        at_least("Boundary-mediated zero-half-correlation case exercised", zero_half_positive_full, 1)
    print(f"{graph.name}: {len(pairs)} reflected pairs, {strict_ratio} strict ratio comparisons, {zero_half_positive_full} boundary-mediated pairs")
    return len(pairs)


def main() -> None:
    graphs = (
        Graph("single-vertex", 1, ()),
        Graph("three-vertex-path", 3, ((0, 1, Fraction(2)), (1, 2, Fraction(3, 2)))),
        Graph("disconnected-zero-edge", 4, ((0, 1, Fraction(5, 3)), (1, 2, ONE))),
        Graph("cycle-mixed-boundary", 5, (
            (0, 1, Fraction(2)), (1, 2, Fraction(3, 2)), (2, 0, Fraction(5, 4)),
            (0, 3, Fraction(3, 2)), (1, 4, Fraction(4, 3)), (2, 3, Fraction(5, 3)),
            (3, 4, Fraction(7, 6)),
        )),
    )
    totals = [check_graph(graph) for graph in graphs]
    print(f"Total: {sum(count for count, _, _ in totals)} exact boundary/pair checks across {len(graphs)} graphs.")
    reflection_fixtures = (
        (Graph("mirrored-three-path", 3, ((0, 1, Fraction(2)), (2, 1, Fraction(2)))), 1, 2, (2, 1, 0)),
        (Graph("mirrored-boundary-path", 5, (
            (0, 2, Fraction(2)), (1, 2, Fraction(3, 2)),
            (3, 2, Fraction(2)), (4, 2, Fraction(3, 2)),
        )), 3, 4, (3, 4, 2, 0, 1)),
        (Graph("mirrored-disconnected", 5, (
            (0, 2, Fraction(2)), (1, 2, ONE), (3, 2, Fraction(2)), (4, 2, ONE),
        )), 3, 4, (3, 4, 2, 0, 1)),
        (Graph("mirrored-mixed-field", 6, (
            (0, 1, Fraction(3, 2)), (4, 5, Fraction(3, 2)),
            (0, 2, Fraction(2)), (4, 2, Fraction(2)),
            (1, 3, Fraction(5, 4)), (5, 3, Fraction(5, 4)), (2, 3, Fraction(4, 3)),
        )), 3, 12, (4, 5, 2, 3, 0, 1)),
    )
    reflection_pairs = sum(check_reflection(*fixture) for fixture in reflection_fixtures)
    print(f"Reflection total: {reflection_pairs} exact pair checks across {len(reflection_fixtures)} mirrored graphs.")
    print("PASS: exact current, clearing, prediction, and reflection checks.")


if __name__ == "__main__":
    main()
