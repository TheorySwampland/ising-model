"""Exact finite-graph audit of the nested-grid projection identities.

Run from the unit: uv run python check/check_projection.py
This is a 3 x 2 x 2 finite free cubic graph with tanh(K)=1/3.
It checks graph-uniform algebra, not the critical infinite-volume asymptotic.
No floating-point tolerance is used in a mathematical assertion.
"""

from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json


def rational(x):
    x = F(x)
    return {"numerator": x.numerator, "denominator": x.denominator}


def main():
    site = list(product(range(3), range(2), range(2)))
    index = {x: i for i, x in enumerate(site)}
    edge = []
    for i, x in enumerate(site):
        for axis in range(3):
            y = tuple(v + (j == axis) for j, v in enumerate(x))
            if y in index:
                edge.append((i, index[y]))
    spin = list(product((-1, 1), repeat=len(site)))
    weight = []
    for state in spin:
        value = 1
        for i, j in edge:
            value *= 3 + state[i] * state[j]
        weight.append(value)
    partition = sum(weight)

    def mean(value):
        return sum((w * z for w, z in zip(weight, value)), F(0)) / partition

    def times(a, b):
        return [x * y for x, y in zip(a, b)]

    def difference(a, b):
        return [x - y for x, y in zip(a, b)]

    def groups(r):
        keep = [i for i, x in enumerate(site) if any(v % r == 0 for v in x)]
        bucket = defaultdict(list)
        for n, state in enumerate(spin):
            bucket[tuple(state[i] for i in keep)].append(n)
        return keep, bucket

    def project(value, bucket):
        result = [F(0)] * len(spin)
        for member in bucket.values():
            total = sum(weight[n] for n in member)
            conditional = sum((weight[n] * value[n] for n in member), F(0)) / total
            for n in member:
                result[n] = conditional
        return result

    _, group2 = groups(2)
    keep4, group4 = groups(4)
    probe = [
        [F(1) for x in site],
        [F(2 * x[0] - 3 * x[1] + x[2] - 1, 3) for x in site],
    ]
    observable = [[sum(w * z for w, z in zip(coefficient, state)) for state in spin]
                  for coefficient in probe]
    predicted2 = [project(value, group2) for value in observable]
    predicted4 = [project(value, group4) for value in observable]
    residual2 = [difference(x, p) for x, p in zip(observable, predicted2)]
    residual4 = [difference(x, p) for x, p in zip(observable, predicted4)]
    increment = [difference(p, q) for p, q in zip(predicted2, predicted4)]
    assertion_count = 0
    for p, q in zip(predicted2, predicted4):
        assert project(p, group4) == q
        assertion_count += 1
    for i in range(2):
        for j in range(2):
            assert mean(times(predicted4[i], residual4[j])) == 0
            assert mean(times(residual2[i], increment[j])) == 0
            assert mean(times(observable[i], observable[j])) == (
                mean(times(predicted4[i], predicted4[j]))
                + mean(times(residual4[i], residual4[j])))
            assertion_count += 3
    for i in range(2):
        assert mean(times(residual4[i], residual4[i])) == (
            mean(times(residual2[i], residual2[i]))
            + mean(times(increment[i], increment[i])))
        x, u, r = observable[i], predicted4[i], residual4[i]
        assert mean([a**3 * b for a, b in zip(u, r)]) == 0
        assert mean([a**4 for a in x]) - mean([a**4 for a in u]) == mean([
            6 * a*a * b*b + 4 * a * b**3 + b**4 for a, b in zip(u, r)])
        assertion_count += 3

    # The two remaining interior sites form one free Ising edge. Check DSS
    # entrywise after each actual boundary pattern and additional signed tilt.
    interior = [i for i in range(len(site)) if i not in keep4]
    assert len(interior) == 2 and tuple(interior) in edge
    assertion_count += 1
    worst_difference = F(-1)
    minimum_covariance = F(1)
    conditional_count = 0
    for member in group4.values():
        for tilt in product((F(-2, 3), F(0), F(1, 5)), repeat=2):
            tilted = []
            for n in member:
                local = F(weight[n])
                for i, h in zip(interior, tilt):
                    local *= 1 + h * spin[n][i]
                tilted.append(local)
            normalization = sum(tilted)

            def conditional(coeff):
                return sum((w * z for w, z in zip(tilted, coeff)), F(0)) / normalization

            for a in range(2):
                for b in range(2):
                    sa = [spin[n][interior[a]] for n in member]
                    sb = [spin[n][interior[b]] for n in member]
                    covariance = conditional(times(sa, sb)) - conditional(sa) * conditional(sb)
                    free_covariance = F(1) if a == b else F(1, 3)
                    assert F(0) <= covariance <= free_covariance
                    worst_difference = max(worst_difference, covariance - free_covariance)
                    minimum_covariance = min(minimum_covariance, covariance)
                    conditional_count += 1

    report = {
        "scope": "Finite free 3x2x2 cubic Ising graph; tanh(K)=1/3, not beta_c",
        "method": "Exact integer high-temperature weights and Fraction arithmetic",
        "site_count": len(site), "edge_count": len(edge), "state_count": len(spin),
        "projection_assertion_count": assertion_count,
        "conditional_covariance_assertion_count": conditional_count,
        "max_covariance_minus_free": rational(worst_difference),
        "minimum_conditional_covariance": rational(minimum_covariance),
        "reference_variance": rational(mean(times(observable[0], observable[0]))),
        "grid2_residual_variance": rational(mean(times(residual2[0], residual2[0]))),
        "grid4_residual_variance": rational(mean(times(residual4[0], residual4[0]))),
        "grid2_to_grid4_increment_variance": rational(mean(times(increment[0], increment[0]))),
        "all_assertions_pass": True,
        "limitation": "No finite check establishes the infinite critical rate; its proof uses DSS, DLR, and the audited susceptibility bound.",
    }
    destination = Path(__file__).resolve().with_name("projection-result.json")
    destination.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
