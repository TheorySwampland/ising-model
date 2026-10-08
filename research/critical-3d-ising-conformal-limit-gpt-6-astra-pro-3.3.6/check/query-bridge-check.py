"""Exact development check for the hidden-mark allocation theorem.

Finite free ferromagnetic graphs only. Integer high-temperature weights give
exact rational checks, independently of any FK sampler or current truncation.
Run: uv run --no-project python check/query-bridge-check.py
"""
from __future__ import annotations

from fractions import Fraction as F
from itertools import combinations
from math import log
from pathlib import Path
import json


def kl(a: F, b: F) -> float:
    ans = 0.0
    for x, y in ((a, b), (1 - a, 1 - b)):
        if x:
            assert y > 0
            ans += float(x) * log(float(x / y))
    return ans


def fdata(x: F) -> dict:
    return {"exact": str(x), "value": float(x)}


def verify(name: str, n: int, edges: list[tuple[int, int]],
           weights: list[int], tanh_beta: F) -> dict:
    p, q = tanh_beta.numerator, tanh_beta.denominator
    states = []
    for mask in range(1 << n):
        spin = [1 if mask & (1 << i) else -1 for i in range(n)]
        weight = 1
        for i, j in edges:
            weight *= q + p * spin[i] * spin[j]
        x = sum(w * s for w, s in zip(weights, spin))
        states.append((mask, spin, weight, x))
    z = sum(row[2] for row in states)
    moment = {k: F(sum(row[2] * row[3] ** k for row in states), z)
              for k in (2, 4, 6, 8)}
    c = moment[2]
    delta = (3 * c * c - moment[4]) / (2 * c * c)
    assert 0 <= delta <= 1
    size = 1 << n
    full = size - 1
    mass, anum, bnum, hnum, p4num = ([0] * size for _ in range(5))
    for ma, sa, wa, xa in states:
        for mb, sb, wb, xb in states:
            key = full ^ ma ^ mb
            wt = wa * wb
            mass[key] += wt
            anum[key] += wt * (xa + xb) ** 2
            bnum[key] += wt * (xa - xb) ** 2
            hnum[key] += wt * (xa * xa - xb * xb) ** 2
            p4num[key] += wt * (xa + xb) ** 4
    assert sum(mass) == z * z
    f = [F(a, 1) / (2 * c * m) for a, m in zip(anum, mass)]
    g = [F(b, 1) / (2 * c * m) for b, m in zip(bnum, mass)]
    h = [F(v, 1) / (4 * c * c * m) for v, m in zip(hnum, mass)]
    mu = [F(v, z * z) for v in mass]
    assert sum(a * m for a, m in zip(f, mu)) == 1
    assert sum(b * m for b, m in zip(g, mu)) == 1
    assert all(a * b == hh for a, b, hh in zip(f, g, h))
    assert sum(a * b * m for a, b, m in zip(f, g, mu)) == 1 - delta

    ef2 = sum(a * a * m for a, m in zip(f, mu))
    vf = ef2 - 1
    even_var = sum((((a + b) / 2) - 1) ** 2 * m
                   for a, b, m in zip(f, g, mu))
    odd_var = sum(((a - b) / 2) ** 2 * m
                  for a, b, m in zip(f, g, mu))
    assert delta == odd_var - even_var
    assert vf == delta + 2 * even_var
    assert ef2 <= 3 - delta

    conditional_deficit = F(0)
    for m, a, pp4, prob in zip(mass, f, p4num, mu):
        varp = c * a / 2
        ep4 = F(pp4, 16 * m)
        dplus = 3 * varp * varp - ep4
        assert dplus >= 0
        conditional_deficit += dplus * prob
    assert conditional_deficit == c * c * (3 * vf + delta) / 4

    ep2q4 = (moment[6] - c * moment[4]) / 32
    ep4q4 = (moment[8] - 4 * c * moment[6] + 3 * moment[4] ** 2) / 128
    assert sum(hh * hh * m for hh, m in zip(h, mu)) <= 16 * ep4q4 / c ** 4
    assert sum(a * b * b * m for a, b, m in zip(f, g, mu)) <= 8 * ep2q4 / c ** 3
    assert 16 * ep4q4 / c ** 4 <= F(33, 2)
    assert 8 * ep2q4 / c ** 3 <= F(7, 2)

    d_entropy = sum(float(a * m) * log(float(a))
                    for a, m in zip(f, mu) if a)
    assert d_entropy <= log(float(3 - delta)) + 1e-12
    drift, j_single, entropy_chain = F(0), F(0), 0.0
    j_co_a, j_co_b, hazard, prediction_kl = F(0), F(0), 0.0, 0.0
    for t in range(n):
        prefix_mask = (1 << t) - 1
        records = {}
        for key in range(size):
            prefix = key & prefix_mask
            bit = (key >> t) & 1
            arr = records.setdefault(prefix, [[0, 0, 0, 0], [0, 0, 0, 0]])
            for j, value in enumerate((mass[key], anum[key], bnum[key], hnum[key])):
                arr[bit][j] += value
        for child in records.values():
            totals = [child[0][j] + child[1][j] for j in range(4)]
            mm, aa, bb, hh = totals
            prob = F(child[1][0], mm)
            a0 = F(child[0][1], 1) / (2 * c * child[0][0])
            a1 = F(child[1][1], 1) / (2 * c * child[1][0])
            b0 = F(child[0][2], 1) / (2 * c * child[0][0])
            b1 = F(child[1][2], 1) / (2 * c * child[1][0])
            assert a1 >= a0 and b0 >= b1
            step = prob * (1 - prob) * (a1 - a0) * (b0 - b1)
            drift += F(mm, z * z) * step
            if aa:
                pa = F(child[1][1], aa)
                alpha_a = pa - prob
                source_mass = F(aa, 1) / (2 * c * z * z)
                j_single += source_mass * alpha_a ** 2
                entropy_chain += float(source_mass) * kl(pa, prob)
            if hh and delta < 1:
                assert aa and bb
                pa = F(child[1][1], aa)
                pb = F(child[1][2], bb)
                alpha_a, alpha_b = pa - prob, prob - pb
                assert alpha_a >= 0 and alpha_b >= 0
                gamma = alpha_a * alpha_b / (prob * (1 - prob))
                zz = 1 - gamma
                assert zz > 0
                s = F(child[1][3], hh)
                phat = pa * pb / (prob * zz)
                cap_mass = F(hh, 1) / (4 * c * c * z * z * (1 - delta))
                j_co_a += cap_mass * alpha_a ** 2
                j_co_b += cap_mass * alpha_b ** 2
                hazard += float(cap_mass) * -log(float(zz))
                prediction_kl += float(cap_mass) * kl(s, phat)
    assert drift == delta
    assert abs(d_entropy - entropy_chain) < 1e-10
    assert float(j_single) <= d_entropy / 2 + 1e-12
    if delta < 1:
        loss = -log(float(1 - delta))
        assert abs(hazard + prediction_kl - loss) < 1e-10
        bound = log(231 / 4) + 4 * loss
        assert float(j_co_a) <= bound + 1e-12
        assert float(j_co_b) <= bound + 1e-12

    pair_results = []
    bvec = [F(sum(wt * x * spin[i] for _, spin, wt, x in states), z)
            for i in range(n)]
    for u, v in combinations(range(n), 2):
        t = F(sum(wt * spin[u] * spin[v] for _, spin, wt, _ in states), z)
        x2uv = F(sum(wt * x * x * spin[u] * spin[v]
                      for _, spin, wt, x in states), z)
        cov = x2uv - c * t
        su, sv, r, ell = bvec[u] ** 2 / c, bvec[v] ** 2 / c, t * t, t * cov / c
        assert 0 <= cov <= 2 * bvec[u] * bvec[v]
        buckets = [[0, 0, 0] for _ in range(4)]
        for key in range(size):
            bitkey = ((key >> u) & 1) + 2 * ((key >> v) & 1)
            buckets[bitkey][0] += mass[key]
            buckets[bitkey][1] += anum[key]
            buckets[bitkey][2] += bnum[key]
        observed_product = F(0)
        for key, (mm, aa, bb) in enumerate(buckets):
            qu = 1 if key & 1 else -1
            qv = 1 if key & 2 else -1
            fa = F(aa, 1) / (2 * c * mm)
            gb = F(bb, 1) / (2 * c * mm)
            denominator = 1 + r * qu * qv
            assert F(mm, z * z) == denominator / 4
            assert fa == (1 + (r + ell) * qu * qv + su * qu + sv * qv) / denominator
            assert gb == (1 + (r + ell) * qu * qv - su * qu - sv * qv) / denominator
            observed_product += F(mm, z * z) * fa * gb
        certificate = 1 - observed_product
        formula = (su * su + sv * sv - 2 * r * su * sv - ell * ell) / (1 - r * r)
        assert certificate == formula
        assert 0 <= certificate <= delta
        assert certificate >= (su * su + sv * sv - 6 * r * su * sv) / (1 - r * r)
        pair_results.append({"vertex": [u, v], "certificate": fdata(certificate),
                             "odd_capacity": fdata((su * su + sv * sv - 2 * r * su * sv) / (1 - r * r)),
                             "even_correction": fdata(ell * ell / (1 - r * r))})

    result = {"name": name, "vertex_count": n, "edge": edges, "weight": weights,
              "tanh_beta": str(tanh_beta), "C": fdata(c), "delta": fdata(delta),
              "source_variance": fdata(vf), "common_even_variance": fdata(even_var),
              "source_KL": d_entropy, "query_J_single": fdata(j_single),
              "entropy_chain": entropy_chain, "query_J_co_A": fdata(j_co_a),
              "query_J_co_B": fdata(j_co_b), "hazard": hazard,
              "prediction_KL": prediction_kl, "pair": pair_results,
              "all_exact_assertions_pass": True}
    return result


