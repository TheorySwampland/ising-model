"""Exact algebra for special-conformal stress flux; standard library only.

Run from the repository root:
    uv run --no-project python research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/code/check_conformal_flux.py

The proof is in work/special-conformal-flux.md.  This checks its nontrivial
coefficient, derivative, and spherical-moment calculations independently.
"""

from fractions import Fraction as F
import json
from pathlib import Path


ZERO = (0, 0, 0)


def add(*polys):
    out = {}
    for p in polys:
        for a, c in p.items():
            out[a] = out.get(a, F(0)) + c
    return {a: c for a, c in out.items() if c}


def scale(p, c):
    return {a: v * c for a, v in p.items() if v * c}


def mul(p, q):
    out = {}
    for a, c in p.items():
        for b, d in q.items():
            t = tuple(a[i] + b[i] for i in range(3))
            out[t] = out.get(t, F(0)) + c * d
    return {a: c for a, c in out.items() if c}


def derivative(p, i):
    out = {}
    for a, c in p.items():
        if a[i]:
            b = list(a)
            b[i] -= 1
            out[tuple(b)] = c * a[i]
    return out


ONE = {ZERO: F(1)}
X = [{tuple(int(i == j) for i in range(3)): F(1)} for j in range(3)]
R2 = add(*(mul(x, x) for x in X))


# A radial expression is a dictionary k -> polynomial, representing P(x) r^-k.
def radial_add(*expressions):
    out = {}
    for expr in expressions:
        for k, p in expr.items():
            out[k] = add(out.get(k, {}), p)
    return {k: p for k, p in out.items() if p}


def radial_scale(expr, c):
    return {k: scale(p, c) for k, p in expr.items() if c}


def radial_derivative(expr, i):
    out = {}
    for k, p in expr.items():
        out = radial_add(out, {k: derivative(p, i)})
        out = radial_add(out, {k + 2: scale(mul(p, X[i]), -k)})
    return out


def numerator(expr):
    if not expr:
        return {}
    largest = max(expr)
    out = {}
    for k, p in expr.items():
        assert (largest - k) % 2 == 0
        for _ in range((largest - k) // 2):
            p = mul(p, R2)
        out = add(out, p)
    return out


def laplace(expr):
    return radial_add(*(radial_derivative(radial_derivative(expr, i), i)
                        for i in range(3)))


def P(expr, i, j):
    answer = radial_derivative(radial_derivative(expr, i), j)
    if i == j:
        answer = radial_add(answer, radial_scale(laplace(expr), -1))
    return answer


def double_factorial(n):
    answer = 1
    while n > 0:
        answer *= n
        n -= 2
    return answer


def sphere_mean(p):
    """The exact sphere integral divided by 4 pi."""
    answer = F(0)
    for a, c in p.items():
        if any(k % 2 for k in a):
            continue
        numerator_ = 1
        for k in a:
            numerator_ *= double_factorial(k - 1)
        answer += c * F(numerator_, double_factorial(sum(a) + 1))
    return answer


def eval_poly(p, point):
    answer = F(0)
    for a, c in p.items():
        term = c
        for x, k in zip(point, a):
            term *= x ** k
        answer += term
    return answer


report = {}
for q in range(3):
    tensor = [[{} for _ in range(3)] for _ in range(3)]
    for i in range(3):
        for j in range(3):
            lower = add(scale(X[j], int(i == q)),
                        scale(X[i], int(j == q)),
                        scale(X[q], int(i == j)))
            higher = scale(mul(mul(X[i], X[j]), X[q]), -5)
            tensor[i][j] = {5: lower, 7: higher}
    assert not numerator(radial_add(*(tensor[i][i] for i in range(3))))
    for j in range(3):
        assert not numerator(radial_add(*(radial_derivative(tensor[i][j], i)
                                          for i in range(3))))
    on_sphere = [[add(*tensor[i][j].values()) for j in range(3)]
                 for i in range(3)]
    traction = [add(*(mul(X[i], on_sphere[i][j]) for i in range(3)))
                for j in range(3)]
    normal = add(*(mul(X[j], traction[j]) for j in range(3)))
    translation = [sphere_mean(t) for t in traction]
    dilation = sphere_mean(normal)
    assert translation == [F(0)] * 3 and dilation == 0
    for i in range(3):
        for j in range(i):
            rotation = add(mul(X[i], traction[j]), scale(mul(X[j], traction[i]), -1))
            assert sphere_mean(rotation) == 0
    special = []
    dipole = []
    for b in range(3):
        K = [add(scale(mul(X[b], X[j]), 2), scale(ONE, -int(j == b)))
             for j in range(3)]
        charge = sphere_mean(add(*(mul(K[j], traction[j]) for j in range(3))))
        moment = sphere_mean(mul(X[b], normal))
        assert charge == -F(4, 3) * int(q == b)
        assert moment == -F(2, 3) * int(q == b)
        special.append(str(charge))
        dipole.append(str(moment))
    report[f"q_basis_{q}"] = {
        "trace_and_divergence_zero": True,
        "similarity_charge_zero": True,
        "special_charge_divided_by_4pi": special,
        "normal_dipole_divided_by_4pi": dipole,
    }


# Leading r^-3 term of a smooth global TT tensor obtained from u=sqrt(1+r^2).
# Four derivatives of u have the same leading term as four derivatives of r.
radial_r = {-1: ONE}
A = [F(1), F(-1), F(0)]
global_leading = [[{} for _ in range(3)] for _ in range(3)]
for i in range(3):
    for j in range(3):
        global_leading[i][j] = radial_add(*(
            radial_scale(radial_add(P(P(radial_r, j, k), i, k),
                                    radial_scale(P(P(radial_r, k, k), i, j), -F(1, 2))), A[k])
            for k in range(3)))
assert not numerator(radial_add(*(global_leading[i][i] for i in range(3))))
for j in range(3):
    assert not numerator(radial_add(*(radial_derivative(global_leading[i][j], i)
                                      for i in range(3))))
axis_value = [[eval_poly(add(*global_leading[i][j].values()), (F(0), F(0), F(1)))
               for j in range(3)] for i in range(3)]
assert any(value for row in axis_value for value in row)
report["smooth_global_tt_leading_at_e3"] = [[str(v) for v in row] for row in axis_value]


coordinates = [F(-7, 4), F(-3, 4), F(1, 4), F(9, 4)]
assert sum(coordinates) == 0
distance_sum = sum((coordinates[i] - coordinates[j]) ** 2
                   for i in range(4) for j in range(i))
third_moment = sum(x ** 3 for x in coordinates)
assert distance_sum == 35 and third_moment == F(45, 8)
assert -16 * third_moment == -90
report["four_point_nonconformal_example"] = {
    "pair_distance_square_sum": str(distance_sum),
    "centered_third_moment": str(third_moment),
    "K_derivative_coefficient_after_Delta_and_A_power": "-90",
}

destination = Path(__file__).resolve().parents[1] / "check" / "conformal_flux.json"
destination.parent.mkdir(parents=True, exist_ok=True)
destination.write_text(json.dumps(report, indent=2) + "\n")
print(json.dumps({"status": "passed", "output": str(destination)}, indent=2))
