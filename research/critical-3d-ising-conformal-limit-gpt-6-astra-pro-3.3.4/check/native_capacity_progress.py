"""Exact finite calibrations for PC9--PC19, not a critical simulation.

Run with uv run python.  Geometry is checked from Manhattan adjacency,
independently of the claimed edge list.  Current counts are not truncated:
the probability calculation checks the exact conditional Bernoulli support
law at one rational parameter, while the all-count reduction is analytic.
"""

from fractions import Fraction as F
from itertools import combinations, product
import json


def edge(a, b):
    return tuple(sorted((a, b)))


def boundary(edges):
    result = set()
    for e in edges:
        for x in e:
            if x in result:
                result.remove(x)
            else:
                result.add(x)
    return result


def geometry(n, m):
    h = m // 2 - 2
    perimeter = (
        [(y, 0) for y in range(h + 1)]
        + [(h, 1), (h, 2)]
        + [(y, 2) for y in range(h - 1, -1, -1)]
        + [(0, 1)]
    )
    assert len(perimeter) == m and len(set(perimeter)) == m
    vertices = {(x, y, z) for x in range(n + 1) for y, z in perimeter}
    actual = {
        edge(a, b)
        for a, b in combinations(vertices, 2)
        if sum(abs(a[i] - b[i]) for i in range(3)) == 1
    }
    cycles = []
    for x in range(n + 1):
        cycles.append({
            edge((x, *perimeter[j]), (x, *perimeter[(j + 1) % m]))
            for j in range(m)
        })
    cycle_edges = set().union(*cycles)
    rungs = {
        edge((x, *yz), (x + 1, *yz))
        for x in range(n) for yz in perimeter
    }
    assert actual == cycle_edges | rungs
    assert len(vertices) == (n + 1) * m
    assert len(actual) == (2 * n + 1) * m
    degrees = {a: sum(a in e for e in actual) for a in vertices}
    assert max(degrees.values()) == 4

    def arc(x):
        return {
            edge((x, *perimeter[j]), (x, *perimeter[j + 1]))
            for j in range(h + 2)
        }

    first = arc(0) | set().union(*cycles[1:])
    second = cycles[0] | arc(n)
    marks1 = {(0, 0, 0), (0, h, 2)}
    marks2 = {(n, 0, 0), (n, h, 2)}
    assert boundary(first) == marks1 and boundary(second) == marks2
    assert first | second == cycle_edges
    assert not (first | second) & rungs

    plaquettes = []
    for x in range(1, n, 2):
        for j in range(0, m, 2):
            a, b = perimeter[j], perimeter[j + 1]
            square = {
                edge((x, *a), (x, *b)),
                edge((x + 1, *a), (x + 1, *b)),
                edge((x, *a), (x + 1, *a)),
                edge((x, *b), (x + 1, *b)),
            }
            assert square <= actual and len(square & first) == 2
            assert not boundary(square)
            plaquettes.append(square)
    assert len(plaquettes) == (m // 2) * (n // 2)
    assert len(set().union(*plaquettes)) == 4 * len(plaquettes)
    seen = set()
    for toggles in product((False, True), repeat=len(plaquettes)):
        pattern = set(first)
        for toggle, square in zip(toggles, plaquettes):
            if toggle:
                pattern.symmetric_difference_update(square)
        assert len(pattern) == len(first) and boundary(pattern) == marks1
        seen.add(frozenset(pattern))
    assert len(seen) == 2 ** len(plaquettes)
    return {
        "n": n, "m": m, "vertices": len(vertices), "edges": len(actual),
        "maximum_degree": max(degrees.values()),
        "disjoint_plaquettes": len(plaquettes),
        "equal_weight_parity_patterns": len(seen),
    }


def probability(bits, parameter):
    count = sum(bits)
    return parameter ** count * (1 - parameter) ** (len(bits) - count)


def bernoulli_calibration():
    n, m = 2, 2
    q, p0, p = F(2, 7), F(2, 9), F(4, 9)
    assert (1 - p0) * (1 - q) == 1 - p
    states = list(product((0, 1), repeat=n * m))
    mean_capacity = mean_connection = F(0)
    for base in states:
        closed = [j for j in range(n) if not any(base[j * m:(j + 1) * m])]
        certificates = [
            {gate * m + choice for gate, choice in zip(closed, choices)}
            for choices in product(range(m), repeat=len(closed))
        ]
        first = second = connection = F(0)
        for reserve in states:
            weight = probability(reserve, q)
            opened = {i for i, b in enumerate(reserve) if b}
            z = sum((F(1, len(certificates)) / q ** len(c)
                     for c in certificates if c <= opened), F(0))
            first += weight * z
            second += weight * z * z
            connects = all(any(base[j * m + i] or reserve[j * m + i]
                               for i in range(m)) for j in range(n))
            connection += weight * connects
        assert first == 1
        r = m * q / (1 + (m - 1) * q)
        assert 1 / second == r ** len(closed)
        assert connection == (1 - (1 - q) ** m) ** len(closed)
        base_weight = probability(base, p0)
        mean_capacity += base_weight / second
        mean_connection += base_weight * connection
    u = (1 - p0) ** m
    r = m * q / (1 + (m - 1) * q)
    assert mean_capacity == (1 - u + u * r) ** n
    assert mean_connection == (1 - (1 - p) ** m) ** n
    assert mean_capacity < mean_connection
    return {
        "n": n, "m": m, "p": str(p), "p0": str(p0), "q": str(q),
        "base_states": len(states), "reserve_states_per_base": len(states),
        "conditional_support_cases": len(states) ** 2,
        "averaged_capacity": str(mean_capacity),
        "physical_connection_probability": str(mean_connection),
    }


def main():
    fixtures = [geometry(n, m) for n, m in [(2, 8), (3, 10), (4, 12)]]
    output = {
        "status": "PASS", "geometry_fixtures": fixtures,
        "parity_patterns_verified": sum(x["equal_weight_parity_patterns"] for x in fixtures),
        "bernoulli_calibration": bernoulli_calibration(),
        "scope": "Exact finite geometry and conditional-support checks only; no critical estimate or optimality proof by computation.",
    }
    print(json.dumps(output, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
