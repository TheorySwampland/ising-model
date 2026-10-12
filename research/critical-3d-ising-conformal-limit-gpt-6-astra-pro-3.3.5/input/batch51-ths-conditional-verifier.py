"""Author-side conditional audit. No adoption vote or general theorem claim.

Run only with uv run. This verifier does not import the author's scripts.
It reconstructs connected two-current weights by induced-domain convolution
inversion, then expands the supplied Y certificates directly by the binomial
formula X^16 Y^k = X^(16-k) (X-1)^(2k).
"""
from __future__ import annotations

import sys
sys.dont_write_bytecode = True

from collections import Counter
from fractions import Fraction as Q
import hashlib
import json
from math import comb, gcd
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "theta_uniform_hitting_certificate.json"
ZERO = (0, 0)
ONE = (1, 0)
N, ROOT, UPDATE = 9, 0, 8
FULL, K = (1 << N) - 1, (1 << 8) - 1
EDGES = [(v, (v + 1) % 8) for v in range(8)] + [(0, 8), (4, 8)]
PARTITION_SCALE = 1 << 10
CURRENT_SCALE = 1 << 18
EPSILON = [0, 1, 0, 1, 0, 1, 0, 1, 1]


def qadd(a, b):
    return a[0] + b[0], a[1] + b[1]


def qneg(a):
    return -a[0], -a[1]


def qsub(a, b):
    return qadd(a, qneg(b))


def qmul(a, b):
    return a[0] * b[0] + 5 * a[1] * b[1], a[0] * b[1] + a[1] * b[0]


def qscale(a, value):
    return a[0] * value, a[1] * value


def qpow(base, exponent):
    result = ONE
    for _ in range(exponent):
        result = qmul(result, base)
    return result


def qsign(a):
    real, irrational = a
    if real == 0:
        return (irrational > 0) - (irrational < 0)
    if irrational == 0:
        return (real > 0) - (real < 0)
    if real > 0 and irrational > 0:
        return 1
    if real < 0 and irrational < 0:
        return -1
    difference = real * real - 5 * irrational * irrational
    assert difference != 0
    return ((difference > 0) - (difference < 0)) * ((real > 0) - (real < 0))


def submasks(mask):
    sub = mask
    while True:
        yield sub
        if not sub:
            return
        sub = (sub - 1) & mask


def integer_pair(pair):
    assert all(Q(value).denominator == 1 for value in pair)
    return tuple(int(value) for value in pair)


def poly_add(a, b):
    out = [ZERO] * max(len(a), len(b))
    for k, value in enumerate(a):
        out[k] = qadd(out[k], value)
    for k, value in enumerate(b):
        out[k] = qadd(out[k], value)
    return out


def poly_scale(a, value):
    return [qscale(item, value) for item in a]


def poly_mul(a, b):
    out = [ZERO] * (len(a) + len(b) - 1)
    for j, left in enumerate(a):
        for k, right in enumerate(b):
            out[j + k] = qadd(out[j + k], qmul(left, right))
    return out


def pad33(poly):
    assert len(poly) <= 33 or all(v == ZERO for v in poly[33:])
    return list(poly[:33]) + [ZERO] * max(0, 33 - len(poly))


def spin_polynomials_and_zero_field_sources():
    phi = (Q(1, 2), Q(1, 2))
    phi_inverse = (Q(-1, 2), Q(1, 2))
    powers = {e: qpow(phi if e >= 0 else phi_inverse, abs(e))
              for e in range(-len(EDGES), len(EDGES) + 1)}
    partitions, minus, plus, zero_field, source = {}, {}, {}, {}, {}
    for domain in range(FULL + 1):
        size = domain.bit_count()
        domain_edges = [(j, k) for j, k in EDGES
                        if domain & (1 << j) and domain & (1 << k)]
        off_size = (domain & K).bit_count()
        p = [ZERO] * (off_size + 1)
        a = [ZERO] * (off_size + 1)
        b = [ZERO] * (off_size + 1)
        sources = [ZERO for _ in range(N)]
        for positive in submasks(domain):
            disagree = sum(bool(positive & (1 << j)) != bool(positive & (1 << k))
                           for j, k in domain_edges)
            energy = len(domain_edges) - 2 * disagree
            weight = qscale(powers[energy], Q(1, 1 << size))
            coefficient = integer_pair(qscale(weight, PARTITION_SCALE))
            degree = (positive & K).bit_count()
            p[degree] = qadd(p[degree], coefficient)
            if domain & (1 << UPDATE):
                half = b if positive & (1 << UPDATE) else a
                half[degree] = qadd(half[degree], coefficient)
            if domain & (1 << ROOT):
                for x in range(N):
                    if domain & (1 << x):
                        same = bool(positive & (1 << x)) == bool(positive & 1)
                        sources[x] = qadd(sources[x], qscale(weight, 1 if same else -1))
        partitions[domain], minus[domain], plus[domain] = p, a, b
        zero_field[domain] = qscale(tuple(map(sum, zip(*p))), Q(1, PARTITION_SCALE))
        source[domain] = sources
    return partitions, minus, plus, zero_field, source


