"""Exact new retained-transport checks; no simulation or critical inference."""
from fractions import Fraction as F
from itertools import product
from math import prod
import json
from pathlib import Path

ei = (1, 0, 0)
ej = (0, 1, 0)
ek = (0, 0, 1)
dirs = [ei, ej, ek, (-1, 0, 0), (0, -1, 0), (0, 0, -1)]
def add(x, y): return tuple(a+b for a,b in zip(x,y))
def sub(x, y): return tuple(a-b for a,b in zip(x,y))
def mul(c, x): return tuple(c*a for a in x)
def neighbors(x): return [add(x,d) for d in dirs]
origin = (1, 0, 0)
core = [origin, add(origin,mul(2,ei)), add(origin,(2,2,0)), add(origin,mul(2,ej))]
affected = sorted(set(y for x in core for y in neighbors(x)))
halo = sorted(set(y for x in affected for y in neighbors(x)))
outside = [x for x in halo if x not in core]
assert len(affected) == 20
assert all(sum(x)%2 == 0 for x in affected)
assert all(sum(x)%2 == 1 for x in halo)

def power2(n): return F(2**n) if n >= 0 else F(1,2**(-n))
def zfield(n): return power2(n)+power2(-n)
def mfield(n): return (power2(n)-power2(-n))/zfield(n)
# This is beta = log 2, with exact rational Bernoulli means and star weights.
def rotate(s, sign=1):
    out = [None]*4
    for k in range(4): out[(k+sign)%4] = s[k]
    return tuple(out)

def record(s, exterior):
    out = dict(exterior)
    out.update(zip(core,s))
    return out
def star_fields(s, exterior):
    w = record(s,exterior)
    return {x:sum(w[y] for y in neighbors(x)) for x in affected}
def weight(s, exterior): return prod(zfield(n) for n in star_fields(s,exterior).values())
def even_sum(s, exterior): return sum(mfield(n) for n in star_fields(s,exterior).values())
states = list(product((-1,1),repeat=4))
far_defect = sub(origin,mul(2,ei))
shells = [
    {x:1 for x in outside},
    {x:(-1 if x == far_defect else 1) for x in outside},
    {x:(-1 if x[0]%2 else 1) for x in outside},
    {x:(-1 if (3*x[0]+5*x[1]+7*x[2])%5 in (0,1) else 1) for x in outside},
]
checks = 0
nonzero_scores = 0
nonzero_flat_changes = 0
for ext in shells:
    weights = {s:weight(s,ext) for s in states}
    total = sum(weights.values())
    probs = {s:weights[s]/total for s in states}
    rho_plus = {s:weights[rotate(s,-1)]/weights[s] for s in states}
    rho_minus = {s:weights[rotate(s,1)]/weights[s] for s in states}
    nonzero_scores += sum(rho_plus[s] != rho_minus[s] for s in states)
    assert sum(probs[s]*rho_plus[s] for s in states) == 1
    assert sum(probs[s]*rho_minus[s] for s in states) == 1
    checks += 2
    values = [[F(x[0]),F(x[1]),F(x[0]**2+2*x[1]*x[2])] for x in core]
    obs = {}
    for s in states:
        fields = [sum(s[k]*values[k][j] for k in range(4)) for j in range(3)]
        obs[s] = fields+[even_sum(s,ext)]
    for degree in range(5):
        for labels in product(range(4),repeat=degree):
            test = {s:prod(obs[s][j] for j in labels) for s in states}
            lhs = sum(probs[s]*(rho_plus[s]-rho_minus[s])*test[s] for s in states)
            rhs = sum(probs[s]*(test[rotate(s,1)]-test[rotate(s,-1)]) for s in states)
            assert lhs == rhs
            checks += 1
    for s in states:
        for j in range(3):
            actual = obs[rotate(s,1)][j]-obs[s][j]
            predicted = sum(s[k]*(values[(k+1)%4][j]-values[k][j]) for k in range(4))
            assert actual == predicted
            checks += 1
        nonzero_flat_changes += even_sum(rotate(s,1),ext) != even_sum(s,ext)

