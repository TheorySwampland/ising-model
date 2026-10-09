"""New exact geometry checks for shear-transverse-response.md.

This checks only the newly used cube-centered covariance geometry and
finite Laurent-polynomial identities. It neither samples the critical
state nor substitutes for the analytic RP and spectral proof.
"""
from fractions import Fraction
from itertools import permutations, product
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ZERO = (0, 0, 0)

def add(a, b):
    return tuple(x + y for x, y in zip(a, b))

def scale(a, n):
    return tuple(n * x for x in a)

def basis(i):
    return tuple(int(i == j) for j in range(3))

def poly_sum(*items):
    out = {}
    for factor, pol in items:
        for key, value in pol.items():
            out[key] = out.get(key, 0) + factor * value
            if out[key] == 0:
                del out[key]
    return out

def pair(a, b):
    return tuple(sorted((a, b))) if a != b else ()

def q_poly(anchor, i, j):
    return {
        pair(anchor, add(anchor, add(basis(i), basis(j)))): 1,
        pair(add(anchor, basis(i)), add(anchor, basis(j))): -1,
    }

def twice_bar(anchor, i, j):
    k = 3 - i - j
    return poly_sum((1, q_poly(anchor, i, j)),
                    (1, q_poly(add(anchor, basis(k)), i, j)))

def transform(poly, fn):
    out = {}
    for key, value in poly.items():
        image = tuple(sorted(fn(x) for x in key))
        out[image] = out.get(image, 0) + value
        if out[image] == 0:
            del out[image]
    return out

def signed_perm_fn(perm, signs):
    def fn(x):
        out = [0, 0, 0]
        for i in range(3):
            out[perm[i]] = signs[i] * x[i]
        return tuple(out)
    return fn

def cube_anchor_image(x, perm, signs):
    out = [0, 0, 0]
    for i in range(3):
        out[perm[i]] = signs[i] * x[i] - int(signs[i] < 0)
    return tuple(out)

geometry = 0
for anchor in (ZERO, (2, -3, 4)):
    for ij in ((0, 1), (0, 2), (1, 2)):
        for perm in permutations(range(3)):
            for signs in product((-1, 1), repeat=3):
                fn = signed_perm_fn(perm, signs)
                target_anchor = cube_anchor_image(anchor, perm, signs)
                i, j = ij
                target_ij = sorted((perm[i], perm[j]))
                expected = poly_sum(
                    (signs[i] * signs[j], twice_bar(target_anchor, *target_ij))
                )
                assert transform(twice_bar(anchor, i, j), fn) == expected
                geometry += 1

def weight(R, j):
    value = 4 * R * R - (2 * j + 1) ** 2
    return value ** 2 if value > 0 else 0

def source(R, n, component, axis):
    # Integer polynomial weights suffice to test the exact profile
    # symmetries. They are not used for the smooth analytic estimate.
    out = {}
    displacement = scale(basis(axis), n)
    for x in product(range(-R, R), repeat=3):
        w = weight(R, x[0]) * weight(R, x[1]) * weight(R, x[2])
        if w:
            out = poly_sum((1, out),
                           (w, twice_bar(add(x, displacement), *component)))
    return out

theta_diag = lambda x: (-x[2], x[1], -x[0])
swap_13 = lambda x: (x[2], x[1], x[0])
source_checks = 0
support_record = []

for R in (2, 3):
    n = 8 * R
    f3p = source(R, n, (0, 1), 2)
    f3m = source(R, -n, (0, 1), 2)
    f1p = source(R, n, (1, 2), 0)
    f1m = source(R, -n, (1, 2), 0)
    f10 = source(R, 0, (1, 2), 0)

    assert transform(f3p, theta_diag) == poly_sum((-1, f1m))
    assert transform(f1p, theta_diag) == poly_sum((-1, f3m))
    assert transform(f3m, swap_13) == f1m
    assert transform(f1p, swap_13) == f3p
    assert transform(f10, lambda x: (-n - x[0], x[1], x[2])) == f1m
    assert transform(f1m, lambda x: add(x, (n // 2, 0, 0))) == source(
        R, -n // 2, (1, 2), 0)
    assert transform(f10, lambda x: add(x, (n // 2, 0, 0))) == source(
        R, n // 2, (1, 2), 0)
    assert transform(f3p, lambda x: (x[0], x[1], -x[2])) == f3m
    source_checks += 8

    def vertices(pol):
        return {v for key in pol for v in key}

    diag_min = min(v[0] + v[2] for pol in (f1p, f3p)
                   for v in vertices(pol))
    cut_min = min(2 * v[0] + n for pol in (f10, f3p)
                  for v in vertices(pol))
    third_min = min(v[2] for v in vertices(f3p))
    assert diag_min > 0 and cut_min > 0 and third_min > 0
    assert n % 2 == 0
    support_record.append({
        "R": R, "n": n,
        "min_diagonal_halfspace_coordinate": diag_min,
        "min_twice_coordinate_cut_distance": cut_min,
        "min_third_coordinate": third_min,
    })

def add_coefficient(out, exponent, value):
    out[exponent] = out.get(exponent, 0) + value
    if out[exponent] == 0:
        del out[exponent]

tail_checks = 0
for n in range(5, 20):
    # Averaging both normal sources: original covariance lag n+j-i,
    # whose unaveraged positive tail exponent is n+j-i-4.
    actual = {}
    for i, j in product((0, 1), repeat=2):
        add_coefficient(actual, n + j - i - 4, Fraction(1, 4))
    predicted = {n - 5: Fraction(1, 4),
                 n - 4: Fraction(1, 2),
                 n - 3: Fraction(1, 4)}
    assert actual == predicted
    tail_checks += 1

kernel_checks = 0
kernel_minimum_exponent = []
for R in (2, 3, 6):
    for n in (4 * R, 8 * R):
        lhs, rhs = {}, {}
        for i, j in product(range(-R, R), repeat=2):
            add_coefficient(lhs, 2 * n + j - i - 5,
                            weight(R, i) * weight(R, j))
        for j, k in product(range(-R, R), repeat=2):
            add_coefficient(rhs, 2 * n + j + k - 4,
                            weight(R, j) * weight(R, k))
        assert lhs == rhs
        assert min(lhs) >= 0
        kernel_minimum_exponent.append({"R": R, "n": n,
                                        "minimum_exponent": min(lhs)})
        kernel_checks += 1

result = {
    "status": "PASS",
    "scope": "new exact cube-centering/reflection/tail identities only",
    "state_sampling": False,
    "critical_estimate_proved_by_this_check": False,
    "signed_cubic_polynomial_identities": geometry,
    "bump_source_reflection_and_translation_identities": source_checks,
    "strict_support_records": support_record,
    "averaged_tail_factor_identities": tail_checks,
    "canonical_bump_kernel_identities": kernel_checks,
    "kernel_minimum_exponents": kernel_minimum_exponent,
    "tail_factor": "(1+lambda)^2/4; safe tail start 5",
}
target = ROOT / "shear_transverse_response.json"
target.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
print(json.dumps(result, ensure_ascii=False, indent=2))

