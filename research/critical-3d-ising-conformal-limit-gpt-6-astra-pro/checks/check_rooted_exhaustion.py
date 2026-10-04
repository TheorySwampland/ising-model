"""Exact finite regression for critical rooted-geometry exhaustion.

The critical no-percolation/continuity theorem is an attributed analytic input.
These Integer/Fraction checks do not certify that theorem or a source-scale limit.
Run locally: uv run --offline python checks/check_rooted_exhaustion.py
"""
from __future__ import annotations

from collections import Counter, defaultdict, deque
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from pathlib import Path
import hashlib
import json

COUNTS: Counter[str] = Counter()


def need(ok: bool, label: str) -> None:
    if not ok:
        raise AssertionError(label)
    COUNTS[label] += 1


def prod(xs):
    y = F(1)
    for x in xs:
        y *= x
    return y


class Model:
    def __init__(self, name: str, vertices, edges, weights):
        self.name = name
        self.vertices = tuple(sorted(vertices))
        self.edges = tuple((min(i, j), max(i, j), F(t)) for i, j, t in edges)
        self.weights = {i: F(weights.get(i, 0)) for i in self.vertices}
        self.source = tuple(i for i in self.vertices if self.weights[i])
        if not self.source or any(w < 0 for w in self.weights.values()):
            raise ValueError('nonzero nonnegative source required')
        if any(not 0 < t < 1 for _, _, t in self.edges):
            raise ValueError('positive finite edge coupling required')
        raw = []
        for signs in product((-1, 1), repeat=len(self.vertices)):
            s = dict(zip(self.vertices, signs))
            wt = prod(t.denominator + t.numerator * s[i] * s[j] for i, j, t in self.edges)
            raw.append((s, wt))
        z = sum(wt for _, wt in raw)
        self.spins = [(s, wt / z) for s, wt in raw]
        COUNTS['direct_spin_configurations'] += len(raw)
        self.M = [(sum(self.weights[i] * s[i] for i in self.vertices), p) for s, p in self.spins]
        self.V = sum(p * x * x for x, p in self.M)
        self.D4 = 3 * self.V**2 - sum(p * x**4 for x, p in self.M)
        self.parities = []
        for mask in range(1 << len(self.edges)):
            boundary = 0
            wt = F(1)
            for k, (i, j, t) in enumerate(self.edges):
                if mask >> k & 1:
                    boundary ^= (1 << i) ^ (1 << j)
                    wt *= t
            self.parities.append((mask, boundary, wt))
        self.zloop = sum(p for _, b, p in self.parities if b == 0)
        self.marked = {}
        for a, b in product(self.source, repeat=2):
            for mask, boundary, p in self.parities:
                if boundary == ((1 << a) ^ (1 << b)):
                    self.marked[(a, b, mask)] = self.weights[a] * self.weights[b] * p / (self.V * self.zloop)
        need(sum(self.marked.values()) == 1, 'marked_normalization')

    @lru_cache(None)
    def moment(self, labels):
        odd = {x for x, n in Counter(labels).items() if n % 2}
        return sum(p * prod(s[x] for x in odd) for s, p in self.spins)

    def G(self, a, b):
        return self.moment(tuple(sorted((a, b))))

    def potential(self, a):
        return sum(self.weights[b] * self.G(a, b) for b in self.source)

    def induced(self, vertices, name=None):
        vs = set(vertices)
        return Model(name or self.name + '_induced', vs,
                     [(i, j, t) for i, j, t in self.edges if i in vs and j in vs], self.weights)


def tv(p, q):
    return sum(abs(p.get(k, 0) - q.get(k, 0)) for k in p.keys() | q.keys()) / 2


def marginal(model, vertices):
    vs = sorted(vertices)
    out = defaultdict(F)
    for s, p in model.spins:
        out[tuple(s[x] for x in vs)] += p
    return dict(out)


def marked_cylinder(model, selected_edges):
    index = {(i, j): k for k, (i, j, _) in enumerate(model.edges)}
    keys = [index[e] for e in selected_edges]
    out = defaultdict(F)
    for (a, b, mask), p in model.marked.items():
        pattern = sum(((mask >> k) & 1) << j for j, k in enumerate(keys))
        out[(a, b, pattern)] += p
    return dict(out)


