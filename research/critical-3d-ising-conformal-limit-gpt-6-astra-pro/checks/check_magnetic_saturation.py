"""Exact regressions for magnetic saturation and mesoscopic mark separation.

Run with uv run --offline python checks/check_magnetic_saturation.py.
The general bounds are proved in the accompanying note, not by these tests.
No numerical critical temperature or critical Monte Carlo data is used.
"""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction as Q
import hashlib
from itertools import combinations, combinations_with_replacement, product
import json
from math import comb, factorial, prod
from pathlib import Path
from typing import Iterable

UNIT = Path(__file__).resolve().parents[1]
PROOF = UNIT / 'work/magnetic-saturation-mesoscopic-defect.md'


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def fwht(values: list[int]) -> list[int]:
    """Unnormalised Walsh transform of all spin configuration weights."""
    out = values.copy()
    step = 1
    while step < len(out):
        for start in range(0, len(out), 2 * step):
            for k in range(start, start + step):
                a, b = out[k], out[k + step]
                out[k], out[k + step] = a + b, a - b
        step *= 2
    return out


def cube(shape: tuple[int, int, int]):
    coords = list(product(*(range(a) for a in shape)))
    edges = [(i, j) for i, j in combinations(range(len(coords)), 2)
             if sum(abs(a - b) for a, b in zip(coords[i], coords[j])) == 1]
    return coords, edges


def spin_data(n: int, edges: list[tuple[int, int]], ts: list[Q]):
    require(len(edges) == len(ts), 'edge/coupling mismatch')
    require(all(0 <= t < 1 for t in ts), 'finite ferromagnetic coupling required')
    spins = [tuple(1 - 2 * ((mask >> i) & 1) for i in range(n))
             for mask in range(1 << n)]
    weights = [prod(t.denominator + t.numerator * s[i] * s[j]
                    for (i, j), t in zip(edges, ts)) for s in spins]
    moments = fwht(weights)
    z = sum(weights)
    require(z > 0 and moments[0] == z, 'partition sum')
    require(all(moments[mask] == 0 for mask in range(1 << n)
                if mask.bit_count() % 2), 'spin-flip symmetry')
    g = [[moments[(1 << i) ^ (1 << j)] for j in range(n)] for i in range(n)]
    return spins, weights, moments, z, g


def log_enclosure(q: int, terms: int = 96) -> tuple[Q, Q]:
    """Positive atanh series and explicit rational upper remainder for log(q)."""
    require(q > 1 and terms > 0, 'invalid log enclosure parameters')
    z = Q(q - 1, q + 1)
    lo = 2 * sum((z ** (2 * k + 1) / (2 * k + 1) for k in range(terms)), Q(0))
    remainder = 2 * z ** (2 * terms + 1) / ((2 * terms + 1) * (1 - z * z))
    return lo, lo + remainder


def short_interval(x: Q, digits: int = 10) -> dict[str, str]:
    unit = 10 ** digits
    k = x.numerator * unit // x.denominator
    return {'lower': str(Q(k, unit)), 'upper': str(Q(k + 1, unit))}


def source_cases(n: int) -> list[tuple[int, ...]]:
    return [tuple([1] * n),
            tuple((i % 3) + 1 if i % 4 != 0 else 0 for i in range(n)),
            tuple(2 if i == 0 else 1 if i == n - 1 else 0 for i in range(n))]


