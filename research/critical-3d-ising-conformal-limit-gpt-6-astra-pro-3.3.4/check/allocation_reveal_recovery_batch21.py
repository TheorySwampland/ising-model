#!/usr/bin/env python3
"""Exact finite-law checks of the allocation reveal decomposition.

Run with uv run --offline python check/allocation_reveal_recovery_batch21.py.
The separate block-event family is explicitly not a physical Ising source.
"""

from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import factorial
from pathlib import Path
import json

from replica_recovery_ceiling_batch20 import spin_law


def conditional(rows):
    mass = sum(p for _, p, _, _ in rows)
    f = sum(p * a for _, p, a, _ in rows) / mass
    g = sum(p * b for _, p, _, b in rows) / mass
    m, d = (f + g) / 2, (f - g) / 2
    assert m > 0
    return mass, f, g, m, d, d / m


def reveal_check(rows, order, counts):
    root = conditional(rows)
    assert root[0] == root[1] == root[2] == 1
    total_c = total_i = total_residual = F(0)
    groups = [rows]
    for site in order:
        next_groups = []
        for group in groups:
            mass, f, g, m, d, r = conditional(group)
            minus = [row for row in group if row[0][site] == -1]
            plus = [row for row in group if row[0][site] == 1]
            sm, sp = conditional(minus), conditional(plus)
            p = sp[0] / mass
            assert 0 < p < 1
            df, dg = sp[1] - sm[1], sp[2] - sm[2]
            assert df >= 0 and dg <= 0
            dm, dd = sp[3] - sm[3], sp[4] - sm[4]
            c = -p * (1 - p) * df * dg
            assert c == p * (1 - p) * (dd * dd - dm * dm) >= 0
            i = p * sp[4]**2 / sp[3] + (1 - p) * sm[4]**2 / sm[3] - d*d/m
            prefactor = p * (1 - p) * m / (sp[3] * sm[3])
            assert i == prefactor * (dd - r * dm)**2
            paid = m * (1 - r*r) * c / (sp[3] * sm[3])
            residual = prefactor * (r * dd - dm)**2
            assert i == paid + residual and paid >= 0 and residual >= 0
            if not c and i:
                counts["zero_deficit_positive_information_nodes"] += 1
            # This is m times the conditional sign-law martingale variance.
            p_nu = p * sp[3] / m
            assert 0 < p_nu < 1
            assert p_nu * sp[5] + (1 - p_nu) * sm[5] == r
            assert i == m * (p_nu * sp[5]**2 + (1 - p_nu) * sm[5]**2 - r*r)
            total_c += mass * c
            total_i += mass * i
            total_residual += mass * residual
            counts["reveal_nodes"] += 1
            next_groups.extend([minus, plus])
        groups = next_groups
    deficit = 1 - sum(p * f * g for _, p, f, g in rows)
    theta = sum(p * (f - g)**2 / (2 * (f + g)) for _, p, f, g in rows)
    assert total_c == deficit
    assert total_i == theta
    counts["complete_orders"] += 1
    return deficit, theta, total_residual


def physical_rows(n, edges, w, counts):
    law = spin_law(n, edges)
    enriched = [(s, p, sum(a*b for a, b in zip(s, w))) for s, p in law]
    c = sum(p*x*x for _, p, x in enriched)
    fourth = sum(p*x**4 for _, p, x in enriched)
    accum = defaultdict(lambda: [F(0), F(0), F(0)])
    for s, p, x in enriched:
        for t, z, y in enriched:
            q = tuple(a*b for a, b in zip(s, t))
            mass = p*z
            row = accum[q]
            row[0] += mass
            row[1] += mass*(x+y)**2/(2*c)
            row[2] += mass*(x-y)**2/(2*c)
            counts["physical_replica_atoms"] += 1
    rows = [(q, mass, a/mass, b/mass) for q, (mass, a, b) in sorted(accum.items())]
    delta = (3*c*c-fourth)/(2*c*c)
    assert 1-sum(p*f*g for _, p, f, g in rows) == delta
    return rows


def block_parameters(k):
    s = F(1, 2**k)
    a = F(1)
    b = 0
    while a > F(1, 2):
        b += 1
        a *= 1-s
    p = 1-a
    joint = 1-2*a+(1-2*s)**b
    deficit = 1-joint/(p*p)
    assert F(1, 2) <= p < (1+s)/2
    assert b <= 2**k
    assert 0 < deficit <= 4*s
    return s, b, p, joint, deficit


def comparison_rows(k, epsilon):
    _, b, p, _, _ = block_parameters(k)
    n = k*b
    rows = []
    for q in product([-1, 1], repeat=n):
        plus = any(all(q[k*j+i] == 1 for i in range(k)) for j in range(b))
        minus = any(all(q[k*j+i] == -1 for i in range(k)) for j in range(b))
        f = 1-epsilon+epsilon*F(plus)/p
        g = 1-epsilon+epsilon*F(minus)/p
        rows.append((q, F(1, 2**n), f, g))
    return rows


