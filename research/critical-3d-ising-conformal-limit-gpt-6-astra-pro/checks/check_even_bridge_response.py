"""Exact source-packing / even-bridge / frozen-parity response checks.

Run with uv run --offline python checks/check_even_bridge_response.py.
All current multiplicities are summed analytically, not truncated.
"""
from __future__ import annotations
import argparse
import hashlib
import itertools
import json
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path

BASELINE = '4762072426dc8b56d4044a2166da812ff9f02d77'
COUNTS = defaultdict(int)


def require(ok, message):
    if not ok:
        raise AssertionError(message)


def subsets(mask):
    s = mask
    while s:
        yield s
        s = (s-1) & mask


def sites(mask, n):
    return [i for i in range(n) if mask >> i & 1]


def poly_mul(a, b):
    c = [Q(0)]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] += x*y
    return c


def value(poly, x):
    z = Q(0)
    for coefficient in reversed(poly):
        z = z*x + coefficient
    return z


def differentiate(poly):
    return [i*poly[i] for i in range(1, len(poly))] or [Q(0)]


class Model:
    def __init__(self, n, edges, weights):
        self.n, self.edges, self.w = n, edges, list(map(Q, weights))
        self.full = (1 << n)-1
        self.emask = (1 << len(edges))-1
        self.fz, self.var, self.fourth, self.profile = {}, {}, {}, {}
        self.connected = {0: Q(0)}
        for a in range(1 << n):
            self.read_spins(a)
            self.connected[a] = self.var[a]*self.fz[a] - sum(
                (self.connected[s]*self.fz[a ^ s] for s in subsets(a) if s != a), Q(0))
            require(self.connected[a] >= 0, 'nonnegative intrinsic component weight')
        self.V = self.var[self.full]
        require(self.V > 0, 'nonzero source')
        self.delta = (3*self.V**2-self.fourth[self.full])/(2*self.V**2)

    def read_spins(self, a):
        ix = sites(a, self.n)
        es = [(i,j,t) for i,j,t in self.edges if a >> i & 1 and a >> j & 1]
        total = second = fourth = Q(0)
        prof = [Q(0)]*self.n
        for signs in itertools.product((-1,1), repeat=len(ix)):
            spin = dict(zip(ix, signs))
            mass = Q(1)
            for i,j,t in es:
                mass *= 1+t*spin[i]*spin[j]
            m = sum((self.w[i]*spin[i] for i in ix), Q(0))
            total += mass
            second += mass*m*m
            fourth += mass*m**4
            for i in ix:
                prof[i] += mass*m*spin[i]
            COUNTS['spin_configurations'] += 1
        self.var[a], self.fourth[a] = second/total, fourth/total
        self.profile[a] = [f/total for f in prof]
        self.fz[a] = (total/(1 << len(ix)))**2
        for _,_,t in es:
            self.fz[a] /= 1-t*t
        COUNTS['induced_spin_domains'] += 1

    @lru_cache(None)
    def law(self, a):
        if not self.var[a]:
            return {}
        out = {s:self.connected[s]*self.fz[a ^ s]/(self.var[a]*self.fz[a])
               for s in subsets(a) if self.connected[s]}
        require(sum(out.values(), Q(0)) == 1, 'normalized marked component law')
        return out

    @lru_cache(None)
    def components(self, mask):
        parent = list(range(self.n))
        def find(i):
            while parent[i] != i:
                parent[i] = parent[parent[i]]
                i = parent[i]
            return i
        for e,(i,j,_) in enumerate(self.edges):
            if mask >> e & 1:
                parent[find(i)] = find(j)
        groups = defaultdict(int)
        for i in range(self.n):
            groups[find(i)] |= 1 << i
        return tuple(groups[find(i)] for i in range(self.n))

    def parity(self, mask):
        a = 0
        for e,(i,j,_) in enumerate(self.edges):
            if mask >> e & 1:
                a ^= (1 << i) | (1 << j)
        return a

    def endpoint_options(self, boundary):
        if not boundary:
            return [(i,self.w[i]**2) for i in range(self.n) if self.w[i]]
        if boundary.bit_count() == 2:
            i,j = sites(boundary,self.n)
            return [(i,2*self.w[i]*self.w[j])] if self.w[i]*self.w[j] else []
        return []


