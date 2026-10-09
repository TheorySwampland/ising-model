"""Independent exact review of the frozen CR10--CR13 crossed-cube certificate.

This reviewer does not import or run the author's edge-subset enumerator.
CR10's four-term closed form is the input, and t stays a formal variable
represented by dense coefficient arrays.  Every expression has s-degree at
most three.  Equality in Q[t] at s=-1,0,1,2 therefore proves equality in
Q[t,s] by the polynomial root theorem; these are not parameter-grid tests.

Run once from any directory with:
    uv run tools/review-core-response-crosslink.py
The output path is relative to this script's unit, not the working directory.
"""

from ast import literal_eval
from fractions import Fraction
from hashlib import sha256, sha1
from itertools import combinations
from math import comb
from pathlib import Path
import json
import re


UNIT = Path(__file__).resolve().parents[1]
S_NODES = (-1, 0, 1, 2)
E = (1 << 0) | (1 << 3)
F = (1 << 1) | (1 << 6)
ALL = (1 << 8) - 1
FROZEN = {
    "work/core-response.md": (
        28301, 493,
        "fda0ad7328c485a1cf83a5da4e3b390032f27a3126ad953741fee6b03919262e",
        "813296a116fce7d68d949466156f074b23bd8854",
    ),
    "msg/core-response.md": (
        7704, 131,
        "357e9ab6c3a8e1b7e07e1bf97313b682d5a19ca685e5ab758337bdb4d74720e0",
        "684474d7278b7f119eeafb683f48b63cfc1f18ac",
    ),
    "tools/core-response-crosslink.py": (
        10237, 273,
        "b92404019a717f89cee35321bee6a8934f3599f4444378f9afce817d2c90218a",
        "732edf13c59cf214a6953dc97c739f1a2ea55d9f",
    ),
    "output/core-response-crosslink.json": (
        139919, 8881,
        "9468a57e0147482fc91219a55bb96eb8e7f757118a4fdee778dd3da693e797a3",
        "36fd8af47d223ad29cebf9b9a9eb4e0fdb471ba7",
    ),
}


def identity(data):
    return {
        "bytes": len(data),
        "LF": data.count(b"\n"),
        "sha256": sha256(data).hexdigest(),
        "git_blob": sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest(),
    }


inputs = {}
for relative, expected in FROZEN.items():
    current = identity((UNIT / relative).read_bytes())
    assert tuple(current.values()) == expected, (relative, current, expected)
    inputs[relative] = current

main = (UNIT / "work/core-response.md").read_text()
author = json.loads((UNIT / "output/core-response-crosslink.json").read_text())


# All polynomial arithmetic below is dense and univariate in formal t.
def trim(poly):
    out = list(poly)
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return tuple(out or [0])


def add(*polys):
    out = [0] * max((len(poly) for poly in polys), default=1)
    for poly in polys:
        for i, coefficient in enumerate(poly):
            out[i] += coefficient
    return trim(out)


def scale(poly, number):
    return trim([number * coefficient for coefficient in poly])


