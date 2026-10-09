"""Exact calibration of the new boundary prediction identities, batch 06.

No old checker is imported.  Every probability, coefficient, and matrix
operation below uses fractions.Fraction.  Finite tests are not critical
asymptotic evidence.
"""

from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path
import hashlib
import json


ASSERTIONS = 0


def check(condition, label):
    global ASSERTIONS
    ASSERTIONS += 1
    if not condition:
        raise AssertionError(label)


def tr(a):
    return [list(v) for v in zip(*a)]


def mul(a, b):
    bt = tr(b)
    return [[sum((x * y for x, y in zip(row, col)), F(0)) for col in bt] for row in a]


def add(a, b, sign=1):
    return [[x + sign * y for x, y in zip(ar, br)] for ar, br in zip(a, b)]


def eye(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def inverse(a):
    n = len(a)
    w = [list(row) + ident for row, ident in zip(a, eye(n))]
    for j in range(n):
        pivot = next((i for i in range(j, n) if w[i][j]), None)
        if pivot is None:
            raise ValueError("singular matrix")
        w[j], w[pivot] = w[pivot], w[j]
        p = w[j][j]
        w[j] = [v / p for v in w[j]]
        for i in range(n):
            if i != j:
                c = w[i][j]
                w[i] = [x - c * y for x, y in zip(w[i], w[j])]
    return [row[n:] for row in w]


def psd(a, label, strict=False):
    check(a == tr(a), label + ": symmetric")
    w = [list(row) for row in a]
    for j in range(len(w)):
        pivot = w[j][j]
        check(pivot > 0 if strict else pivot >= 0, label + ": pivot")
        if not pivot:
            check(all(w[j][i] == 0 for i in range(j + 1, len(w))), label + ": null row")
            continue
        for i in range(j + 1, len(w)):
            for k in range(i, len(w)):
                w[i][k] -= w[i][j] * w[j][k] / pivot
                w[k][i] = w[i][k]


def submatrix(a, rows, cols):
    return [[a[i][j] for j in cols] for i in rows]


def outer(a, b):
    return [[x * y for y in b] for x in a]


def monomial(s, indices):
    out = 1
    for i in indices:
        out *= s[i]
    return out


def law(n, edges):
    rows = []
    for s in product((-1, 1), repeat=n):
        weight = F(1)
        for u, v, t in edges:
            weight *= 1 + t * s[u] * s[v]
        rows.append((s, weight))
    z = sum(w for _, w in rows)
    return [(s, w / z) for s, w in rows]


def finite_case(name, n, edges, inside, observed):
    rows = law(n, edges)

    def moment(indices):
        return sum((p * monomial(s, indices) for s, p in rows), F(0))

    g = [[moment((i, j)) for j in range(n)] for i in range(n)]
    c = submatrix(g, observed, observed)
    ci = inverse(c)
    gx = submatrix(g, inside, observed)
    t = add(submatrix(g, inside, inside), mul(mul(gx, ci), tr(gx)), -1)
    triples = list(combinations(observed, 3))
    cross_y = [[moment((i,) + b) for b in triples] for i in observed]
    cross_x = [[moment((i,) + b) for b in triples] for i in inside]
    ww = [[moment(a + b) for b in triples] for a in triples]
    v = add(ww, mul(mul(tr(cross_y), ci), cross_y), -1)
    a = add(cross_x, mul(mul(gx, ci), cross_y), -1)
    vi = inverse(v)
    bonus = mul(mul(a, vi), tr(a))

    def u4(x, u, vtx, w):
        return moment((x, u, vtx, w)) - g[x][u] * g[vtx][w] - g[x][vtx] * g[u][w] - g[x][w] * g[u][vtx]

    ux = [[u4(i, *b) for b in triples] for i in inside]
    uy = [[u4(i, *b) for b in triples] for i in observed]
    check(a == add(ux, mul(mul(gx, ci), uy), -1), name + ": projected connected four point")
    psd(c, name + ": boundary covariance", strict=True)
    psd(v, name + ": cubic Gram", strict=True)

    records = {}
    for s, p in rows:
        key = tuple(s[i] for i in observed)
        if key not in records:
            records[key] = [F(0), [F(0) for _ in inside], [[F(0) for _ in inside] for _ in inside]]
        rec = records[key]
        rec[0] += p
        for i, x in enumerate(inside):
            rec[1][i] += p * s[x]
            for j, y in enumerate(inside):
                rec[2][i][j] += p * s[x] * s[y]
    q = [[F(0) for _ in inside] for _ in inside]
    for prob, mean, second in records.values():
        for i in range(len(inside)):
            for j in range(len(inside)):
                q[i][j] += second[i][j] - mean[i] * mean[j] / prob
    refined = add(t, bonus, -1)
    psd(q, name + ": true conditional covariance", strict=True)
    psd(add(refined, q, -1), name + ": remaining nonlinear projection")
    psd(refined, name + ": refined covariance", strict=True)
    if len(observed) <= 4:
        check(refined == q, name + ": odd space exhausted by linear and cubic")

    # This separately checks the finite noncommuting resolvent identity;
    # it does not rerun the original PM coin or cluster calculations.
    diagonal = [[F(0) for _ in inside] for _ in inside]
    for i in range(len(inside)):
        diagonal[i][i] = F(i + 1, i + 3)
    old = inverse(add(inverse(t), diagonal))
    new = inverse(add(inverse(refined), diagonal))
    gain = add(old, new, -1)
    left = inverse(add(eye(len(inside)), mul(t, diagonal)))
    shifted = add(v, mul(mul(tr(a), diagonal), mul(left, a)), -1)
    expected = mul(mul(mul(left, a), inverse(shifted)), tr(mul(left, a)))
    check(gain == expected, name + ": noncommuting rank correction")
    psd(gain, name + ": resolvent improvement")
    psd(shifted, name + ": residual cubic covariance", strict=True)
    check(any(x for row in bonus for x in row), name + ": nonzero nonlinear gain")

    if len(observed) == 3:
        u, vtx, w = observed
        aa, bb, cc = g[u][vtx], g[u][w], g[vtx][w]
        d = [[aa * bb], [aa * cc], [bb * cc]]
        native = [[u4(x, u, vtx, w)] for x in inside]
        correction = mul(mul(gx, ci), d)
        correction = [[2 * x for x in row] for row in correction]
        check(a == add(native, correction), name + ": triple contact correction")
        det_c = 1 - aa * aa - bb * bb - cc * cc + 2 * aa * bb * cc
        factor = (1 + aa + bb + cc) * (1 + aa - bb - cc) * (1 - aa + bb - cc) * (1 - aa - bb + cc)
        check(v[0][0] == factor / det_c, name + ": triple denominator")

    return {
        "name": name,
        "vertices": n,
        "interior": inside,
        "observed": observed,
        "cubic_count": len(triples),
        "nonlinear_gain_trace": str(sum(bonus[i][i] for i in range(len(inside)))),
        "resolvent_gain_trace": str(sum(gain[i][i] for i in range(len(inside)))),
        "odd_space_exhausted": refined == q,
    }


def tanh_multiple(t, m):
    if m == 0:
        return F(0)
    if m < 0:
        return -tanh_multiple(t, -m)
    plus, minus = (1 + t) ** m, (1 - t) ** m
    return (plus - minus) / (plus + minus)


def local_walsh(t):
    rows = list(product((-1, 1), repeat=6))
    values = {s: tanh_multiple(t, sum(s)) for s in rows}
    coeff = {}
    for size in range(7):
        for subset in combinations(range(6), size):
            coeff[subset] = sum(values[s] * monomial(s, subset) for s in rows) / 64
    b = (tanh_multiple(t, 6) - 3 * tanh_multiple(t, 2)) / 32
    check(b < 0, "six star: strict cubic coefficient")
    for subset, value in coeff.items():
        if len(subset) == 3:
            check(value == b, "six star: every cubic coefficient")
        if len(subset) % 2 == 0:
            check(value == 0, "six star: odd parity")
    for s in rows:
        reconstruction = sum(value * monomial(s, subset) for subset, value in coeff.items())
        check(reconstruction == values[s], "six star: exact Walsh reconstruction")
    nonlinear = sum(value * value for subset, value in coeff.items() if len(subset) >= 2)
    check(nonlinear >= 20 * b * b, "six star: uniform nonlinear energy")
    qstar = 1 / (1 + ((1 + t) / (1 - t)) ** 6)
    cstar = 1280 * qstar ** 6 * b * b

    # Product laws with nonzero, inhomogeneous fields are the relevant
    # conditionals after freezing the opposite bipartite sublattice.
    means = [F(-1, 2), F(1, 3), F(0), F(1, 2), F(-1, 3), F(1, 4)]
    probs = {}
    for s in rows:
        p = F(1)
        for spin, mean in zip(s, means):
            p *= (1 + spin * mean) / 2
        probs[s] = p
        check(p >= qstar ** 6, "six star: finite energy atom bound")
    ef = sum(probs[s] * values[s] for s in rows)
    linear = [sum(probs[s] * (s[i] - means[i]) * values[s] for s in rows) / (1 - means[i] ** 2) for i in range(6)]
    residual = {s: values[s] - ef - sum(linear[i] * (s[i] - means[i]) for i in range(6)) for s in rows}
    energy = sum(probs[s] * residual[s] ** 2 for s in rows)
    check(energy >= cstar, "six star: biased nonlinear energy")
    check(sum(probs[s] * residual[s] for s in rows) == 0, "six star: centered residual")
    for i in range(6):
        check(sum(probs[s] * residual[s] * s[i] for s in rows) == 0, "six star: residual orthogonal to each spin")
    return {"tanh_beta": str(t), "cubic_coefficient": str(b), "uniform_lower_constant": str(cstar), "biased_residual_variance": str(energy)}


def overlap_case():
    # Two genuine r=2 cell centers at distance two share exactly one
    # observed neighbor.  The conditional active-spin law is a product.
    t = F(1, 3)
    n1 = tuple(range(6))
    n2 = (5, 6, 7, 8, 9, 10)
    means = [F((i % 3) - 1, 3) for i in range(11)]
    local = []
    for neighborhood in (n1, n2):
        rows = list(product((-1, 1), repeat=6))
        probability = {}
        value = {}
        for s in rows:
            prob = F(1)
            for i, spin in enumerate(s):
                prob *= (1 + means[neighborhood[i]] * spin) / 2
            probability[s] = prob
            value[s] = tanh_multiple(t, sum(s))
        mean = sum(probability[s] * value[s] for s in rows)
        slope = [sum(probability[s] * value[s] * (s[i] - means[neighborhood[i]]) for s in rows) / (1 - means[neighborhood[i]] ** 2) for i in range(6)]
        residual = {s: value[s] - mean - sum(slope[i] * (s[i] - means[neighborhood[i]]) for i in range(6)) for s in rows}
        local.append(residual)
    cross = F(0)
    e1 = F(0)
    e2 = F(0)
    joint = F(0)
    signed = (F(2), F(-3))
    for s in product((-1, 1), repeat=11):
        prob = F(1)
        for i, spin in enumerate(s):
            prob *= (1 + means[i] * spin) / 2
        h1 = local[0][tuple(s[i] for i in n1)]
        h2 = local[1][tuple(s[i] for i in n2)]
        cross += prob * h1 * h2
        e1 += prob * h1 * h1
        e2 += prob * h2 * h2
        joint += prob * (signed[0] * h1 + signed[1] * h2) ** 2
    check(cross == 0, "overlapping stars: nonlinear parts orthogonal")
    check(joint == signed[0] ** 2 * e1 + signed[1] ** 2 * e2, "overlapping stars: signed-source addition")
    check(e1 > 0 and e2 > 0, "overlapping stars: both strict")
    return {"shared_neighbor_count": 1, "signed_coefficient": [str(x) for x in signed], "cross_covariance": str(cross), "signed_nonlinear_variance": str(joint)}


def main():
    finite = [
        finite_case("three-leaf-star", 4, [(0, 1, F(1, 3)), (0, 2, F(1, 4)), (0, 3, F(2, 5))], [0], [1, 2, 3]),
        finite_case("two-center-four-boundary", 6, [(0, 1, F(1, 3)), (0, 2, F(1, 4)), (0, 3, F(2, 5)), (0, 4, F(1, 5)), (1, 3, F(1, 3)), (1, 4, F(2, 7)), (1, 5, F(1, 4)), (2, 5, F(1, 6))], [0, 1], [2, 3, 4, 5]),
        finite_case("two-center-five-boundary", 7, [(0, 1, F(1, 3)), (0, 2, F(1, 4)), (0, 3, F(2, 5)), (0, 4, F(1, 5)), (1, 4, F(1, 3)), (1, 5, F(2, 7)), (1, 6, F(1, 4)), (2, 6, F(1, 6)), (3, 5, F(1, 7))], [0, 1], [2, 3, 4, 5, 6]),
    ]
    local = [local_walsh(t) for t in (F(1, 4), F(1, 3), F(1, 2))]
    overlap = overlap_case()
    report = {
        "status": "PASS",
        "assertion_count": ASSERTIONS,
        "arithmetic": "fractions.Fraction only; no floats",
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "finite_case": finite,
        "local_star": local,
        "overlap": overlap,
        "scope": "New finite conditioning, connected-four-point subtraction, matrix direction, resolvent and local Walsh/ANOVA calibration only. No original PM checker rerun and no critical asymptotic inference.",
    }
    destination = Path(__file__).with_name("interface-gain-result.json")
    destination.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({"status": report["status"], "assertion_count": ASSERTIONS, "result": str(destination)}))


if __name__ == "__main__":
    main()
