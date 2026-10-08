"""Exact finite calibration of the new complete-parity stopping rule.

Run with uv run.  All parity sums and Bernoulli padding are exact; no integer
current occupation cutoff is used.  The general theorem is analytic.
"""

from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import comb, factorial
import json


def ratio(x):
    return f"{x.numerator}/{x.denominator}"


class Model:
    def __init__(self, n, edges, ts, source):
        self.n, self.edges, self.ts, self.f = n, tuple(edges), tuple(ts), tuple(source)
        self.full_e, self.full_v = (1 << len(edges)) - 1, (1 << n) - 1
        self.boundary = {}
        self.weight = {}
        for mask in range(self.full_e + 1):
            bd, w = 0, F(1)
            for j, ((u, v), t) in enumerate(zip(self.edges, self.ts)):
                if mask >> j & 1:
                    bd ^= (1 << u) | (1 << v)
                    w *= t
            self.boundary[mask], self.weight[mask] = bd, w

    def edge_restriction(self, em, vm):
        return sum(1 << j for j, (u, v) in enumerate(self.edges)
                   if em >> j & 1 and vm >> u & 1 and vm >> v & 1)

    @lru_cache(None)
    def partition(self, em, boundary):
        return sum((self.weight[s] for s in range(self.full_e + 1)
                    if s & ~em == 0 and self.boundary[s] == boundary), F(0))

    def g(self, em, u, v):
        return self.partition(em, (1 << u) ^ (1 << v)) / self.partition(em, 0)

    def component(self, support, root):
        seen = 1 << root
        while True:
            new = seen
            for j, (u, v) in enumerate(self.edges):
                if support >> j & 1 and ((seen >> u & 1) or (seen >> v & 1)):
                    new |= (1 << u) | (1 << v)
            if new == seen:
                return seen
            seen = new

    def complete_query(self, marks, eta1, eta2):
        reached = sum(1 << u for u in set(marks))
        queried = 0
        while True:
            choices = [j for j, (u, v) in enumerate(self.edges)
                       if not (queried >> j & 1)
                       and ((reached >> u & 1) or (reached >> v & 1))]
            if not choices:
                break
            j = choices[0]
            queried |= 1 << j
            if (eta1 | eta2) >> j & 1:
                u, v = self.edges[j]
                reached |= (1 << u) | (1 << v)
        expected = 0
        for x in marks:
            expected |= self.component(eta1 | eta2, x)
        assert reached == expected
        incident = sum(1 << j for j, (u, v) in enumerate(self.edges)
                       if (reached >> u & 1) or (reached >> v & 1))
        assert queried == incident
        assert self.boundary[eta1 & queried] == self.boundary[eta1]
        assert self.boundary[eta2 & queried] == self.boundary[eta2]
        return queried, reached

    @lru_cache(None)
    def padding(self, em, forced):
        free = [j for j in range(len(self.edges)) if em >> j & 1 and not (forced >> j & 1)]
        out = []
        for bits in product((0, 1), repeat=len(free)):
            occupied, prob = forced, F(1)
            for j, bit in zip(free, bits):
                p = self.ts[j] ** 2
                prob *= p if bit else 1 - p
                if bit:
                    occupied |= 1 << j
            out.append((occupied, prob))
        assert sum((p for _, p in out), F(0)) == 1
        return tuple(out)

    @lru_cache(None)
    def vacuum(self, em):
        parities = [s for s in range(self.full_e + 1) if s & ~em == 0 and self.boundary[s] == 0]
        z = self.partition(em, 0)
        out = {}
        for a, b in product(parities, repeat=2):
            base = self.weight[a] * self.weight[b] / z ** 2
            for occupied, prob in self.padding(em, a | b):
                out[occupied] = out.get(occupied, F(0)) + base * prob
        assert sum(out.values(), F(0)) == 1
        return tuple(out.items())

    @lru_cache(None)
    def q(self, em, t, target):
        sites = [x for x in range(self.n) if target >> x & 1]
        rows = [[self.g(em, u, v) for v in sites] + [self.g(em, u, t)] for u in sites]
        for j in range(len(sites)):
            pivot = next(i for i in range(j, len(sites)) if rows[i][j])
            rows[j], rows[pivot] = rows[pivot], rows[j]
            p = rows[j][j]
            rows[j] = [x / p for x in rows[j]]
            for i in range(len(sites)):
                if i != j:
                    p = rows[i][j]
                    rows[i] = [x - p * y for x, y in zip(rows[i], rows[j])]
        return sum((self.g(em, t, x) * rows[j][-1] for j, x in enumerate(sites)), F(0))

    @lru_cache(None)
    def first_hit(self, em, active, target):
        if not active:
            return F(0), (F(0), F(0), F(0))
        t = (active & -active).bit_length() - 1
        q = self.q(em, t, target)
        hit, moments = F(0), [q ** k for k in range(1, 4)]
        root_law = {}
        for occupied, prob in self.vacuum(em):
            c = self.component(occupied, t)
            root_law[c] = root_law.get(c, F(0)) + prob
        p = sum((prob for c, prob in root_law.items() if c & target), F(0))
        assert 0 <= q <= p <= 1
        for c, prob in root_law.items():
            if c & target:
                hit += prob
            else:
                residual = self.edge_restriction(em, self.full_v ^ c)
                h, future = self.first_hit(residual, active & ~c, target)
                hit += prob * h
                for k in range(1, 4):
                    moments[k - 1] += prob * sum(
                        (F(comb(k, j)) * q ** (k - j) * future[j - 1] for j in range(1, k + 1)), F(0))
        for k, m in enumerate(moments, 1):
            assert 0 <= m <= factorial(k) * hit
        return hit, tuple(moments)

    def spin_moments(self):
        z, v, m4 = F(0), F(0), F(0)
        for sig in product((-1, 1), repeat=self.n):
            w = F(1)
            for (u, vtx), t in zip(self.edges, self.ts):
                w *= 1 + t * sig[u] * sig[vtx]
            x = sum((f * s for f, s in zip(self.f, sig)), F(0))
            z += w
            v += w * x ** 2
            m4 += w * x ** 4
        return v / z, m4 / z

    def check(self, name):
        variance, fourth = self.spin_moments()
        delta = (3 * variance ** 2 - fourth) / (2 * variance ** 2)
        z0 = self.partition(self.full_e, 0)
        single = []
        for a, b in product(range(self.n), repeat=2):
            for eta in range(self.full_e + 1):
                if self.boundary[eta] == ((1 << a) ^ (1 << b)):
                    p = self.f[a] * self.f[b] * self.weight[eta] / (variance * z0)
                    single.append((a, b, eta, p))
        assert sum((x[3] for x in single), F(0)) == 1
        atoms = {}
        theta, odd_joined, direct_hit = F(0), F(0), F(0)
        for (a, b, e1, p1), (c, d, e2, p2) in product(single, repeat=2):
            marks, p = (a, b, c, d), p1 * p2
            f, reached = self.complete_query(marks, e1, e2)
            assert self.component(e1 | e2, a) >> b & 1
            assert self.component(e1 | e2, c) >> d & 1
            native = bool(self.component(e1, a) & self.component(e2, c))
            joined = bool(self.component(e1 | e2, a) >> c & 1)
            assert not native or joined
            theta += p * native
            odd_joined += p * joined
            direct_hit += p * sum((prob for occ, prob in self.padding(self.full_e, e1 | e2)
                                  if self.component(occ, a) >> c & 1), F(0))
            key = marks, f, e1 & f, e2 & f
            atom = atoms.setdefault(key, [F(0), {}])
            atom[0] += p
            rem = (e1 & ~f, e2 & ~f)
            atom[1][rem] = atom[1].get(rem, F(0)) + p
        assert direct_hit == delta
        assert F(2, 3) * delta <= theta <= odd_joined <= delta
        kernel_hit, padded_joined = F(0), F(0)
        moments, bounded_moments = [F(0)] * 3, [F(0)] * 3
        padding_atoms, nontrivial_vacuum_cylinders = 0, 0
        for (marks, f, a1, a2), (mass, residuals) in atoms.items():
            a, b, c, d = marks
            rem_e = self.full_e ^ f
            expected = self.f[a] * self.f[b] * self.f[c] * self.f[d]
            expected *= self.weight[a1] * self.weight[a2] * self.partition(rem_e, 0) ** 2
            expected /= variance ** 2 * z0 ** 2
            assert mass == expected
            vac = [s for s in range(self.full_e + 1) if s & ~rem_e == 0 and self.boundary[s] == 0]
            nontrivial_vacuum_cylinders += len(vac) > 1
            assert set(residuals) == set(product(vac, repeat=2))
            for (r1, r2), rmass in residuals.items():
                assert rmass / mass == self.weight[r1] * self.weight[r2] / self.partition(rem_e, 0) ** 2
            for occupied, prob in self.padding(f, a1 | a2):
                padding_atoms += 1
                left, right = self.component(occupied, a), self.component(occupied, c)
                if left & right:
                    h, mm, mean = F(1), (F(1),) * 3, F(1)
                    padded_joined += mass * prob
                else:
                    h, mm = self.first_hit(rem_e, left, right)
                    mean = mm[0]
                kernel_hit += mass * prob * h
                for k in range(1, 4):
                    moments[k - 1] += mass * prob * mm[k - 1]
                    bounded_moments[k - 1] += mass * prob * mean ** k
        assert kernel_hit == delta
        assert theta <= odd_joined <= padded_joined <= delta
        for k, (moment, bounded) in enumerate(zip(moments, bounded_moments), 1):
            assert F(2, 3) * delta <= moment <= F(factorial(k) + 2, 3) * delta
            assert F(2, 3) * delta <= bounded <= delta
        if name == "lollipop_unqueried_cycle":
            assert nontrivial_vacuum_cylinders > 0
        return {"name": name, "vertices": self.n, "edges": self.edges,
                "tanh_couplings": list(map(ratio, self.ts)), "source": list(map(ratio, self.f)),
                "physical_parity_states": len(single) ** 2, "stopping_atoms": len(atoms),
                "padding_atoms": padding_atoms, "nontrivial_vacuum_cylinders": nontrivial_vacuum_cylinders,
                "variance": ratio(variance), "delta": ratio(delta),
                "native_intersection": ratio(theta), "odd_union_joined": ratio(odd_joined),
                "queried_support_joined": ratio(padded_joined), "remaining_bridge": ratio(delta - padded_joined),
                "cost_moments_1_to_3": list(map(ratio, moments)),
                "bounded_mean_moments_1_to_3": list(map(ratio, bounded_moments)), "pass": True}


