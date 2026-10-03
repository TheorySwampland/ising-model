"""Exact finite checks for overlap covariance inflation identities.

Run: uv run --offline python checks/check_covariance_inflation.py
The torus heat asymptotic is an external theorem, not established by enumeration.
"""
from __future__ import annotations
import argparse
import hashlib
import itertools
import json
from fractions import Fraction as Q
from pathlib import Path
from check_terminal_compression import ising, states


def expectation(p, f):
    return sum((v*f(x) for x,v in p.items()), Q(0))


def covariance(p, functions):
    mean=[expectation(p,f) for f in functions]
    return [[expectation(p,lambda x: f(x)*g(x))-mean[i]*mean[j]
             for j,g in enumerate(functions)] for i,f in enumerate(functions)]


def coords(n):
    return [lambda x,i=i: x[i] for i in range(n)]


def hadamard(a):
    a=list(a);k=1
    while k<len(a):
        for z in range(0,len(a),2*k):
            for j in range(k):
                x,y=a[z+j],a[z+j+k]
                a[z+j],a[z+j+k]=x+y,x-y
        k*=2
    return a


def overlap(p):
    n=len(next(iter(p)))
    xs=[tuple(1-2*((a>>i)&1) for i in range(n)) for a in range(1<<n)]
    coeff=hadamard([p[x] for x in xs]);out=hadamard([c*c for c in coeff])
    ans={x:v/(1<<n) for x,v in zip(xs,out)}
    assert sum(ans.values(),Q(0))==1 and min(ans.values())>0
    return ans


def direct_overlap(p):
    out={}
    for x,px in p.items():
        for y,py in p.items():
            r=tuple(a*b for a,b in zip(x,y));out[r]=out.get(r,Q(0))+px*py
    return out


def tilt(p,u):
    out={x:v*prod(1+a*b for a,b in zip(x,u)) for x,v in p.items()}
    z=sum(out.values(),Q(0));return {x:v/z for x,v in out.items()}


def prod(xs):
    out=Q(1)
    for x in xs:out*=x
    return out


def marginal(p,indices):
    ans={}
    for x,v in p.items():
        key=tuple(x[i] for i in indices);ans[key]=ans.get(key,Q(0))+v
    return ans


def psd(a):
    a=[list(row) for row in a]
    assert all(a[i][j]==a[j][i] for i in range(len(a)) for j in range(len(a)))
    while a:
        if a[0][0]<0:return False
        if not a[0][0]:
            if any(a[0][j] for j in range(1,len(a))):return False
            a=[row[1:] for row in a[1:]];continue
        d=a[0][0];a=[[a[i][j]-a[i][0]*a[0][j]/d
                      for j in range(1,len(a))] for i in range(1,len(a))]
    return True


def congruence(P,C):
    return [[sum((P[i][a]*C[a][b]*P[j][b]
                  for a in range(len(C)) for b in range(len(C))),Q(0))
             for j in range(len(P))] for i in range(len(P))]


def sub(a,b):return [[x-y for x,y in zip(ra,rb)] for ra,rb in zip(a,b)]


