"""Exact replica-overlap lower-certificate checks.

Run: uv run --offline python checks/check_adaptive_overlap_defect.py
Integer Gibbs sums, exact Walsh convolution and independent replica enumeration;
no floating-point signs, Monte Carlo, critical fits or current cutoffs.
"""
from __future__ import annotations
from collections import Counter, defaultdict
from dataclasses import dataclass
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod
from pathlib import Path
import hashlib
import json

UNIT = Path(__file__).resolve().parents[1]
COUNTS: Counter[str] = Counter()


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def submasks(mask: int):
    s = mask
    while True:
        yield s
        if not s:
            break
        s = (s - 1) & mask


def walsh(values: list[int]) -> list[int]:
    out = values[:]
    h = 1
    while h < len(out):
        for start in range(0, len(out), 2*h):
            for i in range(start, start+h):
                x, y = out[i], out[i+h]
                out[i], out[i+h] = x+y, x-y
        h *= 2
    return out


def xor_convolve(a: list[int], b: list[int]) -> list[int]:
    require(len(a) == len(b), 'matching Walsh dimensions')
    n = len(a)
    vals = walsh([x*y for x, y in zip(walsh(a), walsh(b))])
    require(all(v % n == 0 for v in vals), 'integer inverse Walsh transform')
    return [v//n for v in vals]


def induced(n: int, edges: tuple, w: tuple, mask: int, doubled: bool = False):
    """Independent ordinary spin partition and source variance, no Walsh."""
    sites = [i for i in range(n) if mask >> i & 1]
    inside = [(i, j, 2*t/(1+t*t) if doubled else t)
              for i, j, t in edges if (mask >> i & 1) and (mask >> j & 1)]
    Z = Q(0); second = Q(0)
    for signs in product((-1, 1), repeat=len(sites)):
        sigma = dict(zip(sites, signs))
        mass = prod((1+t*sigma[i]*sigma[j] for i, j, t in inside), start=Q(1))
        M = sum(w[i]*sigma[i] for i in sites)
        Z += mass; second += mass*M*M
    return Z, second/Z


@dataclass
class Model:
    name: str
    n: int
    edges: tuple
    w: tuple

    def __post_init__(self):
        require(len(self.w) == self.n and all(isinstance(x, int) for x in self.w), 'integer source')
        require(all(0 <= i < self.n and 0 <= j < self.n and i != j and 0 <= t < 1
                    for i, j, t in self.edges), 'finite ferromagnetic edge data')
        self.size = 1 << self.n
        self.full = self.size - 1
        self.W = []; self.M = []
        for bits in range(self.size):
            spin = [1-2*((bits >> i) & 1) for i in range(self.n)]
            self.W.append(prod(t.denominator+t.numerator*spin[i]*spin[j]
                               for i, j, t in self.edges))
            self.M.append(sum(a*b for a, b in zip(self.w, spin)))
        self.Z = sum(self.W)
        self.v = Q(sum(p*m*m for p, m in zip(self.W, self.M)), self.Z)
        self.fourth = Q(sum(p*m**4 for p, m in zip(self.W, self.M)), self.Z)
        self.D = 3*self.v**2-self.fourth
        require(self.v > 0, 'nonzero source variance')
        self.delta = self.D/(2*self.v*self.v)
        wm = [p*m for p, m in zip(self.W, self.M)]
        wm2 = [p*m*m for p, m in zip(self.W, self.M)]
        self.P = xor_convolve(self.W, self.W)
        self.Q = xor_convolve(self.W, wm2)
        self.R = xor_convolve(wm, wm)
        self.gnum, self.unum, self.znum = walsh(self.W), walsh(wm), walsh(wm2)
        self.tabs = {}
        for B in range(self.size):
            table = defaultdict(lambda: [0, 0, 0])
            for state in range(self.size):
                row = table[state & B]
                row[0] += self.P[state]; row[1] += self.Q[state]; row[2] += self.R[state]
            self.tabs[B] = dict(table)
        self.certs = {B: self.certificate(B) for B in range(self.size)}

    def certificate(self, B: int) -> Q:
        return 1-sum(Q(q*q-r*r, p*self.Z*self.Z)
                     for p, q, r in self.tabs[B].values())/(self.v*self.v)

    def means(self, B: int, e: int):
        p, q, r = self.tabs[B][e]
        return Q(q+r, 2*p), Q(q-r, 2*p)

    def node(self, B: int, e: int, i: int):
        require(not B >> i & 1, 'query unrevealed coordinate')
        BB = B | 1 << i
        p = self.tabs[B][e][0]
        p0 = self.tabs[BB][e][0]
        p1 = self.tabs[BB][e | 1 << i][0]
        f0, k0 = self.means(BB, e)
        f1, k1 = self.means(BB, e | 1 << i)
        a, b = f0-f1, k1-k0
        return Q(p0, p), a, b

    def weighted_increment(self, B: int, e: int, i: int) -> Q:
        p, a, b = self.node(B, e, i)
        reach = Q(self.tabs[B][e][0], self.Z*self.Z)
        return 4*reach*p*(1-p)*a*b/(self.v*self.v)

    def evaluate_tree(self, policy):
        leaves = []
        def go(B, e):
            i = policy(B, e)
            if i is None:
                leaves.append((B, e))
                return Q(0)
            require(0 <= i < self.n and not B >> i & 1, 'valid adaptive query')
            return (self.weighted_increment(B, e, i)
                    + go(B | 1 << i, e) + go(B | 1 << i, e | 1 << i))
        gain = go(0, 0)
        mass = Q(0); total = Q(0)
        for B, e in leaves:
            p, q, r = self.tabs[B][e]
            mass += Q(p, self.Z*self.Z)
            total += Q(q*q-r*r, p*self.Z*self.Z)
        require(mass == 1, 'adaptive leaf probabilities sum to one')
        value = 1-total/(self.v*self.v)
        require(value == gain, 'adaptive martingale telescoping')
        require(0 <= value <= self.delta, 'adaptive certificate bounds')
        COUNTS['adaptive_leaf_records'] += len(leaves)
        COUNTS['adaptive_trees'] += 1
        return value


def check_model(model: Model, do_pairs=True):
    h = model; n = h.n; full = h.full; Z2 = h.Z*h.Z
    COUNTS['finite_models'] += 1
    require(all(w >= 0 for w in h.w), 'positive-source theorem regime')
    require(sum(h.P) == Z2 and sum(h.Q) == Z2*h.v and sum(h.R) == 0,
            'replica normalization')
    if do_pairs:
        P = [0]*h.size; Qq = [0]*h.size; Rr = [0]*h.size
        plus4 = minus4 = mixed16 = 0
        for s in range(h.size):
            for t in range(h.size):
                p = h.W[s]*h.W[t]; e = s ^ t
                P[e] += p
                Qq[e] += p*(h.M[s]**2+h.M[t]**2)
                Rr[e] += p*h.M[s]*h.M[t]
                plus4 += p*(h.M[s]+h.M[t])**2
                minus4 += p*(h.M[s]-h.M[t])**2
                mixed16 += p*(h.M[s]+h.M[t])**2*(h.M[s]-h.M[t])**2
                COUNTS['independent_replica_pairs'] += 1
        require(P == h.P and Qq == [2*x for x in h.Q] and Rr == h.R,
                'direct replicas versus Walsh convolution')
        require(Q(plus4,4*Z2) == h.v/2 and Q(minus4,4*Z2) == h.v/2, 'rotated second moments')
        require(Q(mixed16,16*Z2)-(h.v/2)**2 == -h.D/8, 'physical fourth defect covariance')
        COUNTS['independent_replica_models'] += 1
    # Every full overlap pattern: independently enumerate doubled induced domains.
    domains = [induced(n, h.edges, h.w, S, doubled=True) for S in range(h.size)]
    Zpoly = Q(h.Z, prod(t.denominator for _, _, t in h.edges))
    for e in range(h.size):
        S = full ^ e
        mass = domains[S][0]*domains[e][0]/(Zpoly*Zpoly)
        for i, j, t in h.edges:
            mass *= 1+t*t if ((e >> i) & 1) == ((e >> j) & 1) else 1-t*t
        require(mass == Q(h.P[e], Z2), 'exact doubled-domain overlap law')
        f, k = h.means(full, e)
        require((f, k) == (domains[S][1], domains[e][1]), 'exact conditional domain variances')
        COUNTS['full_overlap_domain_patterns'] += 1
    # Local square inequalities characterize positive log-supermodularity.
    for i, j in combinations(range(n), 2):
        ij = (1 << i) | (1 << j)
        for e in submasks(full ^ ij):
            require(h.P[e]*h.P[e | ij] >= h.P[e | 1 << i]*h.P[e | 1 << j], 'overlap lattice condition')
            COUNTS['overlap_lattice_squares'] += 1
    energy = []
    for i in range(n):
        tang = Q(0)
        for a, b, t in h.edges:
            if i in (a, b):
                tang = (tang+t)/(1+tang*t)
        energy.append((1-tang*tang)/2)
    for B, tab in h.tabs.items():
        cb = h.certs[B]
        require(0 <= cb <= h.delta, 'partial lower certificate')
        COUNTS['fixed_subset_certificates'] += 1
        for e, (p, q, r) in tab.items():
            den = (1 << B.bit_count())*Z2
            nums = [0, 0, 0]
            for A in submasks(B):
                sign = 1-2*((A & e).bit_count() % 2)
                nums[0] += sign*h.gnum[A]**2
                nums[1] += sign*h.gnum[A]*h.znum[A]
                nums[2] += sign*h.unum[A]**2
            require([Q(x,den) for x in nums] == [Q(x,Z2) for x in (p,q,r)], 'original-moment Walsh formula')
            # Direct covariance of induced-domain variances over unobserved overlaps.
            fk = sum(h.P[z]*domains[full ^ z][1]*domains[z][1]
                     for z in range(h.size) if z & B == e)/p
            f, k = h.means(B,e)
            require(fk <= f*k, 'conditional opposite-monotone covariance')
            COUNTS['history_moment_formulas'] += 1
            for i in range(n):
                if B >> i & 1:
                    continue
                prob, a, b = h.node(B,e,i)
                require(a >= 0 and b >= 0, 'conditional response signs')
                require(energy[i] <= prob <= 1-energy[i], 'finite energy under revelation')
                COUNTS['conditional_response_signs'] += 1
                COUNTS['finite_energy_intervals'] += 1
        for i in range(n):
            if B >> i & 1:
                continue
            inc = sum(h.weighted_increment(B,e,i) for e in tab)
            require(h.certs[B | 1 << i]-cb == inc and inc >= 0, 'exact nested increment')
            COUNTS['nested_increment_identities'] += 1
    require(h.certs[0] == 0 and h.certs[full] == h.delta, 'empty/full saturation')
    for i in range(n):
        F = Q(h.unum[1 << i], h.Z)
        require(h.certs[1 << i] == F**4/h.v**2, 'one-site normalization')
        COUNTS['single_site_guards'] += 1
    # Three deterministic adaptive bounded-stopping rules, including zero queries.
    h.evaluate_tree(lambda B,e: None)
    h.evaluate_tree(lambda B,e: None if B == full else min(i for i in range(n) if not B >> i & 1))
    def early(B, e):
        if B.bit_count() >= min(3,n) or (B and e.bit_count() % 2):
            return None
        remaining = [i for i in range(n) if not B >> i & 1]
        return remaining[-1] if B.bit_count() % 2 else remaining[0]
    h.evaluate_tree(early)
    return {'name': h.name, 'vertices': n, 'variance':str(h.v), 'delta':str(h.delta),
            'source_support_certificate':str(h.certs[sum(1 << i for i,w in enumerate(h.w) if w)]),
            'best_single_site':str(max(h.certs[1 << i] for i in range(n)))}


def run():
    cube = tuple((i,j,Q(1,3)) for i in range(8) for j in range(i+1,8) if (i ^ j).bit_count() == 1)
    specs = [
      ('single',1,(),(1,)),
      ('independent',3,(),(1,2,3)),
      ('edge',2,((0,1,Q(1,2)),),(1,1)),
      ('chain-hidden',3,((0,1,Q(1,3)),(1,2,Q(2,3))),(1,0,2)),
      ('triangle',3,((0,1,Q(1,3)),(1,2,Q(1,2)),(0,2,Q(2,3))),(2,1,3)),
      ('three-leaf-star',4,tuple((0,i,Q(3,4)) for i in range(1,4)),(0,1,1,1)),
      ('four-leaf-star',5,tuple((0,i,Q(1,2)) for i in range(1,5)),(0,1,1,1,1)),
      ('square',4,((0,1,Q(1,2)),(1,2,Q(1,3)),(2,3,Q(2,3)),(3,0,Q(1,2))),(1,2,0,3)),
      ('wheatstone',4,((0,1,Q(1,3)),(1,3,Q(1,2)),(0,2,Q(2,3)),(2,3,Q(1,3)),(1,2,Q(1,2))),(1,0,2,1)),
      ('disconnected',5,((0,1,Q(1,3)),(2,3,Q(3,4))),(1,1,0,2,1)),
      ('parallel-edges',3,((0,1,Q(1,3)),(0,1,Q(1,2)),(1,2,Q(2,3))),(1,2,1)),
      ('cube',8,cube,(1,0,2,1,0,1,1,3)),
    ]
    models = [Model(*s) for s in specs]
    results = [check_model(h, do_pairs=h.n <= 5) for h in models]
    independent = models[1]
    for B in range(independent.size):
        exact = Q(sum(w**4 for i,w in enumerate(independent.w) if B >> i & 1), sum(w*w for w in independent.w)**2)
        require(independent.certs[B] == exact, 'independent-spin exact additive calibration')
        COUNTS['independent_subset_calibrations'] += 1
    star = models[6]
    best = max(star.certs[B] for B in range(star.size) if B.bit_count()==3)
    require(best == Q(4497187,9533440), 'best of all ten fixed three-site sets')
    COUNTS['fixed_three_site_competitors'] = 10
    def policy(B,e):
        if B == 0: return 1
        if B == 2: return 2
        if B == 6: return 3 if ((e >> 1) & 1) == ((e >> 2) & 1) else 0
        return None
    adaptive = star.evaluate_tree(policy)
    require(adaptive == Q(18059371,38133760) and adaptive-best == Q(531,286720), 'strict adaptive gain')
    require(star.certs[30] == Q(403,700) and star.delta-star.certs[30] == Q(27,2450), 'hidden center prevents source-only saturation')
    # A coarsened parity observation is not a cylinder history.
    edge = models[2]
    tab = defaultdict(lambda: [0,0,0])
    for e in range(edge.size):
        row = tab[e.bit_count() % 2]
        row[0] += edge.P[e]; row[1] += edge.Q[e]; row[2] += edge.R[e]
    coarse = 1-sum(Q(q*q-r*r,p*edge.Z**2) for p,q,r in tab.values())/edge.v**2
    require(coarse == -Q(1,15), 'parity-only observation cannot inherit nonnegative certificate')
    signed = Model('signed-guard',2,((0,1,Q(1,2)),),(1,-1))
    require(signed.v==1 and signed.D==-1 and signed.delta==-Q(1,2), 'positive-source hypothesis is substantive')
    COUNTS['coarsened_observation_guards']=1; COUNTS['signed_source_guards']=1
    return {
      'all_exact_checks_passed':True,
      'arithmetic':'Integer Gibbs sums, Walsh convolution, independent replica pairs, rational doubled-domain sums and conditional probabilities. No floating signs.',
      'counts':dict(sorted(COUNTS.items())), 'models':results,
      'adaptive_star':{'variance':'7','delta':'115/196','best_fixed_three':str(best),'explicit_adaptive_three':str(adaptive),'gain':str(adaptive-best),'source_only':'403/700','unseen_center_gap':'27/2450','global_optimality_not_claimed':True},
      'guards':{'parity_only_certificate':str(coarse),'signed_source_delta':str(signed.delta)},
      'proof_sha256':hashlib.sha256((UNIT/'work/adaptive-overlap-defect-certificates.md').read_bytes()).hexdigest(),
      'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
      'scope':'Finite nonnegative-source monotone/adaptive overlap certificates; fixed finite-history transfer to critical free state. No scale-uniform positive lower bound, infinite full-overlap saturation or independent/formal certification.'
    }


if __name__ == '__main__':
    print(json.dumps(run(), indent=2, sort_keys=True))