def sharp_fiber():
    model = Model(6, [(i, i + 1) for i in range(5)], [F(1, 2)] * 5, [F(1)] * 6)
    counts = [1, 2, 2, 2, 1]
    total_odd = 1 | (1 << 4)
    results = []
    for marks in [(0, 1, 4, 5), (0, 4, 1, 5), (0, 5, 4, 1)]:
        a, b, c, d = marks
        e1 = next(s for s in range(32) if model.boundary[s] == ((1 << a) ^ (1 << b)))
        e2 = total_odd ^ e1
        f, reached = model.complete_query(marks, e1, e2)
        queried_positive = f  # every fixed total count is strictly positive
        left, right = model.component(queried_positive, a), model.component(queried_positive, c)
        native = bool(model.component(e1, a) & model.component(e2, c))
        if left & right:
            cost = F(1)
        else:
            h, mm = model.first_hit(model.full_e ^ f, left, right)
            cost = mm[0]
            assert cost == model.ts[2] ** 2 == F(1, 4)
        labelled_count = 0
        for split in product(*(range(k + 1) for k in counts)):
            p = sum((1 << j) for j, value in enumerate(split) if value % 2)
            if p == e1:
                multiplicity = 1
                for k, value in zip(counts, split):
                    multiplicity *= comb(k, value)
                labelled_count += multiplicity
        assert labelled_count == 8
        results.append({"marks": marks, "native_intersection": native,
                        "queried_edges": [j for j in range(5) if f >> j & 1],
                        "labelled_allocation_count": labelled_count, "realized_cost": ratio(cost)})
    assert [x["native_intersection"] for x in results] == [False, True, True]
    assert sum(F(x["realized_cost"]) for x in results) / 3 == F(3, 4)
    return {"total_counts": counts, "three_channels": results,
            "odd_joined_fraction": "2/3", "mean_cost": "3/4", "pass": True}


