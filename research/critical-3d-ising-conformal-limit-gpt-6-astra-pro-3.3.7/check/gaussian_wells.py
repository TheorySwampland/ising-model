"""One exact calibration of GW; analytic proofs, not this checker, cover all orders."""
from fractions import Fraction as F
from math import comb, factorial
from collections import defaultdict
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import platform


COUNTS = defaultdict(int)


def rising(a, n):
    out = F(1)
    for j in range(n):
        out *= a + j
    return out


def normal_even(k):
    return F(factorial(2*k), 2**k * factorial(k))


def mixture_moments(t, q, excess, degree):
    aa = (t + excess) / q
    return [
        sum(F(comb(2*k, 2*j)) * aa**(k-j) * normal_even(j) / q**j
            for j in range(k+1))
        for k in range(degree+1)
    ]


def radial_moments(t, q, degree):
    return [(F(2)/q)**k * rising((t+1)/2, k) for k in range(degree+1)]


def nc_gamma_moments(alpha, theta, c, degree):
    # Moments from independent cumulant recursion, not the Gaussian-square sum.
    result = [F(1)]
    for n in range(1, degree+1):
        result.append(sum(F(comb(n-1, k-1)) * c**k * factorial(k-1)
                          * (alpha+k*theta) * result[n-k]
                          for k in range(1, n+1)))
    return result


