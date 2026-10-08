"""Exact finite support-class replay for the shared-current avoidance law.

Each integer current edge is summed exactly over zero, positive even, and
odd multiplicities.  For exp(J)=a/b these three sums, after a common
2ab multiplier, are 2ab, (a-b)^2, a^2-b^2.  No current-count truncation is
made.  The direct three-current event is evaluated independently of the
partition-ratio formula.  Python standard library only.
"""

from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import prod
import argparse
import json


def frac(x):
    x = F(x)
    return f"{x.numerator}/{x.denominator}"


def component_table(n, edges):
    result = []
    for support in range(1 << len(edges)):
        reach = [1 << v for v in range(n)]
        for e, (a, b) in enumerate(edges):
            if support >> e & 1:
                reach[a] |= 1 << b
                reach[b] |= 1 << a
        for k in range(n):
            for a in range(n):
                if reach[a] >> k & 1:
                    reach[a] |= reach[k]
        result.append(reach)
    return result


def replay(name, n, edges, exponentials, weights):
    m = len(edges)
    edge_classes = []
    for a, b in exponentials:
        assert a >= b > 0
        edge_classes.append((2*a*b, (a-b)**2, a*a-b*b))
    common = prod(2*a*b for a, b in exponentials)
    currents = []
    partition = defaultdict(int)
    for classes in product(range(3), repeat=m):
        mass = prod(edge_classes[e][c] for e, c in enumerate(classes))
        if not mass:
            continue
        boundary = 0
        support = 0
        for e, c in enumerate(classes):
            if c:
                support |= 1 << e
            if c == 2:
                a, b = edges[e]
                boundary ^= (1 << a) | (1 << b)
        currents.append((boundary, support, mass))
        partition[boundary] += mass
    z0 = partition[0]
    source_total = sum(weights[a]*weights[b]*partition[(1 << a) ^ (1 << b)]
                       for a in range(n) for b in range(n))
    variance = F(source_total, z0)
    comps = component_table(n, edges)

    # Equal physical marks keep their actual root.  A distinct pair has
    # two ordered representations with the same positive component.
    sources = defaultdict(int)
    vacua = defaultdict(int)
    for boundary, support, mass in currents:
        if boundary == 0:
            vacua[support] += mass
            for a in range(n):
                sources[(support, a)] += weights[a]**2 * mass
        elif boundary.bit_count() == 2:
            a, b = [v for v in range(n) if boundary >> v & 1]
            assert comps[support][a] >> b & 1
            sources[(support, a)] += 2*weights[a]*weights[b]*mass
    assert sum(sources.values()) == source_total
    assert sum(vacua.values()) == z0

    q_mass = defaultdict(int)
    for (s1, a), w1 in sources.items():
        for s2, w2 in vacua.items():
            q_mass[comps[s1 | s2][a]] += w1*w2
    q = {c: F(v, source_total*z0) for c, v in q_mass.items()}
    assert sum(q.values()) == 1
    augmented = sum(p*q[d] for c, p in q.items() for d in q if c & d)

    # Direct native two-source and shared three-current probabilities.
    native_raw = 0
    shared_raw = 0
    event_extra_raw = 0
    direct_triples = 0
    for (s1, a), w1 in sources.items():
        for (s3, c), w3 in sources.items():
            target = comps[s1 | s3][c]
            native = bool(target >> a & 1)
            if native:
                native_raw += w1*w3
            for s2, w2 in vacua.items():
                direct_triples += 1
                shared = bool(comps[s1 | s2][a] & target)
                assert not native or shared
                if shared:
                    shared_raw += w1*w2*w3
                    if not native:
                        event_extra_raw += w1*w2*w3
    delta_event = F(native_raw, source_total**2)
    rho = F(shared_raw, source_total**2*z0)
    extra = F(event_extra_raw, source_total**2*z0)
    assert rho == delta_event + extra

    # Independent spin enumeration, including every conditional pin law.
    spins = []
    for bits in product((-1, 1), repeat=n):
        mass = prod(a*a if bits[u] == bits[v] else b*b
                    for (u, v), (a, b) in zip(edges, exponentials))
        x = sum(w*s for w, s in zip(weights, bits))
        spins.append((bits, mass, x))
    spin_z = sum(m for _, m, _ in spins)
    assert sum(m*x for _, m, x in spins) == 0
    v_spin = F(sum(m*x*x for _, m, x in spins), spin_z)
    fourth = F(sum(m*x**4 for _, m, x in spins), spin_z)
    delta_spin = (3*v_spin*v_spin-fourth)/(2*v_spin*v_spin)
    assert v_spin == variance
    assert delta_spin == delta_event
    predictions = {}
    for pinset in range(1 << n):
        records = defaultdict(lambda: [0, 0])
        for bits, mass, x in spins:
            key = tuple(bits[v] for v in range(n) if pinset >> v & 1)
            records[key][0] += mass
            records[key][1] += mass*x
        predictions[pinset] = sum(F(y*y, z) for z, y in records.values())/spin_z
    full_prediction = sum(p*predictions[c]/variance for c, p in q.items())
    marks_prediction = sum(
        F(weights[a]*weights[b]*partition[(1 << a) ^ (1 << b)], source_total)
        * predictions[(1 << a) | (1 << b)]/variance
        for a in range(n) for b in range(n))
    assert marks_prediction <= delta_spin <= full_prediction <= augmented

    # Current vacuum partitions on every induced vertex subset.  Zero
    # classes on missing edges have weight 2ab, so division by the same
    # full-graph common factor leaves the true induced partition.
    z_by_vertices = {}
    for vertices in range(1 << n):
        allowed = sum(1 << e for e, (a, b) in enumerate(edges)
                      if vertices >> a & 1 and vertices >> b & 1)
        z_by_vertices[vertices] = F(sum(mass for boundary, support, mass in currents
                                        if boundary == 0 and not support & ~allowed), common)
    all_vertices = (1 << n)-1
    z = z_by_vertices[all_vertices]
    avoid0 = F(0)
    avoid1 = F(0)
    avoid2 = F(0)
    square = F(0)
    nontrivial_ratios = []
    for c, pc in q.items():
        for d, pd in q.items():
            if c & d:
                continue
            r = (z*z_by_vertices[all_vertices ^ (c | d)]
                 / (z_by_vertices[all_vertices ^ c]*z_by_vertices[all_vertices ^ d]))
            assert r >= 1
            mass = pc*pd
            avoid0 += mass
            avoid1 += mass*r
            avoid2 += mass*r*r
            square += mass*(r-1)**2
            if r > 1:
                nontrivial_ratios.append({"C": c, "D": d, "r": frac(r)})
    assert avoid0 == 1-augmented
    assert avoid1 == 1-rho
    assert avoid2 == 1-delta_spin
    assert square == 2*rho-augmented-delta_spin
    assert (1-rho)**2 <= (1-augmented)*(1-delta_spin)
    assert delta_spin <= rho <= augmented
    assert augmented <= 2*rho-delta_spin
    affinity_squared = ((1-rho)**2/((1-augmented)*(1-delta_spin))
                        if augmented < 1 and delta_spin < 1 else None)
    return {
        "name": name, "vertices": n, "edges": edges,
        "exp_J": exponentials, "weights": weights,
        "edge_support_classes": len(currents),
        "aggregated_source_records": len(sources),
        "aggregated_vacuum_records": len(vacua),
        "direct_three_current_records": direct_triples,
        "Q_component_distribution": {str(c): frac(p) for c, p in sorted(q.items())},
        "variance": frac(variance), "delta_spin_and_native_event": frac(delta_spin),
        "A_independent_augmented": frac(augmented), "rho_direct_shared_current": frac(rho),
        "rho_minus_delta_direct_extra_event": frac(extra),
        "square_remainder": frac(square),
        "normalized_avoidance_affinity_squared": frac(affinity_squared) if affinity_squared is not None else None,
        "marks_prediction_over_V": frac(marks_prediction),
        "full_component_prediction_over_V": frac(full_prediction),
        "partition_avoidance_moments": [frac(x) for x in (avoid0, avoid1, avoid2)],
        "strict_ratio_records": nontrivial_ratios,
        "all_exact_checks_passed": True,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    fixtures = [
        ("single_edge_repeated_marks", 2, [(0, 1)], [(2, 1)], [1, 1]),
        ("triangle_uniform", 3, [(0, 1), (1, 2), (2, 0)], [(2, 1)]*3, [1, 1, 1]),
        ("triangle_nonuniform", 3, [(0, 1), (1, 2), (2, 0)], [(2, 1), (3, 2), (4, 3)], [1, 2, 1]),
        ("square_nonuniform", 4, [(0, 1), (1, 2), (2, 3), (3, 0)], [(2, 1), (3, 2), (5, 4), (7, 5)], [1, 2, 3, 1]),
        ("disconnected_zero_edge", 3, [(0, 1), (1, 2)], [(2, 1), (1, 1)], [1, 2, 1]),
    ]
    results = [replay(*fixture) for fixture in fixtures]
    report = {
        "method": "Exact rational zero/positive-even/odd current sums, direct shared-current events, and separate complete spin enumeration",
        "no_integer_current_truncation": True,
        "scope": "Finite fixtures verify formulas and implementation, not the arbitrary-graph proof or any critical estimate",
        "fixtures": results, "all_exact_checks_passed": True,
    }
    with open(args.output, "w", encoding="utf-8") as handle:
        json.dump(report, handle, ensure_ascii=False, indent=2)
        handle.write("\n")
    print(json.dumps({"fixtures": len(results), "all_exact_checks_passed": True,
                      "single_edge": {k: results[0][k] for k in
                                      ("delta_spin_and_native_event", "A_independent_augmented",
                                       "rho_direct_shared_current", "square_remainder")}}, indent=2))


if __name__ == "__main__":
    main()
