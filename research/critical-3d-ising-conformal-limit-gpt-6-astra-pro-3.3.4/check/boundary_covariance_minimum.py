"""Exact finite calibrations for boundary-covariance-minimum.md.

All arithmetic is Fraction. These finite checks validate identities and scope;
the universal comparison is proved analytically in the manuscript.
Run with: uv run python boundary_covariance_minimum.py
"""
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path
import hashlib
import json

COUNTS = {}


def check(name, truth):
    if not truth:
        raise AssertionError(name)
    COUNTS[name] = COUNTS.get(name, 0) + 1


def configs(vertices):
    return [dict(zip(vertices, s)) for s in product((-1, 1), repeat=len(vertices))]


def induced_z(vertices, edges, pins=None, doubled=False):
    pins = pins or {}
    free = sorted(set(vertices) - set(pins))
    z = F(0)
    for s in configs(free):
        s.update(pins)
        w = F(1)
        for u, v, r in edges:
            if u in vertices and v in vertices:
                # r=e^(2J); doubled physical weight is r^(sigma_u sigma_v).
                power = s[u] * s[v] if doubled else int(s[u] == s[v])
                w *= r ** power
        z += w
    return z


def direct_law(n, edges, pins=None, fields=None):
    pins = pins or {}
    fields = fields or {}
    law = []
    for s in configs(sorted(set(range(n)) - set(pins))):
        s.update(pins)
        w = F(1)
        for u, v, r in edges:
            w *= r ** int(s[u] == s[v])
        for i, q in fields.items():
            # q=e^(2h), which is allowed below 1 for a negative field.
            w *= q ** int(s[i] == 1)
        law.append((s, w))
    z = sum(w for _, w in law)
    return [(s, w / z) for s, w in law]


def moment(law, indices):
    return sum(w * product_at(s, indices) for s, w in law)


def product_at(s, indices):
    ans = 1
    for i in indices:
        ans *= s[i]
    return ans


def covariance(law, x, y):
    return moment(law, (x, y)) - moment(law, (x,)) * moment(law, (y,))


def free_g(vertices, edges, x, y):
    if x not in vertices or y not in vertices:
        return F(0)
    if x == y:
        return F(1)
    z = F(0)
    numerator = F(0)
    for s in configs(sorted(vertices)):
        w = F(1)
        for u, v, r in edges:
            if u in vertices and v in vertices:
                w *= r ** (s[u] * s[v])
        z += w
        numerator += w * s[x] * s[y]
    return numerator / z


def fk_ratio(vertices, edges, pins):
    """Real-edge compatibility; boundary wiring is used only in the weight."""
    retained = [(u, v, r) for u, v, r in edges if u in vertices and v in vertices]
    numerator = F(0)
    denominator = F(0)
    for bits in product((0, 1), repeat=len(retained)):
        parent = {i: i for i in vertices}
        def root(i):
            while parent[i] != i:
                i = parent[i]
            return i
        w = F(1)
        for bit, (u, v, r) in zip(bits, retained):
            if bit:
                parent[root(u)] = root(v)
                w *= r * r - 1
        groups = {}
        for i in vertices:
            groups.setdefault(root(i), []).append(i)
        k0 = sum(not any(i in pins for i in group) for group in groups.values())
        w *= 2 ** k0
        compatible = all(len({pins[i] for i in group if i in pins}) <= 1
                         for group in groups.values())
        denominator += w
        if compatible:
            numerator += w
    return numerator / denominator


def allocation_case(name, n, edges, boundary, verify_fk=True, verify_replicas=True):
    b = set(boundary)
    d = set(range(n)) - b
    sites = sorted(d)
    subsets = [frozenset(i for i, bit in zip(sites, bits) if bit)
               for bits in product((0, 1), repeat=len(sites))]
    plus = dict.fromkeys(b, 1)
    zp = {a: induced_z(set(a) | b, edges, plus, True) for a in subsets}
    zd = {a: induced_z(d - a, edges, doubled=True) for a in subsets}
    wp = {a: zp[a] * zd[a] for a in subsets}
    sum_wp = sum(wp.values())
    for a in subsets:
        for c in subsets:
            check("allocation_lattice_condition",
                  wp[a] * wp[c] <= wp[a | c] * wp[a & c])
    plus_law = direct_law(n, edges, plus)
    for signs in product((-1, 1), repeat=len(b)):
        pins = dict(zip(sorted(b), signs))
        za = {a: induced_z(set(a) | b, edges, pins, True) for a in subsets}
        ratio = {a: za[a] / zp[a] for a in subsets}
        wa = {a: za[a] * zd[a] for a in subsets}
        total = sum(wa.values())
        for a in subsets:
            if verify_fk:
                check("fk_real_edge_compatibility_identity",
                      fk_ratio(set(a) | b, edges, pins) == ratio[a])
            for i in d - a:
                check("compatibility_ratio_decreases",
                      ratio[a | {i}] <= ratio[a])
        law = direct_law(n, edges, pins)
        if verify_replicas:
            direct_a = {a: F(0) for a in subsets}
            for s, ws in law:
                for t, wt in law:
                    a = frozenset(i for i in d if s[i] == t[i])
                    direct_a[a] += ws * wt
            for a in subsets:
                check("replica_allocation_identity", direct_a[a] == wa[a] / total)
        for x in sites:
            for y in sites:
                obs = {a: 2 * free_g(d - a, edges, x, y) for a in subsets}
                for a in subsets:
                    for i in d - a:
                        check("disagreement_observable_decreases",
                              obs[a | {i}] <= obs[a])
                folded = sum(wa[a] * obs[a] for a in subsets) / total
                plus_folded = sum(wp[a] * obs[a] for a in subsets) / sum_wp
                check("disagreement_covariance_identity", folded == covariance(law, x, y))
                check("pinned_covariance_minimum", folded >= plus_folded)
                # Exact FKG covariance of the two decreasing functions.
                cross = sum(wp[a] * ratio[a] * obs[a] for a in subsets) / sum_wp
                mean_ratio = total / sum_wp
                check("allocation_ratio_covariance_nonnegative",
                      cross >= mean_ratio * plus_folded)
    return {"name": name, "vertices": n, "edges": len(edges),
            "boundary": sorted(b), "allocations": len(subsets),
            "boundary_signs": 2 ** len(b)}


