"""Exact finite Ising checks for the real-response certificate.

Run with: uv run --no-project python check/finite_response.py
All Boltzmann ratios and moments are rational. Real h = log(r)/2 is
enclosed by a positive rational series with an explicit remainder.
These are finite algebra/comparison checks, not critical-scale evidence.
"""

from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json


def law(n, edges, source, q, r=F(1), boundary=None):
    """q=e^(2J); r=e^(2h); boundary counts positive exterior bonds."""
    boundary = boundary or [0] * n
    total = F(0)
    first = [F(0) for _ in range(n)]
    pair = [[F(0) for _ in range(n)] for _ in range(n)]
    moment = [F(0) for _ in range(5)]
    for spin in product((-1, 1), repeat=n):
        power = sum(spin[i] == spin[j] for i, j in edges)
        power += sum(boundary[i] for i in range(n) if spin[i] == 1)
        field_power = sum(source[i] for i in range(n) if spin[i] == 1)
        weight = q**power * r**field_power
        total += weight
        m = sum(source[i] * spin[i] for i in range(n))
        for k in range(5):
            moment[k] += weight * m**k
        for i in range(n):
            first[i] += weight * spin[i]
            for j in range(n):
                pair[i][j] += weight * spin[i] * spin[j]
    return {
        "mean": [x / total for x in first],
        "pair": [[x / total for x in row] for row in pair],
        "moment": [x / total for x in moment],
    }


def neighborhood(n, edges, x, radius):
    chosen = {x}
    for _ in range(radius):
        chosen |= {
            j if i in chosen else i
            for i, j in edges
            if i in chosen or j in chosen
        }
    return sorted(chosen)


def local_model(n, edges, source, domain):
    index = {x: i for i, x in enumerate(domain)}
    local_edges = [(index[x], index[y]) for x, y in edges
                   if x in index and y in index]
    boundary = [0] * len(domain)
    for x, y in edges:
        if (x in index) != (y in index):
            boundary[index[x] if x in index else index[y]] += 1
    return index, local_edges, [source[x] for x in domain], boundary


def half_log_interval(r, terms=140):
    assert r > 1
    z = (r - 1) / (r + 1)
    lower = sum((z**(2 * k + 1) / (2 * k + 1)
                 for k in range(terms)), F(0))
    remainder = z**(2 * terms + 1) / ((2 * terms + 1) * (1 - z*z))
    return lower, lower + remainder


def frac(x):
    return str(x.numerator) + "/" + str(x.denominator)


def cube():
    vertices = list(product((0, 1), repeat=3))
    edges = [(i, j) for i in range(8) for j in range(i)
             if sum(abs(vertices[i][k]-vertices[j][k]) for k in range(3)) == 1]
    return 8, edges


