"""Exact sharpness/obstruction checks; run locally with uv run --offline python.

Use --write-results output/noise-percolation-obstruction-checks.json to save results.
This script imports only the adjacent exact-enumeration helper and the standard library.
"""
from __future__ import annotations
import argparse
import hashlib
import itertools
import json
from fractions import Fraction as Q
from pathlib import Path
import check_cycle_syndrome_information as core


def direct(n, edges, t, w, selected):
    first, z = core.ising_atoms(n,edges,t,w)
    second, _ = core.ising_atoms(n,edges,t)
    j = core.subset_info(core.overlap_table(first,second),selected)
    k = core.forest_bound(first,n,edges,t,selected)
    return first,z,j,k


def run():
    grids = two_pin_checks = 0
    for n in (2,3,4,5):
        edges = tuple((i-1,i) for i in range(1,n))
        for t0 in (Q(1,5),Q(1,2),Q(4,5)):
            t = (t0,)*(n-1)
            w = (Q(1),)+(Q(0),)*(n-2)+(Q(1),)
            first,z,j,k = direct(n,edges,t,w,(0,n-1))
            g = t0**(n-1)
            assert z == 1
            assert j == 4*g*g*(1-g*g)/(1+g*g)
            assert k == 4*g*g*(1-g*g) == (1+g*g)*j
            two_pin_checks += 1
    # Non-endpoint targets and off-path sources on a multi-junction tree.
    edges = ((0,1),(0,2),(1,3),(1,4))
    t = (Q(1,2),Q(1,3),Q(2,3),Q(3,4))
    first,_ = core.ising_atoms(5,edges,t,(Q(1),Q(2),Q(1),Q(3),Q(1)))
    second,_ = core.ising_atoms(5,edges,t)
    overlaps = core.overlap_table(first,second)
    for u,v in itertools.combinations(range(5),2):
        g = sum((p*x[u]*x[v] for x,p,h in first),Q(0))
        cov = sum((p*h*x[u]*x[v] for x,p,h in first),Q(0))
        cov -= g*sum((p*h for x,p,h in first),Q(0))
        j = core.subset_info(overlaps,(u,v))
        k = core.forest_bound(first,5,edges,t,(u,v))
        assert j == g*g*cov*cov/(1-g**4)
        assert k == (1+g*g)*j
        two_pin_checks += 1
    cycles = []
    for n,t0 in [(3,Q(1,2)),(4,Q(1,3)),(4,Q(1,5))]:
        edges = tuple((i,(i+1)%n) for i in range(n))
        w = (Q(1),Q(1))+(Q(0),)*(n-2)
        first,z,j,k = direct(n,edges,(t0,)*n,w,(0,1))
        g = (t0+t0**(n-1))/(1+t0**n)
        conn = t0*t0+(1-t0*t0)*t0**(2*(n-1))
        assert j == 4*g*g*(1-g*g)/(1+g*g)
        assert k == 4*(1-g*g)*conn
        assert j > k and j <= 2*k/z
        cycles.append(dict(vertices=n,t=str(t0),G=str(g),J=str(j),K=str(k),
                           difference=str(j-k),ratio=str(j/k),corrected_upper=str(2*k/z)))
    for denominator in range(3,26):
        t0 = Q(1,denominator); b=t0*t0
        g=(t0+t0**3)/(1+t0**4)
        left=g*g/(1+g*g)-(b+(1-b)*b**3)
        poly=1-4*b-b*b-4*b**3+3*b**4+b**6
        right=b*b*poly/(1+b+4*b*b+b**3+b**4)
        assert left == right > 0 and poly >= Q(392,729)
        grids += 1
    # A smaller full-edge explained fraction does not survive endpoint coarse-graining.
    g=Q(1,4); smaller=Q(1,5)
    j=4*g*g*(1-g*g)/(1+g*g); small_bound=4*smaller**2*(1-g*g)
    assert j == Q(15,68) and small_bound == Q(3,20) and j>small_bound
    # This sequence tests the exact necessary inequality, not the asymptotic proof.
    threshold_checks=0
    for t0 in (Q(1,3),Q(1,2),Q(3,4)):
        for length in range(1,13):
            g=t0**length
            assert (t0*t0)**length >= g*g/(1+g*g)
            if length>=2:
                assert (t0*t0/(1+t0*t0))**length < g*g/(1+g*g)
            threshold_checks += 1
    eps,r=Q(1,10),Q(1,2)
    edges=((0,1),(1,2),(2,3)); w=(Q(1),Q(0),Q(0),Q(1))
    first,_=core.ising_atoms(4,edges,(eps,r,eps),w)
    labels=core.components(4,edges,(0,2))
    joint=core.parity_information(first,labels,(0,1,2,3))
    left=core.parity_information(first,labels,(0,1))
    right=core.parity_information(first,labels,(2,3))
    assert joint==4*r*r*(1-eps**4)==Q(9999,10000)
    assert left+right==8*r*r*eps*eps*(1-eps*eps)==Q(99,5000)
    assert joint/(left+right)==Q(101,2)
    # Check plaquette geometry/count without enumerating an exponential spin space.
    geometry_checks=0
    for L in range(2,11):
        used=set();count=0
        for z in range(L):
            for x in range(0,L-1,2):
                for y in range(0,L-1,2):
                    v=[(x,y,z),(x+1,y,z),(x+1,y+1,z),(x,y+1,z)]
                    edges_here={tuple(sorted((v[i],v[(i+1)%4]))) for i in range(4)}
                    assert not used.intersection(edges_here)
                    used.update(edges_here); count+=1
        assert count==L*(L//2)**2
        geometry_checks+=1
    return dict(arithmetic='fractions.Fraction; exact enumeration and rational identities',
                tree_two_pin_checks=two_pin_checks,cycle_counterexamples=cycles,
                square_identity_checks=grids,path_threshold_checks=threshold_checks,
                coarse_graining_guard=dict(J=str(j),invalid_upper=str(small_bound)),
                parity_group_guard=dict(joint=str(joint),separate_sum=str(left+right),ratio='101/2'),
                disjoint_plaquette_geometry_checks=geometry_checks,
                all_checks_passed=True,
                script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                helper_sha256=hashlib.sha256(Path(core.__file__).read_bytes()).hexdigest(),
                scope='The all-length and cubic-volume conclusions use the written proofs, not finite tests.')


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--write-results',type=Path)
    args=parser.parse_args()
    text=json.dumps(run(),indent=2,ensure_ascii=False)+'\n'
    print(text,end='')
    if args.write_results:
        args.write_results.parent.mkdir(parents=True,exist_ok=True)
        args.write_results.write_text(text,encoding='utf-8')

if __name__=='__main__':
    main()
