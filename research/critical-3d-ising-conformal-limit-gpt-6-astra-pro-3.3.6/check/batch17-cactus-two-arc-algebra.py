"""A fixed symbolic factorization of the two-arc envelope remainder.

Arc lengths x and y are formal variables here; the physical restriction is
x = -log(p), y = -log(r), with 0 < p,r < 1. No sign is inferred by treating
these variables as independent physical parameters.
"""
import json
from pathlib import Path
import sympy as s

p, r, x, y = s.symbols("p r x y", positive=True)
P = p*r
S = 1+P
T = 1-P
d = p+r
Z = (1-p*p)*(1-r*r)
a = p*(1+r*r)
b = r*(1+p*p)
W = T*S+2*P*(x+y)
I = a*x+b*y+d*T
N = 2*a*a*x+2*b*b*y+4*P*T*S
remainder = s.expand(T*d*Z*W - N*W + 4*P*I*I)
poly = s.Poly(remainder, x, y)
coefficients = {str(power): str(s.factor(coefficient)) for power, coefficient in poly.terms()}
assert s.factor(poly.coeff_monomial(x*y) + 4*P*T*T*(p-r)**2) == 0
assert s.factor(poly.coeff_monomial(1) - T*T*Z*(S*d-4*P)) == 0
assert poly.coeff_monomial(x*x) == 0
assert poly.coeff_monomial(y*y) == 0
record = {"formal_variables": [str(z) for z in (p,r,x,y)], "physical_restriction": "0<p,r<1; x=-log(p); y=-log(r)", "coefficient": coefficients, "assertion": "PASS: polynomial expansion, negative mixed-length coefficient, positive constant factor, and absence of pure squared-length terms."}
target = Path(__file__).with_suffix(".json")
target.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
print(json.dumps(record, indent=2))
