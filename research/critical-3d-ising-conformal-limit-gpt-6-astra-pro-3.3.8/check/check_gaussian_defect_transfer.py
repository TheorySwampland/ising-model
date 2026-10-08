"""Exact calibration of the signed positive-envelope cumulant transfer.

Finite homogeneous free graphs only. This verifies interpolation and the
signed zero-fourth counterexample; it is not a critical-state computation.
"""
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial
from pathlib import Path
import hashlib
import json

COUNT = 0


def check(condition, label):
    global COUNT
    assert condition, label
    COUNT += 1


def measure(n, edges, t):
    rows = []
    for spin in product((-1, 1), repeat=n):
        weight = Q(1)
        for x, y in edges:
            weight *= 1 + t * spin[x] * spin[y]
        rows.append((spin, weight))
    total = sum(w for _, w in rows)
    return [(s, w / total) for s, w in rows]


def values(rows, a):
    return [sum(Q(c) * s for c, s in zip(a, spin)) for spin, _ in rows]


def cumulant(rows, a, order):
    vals = values(rows, a)
    moment = [sum(w * v**k for (_, w), v in zip(rows, vals))
              for k in range(order + 1)]
    kap = [Q(0)] * (order + 1)
    for n in range(1, order + 1):
        kap[n] = moment[n] - sum(
            Q(comb(n - 1, k - 1)) * kap[k] * moment[n - k]
            for k in range(1, n))
    return kap[order]


def lagrange_at_minus_one(d):
    nodes = [Q(j, d) for j in range(d + 1)]
    coefficients = []
    for j, u in enumerate(nodes):
        value = Q(1)
        for k, v in enumerate(nodes):
            if k != j:
                value *= (-1 - v) / (u - v)
        coefficients.append(value)
    return nodes, coefficients


def partitions(items):
    if not items:
        yield []
        return
    first, *rest = items
    for partition in partitions(rest):
        yield [[first]] + [block[:] for block in partition]
        for j in range(len(partition)):
            yield [([first] + block if i == j else block[:])
                   for i, block in enumerate(partition)]


def joint_cumulant(rows, vectors):
    d = len(vectors)
    vv = [values(rows, a) for a in vectors]
    moments = {}
    for mask in range(1, 1 << d):
        m = Q(0)
        for k, (_, weight) in enumerate(rows):
            value = weight
            for j in range(d):
                if mask & (1 << j):
                    value *= vv[j][k]
            m += value
        moments[mask] = m
    result = Q(0)
    for partition in partitions(list(range(d))):
        term = Q((-1)**(len(partition) - 1) * factorial(len(partition) - 1))
        for block in partition:
            mask = sum(1 << j for j in block)
            term *= moments[mask]
        result += term
    return result


def polarized_cumulant(rows, vectors):
    d = len(vectors)
    result = Q(0)
    for mask in range(1 << d):
        a = [sum(Q(vectors[j][k]) for j in range(d)
                 if mask & (1 << j)) for k in range(len(vectors[0]))]
        result += (-1)**(d - mask.bit_count()) * cumulant(rows, a, d)
    return result / factorial(d)