# A two-defect witness for failure of flat retained-mean conservation.
s0 = (-1,1,1,1)
ext = shells[1]
flat_delta = even_sum(rotate(s0,1),ext)-even_sum(s0,ext)
assert flat_delta == 2*mfield(4)-mfield(2)-mfield(6)
t = mfield(2)
assert flat_delta == 4*t**3*(1-t*t)/((1+t*t)*(1+3*t*t))
assert flat_delta > 0

# The local three-variable coefficient used in the covariance lower bound.
walsh = {}
for A in (-3,-1,1,3):
    walsh[A] = sum(F(prod(s),8)*mfield(A+sum(s)) for s in product((-1,1),repeat=3))
gamma = (mfield(4)-2*mfield(2))/8
assert walsh[1] == walsh[-1] == gamma
assert gamma == -t**3/(4*(1+t*t))
assert gamma < 0
# Only the center can contain the three positive-axis neighbors.
B0 = [ei,ej,ek]
possible = set(neighbors(ei))
for v in B0[1:]: possible &= set(neighbors(v))
assert possible == {(0,0,0)}
# Same 6Z^3 center class cannot couple distinct update triples.
for delta in product((-6,0,6),repeat=3):
    if delta == (0,0,0): continue
    B1 = [add(delta,v) for v in B0]
    assert min(sum(abs(a-b) for a,b in zip(x,y)) for x in B0 for y in B1) > 2

# Independently reconstruct the row of the step-two plaquette source.
def monomial(p, powers): return prod(z**n for z,n in zip(p,powers))
def derivative(p,powers,i):
    if powers[i] == 0: return F(0)
    q = list(powers)
    q[i] -= 1
    return powers[i]*monomial(p,q)
def discrete_source(a, site, hp, fp):
    anchors = [site,sub(site,mul(2,ei)),sub(site,(2,2,0)),sub(site,mul(2,ej))]
    ans = F(0)
    for x in anchors:
        vertices = [x,add(x,mul(2,ei)),add(x,(2,2,0)),add(x,mul(2,ej))]
        k = vertices.index(site)
        center = mul(a,add(x,(1,1,0)))
        h = monomial(center,hp)
        nxt = monomial(mul(a,vertices[(k+1)%4]),fp)
        prv = monomial(mul(a,vertices[(k-1)%4]),fp)
        ans += h*(nxt-prv)
    return ans/(8*a*a)
powers = [p for p in product(range(3),repeat=3) if sum(p) <= 2]
matrix_checks = 0
for a in (F(1,7),F(1,3),F(2,5)):
    for hp in powers:
        for fp in powers:
            if min(sum(hp),sum(fp)) > 1: continue
            p = mul(a,origin)
            target = derivative(p,hp,1)*derivative(p,fp,0)-derivative(p,hp,0)*derivative(p,fp,1)
            assert discrete_source(a,origin,hp,fp) == target
            matrix_checks += 1
    hp,fp = (1,1,0),(2,0,0)
    p = mul(a,origin)
    target = derivative(p,hp,1)*derivative(p,fp,0)-derivative(p,hp,0)*derivative(p,fp,1)
    assert discrete_source(a,origin,hp,fp)-target == 2*a*a
    matrix_checks += 1

out = {
    "status":"PASS",
    "model":"genuine NN Ising retained conditional kernel; beta=log(2); twenty full-degree even stars",
    "core_odd_sites":core,
    "affected_even_stars":len(affected),
    "retained_odd_halo_sites":len(halo),
    "exterior_patterns":len(shells),
    "exact_rn_and_transport_identities":checks,
    "nonzero_oriented_scores":nonzero_scores,
    "nonzero_flat_retained_mean_changes":nonzero_flat_changes,
    "flat_witness":str(flat_delta),
    "three_spin_walsh_coefficient":str(gamma),
    "step_two_source_matrix_checks":matrix_checks,
    "scope":"No critical sampling, finite-volume extrapolation, Ward amplitude, spectral gap of the critical field, or legacy checker replay.",
}
Path(__file__).with_suffix(".json").write_text(json.dumps(out,ensure_ascii=False,indent=2)+"\n")
print(json.dumps(out,ensure_ascii=False,indent=2))

