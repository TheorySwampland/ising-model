"""Exact certificate for the homogeneous two-pin comparison obstruction.

Run with ``uv run python research/critical-3d-ising-conformal-limit/work/
overlap-multipin-check.py`` from the repository root. Only the standard library
is used. All assertions and comparisons use rational arithmetic.
"""

from fractions import Fraction
from itertools import product
import json


F = Fraction
VERTEX_COUNT = 7
EDGE = ((0, 1), (1, 4), (4, 2), (2, 0), (2, 5), (5, 6), (6, 3))
EXP_2K = (F(14, 9),) * len(EDGE)
COORDINATE = ((0, 0), (1, 0), (0, 1), (0, 4), (1, 1), (0, 2), (0, 3))
ROOT = 3
PIN = (0, 1)
WEIGHT = (F(0), F(500), F(2), F(1), F(0), F(0), F(0))


def spin_data():
    """Enumerate the one-replica law after canceling constant edge factors."""
    configuration = tuple(product((-1, 1), repeat=VERTEX_COUNT))
    mass = []
    for spin in configuration:
        value = F(1)
        for (x, y), exp_2k in zip(EDGE, EXP_2K):
            if spin[x] != spin[y]:
                value /= exp_2k
        mass.append(value)
    normalizer = sum(mass)
    probability = tuple(value / normalizer for value in mass)
    probe = tuple(sum(w * s for w, s in zip(WEIGHT, spin))
                  for spin in configuration)
    covariance = tuple(tuple(sum(p * spin[x] * spin[y]
                                 for p, spin in zip(probability, configuration))
                             for y in range(VERTEX_COUNT))
                       for x in range(VERTEX_COUNT))
    return configuration, probability, probe, covariance


def conditional_group(configuration, probability, probe):
    """Compute overlap-pattern probability and the two squared-probe masses."""
    observed = (ROOT,) + PIN
    group = {pattern: [F(0), F(0), F(0)]
             for pattern in product((-1, 1), repeat=len(observed))}
    for spin, p, value in zip(configuration, probability, probe):
        for replica, q, other in zip(configuration, probability, probe):
            pattern = tuple(spin[x] * replica[x] for x in observed)
            row = group[pattern]
            row[0] += p * q
            row[1] += p * q * (value + other) ** 2 / 4
            row[2] += p * q * (value - other) ** 2 / 4

    # Independent Fourier reconstruction uses only one-replica spin moments.
    fourier = {}
    for mask in range(1 << len(observed)):
        moment = [F(0), F(0), F(0)]
        for spin, p, value in zip(configuration, probability, probe):
            monomial = 1
            for index, x in enumerate(observed):
                if mask >> index & 1:
                    monomial *= spin[x]
            for degree in range(3):
                moment[degree] += p * value ** degree * monomial
        zero, one, two = moment
        fourier[mask] = (zero ** 2,
                         (two * zero + one ** 2) / 2,
                         (two * zero - one ** 2) / 2)
    for pattern, row in group.items():
        reconstructed = [F(0), F(0), F(0)]
        for mask, coefficient in fourier.items():
            sign = 1
            for index, value in enumerate(pattern):
                if mask >> index & 1:
                    sign *= value
            for index in range(3):
                reconstructed[index] += sign * coefficient[index] / len(group)
        assert row == reconstructed
    return group


def response(group):
    value = F(0)
    for pattern in product((-1, 1), repeat=len(PIN)):
        plus = group[(1,) + pattern]
        minus = group[(-1,) + pattern]
        p_plus, p_minus = plus[0], minus[0]
        assert p_plus > 0 and p_minus > 0
        increase = plus[1] / p_plus - minus[1] / p_minus
        decrease = minus[2] / p_minus - plus[2] / p_plus
        assert increase >= 0 and decrease >= 0
        value += p_plus * p_minus / (p_plus + p_minus) * increase * decrease
    return value


