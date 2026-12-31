# Independent adoption review: strict susceptibility growth

Date: 2026-10-06. Reviewer: source_audit, unit 3.3.2. The two source notes belong to the original equal-status unit and were read without modification. This is a separate adoption record, not part of the audit of newly added 3.3.3 material.

## 1. Pinned sources and audit depth

Repository: TheorySwampland/ising-model.
Pinned commit: **21bffd256553e5c1d07b0ba5a71c80418b238a84**.

| Source path | Git blob SHA |
| --- | --- |
| research/critical-3d-ising-conformal-limit/work/susceptibility-bound.md | 4e52753101323f8d104c95965d2e9829aebdff97 |
| research/critical-3d-ising-conformal-limit/work/susceptibility-growth-refinement.md | 291f4e8547cb2201c2b0be9a8de993ea032d4d8b |

Both complete notes were fetched at this commit, read in full, and independently recalculated. Their written date is 2026-09-29. The bounds are therefore existing peer results, not a new discovery by unit 3.3.2. The notes themselves make no priority claim relative to the literature.

The primary denominator, state, and all-scale critical quantifier were reopened in [Duminil-Copin–Panis, arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), Definition 1.1, Theorem 1.3 and (1.13), with its proof through (1.19). The sliding infrared theorem is [Aizenman–Duminil-Copin, arXiv:1912.07973v4, Theorem 5.6, (5.24)](https://arxiv.org/html/1912.07973v4#S5.Thmtheorem6). Its applicability and Fourier normalization were already independently audited in this unit; the known intermediate-display typo is not used.

The conclusions approved for adoption are
\[
cN^{4/3}\le\chi_N\le CN^2,
\qquad \chi_N/N^{4/3}\longrightarrow\infty
\tag{1.1}
\]
for the actual critical infinite-volume free-state covariance, along every integer N tending to infinity. Defining \(\chi_N=\chi_{\lfloor N\rfloor}\) extends the asymptotic to all real N. There is no unspecified selected sequence.

## 2. Model and precise primary input

Throughout,
\[
G(x)=\langle\sigma_0\sigma_x\rangle_{\beta_c}^{\mathrm f},
\quad q(k)=G(ke_1),
\quad \chi_N=\sum_{\|x\|_\infty\le N}G(x).
\]
These are sums of the infinite-state covariance; they are not susceptibilities of finite boxes with a changing Gibbs measure.

The primary assumptions are nearest-neighbor ferromagnetic Ising in dimension three, zero field and the critical free state. MMS yields
\[
q(\|x\|_1)\le G(x)\le q(\|x\|_\infty),
\quad q(k+1)\le q(k),
\]
and the infrared estimate gives \(q(k)\le C/(k+1)\).

For every sufficiently large integer n, Duminil-Copin–Panis gives
\[
q(n)\ge \frac{c}{\chi_{4n}+nJ_{4n}},
\quad J_N=\sum_{k=0}^N(k+2)q(k).
\tag{2.1}
\]
The theorem is stated for \(N_1\le n\le L(\beta)\); the sharp length is infinite at \(\beta_c\), so every sufficiently large n is covered. The fixed factor \(\beta_c^{-1}\) is absorbed into c. No near-critical uniform little-o conclusion is imported from the critical argument.

## 3. Shell comparison and the \(4/3\) lower bound

Put \(F_N=\sum_{k=0}^N(k+1)^2q(k)\). On the \(\ell^1\) shell of radius k, MMS gives \(G(x)\ge q(k)\), and that shell lies in the \(\ell^\infty\) box of radius N whenever k≤N. The shell has order \((k+1)^2\) sites. Conversely, the \(\ell^\infty\) shell has the same order and \(G(x)\le q(k)\). Hence
\[
cF_N\le\chi_N\le CF_N.
\tag{3.1}
\]
In particular,
\[
q(k)\le C\chi_N/(k+1)^3\quad (k\le N)
\tag{3.2}
\]
and \(\chi_N\le CN^2\).

A possible direction error is avoided here. To lower bound \(\chi_N\) by a constant times \(N^3q(n)\) when \(n=\lfloor N/4\rfloor\), one restricts to a cube of radius at most n/3, so \(\|x\|_1\le n\). One does not assert \(G(x)\ge q(n)\) throughout the whole N-box.

For \(1\le r\le N\), the infrared bound on the initial segment and (3.1) on the remainder give
\[
J_N\le C(r+\chi_N/r).
\]
Taking \(r\) of order \(\sqrt{\chi_N}\), with the direct infrared estimate if this cutoff exceeds N, proves
\[
J_N\le C\sqrt{\chi_N}.
\tag{3.3}
\]
The equivalent pointwise split \(kq(k)\le C\min(1,\chi_N/k^2)\) is also valid.

Let \(X=\chi_{4n}\). Equations (2.1), (3.2), and (3.3) imply
\[
cn^3\le X^2+nX^{3/2}.
\]
Since \(X\le Cn^2\), the first term is at most a fixed constant times the second. Thus \(X\ge cn^{4/3}\). Choosing \(n=\lfloor N/4\rfloor\) and adjusting finitely many small N establishes the first part of (1.1).

The source note also proves fixed-factor doubling using q monotonicity and (3.1). This is a bounded comparison with constants depending on the factor; it does not claim convergence of any doubling ratio.

## 4. Strict refinement and correct order of limits

The additional sliding infrared input is
\[
\chi_L/L^2\le C_{\rm IR}\chi_K/K^2
\quad\text{for every }L\ge K\ge1.
\tag{4.1}
\]
Write \(a_K=\chi_K/K^2\). From (3.2) at scale k and (4.1),
\[
q(k)\le Ca_K/(k+1)\quad(k\ge K).
\]
Splitting J_N at K and a further cutoff r yields
\[
J_N\le J_K+C a_Kr+C\chi_N/r.
\]
The optimum \(r_*=(\chi_N/a_K)^{1/2}\) is at least K because \(\chi_N\ge\chi_K\). Rounding r changes constants only. If \(r_*>N\), the direct bound beyond K is \(Ca_KN\le C\sqrt{a_K\chi_N}\). Consequently,
\[
J_N\le J_K+C\sqrt{a_K\chi_N},\qquad 1\le K\le N.
\tag{4.2}
\]

If \(\chi_N/N^{4/3}\) failed to diverge, there would be some finite M and an unbounded sequence \(N_j\) with \(\chi_{N_j}\le M N_j^{4/3}\). Then \(a_{N_j}\to0\). Equation (4.1) implies \(a_N\to0\) along the full sequence: choose one sufficiently small \(a_{N_j}\), then bound every later scale by the same constant multiple.

For each fixed K, divide (4.2) by \(\sqrt{\chi_N}\) and let \(N\to\infty\). The fixed term vanishes because \(\chi_N\to\infty\); the remaining upper limit is at most \(C\sqrt{a_K}\). Only afterward let K tend to infinity. Therefore
\[
J_N=o(\sqrt{\chi_N}).
\tag{4.3}
\]
This order of limits is valid and requires no uniform convergence rate.

Set \(n_j=\lfloor N_j/4\rfloor\), \(X_j=\chi_{4n_j}\). The same denominator estimate now gives
\[
c\le X_j^2/n_j^3+X_jJ_{4n_j}/n_j^2.
\tag{4.4}
\]
The first term is \(O(M^2n_j^{-1/3})\). The second equals
\[
(X_j/n_j^{4/3})^{3/2}
 \big(J_{4n_j}/\sqrt{X_j}\big)
\]
and tends to zero by (4.3). This contradicts (4.4), proving the strict part of (1.1).

No tangent covariance, spectral density, rotational invariance, bubble lower bound, or assumed exponent enters this proof.

## 5. Consequences actually available

For a fixed nonzero compact smooth positive reference probe with a positive plateau, the existing convolution comparison is
\[
V_\psi(N)\asymp N^3\chi_{\lfloor N\rfloor}.
\]
It follows that
\[
V_\psi(N)/N^{13/3}\longrightarrow\infty,
\qquad b_N=V_\psi(N)^{-1/2}=o(N^{-13/6}).
\tag{5.1}
\]
The fourth-moment pairing inequality and Paley–Zygmund justify the source note's claim that the field with coefficient exactly \(N^{-13/6}\) is not tight even on this reference test. That is a variance-growth consequence, not a non-Gaussian limit theorem.

The strict growth has no explicit rate, gives no fixed \(N^{3/2}\) lower bound, and does not establish a pure exponent or a limiting amplitude. Its use in a new current-capacity argument must retain the source averaging and denominator of that argument; the susceptibility statement alone is not a positive Binder anchor.

The source notes were read through their near-critical extension and scalar comparison-family discussion. The present adoption needs only the critical conclusions proved above. The claimed critical little-o is not extended uniformly over temperatures below criticality.

## 6. Adjacent weighted calculation: scope of this review

The research lead independently proposed the weighted radial quantity
\[
A_r(N)=\sum_{k=0}^N(k+1)^r q(k),\qquad r\ge2.
\]
The infrared cutoff inequalities
\[
\chi_N\le C_r A_r(N)^{2/r},
\qquad J_N\le C_r A_r(N)^{1/r}
\]
and (2.1) suggest the general exponent \(r^2/(r+1)\); \(r=3\) gives \(9/4\). These two older source notes write out only the susceptibility case r=2. This is not a claim that the general calculation is absent from the literature or every repository file.

The weighted extension and its composition with native-current capacity are separate new arguments. They require their own complete written proof and review. In particular, the first cutoff inequality is not valid in the stated form for arbitrary \(1<r<2\); r≥2 is the safe stated range. The strict-growth mechanism can be applied with fixed K, but its quantitative cutoff cases and final finite-current limit must be recorded in those separate proofs.

