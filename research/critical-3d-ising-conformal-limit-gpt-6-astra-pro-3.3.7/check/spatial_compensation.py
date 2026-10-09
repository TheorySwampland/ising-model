"""Exact dictionary checks for spatial-compensation.md, SC6/SC10/SC15/SC17/SC31.

Only a six-cycle with two declared rational tanh(J) values and one two-spin
failure identity are tested.  No critical coupling, infinite-volume theorem,
spectral probability asymptotic, or earlier batch checker is evaluated.
"""

from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path
import json


def determinant(a):
    n = len(a)
    if n == 0:
        return F(1)
    b = [list(row) for row in a]
    ans = F(1)
    for j in range(n):
        piv = next((i for i in range(j, n) if b[i][j]), None)
        if piv is None:
            return F(0)
        if piv != j:
            b[piv], b[j] = b[j], b[piv]
            ans = -ans
        x = b[j][j]
        ans *= x
        for k in range(j, n):
            b[j][k] /= x
        for i in range(j + 1, n):
            x = b[i][j]
            for k in range(j, n):
                b[i][k] -= x * b[j][k]
    return ans


def components(n, edges, mask):
    parent = list(range(n))

    def root(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for j, (x, y) in enumerate(edges):
        if mask >> j & 1:
            parent[root(x)] = root(y)
    out = {}
    for x in range(n):
        out.setdefault(root(x), []).append(x)
    return list(out.values())


def mean(atoms, value):
    return sum((p * value(x) for p, x in atoms), F(0))


def cycle_case(t):
    n = 6
    edges = [(i, (i + 1) % n) for i in range(n)]
    base = (4, 1, 0, 0, 0, 1)
    source = [[F(base[(x - j) % n]) for x in range(n)] for j in range(n)]
    spin = []
    for sigma in product((-1, 1), repeat=n):
        weight = F(1)
        for x, y in edges:
            weight *= 1 + t * sigma[x] * sigma[y]
        vals = [sum(source[j][x] * sigma[x] for x in range(n)) for j in range(n)]
        spin.append((weight, vals))
    z_spin = sum((p for p, _ in spin), F(0))
    spin = [(p / z_spin, vals) for p, vals in spin]
    covariance = [[mean(spin, lambda x, i=i, j=j: x[i] * x[j])
                   for j in range(n)] for i in range(n)]
    variance = covariance[0][0]
    assert all(covariance[i][i] == variance for i in range(n))
    p_edge = 2 * t / (1 + t)
    fk = []
    wedge_checks = 0
    for mask in range(1 << len(edges)):
        comp = components(n, edges, mask)
        opened = mask.bit_count()
        weight = F(2) ** len(comp) * p_edge ** opened * (1 - p_edge) ** (len(edges) - opened)
        u = [[sum(source[i][x] for x in c) for c in comp] for i in range(n)]
        q = [[sum(u[i][c] * u[j][c] for c in range(len(comp)))
              for j in range(n)] for i in range(n)]
        # Test a genuinely three-dimensional profile basis and every 2/3 minor.
        rows = (0, 2, 4)
        for degree in (2, 3):
            for chosen in combinations(rows, degree):
                gram_minor = determinant([[q[i][j] for j in chosen] for i in chosen])
                wedge = sum((determinant([[u[i][c] for c in cols] for i in chosen]) ** 2
                             for cols in combinations(range(len(comp)), degree)), F(0))
                assert gram_minor == wedge
                wedge_checks += 1
        fk.append((weight, {"u": u, "q": q, "comp": comp}))
    z_fk = sum((p for p, _ in fk), F(0))
    fk = [(p / z_fk, state) for p, state in fk]

    pair_checks = 0
    fourth_checks = 0
    for i in range(n):
        for j in range(n):
            c = covariance[i][j]
            eq = mean(fk, lambda x: x["q"][i][j])
            assert eq == c
            eq2 = mean(fk, lambda x: x["q"][i][j] ** 2)
            diagonal_product = mean(fk, lambda x: x["q"][i][i] * x["q"][j][j])
            cov_diag = diagonal_product - variance ** 2
            assert 0 <= cov_diag <= 2 * c ** 2
            var_off = eq2 - c ** 2
            tensor = mean(fk, lambda x: sum(
                x["u"][i][r] ** 2 * x["u"][j][r] ** 2
                for r in range(len(x["comp"]))))
            assert 0 <= var_off <= tensor
            assert tensor <= 3 * c * variance
            spin_fourth = mean(spin, lambda x: x[i] ** 2 * x[j] ** 2)
            assert spin_fourth == diagonal_product + 2 * eq2 - 2 * tensor
            assert spin_fourth <= variance ** 2 + 2 * c ** 2
            pair_checks += 1
            fourth_checks += 1

    tr_mean = mean(fk, lambda x: sum(x["q"][i][i] for i in range(n)) / variance)
    tr_second = mean(fk, lambda x: (sum(x["q"][i][i] for i in range(n)) / variance) ** 2)
    frobenius = mean(fk, lambda x: sum(
        x["q"][i][j] ** 2 for i in range(n) for j in range(n)) / variance ** 2)
    rho_sum = sum((covariance[i][j] / variance for i in range(n) for j in range(i + 1, n)), F(0))
    rho_square_sum = sum(((covariance[i][j] / variance) ** 2
                          for i in range(n) for j in range(i + 1, n)), F(0))
    assert tr_mean == n
    assert tr_second - n ** 2 <= 2 * n + 4 * rho_square_sum
    assert frobenius <= 3 * n + 2 * rho_square_sum + 6 * rho_sum
    return {
        "tanh_J": str(t),
        "spin_atoms": len(spin),
        "fk_edge_configurations": len(fk),
        "source": list(base),
        "probe_count": n,
        "common_raw_variance": str(variance),
        "pair_bound_checks": pair_checks,
        "conditional_fourth_checks": fourth_checks,
        "cauchy_binet_checks": wedge_checks,
        "trace_bound_checks": 3,
    }


def edge_failure():
    t = F(1, 3)
    expected_det = 1 - t
    determinant_of_mean = 1 - t ** 2
    signed_raw_cov = -4 * t * (1 - t)
    signed_normalized_cov = signed_raw_cov / (4 * (1 + t) * (1 - t))
    assert expected_det < determinant_of_mean
    assert signed_raw_cov == -F(8, 9)
    assert signed_normalized_cov == -F(1, 4) == -t / (1 + t)
    return {
        "tanh_J": str(t),
        "expected_quenched_determinant": str(expected_det),
        "determinant_of_annealed_matrix": str(determinant_of_mean),
        "signed_raw_diagonal_covariance": str(signed_raw_cov),
        "signed_normalized_diagonal_covariance": str(signed_normalized_cov),
        "checks": 3,
    }


def main():
    result = {
        "status": "PASS",
        "arithmetic": "fractions.Fraction; no floating point",
        "scope": "finite six-cycle dictionary and two-spin failure identities only",
        "cycle": [cycle_case(F(1, 7)), cycle_case(F(2, 5))],
        "edge_failure": edge_failure(),
        "not_tested": [
            "the actual critical inverse temperature",
            "the infinite critical free state",
            "the all-real spatial covariance estimate",
            "the m >= 80 probability estimate",
            "any original non-Gaussian amplitude or scaling limit",
        ],
    }
    path = Path(__file__).with_suffix(".json")
    path.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
