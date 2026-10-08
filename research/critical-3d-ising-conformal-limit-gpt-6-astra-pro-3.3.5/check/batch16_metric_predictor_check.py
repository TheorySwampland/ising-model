"""Finite algebra calibration for MX; run with uv run --offline python.

No critical-temperature substitution or scaling simulation is used.  The first
part enumerates an original free 4 x 2 x 2 nearest-neighbour Ising graph.  The
second part enumerates all exterior records of the six complete stars around
one retained site and compares two different formulas for the source gradient.
The output is new; the program refuses to overwrite a prior result.
"""

from __future__ import annotations

import itertools
import json
import math
from collections import defaultdict
from fractions import Fraction as Q
from pathlib import Path

import numpy as np


OUT = Path(__file__).with_suffix(".json")
if OUT.exists():
    raise SystemExit(f"Refusing to overwrite {OUT}")

beta = math.log(2) / 2
tol = 5e-11
counts: dict[str, int] = defaultdict(int)
maxerr: dict[str, float] = defaultdict(float)


def near(a, b, category):
    err = abs(float(a) - float(b))
    maxerr[category] = max(maxerr[category], err)
    counts[category] += 1
    assert err <= tol * max(1.0, abs(float(a)), abs(float(b))), (category, a, b)


def tq(h: int) -> Q:
    if h >= 0:
        return Q(2**h - 1, 2**h + 1)
    return -tq(-h)


def weighted(values, weights):
    return sum((Q(int(w)) * v for w, v in zip(weights, values)), Q(0)) / int(sum(weights))


sites = list(itertools.product(range(4), range(2), range(2)))
index = {x: i for i, x in enumerate(sites)}
edges = []
for x in sites:
    for a in range(3):
        z = list(x)
        z[a] += 1
        z = tuple(z)
        if z in index:
            edges.append((index[x], index[z], a))
even = [i for i, x in enumerate(sites) if sum(x) % 2 == 0]
odd = [i for i, x in enumerate(sites) if sum(x) % 2 == 1]
oi = {v: j for j, v in enumerate(odd)}
stars = {}
u = (1, -1, 0)
for x in even:
    neighbours = []
    for a, b, direction in edges:
        if x == a:
            neighbours.append((oi[b], Q(u[direction])))
        elif x == b:
            neighbours.append((oi[a], Q(u[direction])))
    avg = sum((c for _, c in neighbours), Q(0)) / len(neighbours)
    stars[x] = [(j, c - avg) for j, c in neighbours]

nfull = 1 << len(sites)
full_masks = np.arange(nfull, dtype=np.uint64)
full_spins = (2 * ((full_masks[:, None] >> np.arange(len(sites), dtype=np.uint64)) & 1).astype(np.int8) - 1)
same = np.zeros(nfull, dtype=np.uint8)
for a, b, _ in edges:
    same += full_spins[:, a] == full_spins[:, b]
weights_full = np.left_shift(np.uint64(1), same.astype(np.uint64))
odd_masks = np.zeros(nfull, dtype=np.uint64)
for j, v in enumerate(odd):
    odd_masks |= ((full_masks >> np.uint64(v)) & np.uint64(1)) << np.uint64(j)
weights = np.zeros(1 << len(odd), dtype=np.uint64)
np.add.at(weights, odd_masks.astype(np.int64), weights_full)
records = [tuple(2 * ((m >> j) & 1) - 1 for j in range(len(odd))) for m in range(len(weights))]
raw = []
for mask, s in enumerate(records):
    marginal_weight = 1
    value = Q(0)
    for star in stars.values():
        d = len(star)
        h = sum(s[j] for j, _ in star)
        nplus = (h + d) // 2
        marginal_weight *= 2**nplus + 2 ** (d - nplus)
        value += tq(h) * sum((c * s[j] for j, c in star), Q(0))
    assert marginal_weight == int(weights[mask])
    counts["exact_original_marginal"] += 1
    raw.append(value)
mean_raw = weighted(raw, weights)
source = [v - mean_raw for v in raw]
source_float = np.array([float(v) for v in source])
assert weighted(source, weights) == 0

colours = defaultdict(list)
for j, v in enumerate(odd):
    x = sites[v]
    colours[(x[0] + 2 * x[1] + 3 * x[2]) % 7].append(j)
