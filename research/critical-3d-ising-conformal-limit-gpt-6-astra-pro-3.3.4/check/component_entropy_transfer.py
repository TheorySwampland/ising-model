"""Exact marked-current density calibration for component-entropy-transfer.md.

Run with uv run --no-project check/component_entropy_transfer.py.
The logarithmic identities are checked through their exact positive
Radon--Nikodym factorizations, not approximate evaluations of logarithms.
All internal current multiplicities are analytically summed.
"""

from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import factorial
import json

from augmentation_transfer import model
from green_interaction_transfer import marked_law, spin_polynomial


ZERO = F(0)
ONE = F(1)


def mul(values):
    answer = ONE
    for value in values:
        answer *= value
    return answer


def total_variation(left, right):
    return sum((abs(left.get(key, ZERO) - right.get(key, ZERO))
                for key in left.keys() | right.keys()), ZERO) / 2


def disjoint(records):
    seen = 0
    for _, _, component in records:
        if not component or seen & component:
            return False
        seen |= component
    return True


def verify_graph(name, n, edge, w):
    full = (1 << n) - 1
    data = {mask: model(mask, edge, w) for mask in range(full + 1)}
    laws = {mask: marked_law(mask, edge, w, data[mask]) for mask in data}
    original = laws[full]
    pair_law = defaultdict(F)
    for (a, b, _), value in original.items():
        pair_law[a, b] += value
    _, _, variance, fourth = spin_polynomial(full, edge, w)
    assert variance == data[full]["v"]
    delta = (3 * variance**2 - fourth) / (2 * variance**2)
    records_out = []
    for horizon in range(1, 4):
        actual = defaultdict(F)
        accepted = defaultdict(F)

        def walk(mask, records, probability, acceptance):
            if len(records) == horizon:
                actual[records] += probability
                accepted[records] += probability * acceptance
                return
            if records:
                acceptance *= data[mask]["v"] / variance
            for record, mass in laws[mask].items():
                walk(mask ^ record[2], records + (record,),
                     probability * mass, acceptance)

        walk(full, (), ONE, ONE)
        accepted = {key: mass for key, mass in accepted.items() if mass}
        assert sum(actual.values(), ZERO) == 1
        tm = sum(accepted.values(), ZERO)
        assert tm > 0
        assert ZERO <= 1 - tm <= horizon * (horizon - 1) * delta / 2

        independent = {}
        unweighted_disjoint = ZERO
        weights_squared = {}
        factorization_checks = 0
        for choices in product(original.items(), repeat=horizon):
            records = tuple(item[0] for item in choices)
            mass = mul(item[1] for item in choices)
            independent[records] = mass
            if not disjoint(records):
                assert accepted.get(records, ZERO) == 0
                continue
            union = 0
            denominator = ONE
            for _, _, component in records:
                union |= component
                denominator *= data[full ^ component]["z"]
            interaction = (data[full]["z"] ** (horizon - 1)
                           * data[full ^ union]["z"] / denominator)
            assert interaction >= 1
            w2 = interaction**2
            weights_squared[records] = w2
            assert accepted[records] == mass * w2
            assert actual[records] >= mass
            unweighted_disjoint += mass
            factorization_checks += 1
        assert sum(independent.values(), ZERO) == 1
        h = 1 - unweighted_disjoint
        normalized = {key: mass / tm for key, mass in accepted.items()}
        assert total_variation(actual, independent) == h
        assert total_variation(normalized, independent) == h
        assert total_variation(actual, normalized) <= 1 - tm

        eta = defaultdict(F)
        for records, mass in accepted.items():
            endpoints = tuple((a, b) for a, b, _ in records)
            eta[endpoints] += mass
        endpoint_checks = 0
        endpoint_reference = {}
        for choices in product(pair_law.items(), repeat=horizon):
            endpoints = tuple(item[0] for item in choices)
            probability = mul(item[1] for item in choices)
            endpoint_reference[endpoints] = probability
            assert 0 <= eta.get(endpoints, ZERO) <= probability
            endpoint_checks += 1

        chain_checks = 0
        for records, mass in accepted.items():
            endpoints = tuple((a, b) for a, b, _ in records)
            reference = independent[records]
            pe = endpoint_reference[endpoints]
            f = eta[endpoints] / pe
            assert 0 < f <= 1
            r_full = mass / (tm * reference)
            r_endpoint = f / tm
            r_conditional_geometry = (mass / eta[endpoints]) / (reference / pe)
            w2 = weights_squared[records]
            assert r_full == w2 / tm
            assert r_conditional_geometry == w2 / f
            assert r_full == r_endpoint * r_conditional_geometry
            r_conditional_disjoint = mass * unweighted_disjoint / (tm * reference)
            assert r_conditional_disjoint == w2 * unweighted_disjoint / tm
            chain_checks += 1
        records_out.append({
            "horizon": horizon, "T_m": str(tm),
            "independent_overlap": str(h),
            "actual_cemetery_mass": str(sum(
                (mass for records, mass in actual.items()
                 if any(item[2] == 0 for item in records)), ZERO)),
            "positive_full_density_factorizations": factorization_checks,
            "endpoint_domination_records": endpoint_checks,
            "conditional_information_factorizations": chain_checks,
            "actual_full_TV_exact": str(h),
        })
    return {"graph": name, "vertices": n,
            "exp_couplings": [(a, b, str(q)) for a, b, q in edge],
            "source": list(map(str, w)), "delta": str(delta),
            "records": records_out}


