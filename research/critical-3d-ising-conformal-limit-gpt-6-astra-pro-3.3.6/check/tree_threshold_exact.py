#!/usr/bin/env python3
"""Exact algebra checks for the tree threshold appendix.

This checks closed moment formulas, rational identities, Bernstein positivity,
and Q(sqrt(2)) critical constants. It does not simulate a critical lattice or
serve as a nonparticipant review.
"""
from fractions import Fraction as F
from math import comb
import json


def trim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def padd(a, b):
    c = [F(0)] * max(len(a), len(b))
    for i, x in enumerate(a):
        c[i] += x
    for i, x in enumerate(b):
        c[i] += x
    return trim(c)


def pscale(a, k):
    return trim([F(k) * x for x in a])


def pmul(a, b):
    c = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] += x * y
    return trim(c)


def ppow(a, n):
    c = [F(1)]
    for _ in range(n):
        c = pmul(c, a)
    return c


def pder(a):
    return trim([F(i) * a[i] for i in range(1, len(a))] or [F(0)])


class RF:
    """Small exact rational function; equality is polynomial cross multiplication."""
    def __init__(self, n=0, d=1):
        self.n = [F(n)] if isinstance(n, (int, F)) else trim([F(x) for x in n])
        self.d = [F(d)] if isinstance(d, (int, F)) else trim([F(x) for x in d])
        assert any(self.d)

    @staticmethod
    def cast(v):
        return v if isinstance(v, RF) else RF(v)

    def __add__(self, other):
        other = self.cast(other)
        return RF(padd(pmul(self.n, other.d), pmul(other.n, self.d)),
                  pmul(self.d, other.d))

    __radd__ = __add__

    def __neg__(self):
        return RF(pscale(self.n, -1), self.d)

    def __sub__(self, other):
        return self + (-self.cast(other))

    def __rsub__(self, other):
        return self.cast(other) - self

    def __mul__(self, other):
        other = self.cast(other)
        return RF(pmul(self.n, other.n), pmul(self.d, other.d))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = self.cast(other)
        assert any(other.n)
        return RF(pmul(self.n, other.d), pmul(self.d, other.n))

    def __rtruediv__(self, other):
        return self.cast(other) / self

    def __pow__(self, n):
        assert isinstance(n, int) and n >= 0
        return RF(ppow(self.n, n), ppow(self.d, n))

    def derivative(self):
        return RF(padd(pmul(pder(self.n), self.d),
                       pscale(pmul(self.n, pder(self.d)), -1)),
                  ppow(self.d, 2))

    def equal(self, other):
        other = self.cast(other)
        return pmul(self.n, other.d) == pmul(other.n, self.d)


def geom(z, h):
    return sum((z ** j for j in range(h)), F(0))


# Finite closed solutions, including q=1 and xi=1 resonances.
parameters = [F(1, 100), F(1, 9), F(1, 4), F(1, 3),
              F(7, 20), F(9, 25), F(1, 2), F(3, 4)]
depth_checks = 0
for s in parameters:
    q = 4 * s
    xi = 4 * s / (1 + s)
    e = (1 - s) / (1 + s)
    qh, C, H = F(1), F(1), F(1)
    ur, lr, K, V = F(2), F(0), F(2), F(0)
    for h in range(25):
        D = (2 * s / (1 + s)) * H - s * qh
        assert C == 2 ** h * (1 + s * geom(2 * s, h))
        assert H == (1 + s) / (2 * s) * q ** h - (1 - s) / (2 * s) * xi ** h
        assert D == (1 - s) * q ** h - e * xi ** h
        assert ur == 2 + 6 * s * geom(q, h)
        assert lr == 2 * ((1 - s) * geom(q, h) - e * geom(xi, h))
        assert D >= 0 and K > 0 and V >= 0
        depth_checks += 1
        # ur=U/r and lr=L/r remove all square roots from the recurrences.
        Knew = 2 * K + 8 * s * qh * ur + 12 * s * s * qh * qh
        Vnew = 2 * V + 8 * s * qh * lr + 8 * s * qh * D + 4 * D * D
        Cnew = 2 * C + 2 * s * qh
        Hnew = xi * H + 2 * s * qh
        ur, lr = ur + 6 * s * qh, lr + 2 * D
        qh, C, H, K, V = qh * q, Cnew, Hnew, Knew, Vnew

s = RF([0, 1])
kminus = 2 * (1 - s) * (1 + 3*s - 2*s**2) / ((1 - 2*s)*(1 - 8*s**2))
vminus = (
    2*(1-s)*(6*s**2-s+1)/((1-2*s)*(1-8*s**2))
    - 4*(1-s)*(4*s**2-2*s+1)/((1-2*s)*(1+s-8*s**2))
    + 2*(1-s)**2/(1+2*s-7*s**2)
)
Pn = [0, 0, 3, 6, 1, -50, 16]
Pd = pmul(pmul([1, 3, -2], [1, 1, -8]), [1, 2, -7])
ratio_minus_v_over_k = RF(Pn, Pd)
assert (vminus / kminus).equal(ratio_minus_v_over_k)

Q = [3, 18, 38, -32, -597, -346, 2596, -1056, 320, -1088]
assert ratio_minus_v_over_k.derivative().equal(RF(pmul([0, 2], Q), ppow(Pd, 2)))

