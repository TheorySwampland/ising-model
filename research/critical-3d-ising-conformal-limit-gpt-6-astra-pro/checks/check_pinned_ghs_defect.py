"""Exact finite regressions for one-spin GHS and separated fourth defects.

Run: uv run --offline python checks/check_pinned_ghs_defect.py
No Monte Carlo, floating arithmetic, or numerical critical coupling is used.
These checks support finite identities, not an infinite-volume theorem.
"""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction as Q
import hashlib
from itertools import combinations, combinations_with_replacement, product
import json
from math import factorial, prod
from pathlib import Path

UNIT = Path(__file__).resolve().parents[1]
PROOF = UNIT / 'work/pinned-ghs-macroscopic-defect.md'


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def xor_mask(ids: tuple[int, ...]) -> int:
    out = 0
    for i in ids:
        out ^= 1 << i
    return out


def transform(weights: list[int]) -> list[int]:
    out = weights.copy()
    size = 1
    while size < len(out):
        for start in range(0, len(out), 2 * size):
            for j in range(start, start + size):
                a, b = out[j], out[j + size]
                out[j], out[j + size] = a + b, a - b
        size *= 2
    return out


def box(shape: tuple[int, int, int]):
    coords = list(product(*(range(s) for s in shape)))
    edges = [(i, j) for i, j in combinations(range(len(coords)), 2)
             if sum(abs(a-b) for a, b in zip(coords[i], coords[j])) == 1]
    return coords, edges


