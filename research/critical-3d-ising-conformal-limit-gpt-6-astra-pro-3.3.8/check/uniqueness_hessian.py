#!/usr/bin/env python3
"""Exact calibration and explicitly non-proof diagnostics for the signed Hessian.

No Ising simulation is performed. Every finite graph probability is obtained by
summing all spin configurations. Formal algebra and rational checks use only the
standard library. Optional floating diagnostics use NumPy and do not certify the
unproved macroscopic-source candidate.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product
import json
import math
from pathlib import Path
import platform
import random
import time


class Poly:
    names = []
    size = 0

    def __init__(self, terms=None):
        self.terms = {k: F(v) for k, v in (terms or {}).items() if v}

    @classmethod
    def constant(cls, a):
        return cls({(0,) * cls.size: F(a)}) if a else cls()

    @classmethod
    def var(cls, name):
        a = [0] * cls.size
        a[cls.names.index(name)] = 1
        return cls({tuple(a): F(1)})

    @staticmethod
    def cast(other):
        return other if isinstance(other, Poly) else Poly.constant(other)

    def __add__(self, other):
        out = defaultdict(F, self.terms)
        for k, v in self.cast(other).terms.items():
            out[k] += v
        return Poly(out)

    __radd__ = __add__

    def __neg__(self):
        return Poly({k: -v for k, v in self.terms.items()})

    def __sub__(self, other):
        return self + (-self.cast(other))

    def __rsub__(self, other):
        return self.cast(other) + (-self)

    def __mul__(self, other):
        out = defaultdict(F)
        for k, v in self.terms.items():
            for l, w in self.cast(other).terms.items():
                out[tuple(a + b for a, b in zip(k, l))] += v * w
        return Poly(out)

    __rmul__ = __mul__

    def __pow__(self, n):
        assert isinstance(n, int) and n >= 0
        out = Poly.constant(1)
        for _ in range(n):
            out = out * self
        return out

    def is_zero(self):
        return not self.terms


def formal_check(n):
    pairs = list(combinations(range(n), 2))
    Poly.names = ([f"x{i}" for i in range(n)]
                  + [f"s{i}" for i in range(n)]
                  + [f"g{i}{j}" for i, j in pairs]
                  + [f"D{i}{j}" for i, j in pairs]
                  + ["A", "d"])
    Poly.size = len(Poly.names)
    x = [Poly.var(f"x{i}") for i in range(n)]
    s = [Poly.var(f"s{i}") for i in range(n)]
    g = {(i, j): Poly.var(f"g{i}{j}") for i, j in pairs}
    D = {(i, j): Poly.var(f"D{i}{j}") for i, j in pairs}
    A, d = Poly.var("A"), Poly.var("d")

    def character_multiply(a, b):
        out = {}
        for k, v in a.items():
            for l, w in b.items():
                out[k ^ l] = out.get(k ^ l, 0) + v * w
        return out

    H = {1 << i: x[i] for i in range(n)}
    powers = [{0: Poly.constant(1)}]
    for _ in range(4):
        powers.append(character_multiply(powers[-1], H))

    def expectation(q, power):
        out = Poly()
        for mask, coeff in powers[power].items():
            mark = [i for i in range(n) if mask & (1 << i)]
            if (len(mark) + q) % 2:
                value = 0
            elif q == 0 and not mark:
                value = 1
            elif q == 0 and len(mark) == 2:
                value = g[tuple(mark)]
            elif q == 1 and len(mark) == 1:
                value = s[mark[0]]
            elif q == 1 and len(mark) == 3:
                value = g[0, 1] * s[2] + g[0, 2] * s[1] + g[1, 2] * s[0] - d
            elif q == 2 and not mark:
                value = A
            elif q == 2 and len(mark) == 2:
                i, j = mark
                value = g[i, j] * A + 2 * s[i] * s[j] - D[i, j]
            else:
                raise AssertionError((q, power, mask))
            out += coeff * value
        return out

    V, c = expectation(0, 2), expectation(1, 1)
    lhs = (expectation(2, 4) - 6 * V * expectation(2, 2)
           - 8 * c * expectation(1, 3) - A * expectation(0, 4)
           + 6 * A * V**2 + 24 * c**2 * V)
    T = sum(g[i, j] * x[i] * x[j] for i, j in pairs)
    rhs = 16 * sum(x[i]**4 * s[i]**2 for i in range(n))
    if n == 3:
        rhs += 48 * x[0] * x[1] * x[2] * c * d
    for i, j in pairs:
        rhs += (8 * x[i] * x[j] * (x[i]**2 + x[j]**2 + 3 * T) * D[i, j]
                + 48 * g[i, j] * x[i] * x[j]
                * (x[i]**2 * s[i]**2 + x[j]**2 * s[j]**2
                   + x[i] * x[j] * s[i] * s[j]))
    assert (lhs - rhs).is_zero()
    certificates = 0
    if n == 3:
        for i, j in pairs:
            k = next(k for k in range(n) if k not in (i, j))
            gik = g[tuple(sorted((i, k)))]
            gjk = g[tuple(sorted((j, k)))]
            u = gik * x[i] + gjk * x[j]
            Aij = x[i]**2 + x[j]**2 + 3 * T
            assert (Aij - 3 * x[k] * u
                    - (x[i]**2 + x[j]**2 + 3 * g[i, j] * x[i] * x[j])).is_zero()
            assert (u**2 - 4 * x[i] * x[j] * gik * gjk
                    - (gik * x[i] - gjk * x[j])**2).is_zero()
            assert (12 * x[k]**3 * u * Aij
                    - 144 * x[i] * x[j] * x[k]**4 * gik * gjk
                    - 12 * x[k]**3 * (u * (x[i]**2 + x[j]**2
                      + 3 * g[i, j] * x[i] * x[j])
                      + 3 * x[k] * (gik * x[i] - gjk * x[j])**2)).is_zero()
            certificates += 3
    return {"source_sites": n, "identity": "exact_zero",
            "expanded_lhs_terms": len(lhs.terms),
            "expanded_rhs_terms": len(rhs.terms),
            "inequality_polynomial_certificates": certificates}


def graph_law(n, edge):
    spin = list(product((-1, 1), repeat=n))
    weight = []
    for config in spin:
        w = F(1)
        for i, j, t in edge:
            w *= 1 + t * config[i] * config[j]
        weight.append(w)
    total = sum(weight)
    return spin, [w / total for w in weight]


def exact_state_check(samples=72, seed=3808):
    rng = random.Random(seed)
    equality_count = lower_count = imaginary_count = 0
    minimum_slack = None
    for trial in range(samples):
        n = (3, 4, 5, 6)[trial % 4]
        edge = []
        for i, j in combinations(range(n), 2):
            if j == i + 1 or rng.random() < 0.4:
                edge.append((i, j, rng.choice((F(1, 5), F(1, 3), F(1, 2), F(2, 3)))))
        spin, probability = graph_law(n, edge)
        marks = rng.sample(range(n), 3)
        x = [F(rng.randrange(0, 5), rng.randrange(1, 5)) for _ in range(3)]
        if not any(x):
            x[0] = F(1)
        z = [F(rng.randrange(-3, 4), rng.randrange(1, 4)) for _ in range(n)]
        if not any(z):
            z[0] = F(1)
        Z = [sum(v * a for v, a in zip(z, config)) for config in spin]
        H = [sum(x[i] * config[marks[i]] for i in range(3)) for config in spin]

        def E(func):
            return sum(p * func(k, config) for k, (config, p) in enumerate(zip(spin, probability)))

        A = E(lambda k, q: Z[k]**2)
        V = E(lambda k, q: H[k]**2)
        c = E(lambda k, q: Z[k] * H[k])
        s = [E(lambda k, q, i=i: Z[k] * q[marks[i]]) for i in range(3)]
        g = {(i, j): E(lambda k, q, i=i, j=j: q[marks[i]] * q[marks[j]])
             for i, j in combinations(range(3), 2)}
        D = {(i, j): g[i, j] * A + 2 * s[i] * s[j]
             - E(lambda k, q, i=i, j=j: Z[k]**2 * q[marks[i]] * q[marks[j]])
             for i, j in combinations(range(3), 2)}
        assert all(v >= 0 for v in D.values())
        lhs = (E(lambda k, q: Z[k]**2 * H[k]**4)
               - 6 * V * E(lambda k, q: Z[k]**2 * H[k]**2)
               - 8 * c * E(lambda k, q: Z[k] * H[k]**3)
               - A * E(lambda k, q: H[k]**4) + 6 * A * V**2 + 24 * c**2 * V)
        T = sum(g[i, j] * x[i] * x[j] for i, j in g)
        d = (g[0, 1] * s[2] + g[0, 2] * s[1] + g[1, 2] * s[0]
             - E(lambda k, q: Z[k] * q[marks[0]] * q[marks[1]] * q[marks[2]]))
        rhs = 16 * sum(x[i]**4 * s[i]**2 for i in range(3))
        rhs += 48 * x[0] * x[1] * x[2] * c * d
        lower = 16 * sum(x[i]**4 * s[i]**2 for i in range(3))
        for i, j in g:
            rhs += (8 * x[i] * x[j] * (x[i]**2 + x[j]**2 + 3 * T) * D[i, j]
                    + 48 * g[i, j] * x[i] * x[j]
                    * (x[i]**2 * s[i]**2 + x[j]**2 * s[j]**2
                       + x[i] * x[j] * s[i] * s[j]))
            lower += (12 * g[i, j] * x[i] * x[j]
                      * (x[i]**2 * s[i]**2 + x[j]**2 * s[j]**2
                         + 2 * (x[i] * s[i] + x[j] * s[j])**2))
        assert lhs == rhs
        assert lhs >= lower >= 0
        equality_count += 1
        lower_count += 1
        slack = lhs - lower
        minimum_slack = slack if minimum_slack is None else min(minimum_slack, slack)

        # Exact rational imaginary-field identity, cos factors cancel.
        a, b = marks[:2]
        u, v = F(1, 3), F(2, 5)
        gg, ss, tt = g[0, 1], s[0], s[1]
        den = 1 - gg * u * v
        assert den > 0
        raw_second = E(lambda k, q: Z[k]**2 * (1 - u * v * q[a] * q[b])) / den
        # The tilted mean is i(u*ss+v*tt)/den.
        tilted_cov = raw_second + (u * ss + v * tt)**2 / den**2
        formula = (A + u * v * D[0, 1] / den
                   + (u*u*ss*ss + v*v*tt*tt + 2*gg*u*u*v*v*ss*tt) / den**2)
        assert tilted_cov == formula
        assert formula >= A
        imaginary_count += 1
    return {"seed": seed, "finite_graph_count": samples,
            "sixth_exact_equalities": equality_count,
            "sixth_exact_lower_bounds": lower_count,
            "imaginary_exact_equalities_and_bounds": imaginary_count,
            "minimum_exact_lower_bound_slack": str(minimum_slack),
            "method": "all configurations; rational high-temperature edge weights"}


def polarized_sixth_check():
    """Use the general cumulant partition sum independently of (8)."""
    def partitions(labels):
        if not labels:
            yield ()
            return
        first, *rest = labels
        for partition in partitions(rest):
            yield ((first,),) + partition
            for i, block in enumerate(partition):
                yield partition[:i] + ((first,) + block,) + partition[i + 1:]

    partition = list(partitions(list(range(6))))
    assert len(partition) == 203
    spin = list(product((-1, 1), repeat=2))
    record = []
    for g in (F(1, 5), F(1, 3), F(1, 2)):
        probability = [(1 + g * a * b) / 4 for a, b in spin]
        A = [a for a, b in spin]
        B = [b for a, b in spin]
        Z = [a - b for a, b in spin]

        def cumulant(arguments):
            total = F(0)
            for p in partition:
                term = F((-1)**(len(p) - 1) * math.factorial(len(p) - 1))
                for block in p:
                    term *= sum(probability[k] * math.prod(arguments[i][k] for i in block)
                                for k in range(4))
                total += term
            return total

        a4b2 = cumulant([A, A, A, A, B, B])
        a3b3 = cumulant([A, A, A, B, B, B])
        signed = cumulant([Z, Z, A, A, B, B])
        assert a4b2 == 16 * g**2
        assert a3b3 == 4 * g + 12 * g**3
        assert signed == 8 * g * (1 - g) * (3 * g - 1)
        record.append({"g": str(g), "kappa_a4_b2": str(a4b2),
                       "kappa_a3_b3": str(a3b3), "signed_polarized_sixth": str(signed)})
    return {"method": "all 203 formal-label set partitions, exact rational pair law",
            "formula": "8*g*(1-g)*(3*g-1)",
            "negative_interval": "0<g<1/3", "cases": record,
            "scope": "fully polarized sixth PSD fails; partially diagonal candidate is not refuted"}


def numerical_diagnostic(samples_per_size=256, seed=3804):
    import numpy as np
    rng = np.random.default_rng(seed)
    minimum = {order: math.inf for order in (3, 4, 5, 6)}
    tolerance = 1e-9
    violations = []
    for n in (3, 4, 6, 8):
        spin = np.array(list(product((-1, 1), repeat=n)), dtype=float)
        for j in range(samples_per_size):
            edge = np.triu(rng.exponential(0.3, (n, n))
                           * (rng.random((n, n)) < 0.4), 1)
            edge += edge.T
            logweight = np.einsum("bi,ij,bj->b", spin, edge, spin) / 2
            p = np.exp(logweight - logweight.max())
            p /= p.sum()
            source = rng.exponential(1.0, n)
            H = spin @ source
            variance = p @ H**2
            H /= math.sqrt(variance)
            source /= math.sqrt(variance)
            cutoff = 10
            M, A, b = [], [], []
            for k in range(cutoff + 1):
                pk = p * H**k / math.factorial(k)
                M.append(pk.sum())
                A.append((spin.T * pk) @ spin)
                b.append(pk @ spin)
            inv = np.zeros(cutoff + 1)
            inv[0] = 1
            for k in range(1, cutoff + 1):
                inv[k] = -sum(M[a] * inv[k - a] for a in range(1, k + 1))
            av = [sum(A[k - a] * inv[a] for a in range(k + 1))
                  for k in range(cutoff + 1)]
            bv = [sum(b[k - a] * inv[a] for a in range(k + 1))
                  for k in range(cutoff + 1)]
            for order in minimum:
                k = 2 * order - 2
                C = av[k] - sum(np.outer(bv[a], bv[k - a]) for a in range(k + 1))
                D = (-1)**(order - 1) * C
                least = float(np.linalg.eigvalsh(D)[0])
                minimum[order] = min(minimum[order], least)
                if least < -tolerance:
                    violations.append({"vertices": n, "sample": j, "cumulant_order": 2*order,
                                       "least_eigenvalue": least, "edge_coupling": edge.tolist(),
                                       "source": source.tolist()})
                    return {"seed": seed, "violations": violations, "status": "candidate_counterexample"}
    return {"seed": seed, "graphs_per_size": samples_per_size,
            "vertex_count": [3, 4, 6, 8], "tested_cumulant_order": [6, 8, 10, 12],
            "minimum_eigenvalue_of_taylor_coefficient": {str(2*k): v for k, v in minimum.items()},
            "negative_threshold": -tolerance, "violations": violations,
            "status": "no violation found; not a proof"}


def positive_ray_diagnostic(samples_per_size=128, seed=3801):
    import numpy as np
    rng = np.random.default_rng(seed)
    minimum = math.inf
    tested = 0
    failures = []
    for n in (4, 6, 8):
        spin = np.array(list(product((-1, 1), repeat=n)), dtype=float)
        for j in range(samples_per_size):
            edge = np.triu(rng.exponential(0.2, (n, n))
                           * (rng.random((n, n)) < 0.4), 1)
            edge += edge.T
            logweight = np.einsum("bi,ij,bj->b", spin, edge, spin) / 2
            p = np.exp(logweight - logweight.max()); p /= p.sum()
            source = rng.exponential(1, n); source /= source.sum()
            phase = spin @ source
            grid = np.linspace(0, math.pi/(2*source.max()) * 1.0001, 1001)
            value = np.cos(np.outer(grid, phase)) @ p
            crossing = np.where(value < 0)[0]
            if not len(crossing):
                continue
            scale = grid[crossing[0]] * rng.uniform(0.01, 0.98)
            theta = scale * source
            co, si = np.cos(spin @ theta), np.sin(spin @ theta)
            val = p @ co
            if val <= 0:
                continue
            gradient = -(p * si) @ spin
            hessian = -(spin.T * (p * co)) @ spin
            negative_log_hessian = np.outer(gradient, gradient)/val**2 - hessian/val
            least = float(np.linalg.eigvalsh(negative_log_hessian)[0])
            minimum = min(minimum, least); tested += 1
            if least < -1e-8:
                failures.append({"vertices": n, "sample": j, "least_eigenvalue": least,
                                 "edge_coupling": edge.tolist(), "theta": theta.tolist()})
    return {"seed": seed, "graphs_per_size": samples_per_size, "tested": tested,
            "minimum_eigenvalue": minimum, "violations": failures,
            "phase_rule": "below first sign crossing detected on a 1001-point positive-ray grid",
            "qualification": "heuristic root bracketing and floating arithmetic; not a region certificate",
            "status": "no violation found; not a proof" if not failures else "candidate_counterexample"}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    parser.add_argument("--diagnostic-samples", type=int, default=256)
    parser.add_argument("--phase-samples", type=int, default=128)
    args = parser.parse_args()
    import numpy as np
    started = time.perf_counter()
    record = {"formal": [formal_check(2), formal_check(3)],
              "rational": exact_state_check(),
              "polarized_sixth_counterexample": polarized_sixth_check(),
              "candidate_diagnostic": numerical_diagnostic(args.diagnostic_samples),
              "positive_ray_diagnostic": positive_ray_diagnostic(args.phase_samples),
              "signed_component_counterexample":
              {"correlation": "0<g<1", "path": "(t,-t)",
               "F": "(1+g)/2+(1-g)cos(2t)/2",
               "log_curvature_at_pi_over_2": "2(1-g)/g>0",
               "status": "exact analytic counterexample to the whole-zero-free-component extension"}}
    record["runtime"] = {"python": platform.python_version(), "numpy": np.__version__,
                         "elapsed_seconds": time.perf_counter() - started,
                         "command": "uv run python check/uniqueness_hessian.py --output check/uniqueness-hessian-result.json"}
    output = json.dumps(record, indent=2, ensure_ascii=False) + "\n"
    if args.output:
        args.output.write_text(output, encoding="utf-8")
    print(output, end="")


if __name__ == "__main__":
    main()
