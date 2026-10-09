"""One fixed new exact-rational check for B16 HO; no inherited helper."""
from fractions import Fraction as F
from itertools import product
from functools import lru_cache
from pathlib import Path
import hashlib
import json
import math
import sys

sys.set_int_max_str_digits(0)
N = 6
vertices = [(0,0,0),(1,0,0),(2,0,0),(0,1,0),(1,1,0),(2,1,0)]
edges = [(i,j) for i in range(N) for j in range(i+1,N)
         if sum(abs(a-b) for a,b in zip(vertices[i],vertices[j])) == 1]
assert edges == [(0,1),(0,3),(1,2),(1,4),(2,5),(3,4),(4,5)]
tanh = [F(1+(k % 3),256) for k in range(len(edges))]
w = list(range(1,N+1))
spins = [tuple(1 if mask & (1<<i) else -1 for i in range(N))
         for mask in range(1<<N)]
raw = []
Xs = []
for spin in spins:
    # Multiplying by the denominators removes only spin-independent edge factors.
    a = 1
    for (i,j),t in zip(edges,tanh):
        a *= t.denominator+t.numerator*spin[i]*spin[j]
    raw.append(a)
    Xs.append(sum(wi*si for wi,si in zip(w,spin)))
Z = sum(raw)
Cnum = sum(a*x*x for a,x in zip(raw,Xs))
C = F(Cnum,Z)
m = []
Uraw = []
for subset in range(1<<N):
    chars = [math.prod(spin[i] for i in range(N) if subset & (1<<i))
             for spin in spins]
    m.append(F(sum(a*c for a,c in zip(raw,chars)),Z))
    Uraw.append(F(sum(a*x*c for a,x,c in zip(raw,Xs,chars)),Z))
G = [[m[(1<<i)^(1<<j)] if i != j else F(1) for j in range(N)]
     for i in range(N)]
A = [[G[i][j] if i != j else F(0) for j in range(N)] for i in range(N)]
s = [Uraw[1<<i]**2/C for i in range(N)]
rho = F(1,4)
L = F(1,8)
a_corr = max(A[i][j] for i in range(N) for j in range(N) if i != j)
row = max(sum(r) for r in A)
trace = sum(A[i][j]**2 for i in range(N) for j in range(N))
assert row <= rho
assert trace <= L
assert -2*A[0][1] < 0  # A is not a covariance; the vector is e_0-e_1.
assert sum(s) <= 1+row

@lru_cache(None)
def haf(subset):
    if not subset:
        return F(1)
    assert subset.bit_count() % 2 == 0
    i = (subset & -subset).bit_length()-1
    rest = subset ^ (1<<i)
    return sum((A[i][j]*haf(rest ^ (1<<j))
                for j in range(N) if rest & (1<<j)),F(0))

