"""Exact finite checks for batch011 thermal localization; not a critical simulation.

Run with uv.  All mathematical comparisons use fractions.  Existing run receipts
are retained in the JSON; this script never imports or reruns an old check.
"""
from __future__ import annotations

from collections import Counter
from datetime import datetime, timezone
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import sys
import traceback


SOURCE = Path(__file__).resolve()
RECEIPT = SOURCE.with_suffix(".json")
COUNTS: Counter[str] = Counter()
HEAD = "10ca00b79a25321da9d5e850f9a72963e11e7dde"
DELTA_TANH = Q(1, 503)


def check(ok: bool, category: str) -> None:
    COUNTS[category] += 1
    if not ok:
        raise AssertionError(category)


def add_tanh(x: Q, y: Q) -> Q:
    return (x + y) / (1 + x * y)


def multiple_tanh(x: Q, n: int) -> Q:
    if n < 0:
        return -multiple_tanh(x, -n)
    out = Q(0)
    for _ in range(n):
        out = add_tanh(out, x)
    return out


def law(n, edges, fields):
    states = list(product((-1, 1), repeat=n))
    weights = []
    for spin in states:
        w = Q(1)
        for x, y, t in edges:
            w *= 1 + t * spin[x] * spin[y]
        for x, u in enumerate(fields):
            w *= 1 + u * spin[x]
        check(w > 0, "strict Gibbs support")
        weights.append(w)
    z = sum(weights)
    return states, [w / z for w in weights]


def average(p, values):
    return sum((p[i] * v for i, v in enumerate(values)), Q(0))


def stats(states, p):
    n = len(states[0])
    means = [average(p, [s[i] for s in states]) for i in range(n)]
    raw = [[average(p, [s[i] * s[j] for s in states]) for j in range(n)] for i in range(n)]
    cov = [[raw[i][j] - means[i] * means[j] for j in range(n)] for i in range(n)]
    return means, raw, cov


def variance(p, values):
    mean = average(p, values)
    return average(p, [(v - mean) ** 2 for v in values])


def quadratic(v, matrix):
    return sum((v[i] * matrix[i][j] * v[j] for i in range(len(v)) for j in range(len(v))), Q(0))


def matmul(a, b):
    return [[sum((a[i][k] * b[k][j] for k in range(len(b))), Q(0)) for j in range(len(b[0]))] for i in range(len(a))]


def chi2(p, q):
    return sum(((x - y) ** 2 / y for x, y in zip(p, q)), Q(0))


def marginal(states, p, indices):
    out = {}
    for s, mass in zip(states, p):
        key = tuple(s[i] for i in indices)
        out[key] = out.get(key, Q(0)) + mass
    return out


def make_case(name, n, graph, h_tanh, drift):
    return dict(name=name, n=n, graph=graph, h_tanh=h_tanh, drift=drift)


