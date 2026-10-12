"""Exact integer-polynomial diagnostics for the theta uniform off-field slice.

The main mathematical issue is coefficient positivity, not a sampled field
scan. Output is still author-side exploratory until a complete human-readable
certificate and independent review are supplied. Every Python invocation must
use uv run. All writes stay in this new research directory.
"""
from __future__ import annotations

import itertools
import json
import math
from pathlib import Path
import sys

sys.dont_write_bytecode = True
from theta_hitting_probe import paths_in_tree, positive_theta_current

HERE = Path(__file__).resolve().parent
ZERO = (0, 0)


def add(a, b):
    return a[0] + b[0], a[1] + b[1]


def scale(a, v):
    return a[0] * v, a[1] * v


def mul(a, b):
    return a[0] * b[0] + 5 * a[1] * b[1], a[0] * b[1] + a[1] * b[0]


def sign(a):
    x, y = a
    if x == 0 and y == 0:
        return 0
    if x >= 0 and y >= 0:
        return 1
    if x <= 0 and y <= 0:
        return -1
    difference = x * x - 5 * y * y
    assert difference != 0
    if x > 0:
        return 1 if difference > 0 else -1
    return -1 if difference > 0 else 1


def trim(p):
    while len(p) > 1 and p[-1] == ZERO:
        p.pop()
    return p


def padd(p, q, v=1):
    r = list(p) + [ZERO] * max(0, len(q) - len(p))
    for j, a in enumerate(q):
        r[j] = add(r[j], scale(a, v))
    return trim(r)


def pmul(p, q):
    r = [ZERO] * (len(p) + len(q) - 1)
    for j, a in enumerate(p):
        if a == ZERO:
            continue
        for k, b in enumerate(q):
            if b != ZERO:
                r[j + k] = add(r[j + k], mul(a, b))
    return trim(r)


def at_one_plus_y(p):
    r = [ZERO] * len(p)
    for degree, a in enumerate(p):
        for power in range(degree + 1):
            r[power] = add(r[power], scale(a, math.comb(degree, power)))
    return trim(r)


def reciprocal_basis(p):
    """Return F(Y) in p(X)=X^16 F(Y), Y=X+X^-1-2."""
    assert len(p) <= 33
    extended = list(p) + [ZERO] * (33 - len(p))
    assert all(extended[k] == extended[32-k] for k in range(33))
    # Every original component contains off-coordinate root a, so both
    # extreme coefficients vanish; no T_16 term is present in this task.
    assert extended[0] == extended[32] == ZERO
    chebyshev = [[(2, 0)], [(2, 0), (1, 0)]]
    for n in range(2, 16):
        chebyshev.append(padd(pmul(chebyshev[-1], chebyshev[1]), chebyshev[-2], -1))
    result = [extended[16]]
    for n in range(1, 16):
        assert all(b == 0 for a, b in chebyshev[n])
        result = padd(result, [scale(extended[16+n], a) for a, b in chebyshev[n]])
    return trim(result)


