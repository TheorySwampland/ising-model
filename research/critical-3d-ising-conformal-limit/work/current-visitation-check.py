#!/usr/bin/env python3
"""Exact finite-graph checks for current-visitation-identity.md.

Run from the repository root with:
    uv run python research/critical-3d-ising-conformal-limit/work/current-visitation-check.py

The spin side enumerates spin configurations with integer weight
prod_e (q_e + p_e sigma_a sigma_b), where tanh(J_e) = p_e/q_e.
The current side independently enumerates the five possible combinations of
two current parities and their union support. After removing cosh(J_e)^2,
their weights, multiplied by q_e^2, are:

    state  support  parity  integer weight
      0    closed     00    q_e^2 - p_e^2
      1    open       00    p_e^2
      2    open       11    p_e^2
      3    open       10    p_e*q_e
      4    open       01    p_e*q_e

All arithmetic is integer or Fraction. No external package or file is used.
These finite checks verify the identities on the stated examples; the note
contains the general proof.
"""

from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations, product
from math import prod


@dataclass(frozen=True)
class Graph:
    name: str
    order: int
    edges: tuple[tuple[int, int], ...]
    tau: tuple[Fraction, ...]
    tests: tuple[tuple[int, ...], ...]

    @property
    def full_mask(self) -> int:
        return (1 << self.order) - 1


@dataclass(frozen=True)
class SpinMoments:
    partition: int
    chi: Fraction
    fourth: Fraction
    mixed_first: tuple[Fraction, ...]
    mixed_third: tuple[Fraction, ...]

    @property
    def defect(self) -> Fraction:
        return 3 * self.chi**2 - self.fourth


@dataclass
class CurrentMasses:
    states: int
    source_mass: list[int]
    connection_mass: list[int]
    visitation_mass: list[list[int]]
    complement_mass: list[dict[int, int]]


def vertices(mask: int):
    """Yield the set bits of a vertex mask."""
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def equal(label: str, actual: Fraction | int, expected: Fraction | int) -> None:
    if actual != expected:
        raise AssertionError(f"{label}: {actual} != {expected}")


def at_least(label: str, actual: Fraction, lower: Fraction | int) -> None:
    if actual < lower:
        raise AssertionError(f"{label}: {actual} < {lower}")


def spin_moments(graph: Graph, f: tuple[int, ...], mask: int) -> SpinMoments:
    """Enumerate Ising spins on the induced domain, including an empty one.

    Powers of M automatically include every ordered repeated-label term.
    Spins outside the induced domain are assigned zero only as bookkeeping;
    they do not participate in a spin weight or in M.
    """
    active = tuple(vertices(mask))
    edges = [
        (a, b, tau.numerator, tau.denominator)
        for (a, b), tau in zip(graph.edges, graph.tau)
        if (mask >> a) & 1 and (mask >> b) & 1
    ]
    partition = second = fourth = 0
    mixed_first = [0] * graph.order
    mixed_third = [0] * graph.order
    for signs in product((-1, 1), repeat=len(active)):
        spin = [0] * graph.order
        for v, sign in zip(active, signs):
            spin[v] = sign
        weight = prod(q + p * spin[a] * spin[b] for a, b, p, q in edges)
        magnetization = sum(f[v] * spin[v] for v in active)
        partition += weight
        second += weight * magnetization**2
        fourth += weight * magnetization**4
        for v in active:
            mixed_first[v] += weight * magnetization * spin[v]
            mixed_third[v] += weight * magnetization**3 * spin[v]
    return SpinMoments(
        partition,
        Fraction(second, partition),
        Fraction(fourth, partition),
        tuple(Fraction(value, partition) for value in mixed_first),
        tuple(Fraction(value, partition) for value in mixed_third),
    )


def scaled_parity_partition(graph: Graph) -> int:
    """Return Z_hat^empty * prod_e q_e by explicit parity enumeration."""
    result = 0
    for parity in range(1 << len(graph.edges)):
        boundary = 0
        weight = 1
        for index, ((a, b), tau) in enumerate(zip(graph.edges, graph.tau)):
            if (parity >> index) & 1:
                boundary ^= (1 << a) | (1 << b)
                weight *= tau.numerator
            else:
                weight *= tau.denominator
        if boundary == 0:
            result += weight
    return result


