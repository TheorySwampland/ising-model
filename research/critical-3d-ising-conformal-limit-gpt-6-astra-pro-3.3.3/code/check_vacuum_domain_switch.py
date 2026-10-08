"""Exact mixed-domain vacuum sums and bounded binomial-coloring checks.

The support-class sum is exact over all integer multiplicities.  The
separate total-multigraph calculation is explicitly bounded by the
reported per-edge maximum and checks the coefficient involution.
"""

from fractions import Fraction as F
from itertools import product
from math import comb, prod
import argparse
import json


def frac(x):
    x = F(x)
    return f"{x.numerator}/{x.denominator}"


def partition_table(n, edges):
    result = []
    for support in range(1 << len(edges)):
        parent = list(range(n))
        def root(v):
            while parent[v] != v:
                v = parent[v]
            return v
        for e, (a, b) in enumerate(edges):
            if support >> e & 1:
                parent[root(a)] = root(b)
        blocks = {}
        for v in range(n):
            r = root(v)
            blocks[r] = blocks.get(r, 0) | (1 << v)
        result.append(tuple(blocks.values()))
    return result


def masks(n, edges, assignment):
    s = sum(1 << v for v, a in enumerate(assignment) if a == 1)
    t = sum(1 << v for v, a in enumerate(assignment) if a == 2)
    u = ((1 << n)-1) ^ (s | t)
    eu = sum(1 << e for e, (a, b) in enumerate(edges) if u >> a & 1 and u >> b & 1)
    est = sum(1 << e for e, (a, b) in enumerate(edges)
              if (s >> a & 1 and t >> b & 1) or (t >> a & 1 and s >> b & 1))
    return s, t, u, eu, est


def obstruction(edges, counts_parity, support, s, u, eu, est, components):
    if support & est:
        return True
    q = 0
    for e, (a, b) in enumerate(edges):
        if counts_parity[e]:
            if s >> a & 1 and u >> b & 1:
                q ^= 1 << b
            if s >> b & 1 and u >> a & 1:
                q ^= 1 << a
    return any((block & q).bit_count() % 2 for block in components[support & eu])


def exact_vacuum_sums(name, n, edges, exponentials):
    edge_weights = [(2*a*b, (a-b)**2, a*a-b*b) for a, b in exponentials]
    currents = []
    for classes in product(range(3), repeat=len(edges)):
        mass = prod(ws[c] for ws, c in zip(edge_weights, classes))
        if not mass:
            continue
        boundary = 0
        support = 0
        odd = []
        for e, ((a, b), c) in enumerate(zip(edges, classes)):
            if c:
                support |= 1 << e
            odd.append(c == 2)
            if c == 2:
                boundary ^= (1 << a) ^ (1 << b)
        if boundary == 0:
            currents.append((support, tuple(odd), mass))
    all_vertices = (1 << n)-1
    z = {}
    allowed = {}
    for vertices in range(1 << n):
        es = sum(1 << e for e, (a, b) in enumerate(edges)
                 if vertices >> a & 1 and vertices >> b & 1)
        allowed[vertices] = es
        z[vertices] = sum(mass for support, odd, mass in currents if not support & ~es)
    components = partition_table(n, edges)
    rows = []
    evaluations = 0
    for assignment in product(range(3), repeat=n):
        s, t, u, eu, est = masks(n, edges, assignment)
        exterior = [record for record in currents if not record[0] & ~eu]
        total = z[all_vertices]*z[u]
        target = z[all_vertices ^ s]*z[all_vertices ^ t]
        obstruction_mass = 0
        for support_a, odd_a, mass_a in currents:
            for support_b, odd_b, mass_b in exterior:
                evaluations += 1
                odd_total = tuple(a != b for a, b in zip(odd_a, odd_b))
                if obstruction(edges, odd_total, support_a | support_b,
                               s, u, eu, est, components):
                    obstruction_mass += mass_a*mass_b
        assert total-target == obstruction_mass
        assert 0 <= obstruction_mass < total
        if s == 0 or t == 0:
            assert obstruction_mass == 0
        if s and t:
            rows.append({"S": s, "T": t, "U": u,
                         "h_direct_obstruction": frac(F(obstruction_mass, total)),
                         "r_partition_ratio": frac(F(total, target))})
    return {"name": name, "vertices": n, "edges": edges, "exp_J": exponentials,
            "vacuum_support_classes": len(currents),
            "all_ordered_disjoint_set_pairs": 3**n,
            "direct_mixed_current_evaluations": evaluations,
            "nonempty_set_pairs": rows,
            "all_exact_checks_passed": True}