def run_case(case):
    n, graph = case["n"], case["graph"]
    drift = list(map(Q, case["drift"]))
    rows = [[Q(0) for _ in range(n)] for _ in range(n)]
    for x, y, base, r in graph:
        rows[x][y] = rows[y][x] = Q(r)
    ell = [sum(rows[x]) + abs(drift[x]) for x in range(n)]
    baseline = None
    laws, energies = [], None
    for step in (0, 1, 2):
        edges = [(x, y, add_tanh(base, multiple_tanh(DELTA_TANH, step * r))) for x, y, base, r in graph]
        fields = [add_tanh(u, multiple_tanh(DELTA_TANH, step * int(b))) for u, b in zip(case["h_tanh"], drift)]
        states, p = law(n, edges, fields)
        _, pf = law(n, edges, [Q(0)] * n)
        means, raw, cov = stats(states, p)
        _, free, _ = stats(states, pf)
        for x in range(n):
            for y in range(n):
                check(Q(0) <= cov[x][y] <= free[x][y], "DSS covariance with mixed fields")
        energies = [sum(Q(r) * s[x] * s[y] for x, y, _, r in graph) + sum(b * s[x] for x, b in enumerate(drift)) for s in states]
        linear = [sum(ell[x] * s[x] for x in range(n)) for s in states]
        position = {s: i for i, s in enumerate(states)}
        for i, s in enumerate(states):
            for x in range(n):
                if s[x] < 0:
                    t = list(s)
                    t[x] = 1
                    j = position[tuple(t)]
                    check(linear[j] + energies[j] >= linear[i] + energies[i], "L plus E is increasing")
                    check(linear[j] - energies[j] >= linear[i] - energies[i], "L minus E is increasing")
        ve, vl = variance(p, energies), variance(p, linear)
        check(ve <= vl, "FKG energy variance envelope")
        check(vl <= quadratic(ell, free), "free covariance variance envelope")
        # Signed linear sources are bounded by their positive envelope, with no
        # assertion of a Loewner comparison to the free covariance matrix.
        signed = [Q((-1) ** x * (x + 1)) for x in range(n)]
        check(quadratic(signed, cov) <= quadratic(list(map(abs, signed)), free), "signed source positive envelope")
        laws.append(p)
        if step == 0:
            baseline = free

    p0, p1, p2 = laws
    exact_chi = chi2(p1, p0)
    check(sum(p0) == sum(p1) == sum(p2) == 1, "normalization")
    # This exact identity checks both the twofold field drift and the twofold
    # interaction drift in the exponential family.
    for i in range(len(states)):
        check(p2[i] == p1[i] ** 2 / p0[i] / (1 + exact_chi), "double tilt likelihood identity")

    gr = matmul(baseline, rows)
    t_budget = sum((gr[i][j] * gr[j][i] for i in range(n) for j in range(n)), Q(0))
    b_bound = max(map(sum, baseline)) * max(map(sum, rows))
    delta_upper = DELTA_TANH / (1 - DELTA_TANH ** 2)
    check(4 * delta_upper * b_bound < 1, "fourfold TG admissibility")
    x_bound = 4 * delta_upper ** 2 * t_budget / (1 - 4 * delta_upper * b_bound)
    # exp(x)-1 <= x/(1-x); x <= 1/3 implies 1+sqrt(2)*epsilon <= 2.
    check(x_bound <= Q(1, 3), "rational A delta at most two")
    v_budget = quadratic(ell, baseline)
    exponent_upper = 2 * delta_upper ** 2 * v_budget
    check(exponent_upper < 1, "rational exponential admissibility")
    chi_bound = exponent_upper / (1 - exponent_upper)
    check(exact_chi <= chi_bound, "uniform conditional chi square bound")
    return {
        "name": case["name"], "n": n,
        "exact_chi2": str(exact_chi), "certified_chi2_upper": str(chi_bound),
        "V_ell": str(v_budget), "T": str(t_budget), "b_upper": str(b_bound),
    }, (states, p0, p1, p2, baseline, ell)


def run_ghost(n, graph, boundary, base_tanh):
    fields = [multiple_tanh(base_tanh, k) for k in boundary]
    edges = [(x, y, base_tanh) for x, y in graph]
    states, p = law(n, edges, fields)
    m, raw, cov = stats(states, p)
    extended_edges = edges + [(x, n, multiple_tanh(base_tanh, k)) for x, k in enumerate(boundary) if k]
    ext_states, ext_p = law(n + 1, extended_edges, [Q(0)] * (n + 1))
    push = {s: Q(0) for s in states}
    for s, mass in zip(ext_states, ext_p):
        push[tuple(s[x] * s[n] for x in range(n))] += mass
    for s, mass in zip(states, p):
        check(push[s] == mass, "ghost pushforward equals plus field law")
    _, g, _ = stats(ext_states, ext_p)
    v = m + [Q(1)]
    c = [[cov[i][j] if i < n and j < n else Q(0) for j in range(n + 1)] for i in range(n + 1)]
    for i in range(n + 1):
        for j in range(n + 1):
            check(g[i][j] == c[i][j] + v[i] * v[j], "ghost covariance rank one decomposition")
    r = [[Q(0) for _ in range(n + 1)] for _ in range(n + 1)]
    a = [[Q(0) for _ in range(n)] for _ in range(n)]
    for x, y in graph:
        r[x][y] = r[y][x] = a[x][y] = a[y][x] = Q(1)
    for x, k in enumerate(boundary):
        r[x][n] = r[n][x] = Q(k)
    gr = matmul(g, r)
    trace = sum((gr[i][j] * gr[j][i] for i in range(n + 1) for j in range(n + 1)), Q(0))
    ca = matmul(cov, a)
    first = sum((ca[i][j] * ca[j][i] for i in range(n) for j in range(n)), Q(0))
    amk = [sum(a[i][j] * m[j] for j in range(n)) + boundary[i] for i in range(n)]
    coherent = quadratic(m, a) + 2 * sum(boundary[i] * m[i] for i in range(n))
    check(trace == first + 2 * quadratic(amk, cov) + coherent ** 2, "ghost trace exact decomposition")
    check(trace >= coherent ** 2, "ghost coherent square cost")
    energy = [sum(s[x] * s[y] for x, y in graph) + sum(k * s[x] for x, k in enumerate(boundary)) for s in states]
    return {"n": n, "T": str(trace), "coherent_square": str(coherent ** 2), "actual_energy_variance": str(variance(p, energy))}


