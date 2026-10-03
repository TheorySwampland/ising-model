"""Exact binary-noise dissipation, parity-gap and tensorization checks.

Run with uv run --offline python checks/check_binary_spectral_flow.py.
The finite tests do not certify the full critical-lattice spectral gap.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from fractions import Fraction as Q
from pathlib import Path

from check_squarefree_source_bound import (
    bsc, cases, information, moments, monomial, prod, psd,
    replica_tables, signs, spin_atoms,
)


def density_and_source(table, theta):
    m, d = moments(table)
    n = len(theta)
    th = [prod(theta[i] for i in range(n) if mask >> i & 1) for mask in range(1 << n)]
    answer = {}
    for u in signs(n):
        P = N = dP = dN = Q(0)
        for mask in range(1 << n):
            char = monomial(u, mask)
            coeff = th[mask] * char
            P += coeff * m[mask]
            N += coeff * d[mask]
            dP += Q(mask.bit_count(), 2) * coeff * m[mask]
            dN += Q(mask.bit_count(), 2) * coeff * d[mask]
        assert P > 0
        answer[u] = (P, N, dP, dN)
    return answer


def dirichlet(out, f):
    n = len(next(iter(out)))
    answer = Q(0)
    for u, (p, _) in out.items():
        for i in range(n):
            v = u[:i] + (-u[i],) + u[i+1:]
            answer += p * (f[u]-f[v])**2 / 4
    return answer


def heatbath(out, f):
    n = len(next(iter(out)))
    answer = Q(0)
    for u, (p, _) in out.items():
        for i in range(n):
            if u[i] != -1:
                continue
            v = u[:i] + (1,) + u[i+1:]
            r = out[v][0]
            answer += p*r/(p+r) * (f[u]-f[v])**2
    return answer


def gram_dirichlet(m, family):
    cov = [[m[a^b]-m[a]*m[b] for b in family] for a in family]
    D = [[Q((a & b).bit_count())*m[a^b] for b in family] for a in family]
    return cov, D


def check_flow(table, theta):
    n = len(theta)
    assert len(set(theta)) == 1
    q = theta[0]**2
    out = bsc(table, theta)
    f = {u: h/p for u, (p, h) in out.items()}
    raw = density_and_source(table, theta)
    derivative = sum((2*N*dN/P-N*N*dP/(P*P) for P,N,dP,dN in raw.values()), Q(0))/(1 << n)
    energy = dirichlet(out, f)
    assert derivative == energy >= 0
    hb = heatbath(out, f)
    assert hb <= energy <= hb/(1-q)
    for u, (p, _) in out.items():
        for i in range(n):
            v = u[:i] + (-u[i],) + u[i+1:]
            r = out[v][0]
            assert ((p-r)/(p+r))**2 <= q
    m, _ = moments(out)
    family = list(range(1, 1 << n))
    cov, D = gram_dirichlet(m, family)
    coeff = [Q((3*a) % 7-3, 5) for a in family]
    polynomial = {u: sum((c*monomial(u,a) for c,a in zip(coeff,family)), Q(0)) for u in out}
    assert dirichlet(out, polynomial) == sum((coeff[i]*D[i][j]*coeff[j]
                                            for i in range(len(family)) for j in range(len(family))), Q(0))
    # q*Cov' = (|a triangle b|/2)*m[a triangle b] minus centered mean derivatives.
    def qcovprime(a, b):
        return Q((a^b).bit_count(),2)*m[a^b]-Q(a.bit_count()+b.bit_count(),2)*m[a]*m[b]
    for i,a in enumerate(family):
        for j,b in enumerate(family):
            assert D[i][j] == Q(a.bit_count()+b.bit_count(),2)*cov[i][j]-qcovprime(a,b)
    return information(out), energy, len(family)**2


def latent_moments(a):
    return [prod(a[i] for i in range(len(a)) if mask >> i & 1) if mask.bit_count()%2 == 0 else Q(0)
            for mask in range(1 << len(a))]


def gap_psd(m, family, gamma):
    cov, D = gram_dirichlet(m, family)
    return psd([[D[i][j]-gamma*cov[i][j] for j in range(len(family))] for i in range(len(family))])


def block_spectrum_checks():
    records = []
    for r in (Q(0),Q(1,9),Q(1,3),Q(4,5)):
        for blocks in (1,2,3):
            n = 2*blocks
            table = {u:(prod((1+r*u[2*j]*u[2*j+1])/4 for j in range(blocks)),Q(0)) for u in signs(n)}
            m,_=moments(table)
            even=[a for a in range(1,1<<n) if a.bit_count()%2==0]
            odd=[a for a in range(1,1<<n) if a.bit_count()%2==1]
            e = 2/(1-r*r) if blocks==1 else 2/(1+r)
            o = 1/(1+r)
            assert gap_psd(m,even,e) and gap_psd(m,odd,o)
            f = ({u:Q(u[0]*u[1])-r for u in table} if blocks==1
                 else {u:Q((u[0]+u[1])*(u[2]+u[3])) for u in table})
            variance=sum((p*f[u]**2 for u,(p,_) in table.items()),Q(0))
            assert dirichlet(table,f)==e*variance
            f={u:Q(u[0]+u[1]) for u in table}
            assert dirichlet(table,f)==o*sum((p*f[u]**2 for u,(p,_) in table.items()),Q(0))
            records.append({'edge_blocks':blocks,'output_pair_correlation':str(r),'even_gap':str(e),'odd_gap':str(o)})
    return records


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--write-results',type=Path)
    args=parser.parse_args()
    flow_records=[]
    entries=0
    for n,edges,w,observed in cases():
        atoms=spin_atoms(n,edges,w)
        even,odd=replica_tables(atoms,observed)
        V=sum((p*M*M for x,p,M in atoms),Q(0))
        defect=3*V*V-sum((p*M**4 for x,p,M in atoms),Q(0))
        for th in (Q(1,4),Q(1,3)):
            ie,ee,ne=check_flow(even,[th]*len(observed))
            io,eo,no=check_flow(odd,[th]*len(observed))
            entries+=ne+no
            assert defect>=2*(io-ie)
            flow_records.append({'observed':len(observed),'q':str(th*th),'even_information':str(ie),
                                 'even_energy':str(ee),'odd_information':str(io)})
    # A non-Ising biased input and signed target also satisfy the dissipation identity.
    n=3
    rows=list(signs(n)); weights=[Q(1+3*j) for j in range(len(rows))]; z=sum(weights)
    values=[Q((-1)**j*(j+1)) for j in range(len(rows))]
    mean=sum((p*h for p,h in zip(weights,values)),Q(0))/z
    table={u:(p/z,p*(h-mean)/z) for u,p,h in zip(rows,weights,values)}
    _,_,ne=check_flow(table,[Q(1,3)]*n); entries+=ne
    latent_cases=[[],[Q(0)],[Q(1,2)],[Q(1,3),Q(1,3)],
                  [Q(1,4)]*4,[Q(1,5)]*5,[Q(1,5)]*6,
                  [Q(2,5),Q(-1,5),Q(1,10),Q(1,10)],
                  [Q(0),Q(0),Q(1,2),Q(0)]]
    latent_records=[]
    for a in latent_cases:
        A=sum((v*v for v in a),Q(0)); assert A<=Q(1,4)
        m=latent_moments(a)
        even=[s for s in range(1,len(m)) if s.bit_count()%2==0]
        odd=[s for s in range(1,len(m)) if s.bit_count()%2==1]
        assert gap_psd(m,even,2-3*A) and gap_psd(m,odd,1-A)
        latent_records.append({'coordinates':len(a),'aggregate_squared_bias':str(A),
                               'certified_even_gap':str(2-3*A),'certified_full_gap':str(1-A)})
    # Products of latent-sign blocks: the full even gap must include pairs of odd sectors.
    product_checks=0
    for a,b in [([Q(1,3)]*2,[Q(1,4)]*3),([Q(1,5)]*3,[Q(1,5)]*3),([Q(1,2)],[Q(1,2)])]:
        ma,mb=latent_moments(a),latent_moments(b)
        mask=(1<<len(a))-1
        m=[ma[s&mask]*mb[s>>len(a)] for s in range(1<<(len(a)+len(b)))]
        gamma=2-3*max(sum((x*x for x in a),Q(0)),sum((x*x for x in b),Q(0)))
        even=[s for s in range(1,len(m)) if s.bit_count()%2==0]
        assert gap_psd(m,even,gamma)
        product_checks+=1
    # Explicit rational non-Gaussianity constants for gamma=2 and gamma=3/2.
    criterion_checks=0
    for c in (Q(1,8),Q(1,2),Q(1)):
        for tau in (Q(1,8),Q(1,4),Q(1,2)):
            alpha=min(Q(1),tau/2,c*tau*tau/8)
            assert 2*alpha*c/(1+alpha)-4*(alpha/tau)**2>=c*alpha/2
            # gamma=3/2, choose alpha as a square to keep every power rational.
            root=min(Q(1),tau/2,c*tau*tau/8)
            alpha=root*root
            # (alpha/tau)^(3/2) <= root^3/tau^2 for tau<=1.
            assert 2*alpha*c/(1+alpha)-4*root**3/(tau*tau)>=c*alpha/2
            criterion_checks+=2
    report={'arithmetic':'Exact Fraction channel tables, derivatives, full parity Gram matrices and PSD elimination.',
            'Ising_even_odd_flow_identities':2*len(flow_records),'non_Ising_flow_identities':1,
            'Gram_energy_derivative_entries':entries,'heatbath_comparisons':2*len(flow_records)+1,
            'finite_fourth_defect_checks':len(flow_records),'latent_sign_full_parity_certificates':len(latent_records),
            'latent_block_products':product_checks,'edge_block_spectra':block_spectrum_checks(),
            'explicit_criterion_checks':criterion_checks,'latent_sign_records':latent_records,
            'flow_examples':flow_records[:4],'all_checks_passed':True,
            'scope':'Written all-size proof for latent-sign/product-star classes. No critical cubic even gap or complete conformal limit is certified.',
            'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'helper_sha256':hashlib.sha256(Path(__file__).with_name('check_squarefree_source_bound.py').read_bytes()).hexdigest()}
    text=json.dumps(report,indent=2)+'\n'; print(text,end='')
    if args.write_results:
        args.write_results.parent.mkdir(parents=True,exist_ok=True); args.write_results.write_text(text)


if __name__=='__main__':
    main()
