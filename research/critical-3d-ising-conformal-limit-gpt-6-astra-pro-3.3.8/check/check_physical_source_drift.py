"""Exact finite algebra for batch-05 real magnetic bulk response.

This checks finite identities, not a critical asymptotic. All counted
assertions use Fraction. The positive lambda arrays below calibrate only
the scalar product kernels; finite polynomial products need not be MGFs.
No older checker is imported or executed.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import factorial
from pathlib import Path
import json

N = 10
counts = defaultdict(int)

def chk(group, condition):
    if not condition:
        raise AssertionError(group)
    counts[group] += 1

def zero():
    return [F(0)] * (N + 1)

def const(x):
    z = zero()
    z[0] = F(x)
    return z

def add(a, b):
    return [a[i] + b[i] for i in range(N + 1)]

def scale(a, c):
    return [x * c for x in a]

def sub(a, b):
    return add(a, scale(b, -1))

def mul(a, b):
    return [sum((a[j] * b[i-j] for j in range(i+1)), F(0))
            for i in range(N+1)]

def inv(a):
    assert a[0]
    z = zero()
    z[0] = 1/a[0]
    for i in range(1, N+1):
        z[i] = -sum((a[j]*z[i-j] for j in range(1, i+1)), F(0))/a[0]
    return z

def div(a, b):
    return mul(a, inv(b))

def diff(a):
    return [F(i+1)*a[i+1] for i in range(N)] + [F(0)]

def integ(a):
    return [F(0)] + [a[i-1]/i for i in range(1,N+1)]

def log_unit(a):
    assert a[0] == 1
    return integ(div(diff(a), a))

def theta_mul(a):
    return [F(0)] + a[:N]

def exp_linear_quadratic(p, q):
    # Coefficients of exp(theta*p + theta^2*q/2), by its ODE.
    out = zero()
    out[0] = 1
    for n in range(1, N+1):
        out[n] = (p*out[n-1] + (q*out[n-2] if n >= 2 else 0))/n
    return out

def laws(n, edges, tanh, weights, tilted=False):
    rows = []
    for spins in product((-1, 1), repeat=n):
        mass = F(1)
        for i, j in edges:
            mass *= 1 + tanh*spins[i]*spins[j]
        x = sum(weights[i]*spins[i] for i in range(n))
        if tilted:
            # Real theta = log(2), with integral source coefficients.
            assert x.denominator == 1
            mass *= F(2)**x.numerator
        rows.append((spins, x, mass))
    z = sum((r[2] for r in rows), F(0))
    return [(s,x,w/z) for s,x,w in rows]

def mean(rows, fn):
    return sum((w*fn(s,x) for s,x,w in rows), F(0))

def conditional_records(rows, observed):
    groups = defaultdict(list)
    for s,x,w in rows:
        groups[tuple(s[i] for i in observed)].append((s,x,w))
    out = []
    for key, group in groups.items():
        prob = sum((w for _,_,w in group), F(0))
        p = sum((w*x for _,x,w in group), F(0))/prob
        second = sum((w*x*x for _,x,w in group), F(0))/prob
        third = sum((w*(x-p)**3 for _,x,w in group), F(0))/prob
        out.append((prob,p,second-p*p,third))
    return out

def raw_mgf(rows):
    return [mean(rows,lambda s,x,k=k:x**k)/factorial(k)
            for k in range(N+1)]

def gaussian_mixture_mgf(records):
    # Direct Gaussian moment formula, independently of the ODE above.
    out = zero()
    for prob,p,q,_ in records:
        for n in range(N+1):
            moment = sum(
                (F(factorial(n),2**j*factorial(j)*factorial(n-2*j))
                 * p**(n-2*j)*q**j for j in range(n//2+1)), F(0))
            out[n] += prob*moment/factorial(n)
    return out

def weighted_numerator(records, v, p_pow=0, d_pow=0, score_pow=0):
    out = zero()
    for prob,p,q,_ in records:
        d = v-q
        w = exp_linear_quadratic(p,-d)
        score = const(p)
        score[1] = -d
        term = const(p**p_pow*d**d_pow)
        for _ in range(score_pow):
            term = mul(term,score)
        out = add(out,scale(mul(w,term),prob))
    return out

fixtures = [
    ("path3",3,[(0,1),(1,2)],F(1,3),[1],[[1,2,1],[2,1,3]]),
    ("cycle4",4,[(0,1),(1,2),(2,3),(3,0)],F(1,4),[0,2],
     [[1,1,2,1],[2,3,1,2]]),
    ("star4",4,[(0,1),(0,2),(0,3)],F(1,2),[0],
     [[1,2,1,3],[3,1,2,1]]),
]
details = []
nonzero_conditional_third = False
for name,n,edges,t,observed,source_list in fixtures:
    for ws in source_list:
        a = [F(x) for x in ws]
        rows = laws(n,edges,t,a)
        records = conditional_records(rows,observed)
        v = mean(rows,lambda s,x:x*x)
        delta = 3*v*v-mean(rows,lambda s,x:x**4)
        chk("finite_sources",delta > 0)
        nonzero_conditional_third |= any(third != 0 for _,_,_,third in records)
        chk("conditional_total_variance",
            sum((prob*(p*p+q) for prob,p,q,_ in records),F(0)) == v)
        for _,p,q,_ in records:
            chk("conditional_positive_source_budget",0 <= q <= v)

        m = raw_mgf(rows)
        mh = gaussian_mixture_mgf(records)
        p = log_unit(m)
        ph = log_unit(mh)
        err = sub(p,ph)
        for k in range(4):
            chk("evenness_and_matching_two_point",err[k] == 0)
        for k in range(1,N+1,2):
            chk("evenness_and_matching_two_point",p[k] == ph[k] == 0)
        j4 = sum((prob*(6*pp*pp*(v-q)-pp**4-3*(v-q)**2)
                  for prob,pp,q,_ in records),F(0))
        chk("fourth_gap_interface",24*err[4] == j4-delta)
        chk("fourth_gap_interface",-24*ph[4] == j4)

        aa = mul(mh,exp_linear_quadratic(F(0),-v))
        direct_aa = weighted_numerator(records,v)
        for k in range(N+1):
            chk("compensated_weight",aa[k] == direct_aa[k])
        loga = log_unit(aa)
        ed = div(weighted_numerator(records,v,d_pow=1),aa)
        ed2 = div(weighted_numerator(records,v,d_pow=2),aa)
        eu = div(weighted_numerator(records,v,score_pow=1),aa)
        eu2 = div(weighted_numerator(records,v,score_pow=2),aa)
        eu3 = div(weighted_numerator(records,v,score_pow=3),aa)
        eu4 = div(weighted_numerator(records,v,score_pow=4),aa)
        eu_d = div(weighted_numerator(records,v,d_pow=1,score_pow=1),aa)
        eu2_d = div(weighted_numerator(records,v,d_pow=1,score_pow=2),aa)
        fisher = add(sub(ed,eu2),mul(eu,eu))
        log_curvature = scale(diff(diff(loga)),-1)
        for k in range(N-1):
            chk("retained_fisher_identity",fisher[k] == log_curvature[k])
        chk("fourth_gap_interface",fisher[2] == j4/2)
        chk("fourth_gap_interface",fisher[0] == fisher[1] == 0)

        # Independently evaluate PF18 for V=theta P-theta^2D/2.
        var_d = sub(ed2,mul(ed,ed))
        cum_uud = add(sub(sub(eu2_d,mul(eu2,ed)),
                         scale(mul(eu_d,eu),2)),
                      scale(mul(mul(eu,eu),ed),2))
        kap4_u = sub(add(sub(eu4,scale(mul(eu3,eu),4)),
                        scale(mul(eu2,mul(eu,eu)),12)),
                     add(scale(mul(eu2,eu2),3),
                         scale(mul(mul(eu,eu),mul(eu,eu)),6)))
        rhs4 = add(sub(scale(var_d,3),scale(cum_uud,6)),kap4_u)
        lhs4 = diff(diff(diff(diff(loga))))
        for k in range(N-3):
            chk("fourth_log_partition_derivative",lhs4[k] == rhs4[k])

        entropy_def = sub(loga,theta_mul(diff(loga)))
        entropy_derivative = diff(entropy_def)
        theta_fisher = theta_mul(fisher)
        for k in range(N-1):
            chk("entropy_fisher_identity",
                entropy_derivative[k] == theta_fisher[k])

        # Actual finite magnetic law at theta=log(2).
        tilted = laws(n,edges,t,a,tilted=True)
        means = [mean(tilted,lambda s,x,i=i:F(s[i])) for i in range(n)]
        g = [[mean(rows,lambda s,x,i=i,j=j:F(s[i]*s[j]))
              for j in range(n)] for i in range(n)]
        c = [[mean(tilted,lambda s,x,i=i,j=j:F(s[i]*s[j]))-means[i]*means[j]
              for j in range(n)] for i in range(n)]
        hh = [[g[i][j]-c[i][j] for j in range(n)] for i in range(n)]
        for i in range(n):
            for j in range(n):
                chk("actual_tilt_entrywise_deficit",0 <= hh[i][j] <= g[i][j])
        vt = mean(tilted,lambda s,x:x*x)-mean(tilted,lambda s,x:x)**2
        ss = v-vt
        mass = sum((a[i]*a[j]*hh[i][j] for i in range(n) for j in range(n)),F(0))
        chk("actual_tilt_deficit_measure",mass == ss and mass > 0)
        # This is a source-tangent coefficient calibration. The radial
        # numbers and k are rational; no finite graph is claimed critical.
        radius = [F(i*i,3) for i in range(n)]
        kappa = F(2,3)
        tangent = [a[i]*(2*radius[i]-kappa) for i in range(n)]
        cov0 = sum((a[i]*tangent[j]*g[i][j] for i in range(n) for j in range(n)),F(0))
        covt = sum((a[i]*tangent[j]*c[i][j] for i in range(n) for j in range(n)),F(0))
        rmass = sum((a[i]*a[j]*hh[i][j]*(radius[i]+radius[j])
                     for i in range(n) for j in range(n)),F(0))
        chk("physical_source_tangent_identity",cov0-covt == rmass-kappa*ss)
        chk("compensated_physical_identity",cov0-covt+kappa*ss == rmass)
        chk("compensated_physical_identity",rmass >= 0)

        details.append({"graph":name,"tanh_edge":str(t),"source":[str(z) for z in a],
                        "observed":observed,"variance":str(v),
                        "fourth_defect":str(delta),"retained_fourth_defect":str(j4),
                        "true_tilt":"theta=log(2)","true_tilt_fisher_deficit":str(ss)})

chk("pathwise_cubic_warning",nonzero_conditional_third)

kernel_arrays = [
    ([F(3,100),F(4,100)],F(1,20)),
    ([F(1,10),F(1,5),F(1,5)],F(3,10)),
    ([F(1,7)],F(1,7)),
]
for lam, sqrt_square_sum in kernel_arrays:
    square_sum = sum((x*x for x in lam),F(0))
    chk("positive_scalar_kernel",sqrt_square_sum**2 == square_sum)
    delta = 12*square_sum
    for theta in [F(1,4),F(1),F(2),F(5)]:
        bound_q = theta*theta*sqrt_square_sum
        exact = sum((2*theta*theta*x*x*(3+theta*theta*x)/(1+theta*theta*x)**2
                     for x in lam),F(0))
        lower = delta*theta*theta*(3+bound_q)/(6*(1+bound_q)**2)
        upper = delta*theta*theta/2
        chk("positive_scalar_kernel",lower <= exact <= upper)
        # Separate direct differentiation of log(1+lambda theta^2)
        # yields 2 lambda(1-lambda theta^2)/(1+lambda theta^2)^2.
        direct = 2*sum(lam)-sum(
            (2*x*(1-x*theta*theta)/(1+x*theta*theta)**2 for x in lam),F(0))
        chk("positive_scalar_kernel",direct == exact)
        for x in lam:
            q = theta*theta*x
            chk("positive_scalar_kernel",
                (3+q)/(1+q)**2 >= (3+bound_q)/(1+bound_q)**2)

result = {
    "status":"pass",
    "arithmetic":"fractions.Fraction; no floating checks",
    "assertions":sum(counts.values()),
    "groups":dict(counts),
    "formal_series_order":N,
    "finite_source_fixtures":details,
    "scope":[
        "Finite zero-field ferromagnets with homogeneous rational tanh couplings.",
        "Actual magnetic tilted laws at theta=log(2) are evaluated as rational spin weights.",
        "The Gaussianized grid identities are calibrated by independent moment and series constructions.",
        "Scalar positive lambda arrays calibrate only the product kernels, not claimed probability laws.",
        "No original critical-temperature estimate, physical asymptotic, simulation, or old test run."
    ]
}
out = Path(__file__).with_name("physical-source-drift-result.json")
out.write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n")
print(json.dumps({"status":"pass","assertions":result["assertions"],"groups":dict(counts)}))
