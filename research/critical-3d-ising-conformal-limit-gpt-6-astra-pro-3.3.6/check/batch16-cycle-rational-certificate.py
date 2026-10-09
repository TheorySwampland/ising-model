"""Exact rational certificate for one physical cycle, without a transfer rerun."""
from fractions import Fraction as Q
from pathlib import Path
import hashlib
import json
import sys

sys.set_int_max_str_digits(20000)
n = 256
t = Q(31, 32)
P = t**n
k = (1-P)/(1+P)
q = 1-k*k
d = (1-t)/(1+t)
a = n*d
z = d*d
den = k*(1+z)+q*a
N = q*(3*k*k-a*k**3-3*q*a*a)+z*(k*k*(1+q)-4*k*q*a)-k*k*z*z
K = a*(3-z)/(2*k**3)-Q(3,2)*q*a*a/k**4
D0 = a/k
E = 2*a/den
R = 2*K-E-D0
alpha_required = (E-D0)/(K-D0)

bounds = []
def record(label, left, relation, right):
    left, right = Q(left), Q(right)
    ok = {"<": left < right, ">": left > right, "==": left == right}[relation]
    assert ok, label
    bounds.append((label, left, relation, right))

record("one-block lower bound", t**32, ">", Q(1,3))
record("one-block upper bound", t**32, "<", Q(1,2))
record("cycle-product lower bound", P, ">", Q(1,6561))
record("cycle-product upper bound", P, "<", Q(1,256))
record("k lower bound", k, ">", Q(99,100))
record("q lower bound", q, ">", Q(1,2000))
record("q upper bound", q, "<", Q(1,64))
record("a lower bound", a, ">", 4)
record("a upper bound", a, "<", 5)
record("negative loop coefficient", 3-a*k**3, "<", -Q(4,5))
record("negative contribution", q*(3-a*k**3), "<", -Q(1,2500))
record("positive discretization contribution", z*(1+q), "<", Q(1,3000))
record("full numerator versus its upper bound", N, "<", q*(3-a*k**3)+z*(1+q))
record("hand numerator certificate", N, "<", -Q(1,15000))
record("positive source compensation", K-D0, ">", 0)
record("positive energy excess", E-D0, ">", 0)
record("exact remainder identity", R, "==", a*N/(k**4*den))
record("strict negative original-sign remainder", R, "<", 0)
record("retained-budget lower bound", (E+D0)/K, ">", Q(20007,10000))
record("required block compensation coefficient", alpha_required, ">", Q(1001,500))
record("the established bare coefficient is respected", E/K, "<", 2)

def fq(x):
    return {"numerator": str(x.numerator), "denominator": str(x.denominator), "decimal_approximation": float(x)}

record_path = Path(__file__).with_suffix(".json")
result = {
    "schema": "ising-3.3.6-batch16-cycle-rational-certificate-v1",
    "execution_order": 3,
    "execution_scope": "New exact rational certificate only. Neither of the two previously executed polynomial transfer-matrix computations is rerun.",
    "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    "model": {"vertices": n, "graph": "simple cycle", "edge_tangent": "31/32", "edge_coupling": "log(63)/2", "source_weights": "1 at every original vertex", "observations": "all original vertices", "magnetic_field": 0},
    "display_homogeneity": "K, E, D0 and R below are the original raw quartic quantities divided by the same positive F^4, F=k/d. This does not substitute a source variance or change the actual experiment.",
    "exact_values": {name: fq(x) for name, x in [
        ("P",P),("k",k),("q",q),("d",d),("a",a),("z",z),("N",N),
        ("K_over_F4",K),("D0_over_F4",D0),("E_over_F4",E),("R_over_F4",R),
        ("R_over_K",R/K),("retained_ratio",(E+D0)/K),("required_block_coefficient",alpha_required)
    ]},
    "exact_comparisons": [{"label": label, "left": fq(left), "relation": relation, "right": fq(right)} for label,left,relation,right in bounds],
    "scope": "A finite positive-source counterexample to E+D0 <= 2K and to the proposed uniform compensation coefficient 2. No claim against the original three-dimensional critical scaling-limit problem."
}
record_path.write_text(json.dumps(result, indent=2)+"\n")
print(json.dumps({"all_exact_comparisons_passed": len(bounds), "retained_ratio": float((E+D0)/K), "required_block_coefficient": float(alpha_required), "N": float(N), "record": str(record_path)}, indent=2))
