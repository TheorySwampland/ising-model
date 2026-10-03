"""Exact boundary-prediction, free-deletion and current-mixture checks.

Run: uv run --offline python checks/check_boundary_screening.py
This is a finite regression certificate, not a critical-volume theorem.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from collections import defaultdict
from fractions import Fraction as Q
from pathlib import Path

BASELINE = 'e6f928606433b02049b3e206b21fd8870a512697'
COUNTS: dict[str, int] = defaultdict(int)


def require(ok: bool, message: str) -> None:
    if not ok:
        raise AssertionError(message)


def sites(mask: int, n: int) -> list[int]:
    return [i for i in range(n) if mask >> i & 1]


def dot(x, y):
    return sum((a*b for a, b in zip(x, y)), Q(0))


def quadratic(a, matrix):
    return sum((a[i]*matrix[i][j]*a[j] for i in range(len(a))
                for j in range(len(a))), Q(0))


def solve_spd(matrix, rhs):
    """Exact symmetric elimination, requiring every positive pivot."""
    n = len(rhs)
    a = [list(row) for row in matrix]
    b = list(rhs)
    for k in range(n):
        require(a[k][k] > 0, 'strict covariance pivot')
        for i in range(k+1, n):
            ratio = a[i][k]/a[k][k]
            b[i] -= ratio*b[k]
            for j in range(k+1, n):
                a[i][j] -= ratio*a[k][j]
            a[i][k] = Q(0)
    ans = [Q(0)]*n
    for i in range(n-1, -1, -1):
        ans[i] = (b[i]-sum(a[i][j]*ans[j] for j in range(i+1, n)))/a[i][i]
    return ans


def spin_table(n, edges, weights, removed=0, fixed=None):
    """Recompute a graph, or impose fixed boundary spins on the full graph."""
    fixed = {} if fixed is None else fixed
    active = [i for i in range(n) if not (removed >> i & 1) and i not in fixed]
    rows = []
    for vals in itertools.product((-1, 1), repeat=len(active)):
        spin = [0]*n
        for i, val in fixed.items():
            spin[i] = val
        for i, val in zip(active, vals):
            spin[i] = val
        mass = 1
        for i, j, t in edges:
            if spin[i] and spin[j]:
                mass *= t.denominator+t.numerator*spin[i]*spin[j]
        magnet = dot(weights, spin)
        rows.append((tuple(spin), mass, magnet))
    norm = sum(mass for _, mass, _ in rows)
    require(norm > 0, 'positive finite partition sum')
    return rows, norm


def moments(rows, norm, n):
    mean = [sum((Q(p, norm)*x[i] for x, p, _ in rows), Q(0)) for i in range(n)]
    g = [[sum((Q(p, norm)*x[i]*x[j] for x, p, _ in rows), Q(0))
          for j in range(n)] for i in range(n)]
    v = sum((Q(p, norm)*m*m for _, p, m in rows), Q(0))
    fourth = sum((Q(p, norm)*m**4 for _, p, m in rows), Q(0))
    f = [sum((Q(p, norm)*m*x[i] for x, p, m in rows), Q(0)) for i in range(n)]
    return v, fourth, f, g, mean


def projection(mask, f, g, n):
    ix = sites(mask, n)
    if not ix:
        return Q(0)
    vec = [f[i] for i in ix]
    mat = [[g[i][j] for j in ix] for i in ix]
    return dot(vec, solve_spd(mat, vec))


def boundary_data(n, edges, weights, full, mask, check_fields=True):
    rows, norm, v, f, g = full
    deleted_rows, deleted_norm = spin_table(n, edges, weights, removed=mask)
    vs, _, _, gs, _ = moments(deleted_rows, deleted_norm, n)
    ix = sites(mask, n)
    remaining = [i for i in range(n) if not (mask >> i & 1)]
    groups = defaultdict(list)
    for row in rows:
        groups[tuple(row[0][i] for i in ix)].append(row)
    pred = condvar = Q(0)
    for pattern, group in groups.items():
        z = sum(p for _, p, _ in group)
        mu = sum((Q(p, z)*m for _, p, m in group), Q(0))
        second = sum((Q(p, z)*m*m for _, p, m in group), Q(0))
        pred += Q(z, norm)*mu*mu
        condvar += Q(z, norm)*(second-mu*mu)
        if check_fields:
            # A second construction imposes each boundary pattern from scratch.
            fixed_rows, fixed_norm = spin_table(n, edges, weights, fixed=dict(zip(ix, pattern)))
            require({x: Q(p, z) for x, p, _ in group} ==
                    {x: Q(p, fixed_norm) for x, p, _ in fixed_rows}, 'boundary Gibbs law')
            _, _, _, gf, mf = moments(fixed_rows, fixed_norm, n)
            for i in remaining:
                for j in remaining:
                    cov = gf[i][j]-mf[i]*mf[j]
                    require(0 <= cov <= gs[i][j], 'DSS entrywise suppression on deleted graph')
                    COUNTS['conditional_covariance_comparisons'] += 1
            COUNTS['independently_rebuilt_boundary_patterns'] += 1
    linear = projection(mask, f, g, n)
    surplus = pred-linear
    loss = v-vs
    screening = vs-condvar
    require(v == pred+condvar, 'total variance')
    require(loss == linear+surplus-screening, 'prediction-screening identity')
    require(0 <= linear <= pred <= v, 'projection nesting')
    require(0 <= screening <= pred and 0 <= loss <= v, 'positive scalar budgets')
    COUNTS['deleted_domains'] += 1
    COUNTS['exact_decompositions'] += 1
    return {'linear': linear, 'prediction': pred, 'nonlinear': surplus,
            'loss': loss, 'screening': screening, 'conditional_variance': condvar}


def source_components(n, edges, weights, v, g):
    """Sum all doubled-current multiplicities into 0/even-positive/odd states."""
    totals = defaultdict(int)
    masses = defaultdict(Q)
    for labels in itertools.product(range(3), repeat=len(edges)):
        parent = list(range(n))
        def find(i):
            while parent[i] != i:
                parent[i] = parent[parent[i]]
                i = parent[i]
            return i
        mass, boundary = 1, 0
        for kind, (i, j, t) in zip(labels, edges):
            a, b = t.numerator, t.denominator
            mass *= (b*b-a*a, 2*a*a, 2*a*b)[kind]
            if kind:
                parent[find(i)] = find(j)
            if kind == 2:
                boundary ^= (1 << i) | (1 << j)
        if not mass:
            continue
        masks = defaultdict(int)
        for i in range(n):
            masks[find(i)] |= 1 << i
        mass *= 2**len(masks)
        totals[boundary] += mass
        if boundary == 0:
            for i in range(n):
                masses[masks[find(i)]] += weights[i]**2*mass
        elif boundary.bit_count() == 2:
            i, j = sites(boundary, n)
            require(find(i) == find(j), 'paired sources connected')
            masses[masks[find(i)]] += 2*weights[i]*weights[j]*mass
        COUNTS['current_support_parity_states'] += 1
    for i in range(n):
        for j in range(n):
            require(Q(totals[(1 << i) ^ (1 << j)], totals[0]) == g[i][j], 'current normalizer')
    law = {mask: mass/(v*totals[0]) for mask, mass in masses.items() if mass}
    require(sum(law.values()) == 1, 'source component law normalized')
    return law


def check_case(name, n, edges, weights, observed, currents=True):
    weights = [Q(x) for x in weights]
    rows, norm = spin_table(n, edges, weights)
    v, fourth, f, g, _ = moments(rows, norm, n)
    full = rows, norm, v, f, g
    domains = {mask: boundary_data(n, edges, weights, full, mask)
               for mask in range(1 << n)}
    result = {'name': name, 'vertices': n, 'variance': str(v), 'all_domains': len(domains)}
    if not currents:
        return result
    law = source_components(n, edges, weights, v, g)
    delta = (3*v*v-fourth)/(2*v*v)
    avg = {key: sum((p*domains[mask][key] for mask, p in law.items()), Q(0))
           for key in domains[0]}
    require(avg['loss'] == v*delta, 'independent current deletion expectation')
    require(avg['prediction']-avg['screening'] == v*delta, 'averaged screening budget')
    dmask = sum(1 << i for i in observed)
    a = sum((f[i]**4 for i in observed), Q(0))
    diagram = sum((f[i]**2*g[i][j]**2*f[j]**2 for i in observed for j in observed), Q(0))
    correction = sum((f[i]*f[j]*g[i][j]**3*max(f[i]**2, f[j]**2)
                      for i in observed for j in observed), Q(0))
    energy_budget = 2*diagram-correction
    trial_mean = energy_mean = mass_mean = linear_mean = Q(0)
    for mask, p in law.items():
        ix = sites(mask & dmask, n)
        mass = sum((f[i]**2 for i in ix), Q(0))
        energy = sum((f[i]*g[i][j]*f[j] for i in ix for j in ix), Q(0))
        trial = mass*mass/energy if energy else Q(0)
        lin = projection(mask & dmask, f, g, n)
        require(trial <= lin <= domains[mask]['prediction'], 'random-boundary Rayleigh trial')
        trial_mean += p*trial
        energy_mean += p*energy
        mass_mean += p*mass
        linear_mean += p*lin
        COUNTS['boundary_capacity_trials'] += 1
    require(mass_mean == a/v, 'first visit/source trial mass')
    require(energy_mean <= energy_budget/v <= 2*diagram/v, 'two-visit source trial energy')
    COUNTS['source_current_deletion_identities'] += 1
    if a:
        kappa = a*a/(v*v*energy_budget)
        require(0 < kappa <= 1, 'normalized capacity lower range')
        require(linear_mean >= trial_mean >= mass_mean**2/energy_mean >= v*kappa,
                'averaged variational capacity theorem')
        require(avg['screening']/v >= kappa-delta, 'required averaged susceptibility suppression')
        b_row = max(sum(g[i][j]**2 for j in observed) for i in observed)
        require(kappa >= a/(v*v*(2*b_row-1)), 'row-sum specialization of operator bound')
        for threshold in (Q(1, 8), Q(1, 4), Q(1, 2)):
            for eps in (Q(1, 100), Q(1, 10), Q(1, 2)):
                prob = sum((p for mask, p in law.items()
                            if projection(mask & dmask, f, g, n) >= threshold*v
                            and domains[mask]['loss'] <= eps*v), Q(0))
                lower = (kappa-threshold)/(1-threshold)-delta/eps
                require(prob >= lower, 'large boundary information and small deletion probability')
                COUNTS['joint_probability_checks'] += 1
        pavg = avg['prediction']
        if pavg:
            weighted_loss = sum((p*domains[mask]['loss']/pavg for mask, p in law.items()), Q(0))
            require(weighted_loss == v*delta/pavg <= delta/kappa, 'prediction-biased absorption identity')
            COUNTS['prediction_biased_identities'] += 1
    else:
        kappa = Q(0)
        require(linear_mean == 0, 'zero visible source case')
    result.update({'defect': str(delta), 'source_ratio_row_lower': str(a/(v*v*b_row)) if a else '0',
                   'capacity_lower': str(kappa), 'mean_linear_information_over_V': str(linear_mean/v),
                   'mean_full_information_over_V': str(avg['prediction']/v),
                   'mean_nonlinear_information_over_V': str(avg['nonlinear']/v),
                   'mean_screening_over_V': str(avg['screening']/v)})
    return result


def guards():
    out = {}
    t, eps = Q(1, 2), Q(1, 100)
    rows, norm = spin_table(2, [(0, 1, t)], [eps, Q(1)])
    v, _, f, g, _ = moments(rows, norm, 2)
    data = boundary_data(2, [(0, 1, t)], [eps, Q(1)], (rows, norm, v, f, g), 1)
    require(data['loss'] == eps*eps+2*eps*t and data['screening'] == t*t, 'one-edge exact screening')
    require(data['linear'] == (eps+t)**2 and data['nonlinear'] == 0, 'one-edge projection')
    out['positive_source_one_edge'] = {key: str(val) for key, val in data.items()}
    # Conditional expectation of a center given three leaves contains a cubic term.
    edges = [(0, j, Q(1, 2)) for j in (1, 2, 3)]
    weights = [Q(1), Q(0), Q(0), Q(0)]
    rows, norm = spin_table(4, edges, weights)
    v, _, f, g, _ = moments(rows, norm, 4)
    data = boundary_data(4, edges, weights, (rows, norm, v, f, g), 14)
    require(data['nonlinear'] > 0 and data['loss'] == 0, 'nonlinear boundary residual cannot be omitted')
    out['three_leaf_nonlinear_residual'] = str(data['nonlinear'])
    # Mixed-sign fixed spins: entrywise covariance suppression is not Loewner suppression.
    edges = [(i, i+1, Q(1, 2)) for i in range(3)]
    dr, dz = spin_table(4, edges, [Q(0)]*4, removed=9)
    _, _, _, gd, _ = moments(dr, dz, 4)
    cr, cz = spin_table(4, edges, [Q(0)]*4, fixed={0: 1, 3: -1})
    _, _, _, gc, mc = moments(cr, cz, 4)
    matrix = [[gd[i][j]-(gc[i][j]-mc[i]*mc[j]) for j in (1, 2)] for i in (1, 2)]
    signed = quadratic([Q(1), Q(-1)], matrix)
    require(all(x >= 0 for row in matrix for x in row) and signed < 0, 'entrywise is not Loewner')
    out['mixed_boundary_signed_suppression'] = str(signed)
    return out


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--write-results', type=Path)
    args = parser.parse_args()
    configs = [
        ('one', 1, [], [2], [0], True),
        ('edge', 2, [(0, 1, Q(1, 2))], [1, 3], [0, 1], True),
        ('path_hidden', 4, [(i, i+1, Q(1, 3)) for i in range(3)], [2, 0, 0, 1], [1, 2], True),
        ('star', 4, [(0, j, Q(1, 2)) for j in (1, 2, 3)], [1, 2, 1, 3], [0, 1, 2, 3], True),
        ('square', 4, [(i, (i+1) % 4, Q(1, 3)) for i in range(4)], [1]*4, list(range(4)), True),
        ('square_leaf', 5, [(i, (i+1) % 4, Q(2, 3)) for i in range(4)]+[(3, 4, Q(2, 3))], [0, 1, 0, 2, 1], [0, 2, 3], True),
        ('shared_squares', 6, [(i, j, Q(1, 3)) for i, j in [(0, 1), (1, 2), (2, 3), (3, 0), (2, 4), (4, 5), (5, 3)]], [1]*6, list(range(6)), True),
        ('disconnected_zero', 4, [(0, 1, Q(1, 2)), (1, 2, Q(0))], [1, 2, 1, 3], list(range(4)), True),
        ('unseen_source', 3, [(0, 1, Q(1, 2))], [0, 0, 1], [0, 1], True),
        ('cubic_cell', 8, [(i, i^(1 << j), Q(1, 3)) for i in range(8) for j in range(3) if i < i^(1 << j)], [1]*8, list(range(8)), False),
    ]
    examples = [check_case(*case) for case in configs]
    guard_data = guards()
    report = {'baseline': BASELINE, 'arithmetic': 'Integer spin/current sums; exact Fraction projection, conditioning and Gibbs comparisons.',
              'models': len(configs), 'counts': dict(sorted(COUNTS.items())), 'examples': examples,
              'guards': guard_data, 'all_checks_passed': True,
              'scope': 'All-size projection and screening statements use the written proofs and identified primary inputs. No critical screening gap or non-Gaussian limit is certified.',
              'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    text = json.dumps(report, indent=2, sort_keys=True)+'\n'
    if args.write_results:
        args.write_results.parent.mkdir(parents=True, exist_ok=True)
        args.write_results.write_text(text)
    else:
        print(text, end='')


if __name__ == '__main__':
    main()
