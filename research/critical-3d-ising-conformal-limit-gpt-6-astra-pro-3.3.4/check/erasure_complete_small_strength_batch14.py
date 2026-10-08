"""Finite algebra calibration for EC11, EC19, EC21, EC25 and EC26.

Run with `uv run python .../erasure_complete_small_strength_batch14.py`.
All Gibbs probabilities, projections, Walsh coefficients, Wick moments, and
generating coefficients use exact Fraction arithmetic.  Only exponential
likelihood / graph inequalities use floats (with an explicit tolerance).
These finite examples do not verify a critical scaling estimate or prove EC.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
import json
import math
from pathlib import Path


def subsets(items):
    items = tuple(items)
    for k in range(len(items) + 1):
        yield from combinations(items, k)


def prod(xs):
    out = F(1)
    for x in xs:
        out *= x
    return out


def solve(a, b):
    n = len(b)
    if not n:
        return []
    rows = [list(a[i]) + [b[i]] for i in range(n)]
    for j in range(n):
        pivot = next(i for i in range(j, n) if rows[i][j])
        rows[j], rows[pivot] = rows[pivot], rows[j]
        z = rows[j][j]
        rows[j] = [x / z for x in rows[j]]
        for i in range(n):
            if i == j:
                continue
            z = rows[i][j]
            rows[i] = [x - z * y for x, y in zip(rows[i], rows[j])]
    return [r[-1] for r in rows]


def mm(a, b):
    return [[sum((a[i][k] * b[k][j] for k in range(len(b))), F(0))
             for j in range(len(b[0]))] for i in range(len(a))]


def mv(a, v):
    return [sum((x * y for x, y in zip(row, v)), F(0)) for row in a]


def dot(a, b):
    return sum((x * y for x, y in zip(a, b)), F(0))


def ff(v):
    return {"exact": str(v), "float": float(v)}


def model(name, n, edges, obs):
    weights = [F(5 + (i % 3), 7) for i in range(n)]
    configs = list(product((-1, 1), repeat=n))
    unnorm = [prod(1 + t * s[i] * s[j] for i, j, t in edges)
              for s in configs]
    z = sum(unnorm, F(0))
    probs = [x / z for x in unnorm]

    @lru_cache(None)
    def moment(labels):
        parity = tuple(sorted(i for i, k in Counter(labels).items() if k % 2))
        return sum((p * prod(s[i] for i in parity)
                    for p, s in zip(probs, configs)), F(0))

    def ex_moment(labels):
        return sum((w * moment(tuple(sorted((i,) + labels)))
                    for i, w in enumerate(weights)), F(0))

    covariance = [[moment(tuple(sorted((i, j)))) for j in obs] for i in obs]
    target_f = [ex_moment((i,)) for i in obs]
    variance = sum((weights[i] * weights[j] * moment(tuple(sorted((i, j))))
                    for i in range(n) for j in range(n)), F(0))
    source_values = [dot(weights, s) for s in configs]
    dmax = max(sum(i in (a, b) for a, b, _ in edges) for i in range(n))
    jmax = max(math.atanh(float(t)) for _, _, t in edges)
    tstar = math.tanh(dmax * jmax)
    cstar = -math.log1p(-tstar) / tstar
    eta = 0.5 / math.cosh(dmax * jmax) ** 2
    q0 = 1 - eta / 2
    pi = [F(i + 1, 1000 * (len(obs) + 1)) for i in range(len(obs))]
    index = {x: i for i, x in enumerate(obs)}
    gain = F(0)
    cubic_positive = 0
    higher_positive = 0
    atom_count = 0
    cubic_identities = 0
    min_density_ratio = math.inf
    mask_data = []
    max_exact_gain = F(0)

    for b in subsets(obs):
        bi = [index[i] for i in b]
        mask_p = prod(pi[index[i]] if i in b else 1 - pi[index[i]] for i in obs)
        gb = [[covariance[i][j] for j in bi] for i in bi]
        fb = [target_f[i] for i in bi]
        coeff = solve(gb, fb)
        qlin = dot(fb, coeff)
        tau = sum((float(covariance[index[i]][index[j]]) for i, j in combinations(b, 2)), 0.)
        good = all(sum(float(covariance[index[i]][index[j]]) for j in b if j != i) <= q0
                   for i in b)
        grouped = {}
        for p, s, x in zip(probs, configs, source_values):
            key = tuple(s[i] for i in b)
            oldp, oldn = grouped.get(key, (F(0), F(0)))
            grouped[key] = (oldp + p, oldn + p * x)
        posterior = sum((num * num / pr for pr, num in grouped.values()), F(0))
        delta = posterior - qlin
        assert delta >= 0
        if len(b) <= 2:
            assert delta == 0
        max_exact_gain = max(max_exact_gain, delta)
        gain += mask_p * delta
        walsh = {}
        for s in subsets(b):
            walsh[s] = ex_moment(s) - sum((c * moment(tuple(sorted((i,) + s)))
                                          for i, c in zip(b, coeff)), F(0))
            if len(s) == 1 or len(s) % 2 == 0:
                assert walsh[s] == 0
            if len(s) == 3:
                i, j, k = s
                u_x = -(ex_moment(s) - ex_moment((i,)) * moment((j, k))
                        - ex_moment((j,)) * moment((i, k))
                        - ex_moment((k,)) * moment((i, j)))
                corr = F(0)
                for ell, c in zip(b, coeff):
                    u4 = -(moment(tuple(sorted((ell,) + s)))
                           - moment(tuple(sorted((ell, i)))) * moment((j, k))
                           - moment(tuple(sorted((ell, j)))) * moment((i, k))
                           - moment(tuple(sorted((ell, k)))) * moment((i, j)))
                    corr += c * u4
                assert walsh[s] == -u_x + corr
                cubic_identities += 1
                cubic_positive += int(walsh[s] != 0)
            if len(s) >= 5:
                higher_positive += int(walsh[s] != 0)
        parsed_gain = F(0)
        walsh_energy = sum((v * v for v in walsh.values()), F(0))
        actual_uniform_energy = F(0)
        for signs, (pr, num) in grouped.items():
            atom_count += 1
            ell = pr * (2 ** len(b))
            residual_n = (num - pr * dot(coeff, signs)) * (2 ** len(b))
            reconstructed = sum((v * prod(signs[b.index(i)] for i in s)
                                 for s, v in walsh.items()), F(0))
            assert residual_n == reconstructed
            parsed_gain += residual_n * residual_n / ell / (2 ** len(b))
            actual_uniform_energy += residual_n * residual_n / (2 ** len(b))
            ratio = float(ell) * math.exp(cstar * tau)
            assert ratio >= 1 - 2e-12
            min_density_ratio = min(min_density_ratio, ratio)
        assert parsed_gain == delta
        assert walsh_energy == actual_uniform_energy
        mask_data.append({"mask": frozenset(b), "p": float(mask_p), "tau": tau, "good": good})

    # EC13 forced-set step, checked against the same full original mask law.
    # The finite polymer pressure is enumerated independently over all simple
    # graphs on each support, including supports containing nearby spins.
    zgood = sum(x["p"] * math.exp(cstar * x["tau"]) for x in mask_data if x["good"])
    pressure = 0.
    graph_count = 0
    tree_bounds = 0
    for s in subsets(obs):
        if len(s) < 2:
            continue
        if not all(sum(float(covariance[index[i]][index[j]]) for j in s if i != j) <= q0 for i in s):
            continue
        pairs = tuple(combinations(s, 2))
        f_edges = [math.expm1(cstar * float(covariance[index[i]][index[j]])) for i, j in pairs]
        c_conn = 0.
        c_trees = 0.
        for edge_mask in range(1 << len(pairs)):
            graph_count += 1
            selected = [j for j in range(len(pairs)) if edge_mask & (1 << j)]
            if len(selected) < len(s) - 1:
                continue
            reached = {s[0]}
            while True:
                before = len(reached)
                for j in selected:
                    a, b = pairs[j]
                    if a in reached or b in reached:
                        reached.update((a, b))
                if len(reached) == before:
                    break
            if len(reached) != len(s):
                continue
            weight = math.prod(f_edges[j] for j in selected)
            c_conn += weight
            if len(selected) == len(s) - 1:
                c_trees += weight
        tau_s = sum(float(covariance[index[i]][index[j]]) for i, j in pairs)
        assert c_conn <= c_trees * math.exp(cstar * tau_s) + 1e-10
        tree_bounds += 1
        pressure += math.prod(float(pi[index[i]]) for i in s) * c_conn
    assert zgood <= math.exp(pressure) + 1e-12
    forced_checks = 0
    for forced in subsets(obs):
        forced_set = frozenset(forced)
        lhs = sum(x["p"] * math.exp(cstar * x["tau"])
                  for x in mask_data if x["good"] and forced_set <= x["mask"])
        rhs = math.exp(cstar * q0 * len(forced)) * math.prod(float(pi[index[i]]) for i in forced) * math.exp(pressure)
        assert lhs <= rhs + 1e-12
        forced_checks += 1

    # Coefficients of the auxiliary two-copy Gaussian integral, compared with
    # direct Wick recursion including every repeated observation index.
    ng = len(obs)
    extended = [row + [target_f[i]] for i, row in enumerate(covariance)]
    extended.append(target_f + [variance])

    @lru_cache(None)
    def wick(labels):
        if len(labels) % 2:
            return F(0)
        if not labels:
            return F(1)
        a, rest = labels[0], labels[1:]
        return sum((extended[a][b] * wick(rest[:j] + rest[j + 1:])
                    for j, b in enumerate(rest)), F(0))

    max_d = 8
    direct_d = [F(0) for _ in range(max_d + 1)]
    direct_n = [F(0) for _ in range(max_d + 1)]
    moment_terms = 0
    wick_domination = 0
    for degree in range(max_d + 1):
        for labels in combinations_with_replacement(range(ng), degree):
            denom = math.prod(math.factorial(x) for x in Counter(labels).values())
            multiplier = prod(pi[i] for i in labels) / denom
            wm = wick(labels)
            wn = wick(labels + (ng,))
            direct_d[degree] += multiplier * wm * wm
            direct_n[degree] += multiplier * wn * wn
            actual_labels = tuple(sorted(obs[i] for i in labels))
            if degree % 2 == 0:
                assert 0 <= moment(actual_labels) <= wm
                wick_domination += 1
            else:
                assert 0 <= ex_moment(actual_labels) <= wn
                wick_domination += 1
            moment_terms += 1
    # B = G P is similar to A.  Tr(B^(2j)) = Tr(A^(2j)).
    bmat = [[covariance[i][j] * pi[j] for j in range(ng)] for i in range(ng)]
    identity = [[F(int(i == j)) for j in range(ng)] for i in range(ng)]
    powers = [identity]
    for _ in range(max_d):
        powers.append(mm(powers[-1], bmat))
    log_d = [F(0) for _ in range(max_d + 1)]
    for degree in range(2, max_d + 1, 2):
        log_d[degree] = sum((powers[degree][i][i] for i in range(ng)), F(0)) / degree
    series_d = [F(1)] + [F(0)] * max_d
    for degree in range(1, max_d + 1):
        series_d[degree] = sum((j * log_d[j] * series_d[degree - j]
                               for j in range(1, degree + 1)), F(0)) / degree
    root = [F(0) for _ in range(max_d + 1)]
    for degree in range(1, max_d + 1, 2):
        root[degree] = dot([pi[i] * target_f[i] for i in range(ng)],
                           mv(powers[degree - 1], target_f))
    series_n = [sum((series_d[j] * root[k - j] for j in range(k + 1)), F(0))
                for k in range(max_d + 1)]
    assert direct_d == series_d
    assert direct_n == series_n
    return {
        "name": name, "spins": n, "observations": len(obs),
        "mask_count": len(mask_data), "posterior_atoms": atom_count,
        "exact_walsh_gain_identities": len(mask_data),
        "exact_cubic_cumulant_identities": cubic_identities,
        "nonzero_cubic_coefficients": cubic_positive,
        "nonzero_fifth_and_higher_coefficients": higher_positive,
        "annealed_complete_gain": ff(gain),
        "largest_mask_gain": ff(max_exact_gain),
        "minimum_pin_density_ratio": min_density_ratio,
        "good_mask_count": sum(x["good"] for x in mask_data),
        "weighted_good_mask_partition": zgood,
        "finite_polymer_exponential_upper": math.exp(pressure),
        "simple_graphs_enumerated": graph_count,
        "connected_tree_inequalities": tree_bounds,
        "forced_factorial_checks": forced_checks,
        "gaussian_generating_coefficient_degrees": list(range(max_d + 1)),
        "exact_wick_terms_including_repeated_indices": moment_terms,
        "ordinary_wick_domination_checks": wick_domination,
        "determinant_coefficients_exactly_match": True,
        "rooted_coefficients_exactly_match": True,
    }


def main():
    cube = list(product((0, 1), repeat=3))
    cube_edges = [(i, j, F(1, 2)) for i in range(8) for j in range(i + 1, 8)
                  if sum(abs(a - b) for a, b in zip(cube[i], cube[j])) == 1]
    cases = [
        model("five-site nearest-neighbor path", 5,
              [(i, i + 1, F(1, 3)) for i in range(4)], (0, 2, 3, 4)),
        model("six-leaf cubic-lattice star", 7,
              [(0, i, F(1, 3)) for i in range(1, 7)], tuple(range(1, 7))),
        model("unit cubic-lattice cube", 8, cube_edges, (0, 1, 2, 4, 6)),
    ]
    assert cases[0]["annealed_complete_gain"]["exact"] == "0"
    assert cases[1]["nonzero_fifth_and_higher_coefficients"] > 0
    assert cases[2]["good_mask_count"] < cases[2]["mask_count"]
    result = {
        "status": "PASS",
        "scope": "Finite algebra and likelihood/graph calibration only; no critical asymptotics or independent proof review.",
        "arithmetic": "Fractions for Gibbs, projection, Walsh and Wick equalities; floats only for exponential inequalities.",
        "cases": cases,
    }
    out = Path(__file__).with_suffix(".json")
    out.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"status": result["status"], "cases": len(cases),
                      "output": str(out),
                      "mask_count": sum(x["mask_count"] for x in cases),
                      "posterior_atoms": sum(x["posterior_atoms"] for x in cases),
                      "ordinary_wick_domination_checks": sum(x["ordinary_wick_domination_checks"] for x in cases),
                      "fifth_and_higher_coefficients": sum(x["nonzero_fifth_and_higher_coefficients"] for x in cases)},
                     ensure_ascii=False))


if __name__ == "__main__":
    main()
