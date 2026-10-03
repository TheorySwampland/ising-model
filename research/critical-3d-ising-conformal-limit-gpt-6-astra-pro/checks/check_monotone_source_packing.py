"""Exact tests of raw-cumulant monotonicity and many source-current deletions.

Run with uv run --offline python checks/check_monotone_source_packing.py.
The CJN monotonicity theorem is a cited input, not proved by these tests.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from math import comb, factorial, prod
from pathlib import Path

BASELINE = '98ac873d746a4b9b18b0989b136fe457ee948daf'
COUNTS: dict[str, int] = defaultdict(int)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def sites(mask: int, n: int) -> list[int]:
    return [i for i in range(n) if mask >> i & 1]


def zero_sum(values):
    return sum(values, Q(0))


class FiniteModel:
    def __init__(self, n: int, edges: list[tuple[int, int, Q]], weights: list[int]):
        require(n == len(weights) and all(w >= 0 for w in weights), 'nonnegative source')
        require(any(weights), 'nonzero source')
        require(all(0 <= t < 1 for _, _, t in edges), 'finite ferromagnetic couplings')
        self.n, self.edges, self.w = n, edges, weights
        self.full = (1 << n)-1

    @lru_cache(None)
    def spin(self, active: int):
        ix = sites(active, self.n)
        edges = [(i,j,t) for i,j,t in self.edges if active >> i & 1 and active >> j & 1]
        table = []
        for signs in itertools.product((-1,1), repeat=len(ix)):
            x = [0]*self.n
            for i,s in zip(ix, signs):
                x[i] = s
            mass = 1
            for i,j,t in edges:
                mass *= t.denominator + t.numerator*x[i]*x[j]
            mag = sum(self.w[i]*x[i] for i in ix)
            table.append((tuple(x),mass,mag))
        norm = sum(p for _,p,_ in table)
        moments = {k: Q(sum(p*m**k for _,p,m in table),norm) for k in (2,4,6)}
        v, fourth, sixth = moments[2], moments[4], moments[6]
        defect = 3*v*v-fourth
        g = [[Q(sum(p*x[i]*x[j] for x,p,_ in table),norm) for j in range(self.n)] for i in range(self.n)]
        f = [Q(sum(p*m*x[i] for x,p,m in table),norm) for i in range(self.n)]
        den = 1
        for _,_,t in edges:
            den *= t.denominator*t.denominator-t.numerator*t.numerator
        zsq = Q(norm*norm, (4**len(ix))*den)
        COUNTS['spin_configurations'] += len(table)
        return {'v': v, 'm4':fourth, 'm6':sixth, 'd4':defect,
                'g':g, 'f':f, 'rows':table, 'norm':norm, 'zsq':zsq}

    @lru_cache(None)
    def moment(self, active: int, mask: int):
        if mask & ~active:
            return Q(0)
        dat = self.spin(active)
        ix = sites(mask, self.n)
        ans = 0
        for x,p,_ in dat['rows']:
            prod = 1
            for i in ix:
                prod *= x[i]
            ans += p*prod
        return Q(ans, dat['norm'])

    def cumulant4(self, active: int, indices: tuple[int,...]):
        a,b,c,d = [1 << i for i in indices]
        m = lambda mask: self.moment(active, mask)
        return m(a^b^c^d)-m(a^b)*m(c^d)-m(a^c)*m(b^d)-m(a^d)*m(b^c)

    @lru_cache(None)
    def current(self, active: int):
        dat = self.spin(active)
        ix = sites(active, self.n)
        edges = [(i,j,t) for i,j,t in self.edges if active >> i & 1 and active >> j & 1]
        totals = defaultdict(int)
        histogram = defaultdict(int)
        for labels in itertools.product(range(3), repeat=len(edges)):
            parent = list(range(self.n))
            def root(i):
                while parent[i] != i:
                    parent[i] = parent[parent[i]]
                    i = parent[i]
                return i
            mass, boundary = 1, 0
            for label,(i,j,t) in zip(labels,edges):
                a,b = t.numerator,t.denominator
                mass *= (b*b-a*a,2*a*a,2*a*b)[label]
                if label:
                    parent[root(i)] = root(j)
                if label == 2:
                    boundary ^= (1 << i) | (1 << j)
            if not mass:
                continue
            groups = defaultdict(int)
            for i in ix:
                groups[root(i)] |= 1 << i
            mass *= 2**len(groups)
            totals[boundary] += mass
            if boundary == 0:
                for i in ix:
                    histogram[groups[root(i)]] += self.w[i]**2*mass
            elif boundary.bit_count() == 2:
                i,j = sites(boundary,self.n)
                require(root(i) == root(j), 'parity sources connected')
                histogram[groups[root(i)]] += 2*self.w[i]*self.w[j]*mass
            COUNTS['current_support_parity_states'] += 1
        z0 = totals[0]
        for i in ix:
            for j in ix:
                require(Q(totals[(1 << i)^(1 << j)],z0) == dat['g'][i][j], 'current/spin normalizer')
                COUNTS['current_spin_normalizers'] += 1
        if dat['v'] == 0:
            require(not any(histogram.values()), 'zero-source remainder')
            return {}
        law = {s: Q(p,1)/(z0*dat['v']) for s,p in histogram.items() if p}
        require(zero_sum(law.values()) == 1, 'marked source law')
        for i in ix:
            seen = zero_sum(p for s,p in law.items() if s >> i & 1)
            require(seen == dat['f'][i]**2/dat['v'], 'source one-visit identity')
            COUNTS['one_visit_identities'] += 1
        loss = zero_sum(p*(dat['v']-self.spin(active^s)['v']) for s,p in law.items())
        require(loss == dat['d4']/(2*dat['v']), 'exact source deletion identity')
        COUNTS['source_deletion_identities'] += 1
        return law


def monotonicity_checks(model: FiniteModel):
    full = model.spin(model.full)
    for active in range(model.full+1):
        d = model.spin(active)
        diagonal_budget = 2*sum(model.w[i]**4 for i in sites(model.full^active,model.n))
        require(0 <= d['d4'] <= full['d4']-diagonal_budget, 'CJN deletion with isolated source correction')
        COUNTS['raw_defect_deletion_checks'] += 1
        # Actual fourth moments in the finite spin model, independently of any current law.
        require(0 <= full['m4']-d['m4'] <= 3*(full['v']**2-d['v']**2), 'linear fourth-moment loss')
        COUNTS['fourth_moment_loss_checks'] += 1
        for indices in itertools.combinations_with_replacement(sites(active,model.n),4):
            small = -model.cumulant4(active, indices)
            big = -model.cumulant4(model.full, indices)
            require(0 <= small <= big, 'indexed fourth-Ursell deletion order')
            COUNTS['repeated_index_ursell_checks'] += 1
    # Independently check the signed all-domain Wick-deficit coefficients.
    for active in range(model.full+1):
        dat = model.spin(active)
        support = [i for i in sites(active, model.n) if model.w[i]]
        for signs in itertools.product((-1,1), repeat=len(support)):
            h = dict(zip(support, signs))
            vals = [(sum(model.w[i]*h[i]*x[i] for i in support),p)
                    for x,p,_ in dat['rows']]
            var = Q(sum(p*z*z for z,p in vals), dat['norm'])
            for order in (4,6,8,10):
                n = order//2
                observed = Q(sum(p*z**order for z,p in vals), dat['norm'])
                gaussian = prod(range(1,order,2))*var**n
                coefficient = Q(3,2)*comb(order,4)*prod(range(1,order-4,2))
                upper = coefficient*full['v']**(n-2)*full['d4']
                require(abs(observed-gaussian) <= upper, 'signed deleted-domain Wick control')
                COUNTS['signed_wick_coefficient_checks'] += 1
    # Exact derivatives with respect to K_e, not finite differences in tanh(K_e).
    v,m4 = full['v'],full['m4']
    for i,j,_ in model.edges:
        g = full['g'][i][j]
        cov2 = Q(sum(p*m*m*x[i]*x[j] for x,p,m in full['rows']),full['norm'])-v*g
        cov4 = Q(sum(p*m**4*x[i]*x[j] for x,p,m in full['rows']),full['norm'])-m4*g
        require(6*v*cov2-cov4 >= 0, 'contracted fourth-defect coupling derivative')
        COUNTS['coupling_derivative_checks'] += 1


def packing_checks(name: str, model: FiniteModel):
    full = model.spin(model.full)
    v,d4 = full['v'],full['d4']
    delta = d4/(2*v*v)
    # An independent calculation of intrinsic connected component weights on each induced set.
    intrinsic = {}
    for active in range(1,model.full+1):
        dat = model.spin(active)
        law = model.current(active)
        if dat['v']:
            intrinsic[active] = law.get(active,Q(0))*dat['v']*dat['zsq']
    for active in range(1,model.full+1):
        dat = model.spin(active)
        for s,p in model.current(active).items():
            value = p*dat['v']*dat['zsq']/model.spin(active^s)['zsq']
            require(value == intrinsic[s], 'ambient-independent connected source weight')
            COUNTS['connected_weight_factorizations'] += 1
    # Ordered killed packings, retaining every labelled deletion history.
    histories = {(): Q(1)}
    sequence = []
    p_prev, loss_prev = Q(1),Q(0)
    first_law = model.current(model.full)
    for k in range(model.n+2):
        pk = zero_sum(histories.values())
        lk = zero_sum(p*(1-model.spin(model.full^sum(hist))['v']/v) for hist,p in histories.items())
        require(0 <= lk <= k*delta, 'many-packing loss budget')
        require(max(Q(0),1-Q(k*(k-1),2)*delta) <= pk <= 1, 'quadratic acceptance loss')
        require(pk == p_prev-loss_prev if k else pk == 1, 'mass recurrence')
        for hist,p in histories.items():
            removed = sum(hist)
            closed = model.spin(model.full^removed)['zsq']/(v**k*full['zsq'])
            for s in hist:
                closed *= intrinsic[s]
            require(closed == p, 'closed ordered packing weight')
            for j in range(k-1):
                swapped = hist[:j]+(hist[j+1],hist[j])+hist[j+2:]
                require(histories[swapped] == p, 'full exchangeability')
                COUNTS['exchangeability_checks'] += 1
            COUNTS['ordered_packing_atoms'] += 1
        if k and pk:
            marginal = defaultdict(Q)
            for hist,p in histories.items():
                marginal[hist[0]] += p
            require(all(marginal[s] <= first_law.get(s,Q(0)) for s in marginal), 'first marginal subdensity')
            tv = zero_sum(abs(marginal.get(s,Q(0))/pk-first_law.get(s,Q(0))) for s in set(marginal)|set(first_law))/2
            require(tv <= 1-pk, 'accepted marginal total variation bound')
            COUNTS['marginal_tv_checks'] += 1
        if k < model.n+1:
            next_hist = {}
            rhs = Q(0)
            for hist,p in histories.items():
                active = model.full^sum(hist)
                dat = model.spin(active)
                a = dat['v']/v
                rhs += p*(a*(1-a)+dat['d4']/(2*v*v))
                for s,ps in model.current(active).items():
                    next_hist[hist+(s,)] = p*a*ps
            next_loss = zero_sum(p*(1-model.spin(model.full^sum(hist))['v']/v) for hist,p in next_hist.items())
            require(next_loss == rhs, 'exact arbitrary-order loss recurrence')
            COUNTS['packing_recurrence_checks'] += 1
        sequence.append({'k':k,'mass':str(pk),'loss_mass':str(lk)})
        p_prev,loss_prev = pk,lk
        histories = next_hist if k < model.n+1 else {}
    # Unweighted process, calculated separately as a Markov chain on remaining graphs.
    law = {model.full:Q(1)}
    unweighted = []
    for j in range(model.n+2):
        deficit = zero_sum(p*(1-model.spin(active)['v']/v) for active,p in law.items())
        sqdeficit = zero_sum(p*(1-(model.spin(active)['v']/v)**2) for active,p in law.items())
        require(0 <= deficit <= sqdeficit <= min(Q(1),2*j*delta), 'unweighted linear time budget')
        for eps in (Q(1,4),Q(1,2),Q(3,4)):
            event = zero_sum(p for active,p in law.items() if 1-model.spin(active)['v']/v >= eps)
            require(event <= min(Q(1),2*j*delta/(2*eps-eps*eps)), 'maximal loss probability')
            COUNTS['stopping_probability_checks'] += 1
        next_law = defaultdict(Q)
        for active,p in law.items():
            d = model.spin(active)
            q = model.current(active)
            if not q:
                next_law[active] += p
                continue
            sqdrop = zero_sum(ps*(d['v']**2-model.spin(active^s)['v']**2) for s,ps in q.items())
            correction = zero_sum(ps*(d['v']-model.spin(active^s)['v'])**2 for s,ps in q.items())
            require(sqdrop == d['d4']-correction, 'exact squared-variance drift')
            COUNTS['squared_variance_drift_checks'] += 1
            for s,ps in q.items():
                next_law[active^s] += p*ps
        require(zero_sum(next_law.values()) == 1, 'unweighted remainder law normalized')
        unweighted.append({'step':j,'mean_loss':str(deficit),'squared_variance_loss':str(sqdeficit)})
        law = dict(next_law)
    # Independent lower bound keeps the source dependence and checks a volume-packing guard.
    first_loss = zero_sum(p*(v-model.spin(model.full^s)['v']) for s,p in first_law.items())
    direct = zero_sum(Q(model.w[i])*full['f'][i]**3 for i in range(model.n))/v
    require(first_loss >= direct, 'removed source mass lower bound')
    require(delta >= v/Q(sum(model.w)**2), 'finite source variance/range lower bound')
    COUNTS['source_size_guards'] += 1
    return {'model':name,'v':str(v),'delta':str(delta),
            'packing_masses':[entry['mass'] for entry in sequence],
            'packing_loss_masses':[entry['loss_mass'] for entry in sequence],
            'unweighted_mean_losses':[entry['mean_loss'] for entry in unweighted]}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--write-results',type=Path)
    args = parser.parse_args()
    cases = [
        ('one_site',1,[],[1]),
        ('edge',2,[(0,1,Q(1,2))],[1,1]),
        ('path_hidden',3,[(0,1,Q(1,3)),(1,2,Q(1,2))],[1,0,2]),
        ('triangle',3,[(0,1,Q(1,2)),(1,2,Q(1,3)),(0,2,Q(2,3))],[1,2,1]),
        ('star',4,[(0,i,Q(1,2)) for i in (1,2,3)],[2,1,3,0]),
        ('square',4,[(0,1,Q(1,3)),(1,2,Q(1,3)),(2,3,Q(1,3)),(3,0,Q(1,3))],[1,2,0,3]),
        ('square_leaf',5,[(0,1,Q(2,3)),(1,2,Q(2,3)),(2,3,Q(2,3)),(3,0,Q(2,3)),(3,4,Q(2,3))],[0,1,0,2,1]),
        ('shared_squares',6,[(0,1,Q(1,3)),(1,2,Q(1,3)),(2,3,Q(1,3)),(3,0,Q(1,3)),(2,4,Q(1,3)),(4,5,Q(1,3)),(5,3,Q(1,3))],[1,0,1,2,0,1]),
        ('disconnected_zero',4,[(0,1,Q(1,2)),(1,2,Q(0)),(2,3,Q(2,3))],[1,2,1,2]),
        ('independent_six',6,[],[1]*6),
    ]
    examples = []
    for name,n,edges,w in cases:
        model = FiniteModel(n,edges,w)
        monotonicity_checks(model)
        examples.append(packing_checks(name,model))
    # Exact sharpness family, no current enumeration needed at large size.
    sharp = []
    for n in (20,100,1000):
        k=4
        pk=Q(1)
        for j in range(k):
            pk *= Q(n-j,n)
        lk=Q(k,n)*pk
        require(1-pk <= Q(comb(k,2),n), 'birthday lower bound')
        require(lk <= Q(k,n), 'sharp loss coefficient')
        sharp.append({'n':n,'k':k,'(1-pk)/delta':str((1-pk)*n),'lk/delta':str(lk*n)})
    for n in range(2,14):
        left = Q(3,2)*comb(2*n,4)*prod(range(1,2*n-4,2))/factorial(2*n)
        right = Q(1,16*2**(n-2)*factorial(n-2))
        require(left == right, 'Gaussian characteristic coefficient summation')
        COUNTS['characteristic_series_coefficients'] += 1
    result = {'baseline':BASELINE,'all_checks_passed':True,
              'arithmetic':'Integer/Fraction spin, derivatives, untruncated current classes, ordered packing and independent Markov recursion.',
              'primary_input':'Camia--Jiang--Newman, arXiv:2207.12247v2, Theorem 1 (7); not reproved by finite tests.',
              'counts':dict(sorted(COUNTS.items())),'models':len(cases),'examples':examples,
              'independent_site_sharpness':sharp,
              'normalized_monotonicity_guard':{'before':'1/2','after_deleting_one_of_two_independent_sites':'1'},
              'scope':'No critical defect lower limit, many-coordinate total-variation independence or conformal limit is certified.',
              'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    text=json.dumps(result,indent=2,sort_keys=True)+'\n'
    if args.write_results:
        args.write_results.parent.mkdir(parents=True,exist_ok=True)
        args.write_results.write_text(text)
    print(text)


if __name__ == '__main__':
    main()