for star in stars.values():
    occupied = [(sites[odd[j]][0] + 2 * sites[odd[j]][1] + 3 * sites[odd[j]][2]) % 7 for j, _ in star]
    assert len(set(occupied)) == len(occupied)
    counts["exact_colour_star_check"] += 1

colour_data = {}
for colour, selected in sorted(colours.items()):
    rest = [j for j in range(len(odd)) if j not in selected]
    groups = defaultdict(list)
    for m, s in enumerate(records):
        groups[tuple(s[j] for j in rest)].append(m)
    predictor = [Q(0)] * len(weights)
    innovation = [Q(0)] * len(weights)
    fields = {}
    for key, masks in groups.items():
        den = sum(int(weights[m]) for m in masks)
        pred = sum((Q(int(weights[m])) * source[m] for m in masks), Q(0)) / den
        for m in masks:
            predictor[m] = pred
            innovation[m] = source[m] - pred
        if len(selected) == 2:
            by_pair = {(records[m][selected[0]], records[m][selected[1]]): int(weights[m]) for m in masks}
            assert by_pair[-1, -1] * by_pair[1, 1] == by_pair[-1, 1] * by_pair[1, -1]
            counts["exact_nontrivial_conditional_independence"] += 1
        m0 = masks[0]
        s0 = records[m0]
        local = []
        for y in selected:
            plus = m0 | (1 << y)
            minus = m0 & ~(1 << y)
            field = 0.5 * math.log(int(weights[plus]) / int(weights[minus]))
            cond_mean = Q(int(weights[plus]) - int(weights[minus]), int(weights[plus]) + int(weights[minus]))
            amp = (source[plus] - source[minus]) / 2
            field_formula = 0.0
            amp_formula = Q(0)
            for star in stars.values():
                cj = dict(star)
                if y not in cj:
                    continue
                h = sum(s0[j] for j, _ in star if j != y)
                dsum = sum((c * s0[j] for j, c in star if j != y), Q(0))
                field_formula += 0.5 * (math.log(math.cosh(beta * (h + 1))) - math.log(math.cosh(beta * (h - 1))))
                aa = (tq(h + 1) + tq(h - 1)) / 2
                bb = (tq(h + 1) - tq(h - 1)) / 2
                amp_formula += cj[y] * aa + dsum * bb
            assert amp == amp_formula
            counts["exact_true_multibody_source_half_difference"] += 1
            near(field, field_formula, "actual_multibody_field")
            local.append((y, amp, cond_mean, field))
        direct_var = sum((Q(int(weights[m])) * innovation[m] ** 2 for m in masks), Q(0)) / den
        cond_var = sum((amp**2 * (1 - mean**2) for _, amp, mean, _ in local), Q(0))
        assert direct_var == cond_var
        counts["exact_conditional_variance"] += 1
        for m in masks:
            reconstructed = sum((amp * (records[m][y] - mean) for y, amp, mean, _ in local), Q(0))
            assert reconstructed == innovation[m]
            counts["exact_innovation_reconstruction"] += 1
            fields[m] = local
    var_source = weighted([v**2 for v in source], weights)
    var_pred = weighted([v**2 for v in predictor], weights)
    var_inn = weighted([v**2 for v in innovation], weights)
    assert var_source == var_pred + var_inn
    assert weighted(predictor, weights) == 0
    assert weighted(innovation, weights) == 0
    counts["exact_variance_tower"] += 1
    colour_data[colour] = (groups, predictor, innovation, fields)

fkg_min = math.inf
fkg_margin = math.inf
for t in (-0.008, -0.004, 0.0, 0.004, 0.008):
    logw = np.log(weights.astype(float)) + t * source_float
    for j, k in itertools.combinations(range(len(odd)), 2):
        common = [star for star in stars.values() if j in dict(star) and k in dict(star)]
        lower = sum(4 * beta**2 / math.cosh(len(star) * beta) ** 2 - 4 * abs(t) * float(sum((abs(c) for _, c in star), Q(0))) for star in common)
        for mask in range(len(weights)):
            if mask & ((1 << j) | (1 << k)):
                continue
            value = logw[mask | (1 << j) | (1 << k)] + logw[mask] - logw[mask | (1 << j)] - logw[mask | (1 << k)]
            assert value >= lower - tol
            counts["fkg_elementary_squares"] += 1
            if common:
                fkg_min = min(fkg_min, float(value))
                fkg_margin = min(fkg_margin, lower)
            else:
                near(value, 0.0, "noninteracting_square")