def pinned_joint(p,n):
    groups={}
    for x,v in p.items():groups.setdefault(x[:n],[]).append((x,v))
    out={}
    for s,group in groups.items():
        for x,px in group:
            for y,py in group:
                r=tuple(a*b for a,b in zip(x[n:],y[n:]));key=s+r
                out[key]=out.get(key,Q(0))+px*py
    z=sum(out.values(),Q(0))
    return {x:v/z for x,v in out.items()},z


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--write-results',type=Path);args=ap.parse_args()
    count={k:0 for k in ('subdivision_models','zero_field_marginal_atoms','pinned_joint_atoms',
                        'energy_covariance_entries','spin_covariance_decompositions',
                        'finite_field_psd_checks','finite_field_pin_bounds','leaf_cloud_models',
                        'leaf_tilt_marginal_atoms','leaf_covariance_entries','torus_geometry_checks',
                        'direct_convolution_checks')}
    samples=[]
    graphs=[(2,[(0,1)]),(3,[(0,1),(1,2)]),(3,[(0,1),(1,2),(2,0)]),
            (4,[(0,1),(1,2),(2,3),(3,0)])]
    for n,edges in graphs:
        q=len(edges);se=[]
        for j,(x,y) in enumerate(edges):se.extend([(x,n+j),(y,n+j)])
        for t in (Q(1,3),Q(1,2)):
            N=n+q;p=ising(N,se,[t]*len(se));base=ising(n,edges,[t*t]*q)
            full_marg=marginal(p,tuple(range(n)));assert full_marg==base
            count['zero_field_marginal_atoms']+=len(base)
            joint,pinprob=pinned_joint(p,n)
            doubled=ising(n,edges,[2*t*t/(1+t**4)]*q)
            k=2*t*t/(1+t*t)**2
            for x,pr in joint.items():
                s=x[:n];r=x[n:]
                formula=doubled[s]*prod((1+k*(1+s[a]*s[b])*rr)/2 for (a,b),rr in zip(edges,r))
                assert pr==formula,(n,t,x)
            count['pinned_joint_atoms']+=len(joint)
            pin=marginal(joint,tuple(range(n,N)))
            Cpin=covariance(pin,coords(q))
            Ce=covariance(doubled,[lambda x,a=a,b=b:x[a]*x[b] for a,b in edges])
            residual=sub(Cpin,[[k*k*c for c in row] for row in Ce])
            for i,(a,b) in enumerate(edges):
                for j in range(q):
                    expected=expectation(doubled,lambda x:1-k*k*(1+x[a]*x[b])**2) if i==j else Q(0)
                    assert residual[i][j]==expected
                    count['energy_covariance_entries']+=1
            assert psd(residual)
            G=covariance(p,coords(N));Gf=covariance(base,coords(n));d=t/(1+t*t)
            P=[[Q(int(i==j)) for j in range(n)] for i in range(n)]
            for a,b in edges:P.append([d*int(j==a or j==b) for j in range(n)])
            R=sub(G,congruence(P,Gf))
            assert all(R[i][j]==0 for i in range(N) for j in range(N) if i!=j)
            assert all(0<=R[i][i]<=1 for i in range(N))
            assert all(R[i][i]==0 for i in range(n))
            count['spin_covariance_decompositions']+=1
            op=overlap(p)
            C=covariance(op,coords(N))
            assert C==[[z*z for z in row] for row in G]
            assert psd([[16*Q(int(i==j))-C[i][j] for j in range(N)] for i in range(N)])
            if N<=6:
                assert op==direct_overlap(p);count['direct_convolution_checks']+=1
                for h in (Q(0),Q(1,3),Q(4,5),Q(99,100)):
                    hp=tilt(op,[h]*n+[Q(0)]*q)
                    good=sum((pr for x,pr in hp.items() if all(x[i]==1 for i in range(n))),Q(0))
                    hp_pin={x:pr/good for x,pr in hp.items() if all(x[i]==1 for i in range(n))}
                    assert marginal(hp_pin,tuple(range(n,N)))==pin
                    Ch=covariance(marginal(hp,tuple(range(n,N))),coords(q))
                    assert psd(sub(Ch,[[good*z for z in row] for row in Cpin]))
                    count['finite_field_psd_checks']+=1
                    deg=[sum(i in e for e in se) for i in range(n)]
                    cap=sum((((1-h)/(1+h))*((1+t)/(1-t))**d0 for d0 in deg),Q(0))
                    assert 1-good<=cap
                    count['finite_field_pin_bounds']+=1
            count['subdivision_models']+=1
            samples.append({'backbone_n':n,'edges':q,'t':str(t),'pinned_probability':str(pinprob),
                            'energy_to_overlap_coefficient':str(k*k),
                            'pinned_constant_test_rayleigh':str(sum(map(sum,Cpin),Q(0))/q),
                            'energy_contribution':str(k*k*sum(map(sum,Ce),Q(0))/q)})
    for n,edges,m in [(1,[],2),(2,[(0,1)],1),(2,[(0,1)],2),(3,[(0,1),(1,2)],1),
                      (3,[(0,1),(1,2),(2,0)],1)]:
        for t in (Q(1,3),Q(1,2)):
            N=n*(1+m);ee=edges+[(v,n+v*m+j) for v in range(n) for j in range(m)]
            p=ising(N,ee,[t]*len(ee));mu=overlap(p)
            core=overlap(ising(n,edges,[t]*len(edges)))
            assert marginal(mu,tuple(range(n)))==core
            a=t*t;C0=covariance(core,coords(n));C=covariance(mu,coords(N))
            P=[[Q(int(i==j)) for j in range(n)] for i in range(n)]
            P.extend([[a*int(j==v) for j in range(n)] for v in range(n) for _ in range(m)])
            R=congruence(P,C0)
            for i in range(N):
                for j in range(N):
                    assert C[i][j]==R[i][j]+(1-a*a)*int(i==j and i>=n)
                    count['leaf_covariance_entries']+=1
            brow=max(sum(row,Q(0)) for row in C0);bound=(1+m*a*a)*brow+1-a*a
            assert psd([[bound*int(i==j)-C[i][j] for j in range(N)] for i in range(N)])
            for h in (Q(1,5),Q(2,3)):
                ueff=((1+a*h)**m-(1-a*h)**m)/((1+a*h)**m+(1-a*h)**m)
                fields=[Q(0)]*N
                for j in range(m):fields[n+j]=h
                fulltilt=tilt(mu,fields);coretilt=tilt(core,[ueff]+[Q(0)]*(n-1))
                assert marginal(fulltilt,tuple(range(n)))==coretilt
                count['leaf_tilt_marginal_atoms']+=len(coretilt)
                # Unfielded leaf groups retain the original channel covariance.
                unused=tuple(n+v*m+j for v in range(1,n) for j in range(m))
                if unused:
                    cnew=covariance(marginal(fulltilt,unused),coords(len(unused)))
                    ccore=covariance(coretilt,coords(n))
                    for i,x in enumerate(unused):
                        for j,y in enumerate(unused):
                            v=(x-n)//m;w=(y-n)//m
                            assert cnew[i][j]==a*a*ccore[v][w]+(1-a*a)*int(i==j)
                            count['leaf_covariance_entries']+=1
            count['leaf_cloud_models']+=1
    for L in range(4,13):
        edges={tuple(sorted((x*L+y,((x+1)%L)*L+y))) for x in range(L) for y in range(L)}
        edges|={tuple(sorted((x*L+y,x*L+(y+1)%L))) for x in range(L) for y in range(L)}
        assert len(edges)==2*L*L
        assert all(sum(v in e for e in edges)==4 for v in range(L*L))
        assert (L*L+len(edges))*(1+L*L)==3*L*L*(1+L*L)
        count['torus_geometry_checks']+=1
    report={'arithmetic':'fractions.Fraction; no numerical eigenvalue or optimization acceptance',
            **count,'samples':samples,'all_checks_passed':True,
            'scope':'Finite algebraic identities only. The logarithmic large-torus energy asymptotic is the external Salas/Ferdinand-Fisher result audited in the note. No critical cubic-lattice covariance bound is asserted.',
            'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'helper_sha256':hashlib.sha256(Path(__file__).with_name('check_terminal_compression.py').read_bytes()).hexdigest()}
    text=json.dumps(report,indent=2)+'\n';print(text,end='')
    if args.write_results:
        args.write_results.parent.mkdir(parents=True,exist_ok=True);args.write_results.write_text(text)

if __name__=='__main__':main()