def table(n: int, edges: list[tuple[int, int]], ts: list[Q]):
    require(len(ts) == len(edges) and all(0 <= t < 1 for t in ts), 'finite ferro couplings')
    spins = [tuple(1-2*((mask >> i) & 1) for i in range(n)) for mask in range(1 << n)]
    weights = [prod(t.denominator + t.numerator*s[i]*s[j]
                    for (i, j), t in zip(edges, ts)) for s in spins]
    c = transform(weights)
    z = sum(weights)
    require(c[0] == z > 0, 'partition sum')
    require(all(c[m] == 0 for m in range(1 << n) if m.bit_count() % 2), 'zero-field symmetry')
    g = [[c[(1 << i) ^ (1 << j)] for j in range(n)] for i in range(n)]
    return spins, weights, c, z, g


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=UNIT / 'output/pinned-ghs-defect-checks.json')
    args = parser.parse_args()
    counts = Counter()
    models = []
    for shape in ((4,1,1), (2,2,1), (3,2,1), (2,2,2), (2,2,3)):
        coords, edges = box(shape)
        for t in (Q(1,8), Q(1,3), Q(1,2), Q(3,4)):
            models.append((f'box-{shape}-t-{t}', coords, edges, [t]*len(edges)))
    coords, edges = box((2,2,2))
    models.append(('inhomogeneous-cube', coords, edges,
                   [Q(0) if i % 4 == 0 else Q(1,5) if i % 4 == 1 else Q(2,3)
                    for i in range(len(edges))]))
    models.append(('independent-four', [(i,0,0) for i in range(4)], [], []))
    examples = []
    sum_star_counterexample = None
    for name, coords, edges, ts in models:
        n = len(coords)
        spins, weights, c, z, g = table(n, edges, ts)
        pinned = []
        for x in range(n):
            pw = [2*weight if s[x] == 1 else 0 for weight, s in zip(weights, spins)]
            pc = transform(pw)
            require(sum(pw) == z, 'pin event has probability one half')
            # All products are checked, not only those entering the inequality.
            for mask in range(1 << n):
                require(pc[mask] == c[mask] + c[mask ^ (1 << x)], 'direct pin versus spin-flip conditioning')
                counts['direct_pin_product_identities'] += 1
            pinned.append((pw, pc))
            for a, b, d in combinations_with_replacement(range(n), 3):
                k3 = (pc[xor_mask((a,b,d))]*z*z
                      - (pc[1 << a]*pc[xor_mask((b,d))]
                         + pc[1 << b]*pc[xor_mask((a,d))]
                         + pc[1 << d]*pc[xor_mask((a,b))])*z
                      + 2*pc[1 << a]*pc[1 << b]*pc[1 << d])
                neg_u = (g[x][a]*g[b][d] + g[x][b]*g[a][d]
                         + g[x][d]*g[a][b] - c[xor_mask((x,a,b,d))]*z)
                star = g[x][a]*g[x][b]*g[x][d]
                require(k3 == -neg_u*z + 2*star, 'pinned third cumulant identity')
                require(k3 <= 0 and neg_u*z >= 2*star >= 0, 'GHS and anchored star lower bound')
                counts['pinned_triple_and_star_checks'] += 1
                if x in (a,b,d):
                    require(k3 == 0, 'pinned constant has zero cumulant')
                    counts['constant_pin_checks'] += 1

        for w in ([1]*n, [(i % 3)+1 for i in range(n)],
                  [1 if i in (0,n-1) else 0 for i in range(n)]):
            m = [sum(a*b for a,b in zip(w,s)) for s in spins]
            vnum = sum(t*a*a for t,a in zip(weights,m))
            fourth = sum(t*a**4 for t,a in zip(weights,m))
            dnum = 3*vnum*vnum - fourth*z
            fnum = [sum(g[x][i]*w[i] for i in range(n)) for x in range(n)]
            star_sum = sum(w[x]*fnum[x]**3 for x in range(n))
            remainder = 0
            for x in range(n):
                pw, _ = pinned[x]
                m1 = sum(t*a for t,a in zip(pw,m))
                m2 = sum(t*a*a for t,a in zip(pw,m))
                m3 = sum(t*a**3 for t,a in zip(pw,m))
                k3 = m3*z*z-3*m1*m2*z+2*m1**3
                require(k3 <= 0, 'weighted pinned GHS')
                remainder -= w[x]*k3
                counts['weighted_pinned_cumulants'] += 1
            require(dnum*z == 2*star_sum+remainder, 'exact source decomposition')
            require(star_sum*sum(w)**2 >= vnum**3, 'source Jensen')
            require(dnum*z*sum(w)**2 >= 2*vnum**3, 'sharp Ising saturation lower bound')
            counts['source_decompositions_and_sharp_bounds'] += 1
            if name == 'independent-four' and w == [1]*n:
                require(dnum*z*sum(w)**2 == 2*vnum**3, 'independent equal source equality')

        # Four genuinely different source sets. Integrals from the full fourth
        # tensor are checked against direct products of random block sums.
        groups = [[i for i in range(n) if i % 4 == j] for j in range(4)]
        ws = [[1 if i in group else 0 for i in range(n)] for group in groups]
        fs = [[sum(g[x][i]*wj[i] for i in range(n)) for x in range(n)] for wj in ws]
        block_m = [[sum(wi*si for wi,si in zip(wj,s)) for s in spins] for wj in ws]
        mixed2 = {(i,j):sum(t*mi*mj for t,mi,mj in zip(weights,block_m[i],block_m[j]))
                  for i,j in combinations(range(4),2)}
        mixed4 = sum(weight*prod(block_m[j][k] for j in range(4)) for k,weight in enumerate(weights))
        mixed_d = (mixed2[0,1]*mixed2[2,3]+mixed2[0,2]*mixed2[1,3]
                   +mixed2[0,3]*mixed2[1,2]-mixed4*z)
        mixed_star = sum(ws[0][x]*fs[1][x]*fs[2][x]*fs[3][x] for x in range(n))
        tensor_sum = 0
        for ids in product(*groups):
            a,b,d,e = ids
            nu = (g[a][b]*g[d][e]+g[a][d]*g[b][e]+g[a][e]*g[b][d]-c[xor_mask(ids)]*z)
            tensor_sum += nu
            if g[a][b]*g[d][e] > 0:
                require(nu*z >= 2*g[a][b]*g[a][d]*g[a][e], 'physical two-current ratio lower bound')
                counts['physical_ratio_checks'] += 1
            four_stars = sum(prod(g[x][y] for j,y in enumerate(ids) if j != i) for i,x in enumerate(ids))
            if nu*z < 2*four_stars and sum_star_counterexample is None:
                sum_star_counterexample = {'model':name,'marks':list(ids),
                    'negative_U4':str(Q(nu,z*z)), 'twice_sum_of_four_stars':str(Q(2*four_stars,z**3))}
        require(mixed_d == tensor_sum and mixed_d*z >= 2*mixed_star, 'mixed pin lower bound')
        # At r=0 all assignments of the four disjoint groups contribute with
        # multiplicity 24; other distinct-label assignments may also contribute.
        all_distinct = 0
        for a,b,d,e in combinations(range(n),4):
            ids = (a,b,d,e)
            nu = g[a][b]*g[d][e]+g[a][d]*g[b][e]+g[a][e]*g[b][d]-c[xor_mask(ids)]*z
            all_distinct += 24*nu
        require(all_distinct >= 24*mixed_d, '24 disjoint assignments and original source denominator')
        counts['mixed_and_masked_source_checks'] += 1
        if name == 'box-(2, 2, 2)-t-1/2':
            examples.append({'model':name, 'mixed_defect':str(Q(mixed_d,z*z)),
                             'mixed_star_lower':str(Q(2*mixed_star,z**3))})
        counts['models'] += 1

    require(sum_star_counterexample is not None, 'unallocated star-sum guard must have a witness')
    # A four-source path is all distinct with source scale 3. Only 24 of 4^4
    # unweighted labelled choices are distinct, so renormalizing that mask is
    # demonstrably a different quantity, even at a strictly positive coupling.
    t = Q(1,2)
    wv = sum(t**abs(i-j) for i in range(4) for j in range(4))
    raw_sep = 24*t**4/(wv*wv)
    source_sep_mass = 8*(t*t + 2*t**4)/(wv*wv)
    require(0 < source_sep_mass < 1 and raw_sep/source_sep_mass > raw_sep,
            'conditional mask probability is not the original joint probability')

    # Inner free/wired two-point certificates tested against actual outer
    # fourth cumulants. Quotient loops are constants, and parallel edges stay.
    for shape in ((8,1,1),(3,2,2)):
        coords, edges = box(shape)
        n = len(coords)
        selected = [i for i,p in enumerate(coords) if (1 <= p[0] <= 6 if shape[1] == 1 else p[0] <= 1)]
        mapping = {old:j for j,old in enumerate(selected)}
        boundary = {i if i in mapping else j for i,j in edges if (i in mapping) != (j in mapping)}
        src = [i for i in selected if i not in boundary][:4]
        require(len(src) == 4, 'four interior sources')
        for t in (Q(1,8),Q(1,2),Q(3,4)):
            _,_,cc,zz,gg = table(n,edges,[t]*len(edges))
            ie = [(mapping[i],mapping[j]) for i,j in edges if i in mapping and j in mapping]
            _,_,_,zf,gf = table(len(selected),ie,[t]*len(ie))
            internal_b = {mapping[i] for i in boundary}
            quotient = {i:0 for i in internal_b}
            for i in range(len(selected)):
                if i not in quotient:
                    quotient[i] = max(quotient.values(), default=-1)+1
            qe = [(quotient[i],quotient[j]) for i,j in ie if quotient[i] != quotient[j]]
            _,_,_,zw,gw = table(max(quotient.values())+1,qe,[t]*len(qe))
            a,b,d,e = src
            negu = gg[a][b]*gg[d][e]+gg[a][d]*gg[b][e]+gg[a][e]*gg[b][d]-cc[xor_mask(tuple(src))]*zz
            vh = Q(sum(gg[i][j] for i in src for j in src),zz)
            vw = Q(sum(gw[quotient[mapping[i]]][quotient[mapping[j]]] for i in src for j in src),zw)
            fs = [Q(gf[mapping[a]][mapping[i]],zf) for i in (b,d,e)]
            lhs = 12*Q(negu,zz*zz)/(vh*vh)
            rhs = 24*prod(fs)/(vw*vw)
            require(vh <= vw and 0 < rhs <= lhs, 'exterior-uniform free/wired certificate')
            counts['finite_exterior_certificate_checks'] += 1

    # Fixed geometry of four bumps and rounding the regular annulus scale.
    for ell in (Q(1,8),Q(1,3),Q(2,3),Q(5,4),Q(7,3)):
        for power in range(4,15):
            m = 2**power
            x = Q(m)/ell
            n = (2*x.numerator+x.denominator)//(2*x.denominator)
            require(n > 0 and Q(4,5)*ell*n > Q(m,2) and Q(6,5)*ell*n < 4*m,
                    'all six square bump separations lie in regular annulus')
            counts['regular_annulus_rounding_checks'] += 1

    # Exponents are exact rational arithmetic, not fitted critical data.
    require(Q(12)-Q(6)-3 == 3 and Q(2)+Q(3,2) == Q(7,2), 'all-scale exponent bookkeeping')
    require(3-2*Q(7,2) == -4 and 3-Q(4,3)*Q(7,2) == -Q(5,3), 'certificate exponent bounds')
    require(12+3*(-3)-6 == -3 and 3-2 == 1, 'regular-scale chi/N^3 bookkeeping')
    report = {'all_exact_checks_passed':True,
        'arithmetic':'Integer and rational arithmetic only; no fitted exponent, critical simulation or floating sign test.',
        'counts':dict(sorted(counts.items())), 'examples':examples,
        'unallocated_star_sum_counterexample':sum_star_counterexample,
        'mask_normalization_guard':{'joint_separated_meeting':str(raw_sep),
            'source_separation_probability':str(source_sep_mass),
            'meeting_conditioned_on_separation':str(raw_sep/source_sep_mass)},
        'negative_controls_rejected':['sum of all four anchored stars without allocation',
            'conditional-on-separation probability substituted for the unchanged-denominator defect'],
        'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'proof_sha256':hashlib.sha256(PROOF.read_bytes()).hexdigest(),
        'scope':'Finite pin identities, GHS/star and source inequalities, free/wired exterior bounds, placement and normalization guards. General GHS is an attributed input; infinite-state and source-scale conclusions rest on the written proof. No all-history, independent-agent or proof-assistant certification.'}
    text = json.dumps(report, indent=2, sort_keys=True)+'\n'
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(text)
    print(text,end='')


if __name__ == '__main__':
    main()