def path_mask(model, a, b):
    if a == b:
        return 0
    queue = deque([a])
    prev = {a: None}
    while queue:
        x = queue.popleft()
        for k, (i, j, _) in enumerate(model.edges):
            y = j if i == x else i if j == x else None
            if y is not None and y not in prev:
                prev[y] = (x, k)
                queue.append(y)
    if b not in prev:
        return None
    mask, x = 0, b
    while x != a:
        x, k = prev[x]
        mask ^= 1 << k
    return mask


def check_fourier_and_toggle(model):
    f_edges = [(i, j) for i, j, _ in model.edges[:min(4, len(model.edges))]]
    cyl = marked_cylinder(model, f_edges)
    edge_map = {(i, j): t for i, j, t in model.edges}
    for a, b in product(model.source, repeat=2):
        chars = []
        for tm in range(1 << len(f_edges)):
            lhs = sum(p * (-1)**((pattern & tm).bit_count())
                      for (aa, bb, pattern), p in cyl.items() if aa == a and bb == b)
            rhs = F(0)
            for spin, p in model.spins:
                tilt = prod(((1 - edge_map[e]) / (1 + edge_map[e]))**(spin[e[0]] * spin[e[1]])
                            for k, e in enumerate(f_edges) if tm >> k & 1)
                rhs += p * spin[a] * spin[b] * tilt
            rhs *= model.weights[a] * model.weights[b] / model.V
            need(lhs == rhs, 'spin_parity_fourier_identities')
            chars.append(rhs)
        for pattern in range(1 << len(f_edges)):
            inversion = sum(chars[tm] * (-1)**((tm & pattern).bit_count())
                            for tm in range(len(chars))) / len(chars)
            need(inversion == cyl.get((a, b, pattern), 0), 'full_marked_fourier_inversions')
        gamma = path_mask(model, a, b)
        if gamma is None:
            need(model.G(a, b) == 0, 'disconnected_source_guard')
            continue
        toggled = defaultdict(F)
        normalization = F(0)
        for xi, boundary, p in model.parities:
            if boundary:
                continue
            factor = prod(t**(1 - 2 * ((xi >> k) & 1)) for k, (_, _, t) in enumerate(model.edges) if gamma >> k & 1)
            normalization += p * factor / model.zloop
            toggled[xi ^ gamma] += p * factor / (model.zloop * model.G(a, b))
        need(normalization == model.G(a, b), 'path_density_normalizers')
        for eta, boundary, p in model.parities:
            target = p / (model.zloop * model.G(a, b)) if boundary == ((1 << a) ^ (1 << b)) else F(0)
            need(toggled.get(eta, 0) == target, 'full_sourced_path_toggle_laws')


def components(model, union, domain):
    domain = set(domain)
    par = {i: i for i in domain}
    def root(i):
        while par[i] != i:
            i = par[i]
        return i
    for k, (i, j, _) in enumerate(model.edges):
        if i in domain and j in domain and union >> k & 1:
            ri, rj = root(i), root(j)
            par[ri] = rj
    groups = defaultdict(set)
    for i in domain:
        groups[root(i)].add(i)
    return {i: frozenset(groups[root(i)]) for i in domain}


def psi(model, union, a, c, obs, domain):
    cmp = components(model, union, domain)
    A, C = cmp[a], cmp[c]
    if A == C:
        return F(0)
    direct, left, right = [], defaultdict(list), defaultdict(list)
    for k in obs:
        i, j, t = model.edges[k]
        if i not in cmp or j not in cmp or union >> k & 1:
            continue
        I, J = cmp[i], cmp[j]
        p = t * t
        if (I == A and J == C) or (I == C and J == A):
            direct.append(p)
        elif I == A and J != A:
            left[J].append(p)
        elif J == A and I != A:
            left[I].append(p)
        elif I == C and J != C:
            right[J].append(p)
        elif J == C and I != C:
            right[I].append(p)
    rates = direct[:]
    for B in left.keys() & right.keys():
        if B not in (A, C):
            rates += [p * q for p, q in zip(left[B], right[B])]
    return 1 - prod(1 - p for p in rates)


