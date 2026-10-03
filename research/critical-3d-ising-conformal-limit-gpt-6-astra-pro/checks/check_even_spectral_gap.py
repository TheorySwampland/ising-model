"""Exact regression checks for the inverse-bubble even spectral-gap criterion.

These checks do not compute or certify the missing critical spectral gap.
Run: uv run --offline python checks/check_even_spectral_gap.py
"""
from __future__ import annotations
import argparse
import hashlib
import json
from fractions import Fraction as Q
from pathlib import Path
from check_terminal_compression import ising, add
from check_even_channel_curvature import original_table, reduce_table, response, tilt
from check_covariance_inflation import psd


def choose_alpha(c,tau,gamma):
    alpha=min(Q(1),tau/2)
    p,q=gamma.numerator,gamma.denominator
    while 8**q*alpha**(p-q)>c**q*tau**p:
        alpha/=2
    return alpha


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--write-results',type=Path);args=ap.parse_args()
    counts={k:0 for k in ('source_covariance_certificates','posterior_parity_filtering_checks',
                         'window_parameter_certificates','explicit_defect_constant_checks',
                         'gaussian_hermite_gap_identities','gaussian_window_checks')}
    graphs=[(1,[],[],[Q(1)]),
            (2,[(0,1)],[Q(1,2)],[Q(1),Q(2)]),
            (3,[(0,1),(1,2)],[Q(1,3),Q(3,4)],[Q(1),Q(0),Q(2)]),
            (4,[(0,1),(1,2),(2,3),(3,0)],[Q(1,3)]*4,[Q(1),Q(2),Q(1),Q(0)]),
            (6,[(0,1),(1,2),(3,4),(4,5),(0,3),(1,4),(2,5)],[Q(1,4)]*7,
             [Q(1),Q(0),Q(2),Q(1),Q(0),Q(3)])]
    for n,edges,t,w in graphs:
        p=ising(n,edges,t);even,h=original_table(p,w)
        M={x:sum((a*b for a,b in zip(w,x)),Q(0)) for x in p}
        V=sum((p[x]*M[x]**2 for x in p),Q(0))
        D4=3*V*V-sum((p[x]*M[x]**4 for x in p),Q(0));assert D4>=0
        odd={}
        for x,px in p.items():
            for y,py in p.items():
                r=tuple(a*b for a,b in zip(x,y))
                add(odd,r,px*py,px*py*M[x]*M[y])
        F=[sum((p[x]*M[x]*x[i] for x in p),Q(0)) for i in range(n)]
        for selected in dict.fromkeys([tuple(range(n)),tuple(range(0,n,2)),(0,)]):
            e=reduce_table(even,selected);o=reduce_table(odd,selected)
            es=response(e);os=response(o);d=len(selected)
            assert es[0]==V and os[0]==0
            assert es[2]==[Q(0)]*d
            r=[F[i]**2 for i in selected];assert os[2]==r
            C=es[3];joint=[[V*V]+r]+[[r[i]]+C[i] for i in range(d)]
            assert psd(joint)
            counts['source_covariance_certificates']+=1
            for vals in [tuple(Q(0) for _ in selected),tuple(Q(1,3) for _ in selected),
                         tuple(Q((-1)**i,2) for i in range(d))]:
                a=response(tilt(e,vals));b=response(tilt(e,tuple(-x for x in vals)))
                assert a[0]==b[0] and a[2]==[-x for x in b[2]] and a[4]==b[4]
                # Algebraic finite posterior generator identity used in filtering.
                assert sum((a[4][i][i]/2+a[1][i]*a[2][i] for i in range(d)),Q(0))==0
                counts['posterior_parity_filtering_checks']+=1
    examples=[]
    for c in (Q(1,8),Q(1,2),Q(1)):
        for tau in (Q(1,4),Q(1,2),Q(1),Q(2)):
            for gamma in (Q(5,4),Q(3,2),Q(2),Q(3)):
                alpha=choose_alpha(c,tau,gamma);p,q=gamma.numerator,gamma.denominator
                assert 0<alpha<tau and alpha<=1
                # Exact positive-power certificates; no logarithm approximation.
                assert (alpha/tau)**p <= (c*alpha/8)**q
                assert (4*(1+alpha)/(c*alpha))**q <= (tau/alpha)**p
                counts['window_parameter_certificates']+=1
                if q==1:
                    x=(alpha/tau)**p
                    result=2*alpha*c/(1+alpha)-4*x
                    assert result>=c*alpha/2
                    counts['explicit_defect_constant_checks']+=1
                if c==Q(1,2) and tau==Q(1,2):
                    examples.append({'c':str(c),'tau':str(tau),'gamma':str(gamma),'alpha':str(alpha),
                                     'conditional_defect_lower_bound':str(c*alpha/2)})
    for v in (Q(1,3),Q(1),Q(3)):
        for T in (Q(1,20),Q(1,5),Q(1,2)):
            for factor in (Q(1,10),Q(1,3),Q(3,4)):
                s=T*factor
                I=(s*v/(1+s*v))**2
                deriv=2*s*v*v/(1+s*v)**3
                rayleigh=s*deriv/I
                assert rayleigh==2/(1+s*v)
                # Even Hermite g=Y^2-EY^2 has energy 4 EY^2 and variance 2(EY^2)^2.
                assert Q(4)*(1+s*v)/(2*(1+s*v)**2)==rayleigh
                counts['gaussian_hermite_gap_identities']+=1
                IT=(T*v/(1+T*v))**2
                assert I/IT==(s/T)**2*((1+T*v)/(1+s*v))**2
                gamma=2/(1+T*v);p,q=gamma.numerator,gamma.denominator
                assert (I/IT)**q <= (s/T)**p
                counts['gaussian_window_checks']+=1
    hashes={name:hashlib.sha256(Path(__file__).with_name(name).read_bytes()).hexdigest()
            for name in ('check_even_spectral_gap.py','check_terminal_compression.py',
                         'check_even_channel_curvature.py','check_covariance_inflation.py')}
    report={'arithmetic':'Exact Fraction identities and integer-power inequalities; no numerical spectral-gap claim.',
            **counts,'conditional_window_examples':examples,'all_checks_passed':True,
            'scope':'The analytic window and Rayleigh-quotient implications rest on the written proof. The critical cubic-model gap lower bound is not established or tested here.',
            'source_hashes':hashes}
    text=json.dumps(report,indent=2)+'\n';print(text,end='')
    if args.write_results:
        args.write_results.parent.mkdir(parents=True,exist_ok=True);args.write_results.write_text(text)

if __name__=='__main__':main()
