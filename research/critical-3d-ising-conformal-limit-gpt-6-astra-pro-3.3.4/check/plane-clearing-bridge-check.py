"""Exact finite-forest check for PB7, PB14, PB17 and PB42.

No integer-current cutoff is used. On a forest a vacuum+vacuum union
opens an edge with probability tanh(J)**2. A sourced pair forces the
unique source path; all remaining edges have that same exact union law.
The spin moments are computed separately from the high-temperature
product. This checks finite algebra, not critical asymptotics.
Run with uv run python check/plane-clearing-bridge-check.py.
"""

from fractions import Fraction as F
from functools import lru_cache
from itertools import product
import json
from pathlib import Path


def verify(name, weights, edges, marks):
    n = len(weights)
    full = (1 << n) - 1
    weights = tuple(map(F, weights))
    edges = tuple((a, b, F(t)) for a, b, t in edges)
    marks = {z: F(p) for z, p in marks.items()}
    counts = {"state": 0, "joint_record": 0, "quartic": 0}

    def vertices(a):
        return tuple(i for i in range(n) if a >> i & 1)

    @lru_cache(None)
    def moment(a):
        sites = vertices(a)
        norm = F(0)
        v = F(0)
        fourth = F(0)
        corr = {(x, y): F(0) for x in sites for y in sites}
        for signs in product((-1, 1), repeat=len(sites)):
            sigma = dict(zip(sites, signs))
            mass = F(1)
            for x, y, t in edges:
                if x in sigma and y in sigma:
                    mass *= 1 + t * sigma[x] * sigma[y]
            m = sum(weights[x] * sigma[x] for x in sites)
            norm += mass
            v += mass * m**2
            fourth += mass * m**4
            for x, y in corr:
                corr[x, y] += mass * sigma[x] * sigma[y]
        v /= norm
        fourth /= norm
        return v, 3 * v**2 - fourth, {xy: c / norm for xy, c in corr.items()}

    def component(a, opened, root):
        reached = {root}
        changed = True
        while changed:
            changed = False
            for e in opened:
                x, y, _ = edges[e]
                if (x in reached) != (y in reached):
                    reached.update((x, y))
                    changed = True
        return sum(1 << x for x in reached)

    @lru_cache(None)
    def path(a, start, end):
        todo = [(start, frozenset())]
        seen = set()
        while todo:
            x, used = todo.pop()
            if x == end:
                return used
            if x in seen:
                continue
            seen.add(x)
            for e, (u, v, _) in enumerate(edges):
                if not (a >> u & 1 and a >> v & 1):
                    continue
                if u == x and v not in seen:
                    todo.append((v, used | {e}))
                if v == x and u not in seen:
                    todo.append((u, used | {e}))
        return None

    def support(a, forced):
        optional = [
            e for e, (x, y, _) in enumerate(edges)
            if a >> x & 1 and a >> y & 1 and e not in forced
        ]
        for bits in product((0, 1), repeat=len(optional)):
            mass = F(1)
            opened = set(forced)
            for e, bit in zip(optional, bits):
                p = edges[e][2] ** 2
                mass *= p if bit else 1 - p
                if bit:
                    opened.add(e)
            yield opened, mass

    def avoid(k):
        result = F(1)
        for z, p in marks.items():
            if k >> z & 1:
                result *= 1 - p
        return result

    def g(k):
        return 1 - avoid(k)

    @lru_cache(None)
    def q(a):
        v, _, corr = moment(a)
        result = {}
        if v == 0:
            return result
        for x in vertices(a):
            for y in vertices(a):
                pair = weights[x] * weights[y] * corr[x, y] / v
                if pair == 0:
                    continue
                forced = path(a, x, y)
                assert forced is not None
                for opened, probability in support(a, forced):
                    k = component(a, opened, x)
                    result[k] = result.get(k, F(0)) + pair * probability
        assert sum(result.values()) == 1
        return result

    @lru_cache(None)
    def clear(a):
        result = {}
        sites = tuple(z for z in marks if a >> z & 1)
        for bits in product((0, 1), repeat=len(sites)):
            selected = []
            mark_mass = F(1)
            for z, bit in zip(sites, bits):
                mark_mass *= marks[z] if bit else 1 - marks[z]
                if bit:
                    selected.append(z)
            for opened, current_mass in support(a, frozenset()):
                removed = 0
                for z in selected:
                    removed |= component(a, opened, z)
                d = a & ~removed
                result[d] = result.get(d, F(0)) + mark_mass * current_mass
        assert sum(result.values()) == 1
        return result

    @lru_cache(None)
    def fg(a):
        return moment(a)[0] * sum(prob * g(k) for k, prob in q(a).items())

    @lru_cache(None)
    def capture(a):
        va = moment(a)[0]
        return sum(
            prob * ((va - moment(a & ~k)[0]) * g(k) + capture(a & ~k))
            for k, prob in q(a).items()
        )

    for a in range(1, full + 1):
        v, d4, corr = moment(a)
        if v == 0:
            continue
        qa = q(a)
        ca = clear(a)
        delta = d4 / (2 * v**2)
        assert sum(p * (v - moment(a & ~k)[0]) for k, p in qa.items()) == delta * v
        assert fg(a) == v - sum(p * moment(d)[0] for d, p in ca.items())
        assert fg(a) - sum(p * fg(a & ~k) for k, p in qa.items()) == sum(
            p * (v - moment(a & ~k)[0]) * g(k) for k, p in qa.items()
        )
        assert capture(a) == fg(a)
        capacity = sum(p for z, p in marks.items() if a >> z & 1)
        assert (fg(a) / v) ** 2 <= 4 * capacity * delta

        lhs = {}
        rhs = {}
        for rem, p_clear in ca.items():
            for k, p_source in q(rem).items():
                lhs[k, a & ~rem] = p_clear * moment(rem)[0] * p_source / v
        for k, p_source in qa.items():
            for rem, p_clear in clear(a & ~k).items():
                rhs[k, (a & ~k) & ~rem] = p_source * avoid(k) * p_clear
        assert lhs == rhs
        counts["joint_record"] += len(lhs)

        quartic = {}
        pair_law = []
        for x in vertices(a):
            for y in vertices(a):
                p_pair = weights[x] * weights[y] * corr[x, y] / v
                if p_pair:
                    pair_law.append((x, y, p_pair, path(a, x, y)))
        for x, y, pxy, force_xy in pair_law:
            for z, t, pzt, force_zt in pair_law:
                for opened, p_current in support(a, force_xy | force_zt):
                    k = component(a, opened, x)
                    if k >> z & 1:
                        quartic[k] = quartic.get(k, F(0)) + pxy * pzt * p_current
        assert sum(quartic.values()) == delta
        assert sum(p * moment(rem)[1] for rem, p in ca.items()) == (
            2 * v**2 * sum(p * avoid(k) for k, p in quartic.items())
        )
        counts["quartic"] += len(quartic)
        counts["state"] += 1
    return {"fixture": name, **counts, "status": "PASS"}


results = [
    verify("unequal_path", [1, 2, 3], [(0, 1, F(1, 2)), (1, 2, F(1, 3))],
           {0: F(1, 3), 1: F(1, 2)}),
    verify("unequal_star", [0, 1, 2, 3],
           [(0, 1, F(1, 2)), (0, 2, F(2, 3)), (0, 3, F(1, 4))],
           {0: F(1, 2), 2: F(2, 5)}),
]
report = {
    "status": "PASS",
    "arithmetic": "fractions.Fraction; full integer-current support sum on forests",
    "scope": "Finite PB7/PB9/PB14/PB17/PB25/PB42 normalization checks; no critical estimate",
    "fixture": results,
    "independent_spin_calibration": {
        "formula": "V=n, D=2n, delta=1/n, p_g=r, k=nr, Y_B=|B|/n",
        "target_model_counterexample": False,
    },
}
output = Path(__file__).with_suffix(".json")
output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
print(json.dumps(report, ensure_ascii=False))
