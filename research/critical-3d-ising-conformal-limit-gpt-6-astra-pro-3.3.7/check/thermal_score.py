"""Exact finite-NN calibration for thermal-score, batch012; one intended execution.

Checks the new Percus factorization, positive-field Fisher bound and Riccati
path formula. It does not rerun prior checkers or approximate beta_c.
"""
from fractions import Fraction as F
from itertools import product
from datetime import datetime, timezone
from pathlib import Path
import hashlib
import json
import sys

ASSERTIONS = 0


def check(condition, label):
    global ASSERTIONS
    ASSERTIONS += 1
    if not condition:
        raise AssertionError(label)


def frac(q):
    return f"{q.numerator}/{q.denominator}"


def multiple_tanh(t, k):
    out = F(0)
    step = t if k >= 0 else -t
    for _ in range(abs(k)):
        out = (out + step) / (1 + out * step)
    return out


def mm(a, b):
    return [[sum((a[i][k] * b[k][j] for k in range(len(b))), F(0))
             for j in range(len(b[0]))] for i in range(len(a))]


def mv(a, v):
    return [sum((x * y for x, y in zip(row, v)), F(0)) for row in a]


def transpose(a):
    return [list(row) for row in zip(*a)]


def eye(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def inverse(a):
    n = len(a)
    b = [row[:] + ident for row, ident in zip(a, eye(n))]
    for j in range(n):
        pivot = next(i for i in range(j, n) if b[i][j])
        b[j], b[pivot] = b[pivot], b[j]
        scale = b[j][j]
        b[j] = [x / scale for x in b[j]]
        for i in range(n):
            if i != j:
                scale = b[i][j]
                b[i] = [x - scale * y for x, y in zip(b[i], b[j])]
    return [row[n:] for row in b]


def qform(v, a):
    return sum((x * y for x, y in zip(v, mv(a, v))), F(0))


def trace(a):
    return sum((a[i][i] for i in range(len(a))), F(0))


def minus_identity(s, a):
    n = len(a)
    return [[F(i == j) - s * a[i][j] for j in range(n)] for i in range(n)]


def model(points, fields, t):
    n = len(points)
    edges = [(i, j) for i in range(n) for j in range(i + 1, n)
             if sum(abs(x - y) for x, y in zip(points[i], points[j])) == 1]
    adjacency = [[F((min(i, j), max(i, j)) in edges) for j in range(n)]
                 for i in range(n)]
    states = list(product((-1, 1), repeat=n))
    weights = []
    for sigma in states:
        weight = F(1)
        for i, j in edges:
            weight *= 1 + t * sigma[i] * sigma[j]
        for i, k in enumerate(fields):
            weight *= 1 + multiple_tanh(t, k) * sigma[i]
        weights.append(weight)
    total = sum(weights, F(0))
    probabilities = [w / total for w in weights]
    check(all(p > 0 for p in probabilities), "strict Gibbs support")
    check(sum(probabilities) == 1, "normalization")
    moments = []
    for mask in range(1 << n):
        value = F(0)
        for p, sigma in zip(probabilities, states):
            monomial = 1
            for i in range(n):
                if mask >> i & 1:
                    monomial *= sigma[i]
            value += p * monomial
        moments.append(value)

    def moment(*indices):
        mask = 0
        for i in indices:
            mask ^= 1 << i
        return moments[mask]

    means = [moment(i) for i in range(n)]
    covariance = [[moment(i, j) - means[i] * means[j]
                   for j in range(n)] for i in range(n)]
    scores = [sum(sigma[i] * sigma[j] for i, j in edges)
              + sum(k * sigma[i] for i, k in enumerate(fields))
              for sigma in states]
    score_mean = sum((p * score for p, score in zip(probabilities, scores)), F(0))
    fisher = sum((p * (score - score_mean) ** 2
                  for p, score in zip(probabilities, scores)), F(0))
    mean_derivative = [
        sum((p * sigma[i] * (score - score_mean)
             for p, sigma, score in zip(probabilities, states, scores)), F(0))
        for i in range(n)
    ]
    return dict(n=n, edges=edges, A=adjacency, states=states, p=probabilities,
                moments=moments, moment=moment, m=means, C=covariance,
                I=fisher, dm=mean_derivative, scores=scores)


def replica_moment(state, qindices, tindices):
    # Independent replica expansion; repeated indices are retained before XOR.
    entries = [(i, -1) for i in qindices] + [(i, 1) for i in tindices]
    value = F(0)
    for copies in product((0, 1), repeat=len(entries)):
        masks = [0, 0]
        sign = 1
        for (i, sign_on_copy_one), copy in zip(entries, copies):
            masks[copy] ^= 1 << i
            if copy:
                sign *= sign_on_copy_one
        value += sign * state["moments"][masks[0]] * state["moments"][masks[1]]
    return value / (2 ** len(entries))


def positive_checks(points, fields, t, delta_tanh, replica_checks):
    base = model(points, fields, t)
    free = model(points, [0] * len(points), t)
    endpoint_t = (t + delta_tanh) / (1 + t * delta_tanh)
    end = model(points, fields, endpoint_t)
    free_end = model(points, [0] * len(points), endpoint_t)
    n, a, g = base["n"], base["A"], free["C"]
    for state, zero in ((base, free), (end, free_end)):
        c, m = state["C"], state["m"]
        v = [x + F(k) for x, k in zip(mv(a, m), fields)]
        compound = trace(mm(mm(a, c), mm(a, c))) / 2
        coherent = qform(v, c)
        check(state["I"] <= compound + coherent, "positive-field Fisher")
        check(all(F(0) <= c[i][j] <= zero["C"][i][j]
                  for i in range(n) for j in range(n)), "positive-field covariance")
        check(all(F(0) <= dm <= upper
                  for dm, upper in zip(state["dm"], mv(c, v))), "GHS mean response")
        for i, j, k in product(range(n), repeat=3):
            third = (state["moment"](i, j, k)
                     - state["moment"](i, j) * m[k]
                     - state["moment"](i, k) * m[j]
                     - state["moment"](j, k) * m[i] + 2 * m[i] * m[j] * m[k])
            check(third <= 0, "GHS including repeated indices")
        if replica_checks:
            reconstructed = F(0)
            for j, l in product(range(n), repeat=2):
                qq = replica_moment(state, (j, l), ())
                check(qq == c[j][l] / 2, "replica covariance factor")
                reconstructed += 2 * fields[j] * fields[l] * qq
                for i in range(n):
                    qqt = replica_moment(state, (j, l), (i,))
                    check(qqt <= qq * m[i], "q q versus t decoupling")
                    reconstructed += 4 * a[j][i] * fields[l] * qqt
                    for k in range(n):
                        qqtt = replica_moment(state, (j, l), (i, k))
                        tt = replica_moment(state, (), (i, k))
                        check(tt == c[i][k] / 2 + m[i] * m[k], "replica agreement factor")
                        check(qqtt <= qq * tt, "q q versus t t decoupling")
                        reconstructed += 2 * a[j][i] * a[l][k] * qqtt
            check(reconstructed == state["I"], "exact replica score identity")

    # delta <= s follows from atanh(z) <= z/(1-z^2).
    s = delta_tanh / (1 - delta_tanh ** 2)
    row_b = max(sum(row) for row in mm(g, a))
    check(2 * s * row_b < 1, "safe doubled resolvent domain")
    x = mm(inverse(minus_identity(s, mm(g, a))), g)
    v0 = [z + F(k) for z, k in zip(mv(a, base["m"]), fields)]
    v_majorant = mv(inverse(minus_identity(s, mm(a, g))), v0)
    m_majorant = [z + s * dz for z, dz in zip(base["m"], mv(x, v0))]
    check(all(free_end["C"][i][j] <= x[i][j]
              for i in range(n) for j in range(n)), "Riccati endpoint entries")
    check(all(z <= bound for z, bound in zip(end["m"], m_majorant)),
          "positive mean resolvent endpoint")
    fisher_majorant = trace(mm(mm(a, x), mm(a, x))) / 2 + qform(v_majorant, x)
    check(end["I"] <= fisher_majorant, "Fisher resolvent endpoint")
    thermal_trace = trace(mm(mm(a, g), mm(a, g)))
    w = qform(v0, g)
    xi = thermal_trace / 2 + w
    coarse_q = s ** 2 * xi / ((1 - s * row_b) * (1 - 2 * s * row_b))
    chi2 = sum((p1 * p1 / p0 for p0, p1 in zip(base["p"], end["p"])), F(0)) - 1
    check(coarse_q < 1, "rational exponential envelope domain")
    check(chi2 <= coarse_q / (1 - coarse_q), "positive-boundary chi-square calibration")
    if n == 2:
        check(base["I"] > trace(mm(mm(a, base["C"]), mm(a, base["C"]))) / 2,
              "original NN positive-boundary score needs coherent term")
    return dict(vertices=n, boundary_counts=fields, tanh_beta=frac(t),
                tanh_delta=frac(delta_tanh), doubled_domain=frac(2 * s * row_b),
                baseline_fisher=frac(base["I"]), endpoint_fisher=frac(end["I"]),
                baseline_proxy_xi=frac(xi), chi_square=frac(chi2),
                rational_chi_square_upper=frac(coarse_q / (1 - coarse_q)),
                replica_checks=replica_checks)


def signed_counterexample():
    points = [(0, 0, 0), (1, 0, 0)]
    state = model(points, [3, -3], F(1, 8))
    m, c = state["m"][0], state["moment"](0, 1)
    a, cov = state["A"], state["C"]
    bond_fisher = 1 - c ** 2
    naive = trace(mm(mm(a, cov), mm(a, cov))) / 2 + qform(mv(a, state["m"]), cov)
    check(state["m"][1] == -m, "signed calibration spin-flip/reflection symmetry")
    check(m * m > abs(c), "signed calibration regime")
    check(bond_fisher > naive, "failure of positive-field composite bound for signed fields")
    check(bond_fisher - naive == 2 * (m ** 4 - c ** 2), "exact signed deficit")
    return dict(region="two adjacent active sites in Z^3",
                tanh_beta="1/8", external_counts=[3, -3],
                realization="four plus and one minus outside neighbours at site 0; opposite at site 1",
                bond_score="sigma_0 sigma_1; boundary fields held fixed for this score",
                magnetization=frac(m), pair=frac(c), bond_fisher=frac(bond_fisher),
                invalid_signed_proxy=frac(naive), strict_gap=frac(bond_fisher - naive),
                not_a_counterexample_to_TL=True)


def main():
    started = datetime.now(timezone.utc).isoformat()
    result = dict(execution_index=1, started_utc=started, python=sys.version.split()[0],
                  source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  arithmetic="fractions.Fraction only; no floating point mathematical comparisons",
                  scope="new finite-NN formulas only; no beta_c approximation, simulation, or old checker",
                  cases=[])
    status = "PASS"
    failure = None
    try:
        two = [(0, 0, 0), (1, 0, 0)]
        square = [(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0)]
        cube = list(product((0, 1), repeat=3))
        for points, fields, t, replicas in [
            (two, [5, 5], F(1, 8), True),
            (square, [4, 4, 4, 4], F(1, 8), True),
            (square, [0, 2, 4, 2], F(1, 4), True),
            (cube, [3] * 8, F(1, 8), False),
        ]:
            result["cases"].append(positive_checks(points, fields, t, F(1, 1009), replicas))
        result["signed_counterexample"] = signed_counterexample()
    except Exception as exc:
        status, failure = "FAIL", repr(exc)
    result.update(status=status, exact_assertions=ASSERTIONS, failure=failure,
                  ended_utc=datetime.now(timezone.utc).isoformat(),
                  execution_counts=dict(this_checker=1, old_checkers=0, simulations=0))
    Path(__file__).with_suffix(".json").write_text(
        json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({key: result[key] for key in
                      ("status", "exact_assertions", "started_utc", "ended_utc", "failure")}))
    if failure:
        raise RuntimeError(failure)


if __name__ == "__main__":
    main()