def main():
    fixtures = [
        ("edgeless_four", 4, [], [], [F(1), F(2), F(1), F(3)]),
        ("nonuniform_triangle", 3, [(0, 1), (1, 2), (2, 0)],
         [F(1, 3), F(1, 2), F(2, 5)], [F(1), F(2), F(3)]),
        ("nonuniform_plaquette", 4, [(0, 1), (1, 2), (2, 3), (3, 0)],
         [F(1, 3), F(2, 5), F(1, 2), F(2, 3)], [F(1), F(2), F(1), F(3)]),
        ("lollipop_unqueried_cycle", 5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 2)],
         [F(1, 3), F(1, 2), F(2, 5), F(1, 2), F(2, 3)], [F(1), F(2), F(1), F(3), F(2)]),
        ("nonuniform_six_vertex_corridor", 6, [(i, i + 1) for i in range(5)],
         [F(1, 3), F(1, 2), F(2, 5), F(1, 2), F(2, 3)], [F(1), F(2), F(1), F(1), F(2), F(3)]),
    ]
    result = {"method": "exact rational parity sums, full even-padding laws, and spin-moment cross-check",
              "current_occupation_cutoff": None,
              "fixtures": [Model(n, e, t, f).check(name) for name, n, e, t, f in fixtures],
              "fixed_total_corridor": sharp_fiber(), "pass": True}
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
