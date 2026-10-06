"""Finite exact counterchecks for two tempting odd-port ratio inequalities.

All exp(J_e) are rational and greater than one.  Enumerating every spin state
therefore gives exact rational zero-field ferromagnetic correlations.
"""

from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import argparse
import json


def multiply(values):
    out = Q(1)
    for value in values:
        out *= value
    return out


def correlations(vertices, edges, exp_couplings):
    data = []
    for sigma in product((-1, 1), repeat=len(vertices)):
        weight = multiply(q ** (sigma[u] * sigma[v])
                          for (u, v), q in zip(edges, exp_couplings))
        data.append((sigma, weight))
    normalizer = sum(w for _, w in data)
    cache = {}

    def g(source):
        source = frozenset(source)
        if source not in cache:
            cache[source] = sum(w * multiply(s[v] for v in source)
                                for s, w in data) / normalizer
        return cache[source]

    return g


def exact_record(vertices, edges, exp_couplings, u, v, ports):
    assert frozenset((u, v)) in {frozenset(e) for e in edges}
    assert all(q > 1 for q in exp_couplings)
    ports = frozenset(ports)
    assert len(ports) % 2 == 1 and not ports.intersection((u, v))
    g = correlations(vertices, edges, exp_couplings)
    f = {x: g(ports | {x}) for x in (u, v)}
    h = {p: g(ports - {p}) for p in ports}
    pair_ratios = {p: g((u, p)) / g((v, p)) for p in sorted(ports)}
    omega = {x: {p: g((x, p)) * h[p] / f[x] for p in ports} for x in (u, v)}
    multiplicity = {x: sum(omega[x].values()) for x in (u, v)}
    defects = {x: f[x] * (multiplicity[x] - 1) for x in (u, v)}
    for x in (u, v):
        assert all(0 < value <= 1 for value in omega[x].values())
        assert 1 <= multiplicity[x] <= len(ports)
    ratio = f[u] / f[v]
    upper = sum(omega[v][p] * pair_ratios[p] for p in ports)
    lower = 1 / sum(omega[u][p] / pair_ratios[p] for p in ports)
    assert lower <= ratio <= upper
    convex_factor = sum(omega[v][p] * pair_ratios[p] for p in ports) / multiplicity[v]
    assert min(pair_ratios.values()) <= convex_factor <= max(pair_ratios.values())
    assert ratio == convex_factor * multiplicity[v] / multiplicity[u]
    signed_pair_difference = sum((g((u, p)) - g((v, p))) * h[p] for p in ports)
    assert f[u] - f[v] == signed_pair_difference - (defects[u] - defects[v])
    absolute_pair_bound = sum(abs(g((u, p)) - g((v, p))) * h[p] for p in ports)
    absolute_multipoint_difference = abs(f[u] - f[v])
    return {
        "vertices": vertices, "edges": edges,
        "exp_couplings": [str(q) for q in exp_couplings],
        "adjacent_moved_vertices": [u, v], "odd_ports": sorted(ports),
        "multipoint_ratio": str(ratio),
        "pair_ratios": {str(p): str(value) for p, value in pair_ratios.items()},
        "multiplicities": {str(x): str(value) for x, value in multiplicity.items()},
        "convex_factor": str(convex_factor),
        "weighted_lower_bound": str(lower), "weighted_upper_bound": str(upper),
        "weighted_identity_exact": True,
        "absolute_multipoint_difference": str(absolute_multipoint_difference),
        "proposed_absolute_pair_bound": str(absolute_pair_bound),
        "absolute_ratio_decimal": float(absolute_multipoint_difference / absolute_pair_bound),
    }, g, ratio, pair_ratios, absolute_multipoint_difference, absolute_pair_bound


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    edges = ((0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (0, 2), (1, 3))
    exp_j = tuple(map(Q, ("3", "3/2", "2", "2", "3", "3/2", "3/2")))
    first, g, ratio, pair_ratios, _, _ = exact_record(tuple(range(5)), edges, exp_j, 1, 3, (0, 2, 4))
    assert ratio == Q(4811, 4945)
    assert pair_ratios == {0: Q(5773, 5315), 2: Q(25769, 26215), 4: Q(1063, 1061)}
    assert ratio < min(pair_ratios.values())
    first["strict_convex_envelope_failure"] = True
    # Independently check every spin correlation by the binary high-temperature
    # expansion on this small graph.
    t = tuple((q * q - 1) / (q * q + 1) for q in exp_j)
    partition = {}
    for eta in product((0, 1), repeat=len(edges)):
        source = set()
        for on, edge in zip(eta, edges):
            if on:
                source.symmetric_difference_update(edge)
        source = frozenset(source)
        partition[source] = partition.get(source, Q(0)) + multiply(a ** b for a, b in zip(t, eta))
    for source, value in partition.items():
        assert g(source) == value / partition[frozenset()]
    first["independent_high_temperature_checks"] = len(partition)

    # A second, fully exact fixture also defeats the proposed absolute-value
    # domination.  These rationals are fixed input, not numerical tolerances.
    dense_edges = ((0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4),
                   (0, 5), (1, 5), (2, 5), (3, 5), (4, 5),
                   (2, 3), (2, 4), (3, 4), (0, 1))
    dense_exp_j = tuple(map(Q, (
        "130861/100000", "17469/12500", "71713/50000", "67493/50000",
        "74591/50000", "20609/12500", "20609/12500", "110517/100000",
        "110517/100000", "6107/5000", "74591/50000", "6107/5000",
        "110517/100000", "67493/50000", "6107/5000",
    )))
    second, _, ratio, pair_ratios, lhs, rhs = exact_record(tuple(range(6)), dense_edges, dense_exp_j, 0, 1, (2, 3, 4))
    assert lhs > 500 * rhs
    assert ratio < 1 < min(pair_ratios.values())
    second["absolute_domination_failure_factor_greater_than_500"] = True
    second["multipoint_and_every_pair_response_have_opposite_signs"] = True

    result = {
        "all_checks_exact": True,
        "scope": "finite nonuniform zero-field ferromagnets; no homogeneous critical cubic counterexample",
        "convex_envelope_counterexample": first,
        "absolute_difference_counterexample": second,
    }
    encoded = json.dumps(result, indent=2) + "\n"
    if args.output:
        args.output.write_text(encoded)
    print(encoded, end="")


if __name__ == "__main__":
    main()
