"""Exact structural check for the actual plaquette shear manuscript.

Checks only: the plaquette's reflection characters; the full two-by-two
tangential covariance matrix at normal lag one, including shared spins
on a site-reflection plane, in a finite free nearest-neighbor Ising box.
This is not a numerical proof of the infinite-volume Fourier/Dirichlet
theorem. No beta_c approximation or sampling is used.
"""

from fractions import Fraction
from itertools import product
import json
from pathlib import Path


def sign_checks():
    vertices = tuple(product(range(2), repeat=2))
    count = 0
    for values in product((-1, 1), repeat=4):
        sigma = dict(zip(vertices, values))

        def q(transform=lambda p: p):
            return (
                sigma[transform((0, 0))] * sigma[transform((1, 1))]
                - sigma[transform((1, 0))] * sigma[transform((0, 1))]
            )

        value = q()
        assert q(lambda p: (1 - p[0], p[1])) == -value
        assert q(lambda p: (p[0], 1 - p[1])) == -value
        assert q(lambda p: (p[1], p[0])) == value
        count += 1
    return {"configurations": count, "characters": [-1, -1, 1]}


def lag_one_check(q_weight):
    vertices = tuple(product(range(3), range(2), range(2)))
    index = {p: i for i, p in enumerate(vertices)}
    edges = []
    for p in vertices:
        for axis in range(3):
            t = list(p)
            t[axis] += 1
            t = tuple(t)
            if t in index:
                edges.append((index[p], index[t]))

    partition = 0
    means = [0] * 4
    matrix = [[0, 0], [0, 0]]
    for sigma in product((-1, 1), repeat=len(vertices)):
        agrees = sum(sigma[i] == sigma[j] for i, j in edges)
        weight = q_weight**agrees
        partition += weight

        def shear(n, z):
            return (
                sigma[index[n, 0, z]] * sigma[index[n + 1, 1, z]]
                - sigma[index[n + 1, 0, z]] * sigma[index[n, 1, z]]
            )

        left = [shear(0, z) for z in range(2)]
        right = [shear(1, z) for z in range(2)]
        for i, value in enumerate(left + right):
            means[i] += weight * value
        for i in range(2):
            for j in range(2):
                matrix[i][j] += weight * left[i] * right[j]

    assert means == [0, 0, 0, 0]
    assert matrix[0][0] == matrix[1][1]
    assert matrix[0][1] == matrix[1][0]
    eigenvalues = [
        Fraction(matrix[0][0] + matrix[0][1], partition),
        Fraction(matrix[0][0] - matrix[0][1], partition),
    ]
    assert all(value <= 0 for value in eigenvalues)
    return {
        "q_exp_2beta": q_weight,
        "vertices": len(vertices),
        "edges": len(edges),
        "configurations": 2 ** len(vertices),
        "partition_integer": partition,
        "covariance_numerators": matrix,
        "covariance_eigenvalues": [str(value) for value in eigenvalues],
        "negative_semidefinite": True,
        "plane": "x1 = 1; Q(1,0,z) includes plane spins",
    }


def main():
    output = {
        "scope": "Finite free 3 x 2 x 2 NN Ising, exact lag-one RP check only",
        "normalization": (
            "Gibbs weight q^(number of agreeing NN edges), q=exp(2 beta); "
            "the configuration-independent factor cancels in expectations"
        ),
        "plaquette_characters": sign_checks(),
        "lag_one_checks": [lag_one_check(q) for q in (2, 3, 5)],
        "infinite_volume_claim_verified_by": (
            "Analytic proof in work/shear-spectral-estimate.md, not enumeration"
        ),
    }
    destination = Path(__file__).with_suffix(".json")
    destination.write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"checks_passed": 4, "output": str(destination)}))


if __name__ == "__main__":
    main()