def wells(n, m, mu, nu):
    value = F(0)
    for i in range(n+1):
        for j in range(m+1):
            y_degree = i+j
            x_degree = n+m-y_degree
            if x_degree % 2 == 0 and y_degree % 2 == 0:
                value += (comb(n, i)*comb(m, j)*(-1)**j
                          * mu[x_degree//2] * nu[y_degree//2])
    return value


def dsp(r, ell, p, mu, nu):
    # Direct expansion of (U-V)^r (U+V)^ell (UV)^p.
    return sum(F(comb(r, i)*comb(ell, j)*(-1)**i)
               * mu[r+ell-i-j+p] * nu[i+j+p]
               for i in range(r+1) for j in range(ell+1))


def scalar_checks():
    t_values = [F(0), F(1,4), F(1,2), F(1), F(3,2), F(2), F(7,3), F(5)]
    q_values = [F(2,3), F(1), F(7,2)]
    for t in t_values:
        for q in q_values:
            for excess in [F(0), F(1,2), F(2)]:
                mu = mixture_moments(t, q, excess, 18)
                nu = radial_moments(t, q, 18)
                c, alpha, theta, b = F(2)/q, F(1,2), (t+excess)/2, (t+1)/2
                nc = nc_gamma_moments(alpha, theta, c, 18)
                assert mu == nc
                COUNTS["gaussian_square_vs_nc_cumulants"] += len(mu)
                for n in range(10):
                    for m in range(10):
                        value = wells(n, m, mu, nu)
                        assert value >= 0, (t, q, excess, n, m, value)
                        if (n+m) % 2:
                            assert value == 0
                        COUNTS["direct_wells_coefficients"] += 1
                        if n % 2 and m % 2:
                            low, high = sorted((n, m))
                            rr = (high-low)//2
                            cone = sum(F(comb(rr, 2*j)*4**j)
                                       * dsp(low, rr-2*j, j, mu, nu)
                                       for j in range(rr//2+1))
                            assert value == cone
                            COUNTS["odd_wells_cone_identities"] += 1
                for p in range(5):
                    for degree in range(7):
                        mixture = sum(F(comb(p,j)) * rising(alpha+j, p-j)
                                      * theta**j
                                      * nc_gamma_moments(alpha+p+j, theta, c, degree)[degree]
                                      for j in range(p+1)) * c**p
                        assert mixture == mu[p+degree]
                        COUNTS["positive_derivative_mixture_identities"] += 1
                    for r in range(1, 6, 2):
                        for ell in range(3):
                            lhs = dsp(r, ell, p, mu, nu)
                            rhs = F(0)
                            for j in range(p+1):
                                shifted_mu = nc_gamma_moments(alpha+p+j, theta, c, r+ell)
                                shifted_nu = [c**k*rising(b+p,k) for k in range(r+ell+1)]
                                rhs += (F(comb(p,j))*rising(alpha+j,p-j)*theta**j
                                        * dsp(r,ell,0,shifted_mu,shifted_nu))
                            rhs *= c**(2*p)*rising(b,p)
                            assert lhs == rhs and lhs >= 0
                            COUNTS["power_tilted_mixed_moment_identities"] += 1
                if excess == 0:
                    assert mu[1] == nu[1]
                    assert mu[2]-3*mu[1]**2 == -2*t*t/(q*q)
                    assert nu[2]-3*nu[1]**2 == -2*t*(t+1)/(q*q)
                    COUNTS["matched_variance_and_fourth_cumulants"] += 3
            if t > 0:
                aa = max(F(0), t-F(1,4))/q
                value = aa + 1/q - (t+1)/q
                assert value < 0
                COUNTS["necessary_threshold_violations"] += 1


def matrix_checks():
    def ident(size):
        return [[F(i == j) for j in range(size)] for i in range(size)]

    def scale(a, s):
        return [[v*s for v in row] for row in a]

    def add(a, b):
        return [[x+y for x,y in zip(r,s)] for r,s in zip(a,b)]

    def mul(a, b):
        size = len(a)
        return [[sum(a[i][k]*b[k][j] for k in range(size))
                 for j in range(size)] for i in range(size)]

    def inverse(a):
        size = len(a)
        eye = ident(size)
        aug = [list(row)+eye[i] for i,row in enumerate(a)]
        for j in range(size):
            pivot = next(i for i in range(j,size) if aug[i][j])
            aug[j],aug[pivot] = aug[pivot],aug[j]
            d = aug[j][j]
            aug[j] = [x/d for x in aug[j]]
            for i in range(size):
                if i != j:
                    d = aug[i][j]
                    aug[i] = [x-d*y for x,y in zip(aug[i],aug[j])]
        return [row[size:] for row in aug]

    def symmetric(a):
        return all(a[i][j] == a[j][i] for i in range(len(a)) for j in range(len(a)))

    # Independent rational finite graphs: edge, path, square, and triangle.
    graphs = [
        (2, [(0,1)]),
        (3, [(0,1),(1,2)]),
        (4, [(0,1),(1,2),(2,3),(3,0)]),
        (3, [(0,1),(1,2),(2,0)]),
    ]
    for size, edges in graphs:
        for t in [F(1,2),F(2),F(7,3)]:
            beta = F(2,5)
            J = [[F(0) for _ in range(size)] for _ in range(size)]
            for x,y in edges:
                J[x][y] = J[y][x] = beta
            B = 6*beta  # Retained cubic padding even on a smaller finite graph.
            q = t+B
            I = ident(size)
            Sigma = inverse(add(scale(I,q),scale(J,-1)))
            K = scale(mul(J,Sigma),t)
            assert K == scale(add(J,mul(mul(J,Sigma),J)),t/q)
            assert add(scale(Sigma,q),scale(I,-1)) == mul(J,Sigma)
            assert K == scale(add(scale(Sigma,q),scale(I,-1)),t)
            assert symmetric(Sigma) and symmetric(K)
            COUNTS["exact_schur_and_resolvent_identities"] += 4
            Delta = add(K,scale(J,-t/q))
            assert all(v >= 0 for row in Delta for v in row)
            assert all(sum(Delta[x][y] for y in range(size)) <= B*B/q
                       for x in range(size))
            assert all(sum(Sigma[x][y] for y in range(size)) <= 1/t
                       for x in range(size))
            COUNTS["finite_graph_row_cost_checks"] += 3
    # Exact scalar equalities behind the perturbation budget and squeezing.
    for t in [F(1,2),F(2),F(9)]:
        for beta in [F(0),F(1,8),F(1,5)]:
            q, B = t+6*beta, 6*beta
            assert t*(B/q)**2/(1-B/q) == 36*beta**2/q
            assert (t+1)/q-1 == (1-6*beta)/q
            COUNTS["budget_scalar_identities"] += 2


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--resume-matrix-from", type=Path)
    args = parser.parse_args()
    history = []
    if args.resume_matrix_from:
        first = json.loads(args.resume_matrix_from.read_text())
        current_prefix = Path(__file__).read_text().split("def matrix_checks():")[0]
        assert hashlib.sha256(current_prefix.encode()).hexdigest() == first["unchanged_scalar_prefix_sha256"]
        assert hashlib.sha256(first["initial_checker_source"].encode()).hexdigest() == first["initial_checker_sha256"]
        COUNTS.update(first["completed_scalar_counts"])
        history.append({
            "stage": "scalar checks completed during first invocation",
            "first_run_record": args.resume_matrix_from.name,
            "first_run_record_sha256": hashlib.sha256(args.resume_matrix_from.read_bytes()).hexdigest(),
            "scalar_prefix_unchanged": True,
            "repeated_scalar_checks": False,
            "counts_provenance": first["counts_provenance"],
        })
    else:
        scalar_checks()
        history.append({"stage": "scalar checks in current complete invocation"})
    matrix_checks()
    history.append({"stage": "matrix checks completed with standard-library exact Fraction arithmetic"})
    self_path = Path(__file__).resolve()
    result = {
        "unit": "Ising 3.3.7",
        "batch": "008",
        "manuscript": "work/gaussian-wells.md",
        "status": "PASS",
        "executed_at_utc": datetime.now(timezone.utc).isoformat(),
        "python": platform.python_version(),
        "checker_sha256": hashlib.sha256(self_path.read_bytes()).hexdigest(),
        "counts": dict(sorted(COUNTS.items())),
        "total_asserted_cases": sum(COUNTS.values()),
        "scope": "Exact rational algebra only; no thermodynamic inference, numerical beta_c, susceptibility fit, or proof by finite sampling.",
        "execution_history": history,
        "execution_policy": "The saved history identifies a complete run or a resumed matrix stage; independent review does not rerun completed mathematical checks.",
    }
    target = self_path.with_suffix(".json")
    target.write_text(json.dumps(result, ensure_ascii=False, indent=2)+"\n")
    print(json.dumps(result, ensure_ascii=False, indent=2))
