"""Exact finite checks of the symmetry-closed thermal bootstrap.

Run locally with uv run --offline python checks/check_transitive_thermal_bootstrap.py.
Only rational arithmetic is used for acceptance. Artificial small-defect barrier
parameters test scalar algebra; they are NOT claimed to be realizable Ising data.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from math import isqrt
from pathlib import Path

BASELINE = 'f57a58ac24f670a63f996590aa20a54253c26e5e'
COUNTS: dict[str, int] = defaultdict(int)


def require(ok: bool, message: str) -> None:
    if not ok:
        raise AssertionError(message)


def root_interval(x: Q, degree: int = 2, digits: int = 24):
    require(x >= 0 and degree in (2, 4), 'radical domain')
    scale = 10**digits
    val = x.numerator * scale**degree // x.denominator
    r = isqrt(val) if degree == 2 else isqrt(isqrt(val))
    while (r+1)**degree <= val:
        r += 1
    lo, hi = Q(r, scale), Q(r+1, scale)
    require(lo**degree <= x < hi**degree, 'radical enclosure')
    return lo, hi


def exp_interval(x: Q):
    require(x >= 0, 'nonnegative exponential argument')
    if not x:
        return Q(1), Q(1)
    y = x
    squarings = 0
    while y > Q(1, 2):
        y /= 2
        squarings += 1
    term = Q(1)
    total = Q(1)
    order = 64
    for j in range(1, order+1):
        term *= y/j
        total += term
    first = term*y/(order+1)
    tail = first/(1-y/(order+2))
    lo, hi = total, total+tail
    for _ in range(squarings):
        lo *= lo
        hi *= hi
    return lo, hi


def atanh_interval(x: Q):
    require(0 <= x < 1, 'atanh domain')
    total = Q(0)
    terms = 36
    for j in range(terms):
        total += x**(2*j+1)/Q(2*j+1)
    tail = x**(2*terms+1)/(Q(2*terms+1)*(1-x*x))
    return total, total+tail


def mm(a, b):
    return [[sum((a[i][k]*b[k][j] for k in range(len(b))), Q(0))
             for j in range(len(b[0]))] for i in range(len(a))]


@lru_cache(None)
def even_partitions(items):
    if not items:
        return ((),)
    first, rest = items[0], items[1:]
    out = []
    for size in range(1, len(rest)+1, 2):
        for chosen in itertools.combinations(rest, size):
            block = (first,)+chosen
            left = tuple(i for i in rest if i not in chosen)
            for others in even_partitions(left):
                out.append((block,)+others)
    return tuple(out)


class Spin:
    def __init__(self, n, edges):
        self.n = n
        self.edges = tuple(edges)
        self.rows = []
        for signs in itertools.product((-1, 1), repeat=n):
            mass = 1
            for i, j, t in edges:
                mass *= t.denominator+t.numerator*signs[i]*signs[j]
            self.rows.append((signs, mass, sum(signs)))
        self.z = sum(p for _, p, _ in self.rows)
        self.g = [[self.moment(0, (i, j)) for j in range(n)] for i in range(n)]
        COUNTS['spin_configurations'] += len(self.rows)

    @lru_cache(None)
    def moment(self, power, labels=()):
        out = Q(0)
        for s, mass, magnet in self.rows:
            val = magnet**power
            for i in labels:
                val *= s[i]
            out += mass*val
        return out/self.z

    def cumulant(self, variables):
        # None labels one copy of the unnormalized total magnetization.
        result = Q(0)
        for parts in even_partitions(tuple(range(len(variables)))):
            value = Q(1)
            for block in parts:
                selected = [variables[i] for i in block]
                power = selected.count(None)
                labels = tuple(sorted(x for x in selected if x is not None))
                value *= self.moment(power, labels)
            fac = 1
            for j in range(1, len(parts)):
                fac *= j
            result += (-1)**(len(parts)-1)*fac*value
        COUNTS['independent_even_partition_cumulants'] += 1
        return result

    def source_data(self, chi0):
        norm = self.n*chi0
        v = self.moment(2)/norm
        defect = 3*v*v-self.moment(4)/norm**2
        row_chi = list(map(sum, self.g))
        row_b = [sum(x*x for x in row) for row in self.g]
        require(len(set(row_chi)) == len(set(row_b)) == 1, 'exact transitive rows')
        require(row_chi[0]/chi0 == v, 'fixed source normalization')
        require(defect > 0, 'nonzero finite positive-source defect')
        COUNTS['symmetry_closures'] += 3
        return v, defect, row_b[0]

    def signed_variance(self, z, chi0):
        return sum((z[i]*z[j]*self.g[i][j] for i in range(self.n)
                    for j in range(self.n)), Q(0))/(self.n*chi0)


def shifted(edges, tau, signs=None):
    out = []
    for e, (i, j, base) in enumerate(edges):
        q = tau if signs is None else tau*signs[e]
        new = (base+q)/(1+base*q)
        require(0 <= new < 1, 'actual finite ferromagnetic endpoint')
        out.append((i, j, new))
    return out


def derivative_checks(model, chi0, degree, amplitude):
    n = model.n
    v, defect, bubble = model.source_data(chi0)
    norm = n*chi0
    energy_mean = sum(model.g[i][j] for i, j, _ in model.edges)
    m2_energy = sum(model.moment(2, (i, j)) for i, j, _ in model.edges)
    m4_energy = sum(model.moment(4, (i, j)) for i, j, _ in model.edges)
    vdot = (m2_energy-model.moment(2)*energy_mean)/(chi0*norm)
    ddot = 6*v*vdot-(m4_energy-model.moment(4)*energy_mean)/(chi0*norm**2)
    sixth = sum((model.cumulant((None, None, None, None, i, j))
                 for i, j, _ in model.edges), Q(0))/(chi0*norm**2)
    require(sixth >= 0, 'sixth sign: finite regression of external input')
    require(ddot == 4*degree*v*defect-sixth, 'exact scalar fourth derivative')
    require(0 <= ddot <= 4*degree*v*defect, 'defect differential sandwich')
    gdot = [[(sum(model.moment(0, tuple(sorted((i, j, a, b))))
                  for a, b, _ in model.edges)-model.g[i][j]*energy_mean)/chi0
             for j in range(n)] for i in range(n)]
    bdot = 2*sum((model.g[i][j]*gdot[i][j]
                 for i in range(n) for j in range(n)), Q(0))/n
    g3 = mm(mm(model.g, model.g), model.g)
    trace_bound = 4*sum((g3[i][j] for i, j, _ in model.edges), Q(0))/(n*chi0)
    require(0 <= bdot <= trace_bound <= 2*degree*v*bubble,
            'bubble trace differential comparison')
    H = [[Q(0)]*n for _ in range(n)]
    for i, j, _ in model.edges:
        H[i][j] = H[j][i] = 1/chi0
    riccati = mm(mm(model.g, H), model.g)
    for i in range(n):
        for j in range(n):
            require(0 <= gdot[i][j] <= riccati[i][j], 'entrywise differential majorant')
            COUNTS['entrywise_covariance_derivative_checks'] += 1
    m0 = chi0**2/n
    residual = vdot-defect/(amplitude*m0*v*v)
    require(residual <= 0 or residual*residual <= 16*degree**2*bubble*defect/m0,
            'closed sparse response differential bound')
    COUNTS['scalar_differential_checks'] += 5
    return vdot, ddot, bdot


def barrier_interval(defect0, bubble0, m0, degree, amplitude, radius, elapsed):
    alpha = defect0/(amplitude*m0)
    beta0, beta1 = root_interval(bubble0*defect0/m0)
    beta0 *= 4*degree
    beta1 *= 4*degree
    e4 = exp_interval(4*degree*radius*elapsed)
    e3 = exp_interval(3*degree*radius*elapsed)
    lo = alpha*(e4[0]-1)/(4*degree*radius)+beta0*(e3[0]-1)/(3*degree*radius)
    hi = alpha*(e4[1]-1)/(4*degree*radius)+beta1*(e3[1]-1)/(3*degree*radius)
    return lo, hi


def analyze(name, n, edges):
    degrees = [sum(i in (a, b) for a, b, _ in edges) for i in range(n)]
    require(len(set(degrees)) == 1 and degrees[0] > 0, 'regular nonempty graph')
    degree = degrees[0]
    original = Spin(n, edges)
    chi0 = sum(original.g[0])
    amplitude = min(t for _, _, t in edges)/2  # tanh(K)/2 < K.
    v0, defect0, bubble0 = original.source_data(chi0)
    require(v0 == 1, 'original source has variance one')
    require(defect0 >= Q(2)/(n*chi0**2) and 1 <= chi0 <= n,
            'finite log-to-lattice admissibility input')
    m0 = chi0**2/n
    H = [[Q(0)]*n for _ in range(n)]
    for i, j, _ in edges:
        H[i][j] = H[j][i] = 1/chi0
    require(set(map(sum, mm(original.g, H))) == {Q(degree)}, 'old pole has rho=d')
    COUNTS['normalization_and_pole_checks'] += 3
    derivative_checks(original, chi0, degree, amplitude)
    records = []
    for tau in (Q(1, 4000), Q(1, 1000), Q(1, 200)):
        high = Spin(n, shifted(edges, tau))
        low = Spin(n, shifted(edges, -tau))
        vp, dp, bp = high.source_data(chi0)
        vm, dm, bm = low.source_data(chi0)
        derivative_checks(high, chi0, degree, amplitude)
        require(vm <= 1 <= vp and dm <= defect0 <= dp and bm <= bubble0 <= bp,
                'actual monotone endpoint data')
        elapsed = chi0*atanh_interval(tau)[1]
        radius = Q(2)
        est0, est1 = barrier_interval(defect0, bubble0, m0, degree,
                                      amplitude, radius, elapsed)
        certified = est1 < radius-1
        if certified:
            # Accept using a LOWER enclosure of each asserted upper bound.
            require(vp-1 <= est0, 'finite first-crossing variance certificate')
            require(dp <= defect0*exp_interval(4*degree*radius*elapsed)[0],
                    'finite accumulated defect certificate')
            require(bp <= bubble0*exp_interval(2*degree*radius*elapsed)[0],
                    'finite accumulated bubble certificate')
            COUNTS['finite_barrier_certificates'] += 3
        # The previous complete-weakening bound, in the present normalization.
        loss_lo = (2*elapsed*root_interval(degree*defect0/(amplitude*m0))[0]
                   +2*degree*elapsed*root_interval(bubble0/m0)[0]
                   *root_interval(defect0, 4)[0])
        require(1-vm <= loss_lo, 'actual lower endpoint versus weakening budget')
        COUNTS['lower_endpoint_certificates'] += 1
        patterns = [[Q(1) if e % 2 else Q(-1) for e in range(len(edges))],
                    [Q((e % 3)-1, 2) for e in range(len(edges))]]
        for pattern in patterns:
            middle = Spin(n, shifted(edges, tau, pattern))
            vz = middle.moment(2)/(n*chi0)
            dz = 3*vz*vz-middle.moment(4)/(n*chi0)**2
            require(vm <= vz <= vp and dm <= dz <= dp, 'all-sign raw sandwich')
            for i in range(n):
                for j in range(n):
                    require(low.g[i][j] <= middle.g[i][j] <= high.g[i][j],
                            'mixed-pattern entrywise sandwich')
                    COUNTS['mixed_pattern_covariance_checks'] += 1
            probes = [[Q(1)]*n, [Q((-1)**i) for i in range(n)],
                      [Q((i % 3)-1) for i in range(n)]]
            for probe in probes:
                change = abs(middle.signed_variance(probe, chi0)
                             -original.signed_variance(probe, chi0))
                require(change <= vp-vm, 'signed-probe absolute variance width')
                COUNTS['signed_probe_width_checks'] += 1
            if certified:
                require(abs(vz-1) <= est0+loss_lo, 'finite signed interval certificate')
                COUNTS['finite_signed_window_certificates'] += 1
        records.append({'tanh_increment': str(tau), 'barrier_passed': certified,
                        'variance_increase': str(vp-1), 'raw_defect': str(dp)})
    return {'model': name, 'n': n, 'degree': degree, 'chi0': str(chi0),
            'D0': str(defect0), 'B0': str(bubble0), 'm0': str(m0), 'increments': records}


def cycle_edges(n, t):
    return [(i, (i+1) % n, t) for i in range(n)]


def independent_cycle_checks():
    for n in (3, 4, 5, 6, 8):
        for t in (Q(1, 4), Q(2, 3)):
            spin = Spin(n, cycle_edges(n, t))
            row = [(t**r+t**(n-r))/(1+t**n) for r in range(n)]
            chi = (1+t)/(1-t)*(1-t**n)/(1+t**n)
            require(spin.g[0] == row and sum(row) == chi, 'independent two-path cycle expansion')
            require(sum(x*x for x in row) == spin.source_data(chi)[2], 'cycle bubble')
            COUNTS['independent_cycle_formulas'] += 2


def scalar_window_checks():
    data = []
    for power in (8, 16, 32, 64):
        defect = Q(1, 10**power)
        degree, amplitude, radius = 6, Q(1, 10), Q(2)
        elapsed = Q(power, 100)
        lo, hi = barrier_interval(defect, Q(1), Q(1), degree,
                                  amplitude, radius, elapsed)
        require(0 < lo <= hi < radius-1, 'small-defect abstract barrier certificate')
        data.append({'D0': str(defect), 'T': str(elapsed),
                     'past_old_pole': elapsed > Q(1, degree),
                     'scope': 'Scalar comparison parameters only; no Ising realization asserted.'})
        COUNTS['abstract_logarithmic_barrier_checks'] += 1
    d = Q(6); gamma = 1/(12*d); r = Q(3, 2)
    require(6*d*r*gamma < 1, 'first bootstrap closes')
    require(Q(1, 2)-3*d*gamma == Q(1, 4), 'variance power after second pass')
    require(1-4*d*gamma == Q(2, 3), 'defect power after second pass')
    require(2*d*gamma == Q(1, 6), 'bubble power')
    COUNTS['logarithmic_exponent_identities'] += 4
    path = Spin(3, [(0, 1, Q(1, 2)), (1, 2, Q(1, 2))])
    rows = list(map(sum, path.g))
    require(rows == [Q(7, 4), Q(2), Q(7, 4)], 'free-path symmetry obstruction')
    COUNTS['free_boundary_scope_guards'] += 1
    return data


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--write-results', type=Path)
    args = parser.parse_args()
    models = [
        ('edge', 2, [(0, 1, Q(1, 2))]),
        ('triangle', 3, cycle_edges(3, Q(1, 3))),
        ('square', 4, cycle_edges(4, Q(1, 3))),
        ('cycle5', 5, cycle_edges(5, Q(2, 5))),
        ('cycle6', 6, cycle_edges(6, Q(1, 4))),
        ('complete4', 4, [(i, j, Q(1, 5)) for i in range(4) for j in range(i+1, 4)]),
        ('bipartite33', 6, [(i, j, Q(1, 5)) for i in range(3) for j in range(3, 6)]),
        ('cube', 8, [(i, i ^ (1 << bit), Q(1, 4)) for i in range(8)
                     for bit in range(3) if i < (i ^ (1 << bit))]),
        ('anisotropic_cube', 8, [(i, i ^ (1 << bit), Q(1, bit+4)) for i in range(8)
                                 for bit in range(3) if i < (i ^ (1 << bit))]),
        ('identical_disconnected_edges', 4, [(0, 1, Q(1, 2)), (2, 3, Q(1, 2))]),
    ]
    examples = [analyze(*model) for model in models]
    independent_cycle_checks()
    abstract = scalar_window_checks()
    endpoint_digest = hashlib.sha256(json.dumps(examples, sort_keys=True).encode()).hexdigest()
    summary = [{key: value for key, value in item.items() if key != 'increments'}
               | {'certified_increments': sum(row['barrier_passed'] for row in item['increments'])}
               for item in examples]
    report = {'baseline': BASELINE, 'all_checks_passed': True, 'models': len(models),
              'arithmetic': 'Integer/Fraction spin laws, independent even partitions, rational exponential and radical enclosures.',
              'counts': dict(sorted(COUNTS.items())), 'examples': summary,
              'exact_endpoint_results_sha256': endpoint_digest,
              'abstract_parameter_checks': abstract,
              'scope': 'Finite symmetry-closed identities and bootstrap certificates. No realizable small-defect critical torus sequence, free-box extension, or conformal limit is certified.',
              'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    text = json.dumps(report, indent=2, sort_keys=True)+'\n'
    if args.write_results:
        args.write_results.parent.mkdir(parents=True, exist_ok=True)
        args.write_results.write_text(text)
    print(text)


if __name__ == '__main__':
    main()
