"""Exact rational spot check of the new cycle loop identity and a failed sign.

This finite four-cycle is not evidence for the critical lattice. The analytic
proof of the identity is in batch14-cycle-source-compensation.md.
"""
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path


def inverse(a):
    n = len(a)
    b = [list(row) + [F(i == j) for j in range(n)] for i, row in enumerate(a)]
    for k in range(n):
        pivot = next(i for i in range(k, n) if b[i][k])
        b[k], b[pivot] = b[pivot], b[k]
        z = b[k][k]
        b[k] = [x / z for x in b[k]]
        for i in range(n):
            if i != k:
                z = b[i][k]
                b[i] = [x - z * y for x, y in zip(b[i], b[k])]
    return [row[n:] for row in b]


def main():
    n = 4
    t = F(4, 5)
    kappa = (1 - t**n) / (1 + t**n)
    w = ((1 - t) / (1 + t)) / kappa
    state = list(product([-1, 1], repeat=n))
    mass = []
    for spin in state:
        z = F(1)
        for i in range(n):
            z *= 1 + t * spin[i] * spin[(i + 1) % n]
        mass.append(z)
    normalizer = sum(mass)
    mass = [z / normalizer for z in mass]
    g = [[sum(z * s[i] * s[j] for z, s in zip(mass, state)) for j in range(n)] for i in range(n)]
    response = [sum(row) * w for row in g]
    assert response == [F(1)] * n
    c = [[x * x for x in row] for row in g]
    precision = inverse(c)
    energy = sum(sum(row) for row in precision)
    second = sum(z * (w * sum(s))**2 for z, s in zip(mass, state))
    fourth = sum(z * (w * sum(s))**4 for z, s in zip(mass, state))
    deficit = (3 * second**2 - fourth) / 2
    diagonal = n * w
    alpha = F(1) / (1 + t)
    edge_d = (1 - t * t) / (1 + t * t)
    e0 = n * edge_d
    drow = e0
    sterm = e0
    edge_contrast = n * t * edge_d * alpha**2 * 2
    qterm = 4 * n * t * t * edge_d * alpha**4
    positive_edge_remainder = edge_contrast - 2 * qterm
    loop_bracket = e0 + kappa * diagonal - 3 * kappa * second**2 + kappa**2 * sterm**2 / (2 * kappa + (1 - kappa**2) * drow)
    beta = (1 - kappa**2) / 2
    predicted_energy = (e0 - beta * sterm**2 / (kappa + beta * drow)) / kappa
    predicted_deficit = (e0 - qterm) / kappa**3 - F(3, 2) * (1 - kappa**2) * second**2 / kappa**2
    residual = 2 * deficit - energy - diagonal
    predicted_residual = (positive_edge_remainder + (1 - kappa**2) * loop_bracket) / kappa**3
    assert energy == predicted_energy
    assert deficit == predicted_deficit
    assert residual == predicted_residual
    assert loop_bracket < 0
    assert positive_edge_remainder > 0 and residual > 0
    values = dict(t=t, kappa=kappa, source_weight_each=w, response_each=F(1), C=second, K=deficit, E=energy, D0=diagonal, E0=e0, T=edge_contrast, Q=qterm, edge_remainder=positive_edge_remainder, loop_bracket=loop_bracket, full_residual=residual)
    result = {"graph": "four-cycle", "arithmetic": "fractions.Fraction; direct enumeration of all 16 spin configurations", "value": {key: str(value) for key, value in values.items()}, "identities": {"cycle_energy": True, "cycle_deficit": True, "full_residual": True}, "failed_candidate": "loop_bracket >= 0", "failure": "strictly negative exact value; the separate loop correction cannot be dropped", "full_compensation_candidate": "strictly positive on this example; this is not a general proof"}
    Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
