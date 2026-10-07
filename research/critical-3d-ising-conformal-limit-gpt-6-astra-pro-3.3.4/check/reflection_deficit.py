#!/usr/bin/env python3
"""Exact finite checks for work/reflection-deficit.md.

Run with uv run python check/reflection_deficit.py from this research unit.
No numerical critical input, infinite-volume test, or continuum assertion is
made. Spin enumeration uses integer high-temperature weights, and correlations
are recovered by an exact Walsh transform.
"""

from fractions import Fraction as F
from itertools import combinations
import json
from pathlib import Path


def add(*polys):
    out = {}
    for poly in polys:
        for mask, value in poly.items():
            out[mask] = out.get(mask, F(0)) + value
    return {mask: value for mask, value in out.items() if value}


def multiply(*polys):
    out = {0: F(1)}
    for poly in polys:
        new = {}
        for left, a in out.items():
            for right, b in poly.items():
                mask = left ^ right
                new[mask] = new.get(mask, F(0)) + a * b
        out = {mask: value for mask, value in new.items() if value}
    return out


def linear(weights):
    return {1 << site: F(value) for site, value in weights.items() if value}


def reflect(poly, permutation):
    out = {}
    for mask, coefficient in poly.items():
        transformed = 0
        for site in range(len(permutation)):
            if (mask >> site) & 1:
                transformed ^= 1 << permutation[site]
        out[transformed] = out.get(transformed, F(0)) + coefficient
    return out


class FiniteLaw:
    def __init__(self, n, edges):
        self.n = n
        self.weights = []
        for spin in range(1 << n):
            weight = 1
            for a, b, t in edges:
                sign = -1 if ((spin >> a) ^ (spin >> b)) & 1 else 1
                weight *= t.denominator + sign * t.numerator
            self.weights.append(weight)
        transformed = self.weights[:]
        width = 1
        while width < len(transformed):
            for start in range(0, len(transformed), 2 * width):
                for i in range(start, start + width):
                    a, b = transformed[i], transformed[i + width]
                    transformed[i], transformed[i + width] = a + b, a - b
            width *= 2
        self.partition = transformed[0]
        self.moment_numerator = transformed
        assert self.partition == sum(self.weights)
        assert self.partition > 0

    def average(self, poly):
        return sum((coefficient * self.moment_numerator[mask]
                    for mask, coefficient in poly.items()), F(0)) / self.partition

    def moment(self, *polys):
        return self.average(multiply(*polys))

    def defect(self, a, b, c, d):
        for poly in (a, b, c, d):
            assert self.average(poly) == 0
        return (self.moment(a, b) * self.moment(c, d)
                + self.moment(a, c) * self.moment(b, d)
                + self.moment(a, d) * self.moment(b, c)
                - self.moment(a, b, c, d))

    @staticmethod
    def value(poly, spin):
        return sum((coefficient * (-1 if (mask & spin).bit_count() % 2 else 1)
                    for mask, coefficient in poly.items()), F(0))

    def conditional_square(self, poly, boundary):
        groups = {}
        for spin, weight in enumerate(self.weights):
            key = tuple((spin >> site) & 1 for site in boundary)
            z, first, second = groups.get(key, (0, F(0), F(0)))
            value = self.value(poly, spin)
            groups[key] = (z + weight, first + weight * value,
                           second + weight * value * value)
        r = sum((first * first / z
                 for z, first, _ in groups.values()), F(0)) / self.partition
        q = (sum((second * second / z
                  for z, _, second in groups.values()), F(0)) / self.partition
             - self.moment(poly, poly) ** 2)
        return r, q


def rectangle(height, t):
    n = 3 * height
    edges = [(i * height + j, (i + 1) * height + j, t)
             for i in range(2) for j in range(height)]
    edges += [(i * height + j, i * height + j + 1, t)
              for i in range(3) for j in range(height - 1)]
    mirror = {i * height + j: (2 - i) * height + j
              for i in range(3) for j in range(height)}
    return FiniteLaw(n, edges), mirror