def packing(model):
    a, v, edges = model.full, model.V, model.edges
    q = model.law(a)
    nu = {}
    for s, ps in q.items():
        for t, pt in model.law(a ^ s).items():
            mass = ps*model.var[a ^ s]/v*pt
            nu[s,t] = mass
            require(s & t == 0, 'disjoint source components')
            COUNTS['packing_atoms'] += 1
    require(sum(nu.values(),Q(0)) == 1-model.delta, 'physical acceptance mass')
    contacts = [Q(0)]*len(edges)
    boundary = [Q(0)]*len(edges)
    for e,(i,j,t) in enumerate(edges):
        contacts[e] = sum((p for (s,u),p in nu.items()
                          if (s>>i&1 and u>>j&1) or (s>>j&1 and u>>i&1)),Q(0))
        boundary[e] = sum((ps*((s>>i&1)*model.profile[a^s][j]**2+
                                  (s>>j&1)*model.profile[a^s][i]**2)/v
                           for s,ps in q.items()),Q(0))
        require(contacts[e] == boundary[e], 'true deleted-potential contact identity')
        COUNTS['boundary_energy_identities'] += 1
    return nu, contacts


def parity_response(model, expected_nu, contacts):
    """Independent current parities, then exact Bernoulli decorations."""
    edges, m = model.edges, len(model.edges)
    parities = []
    ht0 = Q(0)
    for a in range(1 << m):
        weight = Q(1)
        for e,(_,_,t) in enumerate(edges):
            if a >> e & 1:
                weight *= t
        boundary = model.parity(a)
        if not boundary:
            ht0 += weight
        opts = model.endpoint_options(boundary)
        if weight and opts:
            parities.append((a,weight,opts))
    denom = model.V**2*ht0**2
    response = [Q(0)]*(m+1)
    disjoint = defaultdict(Q)
    bridge = [Q(0)]*m
    params = [Q(1,4),Q(1,2),Q(1)]
    bridge_at = {r:Q(0) for r in params}
    direct_at = {r:Q(0) for r in params}
    norm_at = {r:Q(0) for r in params}
    for a,wa,oa in parities:
        for b,wb,ob in parities:
            base = a | b
            missing = model.emask ^ base
            baseweight = wa*wb/denom
            for opened in [0]+list(subsets(missing)):
                mask = base | opened
                comps = model.components(mask)
                poly = [Q(1)]
                for e in sites(missing,m):
                    p = edges[e][2]**2
                    poly = poly_mul(poly, [0,p] if opened>>e&1 else [1,-p])
                at = {r: value(poly,r)*baseweight for r in params}
                native = value(poly,Q(1))*baseweight
                for x,wx in oa:
                    for y,wy in ob:
                        w = wx*wy
                        connected = comps[x] == comps[y]
                        for r in params:
                            norm_at[r] += at[r]*w
                        if connected:
                            for k,c in enumerate(poly):
                                response[k] += baseweight*w*c
                            for r in params:
                                direct_at[r] += at[r]*w
                            for e in sites(opened,m):
                                cut = model.components(mask ^ (1 << e))
                                if cut[x] != cut[y]:
                                    bridge[e] += native*w
                                    for r in params:
                                        bridge_at[r] += at[r]*w
                        else:
                            disjoint[comps[x],comps[y]] += native*w
                        COUNTS['parity_decoration_marked_atoms'] += 1
    require({k:v for k,v in disjoint.items() if v} == expected_nu, 'physical disjoint law equals weighted sequential law')
    require(value(response,1) == model.delta, 'native endpoint equals spin fourth defect')
    derivative = differentiate(response)
    for r in params:
        require(norm_at[r] == 1, 'frozen-parity experiment normalized')
        require(value(response,r) == direct_at[r], 'direct response versus coefficient sum')
        require(r*value(derivative,r) == bridge_at[r], 'Russo identity from open bridges')
        require(value(derivative,r) >= 0, 'nonnegative sprinkling response')
        COUNTS['response_flow_identities'] += 1
    require(sum((derivative[k]/(k+1) for k in range(len(derivative))),Q(0)) ==
            model.delta-response[0], 'integrated positive response')
    for e,(_,_,t) in enumerate(edges):
        require(bridge[e] == t*t/(1-t*t)*contacts[e], 'even bridge finite-energy coefficient')
        COUNTS['edge_bridge_contact_identities'] += 1
    return response, bridge


