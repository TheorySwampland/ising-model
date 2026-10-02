"""Exact certificates accompanying tree-boundary-prediction.md."""

from fractions import Fraction as F
from itertools import product


def ising_law(vertex_count, edges):
    """Return the zero-field law from rational tanh(edge coupling)."""
    weights = {}
    for spin in product((-1, 1), repeat=vertex_count):
        weight = F(1)
        for u, v, reliability in edges:
            weight *= 1 + reliability * spin[u] * spin[v]
        weights[spin] = weight
    normalizer = sum(weights.values())
    return {spin: weight / normalizer for spin, weight in weights.items()}


def prediction(law, observed, varying_edge=None):
    """Predict spin 0; optionally differentiate in one physical coupling J."""
    if varying_edge is None:
        score = {spin: F(0) for spin in law}
    else:
        u, v = varying_edge
        edge_mean = sum(prob * spin[u] * spin[v] for spin, prob in law.items())
        score = {spin: spin[u] * spin[v] - edge_mean for spin in law}
    groups = {}
    for spin, prob in law.items():
        key = tuple(spin[v] for v in observed)
        q, z, dq, dz = groups.get(key, (F(0), F(0), F(0), F(0)))
        groups[key] = (
            q + prob,
            z + prob * spin[0],
            dq + prob * score[spin],
            dz + prob * spin[0] * score[spin],
        )
    value = sum(z * z / q for q, z, _, _ in groups.values())
    derivative = sum(
        2 * z * dz / q - z * z * dq / (q * q)
        for q, z, dq, dz in groups.values()
    )
    return value, derivative


def deficit(law, edge=None):
    a, da = prediction(law, (1,), edge)
    b, db = prediction(law, (2, 3, 4), edge)
    union, du = prediction(law, (1, 2, 3, 4), edge)
    return a + b - union, da + db - du


star = ising_law(4, [(0, 1, F(9, 10)), (0, 2, F(1, 2)), (0, 3, F(1, 2))])
assert prediction(star, (1,))[0] == F(81, 100)
assert prediction(star, (1, 2))[0] == F(262, 319)
assert prediction(star, (1, 3))[0] == F(262, 319)
assert prediction(star, (1, 2, 3))[0] == F(50567, 60200)
submodular_deficit = (
    prediction(star, (1, 2))[0]
    + prediction(star, (1, 3))[0]
    - prediction(star, (1, 2, 3))[0]
    - prediction(star, (1,))[0]
)
assert submodular_deficit == -F(141151, 19203800)

edges = [(0, 1, F(4, 5)), (0, 2, F(9, 10)), (0, 3, F(1, 2)), (0, 4, F(1, 2))]
baseline = ising_law(5, edges)
strengthened = ising_law(5, edges + [(3, 4, F(1, 2))])
baseline_deficit, edge_derivative = deficit(baseline, (3, 4))
strengthened_deficit, _ = deficit(strengthened)
assert baseline_deficit == F(1190108, 2069375)
assert edge_derivative == -F(105051, 8277500)
assert strengthened_deficit == F(3535307, 6208125)
assert strengthened_deficit - baseline_deficit == -F(35017, 6208125)

print(f"Submodular deficit: {submodular_deficit}")
print(f"Observed-edge derivative at zero: {edge_derivative}")
print(f"Observed-edge finite change: {strengthened_deficit - baseline_deficit}")
print("All exact finite-example certificates passed.")