def main():
    record = {
        "status": "all stated finite assertions passed exactly",
        "method": "integer high-temperature spin weights, exact Walsh moments, Fraction algebra",
        "critical_scale_gain": "not established or numerically tested",
        "negative_minor": [],
        "signed_rank_one": [],
        "chain_transport": [],
        "positive_cone_checks": 0,
    }
    for t in (F(1, 10), F(1, 5), F(1, 3), F(1, 2), F(3, 4)):
        model, mirror = rectangle(4, t)
        positive = [linear({i: 1}) for i in range(4)]
        negative = [reflect(poly, mirror) for poly in positive]
        pairs = [(0, 3), (1, 2)]
        matrix = [[model.defect(positive[i], positive[j],
                               negative[k], negative[l])
                   for k, l in pairs] for i, j in pairs]
        a, b, c = matrix[0][0], matrix[0][1], matrix[1][1]
        assert matrix[1][0] == b
        assert a > 0 and b > 0 and c > 0
        determinant = a * c - b * b
        assert determinant < 0
        for i, j in combinations(range(4), 2):
            for k, l in combinations(range(4), 2):
                actual = model.defect(positive[i], positive[j],
                                      negative[k], negative[l])
                planar = 2 * model.moment(positive[i], negative[l]) * model.moment(
                    positive[j], negative[k])
                assert actual == planar
        if t == F(1, 2):
            assert a == F(14845609, 84318098)
            assert b == F(12832178, 42159049)
            assert c == F(21177032, 42159049)
            assert determinant == -F(7471823797440, 1777385412584401)
        record["negative_minor"].append({
            "tanh_K": str(t), "D_AA": str(a), "D_AC": str(b),
            "D_CC": str(c), "determinant": str(determinant),
        })

        for i, j, k, l in ((0, 1, 2, 3), (0, 3, 1, 2),
                            (0, 0, 1, 1), (1, 2, 0, 3)):
            m1, m2, n1, n2 = positive[i], positive[j], negative[k], negative[l]
            q = model.defect(m1, m2, n1, n2)
            h1, h2 = add(m1, reflect(n1, mirror)), add(m2, reflect(n2, mirror))
            h = add(h1, h2)
            d_pair = model.defect(h1, h2, reflect(h1, mirror), reflect(h2, mirror))
            d_square = model.defect(h, h, reflect(h, mirror), reflect(h, mirror))
            assert d_pair >= 2 * q
            assert d_square >= 8 * q
            reflection = reflect(h, mirror)
            total = add(h, reflection)
            assert model.defect(total, total, total, total) >= 6 * d_square
            r = model.moment(h, reflection)
            variance = model.moment(h, h)
            assert 0 < r <= variance
            assert model.moment(total, total) == 2 * (variance + r)
            record["positive_cone_checks"] += 1

    for t in (F(1, 10), F(1, 5), F(1, 3), F(1, 2), F(3, 4), F(9, 10)):
        model, mirror = rectangle(2, t)
        x = linear({0: 1, 1: -1})
        reflected = reflect(x, mirror)
        r = model.moment(x, reflected)
        q = model.moment(x, x, reflected, reflected) - model.moment(x, x) ** 2
        r_cond, q_cond = model.conditional_square(x, [2, 3])
        assert (r_cond, q_cond) == (r, q)
        z = 1 + 2 * t ** 4 + t ** 6
        assert r == 2 * t ** 2 * (1 - t) ** 3 / z
        assert q == 4 * t ** 4 * (1 - t * t) ** 3 / (z * z)
        assert q / (2 * r * r) == ((1 + t) / (1 - t)) ** 3 / 2
        deficit = 2 * r * r - q
        assert deficit == model.defect(x, x, reflected, reflected)
        if t == F(1, 2):
            assert r == F(4, 73)
            assert q == F(432, 5329)
            assert deficit == -F(400, 5329)
        record["signed_rank_one"].append({
            "tanh_K": str(t), "r": str(r), "Q": str(q),
            "Q_over_2r_squared": str(q / (2 * r * r)),
            "deficit": str(deficit),
        })

    t = rho = F(1, 2)
    for n in range(1, 6):
        boundary_edges = [(i, i + 1, rho) for i in range(n - 1)]
        full_edges = boundary_edges + [(i, n + i, t) for i in range(n)]
        full_edges += [(i, 2 * n + i, t) for i in range(n)]
        model = FiniteLaw(3 * n, full_edges)
        boundary = FiniteLaw(n, boundary_edges)
        mirror = {i: i for i in range(n)}
        mirror.update({n + i: 2 * n + i for i in range(n)})
        mirror.update({2 * n + i: n + i for i in range(n)})
        m = linear({n + i: 1 for i in range(n)})
        s = linear({i: 1 for i in range(n)})
        sm = reflect(m, mirror)
        variance_s = boundary.moment(s, s)
        fourth_s = boundary.moment(s, s, s, s)
        assert model.moment(s, s) == variance_s
        assert model.moment(s, s, s, s) == fourth_s
        formula = n * (1 + rho) / (1 - rho) - 2 * rho * (1 - rho ** n) / (1 - rho) ** 2
        assert variance_s == formula
        r = model.moment(m, sm)
        v = model.moment(m, m)
        deficit = model.defect(m, m, sm, sm)
        boundary_deficit = 3 * variance_s ** 2 - fourth_s
        assert r == t * t * variance_s
        assert v == n * (1 - t * t) + t * t * variance_s
        assert deficit == t ** 4 * boundary_deficit
        assert 2 * n <= boundary_deficit
        assert boundary_deficit <= 48 * n / ((1 - rho) ** 2 * (1 - rho * rho))
        chi = (1 + rho) / (1 - rho)
        eta = deficit / (2 * r * r)
        assert 1 / (n * chi * chi) <= eta
        assert eta <= 24 / (n * (1 - rho) ** 2 * (1 - rho * rho))

        # Independently verify the ordered-source formula, including collisions.
        for i in range(n):
            for j in range(i, n):
                for k in range(j, n):
                    for l in range(k, n):
                        probes = [linear({a: 1}) for a in (i, j, k, l)]
                        assert boundary.defect(*probes) == 2 * rho ** (
                            j - i + 2 * (k - j) + l - k)

        # Overlap of positive weights changes a constant conditional covariance,
        # which must disappear when the quadratic observable is centered.
        w1 = {i: i + 1 for i in range(n)}
        w2 = {i: n - i for i in range(n)}
        m1 = linear({n + i: value for i, value in w1.items()})
        m2 = linear({n + i: value for i, value in w2.items()})
        s1, s2 = linear(w1), linear(w2)
        assert model.defect(m1, m2, reflect(m1, mirror), reflect(m2, mirror)) == (
            t ** 4 * boundary.defect(s1, s2, s1, s2))
        record["chain_transport"].append({
            "N": n, "boundary_variance": str(variance_s),
            "boundary_fourth_deficit": str(boundary_deficit),
            "r_over_V": str(r / v), "matched_deficit_fraction": str(eta),
        })

    path = Path(__file__).with_name("reflection_deficit_result.json")
    path.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "status": record["status"],
        "negative_minor_models": len(record["negative_minor"]),
        "signed_rank_one_models": len(record["signed_rank_one"]),
        "chain_transport_models": len(record["chain_transport"]),
        "positive_cone_checks": record["positive_cone_checks"],
        "report": str(path),
    }, indent=2))


if __name__ == "__main__":
    main()

