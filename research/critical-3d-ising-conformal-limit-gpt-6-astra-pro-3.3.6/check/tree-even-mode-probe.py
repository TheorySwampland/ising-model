"""Actual free-tree Ising even-mode probe.

Uses independent edge overlaps for the allocation source and ordinary spin-edge
moments for the fourth cumulant. Generic rational arithmetic calibrates small
trees; Decimal arithmetic probes large finite regular trees. It is not a
full-cubic-lattice critical computation.
"""
from __future__ import annotations

from decimal import Decimal, localcontext
from fractions import Fraction
from math import comb
from pathlib import Path
import importlib.util
import json


def leaf(w, one):
    return {
        "n": 1, "r": w, "r2": w*w,
        "m": w*w, "m2": w**4, "u": w**3,
        "spin": [one, w, w*w, w**3, w**4],
    }


def merge(a, b, t):
    p = (1 + t*t) / 2
    v = t*t / p
    ra, rb = a["r"], b["r"]
    r2a, r2b = a["r2"], b["r2"]
    ma, mb = a["m"], b["m"]
    ua, ub = a["u"], b["u"]
    spin = [
        sum(comb(k, j) * a["spin"][k-j] * b["spin"][j]
            * (t if j % 2 else 1) for j in range(k+1))
        for k in range(5)
    ]
    ans = {
        "n": a["n"] + b["n"],
        "r": ra + t*rb,
        "r2": r2a + 2*t*ra*rb + v*r2b,
        "m": ma + mb + 2*t*ra*rb,
        "m2": a["m2"] + b["m2"] + 2*ma*mb
              + 4*v*r2a*r2b + 4*t*(ua*rb + ra*ub),
        "u": ua + t*ma*rb + mb*ra + t*ub
             + 2*t*r2a*rb + 2*v*ra*r2b,
        "spin": spin,
    }
    return ans


def normalized(s):
    c2 = s["m"]**2
    delta = (3*c2 - s["spin"][4]) / (2*c2)
    even = (s["m2"] - c2) / c2
    vf = delta + 2*even
    return {"n": s["n"], "C": s["m"], "delta": delta,
            "even_variance": even, "source_variance": vf,
            "ratio": vf/delta if delta else None,
            "moment2_error": s["spin"][2] - s["m"]}


def finite_tree(n, edges, weights, t):
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)

    def walk(u, parent):
        state = leaf(weights[u], type(t)(1))
        for v in adj[u]:
            if v != parent:
                state = merge(state, walk(v, u), t)
        return state
    return normalized(walk(0, -1))


def path_kernel(n, edges, weights, t, c):
    adj = [[] for _ in range(n)]
    for ei, (u, v) in enumerate(edges):
        adj[u].append((v, ei))
        adj[v].append((u, ei))
    paths = {}
    distance = {}
    for start in range(n):
        stack = [(start, -1, frozenset(), frozenset([start]))]
        while stack:
            v, parent, ee, vv = stack.pop()
            paths[start, v] = (ee, vv)
            distance[start, v] = len(ee)
            for u, ei in adj[v]:
                if u != parent:
                    stack.append((u, v, ee | {ei}, vv | {u}))
    p = (1 + t*t) / 2
    source = [(i, j, Fraction(weights[i]*weights[j], 1)*t**distance[i, j]/c)
              for i in range(n) for j in range(n) if weights[i]*weights[j]]
    assert sum(row[2] for row in source) == 1
    dd = Fraction(0)
    vv = Fraction(0)
    intersect = Fraction(0)
    for i, j, a in source:
        ep, vp = paths[i, j]
        for k, l, b in source:
            eq, vq = paths[k, l]
            overlap = len(ep & eq)
            gap = min(distance[x, y] for x in vp for y in vq)
            dd += a*b*t**(2*gap)
            vv += a*b*(p**(-overlap) - 1)
            intersect += a*b*(gap == 0)
    return dd, vv, intersect


def small_calibration():
    locked = Path(__file__).with_name("query-bridge-check.py")
    spec = importlib.util.spec_from_file_location("query_bridge_locked_check", locked)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    cases = [
        ("path4", 4, [(0, 1), (1, 2), (2, 3)], [1, 2, 1, 3], Fraction(1, 4)),
        ("star7", 7, [(0, i) for i in range(1, 7)], [0, 1, 2, 1, 1, 2, 1], Fraction(1, 5)),
        ("fork7", 7, [(0, 1), (0, 2), (1, 3), (1, 4), (2, 5), (2, 6)],
         [1]*7, Fraction(4, 5)),
    ]
    out = []
    for name, n, edges, weights, t in cases:
        exact = module.verify(name, n, edges, weights, t)
        dp = finite_tree(n, edges, [Fraction(w) for w in weights], t)
        assert dp["moment2_error"] == 0
        assert dp["C"] == Fraction(exact["C"]["exact"])
        assert dp["delta"] == Fraction(exact["delta"]["exact"])
        assert dp["even_variance"] == Fraction(exact["common_even_variance"]["exact"])
        assert dp["source_variance"] == Fraction(exact["source_variance"]["exact"])
        dd, vv, intersect = path_kernel(n, edges, weights, t, dp["C"])
        assert dd == dp["delta"] and vv == dp["even_variance"]
        out.append({"name": name, "t": str(t), "all_exact_assertions_pass": True,
                    "delta": str(dd), "even_variance": str(vv),
                    "source_variance_ratio": str(dp["ratio"]),
                    "plain_backbone_intersection": str(intersect)})
    return out


def regular_probe():
    out = []
    one, zero = Decimal(1), Decimal(0)
    for branch in (2, 3, 5):
        for numerator, denominator in ((1, 5), (1, 4), (1, 3), (2, 5), (1, 2), (3, 5), (4, 5)):
            t = Decimal(numerator) / Decimal(denominator)
            for profile in ("uniform", "leaf"):
                current = leaf(one, one)
                for depth in range(1, 25):
                    nxt = leaf(one if profile == "uniform" else zero, one)
                    for _ in range(branch):
                        nxt = merge(nxt, current, t)
                    current = nxt
                    if depth not in (1, 2, 4, 8, 12, 18, 24):
                        continue
                    row = normalized(current)
                    assert abs(row["moment2_error"]) <= abs(row["C"]) * Decimal("1e-70")
                    assert row["delta"] > 0 and row["even_variance"] >= 0
                    out.append({"branch": branch, "depth": depth, "profile": profile,
                                "t": f"{numerator}/{denominator}", "n": row["n"],
                                "delta": str(row["delta"]), "even_variance": str(row["even_variance"]),
                                "source_variance": str(row["source_variance"]),
                                "ratio": str(row["ratio"])})
    return out


def main():
    with localcontext() as ctx:
        ctx.prec = 90
        calibration = small_calibration()
        regular = regular_probe()
    result = {"scope": "finite free pair-Ising trees; no claim about critical full Z^3",
              "precision": 90, "exact_calibration": calibration,
              "regular_tree": regular}
    path = Path(__file__).with_suffix(".json")
    path.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    largest = sorted(regular, key=lambda x: Decimal(x["ratio"]), reverse=True)[:8]
    print(json.dumps({"output": str(path), "all_exact_checks_pass": True,
                      "probe_count": len(regular), "largest_ratio": largest}))


if __name__ == "__main__":
    main()