def path_transfer(n: int, t: Q) -> tuple[Q, Q]:
    """Independent conditional-spin recurrence for moments through order four."""
    a, b = t.numerator, t.denominator
    rows = {s: [s ** k for k in range(5)] for s in (-1, 1)}
    for _ in range(1, n):
        nxt = {s: [0] * 5 for s in (-1, 1)}
        for s in (-1, 1):
            for old in (-1, 1):
                transition = b + a * old * s
                for k in range(5):
                    nxt[s][k] += transition * sum(comb(k, j) * s ** (k - j) * rows[old][j]
                                                   for j in range(k + 1))
        rows = nxt
    zz = sum(rows[s][0] for s in rows)
    require(zz == 2 * (2 * b) ** (n - 1), 'path transition normalization')
    return Q(sum(rows[s][2] for s in rows), zz), Q(sum(rows[s][4] for s in rows), zz)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=UNIT / 'output/magnetic-saturation-checks.json')
    args = parser.parse_args()
    counts = Counter()
    # These positive finite zero lists check (5) algebraically; they are NOT
    # declared to be probability mgfs or used in a bounded-support assertion.
    for size in range(1, 5):
        for rs in product((Q(1, 8), Q(1, 3), Q(2, 3)), repeat=size):
            v = 2 * sum(rs)
            d = 12 * sum(x * x for x in rs)
            for h in (Q(1, 4), Q(1), Q(3)):
                m = 2 * h * sum(x / (1 + h * h * x) for x in rs)
                require(m >= h * v / (1 + d * h * h / (6 * v)), 'all-zero Cauchy--Schwarz')
                counts['rational_zero_list_response_checks'] += 1

    models = []
    for shape in ((2, 1, 1), (4, 1, 1), (2, 2, 1), (3, 2, 1), (2, 2, 2), (3, 3, 1), (2, 2, 3)):
        coords, edges = cube(shape)
        for t in (Q(1, 8), Q(1, 3), Q(1, 2), Q(3, 4)):
            models.append((f'box-{shape}-t-{t}', coords, edges, [t] * len(edges)))
    coords, edges = cube((2, 2, 2))
    models.append(('inhomogeneous-cube', coords, edges,
                   [Q(1, 8) if k % 3 == 0 else Q(1, 2) if k % 3 == 1 else Q(3, 4)
                    for k in range(len(edges))]))
    models.append(('independent-four-sites', [(i, 0, 0) for i in range(4)], [], []))
    examples = []
    for name, coords, edges, ts in models:
        n = len(coords)
        spins, weights, correlations, z, g = spin_data(n, edges, ts)
        # Correlation numerators share z. A fourth defect has denominator z^2.
        quads = []
        for ids in combinations_with_replacement(range(n), 4):
            i, j, k, l = ids
            mask = (1 << i) ^ (1 << j) ^ (1 << k) ^ (1 << l)
            u = g[i][j] * g[k][l] + g[i][k] * g[j][l] + g[i][l] * g[j][k] - correlations[mask] * z
            products = (g[i][j] * g[k][l], g[i][k] * g[j][l], g[i][l] * g[j][k])
            require(0 <= u <= 2 * min(products), 'repeated-label pairing bound')
            multiplicity = factorial(4) // prod(factorial(a) for a in Counter(ids).values())
            distance = min(max(abs(a - b) for a, b in zip(coords[x], coords[y]))
                           for x, y in combinations(ids, 2))
            quads.append((ids, u, multiplicity, distance))
            counts['exact_four_point_pairing_checks'] += 1

        for w in source_cases(n):
            if not any(w):
                continue
            ww = sum(w)
            ms = [sum(a * s for a, s in zip(w, spin)) for spin in spins]
            vnum = sum(weight * m * m for weight, m in zip(weights, ms))
            m4num = sum(weight * m ** 4 for weight, m in zip(weights, ms))
            dnum = 3 * vnum * vnum - m4num * z
            fnum = [sum(g[i][j] * w[j] for j in range(n)) for i in range(n)]
            pnum = [w[i] * fnum[i] for i in range(n)]
            require(sum(pnum) == vnum, 'source marginal normalization')
            v, d = Q(vnum, z), Q(dnum, z * z)
            delta = Q(dnum, 2 * vnum * vnum)
            lower = 3 * v / (4 * ww * ww)
            require(dnum > 0 and lower <= delta <= 1, 'bounded Lee--Yang fourth defect')
            contracted = sum(mult * prod(w[i] for i in ids) * u for ids, u, mult, _ in quads)
            require(contracted == dnum, 'four-point contraction versus direct magnetization moment')
            counts['source_saturation_bounds'] += 1
            counts['direct_moment_contractions'] += 1

            for r in (0, 1, 2):
                sepnum = sum(mult * prod(w[i] for i in ids) * u
                             for ids, u, mult, distance in quads if distance > r)
                sep = Q(sepnum, 2 * vnum * vnum)
                bnum = sum(pnum[i] * pnum[j] for i in range(n) for j in range(n)
                           if max(abs(a - b) for a, b in zip(coords[i], coords[j])) <= r)
                budget = Q(bnum, vnum * vnum)
                require(0 <= delta - sep <= 6 * budget, 'collision union budget')
                require(sep >= max(Q(0), lower - 6 * budget), 'separated lower bound')
                require(budget <= (2 * r + 1) ** 3 * Q(max(pnum), vnum), 'r-ball source-marginal bound')
                counts['separation_budget_checks'] += 1

            for q in (2, 3):
                # exp(h M) with h=log(q)/2 differs from q^((M+W)/2) by
                # a common factor. Thus the tilted mean itself is exact rational.
                require(all((m + ww) % 2 == 0 for m in ms), 'integer source parity')
                tw = [weight * q ** ((m + ww) // 2) for weight, m in zip(weights, ms)]
                mean = Q(sum(weight * m for weight, m in zip(tw, ms)), sum(tw))
                lo, hi = log_enclosure(q)
                hlo, hhi = lo / 2, hi / 2
                response_upper_enclosure = hhi * v / (1 + d * hlo * hlo / (6 * v))
                require(mean >= response_upper_enclosure, 'certified real-field rational minorant')
                require(mean <= ww, 'tilted saturation')
                require(hhi * v - mean <= d * hlo ** 3 / 6, 'cubic response-deficit upper bound')
                counts['real_tilt_checks_with_rational_log_enclosures'] += 1
            if name in ('independent-four-sites', 'box-(2, 2, 2)-t-3/4') and all(a == 1 for a in w):
                examples.append({'model': name, 'V': str(v), 'delta': str(delta), 'saturation_lower': str(lower)})
        counts['finite_graph_models'] += 1

    # Nonvacuous separated path: no exhaustive 2^64 spin enumeration is used.
    n, t, r = 64, Q(255, 256), 2
    powers = [t ** k for k in range(2 * n + 1)]
    fi = [sum(powers[abs(i - j)] for j in range(n)) for i in range(n)]
    v = sum(fi)
    vt, fourth = path_transfer(n, t)
    require(v == vt, 'path products versus independent moment transfer')
    delta = (3 * v * v - fourth) / (2 * v * v)
    budget = sum(fi[i] * fi[j] for i in range(n) for j in range(n) if abs(i - j) <= r) / (v * v)
    # For i<j<k<l, -U4=2 t^(k-i+l-j). With adjacent gaps a,b,c,
    # a+c=u has u-2(r+1)+1 compositions when all gaps exceed r.
    sep_sum = sum((n - b - u) * (u - 2 * (r + 1) + 1) * powers[u + 2 * b]
                  for b in range(r + 1, n - 2 * (r + 1))
                  for u in range(2 * (r + 1), n - b))
    separated = 24 * sep_sum / (v * v)
    certificate = 3 * v / (4 * n * n) - 6 * budget
    require(0 < certificate <= separated <= delta <= 1, 'positive genuinely separated path certificate')
    require(delta - separated <= 6 * budget, 'path collision budget')
    path = {'vertices': n, 'tanh_J': str(t), 'excluded_lattice_distance': r,
            'V_enclosure': short_interval(v), 'delta_enclosure': short_interval(delta),
            'separated_defect_enclosure': short_interval(separated),
            'collision_budget_B_enclosure': short_interval(budget),
            'positive_lower_certificate_enclosure': short_interval(certificate),
            'scope': 'Finite induced one-dimensional path at the stated noncritical coupling; not critical cubic-box data.'}
    counts['independent_path_transfer_checks'] += 1

    # Guards reject hypotheses or constants not justified by the proof.
    non_ly_v, non_ly_m4 = Q(1, 3), Q(1, 3)
    require(3 * non_ly_v ** 2 - non_ly_m4 == 0 < 3 * non_ly_v ** 3 / 2,
            'boundedness without Lee--Yang must fail')
    rs = (Q(1), Q(1))
    v, d, h = 2 * sum(rs), 12 * sum(x * x for x in rs), Q(1)
    m = 2 * h * sum(x / (1 + h * h * x) for x in rs)
    require(m < h * v / (1 + d * h * h / (12 * v)), 'wrong factor in all-zero minorant must fail')
    require(Q(1, 10000) < Q(1, 100) and Q(3, 40000) < Q(1, 100),
            'independent-spin sequence cannot certify a uniform gap')
    report = {
        'all_exact_checks_passed': True,
        'arithmetic': 'Integer and rational arithmetic only. Logarithms occur only through rigorous positive-series rational enclosures.',
        'counts': dict(sorted(counts.items())), 'examples': examples, 'nonvacuous_path': path,
        'negative_controls_rejected': ['bounded symmetric zero-defect variable without Lee--Yang',
                                        'factor 12 substituted for factor 6 in the response denominator',
                                        'decaying independent-spin lower bound promoted to scale-uniform positivity'],
        'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'proof_sha256': hashlib.sha256(PROOF.read_bytes()).hexdigest(),
        'scope': 'Listed finite arithmetic and source-normalization checks only. General Lee--Yang, current, and critical infinite-state conclusions rest on the written proof and cited primary inputs. No critical-temperature simulation, all-history audit, independent-agent or proof-assistant certification.'
    }
    text = json.dumps(report, indent=2, sort_keys=True) + '\n'
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(text)
    print(text, end='')


if __name__ == '__main__':
    main()