def currents_from_convolution(zero_field, source):
    """Z_D times the source spin sum decomposes by the root component."""
    z_squared = {domain: qmul(value, value) for domain, value in zero_field.items()}
    raw = [{domain: ZERO for domain in range(FULL + 1)} for _ in range(N)]
    scaled = [{domain: 0 for domain in range(FULL + 1)} for _ in range(N)]
    for domain in sorted(range(1, FULL + 1), key=int.bit_count):
        if not domain & 1:
            continue
        proper = [sub for sub in submasks(domain) if sub != domain and sub & 1]
        for x in range(N):
            if not domain & (1 << x):
                continue
            value = qmul(zero_field[domain], source[domain][x])
            for sub in proper:
                if sub & (1 << x):
                    value = qsub(value, qmul(raw[x][sub], z_squared[domain ^ sub]))
            assert qsign(value) >= 0
            raw[x][domain] = value
            assert value[1 - EPSILON[x]] == 0
            coefficient = Q(value[EPSILON[x]]) * CURRENT_SCALE
            assert coefficient.denominator == 1 and coefficient >= 0
            scaled[x][domain] = int(coefficient)
    assert raw[0][FULL] == (Q(1381, 65536), 0)
    assert raw[0][K] == (Q(321, 16384), 0)
    assert raw[0][1] == ONE
    assert all(qsign(source[FULL][x]) > 0 for x in range(N))
    return raw, scaled


def tree_path(j, k):
    # Independent explicit rooted-tree description after deleting root 0.
    parent = {1: 2, 2: 3, 3: 4, 5: 4, 6: 5, 7: 6, 8: 4}
    def ancestors(v):
        out = [v]
        while v != 4:
            v = parent[v]
            out.append(v)
        return out
    left, right = ancestors(j), ancestors(k)
    common = next(v for v in left if v in right)
    return left[:left.index(common) + 1] + list(reversed(right[:right.index(common)]))


def expand_supplied_F(record, content):
    out = [ZERO] * 33
    coefficients = [tuple(map(int, pair)) for pair in record["coefficients_ascending_Y"]]
    assert record["degree"] == len(coefficients) - 1 <= 16
    for degree, coefficient in enumerate(coefficients):
        for power in range(2 * degree + 1):
            signed_binomial = comb(2 * degree, power) * (-1) ** power
            location = 16 - degree + power
            out[location] = qadd(out[location], qscale(coefficient, content * signed_binomial))
    return out


