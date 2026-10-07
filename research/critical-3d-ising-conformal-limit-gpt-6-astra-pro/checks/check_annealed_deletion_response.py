"""Exact annealed deletion response and trace-normalized kernel checks.

Run: uv run --offline python checks/check_annealed_deletion_response.py --output <path>
All mathematical comparisons use fractions. Inherited raw-current code is
hash checked before import; spin/deleted-domain matrices are summed separately.
No finite calculation certifies a critical scaling limit.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction as Q
import hashlib
import importlib.util
from itertools import product
import json
from pathlib import Path

ORACLE_HASH = 'b5a6410041d5229b25a50eff1a87e9673f855a732871e58c455963b5e0362bcc'


def need(condition: bool, description: str) -> None:
    if not condition:
        raise AssertionError(description)


def oracle_module():
    path = Path(__file__).with_name('check_separator_contact_signature.py')
    need(hashlib.sha256(path.read_bytes()).hexdigest() == ORACLE_HASH,
         'unchanged raw-current oracle, checked before import')
    spec = importlib.util.spec_from_file_location('response_current_oracle', path)
    need(spec is not None and spec.loader is not None, 'oracle import')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def zeros(n):
    return [[Q(0) for _ in range(n)] for _ in range(n)]


def spin_data(n, edges, w, mask):
    """Independent finite spin sum; deleted coordinates are exactly zero."""
    ids = [x for x in range(n) if mask >> x & 1]
    ee = [e for e in edges if (mask >> e[0] & 1) and (mask >> e[1] & 1)]
    g, mixed = zeros(n), zeros(n)
    z = v = fourth = Q(0)
    for signs in product((-1, 1), repeat=len(ids)):
        s = [0] * n
        for x, value in zip(ids, signs):
            s[x] = value
        mass = Q(1)
        for x, y, u, t in ee:
            mass *= Q(u, t) if s[x] == s[y] else Q(t, u)
        m = sum(w[x] * s[x] for x in ids)
        z += mass
        v += mass * m * m
        fourth += mass * m**4
        for x in ids:
            for y in ids:
                g[x][y] += mass * s[x] * s[y]
                mixed[x][y] += mass * m*m * s[x] * s[y]
    return (z / (1 << len(ids)), v / z, fourth / z,
            [[a / z for a in row] for row in g],
            [[a / z for a in row] for row in mixed])


def current_component_law(base, n, edges, w, variance):
    """Raw two-single-current OR convolution, not a fourth-moment prescription."""
    vertices = tuple(range(n))
    table = base.current_table(vertices, edges)
    vacuum = table[0]
    z = sum(vacuum)
    conv = {}
    law = defaultdict(Q)
    pairs = 0
    for a, b in product(vertices, repeat=2):
        if not w[a] * w[b]:
            continue
        parity = (1 << a) ^ (1 << b)
        if parity not in conv:
            conv[parity] = base.or_convolve(
                table.get(parity, (0,) * (1 << len(edges))), vacuum)
        for support, mass in enumerate(conv[parity]):
            if not mass:
                continue
            comp = next(c for c in base.components(vertices, edges, support) if a in c)
            need(b in comp, 'both marks retained, even when equal')
            mask = sum(1 << x for x in comp)
            law[mask] += w[a] * w[b] * mass / (variance * z*z)
        pairs += 1
    need(sum(law.values()) == 1, 'original G-weighted source law normalization')
    return dict(law), pairs


def psd_certificate(matrix):
    """Exact symmetric Schur pivots; zero diagonal must have a zero row."""
    n = len(matrix)
    a = [list(row) for row in matrix]
    need(all(a[i][j] == a[j][i] for i in range(n) for j in range(n)), 'symmetry')
    pivots = []
    for i in range(n):
        p = a[i][i]
        need(p >= 0, 'nonnegative exact Schur pivot')
        pivots.append(str(p))
        if not p:
            need(all(a[i][j] == 0 for j in range(i+1, n)), 'zero pivot has zero remaining row')
            continue
        for j in range(i+1, n):
            for k in range(i+1, n):
                a[j][k] -= a[j][i] * a[i][k] / p
    return pivots


def bilinear(a, x, y):
    return sum(x[i]*a[i][j]*y[j] for i in range(len(x)) for j in range(len(y)))


def matrix_multiply(a, b):
    return [[sum(a[i][k]*b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def run_fixture(base, name, n, edges, source, transitive=False):
    w = tuple(Q(x) for x in source)
    full = (1 << n)-1
    original = spin_data(n, edges, w, full)
    _, v, fourth, g, mixed = original
    f = [sum(g[x][y]*w[y] for y in range(n)) for x in range(n)]
    delta = (3*v*v-fourth)/(2*v*v)
    law, pairs = current_component_law(base, n, edges, w, v)
    deleted = {s: spin_data(n, edges, w, full ^ s)[3] for s in law}
    average = [[sum(p*deleted[s][x][y] for s, p in law.items())
                for y in range(n)] for x in range(n)]
    loss = [[g[x][y]-average[x][y] for y in range(n)] for x in range(n)]
    for x in range(n):
        for y in range(n):
            d4 = v*g[x][y] + 2*f[x]*f[y] - mixed[x][y]
            need(loss[x][y] == d4/(2*v), 'original-current averaged deletion / independent fourth slice')
            need(0 <= loss[x][y] <= f[x]*f[y]/v, 'entrywise loss and Gram upper bound')
        need(loss[x][x] == f[x]*f[x]/v, 'exact one-visit diagonal')
        need(loss[x][x] == sum(p for s,p in law.items() if s >> x & 1), 'diagonal / raw root visits')
    need(bilinear(loss,w,w) == delta*v, 'original source fourth defect')
    root_checks = []
    for x in range(n):
        if not f[x]:
            continue
        row_loss = sum(loss[x][y]*w[y] for y in range(n))/f[x]
        need(0 <= row_loss <= 1 and row_loss**2 <= delta,
             'all-root relative source-potential loss, no rare-source division')
        accepted = {}
        reference = {}
        for state, probability in law.items():
            for y in range(n):
                if w[y]*g[x][y]:
                    reference[(state,y)] = probability*w[y]*g[x][y]/f[x]
                    accepted[(state,y)] = probability*w[y]*deleted[state][x][y]/f[x]
        mass = sum(accepted.values())
        need(mass == 1-row_loss, 'joint hole/one-leg-endpoint survival')
        tv = None
        if mass:
            tv = sum(abs(accepted[key]/mass-value) for key,value in reference.items())/2
            need(tv <= row_loss and tv**2 <= delta, 'normalized one-leg record variation')
        root_checks.append({'root':x,'relative_loss':str(row_loss),
                            'record_TV':None if tv is None else str(tv)})
    pivots = psd_certificate(loss)
    psd_certificate(average)
    # Symmetric density uses square roots; similarity T avoids all radicals.
    ids = [x for x in range(n) if w[x] > 0]
    t = [[loss[x][y]*w[y]/f[y] for y in ids] for x in ids]
    mu = [w[x]*f[x]/v for x in ids]
    need(sum(t[i][i] for i in range(len(ids))) == sum(mu) == 1, 'trace exactly one')
    purity = sum(t[i][j]*t[j][i] for i in range(len(ids)) for j in range(len(ids)))
    need(delta*delta <= purity <= delta, 'both exact purity bounds')
    partitions = [[ids], [[x] for x in ids],
                  [ids[i::2] for i in range(2) if ids[i::2]],
                  [ids[:max(1,len(ids)//2)], ids[max(1,len(ids)//2):]]]
    scores = []
    for cells in partitions:
        cells = [cell for cell in cells if cell]
        capture = Q(0)
        for cell in cells:
            denominator = sum(w[x]*f[x] for x in cell)
            numerator = sum(w[x]*w[y]*loss[x][y] for x in cell for y in cell)
            capture += numerator/denominator
        score_from_holes = Q(0)
        for s,p in law.items():
            score = Q(0)
            for cell in cells:
                den = sum(w[x]*f[x] for x in cell)
                part = sum(w[x]*w[y]*(g[x][y]-deleted[s][x][y]) for x in cell for y in cell)/den
                need(0 <= part <= 1, 'bounded genuine deleted-source variance score')
                score += part
            score_from_holes += p*score
        need(capture == score_from_holes, 'finite-rank score / actual deletion average')
        need(capture*capture <= len(cells)*purity <= len(cells)*delta,
             'rank-capture lower certificate')
        scores.append({'rank':len(cells),'trace_capture':str(capture),
                       'defect_lower':str(capture*capture/len(cells))})
    spectral = None
    if transitive:
        need(all(w[x] == 1 for x in range(n)), 'uniform source in transitive calibration')
        chi = f[0]
        need(all(value == chi for value in f), 'constant susceptibility')
        need(all(sum(row) == delta for row in t), 'Perron row sum equals physical defect')
        lap = zeros(n)
        for x,y,_,_ in edges:
            lap[x][x] += 1; lap[y][y] += 1
            lap[x][y] -= 1; lap[y][x] -= 1
        energy = sum(lap[x][y]*t[y][x] for x in range(n) for y in range(n))
        chi_prime = sum(mixed[x][y]-v*g[x][y] for x,y,_,_ in edges)/n
        need(energy == chi_prime/(chi*chi), 'exact thermal / deletion-spectrum sum rule')
        # Resolvent certificate at rational s; (I+s Lap)^(-1) is PSD.
        # Diagonalise nowhere: exact Gauss-Jordan computes the heat-free certificate.
        for scale in (Q(1,4), Q(1), Q(4)):
            matrix = [[Q(i == j)+scale*lap[i][j] for j in range(n)] for i in range(n)]
            inv = inverse(matrix)
            trace_resolvent = sum(inv[i][i] for i in range(n))
            need(delta*trace_resolvent*(1+scale*energy) >= 1,
                 'Jensen/resolvent lower certificate')
        spectral = {'susceptibility':str(chi),'susceptibility_derivative':str(chi_prime),
                    'laplacian_response_energy':str(energy)}
        if len(edges) == n*(n-1)//2:
            off = (n*delta-1)/(n*(n-1))
            need(all(t[i][j] == (Q(1,n) if i==j else off)
                     for i in range(n) for j in range(n)), 'exchangeable response spectrum')
            need(purity == delta*delta+(1-delta)**2/(n-1), 'exchangeable spectral purity')
    # Finite all-signed-probe validation follows from the exact PSD factors.
    trials = list(product((-1,1),repeat=n))
    for h in trials:
        need(0 <= bilinear(loss,h,h) <= bilinear(g,h,h), 'signed observed covariance sandwich')
    return {'name':name,'vertices':n,'edges':len(edges),'source_support':len(ids),
            'source_pairs':pairs,'components':len(law),'matrix_entries':n*n,
            'signed_probe_checks':len(trials),'variance':str(v),'defect':str(delta),
            'purity_lower':str(purity),'loss_Schur_pivots':pivots,
            'projection_score':scores,'one_leg_response':root_checks,'transitive_sum_rule':spectral}


def inverse(a):
    n=len(a)
    b=[list(row)+[Q(i==j) for j in range(n)] for i,row in enumerate(a)]
    for i in range(n):
        j=next(j for j in range(i,n) if b[j][i])
        b[i],b[j]=b[j],b[i]
        d=b[i][i];b[i]=[x/d for x in b[i]]
        for j in range(n):
            if j != i:
                d=b[j][i];b[j]=[x-d*y for x,y in zip(b[j],b[i])]
    return [row[n:] for row in b]


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    base=oracle_module()
    cycle=lambda n:tuple((i,(i+1)%n,2,1) for i in range(n))
    clique=lambda n:tuple((i,j,2,1) for i in range(n) for j in range(i))
    cube=tuple((i,i^(1<<j),2,1) for i in range(8) for j in range(3) if i < (i^(1<<j)))
    fixtures=[('one-site',1,(),(1,),False),
              ('independent-weighted',3,(),(1,2,3),False),
              ('edge-common',2,((0,1,2,1),),(1,1),True),
              ('hidden-path',4,((0,1,2,1),(1,2,3,2),(2,3,2,1)),(1,0,0,2),False),
              ('unequal-square',4,((0,1,2,1),(1,2,3,2),(2,3,2,1),(3,0,4,3)),(1,2,0,1),False),
              ('zero-edge-separated',4,((0,1,1,1),(1,2,2,1)),(1,0,2,3),False),
              ('uniform-square',4,cycle(4),(1,)*4,True),
              ('uniform-K4',4,clique(4),(1,)*4,True),
              ('cube',8,cube,(1,)*8,True)]
    result=[run_fixture(base,*fixture) for fixture in fixtures]
    # Negative controls: fixed deletion and a different annealing are indefinite.
    t=Q(3,5)
    fixed=[[Q(1),t],[t,Q(0)]]
    h=(Q(-3,5),Q(1))
    need(bilinear(fixed,h,h) == -Q(9,25), 'fixed deletion cannot be assigned Loewner order')
    wrong=[[Q(1,2),t],[t,Q(1,2)]]
    need(bilinear(wrong,(1,-1),(1,-1)) == -Q(1,5), 'uniform singleton-hole law is not original Q')
    # A signed source is outside the nonnegative-source theorem.
    _,v,_,g,mixed=spin_data(2,((0,1,2,1),),(Q(1),Q(-1)),3)
    f=[g[i][0]-g[i][1] for i in range(2)]
    signed=[[(v*g[i][j]+2*f[i]*f[j]-mixed[i][j])/(2*v) for j in range(2)] for i in range(2)]
    need(bilinear(signed,(1,-1),(1,-1)) == -Q(4,5), 'negative-source PSD extension rejected')
    # Heat/resolvent scalar inequality underlying spectral certificate, exact tests.
    scalar_tests=0
    for weights in ((Q(1,2),Q(1,2)),(Q(1,3),Q(2,3)),(Q(1,5),Q(1,5),Q(3,5))):
        values=tuple(range(len(weights)))
        e=sum(p*x for p,x in zip(weights,values))
        for scale in (Q(1,4),Q(1),Q(4)):
            need(sum(p/(1+scale*x) for p,x in zip(weights,values)) >= 1/(1+scale*e),
                 'resolvent Jensen')
            scalar_tests+=1
    report={'unit':'Ising 3.3.1','baseline':'e51eef63b1cb869c7d8d9c64b97d4762eaa749e9',
            'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'oracle_sha256':ORACLE_HASH,'fixture':result,
            'totals':{'graphs':len(result),'matrix_identity_entries':sum(r['matrix_entries'] for r in result),
                      'source_pairs':sum(r['source_pairs'] for r in result),
                      'signed_probes':sum(r['signed_probe_checks'] for r in result),
                      'projection_scores':sum(len(r['projection_score']) for r in result),
                      'one_leg_response':sum(len(r['one_leg_response']) for r in result),
                      'resolvent_scalar_checks':scalar_tests},
            'negative_control':{'fixed_deleted_covariance_quadratic':'-9/25',
                                'wrong_singleton_hole_quadratic':'-1/5',
                                'signed_source_quadratic':'-4/5'},
            'scope':'Exact finite matrices and count sums; trace tightness and positive critical defect are not verified.'}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
    print(json.dumps(report['totals'],sort_keys=True))


if __name__=='__main__':
    main()
