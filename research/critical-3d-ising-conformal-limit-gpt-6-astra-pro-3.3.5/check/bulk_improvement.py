"""Finite exact check of bulk-improvement.md; not a scaling-limit test."""

from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json


def conditional_pair_check():
    """Eight-site path; observable range 2, original Gibbs range 1."""
    pairs = [(i, j) for i in range(8) for j in range(i + 1, 8) if j - i <= 2]
    coefficient = {e: F((-1) ** k * (1 + k % 4), 4)
                   for k, e in enumerate(pairs)}
    selected = [(0, 1), (5, 7)]
    assert all(abs(x - y) > 2 for x in selected[0] for y in selected[1])
    inside = [0, 1, 5, 7]
    outside = [2, 3, 4, 6]
    kappa = F(1, 4096)  # exp(-24 beta), beta=log(2)/2.
    lower = kappa * sum(coefficient[e] ** 2 for e in selected)
    conditional_variance = []
    checked_configurations = 0
    for outside_sig in product((-1, 1), repeat=4):
        fixed = dict(zip(outside, outside_sig))
        rows = []
        joint_weight = {}
        for inside_sig in product((-1, 1), repeat=4):
            sig = fixed | dict(zip(inside, inside_sig))
            weight = F(2) ** sum(sig[i] == sig[i + 1] for i in range(7))
            total = sum(c * sig[i] * sig[j] for (i, j), c in coefficient.items())
            exterior = sum(c * sig[i] * sig[j] for (i, j), c in coefficient.items()
                           if i in outside and j in outside)
            block_sum = F(0)
            for x, y in selected:
                alpha = sum(c * sig[j if i == x else i]
                            for (i, j), c in coefficient.items()
                            if x in (i, j) and y not in (i, j))
                gamma = sum(c * sig[j if i == y else i]
                            for (i, j), c in coefficient.items()
                            if y in (i, j) and x not in (i, j))
                block_sum += coefficient[(x, y)] * sig[x] * sig[y]
                block_sum += alpha * sig[x] + gamma * sig[y]
            assert total == exterior + block_sum
            rows.append((weight, total))
            joint_weight[inside_sig] = weight
            checked_configurations += 1
        z = sum(w for w, s in rows)
        mean = sum(w * s for w, s in rows) / z
        variance = sum(w * s * s for w, s in rows) / z - mean * mean
        assert variance >= lower
        conditional_variance.append(variance)
        # Exact rank-one check of the conditional four-by-four block law.
        reference = (-1, -1)
        for u in product((-1, 1), repeat=2):
            for v in product((-1, 1), repeat=2):
                assert joint_weight[u + v] * joint_weight[reference + reference] == (
                    joint_weight[u + reference] * joint_weight[reference + v])
    return {"original_graph": "eight-site nearest-neighbor path",
            "observable_range": 2, "checked_configuration_count": checked_configurations,
            "conditioned_exterior_count": len(conditional_variance),
            "uniform_conditional_variance_lower_bound": str(lower),
            "smallest_actual_conditional_variance": str(min(conditional_variance)),
            "conditional_block_factorization": "exact"}


def periodic_improvement_check():
    size = 13
    sites = list(product(range(size), repeat=3))

    def shift(x, axis, amount):
        y = list(x)
        y[axis] = (y[axis] + amount) % size
        return tuple(y)

    def wrapped(x):
        return tuple(min(y, size - y) for y in x)

    def second(field, x, axis):
        return (field[shift(x, axis, 2)] - 2 * field[x]
                + field[shift(x, axis, -2)]) / 4

    # h_11=h, h_22=-h, other entries zero; source constant in radius-four cube.
    source = {x: F(int(max(wrapped(x)) <= 4)) for x in sites}
    source_adjoint = {x: second(source, x, 0) - second(source, x, 1) for x in sites}
    interior = {x for x in sites if max(wrapped(x)) <= 1}
    for x in sites:
        if source_adjoint[x]:
            assert x not in interior
            assert shift(x, 1, 1) not in interior

    def evaluate(spin):
        potential = {x: F(spin[x] * spin[shift(x, 1, 1)]) for x in sites}
        direct = sum(source[x] * (second(potential, x, 0) - second(potential, x, 1))
                     for x in sites)
        adjoint = sum(source_adjoint[x] * potential[x] for x in sites)
        assert direct == adjoint
        return direct

    # Reproducible irregular configuration; no random sample is interpreted statistically.
    spin = {x: (-1 if ((17*x[0] + 31*x[1] + 43*x[2] + 11*x[0]*x[2]) % 19) < 9 else 1)
            for x in sites}
    value = evaluate(spin)
    for flip in interior:
        changed = dict(spin)
        changed[flip] *= -1
        assert evaluate(changed) == value
    return {"periodic_side_length": size, "interior_site_count": len(interior),
            "nonzero_source_adjoint_site_count": sum(bool(v) for v in source_adjoint.values()),
            "exact_improvement_value": str(value),
            "interior_single_spin_flip_invariance": "all 27 flips checked"}


if __name__ == "__main__":
    result = {"status": "passed", "pair": conditional_pair_check(),
              "improvement": periodic_improvement_check(),
              "scope": "finite algebra and support only; no continuum inference"}
    output = json.dumps(result, indent=2) + "\n"
    Path(__file__).with_suffix(".json").write_text(output)
    print(output, end="")
