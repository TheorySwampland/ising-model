"""Exact finite Edwards--Sokal and cluster zero-bias checks.

Run: uv run --no-project python check/cluster_stein.py
Only integer and Fraction arithmetic is used. No asymptotic claim is tested
by simulation. All induced cubic fixtures use the original free pair model.
"""

from collections import defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import comb
import json
from pathlib import Path


def induced_edges(vertices):
    return [(i, j) for i, j in combinations(range(len(vertices)), 2)
            if sum(abs(a-b) for a, b in zip(vertices[i], vertices[j])) == 1]


def clusters(n, edges, mask):
    parent = list(range(n))

    def root(i):
        while parent[i] != i:
            i = parent[i]
        return i

    for e, (i, j) in enumerate(edges):
        if mask >> e & 1:
            parent[root(i)] = root(j)
    result = defaultdict(list)
    for i in range(n):
        result[root(i)].append(i)
    return list(result.values())


def sign_moments(masses, degree=8):
    moments = [1] + [0] * degree
    for mass in masses:
        moments = [
            sum(comb(k, j) * mass**j * moments[k-j]
                for j in range(0, k+1, 2))
            for k in range(degree+1)
        ]
    return moments


def fixture(name, vertices, weights, edge_probabilities):
    edges = induced_edges(vertices)
    assert len(edges) == len(edge_probabilities)
    n = len(vertices)
    z_spin = 0
    spin_moments = [0] * 9
    spin_pairs = [[0] * n for _ in range(n)]
    for spins in product((-1, 1), repeat=n):
        probability_numerator = 1
        for (i, j), (p, q) in zip(edges, edge_probabilities):
            assert 0 < p < q
            probability_numerator *= q if spins[i] == spins[j] else q-p
        source = sum(a*s for a, s in zip(weights, spins))
        z_spin += probability_numerator
        for k in range(9):
            spin_moments[k] += probability_numerator * source**k
        for i in range(n):
            for j in range(n):
                spin_pairs[i][j] += probability_numerator * spins[i]*spins[j]

    z_fk = s2_total = s2_square_total = s4_total = b_total = 0
    zero_bias_numerators = {k: 0 for k in (0, 2, 4, 6)}
    endpoint_moments = {k: 0 for k in (0, 2, 4, 6)}
    connection_numerators = [[0] * n for _ in range(n)]
    for mask in range(1 << len(edges)):
        components = clusters(n, edges, mask)
        numerator = 2**len(components)
        for e, (p, q) in enumerate(edge_probabilities):
            numerator *= p if mask >> e & 1 else q-p
        masses = [sum(weights[i] for i in c) for c in components]
        s2 = sum(a*a for a in masses)
        s4 = sum(a**4 for a in masses)
        moments = sign_moments(masses)
        assert moments[2] == s2
        assert moments[4] == 3*s2*s2-2*s4
        z_fk += numerator
        s2_total += numerator*s2
        s2_square_total += numerator*s2*s2
        s4_total += numerator*s4
        b_total += numerator*sum(
            mass*sum(weights[i]**3 for i in c)
            for mass, c in zip(masses, components))
        for c in components:
            for i in c:
                for j in c:
                    connection_numerators[i][j] += numerator
        for k in endpoint_moments:
            endpoint_moments[k] += numerator*s2*moments[k]
        for index, mass in enumerate(masses):
            other_moments = sign_moments(masses[:index]+masses[index+1:])
            for k in zero_bias_numerators:
                # 105 is divisible by every odd denominator through 7.
                integral_numerator = sum(
                    comb(k, j)*mass**j*(105//(j+1))*other_moments[k-j]
                    for j in range(0, k+1, 2))
                zero_bias_numerators[k] += numerator*mass*mass*integral_numerator

    assert z_fk == z_spin
    assert connection_numerators == spin_pairs
    assert s2_total == spin_moments[2]
    assert spin_moments[4] == 3*s2_square_total-2*s4_total
    assert s2_total == sum(
        weights[i]*weights[j]*connection_numerators[i][j]
        for i in range(n) for j in range(n))
    for k, value in zero_bias_numerators.items():
        assert (k+1)*value == 105*spin_moments[k+2]
    assert endpoint_moments[0] == s2_total
    assert endpoint_moments[2] == s2_square_total

    variance = Fraction(s2_total, z_fk)
    h = Fraction(s4_total, z_fk)/variance**2
    v = Fraction(s2_square_total, z_fk)/variance**2-1
    b = Fraction(b_total, z_fk)/variance**2
    deficit = 3-Fraction(spin_moments[4], z_spin)/variance**2
    assert deficit == 2*h-3*v
    assert h >= b
    assert 0 <= deficit <= 2
    return {
        "name": name,
        "vertices": n,
        "edges": len(edges),
        "spin_atoms": 2**n,
        "FK_atoms": 2**len(edges),
        "variance": str(variance),
        "normalized_fourth_cluster_mass": str(h),
        "normalized_cluster_variance": str(v),
        "single_flip_B": str(b),
        "fourth_deficit": str(deficit),
        "FK_endpoint_second_moment": str(1+v),
        "HB_endpoint_second_moment_from_proved_identity": str(1-deficit/3+2*b/3),
        "zero_bias_even_moments_checked": [0, 2, 4, 6],
    }


def main():
    fixtures = [
        ("edge", [(0, 0, 0), (1, 0, 0)], [1, 1], [(2, 3)]),
        ("path3", [(0, 0, 0), (1, 0, 0), (2, 0, 0)],
         [1, 2, 3], [(1, 3), (2, 5)]),
        ("square", list(product(range(2), range(2), range(1))),
         [1, 2, 1, 3], [(1, 3), (2, 5), (3, 7), (1, 2)]),
        ("cube", list(product(range(2), repeat=3)),
         list(range(1, 9)), [(1, 3)]*12),
    ]
    result = [fixture(*args) for args in fixtures]
    # Independently explicit two-spin Poisson solution:
    # F_Y=Y/(1-t); T=(1-t sigma_1 sigma_2)/(1-t^2).
    t = Fraction(1, 2)
    original = {2: (1+t)/4, -2: (1+t)/4, 0: (1-t)/2}
    hb = {m: p*((1-t)/(1-t*t) if m else (1+t)/(1-t*t))
          for m, p in original.items()}
    fk = {2: Fraction(5, 12), -2: Fraction(5, 12), 0: Fraction(1, 6)}
    assert hb == {2: Fraction(1, 4), -2: Fraction(1, 4), 0: Fraction(1, 2)}
    assert sum(hb.values()) == sum(fk.values()) == 1
    assert sum(p*m*m for m, p in hb.items())/3 == Fraction(2, 3)
    assert sum(p*m*m for m, p in fk.items())/3 == Fraction(10, 9)
    report = {
        "status": "all exact finite checks passed",
        "fixtures": result,
        "dimer_endpoint_laws_for_unnormalized_source": {
            "FK": {str(k): str(v) for k, v in fk.items()},
            "heat_bath": {str(k): str(v) for k, v in hb.items()},
            "common_zero_bias": "uniform on [-2,2]",
        },
        "asymptotic_scope": "No finite check substitutes for the proved Curie-Weiss/ER limits.",
    }
    output = Path(__file__).with_suffix(".json")
    output.write_text(json.dumps(report, indent=2)+"\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