scenarios = [
    ("pair", 2, [(0, 1)], Q(1, 3), [[1, -1], [2, -1]]),
    ("path3", 3, [(0, 1), (1, 2)], Q(1, 3),
     [[1, -2, 3], [1, 0, -1]]),
    ("cycle4", 4, [(0, 1), (1, 2), (2, 3), (3, 0)], Q(1, 4),
     [[1, -1, 2, -2], [-3, 2, 1, 0]]),
]
records = []
for name, n, edges, t, source_list in scenarios:
    rows = measure(n, edges, t)
    check(sum(w for _, w in rows) == 1, name + ": normalization")
    for source in source_list:
        plus = [Q(max(c, 0)) for c in source]
        minus = [Q(max(-c, 0)) for c in source]
        envelope = [Q(abs(c) + 1) for c in source]
        epsilon = -cumulant(rows, envelope, 4)
        check(epsilon > 0, name + ": positive envelope deficit")
        for d in (4, 6, 8, 10):
            nodes, coefficients = lagrange_at_minus_one(d)
            norm = sum(abs(c) for c in coefficients)
            check(norm <= Q(4**d * d**d, factorial(d)),
                  name + ": exact interpolation budget")
            check(Q(4**d * d**d, factorial(d)) <= 12**d,
                  name + ": rational exponential budget")
            samples = []
            n2 = d // 2
            base_squared_bound = Q(factorial(d), n2)**2 * (epsilon / 12)**n2
            for u in nodes:
                a = [p + u * m for p, m in zip(plus, minus)]
                k = cumulant(rows, a, d)
                samples.append(k)
                check((-1)**(n2 + 1) * k >= 0,
                      name + ": positive-source scalar sign")
                check(k**2 <= base_squared_bound,
                      name + ": positive-source fourth budget")
            exact_signed = cumulant(rows, source, d)
            interpolation = sum(c * k for c, k in zip(coefficients, samples))
            check(interpolation == exact_signed,
                  name + ": signed interpolation against direct recurrence")
            check(exact_signed**2 <= 12**(2 * d) * base_squared_bound,
                  name + ": signed squared cumulant budget")
        records.append({"graph": name, "source": source,
                        "envelope_deficit": str(epsilon)})

    basis = [[Q(int(j == i)) for j in range(n)] for i in range(n)]
    signed = source_list[0]
    for d in (4, 6):
        vector_list = [signed if j % 3 == 0 else basis[j % n]
                       for j in range(d)]
        check(joint_cumulant(rows, vector_list)
              == polarized_cumulant(rows, vector_list),
              name + ": mixed formal-label polarization")
    check(len(list(partitions(list(range(6))))) == 203,
          name + ": six-formal-label partitions")

pair = measure(2, [(0, 1)], Q(1, 3))
f, h = [1, -1], [1, 1]
f_values = values(pair, f)
moment2 = sum(w * v**2 for (_, w), v in zip(pair, f_values))
moment4 = sum(w * v**4 for (_, w), v in zip(pair, f_values))
check(moment2 == Q(4, 3), "GD30 variance")
check(moment4 == Q(16, 3), "GD30 fourth moment")
check(cumulant(pair, f, 4) == 0, "GD30 zero signed fourth")
check(cumulant(pair, f, 6) == Q(-128, 9), "GD30 nonzero signed sixth")
check(-cumulant(pair, h, 4) == Q(32, 3), "GD30 positive envelope deficit")
check(set(f_values) == {-2, 0, 2}, "GD30 three-point support")

result = {
    "status": "passed",
    "exact_assertions": COUNT,
    "arithmetic": "fractions.Fraction; no floating-point assertion",
    "finite_graphs": 3,
    "signed_source_cases": len(records),
    "cumulant_orders": [4, 6, 8, 10],
    "scope": [
        "New signed interpolation versus direct scalar moment recurrence",
        "Exact Lagrange coefficient norm and rational B=12 upper bound",
        "Positive-envelope scalar and signed cumulant budgets on finite examples",
        "Mixed polarization versus formal-position partition definition",
        "Zero signed fourth cumulant does not imply a Gaussian source law",
    ],
    "counterexample": {
        "pair_correlation": "1/3",
        "source": [1, -1],
        "variance": str(moment2),
        "fourth_moment": str(moment4),
        "fourth_cumulant": str(cumulant(pair, f, 4)),
        "sixth_cumulant": str(cumulant(pair, f, 6)),
        "positive_envelope_fourth_deficit": str(-cumulant(pair, h, 4)),
        "model_scope": "finite two-spin homogeneous ferromagnet; not critical Z3",
    },
    "source_cases": records,
    "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    "not_established_by_this_check": [
        "An inequality for all finite graphs by enumeration",
        "An infinite-volume or critical asymptotic rate",
        "A positive non-Gaussian defect floor or a fixed pure-power amplitude",
    ],
}
output = Path(__file__).with_name("gaussian-defect-transfer-result.json")
output.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({"status": result["status"], "exact_assertions": COUNT,
                  "output": str(output)}, indent=2))
