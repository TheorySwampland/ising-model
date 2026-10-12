"""Single integer-polynomial attempt for all-source first-zero cube signs.

For the same free cube at every q=exp(-2J) in (0,1), attempt exactly the
standard q=s/(1+s) nonnegative-coefficient certificate for -Q U4, +Q U6,
and -Q U8, with distinct source sites and unrestricted free index.
Stop at the first failed transformed polynomial. No coupling grid or SOS.

The Walsh inverse and coefficient certificate are adapted from the read-only
base work/cube-zero-response-check.py at repository commit
29b5113e6cea30791a528bbb1d042bc81406edce. The higher cumulants use their
distinguished-free-position recursion. Standard library only.
"""

from functools import lru_cache
from itertools import combinations, product
from math import comb
from pathlib import Path
import json


def poly(values):
    values = list(values)
    while len(values) > 1 and values[-1] == 0:
        values.pop()
    return tuple(values)


ZERO = (0,)
ONE = (1,)


def add(*items):
    out = [0] * max((len(item) for item in items), default=1)
    for item in items:
        for degree, coefficient in enumerate(item):
            out[degree] += coefficient
    return poly(out)


def scale(item, factor):
    return poly(factor * coefficient for coefficient in item)


def multiply(*items):
    out = ONE
    for item in items:
        new = [0] * (len(out) + len(item) - 1)
        for i, left in enumerate(out):
            if left:
                for j, right in enumerate(item):
                    if right:
                        new[i+j] += left * right
        out = poly(new)
    return out


def integer_divide(item, divisor):
    assert all(value % divisor == 0 for value in item)
    return poly(value // divisor for value in item)


def character(p, x):
    return (-1)**((p & x).bit_count())


def transform(item):
    degree = len(item)-1
    return tuple(sum(item[k] * comb(degree-k, i-k) for k in range(i+1))
                 for i in range(degree+1))


vertices = tuple(range(8))
edges = tuple((i, j) for i in vertices for j in vertices
              if i < j and (i ^ j).bit_count() == 1)
assert len(edges) == 12
moment_coefficients = [[0] * 13 for _ in range(256)]
for tail in product((-1, 1), repeat=7):
    spins = (1,) + tail
    cut = sum(spins[i] != spins[j] for i, j in edges)
    for mask in range(256):
        if mask.bit_count() % 2:
            continue
        value = 1
        for i in vertices:
            if mask >> i & 1:
                value *= spins[i]
        moment_coefficients[mask][cut] += value
moments = tuple(poly(values) for values in moment_coefficients)


@lru_cache(None)
def moment(labels):
    mask = 0
    for x in labels:
        mask ^= 1 << x
    return moments[mask]


z = moment(())
z_powers = (ONE, z, multiply(z, z), multiply(z, z, z))
g = tuple(moment((0, x)) for x in vertices)
eigenvalues = tuple(add(*(scale(g[x], character(p, x)) for x in vertices))
                   for p in vertices)
representatives = tuple(eigenvalues[p] for p in (0, 1, 3, 7))
assert all(eigenvalues[p] == representatives[p.bit_count()] for p in vertices)
e = multiply(*representatives)
complements = tuple(multiply(*(representatives[j] for j in range(4) if j != k))
                    for k in range(4))
precision_numerator = tuple(integer_divide(
    add(*(scale(complements[p.bit_count()], character(p, x)) for p in vertices)), 8)
    for x in vertices)
for x in vertices:
    convolution = add(*(multiply(g[y], precision_numerator[x ^ y]) for y in vertices))
    assert convolution == (e if x == 0 else ZERO)


@lru_cache(None)
def cumulant_numerator(labels):
    """K(L)=Z^(len(L)/2) kappa(L), keeping free label at position zero."""
    size = len(labels)
    assert size >= 2 and size % 2 == 0
    half = size // 2
    out = multiply(z_powers[half-1], moment(labels))
    for block_size in range(2, size, 2):
        for chosen in combinations(range(1, size), block_size-1):
            positions = (0,) + chosen
            block = tuple(labels[i] for i in positions)
            remainder = tuple(labels[i] for i in range(size) if i not in positions)
            term = multiply(z_powers[half-block_size//2-1],
                            cumulant_numerator(block), moment(remainder))
            out = add(out, scale(term, -1))
    return out


records = []
classes = []
class_lookup = {}
failure = None
rank_summaries = []
for rank in (4, 6, 8):
    half = rank // 2
    desired_sign = (-1)**(half-1)
    rank_count = 0
    rank_class_ids = set()
    for source in combinations(vertices, rank-1):
        raw = tuple(cumulant_numerator((y,) + source) for y in vertices)
        for x in vertices:
            numerator = scale(add(*(multiply(precision_numerator[x ^ y], raw[y])
                                    for y in vertices)), desired_sign)
            key = (rank, numerator)
            if key not in class_lookup:
                transformed = transform(numerator)
                class_id = len(classes)
                class_lookup[key] = class_id
                classes.append({
                    "id": class_id,
                    "rank": rank,
                    "degree": len(numerator)-1,
                    "q_coefficients": [str(v) for v in numerator],
                    "transformed_coefficients": [str(v) for v in transformed],
                    "strict_positive_certificate": min(transformed) >= 0
                                                   and max(transformed) > 0,
                    "representative_source": list(source),
                    "representative_vertex": x,
                })
                if min(transformed) < 0 or max(transformed) <= 0:
                    failure = {
                        "rank": rank, "source": list(source), "vertex": x,
                        "class_id": class_id,
                        "negative_coefficient_indices": [i for i, value in enumerate(transformed)
                                                         if value < 0],
                        "meaning": "This coefficient certificate failed; no sign "
                                   "counterexample or first-zero-cone counterexample is inferred.",
                    }
                    break
            class_id = class_lookup[key]
            records.append({"rank": rank, "source": list(source),
                            "vertex": x, "class_id": class_id})
            rank_count += 1
            rank_class_ids.add(class_id)
        if failure:
            break
    rank_summaries.append({
        "rank": rank,
        "quantity": ("-" if desired_sign < 0 else "+") + f"Q U{rank}",
        "certified_coordinates": rank_count,
        "distinct_numerator_count": len(rank_class_ids),
        "degrees": sorted({classes[i]["degree"] for i in rank_class_ids}),
    })
    if failure:
        break

result = {
    "status": "PASS" if failure is None else "COEFFICIENT_CERTIFICATE_FAILED",
    "graph": "free nearest-neighbor cube {0,1}^3, binary vertex order",
    "parameter": "q=exp(-2J), 0<q<1, common J>0",
    "configuration_count_after_spin_flip_reduction": 128,
    "exact_polynomial_inverse_identity": True,
    "denominator": "E(q) Z(q)^(m-1) for U_(2m), with E the product of the "
                   "four distinct raw covariance eigenvalues; positive for 0<q<1",
    "certificate": "(1+s)^degree P(s/(1+s)) has nonnegative integer "
                   "coefficients and is not zero",
    "rank_summaries": rank_summaries,
    "failure": failure,
    "classes": classes,
    "rows": records,
}
if failure is None:
    assert [row["certified_coordinates"] for row in rank_summaries] == [448, 448, 64]
Path(__file__).with_name("cube-all-source-cone-certificate.json").write_text(
    json.dumps(result, indent=2) + "\n")
print(json.dumps({key: value for key, value in result.items()
                  if key not in ("classes", "rows")}, indent=2))
