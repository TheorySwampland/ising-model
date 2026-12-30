# Independent review of the original-source matrix deletion clock

Date: 2026-10-07, batch 8. Reviewer: root, distinct from the author.
Object: [deletion-clock-bridge.md](deletion-clock-bridge.md), complete
§§1--8. **Result: the mathematical conclusions pass.** Two TeX-only
errors in the norm of \(\psi\) and the second diagonal operator in (3.8)
were reported to the author and corrected before this approval.

The review independently recomputes the matrix argument, heat comparison,
and all constants in the lifetime estimate. The fixed-version peer
[deletion-variance-clock.md](https://github.com/TheorySwampland/ising-model/blob/ebb004c0d9f62e2e27cd89c79249941493201241/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/deletion-variance-clock.md)
and
[visited-deletion-loss.md](https://github.com/TheorySwampland/ising-model/blob/ebb004c0d9f62e2e27cd89c79249941493201241/research/critical-3d-ising-conformal-limit-2/msg/visited-deletion-loss.md)
were also read in full by the reviewer. Their blobs agree with the
source table in the main note. The author's fuller six-file read is
credited to that branch; this review does not claim to have repeated
every historical source audit behind those papers.

## 1. Scalar inputs retain their actual experiment

Each deletion uses the complete component of a sourced current plus a
vacuum current, with the ordered original source pair and with repeated
marks preserved. Surviving source coefficients are never retuned.
Source extinction occurs in at most \(n_w\) steps, irrespective of the
finite outer graph. This makes the optional stopping below bounded.

The peer's positive component exchange proves the annealed contraction
of \(D_j\). It does not give deterministic fourth-defect domain
monotonicity. Its replica coefficient identity is
\[
 \mathbb E[D_{j+1}\mid\mathcal F_j]
 =D_j+6\mathbb E[(V_j-V_{j+1})^2\mid\mathcal F_j]
      -T_j/(2V_j).
\]
Combining it with contraction gives the second-moment bound used in
the main proof. In the Lee--Yang product,
\(D=12\sum r_k^2\), \(T=240\sum r_k^3\), so
\[
 T\le (10/\sqrt3)D^{3/2}.
\]
Together with \(\mathbb E(V_j-V_{j+1}\mid\mathcal F_j)=D_j/(2V_j)\),
this gives the coefficient \(5/(3\sqrt3)\) in (2.2).

The predictable \(\sqrt{D_j}\) is used to replace a drift by its actual
jump only *inside expectation*. The future maximum of \(D_j\) is
introduced afterward. With \(H=\max D_j\), the nonnegative-supermartingale
bound gives \(\mathbb E\sqrt H\le2\sqrt{D_0}\). Since the normalized
nonnegative jumps sum to one, the claimed lifetime bound is precisely
\[
 \mathbb E\sum J_j^2
 \le \frac{10\sqrt2}{3\sqrt3}\sqrt\delta
 =2c_0\sqrt\delta .
\]
The very last jump is included. No lower bound on the remaining
variance and no small-deletion-count approximation enters.

## 2. Positivity is assigned to the right matrices

The original diagonal matrix \(\mathsf D=\operatorname{diag}\sqrt{w/F_0}\)
and the unit vector \(\psi=\sqrt{wF_0/V_0}\) stay fixed. Direct
multiplication gives
\[
 \mathsf D\psi=w/\sqrt V,\qquad B_0\psi=\psi.
\]
Entrywise comparison with \(B_0\), followed by the weighted
arithmetic--geometric mean inequality displayed in the main note,
proves \(0\preceq B_j\preceq I\). Here the first order relation is the
ordinary covariance positivity of the remainder; it is not inferred
from entrywise positivity.

In contrast \(R_j=B_j-B_{j+1}\) is used only as an entrywise nonnegative
symmetric matrix. The statement does not call it positive
semidefinite. Its conditional expectation is
\(\mathsf D L_j\mathsf D\succeq0\), using the actual finite DSS Hessian
argument already independently reconstructed in batch 7. Zero
extension includes the deleted diagonal, which is needed for the
trace formula.

The source compressions give exactly \(v_j,J_j,a_j\). For the trace,
\[
 \operatorname{Tr}S_j
 =\frac{\sum_x w_xF_{j,x}^2/F_{0,x}}{V_j}.
\]
The upper bound is one by \(F_j\le F_0\); weighted Cauchy--Schwarz with
denominator \(\sum wF_0=V_0\) gives the lower bound \(v_j\).
The matrix process \(B_k+\sum_{j<k}S_j\) is a martingale and a positive
matrix at each time. At extinction \(B_\tau=0\) on the original source
indices, so its terminal mean is \(B_0\). This proves the two lifetime
trace inequalities in (3.5). Formula (3.8) correctly displays the
additional diagonal factors required to compare a native remainder
matrix with the original normalization.

## 3. The credited visit identity and its matrix form

The two-component subprobability has mass \(1-\delta\), with the
acceptance weight \(V_1/V_0\). Its exchange symmetry and the exact
one-visit probability \(F_x^2/V\) give
\[
 \mathbb E[\mathbf1_{\{x\in K\}}V_1]=\mathbb E F_{1,x}^2.
\]
At extinction the product is zero. Normalizing this identity gives
\(\mathbb E[J\mid x\in K]=1-\mathbb E r_x^2\), with
\(r_x=F_{1,x}/F_{0,x}\). Contracting the annealed matrix gives
\(\mathbb E r_x=1-m_x\). Multiplication by
\(\psi_x^2=w_xF_x/V\) is exactly the conversion between endpoint and
visit weights:
\[
 \sum_x\psi_x^2\mathbb E[J\mid x\in K]
 =\mathbb E\!\left[J\sum_{x\in K}w_x/F_x\right].
\]
Thus (4.3) follows from
\(\mathbb E(1-r_x)^2=2m_x-(1-\mathbb E r_x^2)\), with no
change of measure. The upper bound
\(\mathbb E\|R\psi\|^2\le\delta\) is immediate from
\((1-r)^2\le1-r\); the lower bound \(\delta^2\) is Jensen followed
by Cauchy--Schwarz against the unit vector \(\psi\).
This verifies every bound in (4.4) and its nonnegative scalar
covariance. The main note accurately credits the underlying visit
theorem rather than presenting this rewriting as a new exchange law.

## 4. Smoothing indefinite jumps without a dimension loss

For a deterministic \(P\succeq0\) satisfying the entrywise bound
\(0\le P_{xy}\le K\psi_x\psi_y\), the trace of
\(P^{1/2}R_jP^{1/2}\) is nonnegative by its entrywise expansion.
For its squared Hilbert--Schmidt norm,
\[
 \|P^{1/2}R_jP^{1/2}\|_{\rm HS}^2
 =\sum_{a,b,c,d}P_{ab}(R_j)_{bc}P_{cd}(R_j)_{da}
 \le K^2(\psi^TR_j\psi)^2.
\]
All summands before the comparison are nonnegative; this is why
entrywise domination works despite a possibly indefinite \(R_j\).
There is no illicit use of a square-root or Loewner bound for \(R_j\).

Conditional centering of a Hilbert-space increment decreases its
expected squared norm. Orthogonality of martingale increments and
the scalar lifetime estimate therefore give the first bound and the
terminal martingale bound. Doob's \(L^2\) inequality supplies exactly
the additional factor four for the expected maximum in (5.4).
The constants do not depend on the number of matrix indices or
on the number of deletions. A jump of size \(\epsilon\) contributes
\(\epsilon^2\) to the square sum, giving
\[
 \delta\ge\frac{27}{200}\frac{\epsilon^4p^2}{K^4}.
\]
This constant follows from
 \((2c_0)^2=200/27\). The finite-count triangle estimate uses only
the sum of the original normalized jumps, so its different
\(m\delta\) horizon is correctly retained.

## 5. The physical heat comparison and its plateau

The cutoff \(\chi\) has a strict margin inside a positive plateau of
\(g\). A fixed fraction of a cube of scale \(N\) is then available
around every active cutoff point. The lower bound for \(F_{N,x}\)
uses the susceptibility of that smaller cube.

The explicit cube comparison in the main note is valid. The
overlap formula gives
\(\Gamma_{2n}^2\ge n^3\chi_n^{\rm sus}\). Partitioning the \(2n\)
cube into eight translates of the \(n\) cube and using the
\(L^2\) triangle inequality gives
\(\Gamma_{2n}^2\le64\Gamma_n^2\). Thus
\(2^{-6}n^3\chi_n^{\rm sus}\le\Gamma_n^2\le n^3\chi_n^{\rm sus}\).
A finite cube cover proves the fixed-factor comparison with constants
depending only on the fixed physical radius. No critical exponent is
used.

Consequently \(\psi_{N,x}^2\ge cN^{-3}\) on the cutoff support.
The whole-lattice Fourier bound for the rate-\(N^2\) walk is
\(CN^{-3}t^{-3/2}\); killing decreases this positive kernel.
This proves the exact hypothesis of the matrix smoothing theorem
with \(K=Ct^{-3/2}\). For \(N^2t<1\) the upper bound is large and
still valid. The cutoff is what permits division by a uniform lower
bound on \(\psi\). No such lower bound is claimed at arbitrary small
source coefficients outside the plateau.

The alternative weighted test in (6.5) also satisfies the hypothesis
directly, because its factors are the original \(\psi\). Its matrix
and its observables are different from the unweighted heat test;
the main note does not identify them.

## 6. Why the localized fourth-defect estimate is linear

At time zero \(A_N=S_0\) is positive semidefinite, entrywise
nonnegative, and satisfies \(\psi_N^TA_N\psi_N=\delta_N\).
Entrywise comparison, rather than Hilbert--Schmidt Cauchy--Schwarz,
therefore gives
\[
 0\le\operatorname{Tr}(P_{N,t}A_N)
 \le Ct^{-3/2}\delta_N.
\]
The exact cumulant decomposition is
\(A_N=u_Nu_N^T/V_N-\mathsf D C_N\mathsf D/(2V_N)\).
Its contraction against the cutoff heat kernel gives exactly
\(b_{N,\chi}-\mathcal F_{N,\chi}/2\), with the original
\(F_xF_y\) denominator. This verifies the factor two and the sign.

The nearest-neighbor product rule for \(\chi_Nu_N\) preserves the
uniform geometric energy estimate of deletion-transfer. Also
\[
 \mu_{N,\chi}=
 \operatorname{Cov}(M_N(\chi^2g^2),M_N(g^2))/V_N
 \ge\operatorname{Var}(M_N(\chi^2g^2))/V_N\ge c>0,
\]
by positive covariance and the established comparison for two fixed
nonzero positive probes. Thus the bracket in (7.4) is a legitimate
lower bound for the nonnegative trace. The final lower certificate
has the bracket to the first power. It is stronger than using only
the old purity inequality for this localized test, but its bracket
has not been proved strictly positive.

If \(\delta_{N_j}\to0\), the error in saturation is
\(O(t^{-3/2}\delta_{N_j})\) at each fixed heat time. Uniformly
positive \(\mu_{N,\chi}\) and the geometric \(O(t)\) error give both
ordered limiting ratios equal to two. For fixed \(N\), the zero
diagonal of \(\eta_N\) instead gives zero as \(t\downarrow0\).
These different orders of limits remain explicit.

## 7. Passage to the actual state and final approval boundary

For a fixed source scale, finite free outer boxes converge through
the original spin moments. The same finite source count bounds the
deletion lifetime in every box. Thus the asserted history statements
are valid as finite-box limsup bounds, with uniform limiting
normalizers; no existence or uniqueness of a complete infinite
deletion-history law is assumed. The static infinite-state heat
certificate follows directly from moment inequalities.

The source count, normalization, positive-probe lower bounds and
all-scale versus subsequence consequences are consistent throughout.
The visit result's remaining loss-weighted exceptional tail and the
distinct quartic-component term have not been discarded. The star
example is accurately confined to its non-cubic setting.

Approved are the positive matrix compensator, its full-lifetime
spatially smoothed estimates, the credited matrix visit identity,
and the new localized linear heat certificate. A positive critical
bracket or macroscopic jump probability remains a missing
model-specific estimate. Fixed pure-power normalization, a unique
spin-field law limit, and full Möbius covariance remain separate
unproved obligations.
