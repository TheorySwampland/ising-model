"""Exact untruncated checks for exterior sources of a restricted mixed component.

Run: uv run --offline python checks/check_restricted_boundary_sources.py --output <path>
Pythagorean rational edge tangents make cosh and sinh rational. The three states
0, positive-even, odd sum every current multiplicity exactly; no cutoff is used.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
import hashlib
import json
from pathlib import Path


def require(ok, message):
    if not ok:
        raise AssertionError(message)


def run_model(name, n, edges, tangents, seches, domain, root=0):
    require(root in domain, 'root outside domain')
    for t, s in zip(tangents, seches):
        require(0 <= t < 1 and s > 0 and t*t+s*s == 1, 'invalid exact coupling')
    full = (1 << n)-1
    dm = sum(1 << x for x in domain)
    outside = full ^ dm

    def ids(vertices):
        return tuple(i for i, (a,b) in enumerate(edges)
                     if vertices >> a & 1 and vertices >> b & 1)

    def parity(edge_ids, state):
        result = 0
        for j, label in zip(edge_ids, state):
            if label == 2:
                a,b = edges[j]
                result ^= (1 << a) ^ (1 << b)
        return result

    @lru_cache(None)
    def rows(edge_ids):
        out = []
        for state in product(range(3), repeat=len(edge_ids)):
            weight = F(1)
            for j, label in zip(edge_ids, state):
                weight *= (F(1), (1-seches[j])/seches[j], tangents[j]/seches[j])[label]
            if weight:
                out.append((state, parity(edge_ids, state), weight))
        return tuple(out)

    @lru_cache(None)
    def spin_partition(vertices, sources):
        if sources & ~vertices or sources.bit_count() % 2:
            return F(0)
        verts = [x for x in range(n) if vertices >> x & 1]
        value = F(0)
        for signs in product((-1,1), repeat=len(verts)):
            sig = dict(zip(verts, signs))
            w = F(1)
            for j in ids(vertices):
                a,b = edges[j]
                w *= (1+tangents[j]*sig[a]*sig[b])/seches[j]
            for x in verts:
                if sources >> x & 1:
                    w *= sig[x]
            value += w
        return value/(1 << len(verts))

    def component(occupied, allowed, start):
        seen = 1 << start
        while True:
            old = seen
            for j in occupied:
                a,b = edges[j]
                if not (allowed >> a & 1 and allowed >> b & 1):
                    continue
                if seen >> a & 1 or seen >> b & 1:
                    seen |= (1 << a) | (1 << b)
            if old == seen:
                return seen

    d_ids, h_ids = ids(dm), ids(full)
    d0 = [(st,w) for st,p,w in rows(d_ids) if p == 0]
    h0 = [(st,w) for st,p,w in rows(h_ids) if p == 0]
    require(sum((w for _,w in d0), F(0)) == spin_partition(dm,0), 'D partition oracle')
    require(sum((w for _,w in h0), F(0)) == spin_partition(full,0), 'H partition oracle')
    normalizer = spin_partition(dm,0)*spin_partition(full,0)
    direct = defaultdict(F)
    contact_mass = F(0)
    exposed_source_mass = F(0)
    for ds,dw in d0:
        for hs,hw in h0:
            occupied = {j for j,l in zip(d_ids,ds) if l}
            occupied.update(j for j,l in zip(h_ids,hs) if l)
            S = component(occupied,dm,root)
            remaining_ids = ids(full ^ S)
            exterior = tuple(hs[j] for j in remaining_ids)
            direct[S,exterior] += dw*hw
            exterior_boundary = parity(remaining_ids, exterior)
            contact = bool(component(occupied,full,root) & outside)
            if contact:
                contact_mass += dw*hw
            if exterior_boundary:
                require(contact, 'nonempty exterior sources must certify omitted-set contact')
                exposed_source_mass += dw*hw
    require(sum(direct.values()) == normalizer, 'component partition exhaustiveness')

    checked = signatures = 0
    results = []
    for S in sorted({s for s,_ in direct}):
        inner_ids = ids(S)
        connected = defaultdict(F)
        for ns,np,nw in rows(inner_ids):
            if np:
                continue
            for ms,mp,mw in rows(inner_ids):
                occ = {j for j,l in zip(inner_ids,ns) if l}
                occ.update(j for j,l in zip(inner_ids,ms) if l)
                if component(occ,S,root) == S:
                    connected[mp] += nw*mw
        cross_ids = tuple(j for j,(a,b) in enumerate(edges)
                          if (S >> a & 1 and outside >> b & 1)
                          or (S >> b & 1 and outside >> a & 1))
        boundary = defaultdict(F)
        for state,p,w in rows(cross_ids):
            boundary[p & S, p & outside] += w
        coefficient = defaultdict(F)
        for (A,B), mass in boundary.items():
            coefficient[B] += connected[A]*mass
        dm_rest, hm_rest = dm ^ S, full ^ S
        rest_ids = ids(hm_rest)
        total = sum((mass for (s,_),mass in direct.items() if s == S), F(0))
        predicted_total = spin_partition(dm_rest,0)*sum(
            (c*spin_partition(hm_rest,B) for B,c in coefficient.items()), F(0))
        require(total == predicted_total, f'{name}: component normalization')
        zero_mass = F(0)
        television = F(0)
        for state,B,w in rows(rest_ids):
            predicted = spin_partition(dm_rest,0)*w*coefficient[B]
            actual = direct.get((S,state),F(0))
            require(actual == predicted, f'{name}: full exterior state factorization')
            probability = actual/total
            free = w/spin_partition(hm_rest,0) if B == 0 else F(0)
            television += abs(probability-free)/2
            if B == 0:
                zero_mass += probability
            checked += 1
        require(television == 1-zero_mass, f'{name}: exact TV equals induced-source mass')
        require(all(not (B & ~outside) or c == 0 or spin_partition(hm_rest,B) == 0
                    for B,c in coefficient.items()), 'sources outside H minus D')
        if outside.bit_count() <= 1:
            require(television == 0, 'single exterior vertex guard')
        for B,c in coefficient.items():
            if c*spin_partition(hm_rest,B):
                require(B.bit_count() % 2 == 0, 'even total exterior source parity')
                signatures += 1
        results.append({'component_vertices': [x for x in range(n) if S >> x & 1],
                        'component_probability': str(total/normalizer),
                        'nonempty_exterior_source_probability': str(television)})
    averaged_tv = sum((F(r['component_probability'])*F(r['nonempty_exterior_source_probability'])
                       for r in results), F(0))
    require(averaged_tv == exposed_source_mass/normalizer <= contact_mass/normalizer,
            'averaged TV gives a contact lower certificate')
    return {'model': name, 'vertices': n, 'edges': len(edges), 'domain': list(domain),
            'averaged_exterior_TV': str(averaged_tv),
            'omitted_set_contact_probability': str(contact_mass/normalizer),
            'untruncated_current_pair_states': len(d0)*len(h0),
            'exterior_state_identities': checked, 'feasible_source_signatures': signatures,
            'components': results}


def run():
    e = F(3,5); s = F(4,5)
    graphs = [
        ('whole_path',4,[(0,1),(1,2),(2,3)],(0,1,2,3)),
        ('square_two_vertex_domain',4,[(0,1),(1,2),(2,3),(3,0)],(0,1)),
        ('square_three_vertex_domain',4,[(0,1),(1,2),(2,3),(3,0)],(0,1,2)),
        ('six_cycle',6,[(0,1),(1,2),(2,3),(3,4),(4,5),(5,0)],(0,1,2)),
        ('tetrahedron_one_hidden_vertex',4,[(i,j) for i in range(4) for j in range(i+1,4)],(0,1,2)),
        ('two_hidden_vertices',5,[(0,1),(1,2),(2,3),(3,4),(4,0),(1,4)],(0,1,2)),
    ]
    records = [run_model(name,n,edges,[e]*len(edges),[s]*len(edges),D)
               for name,n,edges,D in graphs]
    # An independent all-t closed form, checked at distinct rational couplings.
    square_checks = []
    for t,c in ((F(3,5),F(4,5)),(F(5,13),F(12,13)),(F(8,17),F(15,17))):
        result = run_model('square_closed_form',4,graphs[1][2],[t]*4,[c]*4,(0,1))
        item = next(r for r in result['components'] if r['component_vertices']==[0,1])
        require(F(item['component_probability']) == t*t*(1+t*t)/(1+t**4), 'square event probability')
        require(F(item['nonempty_exterior_source_probability']) == t*t/(1+t*t), 'square source probability')
        require(t*t/(1+t*t)>0, 'false sourceless-exterior shortcut must fail')
        square_checks.append({'tangent':str(t),'sech':str(c),
                              'conditional_odd_exterior_probability':str(t*t/(1+t*t)),
                              'sourceless_exterior_odd_probability':'0'})
    return {'research_date':'2026-10-06',
            'scope':'Exact finite conditional-law identity and false free-exterior shortcut only; no mixed triangle or critical theorem certified.',
            'models':records,'square_counterchecks':square_checks,
            'totals':{k:sum(r[k] for r in records) for k in
                      ('untruncated_current_pair_states','exterior_state_identities','feasible_source_signatures')},
            'negative_control':'Replacing the conditional H-current exterior by a sourceless free current predicts zero rather than t^2/(1+t^2) on the square.',
            'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    text=json.dumps(run(),indent=2)+'\n'
    if args.output:
        args.output.parent.mkdir(parents=True,exist_ok=True)
        args.output.write_text(text)
    print(text,end='')


if __name__=='__main__':
    main()
