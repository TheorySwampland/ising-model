#!/usr/bin/env python3
"""Exact finite-law checks for work/even-response.md; no scaling test.

Run from the unit directory with uv run python check/even_response.py.
All enumerations use rational high-temperature factors and the ORIGINAL
boundary marginal. Unproved candidates are observations, not assertions.
"""

from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path
import random


def law(n, edges):
    rows = []
    z = F(0)
    for spin in product((-1, 1), repeat=n):
        w = F(1)
        for a, b, t in edges:
            w *= 1 + t * spin[a] * spin[b]
        if w:
            rows.append((spin, w))
            z += w
    return [(spin, w / z) for spin, w in rows]


def linear(spin, weights):
    return sum((w * spin[i] for i, w in weights.items()), F(0))


def average(rows, observable):
    return sum((p * observable(spin) for spin, p in rows), F(0))


def inspect(n, edges, interior, boundary, w1, w2):
    assert set(w1) <= set(interior) and set(w2) <= set(interior)
    outside = set(range(n)) - set(interior) - set(boundary)
    assert not any(
        (a in interior and b in outside) or (b in interior and a in outside)
        for a, b, _ in edges
    )
    rows = law(n, edges)
    groups = {}
    v1 = v2 = c = fourth = F(0)
    for spin, p in rows:
        x, y = linear(spin, w1), linear(spin, w2)
        key = tuple(spin[b] for b in boundary)
        z, a, b, ab = groups.get(key, (F(0),) * 4)
        groups[key] = z + p, a + p*x, b + p*y, ab + p*x*y
        v1 += p*x*x
        v2 += p*y*y
        c += p*x*y
        fourth += p*x*x*y*y
    relabel = {x: i for i, x in enumerate(interior)}
    inner_edges = [(relabel[a], relabel[b], t) for a, b, t in edges
                   if a in relabel and b in relabel]
    iw1 = {relabel[a]: w for a, w in w1.items()}
    iw2 = {relabel[a]: w for a, w in w2.items()}
    inner_rows = law(len(interior), inner_edges)
    c0 = average(inner_rows, lambda spin: linear(spin, iw1)*linear(spin, iw2))
    cond = {}
    r1 = r2 = r12 = q = mean_d = ey2 = ed2 = eyd = F(0)
    for key, (p, nx, ny, nxy) in groups.items():
        mx, my, xy = nx/p, ny/p, nxy/p
        y = mx*my
        cov = xy-y
        d = c0-cov
        u = xy-c
        cond[key] = dict(probability=p, m1=mx, m2=my, covariance=cov,
                         d=d, u=u, y=y)
        assert 0 <= cov <= c0, (key, cov, c0)
        assert 0 <= d <= c0
        r1 += p*mx*mx
        r2 += p*my*my
        r12 += p*y
        q += p*u*u
        mean_d += p*d
        ey2 += p*y*y
        ed2 += p*d*d
        eyd += p*y*d
    delta = c-c0
    var_y = ey2-r12*r12
    var_d = ed2-mean_d*mean_d
    cov_yd = eyd-r12*mean_d
    assert 0 <= c0 <= c
    assert delta >= 0
    assert mean_d == r12-delta
    assert 0 <= mean_d <= r12
    assert 0 <= r1 <= v1 and 0 <= r2 <= v2
    assert r12*r12 <= r1*r2
    assert c*c <= v1*v2
    assert q == var_y+var_d-2*cov_yd
    loss_budget = mean_d*(c0-mean_d)
    assert 0 <= var_d <= loss_budget
    # Squared form of sqrt(q) <= sqrt(var_y)+sqrt(loss_budget).
    surplus = q-var_y-loss_budget
    if surplus > 0:
        assert surplus*surplus <= 4*var_y*loss_budget
    assert q <= fourth-c*c <= v1*v2+c*c
    for item in cond.values():
        assert item["u"] == item["y"]-r12-(item["d"]-mean_d)
    return dict(rows=rows, conditional=cond, V1=v1, V2=v2, C=c, c0=c0,
                r1=r1, r2=r2, R=r12, Q=q, delta=mean_d, Delta=delta,
                var_y=var_y, var_d=var_d, covariance_y_d=cov_yd)


def public_values(data):
    return {k: str(v) for k, v in data.items()
            if k not in {"rows", "conditional"}}


