"""Exact finite ES checks for block-mechanism.md, plus cosine diagnostics.

These computations audit finite coefficients and the stated counterexample.
They do not test a conjectural critical exponent or simulate the 3D limit.
"""
from __future__ import annotations

from fractions import Fraction as F
from itertools import product
from math import comb, cos, exp, prod, sqrt
from pathlib import Path
import json


def odd_factorial(n: int) -> int:
    return prod(range(1, n + 1, 2))


def cluster_partition(n, edges, bits):
    parent = list(range(n))

    def root(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    for (a, b, _), bit in zip(edges, bits):
        if bit:
            parent[root(a)] = root(b)
    part = {}
    for a in range(n):
        part.setdefault(root(a), []).append(a)
    return sorted(part.values(), key=lambda c: c[0])


def fk_record(n, edges):
    out = []
    for bits in product((0, 1), repeat=len(edges)):
        part = cluster_partition(n, edges, bits)
        raw = F(2 ** len(part))
        for (_, _, w), bit in zip(edges, bits):
            if bit:
                raw *= w
        out.append((part, raw))
    partition = sum(raw for _, raw in out)
    return [(part, raw / partition) for part, raw in out], partition


def spin_record(n, edges):
    out = []
    for spin in product((-1, 1), repeat=n):
        raw = F(1)
        for a, b, w in edges:
            if spin[a] == spin[b]:
                raw *= 1 + w
        out.append((spin, raw))
    partition = sum(raw for _, raw in out)
    return [(spin, raw / partition) for spin, raw in out], partition


def sign_moment(a, degree):
    return sum(
        sum(F(s) * w for s, w in zip(signs, a)) ** degree
        for signs in product((-1, 1), repeat=len(a))
    ) / F(2 ** len(a))


def hybrid_moment(head, tail_variance, degree):
    return sum(
        F(comb(degree, k))
        * sign_moment(head, degree - k)
        * odd_factorial(k - 1)
        * tail_variance ** (k // 2)
        for k in range(0, degree + 1, 2)
    )


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def covariance(vectors, d):
    return [[sum(v[i] * v[j] for v in vectors) for j in range(d)] for i in range(d)]


def run_graph(name, n, edges, probes):
    fk, z_fk = fk_record(n, edges)
    spins, z_spin = spin_record(n, edges)
    assert z_fk == z_spin
    d = len(probes)
    directions = [[F(int(i == j)) for i in range(d)] for j in range(d)]
    directions += [[F((i + 1) * (-1) ** i) for i in range(d)]]
    exact_checks = 0
    cosine_checks = 0
    maximum_cosine_bound_ratio = 0.0

    annealed = {tuple(u): {k: F(0) for k in (2, 4, 6, 8)} for u in directions}
    for part, probability in fk:
        vectors = [
            tuple(sum(probe[x] for x in cluster) for probe in probes)
            for cluster in part
        ]
        vectors.sort(key=lambda v: -dot(v, v))
        q = sum(dot(v, v) for v in vectors)
        whole_cov = covariance(vectors, d)

        for j in range(len(vectors) + 1):
            head, tail = vectors[:j], vectors[j:]
            tail_cov = covariance(tail, d)
            head_cov = covariance(head, d)
            assert whole_cov == [
                [head_cov[a][b] + tail_cov[a][b] for b in range(d)]
                for a in range(d)
            ]
            norm_tail_fourth = sum(dot(v, v) ** 2 for v in tail)
            assert norm_tail_fourth <= q ** 2 / F(j + 1)
            exact_checks += 2

            for u in directions:
                coeff = [dot(u, v) for v in vectors]
                coeff_head = coeff[:j]
                coeff_tail = coeff[j:]
                q_u = sum(a * a for a in coeff)
                q_tail = sum(a * a for a in coeff_tail)
                r_tail = sum(a ** 4 for a in coeff_tail)
                for k in (1, 2, 3, 4):
                    original = sign_moment(coeff, 2 * k)
                    hybrid = hybrid_moment(coeff_head, q_tail, 2 * k)
                    if k == 1:
                        assert hybrid == original
                    else:
                        exact_bound = F(odd_factorial(2 * k - 1) * comb(k, 2))
                        exact_bound *= r_tail * q_u ** (k - 2)
                        assert 0 <= hybrid - original <= exact_bound
                        uniform_bound = F(odd_factorial(2 * k - 1) * comb(k, 2))
                        uniform_bound *= dot(u, u) ** k * q ** k / F(j + 1)
                        assert hybrid - original <= uniform_bound
                    exact_checks += 1
                    retained_moment = sign_moment(coeff_head, 2 * k)
                    q_head = q_u - q_tail
                    deletion_bound = F(odd_factorial(2 * k - 1)) * (
                        q_u ** k - q_head ** k
                    )
                    linear_deletion_bound = F(odd_factorial(2 * k - 1) * k)
                    linear_deletion_bound *= q_tail * q_u ** (k - 1)
                    assert 0 <= original - retained_moment <= deletion_bound
                    assert deletion_bound <= linear_deletion_bound
                    exact_checks += 1
                    if j == 0:
                        annealed[tuple(u)][2 * k] += probability * original

                for t in (0.1, 0.7, 2.0, 5.0):
                    phi = prod(cos(t * float(a)) for a in coeff)
                    phi_hybrid = prod(cos(t * float(a)) for a in coeff_head)
                    phi_hybrid *= exp(-0.5 * t * t * float(q_tail))
                    bound = t ** 4 * float(r_tail) / 6
                    difference = abs(phi - phi_hybrid)
                    assert difference <= bound + 1e-12
                    phi_retained = prod(cos(t * float(a)) for a in coeff_head)
                    centered_deletion_bound = t * t * float(q_tail) / 2
                    assert abs(phi - phi_retained) <= centered_deletion_bound + 1e-12
                    if bound > 1e-12:
                        maximum_cosine_bound_ratio = max(
                            maximum_cosine_bound_ratio, difference / bound
                        )
                    cosine_checks += 2

    for u in directions:
        site_weights = [
            sum(u[i] * probes[i][x] for i in range(d)) for x in range(n)
        ]
        for k in (2, 4, 6, 8):
            direct = sum(
                probability * sum(site_weights[x] * spin[x] for x in range(n)) ** k
                for spin, probability in spins
            )
            assert direct == annealed[tuple(u)][k]
            exact_checks += 1

    return {
        "name": name,
        "vertex_count": n,
        "edge_count": len(edges),
        "fk_configuration_count": len(fk),
        "spin_configuration_count": len(spins),
        "exact_check_count": exact_checks,
        "cosine_diagnostic_count": cosine_checks,
        "maximum_cosine_error_over_bound": maximum_cosine_bound_ratio,
        "status": "passed",
    }


def two_spin_tail():
    fk, _ = fk_record(2, [(0, 1, F(6))])
    tail_m2 = tail_m4 = mean_q = mean_q2 = mean_r = F(0)
    for part, probability in fk:
        mass = sorted((F(len(cluster)) for cluster in part), reverse=True)
        tail = mass[1:]
        q = sum(a * a for a in tail)
        r = sum(a ** 4 for a in tail)
        tail_m2 += probability * sign_moment(tail, 2)
        tail_m4 += probability * sign_moment(tail, 4)
        mean_q += probability * q
        mean_q2 += probability * q * q
        mean_r += probability * r
    kappa4 = tail_m4 - 3 * tail_m2 ** 2
    var_q = mean_q2 - mean_q ** 2
    assert tail_m2 == F(1, 4)
    assert tail_m4 == F(1, 4)
    assert kappa4 == F(1, 16)
    assert var_q == F(3, 16)
    assert F(2, 3) * mean_r == F(1, 6)
    assert var_q > F(2, 3) * mean_r
    return {
        "rho": "3/4",
        "retained_cluster_count": 1,
        "tail_variance": str(tail_m2),
        "tail_fourth_moment": str(tail_m4),
        "tail_fourth_cumulant": str(kappa4),
        "variance_of_tail_conditional_variance": str(var_q),
        "two_thirds_mean_tail_fourth_cluster_mass": str(F(2, 3) * mean_r),
        "status": "passed",
    }


def equal_mass_sharpness():
    result = []
    for j in (1, 2, 3, 8, 20):
        count = 2 * j
        original_fourth = F(3) - F(2, count)
        hybrid_fourth = F(3) - F(2 * j, count * count)
        gap = hybrid_fourth - original_fourth
        assert gap == F(1, 2 * j)
        result.append({"j": j, "fourth_moment_gap": str(gap)})
    return result


def cross_scale_white_example():
    # The independent-spin nested-box overlap is N^3.
    for n in (1, 2, 5, 11):
        volume_n = n ** 3
        volume_2n = (2 * n) ** 3
        squared_correlation = F(volume_n, volume_2n)
        assert squared_correlation == F(1, 8)
        assert 1 - squared_correlation == F(7, 8)
    return {
        "correlation": "2^(-3/2)",
        "squared_correlation": "1/8",
        "innovation_variance": "7/8",
        "squared_l2_increment": 2 * (1 - 2 ** (-1.5)),
        "status": "passed",
    }


def main():
    result = {
        "scope": (
            "Finite exact rational Edwards-Sokal enumeration and algebra checks; "
            "no numerical claim about the critical 3D scaling limit."
        ),
        "graph": [
            run_graph(
                "path",
                3,
                [(0, 1, F(2)), (1, 2, F(1))],
                [(F(1), F(1), F(0)), (F(1), F(1), F(1)), (F(1), F(-1), F(1))],
            ),
            run_graph(
                "cycle",
                4,
                [(0, 1, F(1)), (1, 2, F(2)), (2, 3, F(3)), (3, 0, F(4))],
                [
                    (F(1), F(1), F(0), F(0)),
                    (F(1), F(1), F(1), F(1)),
                    (F(1), F(-1), F(1), F(0)),
                ],
            ),
        ],
        "selected_tail_counterexample": two_spin_tail(),
        "uniform_rate_sharpness": equal_mass_sharpness(),
        "cross_scale_white_example": cross_scale_white_example(),
        "status": "passed",
    }
    target = Path(__file__).with_name("block-mechanism-result.json")
    target.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