def main() -> None:
    cube_edges = [(i, i ^ (1 << axis)) for i in range(8) for axis in range(3)
                  if i < (i ^ (1 << axis))]
    cases = [
        ("single", 1, [], [1], F(1, 4)),
        ("independent_6", 6, [], [1] * 6, F(1, 4)),
        ("edge", 2, [(0, 1)], [1, 2], F(1, 5)),
        ("path_3", 3, [(0, 1), (1, 2)], [1, 1, 1], F(1, 4)),
        ("square", 4, [(0, 1), (1, 2), (2, 3), (3, 0)], [1, 2, 1, 3], F(1, 4)),
        ("cube", 8, cube_edges, [1] * 8, F(1, 5)),
    ]
    result = {"scope": "finite free induced cubic graphs; rational tanh(beta); not critical-scale evidence",
              "method": "exact integer spin weights, exact replica allocation marginal, rational assertions",
              "case": [verify(*case) for case in cases]}
    path = Path(__file__).with_suffix(".json")
    path.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"output": str(path), "all_pass": True,
                      "case": [{"name": row["name"], "delta": row["delta"]["value"],
                                "variance_f": row["source_variance"]["value"],
                                "source_KL": row["source_KL"],
                                "J_single": row["query_J_single"]["value"]}
                               for row in result["case"]]}, ensure_ascii=False))


if __name__ == "__main__":
    main()

