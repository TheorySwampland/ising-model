"""Exact calibration of the FK physical-source response in batch 02.

No critical-temperature approximation, asymptotic extrapolation, or test of
an unproved infinite-volume claim is performed.  All arithmetic is rational.
Run from the unit with: uv run python check/check_fk_transport.py
"""

from fractions import Fraction as F
from itertools import product
from math import prod
from pathlib import Path
import json


ASSERTION_COUNT = 0


def check(condition, label):
    global ASSERTION_COUNT
    ASSERTION_COUNT += 1
    if not condition:
        raise AssertionError(label)


def component(n, edges, bits):
    parent = list(range(n))

    def root(x):
        while parent[x] != x:
            x = parent[x]
        return x

    for (x, y, _), opened in zip(edges, bits):
        if opened:
            parent[root(y)] = root(x)
    out = {}
    for x in range(n):
        out.setdefault(root(x), []).append(x)
    return sorted(out.values(), key=lambda c: min(c))


def fk_distribution(n, edges):
    states = []
    for bits in product((0, 1), repeat=len(edges)):
        clusters = component(n, edges, bits)
        weight = F(2 ** len(clusters))
        for (_, _, rho), opened in zip(edges, bits):
            p = 2 * rho / (1 + rho)
            weight *= p if opened else 1 - p
        states.append((weight, clusters))
    total = sum(w for w, _ in states)
    return [(w / total, clusters) for w, clusters in states]


def spin_distribution(n, edges):
    states = []
    for spin in product((-1, 1), repeat=n):
        weight = prod((1 + rho * spin[x] * spin[y]) for x, y, rho in edges)
        states.append((F(weight), spin))
    total = sum(w for w, _ in states)
    return [(w / total, spin) for w, spin in states]


def dot(a, b):
    return sum((x * y for x, y in zip(a, b)), F(0))


def color_moment(power, gaussian):
    if power % 2:
        return F(0)
    if not gaussian or power == 0:
        return F(1)
    return F(prod(range(1, power, 2)))


def mixed_fourth(mass, velocity, head_count):
    """E[(sum mass_i xi_i)^3 (sum velocity_i xi_i)] by monomials."""
    m = len(mass)
    total = F(0)
    for i, j, k, ell in product(range(m), repeat=4):
        multiplicity = [0] * m
        for index in (i, j, k, ell):
            multiplicity[index] += 1
        factor = prod(color_moment(power, index >= head_count)
                      for index, power in enumerate(multiplicity))
        total += mass[i] * mass[j] * mass[k] * velocity[ell] * factor
    return total