def main():
    path = [(0, 1, Q(1, 3), 1), (1, 2, Q(2, 5), 2)]
    square = [(0, 1, Q(1, 3), 1), (1, 2, Q(1, 3), 1), (2, 3, Q(1, 3), 1), (3, 0, Q(1, 3), 1)]
    cubes = list(product((0, 1), repeat=3))
    cube_graph = [(i, j) for i in range(8) for j in range(i + 1, 8) if sum(abs(a - b) for a, b in zip(cubes[i], cubes[j])) == 1]
    cube = [(i, j, Q(1, 3), 1) for i, j in cube_graph]
    cases = [make_case("weighted path, mixed fields", 3, path, [Q(-1, 2), Q(1, 4), Q(2, 3)], [-1, 2, -2])]
    for index, signs in enumerate(product((-1, 1), repeat=4)):
        cases.append(make_case(f"square mixed field pattern {index}", 4, square, [Q(s, 2) for s in signs], list(signs)))
    boundaries = [[3] * 8, [-3] * 8, [3 if sum(x) % 2 else -3 for x in cubes], [3, 1, -1, -3] * 2]
    for index, boundary in enumerate(boundaries):
        cases.append(make_case(f"actual cubic cell boundary pattern {index}", 8, cube, [multiple_tanh(Q(1, 3), b) for b in boundary], boundary))
    reports, cached = [], []
    for case in cases:
        report, data = run_case(case)
        reports.append(report)
        cached.append(data)

    # Keep the same (possibly biased) external-environment mixing law at both
    # temperatures.  Marginalization is then a genuine data-processing step.
    selected = cached[-4:-1]
    weights = [Q(1, 4), Q(1, 3), Q(5, 12)]
    states = selected[0][0]
    q_mix = [sum(w * c[1][i] for w, c in zip(weights, selected)) for i in range(len(states))]
    p_mix = [sum(w * c[2][i] for w, c in zip(weights, selected)) for i in range(len(states))]
    joint_chi = sum(w * chi2(c[2], c[1]) for w, c in zip(weights, selected))
    mixture_chi = chi2(p_mix, q_mix)
    check(mixture_chi <= joint_chi, "same environment mixture chi square contraction")
    pm = marginal(states, p_mix, (0, 7))
    qm = marginal(states, q_mix, (0, 7))
    marginal_chi = chi2(list(pm.values()), list(qm.values()))
    check(marginal_chi <= mixture_chi, "observation chi square contraction")

    ghost = [run_ghost(n, [], [1] * n, Q(3, 4)) for n in (1, 2, 4, 6)]
    ghost.append(run_ghost(8, cube_graph, [3] * 8, Q(1, 3)))
    # At delta=0, changing the boundary law is already nontrivial.  This is a
    # finite-kernel obstruction, not a counterexample to critical uniqueness.
    one_states, plus = law(1, [], [multiple_tanh(Q(1, 3), 6)])
    _, free = law(1, [], [Q(0)])
    boundary_chi = chi2(plus, free)
    check(boundary_chi > 0, "boundary mixture cannot be deleted at zero delta")
    return {
        "case_count": len(cases), "cases": reports,
        "mixture": {"joint_chi2": str(joint_chi), "mixed_chi2": str(mixture_chi), "observed_chi2": str(marginal_chi)},
        "ghost_checks": ghost,
        "zero_delta_boundary_chi2": str(boundary_chi),
        "limitations": [
            "Finite rational checks do not prove the general FKG or DSS theorems.",
            "No numerical beta_c, magnetization exponent, or 3D critical simulation.",
            "No whole-infinite-volume total-variation assertion.",
            "No old checks were executed; no pyc files were removed.",
        ],
    }


if __name__ == "__main__":
    started = datetime.now(timezone.utc).isoformat()
    record = {
        "source_sha256": sha256(SOURCE.read_bytes()).hexdigest(),
        "snapshot_head": HEAD, "python": sys.version,
        "started_utc": started, "new_program": str(SOURCE),
        "old_checks_executed": 0,
    }
    error = None
    try:
        record["results"] = main()
        record["status"] = "PASS"
    except Exception as exc:
        error = exc
        record["status"] = "FAIL"
        record["error"] = traceback.format_exc()
    record["assertions"] = sum(COUNTS.values())
    record["assertion_categories"] = dict(COUNTS)
    record["ended_utc"] = datetime.now(timezone.utc).isoformat()
    previous = json.loads(RECEIPT.read_text()) if RECEIPT.exists() else {"schema": "thermal-localization-batch011-v1", "runs": []}
    record["execution_index"] = len(previous["runs"]) + 1
    previous["runs"].append(record)
    RECEIPT.write_text(json.dumps(previous, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({k: record[k] for k in ("status", "execution_index", "assertions", "source_sha256", "started_utc", "ended_utc")}, ensure_ascii=False))
    if error is not None:
        raise error
