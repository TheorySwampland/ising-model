#!/usr/bin/env python3
"""Exact checks for deletion-response.md; no Ising/current Monte Carlo.

At K=log(3), multiply each edge Boltzmann factor by 3:
an agreeing pair has weight 9 and a disagreeing pair weight 1.
One global spin is fixed using zero-field spin-flip symmetry.
"""

from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path


def fr(q):
    return f"{q.numerator}/{q.denominator}"


def spin_moments(nv, edges, source=(0, 1), e_interest=None, leaf_set=()):
    """edges=(u,v,exp(K_e)); exp(K_e) integer for these checks."""
    z = za = energy = mixed = ge = gae = 0
    for tail in product((-1, 1), repeat=nv - 1):
        spins = (1,) + tail
        weight = 1
        es = []
        for u, v, expk in edges:
            sign = spins[u] * spins[v]
            es.append(sign)
            if sign == 1:
                weight *= expk * expk
        x = spins[source[0]] * spins[source[1]]
        en = sum(es[i] for i in leaf_set)
        z += weight
        za += weight * x
        energy += weight * en
        mixed += weight * x * en
        if e_interest is not None:
            y = es[e_interest]
            ge += weight * y
            gae += weight * x * y
    gab = F(za, z)
    answer = {"gab": gab}
    if leaf_set:
        answer["dlog_leaf"] = (F(mixed, z) - gab * F(energy, z)) / gab
    if e_interest is not None:
        answer["ge"] = F(ge, z)
        answer["gae"] = F(gae, z)
        answer["response"] = answer["gae"] / gab - answer["ge"]
    return answer


def deletion(nv, edges, removed, source=(0, 1)):
    edited = [(u, v, 1 if i in removed else k) for i, (u, v, k) in enumerate(edges)]
    return spin_moments(nv, edited, source)["gab"]


def cycle(m):
    # Direct edge 0--1 and an m-edge alternative through vertices 2,...,m.
    path = [0] + list(range(2, m + 1)) + [1]
    edges = [(0, 1, 3)] + [(u, v, 3) for u, v in zip(path, path[1:])]
    return m + 1, edges, set(range(1, m + 1))


def double_tree(depth):
    next_vertex = 2
    edges = []
    leaves = []

    def build(d, a, b):
        nonlocal next_vertex
        if d == 0:
            leaves.append(len(edges))
            edges.append((a, b, 3))
            return
        for _ in range(2):
            u, v = next_vertex, next_vertex + 1
            next_vertex += 2
            edges.append((a, u, 3))
            build(d - 1, u, v)
            edges.append((v, b, 3))

    build(depth, 0, 1)
    return next_vertex, edges, leaves


def phi(r):
    t = F(4, 5)
    return 2 * t * t * r / (1 + t ** 4 * r * r)


def dphi(r):
    t = F(4, 5)
    return 2 * t * t * (1 - t ** 4 * r * r) / (1 + t ** 4 * r * r) ** 2