def run():
    examples = [
        (2, [(0, 1, F(1, 3))]),
        (3, [(0, 1, F(1, 3)), (1, 2, F(1, 2))]),
        (3, [(0, 1, F(1, 4)), (1, 2, F(1, 3)), (0, 2, F(1, 2))]),
        (4, [(0, 1, F(1, 3)), (1, 2, F(1, 2)),
             (2, 3, F(1, 4)), (3, 0, F(2, 5))]),
    ]
    graph_results = []
    for n, edges in examples:
        fk = fk_distribution(n, edges)
        spin = spin_distribution(n, edges)
        for x, y in product(range(n), repeat=2):
            spin_corr = sum(prob * s[x] * s[y] for prob, s in spin)
            connection = sum(prob for prob, clusters in fk
                             if any(x in c and y in c for c in clusters))
            check(spin_corr == connection, "ES two-point identity")

        for scenario in range(4):
            weight = [F(i + 1) * (-1 if scenario >= 2 and i % 2 else 1)
                      for i in range(n)]
            velocity = [F((i + 2) * (scenario + 1), i + 1)
                        * (-1 if (i + scenario) % 2 else 1)
                        for i in range(n)]
            variance = sum(prob * dot(weight, s) ** 2 for prob, s in spin)
            raw_cross = sum(prob * dot(weight, s) * dot(velocity, s)
                            for prob, s in spin)
            drift = raw_cross / variance
            projected_velocity = [v - drift * w
                                  for v, w in zip(velocity, weight)]
            direct_fourth_response = 4 * sum(
                prob * dot(weight, s) ** 3 * dot(projected_velocity, s)
                for prob, s in spin) / variance ** 2

            mean_q = F(0)
            mean_B = F(0)
            mean_qB = F(0)
            mean_R31 = F(0)
            enumerated_response = F(0)
            for prob, clusters in fk:
                mass = [sum(weight[x] for x in c) for c in clusters]
                vel = [sum(projected_velocity[x] for x in c) for c in clusters]
                q = sum(a * a for a in mass) / variance
                B = dot(mass, vel) / variance
                R31 = sum(a ** 3 * v for a, v in zip(mass, vel)) / variance ** 2
                mean_q += prob * q
                mean_B += prob * B
                mean_qB += prob * q * B
                mean_R31 += prob * R31
                full = 4 * mixed_fourth(mass, vel, len(mass)) / variance ** 2
                check(full == 12 * q * B - 8 * R31,
                      "conditional full fourth response")
                enumerated_response += prob * full
                for head_count in range(len(mass) + 1):
                    head_R31 = sum(a ** 3 * v for a, v in
                                    zip(mass[:head_count], vel[:head_count])) / variance ** 2
                    hybrid = 4 * mixed_fourth(mass, vel, head_count) / variance ** 2
                    check(hybrid == 12 * q * B - 8 * head_R31,
                          "fixed-head mixed sign/Gaussian fourth response")
                    check(full - hybrid == -8 * (R31 - head_R31),
                          "fixed-tail derivative remainder")
            check(mean_q == 1, "same-law reference has variance one")
            check(mean_B == 0, "same-law normalizer removes mean covariance velocity")
            check(enumerated_response == direct_fourth_response,
                  "spin derivative equals full ES coloring derivative")
            check(direct_fourth_response == 12 * mean_qB - 8 * mean_R31,
                  "annealed fourth cumulant response")
        graph_results.append({"vertex_count": n, "edge_count": len(edges),
                              "fk_state_count": len(fk), "source_scenario_count": 4})

    toy_results = []
    for p in (F(1, 5), F(1, 2), F(2, 3), F(1)):
        variance = 1 + p * p
        drift = p / variance
        mass = [F(1), p]
        velocity = [-drift, 1 - drift * p]
        B = dot(mass, velocity) / variance
        response = 4 * mixed_fourth(mass, velocity, 2) / variance ** 2
        expected = 8 * p * (1 - p * p) / (1 + p * p) ** 3
        check(B == 0, "deterministic conditional covariance velocity vanishes")
        check(response == expected, "physical-dilation toy retains nonzero color response")
        if p < 1:
            check(response > 0, "nonzero source-flow response despite constant covariance")
        toy_results.append({"source_ratio": str(p), "fourth_response_wrt_ratio": str(response)})
    check(toy_results[1]["fourth_response_wrt_ratio"] == "192/125",
          "explicit rational covariance-only obstruction")

    # At the midpoint of two groups with cos(theta)/sqrt(J) and
    # sin(theta)/sqrt(J), Q=1, B=0 and all 2J trajectory norms tie on a
    # symmetric interval.  Selecting either J gives an exact 2/J derivative
    # error in the fourth moment.  Squared coefficients avoid square roots.
    sharp_order = []
    for J in (1, 2, 3, 8, 31):
        tail_R31 = J * F(1, (2 * J) ** 2)
        derivative_error = 8 * tail_R31
        check(derivative_error == F(2, J), "uniform derivative 1/J rate calibration")
        sharp_order.append({"J": J, "fourth_response_error": str(derivative_error)})

    result = {
        "status": "passed", "arithmetic": "exact fractions",
        "assertion_count": ASSERTION_COUNT,
        "scope": "finite ES identity and fixed-head physical-source response coefficients; no critical-limit claim",
        "graph": graph_results, "covariance_only_obstruction": toy_results,
        "derivative_order_calibration": sharp_order,
    }
    destination = Path(__file__).with_name("fk-transport-result.json")
    destination.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    run()