def mul(left, right):
    out = [0] * (len(left) + len(right) - 1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            out[i + j] += x * y
    return trim(out)


def mono(degree, coefficient=1):
    assert degree >= 0
    return trim([0] * degree + [coefficient])


def power(poly, exponent):
    assert exponent >= 0
    out = (1,)
    for _ in range(exponent):
        out = mul(out, poly)
    return out


def basis(vector, degree):
    assert degree % 2 == 0 and len(vector) == degree // 2 + 1
    assert all(type(x) is int and x >= 0 for x in vector)
    out = [0] * (degree + 1)
    for k, coefficient in enumerate(vector):
        out[k] += coefficient
        if 2 * k != degree:
            out[degree - k] += coefficient
    return trim(out)


def short_vector(cell, degree):
    cell = cell.replace(r"\(", "").replace(r"\)", "").replace(" ", "")
    out = [0] * (degree // 2 + 1)
    if cell != "0":
        for term in cell.split("+"):
            match = re.fullmatch(r"(\d*)E_(\d+)", term)
            assert match is not None, cell
            coefficient, k = match.groups()
            out[int(k)] += int(coefficient or "1")
    return out


# Read the actual two printed tables, not a reviewer transcription.
table = {}
extra = {}
for line in main.splitlines():
    if not line.startswith("|") or r"\{" not in line:
        continue
    cells = [cell.strip() for cell in line.split("|")[1:-1]]
    omitted = tuple(map(int, re.findall(r"\d+", cells[0])))
    assert len(omitted) == 2 and omitted[0] < omitted[1]
    if len(cells) == 7:
        assert omitted not in table
        table[omitted] = {
            "c": int(cells[1]), "m": int(cells[2]), "d": int(cells[3]),
            "vectors": [literal_eval(cell) for cell in cells[4:7]],
        }
    elif len(cells) == 3:
        assert omitted not in extra
        extra[omitted] = cells[1:]
    else:
        raise AssertionError((omitted, cells))

expected_omitted = {
    pair for pair in combinations(range(8), 2) if set(pair) & {0, 3}
}
assert len(expected_omitted) == 13
assert set(table) == set(extra) == expected_omitted
for omitted, row in table.items():
    row["vectors"].append(short_vector(extra[omitted][0], row["d"]))
    row["D_vector"] = short_vector(extra[omitted][1], row["d"])
    row["P"] = [basis(vector, row["d"]) for vector in row["vectors"]]
    row["D"] = basis(row["D_vector"], row["d"])
    assert row["c"] > 0 and row["m"] >= 0


def ell(mask):
    sites = [i for i in range(8) if (mask >> i) & 1]
    assert len(sites) % 2 == 0
    return sum(sites[j + 1] - sites[j] for j in range(0, len(sites), 2))


def closed_source(mask, s):
    a, b = ell(mask), ell(mask ^ F)
    return add(mono(a), mono(8 - a), mono(b, s), mono(8 - b, s))


def closed_gap(source, s):
    mask = sum(1 << i for i in source)
    z, ze = closed_source(0, s), closed_source(E, s)

    def numerator(current):
        return add(mul(closed_source(current ^ E, s), z),
                   scale(mul(closed_source(current, s), ze), -1))

    terms = []
    for i, j in combinations(source, 2):
        pair = (1 << i) | (1 << j)
        terms.append(mul(numerator(pair), closed_source(mask ^ pair, s)))
    return add(*terms, scale(mul(numerator(mask), z), -1))


def from_entries(entries, s, require_nonnegative=False):
    assert entries == sorted(entries)
    seen = set()
    terms = []
    for a, b, coefficient in entries:
        assert all(type(x) is int for x in (a, b, coefficient))
        assert a >= 0 and 0 <= b <= 3 and coefficient != 0
        assert (a, b) not in seen
        seen.add((a, b))
        if require_nonnegative:
            assert coefficient > 0
        terms.append(mono(a, coefficient * s ** b))
    return add(*terms)


def factor_polynomial(factor, s):
    if factor.get("zero"):
        return (0,)
    out = from_entries(factor["remaining"], s)
    out = mul(out, mono(factor["power_t"],
                        factor["content"] * s ** factor["power_s"]))
    out = mul(out, power((1, -1), factor["power_1_minus_t"]))
    return mul(out, power((1, 1), factor["power_1_plus_t"]))


def bernstein_polynomial(certificate, s):
    degree_t, degree_s = certificate["degrees"]
    assert degree_t >= 0 and 0 <= degree_s <= 3
    matrix = [[Fraction(value) for value in row]
              for row in certificate["coefficient_rows"]]
    assert len(matrix) == degree_t + 1
    assert all(len(row) == degree_s + 1 for row in matrix)
    minimum = min(value for row in matrix for value in row)
    assert minimum >= 0
    assert Fraction(certificate["minimum_coefficient"]) == minimum
    assert certificate["kind"] == "nonnegative_bernstein_certificate"
    out = (0,)
    for i, row in enumerate(matrix):
        weight = sum(value * comb(degree_s, j) * s ** j * (1 - s) ** (degree_s - j)
                     for j, value in enumerate(row))
        bernstein_t = mul(mono(i, comb(degree_t, i)),
                          power((1, -1), degree_t - i))
        out = add(out, scale(bernstein_t, weight))
    return out


coordinates = [
    [0, 0, 0], [0, 0, 1], [0, 1, 1], [0, 1, 0],
    [1, 1, 0], [1, 1, 1], [1, 0, 1], [1, 0, 0],
]
cycle = [[i, (i + 1) % 8] for i in range(8)]
assert author["coordinates"] == coordinates
assert author["cycle_edges_transmission_t"] == cycle
assert author["cross_edge_transmission_s"] == [1, 6]
assert author["response_edge"] == [0, 3]
assert author["response_edge_coefficient"] == 0
graph = {tuple(sorted(edge)) for edge in cycle + [[1, 6], [0, 3]]}
cube = {
    (i, j) for i, j in combinations(range(8), 2)
    if sum(abs(x - y) for x, y in zip(coordinates[i], coordinates[j])) == 1
}
assert len(graph) == 10 and graph <= cube
assert cube - graph == {(2, 5), (4, 7)}
assert all((sum(coordinates[i]) - sum(coordinates[j])) % 2 == 1 for i, j in graph)
assert {tuple(sorted(((1-i) % 8, (1-j) % 8))) for i, j in graph} == graph
assert {(1-i) % 8 for i in (0, 3)} == {1, 6}

assert len(author["cases"]) == 13
assert {tuple(case["omitted"]) for case in author["cases"]} == expected_omitted
assert author["status"] == "all_thirteen_exact_sign_certificates"
records = []
for case in author["cases"]:
    omitted = tuple(case["omitted"])
    row = table[omitted]
    source = tuple(i for i in range(8) if i not in omitted)
    assert case["source"] == list(source)
    assert case["response_endpoint_overlap"] == len(set(source) & {0, 3})
    factor = case["factorization"]
    assert factor["content"] == row["c"]
    assert factor["power_t"] == row["m"]
    assert factor["power_s"] == 0
    assert factor["power_1_minus_t"] == factor["power_1_plus_t"] == 2
    positive = case["positive_power_certificate"]
    assert positive["kind"] == "nonnegative_power_plus_s_one_minus_s_squared"
    assert positive["palindromic_degree"] == row["d"]
    assert positive["P_half_vectors_by_s_degree"] == row["vectors"]
    assert positive["D_half_vector"] == row["D_vector"]
    d_entries = positive["D_coefficients_t"]
    assert d_entries == sorted(d_entries)
    assert len({a for a, _ in d_entries}) == len(d_entries)
    assert all(type(a) is int and type(c) is int and a >= 0 and c > 0
               for a, c in d_entries)
    assert add(*(mono(a, c) for a, c in d_entries)) == row["D"]
    bernstein = case["remaining_sign_certificate"]
    assert bernstein["degrees"][0] == row["d"]
    maximum_degree = 0
    for s in S_NODES:
        # No division occurs, even when s is outside the physical rectangle.
        z, ze = closed_source(0, s), closed_source(E, s)
        assert z == add(mono(0), mono(3, s), mono(5, s), mono(8))
        assert ze == add(mono(3), mono(4, 2*s), mono(5))
        actual = closed_gap(source, s)
        p = add(*(scale(poly, s ** k) for k, poly in enumerate(row["P"])))
        reduced = add(p, scale(row["D"], s * (1 - s*s)))
        printed = mul(mono(row["m"], row["c"]),
                      mul((1, 0, -2, 0, 1), reduced))
        assert actual == printed, (omitted, s, "CR13 printed identity")
        assert actual == from_entries(case["coefficients_t_s"], s), (omitted, s, "raw JSON")
        assert reduced == from_entries(factor["remaining"], s), (omitted, s, "reduced JSON")
        assert actual == factor_polynomial(factor, s), (omitted, s, "factorization")
        assert p == from_entries(positive["P_coefficients_t_s"], s, True), (omitted, s, "P JSON")
        assert reduced == bernstein_polynomial(bernstein, s), (omitted, s, "Bernstein identity")
        maximum_degree = max(maximum_degree, len(actual) - 1)
    # The output also preserves three specializations.  Check their identities
    # against the already independently validated raw polynomial, without a new
    # graph computation or sign inference from these special parameter values.
    for s, name in ((0, "s_zero_factorization"), (1, "s_one_factorization")):
        assert factor_polynomial(case[name], 0) == from_entries(case["coefficients_t_s"], s)
    diagonal = add(*(mono(a+b, c) for a, b, c in case["coefficients_t_s"]))
    assert factor_polynomial(case["s_equals_t_factorization"], 0) == diagonal
    records.append({
        "omitted": list(omitted),
        "source": list(source),
        "response_endpoint_overlap": case["response_endpoint_overlap"],
        "factor": {key: factor[key] for key in
                   ("content", "power_t", "power_s", "power_1_minus_t", "power_1_plus_t")},
        "reduced_degree_t": row["d"],
        "maximum_observed_formal_t_degree": maximum_degree,
        "bernstein_degrees": bernstein["degrees"],
        "minimum_bernstein_coefficient": bernstein["minimum_coefficient"],
        "status": "exact_identity_and_both_positive_certificates_PASS",
    })

record = {
    "kind": "independent_exact_CR10_CR13_review",
    "status": "PASS",
    "inputs": inputs,
    "reviewer_script": identity(Path(__file__).read_bytes()),
    "method": {
        "graph_source_formula": "CR10 complete four-term parity closed form",
        "arithmetic": "dense formal-t coefficient arrays over integers and Fractions",
        "s_nodes": list(S_NODES),
        "s_degree_bound": 3,
        "identity_argument": "A polynomial in Q[t][s] of degree at most 3 vanishing at four distinct rational s is identically zero.",
        "author_script_imported_or_executed": False,
        "edge_subsets_enumerated": 0,
        "spin_configurations_enumerated": 0,
        "floating_point_or_parameter_grid_sign_tests": 0,
    },
    "checks": {
        "physical_nearest_neighbor_edges": len(graph),
        "deleted_cube_edges": [list(edge) for edge in sorted(cube - graph)],
        "bipartite_and_chord_exchange_reflection": True,
        "nontrivial_six_source_cases": len(records),
        "printed_CR13_formal_t_identities": 4 * len(records),
        "raw_JSON_formal_t_identities": 4 * len(records),
        "reduced_JSON_formal_t_identities": 4 * len(records),
        "factor_reconstructions": 4 * len(records),
        "positive_power_JSON_formal_t_identities": 4 * len(records),
        "Bernstein_formal_t_identities": 4 * len(records),
        "auxiliary_specialization_factor_identities": 3 * len(records),
        "all_printed_P_and_D_coefficients_nonnegative_integers": True,
        "all_Bernstein_coefficients_nonnegative_exact_rationals": True,
        "scope": "CR10-CR13 polynomial and geometric certificate only; analytic lifting, tilt, common-edge factor and original-scale arguments reviewed separately in prose.",
        "not_machine_checked": "Redundant human-readable expression strings in author JSON; coefficient lists and all numeric certificate structures were checked.",
    },
    "cases": records,
}
destination = UNIT / "output/review-core-response-crosslink.json"
destination.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({
    "status": record["status"],
    "case_count": len(records),
    "printed_identities": record["checks"]["printed_CR13_formal_t_identities"],
    "Bernstein_identities": record["checks"]["Bernstein_formal_t_identities"],
    "auxiliary_factor_identities": record["checks"]["auxiliary_specialization_factor_identities"],
    "output": str(destination),
    "output_identity": identity(destination.read_bytes()),
}, ensure_ascii=False))
