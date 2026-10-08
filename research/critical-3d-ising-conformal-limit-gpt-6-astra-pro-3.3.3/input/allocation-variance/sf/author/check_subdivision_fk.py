"""One exact triangle-core replay of SF's finite identities.

All spin configurations and allocation records are enumerated with rational
high-temperature weights. This is an author-side check, not an asymptotic
oracle or an independent mathematical review. No current cutoff is used.
"""

from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import hashlib
import json


def fs(x):
    x = F(x)
    return f"{x.numerator}/{x.denominator}"


def spin_rows(n, edges, t):
    rows = []
    for spin in product((-1, 1), repeat=n):
        mass = F(1)
        for i, j in edges:
            mass *= 1 + t * spin[i] * spin[j]
        rows.append((spin, mass))
    z = sum(mass for _, mass in rows)
    return [(spin, mass / z) for spin, mass in rows]


def component_masses(edge_mask, edges, n):
    todo = set(range(n))
    sizes = []
    while todo:
        found = {min(todo)}
        while True:
            old = len(found)
            for e, (i, j) in enumerate(edges):
                if edge_mask >> e & 1 and (i in found or j in found):
                    found.update((i, j))
            if len(found) == old:
                break
        todo.difference_update(found)
        sizes.append(len(found))
    return sum(k * k for k in sizes), sum(k ** 4 for k in sizes)


def record_probability(mask, probs):
    mass = F(1)
    for e, p in enumerate(probs):
        mass *= p if mask >> e & 1 else 1 - p
    return mass


def run():
    core_edges = ((0, 1), (1, 2), (2, 0))
    fine_edges = tuple(edge for k, (i, j) in enumerate(core_edges)
                       for edge in ((i, 3 + k), (3 + k, j)))
    t, length = F(3, 5), 2
    u = t ** length
    a = ((1 + t * t) / 2) ** length
    v = (2 * t / (1 + t * t)) ** length
    assert a * v == u
    core = spin_rows(3, core_edges, u)
    fine = spin_rows(6, fine_edges, t)
    core_law = dict(core)
    marginal = defaultdict(F)
    for spin, prob in fine:
        marginal[spin[:3]] += prob
    assert dict(marginal) == core_law
    moment2 = sum(p * sum(s) ** 2 for s, p in core)
    moment4 = sum(p * sum(s) ** 4 for s, p in core)
    fine2 = sum(p * sum(s[:3]) ** 2 for s, p in fine)
    fine4 = sum(p * sum(s[:3]) ** 4 for s, p in fine)
    assert (fine2, fine4) == (moment2, moment4)
    d4 = 3 * moment2 * moment2 - moment4
    delta = d4 / (2 * moment2 * moment2)

    fine_records = defaultdict(F)
    allocation_rows = defaultdict(lambda: [F(0), F(0)])
    for sigma, ps in fine:
        for tau, pt in fine:
            mass = ps * pt
            q = tuple(s * t0 for s, t0 in zip(sigma, tau))
            opened = sum(1 << e for e, (i, j) in enumerate(core_edges)
                         if q[i] == q[3 + e] == q[j])
            fine_records[(sigma[:3], tau[:3], opened)] += mass
            allocation_rows[q][0] += mass
            allocation_rows[q][1] += mass * sum(sigma[:3]) ** 2

    predicted_records = defaultdict(F)
    conditional_open_probabilities = set()
    for sigma, ps in core:
        for tau, pt in core:
            probs = []
            for i, j in core_edges:
                r, rp = sigma[i] * sigma[j], tau[i] * tau[j]
                pe = 2 * (a + r * u) / (1 + r * u) ** 2 if r == rp else F(0)
                assert 0 <= pe <= 1
                conditional_open_probabilities.add(pe)
                probs.append(pe)
            for opened in range(1 << len(core_edges)):
                mass = ps * pt * record_probability(opened, probs)
                if mass:
                    predicted_records[(sigma, tau, opened)] += mass
    assert dict(fine_records) == dict(predicted_records)

    conditional_m = {}
    for opened in range(1 << len(core_edges)):
        edges = [e for k, e in enumerate(core_edges) if opened >> k & 1]
        law = spin_rows(3, edges, v)
        conditional_m[opened] = sum(p * sum(s) ** 2 for s, p in law) / moment2
    fine_m2 = F(0)
    for q, (mass, square_numerator) in allocation_rows.items():
        opened = sum(1 << e for e, (i, j) in enumerate(core_edges)
                     if q[i] == q[3 + e] == q[j])
        actual = square_numerator / mass / moment2
        assert actual == conditional_m[opened]
        fine_m2 += mass * actual * actual

    fk_open = 4 * u / (1 + u) ** 2
    fk_records = defaultdict(F)
    q_rows = defaultdict(lambda: [F(0), F(0)])
    for sigma, ps in core:
        for tau, pt in core:
            q = tuple(s * t0 for s, t0 in zip(sigma, tau))
            q_rows[q][0] += ps * pt
            q_rows[q][1] += ps * pt * sum(sigma) ** 2 / moment2
            probs = [fk_open if sigma[i] == sigma[j] and tau[i] == tau[j]
                     else F(0) for i, j in core_edges]
            for opened in range(1 << len(core_edges)):
                mass = ps * pt * record_probability(opened, probs)
                if mass:
                    fk_records[(q, opened)] += mass
    assert sum(fk_records.values()) == 1
    es2 = es2square = es4 = F(0)
    projected = defaultdict(F)
    for (q, opened), mass in fk_records.items():
        s2, s4 = component_masses(opened, core_edges, 3)
        es2 += mass * s2
        es2square += mass * s2 * s2
        es4 += mass * s4
        projected[q] += mass * s2 / moment2
    assert es2 == moment2
    var_s2 = es2square - es2 * es2
    assert d4 == 2 * es4 - 3 * var_s2
    for q, (_, numerator) in q_rows.items():
        assert projected[q] == numerator
    core_m2 = sum(numerator * numerator / mass for mass, numerator in q_rows.values())
    var_rho = var_s2 / moment2 ** 2
    assert core_m2 - 1 <= var_rho <= 1 - delta
    assert core_m2 <= fine_m2

    return {
        "scope": "One exact loop-core fixture; finite SF4, SF8, SF10, source marginal and FI projection checks. No asymptotic test and no graph scan.",
        "fixture": "Triangle core; every edge subdivided into two; source 1 on three core vertices and 0 on three added vertices.",
        "fine_tanh_J": fs(t), "effective_core_tanh_K": fs(u),
        "a_L": fs(a), "v_L": fs(v),
        "SF8_possible_open_probabilities": sorted(fs(p) for p in conditional_open_probabilities),
        "fine_spin_states": len(fine), "fine_spin_replica_pairs": len(fine) ** 2,
        "fine_allocation_atoms": len(allocation_rows),
        "nonzero_spin_core_edge_records": len(fine_records),
        "core_spin_replica_pairs": len(core) ** 2,
        "nonzero_FI_allocation_edge_records": len(fk_records),
        "V": fs(moment2), "D4": fs(d4), "delta": fs(delta),
        "Var_common_core": fs(core_m2 - 1),
        "Var_common_subdivided": fs(fine_m2 - 1),
        "Var_FI_rho_core": fs(var_rho), "E_FI_S4": fs(es4),
        "checks": "PASS", "author_side_only": True,
    }


if __name__ == "__main__":
    result = run()
    result["script_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    output = Path(__file__).with_name("subdivision-fk-exact-checks.json")
    output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(result, ensure_ascii=False, indent=2))