def main():
    directory = Path(__file__).parent
    fixtures = json.loads((directory / "replica_recovery_ceiling_batch20_result.json").read_text())["case"]
    counts = defaultdict(int)
    physical = []
    for case in fixtures:
        n = case["vertices"]
        edges = [(u, v, F(t)) for u, v, t in case["edges_tanh"]]
        for source in case["sources"]:
            w = [F(x) for x in source["source"]]
            rows = physical_rows(n, edges, w, counts)
            answers = [reveal_check(rows, order, counts) for order in [list(range(n)), list(reversed(range(n)))]]
            assert answers[0][:2] == answers[1][:2]
            physical.append({"graph": case["name"], "source": source["source"], "delta": str(answers[0][0]), "theta_full": str(answers[0][1]), "residual_ascending": str(answers[0][2]), "residual_descending": str(answers[1][2])})
    comparison = []
    for k in [1, 2]:
        _, b, p, joint, deficit = block_parameters(k)
        for epsilon in [F(1, 2), F(3, 4), F(9, 10)]:
            rows = comparison_rows(k, epsilon)
            n = k*b
            for _, _, f, g in rows:
                assert 1-epsilon <= f <= 1+epsilon
                assert 1-epsilon <= g <= 1+epsilon
            answers = [reveal_check(rows, order, counts) for order in [list(range(n)), list(reversed(range(n)))]]
            delta = epsilon**2*deficit
            theta = epsilon**2*(1-p+deficit*p)/(2*p*(1-epsilon)+epsilon)
            assert all(a[:2] == (delta, theta) for a in answers)
            for degree in range(1, 9):
                assert sum(mass*((f+g)/2)**degree for _, mass, f, g in rows) <= factorial(degree)
                counts["comparison_factorial_moments"] += 1
            assert sum(mass*((f+g)/2)**2 for _, mass, f, g in rows) <= 2-delta
            for site in range(n):
                lookup = {q: (f+g)/2 for q, _, f, g in rows}
                for q, m in lookup.items():
                    other = tuple(-v if i == site else v for i, v in enumerate(q))
                    p_nu = m/(m+lookup[other])
                    assert (1-epsilon)/2 <= p_nu <= (1+epsilon)/2
                    counts["comparison_mixture_finite_energy"] += 1
            comparison.append({"physical_Ising_source": False, "k": k, "blocks": b, "epsilon": str(epsilon), "delta": str(delta), "theta_full": str(theta)})
    for k in range(1, 11):
        block_parameters(k)
        counts["exact_block_parameter_bounds"] += 1
    physical_local = []
    for small_source in [F(0), F(1, 10), F(1, 100)]:
        rows = physical_rows(4, [(0, 1, F(1, 3)), (1, 2, F(1, 3))],
                             [F(1), small_source, F(1), F(1)], counts)
        group = [row for row in rows if row[0][0] == row[0][2] == 1 and row[0][3] == -1]
        state = conditional(group)
        minus = conditional([row for row in group if row[0][1] == -1])
        plus = conditional([row for row in group if row[0][1] == 1])
        p = plus[0]/state[0]
        assert p == F(25, 41)
        c = -p*(1-p)*(plus[1]-minus[1])*(plus[2]-minus[2])
        info = p*plus[4]**2/plus[3] + (1-p)*minus[4]**2/minus[3] - state[4]**2/state[3]
        residual = info - state[3]*(1-state[5]**2)*c/(plus[3]*minus[3])
        variance = F(29, 9) + small_source**2 + F(4, 3)*small_source
        assert plus[2]-minus[2] == -2*small_source**2/variance
        assert info > 0 and residual > 0
        if not small_source:
            assert not c
            assert minus[5] == F(1, 3) and plus[5] == F(43, 93)
            assert state[5] == F(59, 141)
            assert info == F(6912, 1732373)
        else:
            assert c > 0
        physical_local.append({"source_at_middle": str(small_source), "history_mass_mu": str(state[0]), "p_mu_plus": str(p), "r_before": str(state[5]), "r_minus": str(minus[5]), "r_plus": str(plus[5]), "deficit_increment": str(c), "information_increment_mu": str(info), "common_density_residual": str(residual)})
        counts["actual_local_history_cases"] += 1
    n_dimers, t = 4, F(1, 3)
    law = spin_law(2*n_dimers, [(2*j, 2*j+1, t) for j in range(n_dimers)])
    c = sum(prob*sum(sigma)**2 for sigma, prob in law)
    fourth = sum(prob*sum(sigma)**4 for sigma, prob in law)
    delta = (3*c*c-fourth)/(2*c*c)
    assert delta == F(3, 16)
    h = sum(prob*sum(sigma)*sigma[0] for sigma, prob in law)
    b_edge = t*sum(prob*sum(sigma)**2*sigma[0]*sigma[1] for sigma, prob in law)/c
    b_cross = sum(prob*sigma[0]*sigma[2] for sigma, prob in law)*sum(prob*sum(sigma)**2*sigma[0]*sigma[2] for sigma, prob in law)/c
    assert h == 1+t and not b_cross
    assert b_edge == t*t+(t-t*t)/n_dimers
    theta = 2*n_dimers*(h*h/c)**2/(1+b_edge)
    assert theta == F(4, 21) and theta-delta == F(1, 336)
    counts["dimer_spin_atoms"] = len(law)
    result = {"status": "PASS", "arithmetic": "Exact fractions.Fraction; finite physical spin laws and explicitly nonphysical comparison sign laws kept separate", "scope": "Reveal identities and finite calibrations only; no critical positive capture or amplitude", "count": dict(counts), "physical_sources": physical, "physical_local_history": physical_local, "independent_dimers": {"number": n_dimers, "edge_tanh": str(t), "delta": str(delta), "theta_opt": str(theta), "theta_minus_delta": str(theta-delta)}, "nonphysical_comparison": comparison}
    target = directory / "allocation_reveal_recovery_batch21_result.json"
    target.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"status": result["status"], "count": result["count"], "physical_source_count": len(physical), "nonphysical_comparison_count": len(comparison)}))


if __name__ == "__main__":
    main()
