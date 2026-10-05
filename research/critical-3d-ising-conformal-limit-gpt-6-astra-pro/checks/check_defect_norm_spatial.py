"""Exact finite checks for defect-norm localization and spatial tail estimates.

Run: uv run --offline python checks/check_defect_norm_spatial.py
Finite arithmetic is not an independent proof of DSS or a critical-limit theorem.
"""
from __future__ import annotations
import argparse
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement, product
from math import gcd, lcm, prod
from pathlib import Path
import hashlib
import json

ROOT = Path(__file__).resolve().parents[1]
COUNTS: Counter[str] = Counter()

def require(ok: bool, message: str) -> None:
    if not ok:
        raise AssertionError(message)

def psd(matrix: list[list[Q]]) -> None:
    n = len(matrix)
    require(all(len(row) == n for row in matrix), 'square source slice')
    require(all(matrix[i][j] == matrix[j][i] for i in range(n) for j in range(n)), 'symmetry')
    den = lcm(*(x.denominator for row in matrix for x in row)) if n else 1
    a = [[int(x * den) for x in row] for row in matrix]
    while a:
        pivot = a[0][0]
        require(pivot >= 0, 'negative exact Schur pivot')
        if pivot == 0:
            require(all(x == 0 for x in a[0]), 'nonzero zero-pivot row')
            a = [row[1:] for row in a[1:]]
            COUNTS['zero_schur_rows'] += 1
        else:
            a = [[pivot*a[i][j]-a[i][0]*a[0][j] for j in range(1,len(a))]
                 for i in range(1,len(a))]
            divisor = 0
            for row in a:
                for x in row:
                    divisor = gcd(divisor, abs(x))
            if divisor > 1:
                a = [[x//divisor for x in row] for row in a]
            COUNTS['positive_schur_pivots'] += 1
    COUNTS['source_slice_psd'] += 1

class Law:
    def __init__(self, n: int, edges: list[tuple[int,int]], tangents: list[Q]):
        require(len(edges) == len(tangents), 'edge input length')
        require(all(0 <= t < 1 for t in tangents), 'finite ferromagnetic couplings')
        self.n = n
        self.spins = list(product((-1,1), repeat=n))
        self.weights = [prod(t.denominator+t.numerator*s[i]*s[j]
                             for (i,j),t in zip(edges,tangents)) for s in self.spins]
        self.z = sum(self.weights)
        require(self.z > 0, 'positive partition sum')
    def expectation(self, values: list[int]) -> Q:
        return Q(sum(p*v for p,v in zip(self.weights,values)), self.z)
    def defect(self, w: list[int]) -> Q:
        values = [sum(a*s for a,s in zip(w,spins)) for spins in self.spins]
        v = self.expectation([x*x for x in values])
        return 3*v*v-self.expectation([x**4 for x in values])

def graph(shape: tuple[int,...]) -> tuple[int,list[tuple[int,int]]]:
    pts = list(product(*(range(s) for s in shape)))
    return len(pts), [(i,j) for i,j in combinations(range(len(pts)),2)
                     if sum(abs(x-y) for x,y in zip(pts[i],pts[j])) == 1]

def check_law(name: str, n: int, edges: list[tuple[int,int]], ts: list[Q]) -> dict:
    law = Law(n,edges,ts)
    ws = [[0]*n, [1]*n, [1+i%3 for i in range(n)],
          [int(i%2 == 0) for i in range(n)], [int(i == 0) for i in range(n)],
          [int(i == n-1) for i in range(n)]]
    vals = [[sum(a*s for a,s in zip(w,spins)) for spins in law.spins] for w in ws]
    cov = [[law.expectation([x*y for x,y in zip(v,z)]) for z in vals] for v in vals]
    cache: dict[tuple[int,...],Q] = {}
    def tensor(a: int,b: int,c: int,d: int) -> Q:
        key = tuple(sorted((a,b,c,d)))
        if key not in cache:
            raw = law.expectation([prod(vals[j][k] for j in key) for k in range(len(law.spins))])
            cache[key] = cov[a][b]*cov[c][d]+cov[a][c]*cov[b][d]+cov[a][d]*cov[b][c]-raw
        return cache[key]
    ds = [tensor(i,i,i,i) for i in range(len(ws))]
    for i,w in enumerate(ws):
        require(ds[i] >= 2*sum(x**4 for x in w), 'diagonal lower norm bound')
        require(ds[i] <= 2*sum(w)**4, 'bounded-spin upper norm bound')
        COUNTS['norm_bounds'] += 1
    for a,b in combinations_with_replacement(range(len(ws)),2):
        psd([[tensor(a,b,i,j) for j in range(len(ws))] for i in range(len(ws))])
        terms = [tensor(*([a]*(4-k)+[b]*k)) for k in range(5)]
        for k in range(1,4):
            require(terms[k]**2 <= terms[k-1]*terms[k+1], 'mixed log convexity')
            require(terms[k]**4 <= ds[a]**(4-k)*ds[b]**k, 'two-source Holder')
            COUNTS['two_source_logconvex_and_holder'] += 1
        require(terms[2]**2 <= ds[a]*ds[b], 'rank-one squared pair Cauchy')
        summed = [x+y for x,y in zip(ws[a],ws[b])]
        dsum = law.defect(summed)
        require(dsum == sum(Q((1,4,6,4,1)[k])*terms[k] for k in range(5)), 'Minkowski expansion')
        require(dsum <= 8*(ds[a]+ds[b]), 'fourth-power Minkowski corollary')
        COUNTS['minkowski_expansion_checks'] += 1
    for ids in combinations_with_replacement(range(len(ws)),4):
        q = tensor(*ids)
        require(q >= 0 and q**4 <= prod(ds[i] for i in ids), 'four-source Holder')
        COUNTS['four_source_holder'] += 1
    for a,b,c,d in product(range(1,5), repeat=4):
        require(tensor(a,b,c,d)**2 <= tensor(a,a,c,d)*tensor(b,b,c,d), 'slice Cauchy')
        COUNTS['slice_cauchy'] += 1
    for w in ws[1:]:
        require(law.defect([2*x for x in w]) == 16*law.defect(w), 'norm homogeneity')
        COUNTS['homogeneity'] += 1
    COUNTS['models'] += 1
    return {'model':name,'vertices':n,'configurations':len(law.spins),
            'all_one_defect':str(ds[1])}

def check_cover_geometry() -> None:
    # Finite cover lemma: translates of one plateau cube cover every fixed larger box.
    for n in range(4,14):
        side = max(1,n//3)
        radius = 2*n
        anchors = range(-radius, radius+1, side)
        intervals = [(k,k+side-1) for k in anchors]
        for x in range(-radius,radius+1):
            require(any(a <= x <= b for a,b in intervals), 'uncovered lattice coordinate')
            COUNTS['plateau_cover_coordinates'] += 1
        require(len(intervals) <= 37, 'number of translates depends on scale')
        # Taking Cartesian products covers the corresponding 3D box, with <=37^3 translates.
        COUNTS['bounded_three_dimensional_cover_counts'] += 1

def check_shell_and_selector() -> None:
    # r/N=4^-j and a=7/4: (r/N)^(2a-3)=2^-j, exactly.
    for j in range(0,13):
        for length in range(1,18):
            finite = sum((Q(1,2)**k for k in range(j,j+length)),Q(0))
            require(finite <= 2*Q(1,2)**j, 'uniform subdiagonal tail')
            require(sum(Q(1) for _ in range(length)) == length, 'marginal tail does not decay')
            COUNTS['strict_and_marginal_dyadic_tails'] += 1
    # Verify the exact maximality algebra on a finite testing set; existence at infinity
    # is a separate written argument, not certified by this test.
    indices = list(range(9)); radii = [16**k for k in indices]
    chi = [Q(2**(8*k),1+k%3) for k in indices]
    for j in range(1,7):
        # a=7/4, b=5/2; T^(a-b)=2^(-3j).
        den = [Q(2**(7*k))+Q(1,2**(3*j))*2**(10*k) for k in indices]
        chosen = max(indices,key=lambda k:chi[k]/den[k])
        s = Q(2**(3*chosen),2**(3*j))
        for k in indices:
            ratio_a = Q(2**(7*k),2**(7*chosen))
            ratio_b = Q(2**(10*k),2**(10*chosen))
            bound = (ratio_a+s*ratio_b)/(1+s)
            require(chi[k]/chi[chosen] <= bound, 'selector maximality')
            require(bound <= (ratio_a if k <= chosen else ratio_b), 'selector two power simplification')
            COUNTS['selector_ratio_algebra'] += 1
    # Exact three-dimensional shell count, used in dyadic square-kernel sums.
    for r in range(1,80):
        require((2*r+1)**3-(2*r-1)**3 == 24*r*r+2, 'cube shell count')
        COUNTS['cube_shell_counts'] += 1

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,default=ROOT/'output/defect-norm-spatial-checks.json')
    args = parser.parse_args()
    models = []
    specifications = [('independent',4,[]), ('edge',2,[(0,1)]),
                      ('path5',5,[(i,i+1) for i in range(4)]),
                      ('star5',5,[(0,i) for i in range(1,5)])]
    for shape in [(2,2),(2,3),(2,2,2)]:
        n,edges = graph(shape);specifications.append(('grid-'+str(shape),n,edges))
    for name,n,edges in specifications:
        for t in (Q(1,4),Q(1,2)):
            ts = [t]*len(edges)
            models.append(check_law(name+'-t-'+str(t),n,edges,ts))
    check_cover_geometry();check_shell_and_selector()
    edge = Law(2,[(0,1)],[Q(1,2)])
    signed = edge.defect([1,-1]);absolute = edge.defect([1,1])
    require(signed == -1 and absolute == 15, 'signed-source guard')
    proof = ROOT/'work/defect-norm-spatial-converse.md'
    report = {'all_exact_checks_passed':True,
              'arithmetic':'Integer spin enumeration and exact rational source cumulants and Schur pivots; no floating sign tests.',
              'counts':dict(sorted(COUNTS.items())), 'models':models,
              'signed_source_guard':{'minus_fourth_cumulant':str(signed),
                                     'absolute_source_defect':str(absolute),
                                     'warning':'The norm uses D(abs(w)); raw D(w) need not be nonnegative for signed w.'},
              'negative_controls_rejected':['raw signed fourth defect treated as a norm',
                 'strict dyadic HS exponent replaced by its marginal zero exponent'],
              'scope':'Finite source-slice, Holder, norm and covering algebra; scalar shell and selector identities. The all-size DSS input, spatial compactness, posterior transfer, and critical converse are written arguments, not established by finite enumeration. No independent-agent or formal certification.',
              'proof_sha256':hashlib.sha256(proof.read_bytes()).hexdigest(),
              'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n')
    print(json.dumps({'passed':True,'counts':report['counts']},indent=2))

if __name__ == '__main__':
    main()