def trapping(model, union, seeds, domain):
    domain = set(domain)
    cmp = components(model, union, domain)
    boundary = {i for i, j, _ in model.edges if i in domain and j not in domain}
    boundary |= {j for i, j, _ in model.edges if j in domain and i not in domain}
    return all(not (cmp[s] & boundary) for s in seeds)


def check_envelopes(model):
    if not model.edges:
        return
    obs = [len(model.edges) // 2]
    seeds = set(model.source)
    for k in obs:
        seeds.update(model.edges[k][:2])
    domains = [set(seeds)]
    while domains[-1] != set(model.vertices):
        expanded = set(domains[-1])
        for i, j, _ in model.edges:
            if i in domains[-1] or j in domains[-1]:
                expanded.update((i, j))
        if expanded == domains[-1]:
            expanded = set(model.vertices)
        domains.append(expanded)
    # Every union mask is checked; source feasibility is not needed for trapping.
    for union in range(1 << len(model.edges)):
        for a, c in product(model.source, repeat=2):
            full = psi(model, union, a, c, obs, model.vertices)
            lo_prev, hi_prev = F(0), F(1)
            for domain in domains:
                event = trapping(model, union, seeds, domain)
                local = psi(model, union, a, c, obs, domain)
                lo, hi = (local, local) if event else (F(0), F(1))
                need(lo_prev <= lo <= full <= hi <= hi_prev, 'nested_trapping_envelopes')
                lo_prev, hi_prev = lo, hi
            need(lo_prev == hi_prev == full, 'terminal_trapping_equalities')


def check_leakage(model):
    w, V = model.weights, model.V
    pi = {i: w[i] * model.potential(i) / V for i in model.source}
    need(sum(pi.values()) == 1, 'endpoint_marginal_normalizers')
    values = []
    for radius in (F(1, 2), F(3, 2), F(5, 2)):
        B = sum(pi[i] * pi[j] for i in pi for j in pi if abs(i-j) < radius)
        A = sum(w[i] * w[j] * model.G(i, j) / V for i in pi for j in pi if abs(i-j) < radius)
        defect, kept, excluded = F(0), F(0), F(0)
        for a, b, c, d in product(model.source, repeat=4):
            q = (model.G(a,b)*model.G(c,d) + model.G(a,c)*model.G(b,d)
                 + model.G(a,d)*model.G(b,c) - model.moment(tuple(sorted((a,b,c,d))))) / 2
            need(0 <= q <= model.G(a,c)*model.G(b,d), 'cross_pair_fourth_bounds')
            weight = w[a]*w[b]*w[c]*w[d]/V**2
            labels = (a,b,c,d)
            separated = all(abs(labels[i]-labels[j]) >= radius for i in range(4) for j in range(i))
            defect += weight*q
            if separated:
                kept += weight*q
            else:
                excluded += weight*model.G(a,b)*model.G(c,d)
        need(defect == model.D4/(2*V**2), 'defect_contractions')
        need(0 <= defect-kept <= min(defect,6*B,2*A+4*B), 'six_pair_defect_leakage')
        need(excluded <= 2*A+4*B, 'old_endpoint_probability_bound')
        values.append({'radius':str(radius),'defect':str(defect),'kept':str(kept),'B':str(B),'excluded_probability':str(excluded)})
    return values


def plus_marginal(ambient, inner):
    inner = set(inner)
    law = []
    for signs in product((-1,1), repeat=len(inner)):
        s = dict(zip(sorted(inner), signs))
        factor = F(1)
        for i,j,t in ambient.edges:
            if i in inner or j in inner:
                x = s.get(i,1)*s.get(j,1)
                factor *= t.denominator+t.numerator*x
        law.append((s,factor))
    z = sum(p for _,p in law)
    return {i:sum(p*s[i] for s,p in law)/z for i in inner}


def check_finite_boundary():
    rows = []
    cases = []
    for n, t in ((7,F(1,4)), (9,F(1,3)), (10,F(1,5))):
        c = n//2
        large = Model('boundary_path_'+str(n), range(n),
                      [(i,i+1,t) for i in range(n-1)], {c-1:1,c+1:2})
        for margin in (1,2):
            inner = set(range(max(0,c-margin),min(n,c+margin+1)))
            cases.append((large,inner,[(c-1,c),(c,c+1)]))
    for n in (4,5,6,7):
        t = F(1,2) if n % 2 == 0 else F(1,3)
        large = Model('boundary_cycle_'+str(n), range(n),
                      [(i,i+1,t) for i in range(n-1)] + [(0,n-1,t)], {0:1,2:2})
        cases.append((large,set(range(n-1)),[(0,1),(1,2)]))
    for large, inner, chosen in cases:
        Q = set(large.source) | {i for e in chosen for i in e}
        if not Q <= inner or len(inner) == len(large.vertices):
            continue
        small = large.induced(inner)
        eps = tv(marginal(small,Q),marginal(large,Q))
        mp = plus_marginal(large,inner)
        need(eps <= sum(mp[x] for x in Q), 'plus_boundary_spin_tv_bounds')
        p, q = marked_cylinder(small,chosen),marked_cylinder(large,chosen)
        edge_t = {(i,j):t for i,j,t in large.edges}
        A_F = prod(1+(1+edge_t[e])/(1-edge_t[e]) for e in chosen)
        W = sum(small.weights.values())
        cost = W**2/small.V*(A_F+1)*eps
        single = tv(p,q)
        need(single <= cost, 'marked_cylinder_tv_bounds')
        pp = {(a,b):x*y for a,x in p.items() for b,y in p.items()}
        qq = {(a,b):x*y for a,x in q.items() for b,y in q.items()}
        need(tv(pp,qq) <= 2*single <= 2*cost, 'twin_cylinder_tv_bounds')
        if eps:
            need(single > 0, 'nonzero_boundary_effect_examples')
        rows.append({'model':large.name,'inner_size':len(inner),'spin_tv':str(eps),
                     'single_marked_tv':str(single),'comparison_cost':str(cost),
                     'sum_plus_magnetizations':str(sum(mp[x] for x in Q))})
    # Directly check a boundary certificate against a larger finite reference.
    # Not an infinite-volume computation: exact expectations under both models.
    large = Model('bracket_cycle6',range(6),[(i,i+1,F(1,2)) for i in range(5)]
                  + [(0,5,F(1,2))],{1:1,3:1})
    observation = [(2,3)]
    seeds = {1,2,3}
    target_obs = [next(k for k,(i,j,_) in enumerate(large.edges) if (i,j)==observation[0])]
    target = F(0)
    for (a,b,u),p in large.marked.items():
        for (c,d,v),q in large.marked.items():
            target += p*q*psi(large,u|v,a,c,target_obs,large.vertices)
    for outer in ({0,1,2,3,4},set(range(6))):
        model = large.induced(outer)
        obs = [next(k for k,(i,j,_) in enumerate(model.edges) if (i,j)==observation[0])]
        for local in ({1,2,3},{0,1,2,3,4}):
            if not local <= outer:
                continue
            F_local = [(i,j) for i,j,t in large.edges if i in local and j in local]
            Q = set(model.source) | {i for e in F_local for i in e}
            eps = tv(marginal(model,Q),marginal(large,Q))
            A_F = prod(1+(1+t)/(1-t) for i,j,t in large.edges if (i,j) in F_local)
            error = min(F(1),2*sum(model.weights.values())**2/model.V*(A_F+1)*eps)
            a_value, b_value = F(0),F(0)
            for (a,b,u),p in model.marked.items():
                for (c,d,v),q in model.marked.items():
                    # Boundary is with respect to the reference ambient graph,
                    # including edges crossing the finite outer graph if needed.
                    masks = 0
                    for k,(i,j,t) in enumerate(model.edges):
                        if (u|v)>>k&1:
                            kk=next(jj for jj,(ii,jjj,_) in enumerate(large.edges) if (ii,jjj)==(i,j))
                            masks |= 1<<kk
                    event = trapping(large,masks,seeds,local)
                    if event:
                        a_value += p*q*psi(large,masks,a,c,target_obs,local)
                    else:
                        b_value += p*q
            need(max(0,a_value-error)<=target<=min(1,a_value+b_value+error),
                 'finite_reference_contact_brackets')
    return rows


def main():
    models=[
      Model('edge',range(2),[(0,1,F(1,2))],{0:1,1:2}),
      Model('path',range(3),[(0,1,F(1,3)),(1,2,F(1,2))],{0:1,1:1,2:2}),
      Model('triangle',range(3),[(0,1,F(1,2)),(1,2,F(1,2)),(0,2,F(1,2))],{0:1,1:2,2:1}),
      Model('square',range(4),[(0,1,F(1,2)),(1,2,F(1,2)),(2,3,F(1,2)),(0,3,F(1,2))],{0:1,1:1,2:1,3:1}),
      Model('square_tail',range(5),[(0,1,F(1,3)),(1,2,F(1,2)),(2,3,F(1,4)),(0,3,F(1,2)),(3,4,F(1,3))],{0:1,4:2}),
      Model('ladder',range(6),[(0,1,F(1,3)),(1,2,F(1,3)),(3,4,F(1,3)),(4,5,F(1,3)),(0,3,F(1,3)),(1,4,F(1,3)),(2,5,F(1,3))],{1:1,4:1}),
      Model('cube',range(8),[(i,j,F(1,3)) for i in range(8) for j in range(i+1,8) if (i^j) in (1,2,4)],{0:1,7:1}),
      Model('path7',range(7),[(i,i+1,F(1,4)) for i in range(6)],{2:1,4:2}),
      Model('independent8',range(8),[],{i:1 for i in range(8)}),
    ]
    examples=[]
    for m in models:
        check_fourier_and_toggle(m)
        check_envelopes(m)
        leaks=check_leakage(m)
        examples.append({'model':m.name,'V':str(m.V),'delta':str(m.D4/(2*m.V**2)), 'separation':leaks})
    edge=models[0]; square=models[3]; tri=models[2]
    # Fixed-source probabilities, not endpoint-weight-averaged quantities.
    def sourced_edge_probability(model,a,b,e):
        z=sum(p for mask,bdy,p in model.parities if bdy==((1<<a)^(1<<b)))
        return sum(p for mask,bdy,p in model.parities if bdy==((1<<a)^(1<<b)) and mask>>e&1)/z
    need(sourced_edge_probability(edge,0,1,0)==1, 'domain_nonmonotonicity_guard')
    need(sourced_edge_probability(square,0,1,0)==F(4,5), 'domain_nonmonotonicity_guard')
    need(1/tri.zloop==F(8,9) and sourced_edge_probability(tri,0,1,0)==F(2,3), 'unweighted_path_toggle_guard')
    indep=examples[-1]['separation'][0]
    need(F(indep['excluded_probability'])==1 and F(6)*F(indep['B'])==F(3,4) and F(indep['defect'])==F(1,8), 'leakage_not_discarded_probability_guard')
    boundaries=check_finite_boundary()
    report={
      'all_checks_passed':True,
      'arithmetic':'Integer/Fraction full spin and parity sums; no numerical critical beta or mixing-time claim.',
      'remote_baseline':'e6a6260ae7d473cecceb669884e48fe74e1c8c78',
      'pending_predecessor':'rooted-contact diagnostic preserved; not published at run time',
      'counts':dict(sorted(COUNTS.items())),
      'examples':examples,'finite_boundary_comparisons':boundaries,
      'guards':{'sourced_edge_single_edge':'1','sourced_edge_square':'4/5','wrong_unweighted_triangle_toggle':'8/9','correct_triangle_source':'2/3','independent8_discarded_probability':'1','independent8_six_B':'3/4','independent8_defect':'1/8'},
      'limitations':[
       'ADS critical continuity and no-infinite-double-current-cluster are external inputs, not certified by this program.',
       'Finite boundary comparisons use a larger finite graph as the reference, not an infinite-lattice simulation.',
       'No uniform-in-source radius tail, positive critical contact lower bound, or CFT scaling limit is proved by finite regression.'
      ],
      'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    print(json.dumps(report,indent=2,sort_keys=True))


if __name__=='__main__':
    main()
