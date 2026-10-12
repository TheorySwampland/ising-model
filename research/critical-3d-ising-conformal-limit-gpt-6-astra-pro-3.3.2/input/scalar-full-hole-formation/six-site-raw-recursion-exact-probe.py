"""Bounded exact test of a six-site raw coupling-derivative recursion.

This is an exploratory test in actual finite zero-field ferromagnetic Ising
models, not a proof of a universal inequality or any critical lattice claim.
Every existing edge has tanh(J_e)=p/q with 0<p<q. The distinguished edge
is absent. Spin weights proportional to product(q+p*s_i*s_j) are positive
integers, so correlations and every reported residue are exact rationals.

The tested inequality is:
 d_e G(S) <= sum_{i<j in S} (d_e G(i,j)) G(S \ {i,j}), |S|=6.
Raw moments retain symmetric differences with the distinguished edge marks.
No current count approximation, floating-point eigenvalue, or PSD claim is used.
"""
from fractions import Fraction
from itertools import combinations
from pathlib import Path
from random import Random
import hashlib
import json

OUT = Path(__file__).resolve().parent
RNG = Random(332612)
PARAMS = [(1, 12), (1, 4), (1, 2), (3, 4), (11, 12)]
BUDGET = 120

def moments(n, edge_data):
    """Unnormalized Walsh spin moments; all arithmetic is integral."""
    weights = []
    for bits in range(1 << n):
        w = 1
        for a, b, p, q in edge_data:
            equal = ((bits >> a) ^ (bits >> b)) & 1 == 0
            w *= q + p if equal else q - p
        weights.append(w)
    had = weights[:]
    half = 1
    while half < len(had):
        for base in range(0, len(had), 2 * half):
            for i in range(base, base + half):
                x, y = had[i], had[i + half]
                had[i], had[i + half] = x + y, x - y
        half *= 2
    return had

def mask(vertices):
    z = 0
    for v in vertices:
        z ^= 1 << v
    return z

def evaluate(n, e, source, edge_data):
    num = moments(n, edge_data)
    z = num[0]
    s, em = mask(source), mask(e)
    derivative = num[s ^ em] * z - num[s] * num[em]
    terms = []
    for i, j in combinations(source, 2):
        pm = (1 << i) ^ (1 << j)
        dnum = num[pm ^ em] * z - num[pm] * num[em]
        if dnum < 0:
            raise ArithmeticError("Exact pair GKS derivative unexpectedly negative.")
        terms.append((i, j, dnum, num[s ^ pm]))
    rnum = derivative * z - sum(d * g for _, _, d, g in terms)
    residue = Fraction(rnum, z**3)
    return num, z, derivative, terms, rnum, residue

def graph_cases():
    for case in range(BUDGET):
        family = case % 6
        n = 6 if family in (0, 1) else 7 if family in (2, 3) else 8
        source = tuple(range(6))
        e = (0, 1) if family == 0 else (0, 3) if family == 1 else (
            (0, 6) if family in (2, 4) else ((5, 6) if family == 3 else (6, 7))
        )
        all_edges = list(combinations(range(n), 2))
        if family == 1:
            edges = [(a, b) for a, b in all_edges if (a < 3) != (b < 3)]
        elif family == 3:
            # A seven-cycle with chords; the distinguished cycle edge is absent.
            edges = sorted(set(tuple(sorted((a, (a + 1) % n))) for a in range(n)) |
                           {(0, 3), (1, 4), (2, 5), (3, 6)})
        elif family == 4:
            # The cube with every source on one of its first six actual vertices.
            edges = [(a, b) for a, b in all_edges if (a ^ b).bit_count() == 1]
            edges += [(0, 3), (1, 6), (2, 7)]
        else:
            edges = all_edges
        edges = [ab for ab in edges if ab != e]
        # Twenty deterministic assignments per family; no adaptation after signs.
        chosen = PARAMS[(case // 6) % len(PARAMS)]
        uniform = case // 6 < len(PARAMS)
        edge_data = []
        for a, b in edges:
            p, q = chosen if uniform else RNG.choice(PARAMS)
            edge_data.append((a, b, p, q))
        yield case, family, n, e, source, edge_data

records = []
positive = None
closest = None
for case, family, n, e, source, edge_data in graph_cases():
    num, z, derivative, terms, rnum, residue = evaluate(n, e, source, edge_data)
    record = {
        "case": case, "family": family, "n": n, "distinguished_absent_edge": e,
        "source_sites": source, "edges_tanh_p_over_q": edge_data,
        "partition_integer": str(z), "raw_residue_numerator_over_Z_cubed": str(rnum),
        "residue_reduced_numerator": str(residue.numerator),
        "residue_reduced_denominator": str(residue.denominator),
        "sign": (rnum > 0) - (rnum < 0),
        "lhs_derivative_numerator_over_Z_squared": str(derivative),
        "rhs_terms": [{"pair": [i, j], "derivative_num_over_Z_squared": str(d),
                       "remaining_raw_moment_num_over_Z": str(g)}
                      for i, j, d, g in terms],
    }
    records.append(record)
    if closest is None or residue > closest[0]:
        closest = (residue, case)
    if rnum > 0:
        positive = {**record, "all_raw_moment_numerators": [str(x) for x in num]}
        (OUT / "six-site-raw-recursion-counterexample.json").write_text(
            json.dumps(positive, indent=2) + "\n")
        break

raw = "".join(json.dumps(x, separators=(",", ":")) + "\n" for x in records)
(OUT / "six-site-raw-recursion-exact-output.jsonl").write_text(raw)
summary = {
    "claim": "bounded exploration only; no nonviolation is a proof",
    "budget": BUDGET, "executed_cases": len(records),
    "positive_residue_found": positive is not None,
    "sign_counts": {str(s): sum(r["sign"] == s for r in records) for s in (-1, 0, 1)},
    "largest_residue_case": closest[1],
    "largest_residue_numerator": str(closest[0].numerator),
    "largest_residue_denominator": str(closest[0].denominator),
    "raw_output_sha256": hashlib.sha256(raw.encode()).hexdigest(),
}
(OUT / "six-site-raw-recursion-exact-summary.json").write_text(
    json.dumps(summary, indent=2) + "\n")
print(json.dumps(summary, indent=2))