for colour in (1, 3):
    groups, predictor, innovation, fields = colour_data[colour]
    pred = np.array([float(v) for v in predictor])
    inn = np.array([float(v) for v in innovation])
    for t, lam in ((0.2, -0.35), (-0.4, 0.3), (0.7, 0.5)):
        logw = np.log(weights.astype(float)) + t * pred + lam * inn
        w = np.exp(logw - np.max(logw))
        p = w / np.sum(w)
        jj = np.zeros(len(weights))
        ww = np.zeros(len(weights))
        for masks in groups.values():
            local = fields[masks[0]]
            jval = sum(float(amp) * (math.tanh(field + lam * float(amp)) - float(mean)) for _, amp, mean, field in local)
            wval = sum(float(amp) ** 2 / math.cosh(field + lam * float(amp)) ** 2 for _, amp, _, field in local)
            for m in masks:
                jj[m] = jval
                ww[m] = wval
            pw = p[masks] / np.sum(p[masks])
            near(np.dot(pw, inn[masks]), jval, "mixed_conditional_mean")
            near(np.dot(pw, (inn[masks] - jval) ** 2), wval, "mixed_conditional_variance")
            vbase = sum(float(amp) ** 2 * (1 - float(mean) ** 2) for _, amp, mean, _ in local)
            remainder = abs(jval - lam * vbase)
            bound = lam**2 * sum(abs(float(amp)) ** 3 for _, amp, _, _ in local)
            assert remainder <= bound + tol
            counts["moving_derivative_Taylor_bound"] += 1
            for s in (-0.6, 0.45):
                kdiff = sum(math.log(math.cosh(field + (lam + s) * float(amp))) - math.log(math.cosh(field + lam * float(amp))) - s * float(amp) * float(mean) for _, amp, mean, field in local)
                near(np.dot(pw, np.exp(s * inn[masks])), math.exp(kdiff), "mixed_conditional_mgf")
        e = lambda a: float(np.dot(p, a))
        var = lambda a: e((a - e(a)) ** 2)
        cov = lambda a, b: e((a - e(a)) * (b - e(b)))
        near(e(inn), e(jj), "exact_pressure_derivative_formula")
        near(var(inn), e(ww) + var(jj), "moving_variance_tower")
        for a in (pred, jj, pred**3):
            near(cov(a, inn), cov(a, jj), "fisher_cross_conditional_identity")
            assert cov(a, inn) ** 2 <= var(a) * var(jj) + tol
            counts["fisher_Cauchy_bound"] += 1
            rho = math.sqrt(var(jj) / var(inn)) if var(inn) > 0 else 0.0
            for aa, bb in ((1.0, 1.0), (-0.75, 1.2), (2.1, -0.4)):
                diagonal = aa**2 * var(a) + bb**2 * var(inn)
                actual = var(aa * a + bb * inn)
                assert (1 - rho) * diagonal - tol <= actual <= (1 + rho) * diagonal + tol
                counts["relative_fisher_quadratic_bound"] += 1

# Complete six-star local source around y = 0.  The 18 exterior spins are all
# at L1 distance two.  No baseline distribution is substituted for uniform
# Walsh extraction: that extraction is a polynomial identity only.
directions = []
for axis in range(3):
    for sign in (-1, 1):
        z = [0, 0, 0]
        z[axis] = sign
        directions.append((tuple(z), axis))
local_stars = []
shell_set = set()
for center, axis in directions:
    neighbours = []
    for step, direction in directions:
        z = tuple(center[i] + step[i] for i in range(3))
        neighbours.append((z, direction))
        if z != (0, 0, 0):
            shell_set.add(z)
    local_stars.append((axis, neighbours))