def phi_power_pairs(limit):
    # pairs represent 2*phi**k, phi=(1+sqrt(5))/2; negative k are included.
    pairs = {0: (2, 0)}
    for k in range(1, limit + 1):
        a, b = pairs[k - 1]
        assert (a + 5 * b) % 2 == (a + b) % 2 == 0
        pairs[k] = ((a + 5 * b) // 2, (a + b) // 2)
        a, b = pairs[1 - k]
        assert (-a + 5 * b) % 2 == (a - b) % 2 == 0
        pairs[-k] = ((-a + 5 * b) // 2, (a - b) // 2)
    return pairs


def partition_polynomials(n, edges, update):
    phi = phi_power_pairs(len(edges))
    partitions = {}
    minus = {}
    plus = {}
    for D in range(1 << n):
        vertices = [j for j in range(n) if D & (1 << j)]
        degree = len(vertices) - int(update in vertices)
        p, a, b = ([ZERO] * (degree + 1) for _ in range(3))
        for spins in itertools.product((-1, 1), repeat=len(vertices)):
            s = dict(zip(vertices, spins))
            energy = sum(s[j] * s[k] for j, k in edges if j in s and k in s)
            power = sum(value == 1 for j, value in s.items() if j != update)
            pair = scale(phi[energy], 1 << (n - len(vertices)))
            p[power] = add(p[power], pair)
            if update in s:
                half = a if s[update] == -1 else b
                half[power] = add(half[power], pair)
        partitions[D], minus[D], plus[D] = trim(p), trim(a), trim(b)
    # Every returned polynomial is 2**(n+1) times the normalized spin sum.
    return partitions, minus, plus


def summarize(p):
    py = at_one_plus_y(p)
    negative_x = [k for k, a in enumerate(p) if sign(a) < 0]
    negative_y = [k for k, a in enumerate(py) if sign(a) < 0]
    signs = {(a > 0) - (a < 0) for pair in py for a in pair if a}
    return {
        "degree": len(p) - 1,
        "negative_X_coefficients": negative_x,
        "negative_X_minus_1_coefficients": negative_y,
        "nonzero_X_minus_1_coefficients": sum(pair != ZERO for pair in py),
        "both_integer_parts_nonnegative_after_shift": signs <= {1},
        "constant_after_shift": [str(v) for v in py[0]],
        "leading_coefficient": [str(v) for v in p[-1]],
        "first_negative_after_shift": None if not negative_y else {
            "degree": negative_y[0],
            "coefficient": [str(v) for v in py[negative_y[0]]],
        },
    }


def main():
    n, root, update = 9, 0, 8
    full = (1 << n) - 1
    edges = [(j, (j + 1) % 8) for j in range(8)] + [(0, 8), (4, 8)]
    paths = paths_in_tree(n, edges, root)
    _, current, parity = positive_theta_current(n, edges, root)
    current_scale = 1 << 18
    weights = [[int(value * current_scale) for value in row] for row in current]
    assert all(value * current_scale == weights[x][C]
               for x, row in enumerate(current) for C, value in enumerate(row))
    P, a, b = partition_polynomials(n, edges, update)
    AB = pmul(a[full], b[full])
    base = {}
    for C in range(1, full + 1):
        if not C & (1 << root):
            continue
        D = full ^ C
        if C & (1 << update):
            p = pmul(pmul(P[D], P[D]), AB)
        else:
            difference = padd(pmul(a[D], b[full]), pmul(b[D], a[full]), -1)
            p = [scale(pair, -1) for pair in pmul(difference, difference)]
        shift = C.bit_count() - int(bool(C & (1 << update)))
        base[C] = [ZERO] * shift + p
    reports = []
    all_polynomials = []
    polynomial_ids = {}
    coefficient_certificate = []
    certificate_index = []
    for x in range(n):
        marks = [(None, None)] + [((j, k), sum(1 << v for v in path)) for j, k, path in paths]
        for entry, pathmask in marks:
            polynomial = [ZERO]
            for C, p in base.items():
                if weights[x][C] and (pathmask is None or C & pathmask):
                    polynomial = padd(polynomial, p, weights[x][C])
            summary = summarize(polynomial)
            record = {"source_endpoint": x, "root": root, "update": update,
                      "path_endpoints": entry, "source_sqrt5_power": parity[x], **summary}
            reports.append(record)
            reciprocal = reciprocal_basis(polynomial)
            assert all(a >= 0 and b >= 0 for a, b in reciprocal)
            assert reciprocal[0][0] > 0 and reciprocal[0][1] == 0
            content = 0
            for pair in reciprocal:
                for coefficient in pair:
                    content = math.gcd(content, abs(coefficient))
            primitive = tuple((a // content, b // content) for a, b in reciprocal)
            if primitive not in polynomial_ids:
                certificate_id = len(coefficient_certificate)
                polynomial_ids[primitive] = certificate_id
                coefficient_certificate.append({
                    "id": certificate_id,
                    "degree": len(primitive) - 1,
                    "coefficients_ascending_Y": [[str(a), str(b)] for a, b in primitive],
                })
            certificate_index.append({
                "source_endpoint": x,
                "path_endpoints": entry,
                "sqrt5_source_parity": parity[x],
                "positive_integer_content": str(content),
                "coefficient_certificate_id": polynomial_ids[primitive],
            })
            all_polynomials.append({
                "source_endpoint": x, "path_endpoints": entry,
                "coefficients_in_Qsqrt5": [[str(v) for v in pair] for pair in polynomial],
            })
        print(json.dumps({"completed_source": x,
                          "bad_shifted_polynomials_so_far": sum(bool(r["negative_X_minus_1_coefficients"]) for r in reports),
                          "bad_unshifted_polynomials_so_far": sum(bool(r["negative_X_coefficients"]) for r in reports)}), flush=True)
    result = {
        "status": "Author-side exact integer-polynomial diagnostic; not yet a reviewed analytic certificate.",
        "variable": "X=exp(2H), common field H on the eight-cycle; h_8 arbitrary",
        "coefficient_ring": "Z[sqrt(5)], represented by integer pair (a,b)",
        "raw_current_scale": current_scale,
        "partition_scale": 1 << (n + 1),
        "cleared_curvature_scale": "2^58 / sqrt(5)^source_parity",
        "polynomial_count": len(reports),
        "negative_unshifted_polynomial_count": sum(bool(r["negative_X_coefficients"]) for r in reports),
        "negative_shifted_polynomial_count": sum(bool(r["negative_X_minus_1_coefficients"]) for r in reports),
        "negative_integer_part_polynomial_count_after_shift": sum(not r["both_integer_parts_nonnegative_after_shift"] for r in reports),
        "reports": reports,
    }
    (HERE / "theta_uniform_hitting_algebra.json").write_text(json.dumps(result, indent=2) + "\n")
    (HERE / "theta_uniform_hitting_polynomials.json").write_text(json.dumps(all_polynomials, indent=2) + "\n")
    certificate = {
        "status": "Complete author-side integer coefficient data for the restricted uniform-field slice; independent review still required.",
        "graph": {"edges": edges, "vertex_names": ["a", "u1", "u2", "u3", "b", "v3", "v2", "v1", "i"]},
        "coupling": "asinh(1/2)", "root": root, "updated_coordinate": update,
        "off_coordinate_fields": "h_v=H for v in the eight-cycle; H arbitrary real; h_i arbitrary real",
        "variables": {"X": "exp(2H)", "Y": "X+1/X-2=4*sinh(H)^2"},
        "integer_pair_interpretation": "(a,b) means a+b*sqrt(5)",
        "identity": "2^58 L_{x,P}(X) / sqrt(5)^epsilon(x) = content * X^16 * F_certificate(Y)",
        "constant_mark_encoding": "null path_endpoints denotes the constant mark 1",
        "certificate_count": len(coefficient_certificate),
        "channel_mark_count": len(certificate_index),
        "coefficient_certificates": coefficient_certificate,
        "channel_mark_index": certificate_index,
    }
    (HERE / "theta_uniform_hitting_certificate.json").write_text(json.dumps(certificate, indent=2) + "\n")
    print(json.dumps({k: v for k, v in result.items() if k != "reports"}), flush=True)


if __name__ == "__main__":
    main()