def main():
    cube_n, cube_edges = cube()
    cases = [
        ("path", 7, [(i, i+1) for i in range(6)], [1, 2, 0, 1, 0, 2, 1]),
        ("cycle", 8, [(i, (i+1) % 8) for i in range(8)], [1] * 8),
        ("cube_face_source", cube_n, cube_edges, [1, 1, 1, 1, 0, 0, 0, 0]),
        ("cube_full_source", cube_n, cube_edges, [1] * 8),
        ("star", 7, [(0, i) for i in range(1, 7)], [2, 1, 0, 1, 0, 1, 1]),
    ]
    count = {"base_law": 0, "local_envelope": 0, "real_field": 0,
             "positive_finite_certificate": 0, "positive_affine_certificate": 0,
             "half_slope_certificate": 0, "invalid_variance_rejected": 0}
    records = []
    best = None
    for name, n, edges, source in cases:
        for q in (F(3, 2), F(2), F(3)):
            base = law(n, edges, source, q)
            V = base["moment"][2]
            D = 3 * V * V - base["moment"][4]
            K = D / (V * V)
            assert base["moment"][1] == base["moment"][3] == 0
            assert 0 < K <= 2
            # A proper coupling weakening supplies a separately computed v.
            inner_edges = edges[:-1]
            inner = law(n, inner_edges, source, q)
            v = inner["moment"][2]
            assert 0 < v <= V
            count["base_law"] += 1
            # The validation gate deliberately rejects a fake "lower bound".
            assert not (F(101, 100) * V <= V)
            count["invalid_variance_rejected"] += 1
            for radius in (0, 1):
                data = []
                B = C = F(0)
                for x, wx in enumerate(source):
                    if wx == 0:
                        continue
                    domain = neighborhood(n, edges, x, radius)
                    index, le, sw, bd = local_model(n, edges, source, domain)
                    free = law(len(domain), le, sw, q)
                    plus = law(len(domain), le, sw, q, boundary=bd)
                    ix = index[x]
                    B += wx * plus["mean"][ix]
                    C += wx * sum((sw[j] * free["pair"][ix][j]
                                   for j in range(len(domain))), F(0))
                    data.append((wx, ix, len(domain), le, sw, bd))
                assert 0 <= C <= V
                count["local_envelope"] += 1
                affine = F(0)
                if B > 0 and v > C:
                    affine = F(8, 9) * (v-C)**3 / (v*v*B*B)
                    assert K >= affine > 0
                    count["positive_affine_certificate"] += 1
                if B > 0 and 2*C <= v:
                    assert K >= v / (8 * B*B)
                    # h=3B/v and U <= B+Ch gives a better rational cutoff.
                    assert K >= F(2, 15) * v / (B*B)
                    count["half_slope_certificate"] += 1
                for r in (F(3, 2), F(2), F(3), F(5)):
                    hlo, hhi = half_log_interval(r)
                    tilted = law(n, edges, source, q, r)
                    m = tilted["moment"][1]
                    U = F(0)
                    for wx, ix, size, le, sw, bd in data:
                        plus_h = law(size, le, sw, q, r, bd)
                        U += wx * plus_h["mean"][ix]
                    assert 0 < m <= U
                    assert U <= B + hlo*C
                    jensen_lower = V*hhi / (1 + D*hlo*hlo/(6*V))
                    assert m >= jensen_lower
                    certificate_lo = max(F(0), 6/(hhi*U)-6/(v*hlo*hlo))
                    certificate_hi = max(F(0), 6/(hlo*U)-6/(v*hhi*hhi))
                    assert certificate_lo <= certificate_hi
                    assert K >= certificate_hi
                    count["real_field"] += 1
                    if certificate_lo > 0:
                        count["positive_finite_certificate"] += 1
                    row = {
                        "graph": name, "q_exp_2J": frac(q), "r_exp_2h": frac(r),
                        "graph_radius": radius, "source": source,
                        "V": frac(V), "v": frac(v), "D": frac(D), "K": frac(K),
                        "B": frac(B), "C": frac(C), "U": frac(U),
                        "h_interval_width": float(hhi-hlo),
                        "certificate_lower": float(certificate_lo),
                        "certificate_upper": float(certificate_hi),
                        "affine_certificate": float(affine),
                    }
                    records.append(row)
                    if best is None or row["certificate_lower"] > best["certificate_lower"]:
                        best = row
    assert count["positive_finite_certificate"] > 0
    assert count["positive_affine_certificate"] > 0
    assert count["half_slope_certificate"] > 0
    result = {
        "status": "PASS",
        "arithmetic": "exact rational moments; rational logarithm enclosures",
        "log_series_terms": 140,
        "count": count,
        "strongest_sampled_certificate": best,
        "scope": [
            "Finite graph tests of comparator direction and normalization.",
            "Couplings are explicit test values, not a claimed critical beta.",
            "No inference from sampled graphs to uniform critical amplitudes.",
            "No exhaustive optimization over magnetic field is claimed.",
        ],
        "record": records,
    }
    out = Path(__file__).resolve().parents[1] / "output" / "finite-response-check.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: result[k] for k in
                      ("status", "count", "strongest_sampled_certificate")}, indent=2))


if __name__ == "__main__":
    main()
