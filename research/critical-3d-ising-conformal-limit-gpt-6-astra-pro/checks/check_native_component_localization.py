"""Exact finite regressions for native marked-component localization.

Run: uv run --offline python checks/check_native_component_localization.py
Only integer/Fraction arithmetic; no current cutoff and no critical simulations.
The growing-scale theorem is proved in the accompanying mathematical note.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
import hashlib
import json
from pathlib import Path


def require(ok: bool, message: str) -> None:
    if not ok:
        raise AssertionError(message)


def subsets(mask: int):
    value = mask
    while True:
        yield value
        if not value:
            break
        value = (value - 1) & mask


def bits(mask: int):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


class Model:
    def __init__(self, n: int, edges: list[tuple[int, int]], t: list[F], w: list[F]):
        require(len(edges) == len(t) and len(w) == n, 'model dimensions')
        require(all(0 <= x < 1 for x in t) and all(x >= 0 for x in w), 'ferromagnetic source')
        self.n, self.edges, self.t, self.w = n, edges, t, w
        self.all = (1 << n) - 1
        self.spin_cache = {}
        self.parity_cache = {}

    def edge_mask(self, domain: int) -> int:
        return sum(1 << j for j, (a, b) in enumerate(self.edges)
                   if (domain >> a & 1) and (domain >> b & 1))

    def spin(self, domain: int):
        """Direct spin sums, independent of the parity oracle."""
        if domain in self.spin_cache:
            return self.spin_cache[domain]
        vertices = list(bits(domain))
        active = list(bits(self.edge_mask(domain)))
        z = v = m4 = m6 = F(0)
        correlations = [[F(0) for _ in range(self.n)] for _ in range(self.n)]
        for values in product((-1, 1), repeat=len(vertices)):
            s = dict(zip(vertices, values))
            weight = F(1)
            for j in active:
                a, b = self.edges[j]
                weight *= 1 + self.t[j] * s[a] * s[b]
            m = sum((self.w[a] * s[a] for a in vertices), F(0))
            z += weight
            v += weight * m**2
            m4 += weight * m**4
            m6 += weight * m**6
            for a in vertices:
                for b in vertices:
                    correlations[a][b] += weight * s[a] * s[b]
        ze = z / (1 << len(vertices))
        current_square = ze**2
        for j in active:
            current_square /= 1 - self.t[j]**2
        result = (ze, v/z, m4/z, m6/z,
                  [[x/z for x in row] for row in correlations], current_square)
        self.spin_cache[domain] = result
        return result

    def components(self, domain: int, occupied: int):
        parent = list(range(self.n))
        def root(a):
            while parent[a] != a:
                a = parent[a]
            return a
        for j in bits(occupied):
            a, b = self.edges[j]
            parent[root(a)] = root(b)
        groups = defaultdict(int)
        for a in bits(domain):
            groups[root(a)] |= 1 << a
        return tuple(sorted(groups.values()))

    def parity(self, domain: int):
        """Direct full-parity enumeration followed by marked-record marginalization."""
        if domain in self.parity_cache:
            return self.parity_cache[domain]
        ze, variance, _, _, _, _ = self.spin(domain)
        masses = defaultdict(F)
        even_sum = F(0)
        active = self.edge_mask(domain)
        for occupied in subsets(active):
            boundary = 0
            weight = F(1)
            for j in bits(occupied):
                a, b = self.edges[j]
                boundary ^= (1 << a) | (1 << b)
                weight *= self.t[j]
            if not weight:
                continue
            if boundary.bit_count() not in (0, 2):
                continue
            blocks = self.components(domain, occupied)
            if not boundary:
                even_sum += weight
                marks = [(a, a) for a in bits(domain) if self.w[a]]
            else:
                a, b = list(bits(boundary))
                marks = [(a, b), (b, a)] if self.w[a] * self.w[b] else []
            for a, b in marks:
                component = next(c for c in blocks if c >> a & 1)
                internal = occupied & self.edge_mask(component)
                masses[(a, b, component, internal)] += weight * self.w[a] * self.w[b]
        require(even_sum == ze, 'spin/parity partition agreement')
        if variance:
            require(sum(masses.values()) == ze * variance, 'source normalization')
            law = {record: mass/(ze*variance) for record, mass in masses.items()}
        else:
            require(not masses, 'zero-source convention')
            law = {}
        self.parity_cache[domain] = law
        return law

    def augmented(self):
        """Exact untruncated two-current component law from induced spin partitions."""
        coefficient = {0: F(0)}
        for size in range(1, self.n+1):
            for domain in range(1, self.all+1):
                if domain.bit_count() != size:
                    continue
                *_, zsq = self.spin(domain)
                variance = self.spin(domain)[1]
                mass = zsq * variance
                for c in subsets(domain):
                    if c and c != domain:
                        mass -= coefficient[c] * self.spin(domain ^ c)[5]
                require(mass >= 0, 'nonnegative connected current weight')
                coefficient[domain] = mass
        denominator = self.spin(self.all)[1] * self.spin(self.all)[5]
        law = {c: coefficient[c]*self.spin(self.all ^ c)[5]/denominator
               for c in range(1, self.all+1) if coefficient[c]}
        require(sum(law.values()) == 1, 'augmented normalization')
        return law


def total_variation(p: dict, q: dict) -> F:
    return sum((abs(p.get(a, F(0))-q.get(a, F(0))) for a in p.keys() | q.keys()), F(0))/2


def meeting(p: dict) -> F:
    clusters = defaultdict(F)
    for record, mass in p.items():
        clusters[record[2]] += mass
    return sum((x*y for a, x in clusters.items() for b, y in clusters.items() if a & b), F(0))


def check_model(name: str, model: Model):
    h = model.all
    support = sum(1 << a for a, w in enumerate(model.w) if w)
    full = model.parity(h)
    vh = model.spin(h)[1]
    theta = meeting(full)
    delta = (3*vh**2-model.spin(h)[2])/(2*vh**2)
    require(F(2,3)*delta <= theta <= delta, 'inherited native pairing bracket')
    lattice_checks = records = domains = cylinders = moment_checks = 0
    escapes = []
    for u in range(h+1):
        outside = list(bits(h ^ u))
        for j, a in enumerate(outside):
            for b in outside[j+1:]:
                lhs = model.spin(u | 1 << a)[0] * model.spin(u | 1 << b)[0]
                rhs = model.spin(u)[0] * model.spin(u | 1 << a | 1 << b)[0]
                require(lhs <= rhs, 'even-partition log-supermodularity')
                lattice_checks += 1
    for d in range(h+1):
        if d & support != support:
            continue
        lower = model.parity(d)
        alpha = model.spin(d)[1] / vh
        escape = sum((mass for record, mass in full.items() if record[2] & ~d), F(0))
        for record, mass in full.items():
            if not record[2] & ~d:
                require(mass <= alpha*lower.get(record, F(0)), 'recordwise domination')
                records += 1
        tv = total_variation(full, lower)
        require(tv == escape, 'exact marked-record TV identity')
        require(1-alpha <= escape, 'deterministic variance loss')
        # Each product law has the same one-sided domination on all-inside records.
        require(abs(meeting(full)-meeting(lower)) <= 2*escape-escape**2, 'pair meeting transport')
        epsilon = 1-alpha
        for k, slot in ((2,2), (3,3)):
            difference = (model.spin(h)[slot]-model.spin(d)[slot])/vh**k
            require(difference >= 0, 'raw even moment domain order')
            coefficient = F(k)
            for j in range(1,2*k,2):
                coefficient *= j
            for degree in range(k,9):
                df = 1
                for j in range(1,2*degree,2):
                    df *= j
                if epsilon:
                    require((difference/coefficient)**(degree-1) <= df**(k-1)*epsilon**(degree-k),
                            'Holder moment modulus')
                else:
                    require(difference == 0, 'zero-loss moment equality')
                moment_checks += 1
        escapes.append(str(escape))
        domains += 1
    # Check the component factorization independently of the full parity marginal.
    zeh = model.spin(h)[0]
    for (a, b, c, internal), probability in full.items():
        internal_weight = F(1)
        for j in bits(internal):
            internal_weight *= model.t[j]
        predicted = model.w[a]*model.w[b]*internal_weight*model.spin(h ^ c)[0]/(zeh*vh)
        require(probability == predicted, 'exact internal-record factorization')
        cylinders += 1
    return {'name': name, 'vertices': model.n, 'edges': len(model.edges),
            'variance': str(vh), 'native_records': len(full), 'theta': str(theta),
            'delta': str(delta), 'domains': domains, 'dominated_records': records,
            'factorization_checks': cylinders, 'log_supermodular_faces': lattice_checks,
            'moment_modulus_checks': moment_checks,
            'max_escape': str(max(map(F, escapes))) }


def cylinder_check(model: Model) -> int:
    """Check (16) from full parity sums versus an independent signed spin tilt."""
    active = model.edge_mask(model.all)
    selected = {0}
    if model.edges:
        selected.add(1 | (1 << (len(model.edges)-1)))
    if len(model.edges) <= 4:
        selected.add(active)
    support = [a for a, w in enumerate(model.w) if w]
    ze, variance, *_ = model.spin(model.all)
    parity_rows = []
    for occupied in subsets(active):
        boundary = 0
        weight = F(1)
        for j in bits(occupied):
            a,b = model.edges[j]
            boundary ^= (1 << a) | (1 << b)
            weight *= model.t[j]
        parity_rows.append((occupied,boundary,weight))
    spin_rows = []
    for values in product((-1,1), repeat=model.n):
        weight = F(1)
        for j,(a,b) in enumerate(model.edges):
            weight *= 1 + model.t[j]*values[a]*values[b]
        spin_rows.append((values,weight))
    spin_z = ze * (1 << model.n)
    checks = 0
    for observed in selected:
        for pattern in subsets(observed):
            pattern_boundary = 0
            pattern_weight = F(1)
            for j in bits(pattern):
                a,b=model.edges[j]
                pattern_boundary ^= (1 << a) | (1 << b)
                pattern_weight *= model.t[j]
            for a in support:
                for b in support:
                    source = (1 << a) ^ (1 << b)
                    lhs = model.w[a]*model.w[b]*sum(
                        (weight for occupied,boundary,weight in parity_rows
                         if boundary == source and occupied & observed == pattern), F(0))/(ze*variance)
                    numerator = F(0)
                    for values,weight in spin_rows:
                        signed_tilt = F(1)
                        for x in bits(source ^ pattern_boundary):
                            signed_tilt *= values[x]
                        # cosh(K) exp(-K sigma_e) = (1-t sigma_e)/(1-t^2).
                        for j in bits(observed):
                            x,y=model.edges[j]
                            signed_tilt *= (1-model.t[j]*values[x]*values[y])/(1-model.t[j]**2)
                        numerator += weight*signed_tilt
                    rhs = model.w[a]*model.w[b]*pattern_weight*numerator/(variance*spin_z)
                    require(lhs == rhs, 'local parity cylinder from spin tilt')
                    checks += 1
    return checks


def reflection_check(name: str, model: Model, half: int, reflection: list[int]):
    q = model.augmented()
    v = model.spin(model.all)[1]
    g = model.spin(model.all)[4]
    boundary = sum(1 << a for a in range(model.n) if reflection[a] == a)
    # All source weights must be strictly on the selected half.
    require(all(not w or half >> a & 1 for a, w in enumerate(model.w)), 'reflected source support')
    for j, (a, b) in enumerate(model.edges):
        reflected = {reflection[a], reflection[b]}
        match = [k for k, e in enumerate(model.edges) if set(e) == reflected]
        require(len(match) == 1 and model.t[match[0]] == model.t[j], 'reflection invariant graph')
    hit = v*sum((mass for c, mass in q.items() if c & boundary), F(0))
    image = sum((model.w[a]*model.w[b]*g[a][reflection[b]]
                 for a in range(model.n) for b in range(model.n)), F(0))
    native_hit = sum((mass for record, mass in model.parity(model.all).items()
                      if record[2] & boundary), F(0))
    require(v*native_hit <= hit, 'native versus augmented hitting')
    require(hit <= 2*image-image**2/v <= 2*image, 'reflected-current screen')
    return {'name': name, 'augmented_hitting_mass': str(hit),
            'reflected_covariance': str(image), 'native_hitting_probability': str(native_hit)}


def run():
    cycle4 = [(0,1),(1,2),(2,3),(3,0)]
    cube = [(x, x ^ (1 << j)) for x in range(8) for j in range(3) if not x >> j & 1]
    fixtures = [
        ('single', Model(1, [], [], [F(1)])),
        ('edge', Model(2, [(0,1)], [F(1,2)], [F(1),F(0)])),
        ('weighted_path', Model(5, [(j,j+1) for j in range(4)],
                                [F(1,3),F(1,2),F(2,3),F(1,4)], [F(0),F(1),F(2),F(0),F(0)])),
        ('cycle_opposite', Model(4, cycle4, [F(1,2)]*4, [F(1),F(0),F(1),F(0)])),
        ('chorded_cycle', Model(4, cycle4+[(0,2)], [F(1,2)]*4+[F(1,3)],
                                 [F(1),F(0),F(2),F(0)])),
        ('zero_disconnected', Model(5, [(0,1),(1,2),(2,3),(3,4)],
                                    [F(1,2),F(0),F(1,3),F(0)], [F(1),F(0),F(2),F(0),F(0)])),
        ('cubic_cell', Model(8, cube, [F(1,3)]*12,
                            [F(1),F(0),F(0),F(0),F(0),F(0),F(0),F(2)])),
    ]
    rows = [check_model(name, model) for name, model in fixtures]
    for row, (_, model) in zip(rows, fixtures):
        row['local_cylinder_checks'] = cylinder_check(model)
    reflections = [
        reflection_check('path_five', Model(5, [(j,j+1) for j in range(4)],
                                           [F(1,3),F(1,2),F(1,2),F(1,3)],
                                           [F(1),F(2),F(0),F(0),F(0)]), 3, [4,3,2,1,0]),
        reflection_check('cycle_six', Model(6, [(j,(j+1)%6) for j in range(6)],
                                           [F(1,3)]*6, [F(0),F(1),F(2),F(0),F(0),F(0)]),
                         (1 << 1)|(1 << 2), [0,5,4,3,2,1]),
        reflection_check('ladder_six', Model(6, [(0,1),(2,3),(4,5),(0,2),(1,3),(2,4),(3,5)],
                                            [F(1,3)]*7, [F(1),F(2),F(0),F(0),F(0),F(0)]),
                         3, [4,5,2,3,0,1]),
    ]
    geometry_checks = 0
    for n in range(1,65):
        require((4*n+1)**3*16 <= 2000*n**3, 'source row-volume constant')
        for r in range(2*n,8*n+1):
            s = 2*(r-n)
            require((2*(s//3)+1)**3*27 >= s**3, 'MMS axial averaging volume')
            require(F(12*27*2000*n, s) == F(324000*n, r-n), 'escape constant')
            geometry_checks += 1
    # A repeated-label guard: dropping singleton marks changes the distribution.
    edge = fixtures[1][1]
    edge_law = edge.parity(edge.all)
    require(all(a == b == 0 for a,b,_,_ in edge_law), 'repeated source mark retained')
    require(any(c == 1 for _,_,c,_ in edge_law), 'marked singleton retained')
    # A fixed-endpoint-only record is a different law; no such simplification is used.
    return {'status':'passed',
            'scope':'Finite exact regression only. Infinite critical localization rests on the written proof and cited inputs.',
            'models':rows, 'reflection_models':reflections,
            'geometry_checks':geometry_checks,
            'totals':{key:sum(row[key] for row in rows) for key in
                      ('domains','dominated_records','factorization_checks','log_supermodular_faces','moment_modulus_checks','local_cylinder_checks')},
            'guards':['Repeated marks and singletons retained','Zero couplings and disconnected graphs',
                      'Own free-box source normalization retained','No current truncation or fitted critical parameter'],
            'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}


if __name__ == '__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--output', type=Path)
    args=parser.parse_args()
    result=run()
    text=json.dumps(result, ensure_ascii=False, indent=2)+'\n'
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(text)
    print(text)