for B in range(1<<N):
    n = B.bit_count()
    if n % 2 == 0:
        assert 0 <= m[B] <= haf(B)
        assert haf(B) <= rho**(n//2)
        if n:
            assert haf(B) <= a_corr*rho**(n//2-1)
    else:
        # Avoid sqrt(C): compare the unnormalized source coefficients directly.
        bound = sum((Uraw[1<<i]*haf(B ^ (1<<i))
                     for i in range(N) if B & (1<<i)),F(0))
        assert 0 <= Uraw[B] <= bound

def mm(B,D):
    return [[sum((B[i][k]*D[k][j] for k in range(N)),F(0))
             for j in range(N)] for i in range(N)]

powers = [[[F(i==j) for j in range(N)] for i in range(N)]]
for _ in range(N):
    powers.append(mm(powers[-1],A))
logcoeff = [F(0)]*(N+1)
for k in range(2,N+1,2):
    logcoeff[k] = sum(powers[k][i][i] for i in range(N))/k
zcoeff = [F(1)]+[F(0)]*N
for n in range(1,N+1):
    zcoeff[n] = sum((k*logcoeff[k]*zcoeff[n-k] for k in range(1,n+1)),F(0))/n
cycle_check = {}
for n in range(0,N+1,2):
    squarefree = sum((haf(B)**2 for B in range(1<<N) if B.bit_count()==n),F(0))
    assert squarefree <= zcoeff[n]
    cycle_check[n] = (squarefree,zcoeff[n])

# Independent original spin-pair enumeration, with exact q atoms and H insertions.
dnum = [0]*(1<<N)
nnum = [0]*(1<<N)
for i,spin in enumerate(spins):
    for j,tau in enumerate(spins):
        qmask = sum((1<<k) for k in range(N) if spin[k]*tau[k] == 1)
        weight = raw[i]*raw[j]
        dnum[qmask] += weight
        nnum[qmask] += weight*Xs[i]*Xs[j]
assert sum(dnum) == Z*Z
assert sum(nnum) == 0

# Safe rational upper constants from exp(x) <= 1/(1-x) and sqrt(3) <= 2.
x0 = L/(2*(1-rho*rho))
d_safe = 2-1/(1-x0)
h = 1-rho**4
j = rho*rho*L
Q = (1+j/h)**3+6*j/h**2*(1+j/h)+4*j*(1+rho**4)/h**3
zstar_safe = 1/(1-j/(2*h))
co_safe = (zstar_safe*Q-1)/(rho*rho)
cv_safe = (zstar_safe-1)/(rho*rho)
x4 = 9*rho*rho*L/(2*(1-9*rho**4))
c4_safe = (1/(1-x4)-1)/(rho*rho)
K0_safe = zstar_safe*Q/d_safe
K1_safe = 2*(co_safe+2*c4_safe)/d_safe
assert d_safe > 0

def apply_channel(values,r):
    out = list(map(F,values))
    for i,ri in enumerate(r):
        old = out
        out = [F(0)]*len(old)
        for mask in range(1<<N):
            out[mask] = ((1+ri)*old[mask]+(1-ri)*old[mask ^ (1<<i)])/2
    return out

def digest_fraction(value):
    ss = str(value.numerator)+"/"+str(value.denominator)
    return {"float":float(value),"numerator_bits":value.numerator.bit_length(),
            "denominator_bits":value.denominator.bit_length(),
            "sha256_of_exact_fraction":hashlib.sha256(ss.encode()).hexdigest()}

def calculate(r):
    dp = apply_channel(dnum,r)
    np = apply_channel(nnum,r)
    alloc = sum(si*si*ri*ri for si,ri in zip(s,r))
    linear = [sum(si*ri*spin[i] for i,(si,ri) in enumerate(zip(s,r))) for spin in spins]
    energy = F(0)
    error = F(0)
    linear_energy = F(0)
    source_score = F(0)
    chi = F(0)
    numerator_ref = F(0)
    high_ref = F(0)
    density4 = F(0)
    for mask,sign in enumerate(spins):
        D = F((1<<N),Z*Z)*dp[mask]
        Nv = F((1<<N),Cnum*Z)*np[mask]
        # This is a second calculation from the independently obtained moment polynomial.
        Db = sum((m[B]**2*math.prod(r[i]*sign[i] for i in range(N) if B & (1<<i))
                  for B in range(1<<N) if B.bit_count()%2 == 0),F(0))
        Nb = sum((Uraw[B]**2/C*math.prod(r[i]*sign[i] for i in range(N) if B & (1<<i))
                  for B in range(1<<N) if B.bit_count()%2 == 1),F(0))
        assert D == Db and Nv == Nb
        assert d_safe <= D <= 2-d_safe
        g = F(Z,Cnum)*np[mask]/dp[mask]
        p = dp[mask]/(Z*Z)
        energy += p*g*g
        error += p*(g-linear[mask])**2
        linear_energy += p*linear[mask]**2
        source_score += p*g*linear[mask]
        chi += (D-1)**2/F(1<<N)
        density4 += (D-1)**4/F(1<<N)
        numerator_ref += Nv*Nv/F(1<<N)
        high_ref += (Nv-linear[mask])**2/F(1<<N)
    assert source_score == alloc
    assert alloc <= linear_energy <= (1+a_corr*rho)*alloc
    assert energy >= alloc/(1+a_corr*rho)
    assert numerator_ref <= zstar_safe*Q*alloc
    assert high_ref <= co_safe*a_corr*a_corr*alloc
    assert density4 <= (c4_safe*a_corr*a_corr)**2
    assert chi <= cv_safe*a_corr*a_corr
    assert energy <= min(F(1),K0_safe*alloc)
    assert error <= K1_safe*a_corr*a_corr*alloc
    return {"energy":energy,"error":error,"allocation":alloc,"chi_square":chi,
            "linear_energy":linear_energy,"numerator_ref":numerator_ref,"high_ref":high_ref}

hard = calculate([F(1)]*N)

# One fixed mixed-channel design:
# site 0: rare hard reveal (erasure), site 1: BSC;
# site 2: random strength; site 3: the exact grouped statistic of two BSC copies.
amplitudes = [
    [(F(0),F(6,7)),(F(1),F(1,7))],
    [(F(2,3),F(1))],
    [(F(1,4),F(2,5)),(F(3,4),F(3,5))],
    [(F(5,7),F(7,12)),(F(1,5),F(5,12))],
    [(F(1),F(1))],[(F(1),F(1))]
]
# Independently recover the site-3 grouped magnitudes and their reference probabilities.
copy_reference = {}
for y1,y2 in product([-1,1],repeat=2):
    mass = (1+F(1,3)*F(1,2)*y1*y2)/4
    T = (F(1,3)*y1+F(1,2)*y2)/(1+F(1,3)*F(1,2)*y1*y2)
    copy_reference[abs(T)] = copy_reference.get(abs(T),F(0))+mass
assert sorted(copy_reference.items()) == sorted(amplitudes[3])
eps = [sum(r*r*p for r,p in choices) for choices in amplitudes]
assert eps[3] == F(11,35)
averaged = {key:F(0) for key in hard}
case_count = 0
for choices in product(*amplitudes):
    r = [v[0] for v in choices]
    prob = math.prod(v[1] for v in choices)
    result = calculate(r)
    for key,val in result.items():
        averaged[key] += prob*val
    case_count += 1
assert case_count == 8
Ae = sum(e*si*si for e,si in zip(eps,s))
assert averaged["allocation"] == Ae
assert averaged["energy"] <= K0_safe*Ae
assert averaged["error"] <= K1_safe*a_corr*a_corr*Ae

report = {
    "schema":"ising-3.3.6-batch16-posterior-off-diagonal-check-v1",
    "status":"PASS",
    "design":"One induced 2 by 3 cubic-lattice ladder with seven nonuniform positive finite couplings; full six-site nonuniform source; full hard observer plus one mixed-channel design with independent amplitude metadata and one grouped repeated physical site.",
    "spin_states":1<<N,"original_spin_pairs":1<<(2*N),"hard_q_atoms":1<<N,
    "mixed_amplitude_cases":case_count,"mixed_sign_atoms":case_count*(1<<N),
    "vertices":vertices,"edges":edges,
    "tanh_couplings":[str(x) for x in tanh],"source_weights":w,
    "C":str(C),"geometric_row":str(row),"geometric_trace":str(trace),
    "max_off_diagonal":str(a_corr),
    "rho_upper":str(rho),"trace_upper":str(L),
    "safe_rational_constants":{"density_lower":str(d_safe),"K0":str(K0_safe),"K1":str(K1_safe)},
    "cycle_coefficient_checks":{
        str(k):{"squarefree":digest_fraction(v[0]),"closed_walk_majorant":digest_fraction(v[1])}
        for k,v in cycle_check.items()},
    "hard":{k:digest_fraction(v) for k,v in hard.items()},
    "mixed":{k:digest_fraction(v) for k,v in averaged.items()},
    "grouped_reliability":str(eps[3]),
    "verification_boundary":"Every original density and source insertion was checked against a separate spin-pair enumeration followed by coordinate stochastic kernels. All assertions use exact fractions and conservative rational upper constants. No critical model simulation, exponent fit, old checker, or nonlocal compression test was run. The finite check does not prove the all-graph series argument or critical-scale passage."
}
out = Path(__file__).with_suffix(".json")
assert not out.exists(), "Preserve an existing run; choose a new output path for any justified follow-up."
out.write_text(json.dumps(report,indent=2)+"\n")
print(json.dumps({"status":"PASS","output":str(out),"spin_pairs":1<<(2*N),
                  "mixed_atoms":case_count*(1<<N),
                  "hard_J":float(hard["energy"]),"hard_allocation":float(hard["allocation"]),
                  "mixed_J":float(averaged["energy"]),"mixed_allocation":float(Ae),
                  "hard_error_ratio":float(hard["error"]/hard["allocation"]),
                  "mixed_error_ratio":float(averaged["error"]/Ae)}))