def current_histogram():
    """Sum every current count through its zero/even/odd edge class."""
    histogram = [[F(0)] * (1 << VERTEX_COUNT)
                 for _ in range(VERTEX_COUNT)]
    for state in product(range(3), repeat=len(EDGE)):
        boundary = 0
        parent = list(range(VERTEX_COUNT))
        mass = F(1)

        def representative(x):
            while parent[x] != x:
                x = parent[x]
            return x

        for (x, y), exp_2k, edge_state in zip(EDGE, EXP_2K, state):
            if edge_state == 0:
                continue
            parent[representative(x)] = representative(y)
            if edge_state == 1:
                mass *= (exp_2k + 1 / exp_2k) / 2 - 1
            else:
                mass *= (exp_2k - 1 / exp_2k) / 2
                boundary ^= (1 << x) | (1 << y)
        if boundary == 0:
            endpoint = ROOT
        elif boundary.bit_count() == 2 and boundary >> ROOT & 1:
            endpoint = (boundary ^ (1 << ROOT)).bit_length() - 1
        else:
            continue
        component = {}
        for x in range(VERTEX_COUNT):
            root = representative(x)
            component[root] = component.get(root, 0) | (1 << x)
        mass *= 2 ** len(component)
        histogram[endpoint][component[representative(ROOT)]] += mass
    return histogram


def avoidance(histogram, covariance, root_profile):
    normalizer = tuple(sum(row) for row in histogram)
    hit = [F(0)] * (1 << len(PIN))
    for endpoint, row in enumerate(histogram):
        assert normalizer[endpoint] / normalizer[ROOT] == covariance[ROOT][endpoint]
        source_weight = WEIGHT[endpoint] * covariance[ROOT][endpoint] / root_profile
        for component, mass in enumerate(row):
            mask = sum(((component >> x) & 1) << index
                       for index, x in enumerate(PIN))
            hit[mask] += source_weight * mass / normalizer[endpoint]
    assert sum(hit) == 1
    distribution = [F(1)] + [F(0)] * (len(hit) - 1)
    for _ in range(4):
        next_distribution = [F(0)] * len(hit)
        for used, value in enumerate(distribution):
            for new, probability in enumerate(hit):
                if used & new == 0:
                    next_distribution[used | new] += value * probability
        distribution = next_distribution
    result = sum(distribution)
    empty, first, second, both = hit
    assert result == empty ** 4 + 4 * empty ** 3 * (first + second + both) \
        + 12 * empty ** 2 * first * second
    return result, hit


def main():
    # The displayed graph is an induced nearest-neighbor lattice subgraph.
    actual_edge = {tuple(sorted(edge)) for edge in EDGE}
    geometric_edge = {(x, y) for x in range(VERTEX_COUNT)
                      for y in range(x + 1, VERTEX_COUNT)
                      if sum(abs(a - b) for a, b in zip(COORDINATE[x], COORDINATE[y])) == 1}
    assert actual_edge == geometric_edge
    configuration, probability, probe, covariance = spin_data()
    group = conditional_group(configuration, probability, probe)
    value = response(group)
    profile = tuple(sum(WEIGHT[x] * covariance[x][z]
                        for x in range(VERTEX_COUNT))
                    for z in range(VERTEX_COUNT))
    initial = profile[ROOT] ** 4 / 4
    probability, hit = avoidance(current_histogram(), covariance, profile[ROOT])
    proposed = initial * probability
    additive = initial * (1 - 6 * sum((covariance[ROOT][u] * profile[u]
                                      / profile[ROOT]) ** 2 for u in PIN))
    assert profile[ROOT] == F(2567835661, 1706214911)
    assert F(6121059, 10**7) < value / initial < F(6121060, 10**7)
    assert F(6121146, 10**7) < probability < F(6121147, 10**7)
    assert value < proposed
    assert value > additive
    report = {
        "graph": "homogeneous induced nearest-neighbor square with a three-edge pendant path",
        "exp_2K": list(map(str, EXP_2K)),
        "root": ROOT,
        "pin": PIN,
        "weight": list(map(str, WEIGHT)),
        "root_profile": str(profile[ROOT]),
        "response": str(value),
        "proposed_lower_bound": str(proposed),
        "difference": str(value - proposed),
        "one_arm_pin_mask_law": list(map(str, hit)),
        "four_arm_avoidance": str(probability),
        "normalized_response": float(value / initial),
        "normalized_proposed_lower_bound": float(probability),
        "normalized_additive_lower_bound": float(additive / initial),
        "check": "exact Fourier/direct-replica agreement; all current normalizers; strict failure; additive bound survives",
    }
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
