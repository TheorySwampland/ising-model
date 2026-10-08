"""Exact checks for endpoint response and three-terminal compression.

Run with: uv run check/source_response_batch19.py
All arithmetic below is rational/integer. Parameter samples are regression
checks of analytic identities, not proofs of their universal quantifiers.
"""
from __future__ import annotations
from fractions import Fraction as F
from itertools import combinations, product
from random import Random
import json


def moments(n: int, edges: dict[tuple[int,int], F]) -> list[F]:
    """Direct spin weights and an exact Walsh transform, not current counts."""
    weights = []
    for bits in range(1 << n):
        weight = 1
        for (u, v), t in edges.items():
            sign = 1 if ((bits >> u) ^ (bits >> v)) & 1 == 0 else -1
            weight *= t.denominator + sign * t.numerator
        weights.append(weight)
    h = 1
    while h < len(weights):
        for start in range(0, len(weights), 2*h):
            for j in range(start, start+h):
                a, b = weights[j], weights[j+h]
                weights[j], weights[j+h] = a+b, a-b
        h *= 2
    return [F(a, weights[0]) for a in weights]


def moment(z: list[F], *marks: int) -> F:
    mask = 0
    for mark in marks:
        mask ^= 1 << mark
    return z[mask]


def deficit(z: list[F], a: int, b: int, c: int, d: int) -> F:
    return (moment(z,a,b)*moment(z,c,d)+moment(z,a,c)*moment(z,b,d)
            +moment(z,a,d)*moment(z,b,c)-moment(z,a,b,c,d))


def response(z: list[F], x: int, y: int, b: int, c: int, d: int):
    g = moment(z,x,y)
    delta = deficit(z,y,b,c,d)-g*deficit(z,x,b,c,d)
    s = F(0)
    for i,j,k in ((b,c,d),(c,b,d),(d,b,c)):
        r = moment(z,y,i)-g*moment(z,x,i)
        e = moment(z,x,y,j,k)-g*moment(z,j,k)
        assert r >= 0 and e >= 0
        s += r*e
    assert 1-g*g > 0
    return g, delta, s


def check_bond() -> dict:
    rng = Random(190019)
    tuple_checks = moment_checks = 0
    positive_increments = negative_unscaled_changes = 0
    for graph_id in range(18):
        n = 6 + graph_id % 4
        edges = {}
        for edge in combinations(range(n), 2):
            den = rng.randrange(2, 9)
            num = 0 if graph_id == 0 else rng.randrange(den)
            if graph_id > 1 and rng.random() < .35:
                num = 0
            edges[edge] = F(num,den)
        x,y = sorted(rng.sample(range(n),2))
        u = F(2,5) if graph_id % 2 else F(1,3)
        old_t = edges[x,y]
        new_edges = dict(edges)
        new_edges[x,y] = (old_t+u)/(1+old_t*u)
        z, znew = moments(n,edges), moments(n,new_edges)
        g = moment(z,x,y)
        normal = 1+u*g
        for mask in range(1<<n):
            assert znew[mask] == (z[mask]+u*z[mask^(1<<x)^(1<<y)])/normal
            moment_checks += 1
        probes = [(b,c,d) for b,c,d in product(range(n),repeat=3)
                  if graph_id < 4 or (b+c+d) % 11 == 0]
        for b,c,d in probes:
            g0,delta0,s0 = response(z,x,y,b,c,d)
            g1,delta1,s1 = response(znew,x,y,b,c,d)
            factor = (1-u*u)/normal**2
            assert delta1 == factor*delta0 + u*(1-u*u)*s0/normal**3
            v0,v1=1-g0*g0,1-g1*g1
            assert s1/v1**2 == s0/v0**2
            assert delta1/v1-delta0/v0 == s0*(g1-g0)/v0**2
            assert delta1/v1 >= delta0/v0
            positive_increments += s0>0
            negative_unscaled_changes += delta1<delta0
            tuple_checks += 1
    return {'graphs':18,'moment_reweight_equalities':moment_checks,
            'tuple_identity_checks':tuple_checks,'strict_scaled_increments':positive_increments,
            'decreasing_unscaled_defects':negative_unscaled_changes,
            'note':'No claim that the unscaled defect is monotone.'}


def check_terminal() -> dict:
    rng=Random(191319)
    tested=0
    examples=[]
    for case in range(30):
        n=5+case%5
        edges={}
        # The first three sites are terminals; exclude terminal-terminal edges.
        for u,v in combinations(range(n),2):
            if v<3: continue
            den=rng.randrange(2,9)
            num=0 if case==0 else rng.randrange(1,den)
            edges[u,v]=F(num,den)
        z=moments(n,edges)
        a,b,c=moment(z,0,1),moment(z,0,2),moment(z,1,2)
        assert a>=b*c and b>=a*c and c>=a*b
        w={s:1+a*s[0]*s[1]+b*s[0]*s[2]+c*s[1]*s[2]
           for s in product((-1,1),repeat=3)}
        A,B,C,D=(w[s] for s in ((1,1,1),(1,1,-1),(1,-1,1),(1,-1,-1)))
        ratios=(A*B/(C*D),A*C/(B*D),A*D/(B*C))
        assert min(ratios)>=1
        for s,val in w.items():
            reconstructed=A*B*C*D
            for ratio,power in zip(ratios,(s[0]*s[1],s[0]*s[2],s[1]*s[2])):
                reconstructed*=ratio**power
            assert val**4 == reconstructed
            tested+=1
        if case in (0,4):
            examples.append({'vertices':n,'ratios_exp_4K':list(map(str,ratios))})
    # A one-hidden-spin four-terminal star, tanh J=1/2.
    t=F(1,2)
    u=(1+t*t)/(1-t*t)
    ratio=(2*u*u-1)/u**4
    assert ratio==F(369,625) and ratio<1
    return {'three_terminal_graphs':30,'exact_reconstruction_states':tested,
            'samples':examples,'four_star_exp_8K4':str(ratio)}


def check_symbolic() -> dict:
    # Pure polynomial identity, with no inequalities or spin specializations.
    import sympy as s
    g,t,fx,fy=s.symbols('g t fx fy')
    aa=s.symbols('a0:3'); bb=s.symbols('b0:3')
    cc=s.symbols('c0:3'); kk=s.symbols('k0:3')
    D=1+t*g
    old=sum(bb[i]*cc[i] for i in range(3))-fy-g*(sum(aa[i]*cc[i] for i in range(3))-fx)
    gp=(g+t)/D
    new=sum((bb[i]+t*aa[i])*(cc[i]+t*kk[i])/D**2 for i in range(3))-(fy+t*fx)/D
    new-=gp*(sum((aa[i]+t*bb[i])*(cc[i]+t*kk[i])/D**2 for i in range(3))-(fx+t*fy)/D)
    S=sum((bb[i]-g*aa[i])*(kk[i]-g*cc[i]) for i in range(3))
    residual=s.factor(new-(1-t*t)*old/D**2-t*(1-t*t)*S/D**3)
    assert residual==0
    return {'generic_rational_identity_residual':str(residual)}


if __name__=='__main__':
    print(json.dumps({'bond':check_bond(),'terminal':check_terminal(),
                      'symbolic':check_symbolic(),
                      'author':'Lacia','nonauthor_review':False},indent=2))
