"""Exact checks of Gaussian completion; the universal lower bounds are analytic.

Run: uv run --offline python checks/check_gaussian_completion.py
"""
from __future__ import annotations
import argparse
import hashlib
import itertools
import json
from fractions import Fraction as Q
from pathlib import Path
from check_gaussian_readout import psd, rank


def matmul(a, b):
    return [[sum((x*y for x,y in zip(row,col)),Q(0)) for col in zip(*b)] for row in a]


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--write-results',type=Path)
    args=parser.parse_args()
    shapes=((2,1,1),(2,2,1),(2,2,2),(4,2,1),(4,2,2),(6,2,1),(4,4,2))
    box_checks=projection_checks=0
    for shape in shapes:
        coords=list(itertools.product(*(range(k) for k in shape)))
        n=len(coords);m=n//2
        index={x:i for i,x in enumerate(coords)}
        pairs=[(index[x],index[(x[0]+1,x[1],x[2])]) for x in coords if x[0]%2==0]
        assert len(pairs)==m and sorted(i for p in pairs for i in p)==list(range(n))
        assert sum(sum(x)%2==0 for x in coords)==m
        t=[[Q(int(i in pair)) for i in range(n)] for pair in pairs]
        projection=[[Q(int(i==j))-Q(1,m) for j in range(m)] for i in range(m)]
        assert matmul(projection,projection)==projection
        assert psd(projection) and rank(projection)==m-1
        projection_checks+=1
        for tau in (Q(1,16),Q(1,8),Q(1,6)):
            # beta=atanh(1/9)>1/9 for tanh K=1/3, so this rational bound suffices.
            assert tau/2 < Q(1,9)
            gram=matmul([list(c) for c in zip(*t)],t)
            q=[[tau*x/2 for x in row] for row in gram]
            original=[[tau/n for _ in range(n)] for _ in range(n)]
            remainder=[[q[i][j]-original[i][j] for j in range(n)] for i in range(n)]
            assert psd(q) and rank(q)==m
            assert psd(remainder) and rank(remainder)==m-1
            assert sum(q[i][i] for i in range(n))==tau*n/2
            assert sum(original[i][i] for i in range(n))==tau
            for i in range(n):
                for j in range(i+1,n):
                    if q[i][j]>0:
                        assert sum(abs(a-b) for a,b in zip(coords[i],coords[j]))==1
            constructed=matmul(matmul([list(c) for c in zip(*t)],projection),t)
            assert [[tau*x/2 for x in row] for row in constructed]==remainder
            # Each parity principal matrix is full rank, but their ranks do not add.
            for parity in (0,1):
                ix=[i for i,x in enumerate(coords) if sum(x)%2==parity]
                principal=[[q[i][j] for j in ix] for i in ix]
                assert rank(principal)==m and psd(principal)
            box_checks+=1
    weighted_checks=0
    for v in ((Q(1),),(Q(1),Q(2)),(Q(1,3),Q(2,3),Q(3,2)),
              (Q(0),Q(1),Q(2),Q(0)),(Q(0),Q(0))):
        total=sum(v,Q(0));n=len(v)
        diagonal=[[total*v[i] if i==j else Q(0) for j in range(n)] for i in range(n)]
        remainder=[[diagonal[i][j]-v[i]*v[j] for j in range(n)] for i in range(n)]
        assert psd(diagonal) and psd(remainder)
        assert sum(diagonal[i][i] for i in range(n))==total**2
        active=sum(x>0 for x in v)
        assert rank(diagonal)==active and rank(remainder)==max(0,active-1)
        weighted_checks+=1
    # The unrestricted rank-one/four-site example cannot retain a positive average.
    signed=[Q(1,4),Q(1,4),Q(-1,4),Q(-1,4)]
    invalid=[[a*b-Q(1,10000) for b in signed] for a in signed]
    assert not psd(invalid)
    report={
        'arithmetic':'fractions.Fraction; exact matrix certificates',
        'cubic_box_shapes':[list(x) for x in shapes],
        'completion_PSD_rank_trace_checks':box_checks,
        'pair_contrast_projection_checks':projection_checks,
        'weighted_and_zero_support_checks':weighted_checks,
        'signed_readout_noncompletion_guard':True,
        'all_checks_passed':True,
        'scope':'Finite regression checks. General optimality follows from the written M-matrix and parity-class proof; no continuum claim.',
        'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'helper_sha256':hashlib.sha256(Path(__file__).with_name('check_gaussian_readout.py').read_bytes()).hexdigest(),
    }
    text=json.dumps(report,indent=2)+'\n'
    print(text,end='')
    if args.write_results:
        args.write_results.parent.mkdir(parents=True,exist_ok=True)
        args.write_results.write_text(text,encoding='utf-8')


if __name__=='__main__':
    main()