def support_components(graph: Graph, support: int) -> tuple[int, ...]:
    parent = list(range(graph.order))

    def root(v: int) -> int:
        while parent[v] != v:
            v = parent[v]
        return v

    for index, (a, b) in enumerate(graph.edges):
        if (support >> index) & 1:
            parent[root(a)] = root(b)
    components: dict[int, int] = defaultdict(int)
    for v in range(graph.order):
        components[root(v)] |= 1 << v
    return tuple(components.values())


def current_masses(graph: Graph) -> CurrentMasses:
    """Sum source and sourceless component masses over five edge states.

    For one current, a two-label source boundary can be empty or contain
    two vertices. The ordered label weight in a component S is respectively
    sum_{x in S} f_x^2 or 2*f_a*f_b. This explicitly includes x=y, not just
    four distinct labels.
    """
    components_by_support = [
        support_components(graph, support)
        for support in range(1 << len(graph.edges))
    ]
    edge_boundaries = [(1 << a) | (1 << b) for a, b in graph.edges]
    edge_weights = [
        (q * q - p * p, p * p, p * p, p * q, p * q)
        for tau in graph.tau
        for p, q in [(tau.numerator, tau.denominator)]
    ]
    first_parity = (0, 0, 1, 1, 0)
    second_parity = (0, 0, 1, 0, 1)
    square_sum = [
        [sum(f[v] ** 2 for v in vertices(mask)) for mask in range(1 << graph.order)]
        for f in graph.tests
    ]
    pair_weight = []
    for f in graph.tests:
        weights = {0: sum(value**2 for value in f)}
        for a, b in combinations(range(graph.order), 2):
            weights[(1 << a) | (1 << b)] = 2 * f[a] * f[b]
        pair_weight.append(weights)

    masses = CurrentMasses(
        states=0,
        source_mass=[0] * len(graph.tests),
        connection_mass=[0] * len(graph.tests),
        visitation_mass=[[0] * graph.order for _ in graph.tests],
        complement_mass=[defaultdict(int) for _ in range(graph.order)],
    )
    for states in product(range(5), repeat=len(graph.edges)):
        masses.states += 1
        first_boundary = second_boundary = support = 0
        weight = 1
        for index, state in enumerate(states):
            weight *= edge_weights[index][state]
            if state != 0:
                support |= 1 << index
            if first_parity[state]:
                first_boundary ^= edge_boundaries[index]
            if second_parity[state]:
                second_boundary ^= edge_boundaries[index]
        components = components_by_support[support]

        # This distribution belongs to an independent pair of sourceless
        # currents, not to the four-source connection-conditioned law.
        if first_boundary == second_boundary == 0:
            for component in components:
                complement = graph.full_mask ^ component
                for v in vertices(component):
                    masses.complement_mass[v][complement] += weight

        if first_boundary.bit_count() > 2 or second_boundary.bit_count() > 2:
            continue
        for test_index, pairs in enumerate(pair_weight):
            masses.source_mass[test_index] += (
                weight * pairs[first_boundary] * pairs[second_boundary]
            )
            for component in components:
                if first_boundary & ~component or second_boundary & ~component:
                    continue
                first_labels = (
                    square_sum[test_index][component]
                    if first_boundary == 0
                    else pairs[first_boundary]
                )
                second_labels = (
                    square_sum[test_index][component]
                    if second_boundary == 0
                    else pairs[second_boundary]
                )
                connected = weight * first_labels * second_labels
                masses.connection_mass[test_index] += connected
                for v in vertices(component):
                    masses.visitation_mass[test_index][v] += connected
    return masses