shell = sorted(shell_set)
assert len(shell) == 18
shell_index = {x: i for i, x in enumerate(shell)}
size = 1 << len(shell)
masks = np.arange(size, dtype=np.uint32)
spins = 2 * ((masks[:, None] >> np.arange(len(shell), dtype=np.uint32)) & 1).astype(np.int64) - 1
degree = np.array([int(m).bit_count() for m in range(size)], dtype=np.int8)
tanh_denom = 5525
tanh_num = {h: int(tq(h) * tanh_denom) for h in range(-6, 7, 2)}
walsh_profiles = []
for profile in ((1, -1, 0), (0, 1, -1)):
    amp_num = np.zeros(size, dtype=np.int64)
    coeff_680 = defaultdict(int)
    for cy_axis, star in local_stars:
        outside = [(shell_index[z], direction) for z, direction in star if z != (0, 0, 0)]
        h = sum((spins[:, j] for j, _ in outside), np.zeros(size, dtype=np.int64))
        dsum = sum((profile[a] * spins[:, j] for j, a in outside), np.zeros(size, dtype=np.int64))
        cy = profile[cy_axis]
        tp = np.array([tanh_num[int(v)] for v in h + 1], dtype=np.int64)
        tm = np.array([tanh_num[int(v)] for v in h - 1], dtype=np.int64)
        amp_num += tp * (dsum + cy) - tm * (dsum - cy)
        for j, a in outside:
            coeff_680[1 << j] += 177 * (cy + profile[a])
        for triple in itertools.combinations(outside, 3):
            mask = sum(1 << j for j, _ in triple)
            coeff_680[mask] += -27 * (cy + sum(profile[a] for _, a in triple))
    transformed = amp_num.copy()
    stride = 1
    while stride < size:
        block = transformed.reshape(-1, 2 * stride)
        left, right = block[:, :stride].copy(), block[:, stride:].copy()
        block[:, :stride] = left + right
        block[:, stride:] = left - right
        stride *= 2
    expected = np.zeros(size, dtype=np.int64)
    for mask, coef in coeff_680.items():
        expected[mask] = (-1 if int(mask).bit_count() % 2 else 1) * coef * (2 * tanh_denom) * size
    assert np.array_equal(680 * transformed, expected)
    counts["exact_complete_source_Walsh_coefficients"] += size
    assert np.all(transformed[(degree != 1) & (degree != 3)] == 0)
    for axis in range(3):
        for sign in (-1, 1):
            z = [0, 0, 0]
            z[axis] = 2 * sign
            j = shell_index[tuple(z)]
            actual = Q(-int(transformed[1 << j]), 2 * tanh_denom * size)
            assert actual == Q(177, 340) * profile[axis]
            counts["exact_axial_linear_coefficient"] += 1
    eu2 = Q(int(np.dot(amp_num, amp_num)), (2 * tanh_denom) ** 2 * size)
    lower = 8 * Q(177, 680) ** 2 * sum(a * a for a in profile)
    assert eu2 >= lower > 0
    counts["exact_uniform_polynomial_L2_floor"] += 1
    walsh_profiles.append({"u": list(profile), "nonzero_linear": int(np.count_nonzero(transformed[degree == 1])), "nonzero_cubic": int(np.count_nonzero(transformed[degree == 3])), "uniform_A_squared": str(eu2), "axial_L2_lower": str(lower)})

result = {
    "status": "PASS",
    "author": "metric_predictor",
    "run_role": "author-written finite calibration; no nonauthor execution claimed",
    "temperature": "beta = log(2)/2; not beta_c",
    "original_graph": {"shape": [4, 2, 2], "vertices": len(sites), "edges": len(edges), "full_spin_configurations": nfull, "odd_records": len(records), "weight": "2^(number of equal-endpoint edges)", "colour_class_sizes": {str(k): len(v) for k, v in sorted(colours.items())}, "finite_source_centering": str(mean_raw)},
    "complete_six_star_probe": {"even_centres": 6, "retained_centre": 1, "exterior_odd_sites": 18, "all_exterior_records": size, "profiles": walsh_profiles},
    "counts": dict(sorted(counts.items())),
    "floating_max_absolute_errors": dict(sorted(maxerr.items())),
    "floating_tolerance": tol,
    "fkg_fixture": {"parameters": [-0.008, -0.004, 0.0, 0.004, 0.008], "minimum_interacting_square": fkg_min, "minimum_proved_fixture_lower_bound": fkg_margin},
    "scope": ["Integer and Fraction stages are exact finite identities.", "Logarithm, exponential, hyperbolic-function and real-tilt stages are floating calibrations, not certified interval arithmetic.", "No numerical value of beta_c, chi_1, chi_2, kappa, q_infinity or a critical pressure is computed.", "This program does not prove the infinite Gibbs or all-real-mesh results; those have analytic proofs in MX.", "No earlier checker or checker output was imported or replayed."],
}
OUT.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({"status": result["status"], "output": str(OUT), "counts": result["counts"], "largest_floating_error": max(maxerr.values(), default=0.0)}, ensure_ascii=False))