def main():
    source_bytes = SOURCE.read_bytes()
    data = json.loads(source_bytes)
    assert data["graph"]["edges"] == [list(edge) for edge in EDGES]
    assert data["root"] == ROOT and data["updated_coordinate"] == UPDATE
    assert data["coupling"] == "asinh(1/2)"
    certificates = {record["id"]: record for record in data["coefficient_certificates"]}
    assert len(certificates) == data["certificate_count"] == 113
    assert set(certificates) == set(range(113))
    coefficient_pairs = 0
    positive_constant_minimum = None
    for record in certificates.values():
        coefficients = [tuple(map(int, pair)) for pair in record["coefficients_ascending_Y"]]
        assert record["degree"] == len(coefficients) - 1
        assert all(a > 0 and b >= 0 for a, b in coefficients)
        assert coefficients[0][0] > 0 and coefficients[0][1] == 0
        assert coefficients[-1] != ZERO
        common_divisor = 0
        for pair in coefficients:
            for number in pair:
                common_divisor = gcd(common_divisor, number)
        assert common_divisor == 1
        coefficient_pairs += len(coefficients)
        minimum = coefficients[0][0]
        positive_constant_minimum = minimum if positive_constant_minimum is None else min(positive_constant_minimum, minimum)
    P, A, B, zero_field, source = spin_polynomials_and_zero_field_sources()
    raw, weights = currents_from_convolution(zero_field, source)
    base = {}
    for component in range(1, FULL + 1, 2):
        exterior = FULL ^ component
        if component & (1 << UPDATE):
            polynomial = poly_mul(poly_mul(P[exterior], P[exterior]), poly_mul(A[FULL], B[FULL]))
        else:
            determinant = poly_add(poly_mul(A[exterior], B[FULL]), poly_scale(poly_mul(B[exterior], A[FULL]), -1))
            polynomial = poly_scale(poly_mul(determinant, determinant), -1)
        base[component] = pad33([ZERO] * (component & K).bit_count() + polynomial)
    marks = {None: None}
    for j in range(1, N):
        for k in range(j, N):
            marks[(j, k)] = sum(1 << v for v in tree_path(j, k))
    expected = {(x, mark) for x in range(N) for mark in marks}
    actual = [(entry["source_endpoint"], None if entry["path_endpoints"] is None else tuple(entry["path_endpoints"]))
              for entry in data["channel_mark_index"]]
    assert len(marks) == 37
    assert len(actual) == len(set(actual)) == len(expected) == data["channel_mark_count"] == 333
    assert set(actual) == expected
    rebuilt = []
    content_counts = Counter()
    for entry, key in zip(data["channel_mark_index"], actual):
        x, mark = key
        path = marks[mark]
        content = int(entry["positive_integer_content"])
        assert content > 0
        assert entry["sqrt5_source_parity"] == EPSILON[x]
        content_counts[content] += 1
        computed = [ZERO] * 33
        for component, polynomial in base.items():
            if path is None or component & path:
                computed = poly_add(computed, poly_scale(polynomial, weights[x][component]))
        supplied = expand_supplied_F(certificates[entry["coefficient_certificate_id"]], content)
        assert computed == supplied, (x, mark)
        assert computed == list(reversed(computed))
        assert computed[0] == computed[32] == ZERO
        rebuilt.append([x, mark, computed])
    report = {
        "status": "Author-side conditional exact audit only; no independent-review adoption vote.",
        "original_problem": "OPEN",
        "adoption_votes": 0,
        "certificate_source_sha256": hashlib.sha256(source_bytes).hexdigest(),
        "certificate_file_programmatically_read_lines": [1, len(source_bytes.splitlines())],
        "verification_method": [
            "Normalized spin sums reconstructed by positive-spin bit masks and rational Q(sqrt(5)) exponentiation.",
            "Raw connected two-current weights reconstructed by exact induced-domain convolution inversion; no author code imported.",
            "Every supplied F expanded through X^(16-k) (X-1)^(2k), independent of reciprocal-basis recurrence."
        ],
        "partition_scale": PARTITION_SCALE,
        "current_scale_after_stripping_source_sqrt5": CURRENT_SCALE,
        "curvature_polynomial_scale": "2^58 / sqrt(5)^epsilon(x)",
        "source_parities": EPSILON,
        "checked_channel_mark_identities": len(rebuilt),
        "checked_certificate_count": len(certificates),
        "checked_coefficient_pair_count": coefficient_pairs,
        "minimum_positive_primitive_constant_coefficient": positive_constant_minimum,
        "certificate_degree_counts": dict(sorted(Counter(record["degree"] for record in certificates.values()).items())),
        "all_coefficients_have_nonnegative_integer_parts": True,
        "all_primitive_constant_coefficients_strictly_positive": True,
        "all_contents_positive": True,
        "channel_coverage": "9 sources x (1 constant + 36 unordered tree-path marks including 8 singletons)",
        "zero_powers_for_all_333": [0, 32],
        "positive_current_coefficients_per_source": [sum(v > 0 for v in row.values()) for row in weights],
        "content_counts": dict(sorted(content_counts.items())),
        "reconstructed_polynomial_sha256": hashlib.sha256(json.dumps(rebuilt, sort_keys=True).encode()).hexdigest(),
        "scope": "Only this graph, J0, root 0, update 8, equal H on vertices 0..7, all finite real H and h8, constant/path-hit marks and fixed nonnegative linear combinations.",
        "proof_class": "Finite exact computer-assisted certificate with analytic normalization and positivity reduction; not a fully hand-analytic proof.",
        "resolved_documentation_gaps": [
            "The added manuscript THS7-9 defines L and its exact conversion to original normalized curvature.",
            "The author added p0=p32=0 explicitly at revised algebra.py lines 87-89 and explained the root factor after THS15; all 333 direct expansions independently pass.",
            "Final manuscript lines 59, 67, 75, 76 correct forest connected-component wording and product typography; lines 96-110 explicitly restore Q, R, G and deleted-mean definitions."
        ],
        "rendered_read_ledger": [
            {"file": "theta_uniform_hitting_algebra.py", "revision": "initial 257 lines", "ranges": [[1, 257]]},
            {"file": "theta_uniform_hitting_algebra.py", "revision": "after explicit endpoint assertion; 260 lines", "ranges": [[80, 101]]},
            {"file": "theta_hitting_probe.py", "ranges": [[1, 211]]},
            {"file": "actual_average_research/marked-current-coordinate-concavity.md", "ranges": [[20, 112]]},
            {"file": "actual_average_research/theta-marked-curvature-obstruction.md", "ranges": [[1, 116], [201, 251]]},
            {"file": "theta-uniform-slice-hitting-curvature.md", "revision": "initial 335 lines", "ranges": [[1, 335]]},
            {"file": "theta-uniform-slice-hitting-curvature.md", "revision": "final checked 342 LF lines", "ranges": [[43, 122], [215, 245], [299, 342]]},
            {"file": "theta_uniform_hitting_certificate.json", "ranges": [[1, 72], [138, 199]], "note": "The initial whole-file display was truncated. Full parsing and exact verification cover lines 1-10380; no claim that a person read every coefficient digit."}
        ],
        "remaining_scope_boundaries": [
            "A general-field, all-update, all-root, arbitrary-mark, product-mark, or actual-output-average conclusion is not covered."
        ],
        "audit_self_correction": "An initial audit assertion incorrectly expected p1=p31=0 from a representative degree-14 certificate. That assertion was removed: the complete family includes degree-15 F, hence may have nonzero p1=p31. The required and proven endpoint vanishing is p0=p32=0."
    }
    (HERE / "independent_verification.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
