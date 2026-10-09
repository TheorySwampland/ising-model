"""B15: fixed rational physical checks, not a graph/source scan.

Run with uv run --no-project python. Only the sibling new B15 JSON is written.
No old checker or output is imported or executed.
"""
from fractions import Fraction as Q
from itertools import product
from decimal import Decimal as D, localcontext
from pathlib import Path
import json


def solve(a, b):
    n = len(b)
    m = [list(a[i]) + [b[i]] for i in range(n)]
    for i in range(n):
        pivot = next(j for j in range(i, n) if m[j][i])
        m[i], m[pivot] = m[pivot], m[i]
        d = m[i][i]
        m[i] = [x / d for x in m[i]]
        for j in range(n):
            if j != i:
                f = m[j][i]
                m[j] = [x - f * y for x, y in zip(m[j], m[i])]
    return [row[-1] for row in m]


def physical(n, edges, w):
    z = Q(0)
    m2 = Q(0)
    m4 = Q(0)
    g = [[Q(0) for _ in range(n)] for _ in range(n)]
    for s in product((-1, 1), repeat=n):
        mass = Q(1)
        for i, j, t in edges:
            mass *= 1 + t * s[i] * s[j]
        x = sum(w[i] * s[i] for i in range(n))
        z += mass
        m2 += mass * x * x
        m4 += mass * x ** 4
        for i in range(n):
            for j in range(n):
                g[i][j] += mass * s[i] * s[j]
    g = [[x / z for x in row] for row in g]
    f = [sum(g[i][j] * w[j] for j in range(n)) for i in range(n)]
    p = [x * x for x in f]
    c = [[x * x for x in row] for row in g]
    energy = sum(x * y for x, y in zip(p, solve(c, p)))
    variance = m2 / z
    deficit = (3 * variance ** 2 - m4 / z) / 2
    d0 = sum(wi * fi ** 3 for wi, fi in zip(w, f))
    return dict(G=g, F=f, C=variance, K=deficit, E=energy, D0=d0)


def dec(x):
    return D(x.numerator) / D(x.denominator)


def serialize(x):
    if isinstance(x, (Q, D)):
        return str(x)
    if isinstance(x, (list, tuple)):
        return [serialize(y) for y in x]
    if isinstance(x, dict):
        return {k: serialize(v) for k, v in x.items()}
    return x


def cycle_aux(t, f):
    n = len(t)
    prod = Q(1)
    for x in t:
        prod *= x
    k = (1 - prod) / (1 + prod)
    beta = (1 - k * k) / 2
    lam = []
    pi = []
    psi = []
    h = []
    b = [(1 - t[(i-1) % n] ** 2 * t[i] ** 2) /
         ((1 + t[(i-1) % n] ** 2) * (1 + t[i] ** 2)) for i in range(n)]
    for i, r in enumerate(t):
        x, y = f[i], f[(i + 1) % n]
        lam.append(((1 + r*r) * (x**4 + y**4) / 2 - r*x*y*(x*x+y*y)) / (1-r*r))
        pi.append(((1 + r**4) * (x**4+y**4) / 2 - 2*r*r*x*x*y*y) / (1-r**4))
        h.append((1+r)**2 / (1+r*r))
        psi.append(r*((3+2*r+3*r*r)*(x*x-y*y)**2 + (1+r)**2*(x-y)**4) /
                   (4*(1-r**4)))
        assert h[-1] * lam[-1] - pi[-1] == psi[-1]
    e0 = sum(pi)
    bigd = sum(b)
    bigs = sum(bi * fi**2 for bi, fi in zip(b, f))
    energy = (e0 - beta*bigs*bigs/(k+beta*bigd))/k
    return dict(k=k, beta=beta, lambda_sum=sum(lam), E0=e0,
                a=max(h), E=energy, S=bigs, D=bigd,
                edge_sos_sum=sum(psi), edge_sos=psi)


# One genuinely branched, heterogeneous, original eight-spin unicycle.
t = [Q(1,3), Q(2,5), Q(3,7), Q(4,9), Q(5,11)]
ce = [(i, (i+1) % 5, t[i]) for i in range(5)]
edges = ce + [(0,5,Q(2,3)), (5,6,Q(3,4)), (2,7,Q(1,2))]
w = [Q(1,3),Q(0),Q(2,5),Q(1,2),Q(1,7),Q(2,3),Q(3,5),Q(4,7)]
full = physical(8, edges, w)
fold = [w[0]+Q(2,3)*w[5]+Q(1,2)*w[6],w[1],w[2]+Q(1,2)*w[7],w[3],w[4]]
cyc = physical(5, ce, fold)
aux = cycle_aux(t, cyc['F'])
assert full['F'][:5] == cyc['F']
assert aux['E'] == cyc['E']
assert aux['lambda_sum'] == aux['k']*cyc['D0']
assert cyc['E'] <= aux['a']*cyc['D0'] <= aux['a']*cyc['K']
assert cyc['K'] <= full['K']
assert full['E']+full['D0'] <= 2*full['K']+(aux['a']-1)*cyc['K']
assert full['E']+full['D0'] <= (1+aux['a'])*full['K']

