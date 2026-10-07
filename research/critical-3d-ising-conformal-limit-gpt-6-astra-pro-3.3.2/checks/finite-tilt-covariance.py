"""Exact finite calibration for FT10--FT20; not an infinite-state proof.

Run: uv run --offline python checks/finite-tilt-covariance.py --output output/finite-tilt-covariance.json
All spin weights and fields are rational: tanh(J_e) is a Fraction and
h_i=n_i log(2), hence exp(sum h_i sigma_i)=2**sum n_i sigma_i.
The variance-one source is f=n/sqrt(v), tilt t=sqrt(v) log(2).
No floating-point eigenvalue decision or approximate current cutoff is used.
"""

from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path
import argparse
import json


def zeros(n):
    return [[Q(0) for _ in range(n)] for _ in range(n)]


def determinant(matrix):
    a = [row[:] for row in matrix]
    result = Q(1)
    for k in range(len(a)):
        pivot = next((i for i in range(k, len(a)) if a[i][k]), None)
        if pivot is None:
            return Q(0)
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            result = -result
        value = a[k][k]
        result *= value
        for i in range(k + 1, len(a)):
            ratio = a[i][k] / value
            for j in range(k + 1, len(a)):
                a[i][j] -= ratio * a[k][j]
    return result


def psd_check(matrix, label):
    n = len(matrix)
    assert all(matrix[i][j] == matrix[j][i] for i in range(n) for j in range(n)), label
    count = 0
    minimum = None
    for k in range(1, n + 1):
        for ix in combinations(range(n), k):
            value = determinant([[matrix[i][j] for j in ix] for i in ix])
            assert value >= 0, (label, ix, value)
            minimum = value if minimum is None else min(minimum, value)
            count += 1
    return {"principal_minors": count, "minimum_exact": str(minimum)}


def project(matrix, columns):
    n = len(matrix)
    return [[sum((r[i] * matrix[i][j] * s[j] for i in range(n) for j in range(n)), Q(0))
             for s in columns] for r in columns]


def audit(name, source, edge):
    n = len(source)
    records = []
    total = Q(0)
    for spin in product((-1, 1), repeat=n):
        weight = Q(1)
        for i, j, tangent in edge:
            assert 0 <= tangent < 1
            weight *= 1 + tangent * spin[i] * spin[j]
        exponent = sum(source[i] * spin[i] for i in range(n))
        tilt = Q(2) ** exponent
        records.append((spin, weight, tilt))
        total += weight
    records = [(spin, weight / total, tilt) for spin, weight, tilt in records]
    mgf = sum((p * tilt for _, p, tilt in records), Q(0))
    mean = [sum((p * tilt * spin[i] for spin, p, tilt in records), Q(0)) / mgf for i in range(n)]
    g, covariance, h = zeros(n), zeros(n), zeros(n)
    for i in range(n):
        for j in range(n):
            g[i][j] = sum((p * spin[i] * spin[j] for spin, p, _ in records), Q(0))
            covariance[i][j] = sum((p * tilt * spin[i] * spin[j] for spin, p, tilt in records), Q(0)) / mgf - mean[i] * mean[j]
            h[i][j] = sum((p * spin[i] * spin[j] * ((tilt + 1 / tilt) / 2 - 1)
                           for spin, p, tilt in records), Q(0))
    gn = [sum((g[i][j] * source[j] for j in range(n)), Q(0)) for i in range(n)]
    variance = sum((source[i] * gn[i] for i in range(n)), Q(0))
    assert variance > 0 and gn[-1] > 0
    center = []
    for i in range(n - 1):
        r = [Q(0) for _ in range(n)]
        r[i], r[-1] = Q(1), -gn[i] / gn[-1]
        assert sum((r[j] * gn[j] for j in range(n)), Q(0)) == 0
        center.append(r)
    upper = [[g[i][j] - covariance[i][j] for j in range(n)] for i in range(n)]
    lower = [[covariance[i][j] - g[i][j] / mgf**2 for j in range(n)] for i in range(n)]
    strong = [[covariance[i][j] - g[i][j] / mgf - h[i][j] / mgf**2 for j in range(n)] for i in range(n)]
    assert all(value >= 0 for row in upper for value in row), name
    assert all(value >= 0 for row in covariance for value in row), name

    # The two-copy identity is checked entrywise, including the tilted means.
    replica = zeros(n)
    for spin, p, tilt in records:
        for other, q, other_tilt in records:
            c = (tilt * other_tilt + 1 / (tilt * other_tilt)) / 2
            for i in range(n):
                for j in range(n):
                    replica[i][j] += p * q * (spin[i] - other[i]) * (spin[j] - other[j]) * c / (2 * mgf**2)
    assert replica == covariance, (name, "FT10 replica identity")

    checks = {"C": psd_check(covariance, name + " C"),
              "G_minus_C": psd_check(upper, name + " upper"),
              "C_minus_G_over_M_squared": psd_check(lower, name + " lower")}
    if center:
        checks["centered_strong_remainder"] = psd_check(project(strong, center), name + " centered FT14")
    if name == "two_independent_equal":
        assert project(strong, center) == [[Q(0)]]
        assert project(h, center) == [[Q(0)]]
    if name == "one_spin_scope_control":
        # The stronger M^{-1} bound would be false without orthogonality.
        assert covariance[0][0] - g[0][0] / mgf == -Q(4, 25)
    return {"name": name, "spins": n, "configurations": len(records),
            "source_integer": source,
            "tanh_coupling": [[i, j, str(t)] for i, j, t in edge],
            "raw_variance_exact": str(variance), "M_exact": str(mgf),
            "replica_identity": True, "entrywise_comparison": True,
            "matrix_checks": checks}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    cases = [
        ("one_spin_scope_control", [1], []),
        ("two_independent_equal", [1, 1], []),
        ("two_independent_unequal", [1, 2], []),
        ("two_connected", [2, 1], [(0, 1, Q(2, 3))]),
        ("path_four", [1, 2, 1, 3], [(0, 1, Q(1, 3)), (1, 2, Q(3, 5)), (2, 3, Q(2, 7))]),
        ("cycle_four", [2, 1, 3, 1], [(0, 1, Q(1, 2)), (1, 2, Q(2, 3)), (2, 3, Q(1, 4)), (3, 0, Q(3, 7))]),
        ("complete_four", [1, 3, 2, 1], [(i, j, Q(1 + i, 7 + j)) for i, j in combinations(range(4), 2)]),
    ]
    result = {"scope": "Exact finite-spin calibration only; analytic proof and infinite-state passage are separate.",
              "arithmetic": "Python fractions.Fraction; every principal minor checked exactly",
              "case": [audit(*case) for case in cases]}
    result["total_principal_minors"] = sum(item["principal_minors"] for case in result["case"] for item in case["matrix_checks"].values())
    result["sharp_centered_equality"] = True
    result["noncentered_M_inverse_bound_refuted"] = True
    rendered = json.dumps(result, indent=2, ensure_ascii=False) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered)
    print(rendered)


if __name__ == "__main__":
    main()