def main():
    rng = random.Random(2026100704)
    choices = [F(1, 5), F(1, 2), F(4, 5)]
    general_count = 144
    candidates = {
        "Q <= r1*r2+R^2": {"tested": 0, "violations": []},
        "Q <= Var(m1*m2)": {"tested": 0, "violations": []},
    }

    def observe_candidates(data, label):
        bounds = [data["r1"]*data["r2"]+data["R"]**2, data["var_y"]]
        for (name, record), bound in zip(candidates.items(), bounds):
            record["tested"] += 1
            if data["Q"] > bound:
                record["violations"].append(dict(case=label, Q=str(data["Q"]),
                                                proposed_bound=str(bound)))

    for case in range(general_count):
        n = rng.randrange(4, 8)
        nd = rng.randrange(2, n)
        edges = [(a, b, rng.choice(choices)) for a in range(n)
                 for b in range(a+1, n) if rng.random() < 0.38]
        if case % 3 == 0:
            w1, w2 = {0: F(1)}, {1: F(1)}
        else:
            w1 = {a: F(rng.randrange(3)) for a in range(nd)}
            w2 = {a: F(rng.randrange(3)) for a in range(nd)}
            w1[0] += 1
            w2[1] += 1
        data = inspect(n, edges, list(range(nd)), list(range(nd, n)), w1, w2)
        observe_candidates(data, f"general-{case}")

    reflected_count = 36
    for case in range(reflected_count):
        nd, nb = (2+case % 2), 2
        n = 2*nd+nb
        mirror = {a: a+nd+nb for a in range(nd)}
        boundary = list(range(nd, nd+nb))
        edges = []
        for a in range(nd):
            for b in range(a+1, nd):
                if rng.random() < 0.6:
                    t = rng.choice(choices)
                    edges.extend([(a, b, t), (mirror[a], mirror[b], t)])
            for b in boundary:
                if rng.random() < 0.65:
                    t = rng.choice(choices)
                    edges.extend([(a, b, t), (mirror[a], b, t)])
        if rng.random() < 0.65:
            edges.append((boundary[0], boundary[1], rng.choice(choices)))
        w1 = {a: F(rng.randrange(3)) for a in range(nd)}
        w2 = {a: F(rng.randrange(3)) for a in range(nd)}
        w1[0] += 1
        w2[1] += 1
        data = inspect(n, edges, list(range(nd)), boundary, w1, w2)
        tw1 = {mirror[a]: w for a, w in w1.items()}
        tw2 = {mirror[a]: w for a, w in w2.items()}
        rows = data["rows"]
        assert data["r1"] == average(rows, lambda spin: linear(spin, w1)*linear(spin, tw1))
        assert data["r2"] == average(rows, lambda spin: linear(spin, w2)*linear(spin, tw2))
        assert data["R"] == average(rows, lambda spin: linear(spin, w1)*linear(spin, tw2))
        assert data["R"] == average(rows, lambda spin: linear(spin, w2)*linear(spin, tw1))
        reflected_fourth = average(rows, lambda spin: linear(spin, w1)*linear(spin, w2)
                                  *linear(spin, tw1)*linear(spin, tw2))
        assert data["Q"] == reflected_fourth-data["C"]**2
        assert data["Q"] <= data["r1"]*data["r2"]+data["R"]**2
        observe_candidates(data, f"reflected-{case}")

    # Vertices 0,1,2 are a,b,c and 3,4 are u,v.
    chain = inspect(5, [(3, 0, F(1, 2)), (0, 1, F(1, 2)),
                        (1, 2, F(1, 2)), (2, 4, F(1, 2))],
                    [0, 1, 2], [3, 4], {0: F(1)}, {1: F(1)})
    pin = chain["conditional"][(1, -1)]
    assert pin["probability"] == F(15, 64)
    assert pin["m1"] == F(2, 5) and pin["m2"] == 0
    assert chain["c0"] == F(1, 2)
    assert pin["covariance"] == F(2, 5) and pin["d"] == F(1, 10)
    assert pin["d"] > abs(pin["m1"]*pin["m2"])
    observe_candidates(chain, "mixed-sign-chain")

    disjoint = inspect(4, [(0, 2, F(1, 2)), (1, 3, F(1, 3))],
                       [0, 1], [2, 3], {0: F(1)}, {1: F(1)})
    assert disjoint["C"] == disjoint["R"] == 0
    assert disjoint["Q"] == disjoint["r1"]*disjoint["r2"] == F(1, 36)
    observe_candidates(disjoint, "disjoint-two-edges")

    gaussian_threshold = []
    for count in range(1, 5):
        t = F(1, 2)
        edges = [(a, a+count, t) for a in range(count)]
        weights = {a: F(1) for a in range(count)}
        data = inspect(2*count, edges, list(range(count)),
                       list(range(count, 2*count)), weights, weights)
        assert data["r1"] == data["r2"] == data["R"] == count*t*t
        assert data["Q"] == 2*count*(count-1)*t**4
        ratio = data["Q"]/(2*data["r1"]**2)
        assert ratio == 1-F(1, count)
        gaussian_threshold.append(dict(N=count, Q=str(data["Q"]),
                                       Q_over_2r_squared=str(ratio)))
        observe_candidates(data, f"independent-pairs-{count}")

    result = dict(
        status="all proved finite assertions passed exactly",
        method="Fraction enumeration of original zero-field high-temperature spin law",
        seed=2026100704,
        general_models=general_count,
        reflected_models=reflected_count,
        theorem_checks=[
            "arbitrary-boundary DSS/FKG covariance interval",
            "GKS increment, exact total-covariance and centered-response identities",
            "variance loss budget and exact squared triangle bound",
            "conditional Jensen plus weighted Lebowitz budget",
            "reflection two-point and four-point projection identities and quadratic bound",
        ],
        mixed_sign_counterexample=dict(c0=str(chain["c0"]),
                                       **{k: str(v) for k, v in pin.items()}),
        disjoint_edges_equality=public_values(disjoint),
        gaussian_threshold_examples=gaussian_threshold,
        unproved_candidates=dict(
            scope="finite observations only; these are not universal assertions or scaling evidence",
            results=candidates,
        ),
        not_tested=["infinite-volume limits", "critical uniform-in-scale estimates",
                    "the analytic exponential-tail integration in Theorem 2"],
    )
    target = Path(__file__).with_name("even_response_result.json")
    target.write_text(json.dumps(result, indent=2, ensure_ascii=False)+"\n")
    print(json.dumps(dict(status=result["status"], general_models=general_count,
                          reflected_models=reflected_count,
                          candidate_violations={k: len(v["violations"])
                                                for k, v in candidates.items()},
                          saved=str(target)), ensure_ascii=False))


if __name__ == "__main__":
    main()
