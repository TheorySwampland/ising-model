"""Exact K_{2,3} Ising boundary-conditioning checks.

Run with: uv run boundary_markov.py

The five-spin Boltzmann weights are evaluated as rational exp(K) powers.
This checks the finite counterexample, not a scaling limit or Gaussian spectrum.
"""

from fractions import Fraction as Q
from itertools import product
import json
from pathlib import Path


def invert(matrix):
    """Gauss-Jordan elimination over Fraction, independently of symmetry."""
    n = len(matrix)
    augmented = [
        list(row) + [Q(i == j) for j in range(n)]
        for i, row in enumerate(matrix)
    ]
    for col in range(n):
        pivot = next(row for row in range(col, n) if augmented[row][col])
        augmented[col], augmented[pivot] = augmented[pivot], augmented[col]
        scale = augmented[col][col]
        augmented[col] = [value / scale for value in augmented[col]]
        for row in range(n):
            if row != col:
                scale = augmented[row][col]
                augmented[row] = [
                    left - scale * right
                    for left, right in zip(augmented[row], augmented[col])
                ]
    inverse = [row[n:] for row in augmented]
    assert all(
        sum((matrix[i][k] * inverse[k][j] for k in range(n)), Q(0))
        == Q(i == j)
        for i in range(n)
        for j in range(n)
    )
    return inverse


def determinant3(matrix):
    a, b, c = matrix[0]
    d, e, f = matrix[1]
    g, h, i = matrix[2]
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)