bernstein = [
    F(3), F(15, 4), F(595, 128), F(5085, 896),
    F(385155, 57344), F(1730557, 229376),
    F(14465499, 1835008), F(123339, 16384),
    F(1705937, 262144), F(10733397, 2097152),
]
assert all(x > 0 for x in bernstein)
# Verify Q(3x/8) exactly as a positive Bernstein sum on 0<=x<=1.
power_scaled = [F(c) * F(3, 8) ** i for i, c in enumerate(Q)]
expanded = [F(0)]
for i, bi in enumerate(bernstein):
    term = pmul([F(0)] * i + [F(1)], ppow([1, -1], 9-i))
    expanded = padd(expanded, pscale(term, bi * comb(9, i)))
assert expanded == power_scaled

ratio_plus_v_over_k = (1-s)*(4*s**2+7*s-1)/(3*s**2*(4*s+3))
assert ratio_plus_v_over_k.derivative().equal(
    -2*(32*s**2+6*s-3)/(3*s**3*(4*s+3)**2)
)


class Q2:
    """Exact a+b*sqrt(2), for critical constants."""
    def __init__(self, a=0, b=0):
        self.a, self.b = F(a), F(b)

    @staticmethod
    def cast(x):
        return x if isinstance(x, Q2) else Q2(x)

    def __add__(self, other):
        other = self.cast(other)
        return Q2(self.a + other.a, self.b + other.b)
    __radd__ = __add__

    def __neg__(self):
        return Q2(-self.a, -self.b)

    def __sub__(self, other):
        return self + (-self.cast(other))

    def __rsub__(self, other):
        return self.cast(other) - self

    def __mul__(self, other):
        other = self.cast(other)
        return Q2(self.a*other.a + 2*self.b*other.b,
                  self.a*other.b + self.b*other.a)
    __rmul__ = __mul__

    def __truediv__(self, other):
        other = self.cast(other)
        norm = other.a**2 - 2*other.b**2
        assert norm != 0
        return self * Q2(other.a/norm, -other.b/norm)

    def __rtruediv__(self, other):
        return self.cast(other) / self

    def __pow__(self, n):
        out = Q2(1)
        for _ in range(n):
            out = out * self
        return out

    def __eq__(self, other):
        other = self.cast(other)
        return self.a == other.a and self.b == other.b


def peval(a, x):
    out = Q2(0)
    for coeff in reversed(a):
        out = out*x + coeff
    return out


root2 = Q2(0, 1)
sc = root2 / 4
critical_ratio = (32*root2 - 33)/3
AK = 12*sc**2*(4*sc+3)/(4*sc-1)
AV = 4*(1-sc)*(4*sc**2+7*sc-1)/(4*sc-1)
assert AK/2 == (15+12*root2)/4
assert AV/2 == (19+4*root2)/4
assert 1+4*AV/AK == critical_ratio
assert 1+4*peval(Pn, sc)/peval(Pd, sc) == critical_ratio
c0 = (1-sc)/(1-2*sc)
assert c0 == (3+root2)/2
assert (AK/2)/(2*c0**2) == (3+6*root2)/14
assert (AV/2)/(c0**2) == (23-10*root2)/7

# Independent substitution of general-b moment constants at b=y^2,t^2=y^-3.
y = RF([0, 1])
b, tsq = y**2, 1/y**3
dstar = b*tsq*(1-tsq)/(b*(1+tsq)-2)
ustar = 2*(b**2-1)*tsq/(b**2*tsq-1)
lstar = 2*(b-1)*dstar/(b**2*tsq-1)
NK = 4*b*(b-1)*tsq*ustar + 2*b*(b-1)*(b**2+b-3)*tsq**2
NV = (4*b*(b-1)*tsq*lstar + 4*b*(b-1)**2*tsq*dstar
      + 2*b*(b-1)*dstar**2)
A, B, Cc = y**2+y+1, y**2+y-1, y**2+3*y+1
general_critical_v_over_k = (A+2*(y+1)**2*B)/(B**2*Cc)
assert (NV/NK).equal(general_critical_v_over_k)
assert (((y+1)**2/B).derivative()).equal(-(y+1)*(y+3)/B**2)

# Uniform binary critical-window geometric margin.
rho = F(20, 27)
gamma_max = 8*F(9, 25)**2
assert gamma_max*rho == F(96, 125) < 1

print(json.dumps({
    "status": "passed",
    "finite_closed_moment_parameter_count": len(parameters),
    "finite_closed_moment_depth_checks": depth_checks,
    "resonances_included": ["q=1 at s=1/4", "xi=1 at s=1/3"],
    "subthreshold_ratio_identity": "exact polynomial cross multiplication",
    "subthreshold_derivative": "exact polynomial identity",
    "positive_Bernstein_coefficients": [str(x) for x in bernstein],
    "superthreshold_derivative": "exact rational identity",
    "critical_arithmetic": "Q(sqrt(2))",
    "critical_ratio": "(32*sqrt(2)-33)/3",
    "general_branch_threshold_identity": "exact rational-function identity",
    "uniform_window_gamma_times_rho": str(gamma_max*rho),
    "scope": "actual finite free regular trees; auxiliary moment threshold"
}, indent=2))