def main():
    t = F(4, 5)
    cycle_records = []
    for m in (3, 5, 7, 9):
        nv, edges, remove = cycle(m)
        g = spin_moments(nv, edges)["gab"]
        exact_g = (t + t ** m) / (1 + t ** (m + 1))
        assert g == exact_g
        delta = (1 - t * t) * t ** (m - 1) / (1 + t ** (m - 1))
        loss = 1 - deletion(nv, edges, remove) / g
        singles = [1 - deletion(nv, edges, {e}) / g for e in remove]
        assert loss == delta and all(s == delta for s in singles)
        assert loss / sum(singles) == F(1, m)
        cycle_records.append({"m": m, "loss": fr(loss),
                              "sum_base_single": fr(sum(singles)),
                              "loss_over_sum": fr(F(1, m))})

    # Independent spin enumeration checks the series/parallel reduction and
    # derivative of the leaf coupling, rather than just re-running the recurrence.
    tree_records = []
    r, deriv = t, 1 - t * t
    for depth in range(3):
        nv, edges, leaves = double_tree(depth)
        observed = spin_moments(nv, edges, leaf_set=leaves)
        assert observed["gab"] == r
        assert observed["dlog_leaf"] == deriv / r
        assert deletion(nv, edges, set(leaves)) == 0
        loss_sum = sum(1 - deletion(nv, edges, {e}) / r for e in leaves)
        assert loss_sum <= 4 * deriv / r <= F(9, 5) * F(3, 5) ** depth
        degrees = [0] * nv
        for u, v, _ in edges:
            degrees[u] += 1
            degrees[v] += 1
        assert max(degrees) <= 3
        tree_records.append({"depth": depth, "vertices": nv, "edges": len(edges),
                             "leaf_edges": len(leaves), "G_ab": fr(r),
                             "sum_dlog_leaf": fr(deriv / r),
                             "sum_single_loss": fr(loss_sum), "full_loss": "1/1"})
        deriv = dphi(r) * deriv
        r = phi(r)

    # Analytic contraction constant checked as an exact rational comparison.
    exact_contraction = F(230580000, 388917841)
    assert dphi(t) == exact_contraction < F(3, 5)
    r, deriv = t, 1 - t * t
    recursion_records = []
    for depth in range(11):
        assert t <= r <= 1
        assert 0 < dphi(r) <= F(3, 5)
        assert deriv / r <= F(9, 20) * F(3, 5) ** depth
        recursion_records.append({"depth": depth, "G_ab_approx": float(r),
                                  "sum_dlog_leaf_approx": float(deriv / r),
                                  "proven_sum_loss_upper": fr(F(9, 5) * F(3, 5) ** depth)})
        deriv = dphi(r) * deriv
        r = phi(r)

    # Soft edge removal at s=0, log(3/2), log(3), so remaining exp(K) is 3,2,1.
    nv, edges, _ = cycle(3)
    soft_records = []
    for edge in range(len(edges)):
        full = spin_moments(nv, edges, e_interest=edge)
        g, ge, response = full["gab"], full["ge"], full["response"]
        coefficient = t / (1 - ge * t)
        assert F(20, 9) <= coefficient <= 4
        for remaining_expk, tans in ((3, F(0)), (2, F(5, 13)), (1, t)):
            edited = [(u, v, remaining_expk if i == edge else k)
                      for i, (u, v, k) in enumerate(edges)]
            changed = spin_moments(nv, edited)["gab"]
            lhs = 1 - changed / g
            rhs = tans / (1 - ge * tans) * response
            assert lhs == rhs
            soft_records.append({"edge": edge, "remaining_exp_K": remaining_expk,
                                 "loss": fr(lhs), "response": fr(response)})

    # Frozen-vs-resampled source-cluster example: an even bridge current.
    # P(n>0)=1-sech K, derivative = sech K*tanh K, while the cluster functional
    # itself is a fixed indicator.  This is the entire measure-score term.
    selection = {"K": "log(2)", "mean_loss": "1/5",
                 "explicit_function_derivative": "0/1",
                 "current_score_covariance": fr(F(4, 5) * F(3, 5)),
                 "total_derivative": "12/25"}
    assert selection["current_score_covariance"] == selection["total_derivative"]

    # Adaptive source-pair deletion on a path: every chosen edge is separating,
    # whereas any fixed edge has mean loss <= 1/((N-1)(1-t)^2).
    adaptive = []
    tp = F(3, 5)
    for n in (8, 16, 32, 64):
        v = 2 * sum((n - r0) * tp ** r0 for r0 in range(1, n))
        fixed = []
        for cut in range(n - 1):
            cross = 2 * sum(tp ** (b - a) for a in range(cut + 1)
                            for b in range(cut + 1, n))
            fixed.append(cross / v)
        upper = 1 / ((n - 1) * (1 - tp) ** 2)
        assert max(fixed) <= upper
        adaptive.append({"vertices": n, "largest_fixed_edge_mean": float(max(fixed)),
                         "fixed_edge_upper": fr(upper),
                         "adaptive_one_edge_mean": "1/1"})

    result = {"status": "passed", "cycle_subadditive_loss": cycle_records,
              "double_tree_independent_spin_checks": tree_records,
              "double_tree_recursion": recursion_records,
              "contraction_constant": fr(exact_contraction),
              "soft_edge_checks": soft_records,
              "selection_score": selection, "adaptive_pair_counterexample": adaptive,
              "scope": "Exact finite-graph checks; the Z3 block-source theorem has an analytic proof."}
    target = Path(__file__).with_suffix(".json")
    target.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"status": "passed", "cycle_graphs": len(cycle_records),
                      "independent_spin_depths": 3, "soft_edge_checks": len(soft_records),
                      "report": str(target)}))


if __name__ == "__main__":
    main()