def polynomial_power(base, n):
    answer = [ONE]
    for _ in range(n):
        result = [ZERO] * (len(answer) + len(base) - 1)
        for i, x in enumerate(answer):
            for j, y in enumerate(base):
                result[i + j] += x * y
        answer = result
    return answer


def verify_dimers():
    outputs = []
    for exp_k in (F(5, 4), F(3, 2), F(2)):
        s = (exp_k - 1 / exp_k) / (exp_k + 1 / exp_k)
        v, b = 2 * (1 + s), 1 - s*s
        d, c = (1 + 3*s) / (2 * (1+s)), b / v**2
        a = (1-s)**2 / 4
        cosh_k = (exp_k + 1 / exp_k) / 2
        assert F(1, 2) - c == d / 2
        assert c == a * cosh_k**2
        calculations = 0
        occupancy_records = 0
        for n in (1, 2, 5, 12, 30):
            poly = polynomial_power([ONE, v, b], n)
            ref_poly = polynomial_power([ONE, ONE, a], n)
            for m in range(1, n+1):
                terms = []
                for r in range(m // 2 + 1):
                    term = (F(factorial(n),
                              factorial(r) * factorial(m-2*r)
                              * factorial(n-m+r))
                            * b**r * v**(m-2*r))
                    terms.append(term)
                assert sum(terms, ZERO) == poly[m]
                norm = sum(terms, ZERO)
                mean_r = sum((r * weight for r, weight in enumerate(terms)), ZERO) / norm
                recurrence = c * sum((
                    weight * F((m-2*r) * (m-2*r-1), n-m+r+1)
                    for r, weight in enumerate(terms)), ZERO) / norm
                assert mean_r == recurrence
                lower = c * m*(m-1) / (n+1+c*(4*m-2))
                upper = c * m*(m-1) / (n-m+1)
                assert lower <= mean_r <= upper
                tm = F(factorial(m)) * poly[m] / (n*v)**m
                pd = F(factorial(m)) * ref_poly[m] / n**m
                assert 0 < pd <= tm <= 1
                assert 1 - tm <= m * (m-1) * (d/n) / 2
                occupancy_records += len(terms)
                calculations += 1
            for z in (F(1, 10), F(1, 2), F(2)):
                total = sum((value*z**degree for degree, value in enumerate(poly)), ZERO)
                assert total == (1+v*z+b*z*z)**n
                mean_m = sum((degree*value*z**degree
                              for degree, value in enumerate(poly)), ZERO) / total
                assert mean_m == n*(v*z+2*b*z*z)/(1+v*z+b*z*z)
                double_mark_poly = polynomial_power([ONE, v, b], n-1)
                double_num = n*b*z*z*sum((
                    value*z**degree for degree, value in enumerate(double_mark_poly)), ZERO)
                assert double_num / total == n*b*z*z/(1+v*z+b*z*z)
                calculations += 1
        # Single block obtained independently from the spin/current representation.
        data = model(3, [(0, 1, exp_k)], [ONE, ONE])
        _, phi2, vv, fourth = spin_polynomial(3, [(0, 1, exp_k)], [ONE, ONE])
        assert vv == v
        assert (3*vv*vv-fourth)/(2*vv*vv) == d
        assert data["q"] == {1: (1-s)/2, 2: (1-s)/2, 3: s}
        assert v*v*(1-d)/2 == b
        assert phi2[1] == v
        outputs.append({"exp_coupling": str(exp_k),
                        "per_block_delta": str(d),
                        "n_values": [1, 2, 5, 12, 30],
                        "horizon_and_poisson_coefficient_checks": calculations,
                        "occupancy_terms": occupancy_records})
    return outputs


def main():
    fixtures = [
        ("path", 4, [(0, 1, F(5, 4)), (1, 2, F(3, 2)), (2, 3, F(2))],
         [ONE, F(2), ONE, ZERO]),
        ("cycle", 4, [(0, 1, F(5, 4)), (1, 2, F(3, 2)),
                       (2, 3, F(4, 3)), (3, 0, F(7, 6))],
         [ONE, F(2), ONE, ONE]),
        ("two_dimers", 4, [(0, 1, F(3, 2)), (2, 3, F(3, 2))],
         [ONE, ONE, ONE, ONE]),
        ("independent", 4, [], [ONE, F(2), F(3), F(4)]),
    ]
    graphs = [verify_graph(*fixture) for fixture in fixtures]
    dimers = verify_dimers()
    result = {
        "status": "PASS", "arithmetic": "exact rational",
        "current_multiplicities": "all; zero / positive-even / odd analytic sums",
        "information_validation": "Exact positive density products underlying the KL chain rule; no floating-point logarithmic test.",
        "graphs": graphs, "dimers": dimers,
        "totals": {
            "graphs": len(graphs),
            "finite_horizons": sum(len(g["records"]) for g in graphs),
            "positive_full_density_factorizations": sum(r["positive_full_density_factorizations"] for g in graphs for r in g["records"]),
            "endpoint_domination_records": sum(r["endpoint_domination_records"] for g in graphs for r in g["records"]),
            "conditional_information_factorizations": sum(r["conditional_information_factorizations"] for g in graphs for r in g["records"]),
            "dimer_coefficient_checks": sum(r["horizon_and_poisson_coefficient_checks"] for r in dimers),
            "dimer_occupancy_terms": sum(r["occupancy_terms"] for r in dimers),
        },
        "scope": "Finite normalization and density identities only. No numerical critical-temperature claim or growing-box simulation. Critical-source geometry and positive macroscopic deficit are not proved.",
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
