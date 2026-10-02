"""Exact finite checks for the Gaussian-readout theorem and its scope.

Run with uv run --offline python checks/check_gaussian_readout.py.
These rational finite tests supplement the general written proofs. No Gaussian
quadrature or floating-point acceptance test is used.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
import random
from fractions import Fraction as Q
from pathlib import Path

Sign = tuple[int, ...]
Edge = tuple[int, int, Q]


def spins(n: int):
    return itertools.product((-1, 1), repeat=n)


def product(values):
    result = Q(1)
    for value in values:
        result *= value
    return result


def ising_atoms(n: int, edges: list[Edge]):
    masses = [(s, product(1 + t * s[u] * s[v] for u, v, t in edges)) for s in spins(n)]
    normalizer = sum((p for _, p in masses), Q(0))
    return [(s, p / normalizer) for s, p in masses], normalizer


def direct_replicas(n: int, edges: list[Edge], weights: tuple[Q, ...]):
    """Original vertex-spin enumeration; stores p, p E, p O, p A, p B, p AB."""
    atoms, _ = ising_atoms(n, edges)
    table = {}
    moments = [Q(0), Q(0)]
    for s, p in atoms:
        m = sum((w * x for w, x in zip(weights, s)), Q(0))
        moments[0] += p * m**2
        moments[1] += p * m**4
        for t, q in atoms:
            m2 = sum((w * x for w, x in zip(weights, t)), Q(0))
            rho = tuple(x * y for x, y in zip(s, t))
            a, b = (m + m2)**2 / 4, (m - m2)**2 / 4
            row = [p*q, p*q*m**2, p*q*m*m2, p*q*a, p*q*b, p*q*a*b]
            old = table.setdefault(rho, [Q(0)] * 6)
            for i, value in enumerate(row):
                old[i] += value
    return table, moments


def active_color_formula(n: int, edges: list[Edge], weights: tuple[Q, ...], rho: Sign):
    """Separate same-color induced-Ising calculation, not a replica pair sum."""
    active = [(u, v, 2*t/(1+t*t)) for u, v, t in edges if rho[u] == rho[v]]
    atoms, za = ising_atoms(n, active)
    _, z = ising_atoms(n, edges)
    p = za * product(1 + t*t if rho[u] == rho[v] else 1-t*t for u, v, t in edges) / z**2
    a = b = ab = Q(0)
    for s, q in atoms:
        plus = sum((weights[i] * s[i] for i in range(n) if rho[i] == 1), Q(0))**2
        minus = sum((weights[i] * s[i] for i in range(n) if rho[i] == -1), Q(0))**2
        a += q*plus
        b += q*minus
        ab += q*plus*minus
    assert ab == a*b
    return [p, p*(a+b), p*(a-b), p*a, p*b, p*ab]


def lsm_checks(masses: dict[Sign, Q]) -> int:
    """Check elementary square inequalities, sufficient for full-support MTP2."""
    n = len(next(iter(masses)))
    count = 0
    for i in range(n):
        for j in range(i+1, n):
            rest = [v for v in range(n) if v not in (i,j)]
            for pattern in spins(len(rest)):
                s = [0] * n
                for v, x in zip(rest, pattern):
                    s[v] = x
                vals = {}
                for x, y in spins(2):
                    s[i], s[j] = x, y
                    vals[x,y] = masses[tuple(s)]
                assert vals[1,1] * vals[-1,-1] >= vals[1,-1] * vals[-1,1]
                count += 1
    return count


def posterior_check(table, fields, bonds):
    """Rational likelihood factors, including allowed antiferromagnetic ones."""
    masses = {}
    for rho, row in table.items():
        likelihood = product(fields[i]**rho[i] for i in range(len(rho)))
        likelihood *= product(r**(rho[i]*rho[j]) for i,j,r in bonds)
        masses[rho] = row[0] * likelihood
    z = sum(masses.values(), Q(0))
    ea = eb = eab = Q(0)
    for rho, p in masses.items():
        row = table[rho]
        a, b = row[3]/row[0], row[4]/row[0]
        ea += p*a/z
        eb += p*b/z
        eab += p*a*b/z
    assert eab - ea*eb <= 0
    return lsm_checks(masses)


def coarse_statistics(table, labels):
    grouped = {}
    for rho, row in table.items():
        old = grouped.setdefault(labels(rho), [Q(0)] * 6)
        for i, value in enumerate(row):
            old[i] += value
    even_mean = sum((r[1] for r in grouped.values()), Q(0))
    odd_mean = sum((r[2] for r in grouped.values()), Q(0))
    ie = sum((r[1]**2/r[0] for r in grouped.values()), Q(0)) - even_mean**2
    io = sum((r[2]**2/r[0] for r in grouped.values()), Q(0)) - odd_mean**2
    conditional_covariance = sum((r[5] - r[3]*r[4]/r[0] for r in grouped.values()), Q(0))
    return ie, io, conditional_covariance, grouped


def rank(matrix: list[list[Q]]) -> int:
    a = [row[:] for row in matrix]
    r = 0
    for col in range(len(a[0]) if a else 0):
        pivot = next((i for i in range(r,len(a)) if a[i][col]), None)
        if pivot is None:
            continue
        a[r],a[pivot] = a[pivot],a[r]
        p = a[r][col]
        a[r] = [x/p for x in a[r]]
        for i in range(len(a)):
            if i != r and a[i][col]:
                p = a[i][col]
                a[i] = [x-p*y for x,y in zip(a[i],a[r])]
        r += 1
        if r == len(a):
            break
    return r


def psd(matrix: list[list[Q]]) -> bool:
    """Exact symmetric Schur-complement test; handles singular zero pivots."""
    a = [row[:] for row in matrix]
    while a:
        if any(a[i][i] < 0 for i in range(len(a))):
            return False
        pivot = next((i for i in range(len(a)) if a[i][i] > 0), None)
        if pivot is None:
            return all(x == 0 for row in a for x in row)
        a[0],a[pivot] = a[pivot],a[0]
        for row in a:
            row[0],row[pivot] = row[pivot],row[0]
        p = a[0][0]
        a = [[a[i][j]-a[i][0]*a[0][j]/p for j in range(1,len(a))]
             for i in range(1,len(a))]
    return True


def precision_tests(rng: random.Random):
    count = 0
    for n in range(1,10):
        for _ in range(12):
            rows = []
            for i in range(n):
                if rng.randrange(3) == 0:
                    row = [Q(0)]*n
                    row[i] = Q(rng.randrange(1,4),2)
                    rows.append(row)
            for i in range(n):
                for j in range(i+1,n):
                    if rng.randrange(5) == 0:
                        row=[Q(0)]*n
                        row[i],row[j]=Q(rng.randrange(1,4),2),-Q(rng.randrange(1,4),2)
                        rows.append(row)
            q = [[sum((row[i]*row[j] for row in rows),Q(0)) for j in range(n)] for i in range(n)]
            active=sum(q[i][i]>0 for i in range(n))
            assert all(q[i][j] <= 0 for i in range(n) for j in range(n) if i!=j)
            assert psd(q) and active <= 2*rank(q)
            two_d_minus_q=[[2*q[i][i]-q[i][j] if i==j else -q[i][j] for j in range(n)] for i in range(n)]
            assert psd(two_d_minus_q)
            count += 1
    # Sharpness: pair differences have N=2 rank(Q), singleton and zero rows included.
    q = [[Q(0)]*6 for _ in range(6)]
    for i in (0,2,4):
        q[i][i]=q[i+1][i+1]=Q(1)
        q[i][i+1]=q[i+1][i]=Q(-1)
    assert rank(q)==3
    return count


def saturation_tests():
    coords=list(itertools.product(range(2),repeat=3))
    n=len(coords)
    edges=[(i,j,Q(1,3)) for i in range(n) for j in range(i+1,n)
           if sum(abs(a-b) for a,b in zip(coords[i],coords[j]))==1]
    neighbors=[{j if i==v else i for i,j,_ in edges if v in (i,j)} for v in range(n)]
    atoms,_=ising_atoms(n,edges)
    base=tuple((-1)**sum(x) for x in coords)
    edge_count=nonedge_count=0
    for i in range(n):
        for j in range(i+1,n):
            background=list(base)
            adjacent=j in neighbors[i]
            common=neighbors[i]&neighbors[j]
            if not adjacent and len(common)==2:
                k=min(common)
                background[k]*=-1
            p={}
            for x,y in spins(2):
                rho=background[:];rho[i]=x;rho[j]=y
                p[x,y]=sum((mass*product(1+t*s[u]*s[v]*rho[u]*rho[v] for u,v,t in edges)
                            for s,mass in atoms),Q(0))
            ratio=p[1,1]*p[-1,-1]/(p[1,-1]*p[-1,1])
            assert ratio == (Q(25,16) if adjacent else Q(1))
            edge_count+=adjacent
            nonedge_count+=not adjacent
    # A rank-one plaquette experiment attains four active sites per output.
    row=[Q(1,4),Q(1,4),Q(-1,4),Q(-1,4)]
    q=[[a*b for b in row] for a in row]
    assert rank(q)==1 and all(q[i][i]>0 for i in range(4))
    assert q[0][2]<0 and q[1][3]<0
    assert max(q[i][j] for i in range(4) for j in range(i+1,4))==Q(1,16)<Q(1,9)
    # atanh(1/9)>1/9, so each positive edge entry is strictly below beta.
    return edge_count,nonedge_count


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--write-results',type=Path)
    args=parser.parse_args()
    rng=random.Random(20261003)
    graphs=[(1,[]),(2,[(0,1,Q(1,2))]),
            (3,[(0,1,Q(1,3)),(1,2,Q(2,3))]),
            (3,[(0,1,Q(1,3)),(1,2,Q(1,2)),(2,0,Q(2,3))]),
            (4,[(0,1,Q(1,3)),(1,2,Q(1,3)),(2,3,Q(1,3)),(3,0,Q(1,3))]),
            (5,[(0,1,Q(0)),(0,2,Q(1,2)),(1,3,Q(3,4)),(1,4,Q(1,3))])]
    identities=posterior=lsm=0
    for n,edges in graphs:
        weights=tuple(Q(rng.randrange(1,5),3) for _ in range(n))
        table,mom=direct_replicas(n,edges,weights)
        for rho,row in table.items():
            assert row==active_color_formula(n,edges,weights,rho)
            identities+=1
        lsm+=lsm_checks({rho:row[0] for rho,row in table.items()})
        for _ in range(12):
            fields=tuple(rng.choice((Q(1,3),Q(1),Q(2),Q(3))) for _ in range(n))
            edge_t={(min(i,j),max(i,j)):t for i,j,t in edges}
            bonds=[]
            for i in range(n):
                for j in range(i+1,n):
                    t=edge_t.get((i,j),Q(0))
                    r=rng.choice((1/(1+t*t/4),Q(1),Q(3,2),Q(2)))
                    # r=exp(-Q_ij); verify its edge-lattice budget exactly.
                    assert r**4*((1+t*t)/(1-t*t))**2>=1
                    bonds.append((i,j,r))
            lsm+=posterior_check(table,fields,bonds)
            posterior+=1
    # The square is a genuine induced nearest-neighbor graph, not a frustrated model.
    n,edges=graphs[4]
    table,(v,m4)=direct_replicas(n,edges,(Q(1),)*n)
    ie,io,cov,groups=coarse_statistics(table,sum)
    k4=m4-3*v*v
    gap=2*(io-ie)+k4
    assert gap==8*cov==Q(135168,203401)>0
    zero=groups[0]
    cov0=zero[5]/zero[0]-(zero[3]/zero[0])*(zero[4]/zero[0])
    assert zero[0]==Q(528,1681) and cov0==Q(32,121)
    # Y=5*sum(rho)+N(0,1). Chernoff and a rational exponential lower bound.
    exp_lower=sum((Q(25,2)**i/Q(math.factorial(i)) for i in range(8)),Q(0))
    error_upper=Q(4096)/exp_lower
    gaussian_gap_lower=gap-error_upper
    assert gaussian_gap_lower>0
    precision_count=precision_tests(rng)
    edge_count,nonedge_count=saturation_tests()
    report={
        'arithmetic':'fractions.Fraction; exact finite sums, no Gaussian quadrature',
        'seed':20261003,'graphs':len(graphs),
        'full_color_probability_and_target_identities':identities,
        'posterior_negative_covariance_checks':posterior,
        'elementary_log_supermodularity_checks':lsm,
        'precision_rank_and_PSD_checks':precision_count,
        'cube_edge_slack_saturation_checks':edge_count,
        'cube_nonedge_slack_saturation_checks':nonedge_count,
        'sharp_four_site_rank_one_readout_checks':1,
        'square':{'t':'1/3','V':str(v),'fourth_cumulant':str(k4),
                  'even_information_sum_readout':str(ie),'odd_information_sum_readout':str(io),
                  'P_sum_zero':str(zero[0]),'conditional_AB_covariance_at_zero':str(cov0),
                  'fourth_defect_bound_violation':str(gap),
                  'Gaussian_readout':'Y=5 sum_i rho_i+Z; Z standard normal',
                  'rational_Gaussian_violation_lower_bound':str(gaussian_gap_lower)},
        'all_checks_passed':True,
        'scope':'Regression checks for stated finite identities and algebra. Universal theorems rest on the written proofs; the critical CFT target is not proved.',
        'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    }
    text=json.dumps(report,indent=2)+'\n'
    print(text,end='')
    if args.write_results:
        args.write_results.parent.mkdir(parents=True,exist_ok=True)
        args.write_results.write_text(text,encoding='utf-8')


if __name__=='__main__':
    main()