def check_cell(exp_k):
    q = exp_k
    states = []
    by_boundary = {}
    for left, right, b1, b2, b3 in product((-1, 1), repeat=5):
        boundary = (b1, b2, b3)
        # Original exp[K sum_edges sigma_i sigma_j], with exp(K)=q.
        edge_sum = sum(left * spin + right * spin for spin in boundary)
        weight = q**edge_sum
        assert weight > 0
        states.append((left, right, boundary, weight))
        by_boundary.setdefault(boundary, {})[(left, right)] = weight

    partition = sum((weight for *_, weight in states), Q(0))

    def expectation(function):
        return sum(
            (weight * function(left, right, boundary)
             for left, right, boundary, weight in states),
            Q(0),
        ) / partition

    means = [
        expectation(lambda left, right, boundary: left),
        expectation(lambda left, right, boundary: right),
    ] + [
        expectation(lambda left, right, boundary, j=j: boundary[j])
        for j in range(3)
    ]
    assert means == [Q(0)] * 5

    t1 = (q**2 - 1) / (q**2 + 1)
    t3 = (q**6 - 1) / (q**6 + 1)
    a = (t3 + t1) / 4
    b = (t3 - 3 * t1) / 4
    conditional = {}
    conditional_second_moment = Q(0)
    for boundary, weights in by_boundary.items():
        total = sum(weights.values(), Q(0))
        left_masses = {
            left: sum((weights[left, right] for right in (-1, 1)), Q(0))
            for left in (-1, 1)
        }
        right_masses = {
            right: sum((weights[left, right] for left in (-1, 1)), Q(0))
            for right in (-1, 1)
        }
        assert all(
            weights[left, right] * total == left_masses[left] * right_masses[right]
            for left, right in product((-1, 1), repeat=2)
        )
        mean_left = (left_masses[1] - left_masses[-1]) / total
        mean_right = (right_masses[1] - right_masses[-1]) / total
        spin_sum = sum(boundary)
        spin_product = boundary[0] * boundary[1] * boundary[2]
        direct_tanh = (q**spin_sum - q**(-spin_sum)) / (
            q**spin_sum + q**(-spin_sum)
        )
        assert mean_left == mean_right == direct_tanh
        assert mean_left == a * spin_sum + b * spin_product
        conditional[boundary] = mean_left
        conditional_second_moment += total * mean_left**2 / partition

    for boundary, mean in conditional.items():
        for j in range(3):
            if boundary[j] == -1:
                changed = list(boundary)
                changed[j] = 1
                influence = conditional[tuple(changed)] - mean
                assert 0 <= influence <= 2 * t1
                if q > 1:
                    assert influence > 0

    matrix = [
        [
            expectation(lambda left, right, boundary, i=i, j=j: boundary[i] * boundary[j])
            for j in range(3)
        ]
        for i in range(3)
    ]
    c_left = [
        expectation(lambda left, right, boundary, j=j: left * boundary[j])
        for j in range(3)
    ]
    c_right = [
        expectation(lambda left, right, boundary, j=j: right * boundary[j])
        for j in range(3)
    ]
    v = expectation(lambda left, right, boundary: left * right)
    assert v == conditional_second_moment
    r = matrix[0][1]
    c = c_left[0]
    # Independently derived by the reviewer from the high-temperature expansion.
    denominator = 1 + 3 * t1**4
    assert r == 2 * t1**2 * (1 + t1**2) / denominator
    assert c == t1 * (1 + t1**2)**2 / denominator
    assert v == t1**2 * (3 + t1**4) / denominator
    assert c_left == c_right == [c] * 3
    assert all(matrix[i][j] == (Q(1) if i == j else r)
               for i in range(3) for j in range(3))
    principal_minors = [
        matrix[0][0],
        matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0],
        determinant3(matrix),
    ]
    assert all(minor > 0 for minor in principal_minors)

    inverse = invert(matrix)
    regression = sum(
        (c_left[i] * inverse[i][j] * c_right[j]
         for i in range(3) for j in range(3)),
        Q(0),
    )
    gap = v - regression
    assert regression == 3 * c**2 / (1 + 2 * r)
    assert gap == b**2 * (1 - r) * (1 + 3 * r) / (1 + 2 * r)
    assert gap == (
        4 * t1**6 * (1 - t1**2)**2
        / ((1 + 3 * t1**4) * (1 + 4 * t1**2 + 7 * t1**4))
    )
    hidden_variance = expectation(
        lambda left, right, boundary:
        (conditional[boundary] - c * sum(boundary) / (1 + 2 * r))**2
    )
    assert gap == hidden_variance
    assert (gap > 0 and b < 0) if q > 1 else (gap == 0 and b == 0)

    if q == 2:
        assert partition == Q(5425, 32)
        assert (r, c, v) == (Q(153, 217), Q(867, 1085), Q(4401, 5425))
        assert (a, b) == (Q(51, 130), Q(-27, 130))
        assert gap == Q(46656, 2837275)

    return {
        "exp_K": str(q),
        "tanh_K": str(t1),
        "configurations": len(states),
        "original_Boltzmann_partition": str(partition),
        "conditional_means": [
            {"boundary": list(boundary), "m": str(mean)}
            for boundary, mean in sorted(conditional.items())
        ],
        "boundary_covariance_M": [[str(value) for value in row] for row in matrix],
        "M_inverse": [[str(value) for value in row] for row in inverse],
        "positive_principal_minors": [str(value) for value in principal_minors],
        "c_left": [str(value) for value in c_left],
        "c_right": [str(value) for value in c_right],
        "r": str(r),
        "v": str(v),
        "conditional_mean_coefficients": {"a": str(a), "b": str(b)},
        "linear_boundary_regression_variance": str(regression),
        "Schur_residual": str(gap),
        "hidden_conditional_mean_variance": str(hidden_variance),
        "strict_residual_expected": q > 1,
        "all_checks_passed": True,
    }


def main():
    cases = [Q(1), Q(3, 2), Q(2), Q(3)]
    results = [check_cell(q) for q in cases]
    output = {
        "scope": "Exact finite K_{2,3} zero-field Ising cells; no fixed-Z3 critical or scaling-limit claim.",
        "arithmetic": "fractions.Fraction; original Boltzmann weights exp(K)^sum_edges(sigma_i*sigma_j).",
        "checks": [
            "32 original Boltzmann weights per coupling",
            "conditional factorization and exact monotone conditional means",
            "boundary covariance matrix and its exact inverse",
            "both mixed covariance vectors and the DLR second-moment identity",
            "strict Schur residual equals hidden nonlinear conditional-mean variance",
            "reviewer's independent rational tanh(K) closed forms",
        ],
        "models": results,
        "all_checks_passed": True,
    }
    Path(__file__).with_suffix(".json").write_text(
        json.dumps(output, indent=2, ensure_ascii=False) + "\n"
    )
    print(json.dumps({
        "all_checks_passed": True,
        "models": len(results),
        "configurations_each": 32,
        "positive_couplings": [result["exp_K"] for result in results[1:]],
        "strict_residuals": [result["Schur_residual"] for result in results[1:]],
    }))


if __name__ == "__main__":
    main()