def boundary(edges, counts):
    q = 0
    for (a, b), count in zip(edges, counts):
        if count % 2:
            q ^= (1 << a) ^ (1 << b)
    return q


def coefficient_check(name, n, edges, maximum):
    components = partition_table(n, edges)
    totals = 0
    records = 0
    obstructed_positive = 0
    unobstructed_positive = 0
    for counts in product(range(maximum+1), repeat=len(edges)):
        if boundary(edges, counts):
            continue
        totals += 1
        support = sum(1 << e for e, c in enumerate(counts) if c)
        odd = tuple(c % 2 for c in counts)
        for assignment in product(range(3), repeat=n):
            s, t, u, eu, est = masks(n, edges, assignment)
            left_ranges = [range(count+1) if eu >> e & 1 else (0,)
                           for e, count in enumerate(counts)]
            left = 0
            for second in product(*left_ranges):
                if boundary(edges, second) == 0:
                    left += prod(comb(count, k) for count, k in zip(counts, second))
            right = 0
            if not support & est:
                ranges = []
                for e, ((a, b), count) in enumerate(zip(edges, counts)):
                    if eu >> e & 1:
                        ranges.append(range(count+1))
                    elif s >> a & 1 or s >> b & 1:
                        ranges.append((count,))
                    else:
                        ranges.append((0,))
                for second in product(*ranges):
                    if boundary(edges, second) == 0:
                        right += prod(comb(count, k) for count, k in zip(counts, second))
            bad = obstruction(edges, odd, support, s, u, eu, est, components)
            assert right == (0 if bad else left)
            records += 1
            if left:
                if bad:
                    obstructed_positive += 1
                else:
                    unobstructed_positive += 1
    return {"name": name, "vertices": n, "edges": edges,
            "maximum_total_multiplicity_per_edge": maximum,
            "even_boundary_total_multigraphs": totals,
            "total_and_disjoint_set_records": records,
            "positive_left_obstructed_records": obstructed_positive,
            "positive_left_unobstructed_records": unobstructed_positive,
            "all_binomial_coloring_checks_passed": True}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    fixtures = [
        ("single_edge", 2, [(0, 1)], [(2, 1)]),
        ("triangle", 3, [(0, 1), (1, 2), (2, 0)], [(2, 1)]*3),
        ("nonuniform_square", 4, [(0, 1), (1, 2), (2, 3), (3, 0)], [(2, 1), (3, 2), (5, 4), (7, 5)]),
        ("zero_edge_disconnect", 3, [(0, 1), (1, 2)], [(2, 1), (1, 1)]),
    ]
    coefficients = [
        ("single_edge", 2, [(0, 1)], 5),
        ("triangle", 3, [(0, 1), (1, 2), (2, 0)], 3),
        ("square", 4, [(0, 1), (1, 2), (2, 3), (3, 0)], 2),
    ]
    result = {
        "method": "Exact rational full support-class sums plus separately bounded total-multigraph binomial colorings",
        "support_class_sums_have_no_count_truncation": True,
        "coefficient_checks_are_bounded_as_reported": True,
        "scope": "Finite loopless fixtures; no general proof or critical bound inferred from enumeration",
        "vacuum_fixtures": [exact_vacuum_sums(*f) for f in fixtures],
        "coefficient_fixtures": [coefficient_check(*f) for f in coefficients],
        "all_exact_checks_passed": True,
    }
    with open(args.output, "w", encoding="utf-8") as handle:
        json.dump(result, handle, ensure_ascii=False, indent=2)
        handle.write("\n")
    print(json.dumps({"vacuum_fixtures": len(fixtures), "coefficient_fixtures": len(coefficients),
                      "set_pairs": sum(r["all_ordered_disjoint_set_pairs"] for r in result["vacuum_fixtures"]),
                      "coefficient_records": sum(r["total_and_disjoint_set_records"] for r in result["coefficient_fixtures"]),
                      "all_exact_checks_passed": True}, indent=2))


if __name__ == "__main__":
    main()