def two_port_case(n, edges, boundary, w1, w2):
    u, v = boundary
    full = direct_law(n, edges)
    local = {}
    for a, b in product((-1, 1), repeat=2):
        law = direct_law(n, edges, {u: a, v: b})
        m1 = sum(c * moment(law, (x,)) for x, c in w1.items())
        m2 = sum(c * moment(law, (x,)) for x, c in w2.items())
        h = sum(c * e * moment(law, (x, y))
                for x, c in w1.items() for y, e in w2.items())
        local[(a, b)] = (m1, m2, h)
    q = moment(full, (u, v))
    nu = {(a, b): (1 + q * a * b) / 4 for a, b in product((-1, 1), repeat=2)}
    means = [sum(nu[t] * local[t][i] for t in nu) for i in range(3)]
    Q = sum(nu[t] * (local[t][2] - means[2]) ** 2 for t in nu)
    Ymean = sum(nu[t] * local[t][0] * local[t][1] for t in nu)
    VY = sum(nu[t] * (local[t][0] * local[t][1] - Ymean) ** 2 for t in nu)
    r1 = sum(nu[t] * local[t][0] ** 2 for t in nu)
    r2 = sum(nu[t] * local[t][1] ** 2 for t in nu)
    check("two_port_full_quadratic_comparison", Q <= VY <= r1 * r2 + Ymean ** 2)
    cp = local[(1, 1)][2] - local[(1, 1)][0] * local[(1, 1)][1]
    cm = local[(1, -1)][2] - local[(1, -1)][0] * local[(1, -1)][1]
    check("two_port_conditional_covariance_order", cp <= cm)
    return {"Q": str(Q), "variance_m1m2": str(VY), "wick_bound": str(r1 * r2 + Ymean ** 2)}


def main():
    records = []
    records.append(allocation_case("boundary_edge_cycle", 5, [
        (0, 1, F(2)), (1, 2, F(3, 2)), (2, 3, F(4, 3)),
        (3, 4, F(2)), (4, 0, F(3, 2)), (1, 4, F(5, 4)),
        (2, 4, F(7, 5))], [3, 4]))
    records.append(allocation_case("three_boundary_with_edges", 6, [
        (0, 1, F(2)), (1, 2, F(3, 2)), (0, 2, F(4, 3)),
        (0, 3, F(2)), (1, 4, F(3, 2)), (2, 5, F(4, 3)),
        (3, 4, F(5, 4)), (4, 5, F(7, 5)), (1, 3, F(8, 5))], [3, 4, 5]))
    records.append(allocation_case("disconnected_and_zero_coupling", 5, [
        (0, 3, F(2)), (1, 4, F(3, 2)), (0, 1, F(1))], [3, 4]))
    dense = [(i, j, F(5 + (i + j) % 3, 4)) for i, j in combinations(range(7), 2)]
    records.append(allocation_case("complete_seven_no_three_degree_elimination",
                                   7, dense, [5, 6], False, False))
    ports = [
        two_port_case(7, dense, [5, 6], {0: F(1)}, {1: F(1)}),
        two_port_case(7, dense, [5, 6], {0: F(1), 1: F(2), 2: F(1, 2)},
                      {0: F(1, 3), 3: F(2), 4: F(1)}),
        two_port_case(7, dense, [5, 6], {0: F(1), 1: F(2)},
                      {0: F(1), 1: F(2)})
    ]
    for n in range(2, 7):
        edges = [(i, j, F(4 + (i + 2 * j) % 4, 3))
                 for i, j in combinations(range(n), 2) if (i + j) % 3 != 1]
        for signs in product((-1, 1), repeat=n):
            fields = {i: F(3 + i % 3, 2) ** signs[i] for i in range(n)}
            pos = {i: max(q, 1 / q) for i, q in fields.items()}
            law = direct_law(n, edges, fields=fields)
            plus = direct_law(n, edges, fields=pos)
            for x in range(n):
                for y in range(n):
                    check("absolute_field_covariance_comparison",
                          covariance(law, x, y) >= covariance(plus, x, y))
    script = Path(__file__)
    result = {
        "status": "PASS",
        "arithmetic": "fractions.Fraction throughout; r=e^(2J), fields q=e^(2h)",
        "scope": "Exact finite calibrations; no critical amplitude test and no claim that finite verification proves the universal theorem.",
        "script_sha256": hashlib.sha256(script.read_bytes()).hexdigest(),
        "counts": COUNTS, "total_assertions": sum(COUNTS.values()),
        "allocation_cases": records, "two_port_cases": ports,
        "three_degree_exclusion": "In the complete seven graph, after retaining query sites 0,1 and boundary 5,6, every other site has degree six. No first elimination of degree at most three is available."
    }
    destination = script.with_name("boundary_covariance_minimum_result.json")
    destination.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({"status": result["status"], "counts": COUNTS,
                      "total_assertions": result["total_assertions"],
                      "result": str(destination)}, indent=2))


if __name__ == "__main__":
    main()