def verify_graph(graph: Graph) -> tuple[int, int]:
    if len(graph.edges) != len(graph.tau):
        raise ValueError("Each edge needs a coupling.")
    if any(not 0 < tau < 1 for tau in graph.tau):
        raise ValueError("The fixtures require positive finite couplings.")
    for f in graph.tests:
        if len(f) != graph.order or not any(f) or any(value < 0 for value in f):
            raise ValueError("Each test must be nonzero and nonnegative.")

    z = scaled_parity_partition(graph)
    masses = current_masses(graph)
    for v, distribution in enumerate(masses.complement_mass):
        equal(f"{graph.name}, root {v}: sourceless normalization", sum(distribution.values()), z**2)

    root_checks = 0
    for test_index, f in enumerate(graph.tests):
        moments = spin_moments(graph, f, graph.full_mask)
        chi, fourth, defect = moments.chi, moments.fourth, moments.defect
        equal("spin/parity partition normalization", moments.partition, (1 << graph.order) * z)
        equal("weighted source mass", Fraction(masses.source_mass[test_index], z**2), chi**2)
        equal("connected mass U/2", Fraction(2 * masses.connection_mass[test_index], z**2), defect)

        domain_moments = {
            mask: spin_moments(graph, f, mask)
            for mask in {mask for distribution in masses.complement_mass for mask in distribution}
        }
        visitation = []
        for v, distribution in enumerate(masses.complement_mass):
            label = f"{graph.name}, f={f}, root={v}"
            mean_chi = mean_chi_squared = mean_fourth = Fraction(0)
            for mask, weight in distribution.items():
                probability = Fraction(weight, z**2)
                domain = domain_moments[mask]
                mean_chi += probability * domain.chi
                mean_chi_squared += probability * domain.chi**2
                mean_fourth += probability * domain.fourth
            mu = Fraction(masses.visitation_mass[test_index][v], z**2)
            visitation.append(mu)
            fv = moments.mixed_first[v]
            a3 = moments.mixed_third[v]
            dv = 3 * chi * fv - a3
            variance = mean_chi_squared - mean_chi**2
            mean_defect = 3 * mean_chi_squared - mean_fourth

            equal(label + ": two-point factorization", mean_chi, chi - fv**2)
            equal(label + ": defect factorization", defect - mean_defect, 2 * mu)
            equal(label + ": label counting", 4 * fv * a3, 2 * (fourth - mean_fourth) + 2 * mu)
            equal(label + ": visitation identity", mu, 2 * fv * dv - 3 * fv**4 - 3 * variance)
            at_least(label + ": variance", variance, 0)
            at_least(label + ": visitation", mu, 0)
            root_checks += 1

        conditional_mass = sum(
            Fraction(2 * f[v], 1) * visitation[v] / (defect * moments.mixed_first[v])
            for v in range(graph.order)
            if f[v] > 0
        )
        at_least("conditional weighted mass <= 4", Fraction(4), conditional_mass)
        diagonal_bound = Fraction(3, 2) * sum(
            f[v] * moments.mixed_first[v] ** 3 for v in range(graph.order)
        )
        jensen_bound = Fraction(3, 2) * chi**3 / sum(f) ** 2
        at_least("defect diagonal bound", defect, diagonal_bound)
        at_least("weighted Jensen bound", diagonal_bound, jensen_bound)
        event_probability = defect / (2 * chi**2)
        rarity_bound = Fraction(3, 4) * chi / sum(f) ** 2
        at_least("event probability bound", event_probability, rarity_bound)
        support_size = sum(value > 0 for value in f)
        at_least("support-size rarity bound", rarity_bound, Fraction(3, 4 * support_size))

    print(
        f"PASS {graph.name}: {masses.states:,} parity/support states; "
        f"{len(graph.tests)} spin tests; {root_checks} root checks"
    )
    return masses.states, root_checks


def main() -> None:
    graphs = (
        Graph(
            "nonuniform K4",
            4,
            tuple(combinations(range(4), 2)),
            tuple(
                Fraction(p, q)
                for p, q in ((1, 100), (1, 2), (9, 10), (1, 2), (1, 100), (9, 10))
            ),
            ((1, 2, 3, 4), (1, 0, 0, 0)),
        ),
        Graph(
            "nonuniform domino",
            6,
            ((0, 1), (1, 2), (2, 5), (5, 4), (4, 3), (3, 0), (1, 4)),
            tuple(
                Fraction(p, q)
                for p, q in (
                    (9, 10), (1, 100), (1, 2), (1, 100), (9, 10), (1, 100), (1, 2)
                )
            ),
            ((3, 1, 0, 2, 0, 4), (0, 0, 1, 0, 0, 0)),
        ),
    )
    results = [verify_graph(graph) for graph in graphs]
    print(
        f"PASS all exact checks: {sum(states for states, _ in results):,} states, "
        f"{sum(roots for _, roots in results)} root/test combinations; "
        "single-site tests include fully repeated source labels"
    )


if __name__ == "__main__":
    main()