def total_current_check(model, expected_nu, expected_bridge):
    """A separate 2K total-current allocation, with all multiplicities summed."""
    n, edges, w = model.n, model.edges, model.w
    quads = defaultdict(list)
    ix = [i for i in range(n) if w[i]]
    for x,y,z,t in itertools.product(ix, repeat=4):
        bd = (1<<x)^(1<<y)^(1<<z)^(1<<t)
        quads[bd].append((x,y,z,t,w[x]*w[y]*w[z]*w[t]))
    hist = defaultdict(Q)
    bridges = [Q(0)]*len(edges)
    z0 = normalization = connected = Q(0)
    for labels in itertools.product((0,1,2), repeat=len(edges)):
        mass, boundary, mask = 1,0,0
        for e,(kind,(i,j,t)) in enumerate(zip(labels,edges)):
            a,b = t.numerator,t.denominator
            mass *= (b*b-a*a,2*a*a,2*a*b)[kind]
            if kind:
                mask |= 1<<e
            if kind==2:
                boundary ^= (1<<i)|(1<<j)
        if not mass:
            continue
        comp = model.components(mask)
        mass *= 2**len(set(comp))
        if boundary==0:
            z0 += mass
        for x,y,z,t,w4 in quads[boundary]:
            if comp[x] != comp[y] or comp[z] != comp[t]:
                continue
            term = mass*w4
            normalization += term
            if comp[x] != comp[z]:
                hist[comp[x],comp[z]] += term
            else:
                connected += term
                for e,kind in enumerate(labels):
                    if kind != 1:
                        continue
                    cut = model.components(mask ^ (1<<e))
                    if cut[x]==cut[y] and cut[z]==cut[t] and cut[x]!=cut[z]:
                        bridges[e] += term
            COUNTS['total_current_source_allocations'] += 1
        COUNTS['total_current_support_parity_states'] += 1
    require(normalization == z0*model.V**2, 'separate two-current normalizer')
    require(connected/normalization == model.delta, 'separate physical connection probability')
    hist = {st:p/normalization for st,p in hist.items()}
    require(hist == expected_nu, 'separate physical component-pair law')
    require([p/normalization for p in bridges] == expected_bridge, 'separate bridge count')
    COUNTS['independent_current_reconstructions'] += 1


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--write-results',type=Path)
    args=parser.parse_args()
    t=Q(1,3)
    square=[(0,1,t),(1,2,t),(2,3,t),(3,0,t)]
    cases=[
        ('isolated',1,[],[1]),
        ('edge',2,[(0,1,Q(1,2))],[1,1]),
        ('path_hidden',3,[(0,1,Q(1,2)),(1,2,Q(1,3))],[1,0,2]),
        ('triangle',3,[(0,1,Q(1,3)),(1,2,Q(1,2)),(0,2,Q(1,4))],[1,2,1]),
        ('star',4,[(0,i,Q(1,2)) for i in (1,2,3)],[1,1,2,1]),
        ('square',4,square,[1,1,1,1]),
        ('square_leaf',5,square+[(0,4,Q(1,2))],[1,0,0,2,1]),
        ('shared_squares',6,square+[(1,4,t),(4,5,t),(5,2,t)],[1,1,1,1,1,1]),
        ('disconnected_zero',4,[(0,1,Q(1,2)),(1,2,Q(0)),(2,3,Q(1,3))],[1,2,0,1])]
    examples=[]
    for name,n,edges,w in cases:
        model=Model(n,edges,w)
        nu,contacts=packing(model)
        polynomial,bridges=parity_response(model,nu,contacts)
        total_current_check(model,nu,bridges)
        native_mean = sum(bridges,Q(0))
        weighted_contact = sum((t*t/(1-t*t)*contacts[e] for e,(_,_,t) in enumerate(edges)),Q(0))
        if native_mean and model.delta < 1:
            contact_accepted = weighted_contact/(1-model.delta)
            conditional_bridges = native_mean/model.delta
            require(model.delta == contact_accepted/(contact_accepted+conditional_bridges),
                    'physical defect as contact/pivotal ratio')
            COUNTS['contact_pivotal_ratio_identities'] += 1
        else:
            contact_accepted = conditional_bridges = None
        examples.append({'model':name,'defect':str(model.delta),
                         'accepted_weighted_contact':None if contact_accepted is None else str(contact_accepted),
                         'mean_bridges_given_physical_meeting':None if conditional_bridges is None else str(conditional_bridges),
                         'response_coefficients':[str(x) for x in polynomial],
                         'native_bridge_mean':str(sum(bridges,Q(0))),
                         'sequential_edge_contact_mass':str(sum(contacts,Q(0)))})
    require(examples[1]['response_coefficients']==['7/9','1/18'], 'single-edge exact response')
    require(examples[1]['native_bridge_mean']=='1/18', 'single-edge bridge coefficient')
    triangle_curve=list(map(Q,examples[3]['response_coefficients']))
    path_curve=list(map(Q,examples[2]['response_coefficients']))
    triangle_second=value(differentiate(differentiate(triangle_curve)),1)
    path_second=value(differentiate(differentiate(path_curve)),1)
    require(triangle_second==Q(-11,18225), 'no universal convexity')
    require(path_second==Q(4,289), 'no universal concavity')
    fixed_paths=[]
    for length in (1,2,4,8,16):
        p=Q(1,4)
        # Both currents sourceless; repeated marked roots at opposite ends.
        polynomial=[Q(0)]*length+[p**length]
        require(value(differentiate(polynomial),1)/value(polynomial,1)==length,
                'no endpoint-uniform bridge multiplicity constant')
        fixed_paths.append({'length':length,'connection':str(p**length),
                            'conditional_bridge_count':length})
    # Actual K differentiation also changes source/parity weights.
    t=Q(1,2)
    thermal=(1-t*t)/(1+t)**2
    require(thermal==Q(1,3) and thermal!=Q(1,18),'sprinkling is not a thermal derivative')
    report={'baseline':BASELINE,'arithmetic':'Integer/Fraction; no cutoff in current multiplicities.',
            'models':len(cases),'counts':dict(sorted(COUNTS.items())),
            'examples':examples,'fixed_endpoint_path_guard':fixed_paths,
            'single_edge_thermal_K_derivative':str(thermal),
            'curvature_guards':{'triangle_at_one':str(triangle_second),'path_at_one':str(path_second)},
            'all_checks_passed':True,
            'scope':'Finite source-averaged local identities and frozen-parity connection flow. No uniform pivotal multiplicity, critical contact lower bound, or conformal limit is certified.',
            'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    text=json.dumps(report,indent=2,sort_keys=True)+'\n'
    if args.write_results:
        args.write_results.parent.mkdir(parents=True,exist_ok=True)
        args.write_results.write_text(text)
    print(text,end='')


if __name__=='__main__':
    main()