# A balanced six-cycle with unequal edges, unequal two-source weights,
# and every vertex observed. The two arc products are exactly 1/4.
bt = [Q(1,2),Q(2,3),Q(3,4),Q(3,5),Q(5,6),Q(1,2)]
bw = [Q(2,3),Q(0),Q(0),Q(5,7),Q(0),Q(0)]
balanced = physical(6, [(i,(i+1)%6,bt[i]) for i in range(6)], bw)
ba = cycle_aux(bt, balanced['F'])
assert ba['E'] == balanced['E']
assert 2*balanced['K'] - balanced['E'] - balanced['D0'] >= 0

with localcontext() as ctx:
    ctx.prec = 75
    a = D(4).ln()
    g = dec(Q(8,17))
    k = dec(Q(15,17))
    alpha, gamma = dec(bw[0]), dec(bw[3])
    vd = g*g + g*g*k*k*(a+k)/(2*(k+g*g*a))
    einf = alpha**4 + gamma**4 + 4*g*(alpha**3*gamma+alpha*gamma**3) + (2*g*g+4*vd)*alpha*alpha*gamma*gamma
    residual = g*k*k*alpha*gamma*(alpha-gamma)**2 + 2*g*k*k*(1-g)*(k-g*a)/(k+g*g*a)*alpha*alpha*gamma*gamma
    original_rhs = 2*dec(balanced['K'])-dec(balanced['D0'])
    assert abs(original_rhs-einf-residual) < D('1e-65')
    assert dec(balanced['E']) < einf < original_rhs
    balanced_envelope = dict(half_length=a, g=g, k=k, product_norm=vd,
                             E_infinity=einf, compensated_infinity=residual,
                             finite_to_infinity_gap=einf-dec(balanced['E']))

# Exact inadmissibility witness: edge amplitudes alone do not define the cone.
relaxed_f = [Q(1),Q(3,4),Q(1),Q(3,4)]
relaxed_hf = [Q(5,3)*relaxed_f[i]-Q(2,3)*(relaxed_f[(i-1)%4]+relaxed_f[(i+1)%4]) for i in range(4)]
assert relaxed_hf == [Q(2,3),Q(-1,12),Q(2,3),Q(-1,12)]
edge_amplitudes = []
for i in range(4):
    x,y=relaxed_f[i],relaxed_f[(i+1)%4]
    edge_amplitudes.append([(x-Q(1,2)*y)/Q(3,4),(y-Q(1,2)*x)/Q(3,4)])
assert all(x >= 0 for row in edge_amplitudes for x in row)

result = {
    'purpose':'One fixed exact original-spin unicycle check, one fixed balanced-cycle/envelope check, and one exact response-cone witness. No scan, optimization, random sampling, or old replay.',
    'unicycle': {'edge_tangents':edges,'source':w,'folded_source':fold,
                 'full':{k:v for k,v in full.items() if k not in ('G','F')},
                 'folded_cycle':{k:v for k,v in cyc.items() if k not in ('G','F')},
                 'cycle_auxiliary':aux,'K_minus_folded_K':full['K']-cyc['K'],
                 'new_unicycle_remainder':(1+aux['a'])*full['K']-full['E']-full['D0']},
    'balanced_cycle': {'edge_tangents':bt,'source':bw,
                       'physical':{k:v for k,v in balanced.items() if k not in ('G','F')},
                       'compensated_finite':2*balanced['K']-balanced['E']-balanced['D0'],
                       'envelope':balanced_envelope},
    'cone_witness': {'tangent':Q(1,2),'F':relaxed_f,'H0F':relaxed_hf,
                     'w':[Q(17,15)*x for x in relaxed_hf], 'edge_amplitudes':edge_amplitudes},
    'assertions':'All exact rational assertions and the single 75-digit envelope consistency check passed.'
}
out = Path(__file__).with_suffix('.json')
out.write_text(json.dumps(serialize(result), indent=2) + '\n')
print(json.dumps({'output':str(out),'checks':'passed','unicycle_E_over_K':float(full['E']/full['K']),
                  'balanced_finite_residual':float(2*balanced['K']-balanced['E']-balanced['D0']),
                  'balanced_envelope_residual':str(balanced_envelope['compensated_infinity'])},indent=2))
