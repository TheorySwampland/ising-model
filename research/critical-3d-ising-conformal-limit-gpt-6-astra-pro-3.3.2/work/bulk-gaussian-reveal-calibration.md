# Full Gaussian bulk observation calibrates the original fourth defect

Research batch 22, 2026-10-07. Unit Ising 3.3.2. Source checkpoint: 18cfbfb38e5737cf6ed73278376a59634ab1a7a2, together with this unit's batch-21 all-scale observation proof. This manuscript belongs to the next natural research batch; it is separate from the frozen batch-21 plane result.

An observation profile equal to the original full Gaussian magnetic weight makes one observed spin statistic exactly proportional to the original normalized magnetization. The resulting weak-strength cubic score measures the square of its original fourth defect, rather than an independently unknown mixed body/plane amplitude. Using the complete Gaussian linear resolvent also removes the absolute linear truncation loss.

The estimates are for actual critical Ising spins and actual independent microscopic observations. A deterministic strength tending to zero on every real scale calibrates the original defect squared with an absolute error \(O(N^{-1/6})\), integrable in logarithmic scale. No relative error after division by a possibly vanishing defect is asserted. This is a quantitative calibration, not a positive scale-uniform lower bound for that defect.

## 1. Sources and the extent of the antecedent check

The finite Gaussian resolvent, normal-ordered cubic algebra and finite random-mask inverse identity remain credited to peer 3.3.4:

| Source at the checkpoint | Exact Git blob | Input |
|---|---|---|
| work/weak-noise-transfer.md | 68cc84dfc6564ef627f0888c349b2477e87d688b | Complete Gaussian linear projection, cubic moments and mixed-defect interpretation |
| work/sparse-observation-equivalence.md | ce911f807040958e116d17113ce1d529c4325006 | Matched precision \(t/(1+t)\), random inverse and relative complete-linear error |
| work/boundary-observation-clock.md | a7e2a9d6d1c1010cb10e11937fb615a9cfe2a9c2 | Distinguishes primitive diagonal observations from coarse estimators; no full-bulk calibration theorem there |
| 3.3.3/work/gaussian-heat-scale-bridge.md | e6ef035f99f0058436c54cf3563d6a8c9a8a991e | Gaussian potential bounds and original-source heat/defect comparison |

These manuscripts were read in full for the preceding [heat intake](../input/batch21-heat-intake.md). The source conventions and their historical dependencies remain as recorded there. The present argument reuses AL16–AL21's parity-sensitive conditional mask calculation from [all-scale-linear-observation.md](all-scale-linear-observation.md), frozen mathematical version SHA256 c96716a225b432a6bc9f723eda5935b8eb155468a57f88dbfbe34fc53c170817. The actual all-real-scale susceptibility input is the already adopted original-unit bound and strict refinement, blobs 4e52753101323f8d104c95965d2e9829aebdff97 and 291f4e8547cb2201c2b0be9a8de993ea032d4d8b.

The bounded antecedent check also read the original unit's pinned work-directory listing (142 entries) and fetched four likely related manuscripts, verifying their exact bytes. It inspected their stated scope and relevant sections, not their entire historical chains:

| Original-unit work file | Git blob | Relevant earlier content |
|---|---|---|
| boundary-regression-bound.md | 8869d7cf49d1b57d023c80f8ea7dc925467c58b4 | Mixed-field boundary Taylor expansion and microscopic cubic obstruction |
| boundary-reveal-bound.md | 0233d3561fb783329dc87d481ef853de9f62511f | Arbitrary independent-mask DSS dose upper bound and plane-patch scope |
| ordered-reveal-decomposition.md | b58247a7dfd1a0fcaf956482110de73043cd29cf | Actual ordered deletion remainder and successive-domain mixed fourth defects |
| non-gaussian-route.md | 9f32accb643b70eb505707376d4a3d93d539aee1 | Original weighted fourth-connection criterion and missing amplitude |

No identical full-Gaussian-profile matched-record calibration was found in this bounded check. This is not a repository-wide or literature-wide priority claim. In particular, the general finite algebra is not new here. No historical high-order spectator estimate from the last file is imported; all moment estimates below use the valid positive-coefficient spin pairing bound and absolute-coefficient even-moment envelopes.

## 2. Original source and deterministic full-bulk normalization

Use the prescribed infinite critical free state, with covariance \(G(x)=E_\infty\sigma_0\sigma_x\). For real \(N\ge1\), define
\[
w_x=e^{-|x|^2/(2N^2)},\quad
W_N=\sum_xw_x,\quad W_{2,N}=\sum_xw_x^2,\quad
F_N(x)=\sum_yw_yG(x-y),
\]
\[
\lambda_N=F_N(0),\quad
V_N=\sum_xw_xF_N(x),\quad
X_N=V_N^{-1/2}\sum_xw_x\sigma_x,\quad
B_N=-\kappa_4(X_N).
\tag{BG1}
\]
The source and its variance are the original untruncated Gaussian ones.

The actual infrared bound, retained Gaussian envelope and susceptibility lower bound give
\[
w_x\lambda_N\le F_N(x)\le\lambda_N,\qquad
c\chi_{\lfloor N\rfloor}\le\lambda_N\le C\chi_{\lfloor N\rfloor}\le CN^2,
\]
\[
\lambda_N/N^{4/3}\longrightarrow\infty,\qquad
cN^{4/3}\le\lambda_N,\qquad W_N,W_{2,N}\asymp N^3.
\tag{BG2}
\]
For the lower potential bound, write
\[
F_N(x)=w_x\sum_z w_zG(z)\cosh(x\cdot z/N^2)\ge w_x\lambda_N.
\]
For the upper bound, the lattice Gaussian has nonnegative Fourier transform and \(G\) is positive definite. Their convolution is positive definite, hence bounded in absolute value by its value at zero. The actual Gaussian row comparison with cube susceptibility is the retained one from the preceding Gaussian source audit; the lower bound is also immediate by restricting to the radius-\(\lfloor N\rfloor\) cube. Real scales use the same lattice cube convention. No two-point power asymptotic is assumed.

Put
\[
\mathcal H_N=\ell^2(\mathbb Z^3,N^{-3}w),\quad
b_N=(N^3\lambda_N)^{-1/2},\quad
T(g)=b_N\sum_xw_xg_x\sigma_x,
\]
\[
n_N=W_N/N^3,\quad
\nu_N=V_N/(N^3\lambda_N),\quad
r_N=\nu_N/n_N=V_N/(\lambda_NW_N).
\tag{BG3}
\]
Then
\[
W_{2,N}/W_N\le r_N\le1,\qquad
0<c\le n_N,\nu_N,r_N\le C,\qquad
T(1)=\sqrt{\nu_N}X_N.
\tag{BG4}
\]
In particular \(r_N\) is never divided by an uncontrolled small quantity. The Gaussian Riemann sums give \(W_{2,N}/W_N\to2^{-3/2}\), although only uniform comparability is needed.

For a finite free box \(\Lambda\) containing the radius-\(\lfloor N\rfloor\) cube, use
\[
X_\Lambda=V_N^{-1/2}\sum_{x\in\Lambda}w_x\sigma_x,\quad
T_\Lambda(g)=b_N\sum_{x\in\Lambda}w_xg_x\sigma_x .
\]
The same infinite-state \(V_N,\lambda_N,\nu_N\) remain fixed. Thus
\(EX_\Lambda^2\le1\), \(T_\Lambda(1)=\sqrt{\nu_N}X_\Lambda\), and
\(n_\Lambda=N^{-3}\sum_{\Lambda}w_x\) is uniformly bounded above and below. The finite source truncation is an exhaustion device, not a new normalization.

Define on \(\mathcal H_{N,\Lambda}\)
\[
(C_\Lambda g)_x=\lambda_N^{-1}
 \sum_{y\in\Lambda}w_yG_\Lambda(x,y)g_y,\qquad
v_{\Lambda,x}=\frac{1}{\lambda_N\sqrt{\nu_N}}
 \sum_{y\in\Lambda}w_yG_\Lambda(x,y).
\tag{BG5}
\]
The operator is positive self-adjoint. Its nonnegative row sums are at most one by GKS and BG2. Weighted Schur therefore gives
\[
0\preceq C_\Lambda\preceq I,\quad
\|C_\Lambda\|_{\ell^\infty\to\ell^\infty}\le1,\quad
\|v_\Lambda\|_{\mathcal H}\le1,\quad
0\le v_{\Lambda,x}\le\nu_N^{-1/2}.
\tag{BG6}
\]
The last Hilbert bound follows either by covariance Cauchy–Schwarz or by
\(\sum_\Lambda w_xF_\Lambda(x)^2\le\lambda_N
\sum_\Lambda w_xF_\Lambda(x)\le\lambda_NV_N\).
The full-state versions \(C,v\) obey the same inequalities.

For every uniformly bounded deterministic \(g\), all fixed absolute moments of \(T_\Lambda(g)\) are bounded uniformly in \(N,\Lambda\). Expand an even moment, replace its coefficients by their absolute values and use nonnegative spin correlations. The resulting positive-source moment is bounded by its pairing moment, and its variance is at most
\(\|g\|_\infty^2n_\Lambda\).
Hölder handles mixed moments and \(X_\Lambda\). This is a moment comparison, not a pointwise comparison of spin sums.

## 3. Matched records and complete linear benchmarks

Let \(0<\alpha\le1/3\), and prescribe
\[
t_x=\alpha w_x/\lambda_N,\qquad
\pi_x=t_x/(1+t_x).
\tag{BG7}
\]
In a finite box, independently observe either
\(U_x=\sigma_x+t_x^{-1/2}\xi_x\) with independent standard normal \(\xi_x\),
or the complete independent mask/spin record
\((\mathscr B,\sigma_{\mathscr B})\), with
\(1_{\{x\in\mathscr B\}}\sim\mathrm{Bernoulli}(\pi_x)\).
Set
\[
Z^G(g)=b_N\sum_\Lambda w_xg_xU_x,\qquad
Z^R(g)=b_N\sum_\Lambda w_xg_x
       \frac{1_{\{x\in\mathscr B\}}}{\pi_x}\sigma_x.
\tag{BG8}
\]
Here R means reveal. Conditional on all spins, both records have mean
\(T_\Lambda(g)\) and covariance
\(\alpha^{-1}\langle g,k\rangle_{\mathcal H}\).

The full Gaussian linear projection is
\[
g_\alpha=(I+\alpha C_\Lambda)^{-1}v_\Lambda,\quad
L^G=\alpha Z^G(g_\alpha),\quad
Q^G=\alpha\langle v_\Lambda,g_\alpha\rangle\le\alpha .
\tag{BG9}
\]
For each mask, use its entire covariance matrix \(G_{\Lambda,\mathscr B}\) and cross vector \(F^X_{\Lambda,\mathscr B}\). The complete reveal-linear energy is
\[
Q^R=E_{\mathscr B}
 [(F^X_{\Lambda,\mathscr B})^{\mathsf T}
 G_{\Lambda,\mathscr B}^{-1}F^X_{\Lambda,\mathscr B}].
\]
Coefficients may depend on the whole mask. The finite-energy lower bound
\(G_{\Lambda,\mathscr B}\succeq\eta I\),
\(\eta=\tfrac12\operatorname{sech}^2(6\beta_c)\),
and the credited SO random-inverse identity give
\[
0\le Q^R-Q^G\le \eta^{-1}\beta_\Lambda Q^G,\qquad
\beta_\Lambda=\sup_y\sum_{x\ne y}\pi_xG_\Lambda(x,y)^2.
\tag{BG10}
\]
No averaged covariance inverse is substituted.

The actual three-dimensional infrared bound gives the **full weighted bubble**
\[
\sup_y\sum_xw_xG(x-y)^2\le CN.
\tag{BG11}
\]
Indeed, inside \(|x-y|\le N\), drop \(w_x\le1\) and sum
\(C(1+|x-y|)^{-2}\) over three-dimensional shells, obtaining \(CN\).
Outside, bound the kernel square by \(CN^{-2}\) and use
\(W_N\le CN^3\). The center \(y\) is arbitrary.

Set
\[
\varepsilon_N=N/\lambda_N=o(N^{-1/3}),\qquad
d_N=\lambda_N/N^3\le CN^{-1}.
\tag{BG12}
\]
Since \(\pi_x\le\alpha w_x/\lambda_N\), BG9–BG11 give the complete-linear estimate
\[
\boxed{0\le Q^R-Q^G\le C\alpha^2\varepsilon_N.}
\tag{BG13}
\]
The weaker constant susceptibility lower bound gives
\(\varepsilon_N\le CN^{-1/3}\). There is no selected-scale restriction or planar logarithm.

## 4. Exact resolvent and self-source fourth signal

The resolvent in BG9 is also controlled in coefficient supremum norm:
\[
g_\alpha=\sum_{j\ge0}(-\alpha C_\Lambda)^jv_\Lambda,\qquad
\|g_\alpha\|_\infty\le
\frac{1}{\sqrt{\nu_N}(1-\alpha)}.
\tag{BG14}
\]
The series converges in that norm because the row contraction is at most one and \(\alpha<1\). Its sum is the same Hilbert resolvent by uniqueness, since the finite weights have finite total mass.

Write
\[
Y=T_\Lambda(1)=\sqrt{\nu_N}X_\Lambda,\quad
B_\Lambda=-\kappa_4(X_\Lambda),\quad
A_\Lambda=-\kappa_4(X_\Lambda,Y,Y,Y)=\nu_N^{3/2}B_\Lambda .
\]
At zero field \(0<B_\Lambda\le2\). Positivity is strict because the diagonal four-spin terms have \(-U_4(x,x,x,x)=2\) and all fourth-defect entries are nonnegative; the upper bound uses
\(EX_\Lambda^4\ge(EX_\Lambda^2)^2\) and \(EX_\Lambda^2\le1\).

Coefficientwise, BG14 implies
\[
|\operatorname{coeff}_x T_\Lambda(g_\alpha)|
 \le\frac{1}{1-\alpha}\operatorname{coeff}_xX_\Lambda .
\]
Thus the sign of \(-U_4\), with every repeated label included, gives
\[
|\kappa_4(T_\Lambda(g_\alpha),Y,Y,Y)|
 \le\frac{A_\Lambda}{1-\alpha}.
\tag{BG15}
\]
This inequality is between cumulant sums, not a pointwise random-variable inequality.

Let
\[
\mathcal C^E=(Z^E(1))^3
 -3(EY^2+n_\Lambda/\alpha)Z^E(1),\qquad E\in\{G,R\},
\]
\[
b_\alpha=\kappa_4(X_\Lambda,Y,Y,Y)
 -\alpha\kappa_4(T_\Lambda(g_\alpha),Y,Y,Y),
\quad S_\alpha=E(\mathcal C^G)^2,\quad
k_\alpha=b_\alpha/S_\alpha .
\tag{BG16}
\]
Then
\[
|b_\alpha+A_\Lambda|\le\frac{\alpha}{1-\alpha}A_\Lambda,\qquad
\frac12A_\Lambda\le|b_\alpha|\le\frac32A_\Lambda
\quad(0<\alpha\le1/3).
\tag{BG17}
\]
In particular no independent mixed amplitude remains.

Use the two-test predictors
\[
P^E=\alpha Z^E(g_\alpha)+k_\alpha\mathcal C^E,\qquad
\mathfrak G^E=2E[X_\Lambda P^E]-E[(P^E)^2]-Q^E.
\tag{BG18}
\]
The Gaussian linear term is the **exact** complete optimum. Pairing subtraction shows
\(E[(X_\Lambda-L^G)\mathcal C^G]=b_\alpha\);
independent Gaussian noise contributes no fourth cumulant. Hence
\[
\mathfrak G^G=b_\alpha^2/S_\alpha.
\tag{BG19}
\]
There is no linear truncation loss. The cubic itself is not presumed orthogonal to the true linear space.

With \(s=n_\Lambda/\alpha\) and \(u=EY^2\), the credited exact variance is
\[
S_\alpha=6s^3+18us^2+9(EY^4-u^2)s
 +EY^6-6uEY^4+9u^3.
\tag{BG20}
\]
Its four terms are the variances in the four independent Gaussian noise degrees and are nonnegative. Uniform moments and \(n_\Lambda\asymp1\) give
\[
S_\alpha=6n_\Lambda^3\alpha^{-3}(1+O(\alpha)),\quad
|k_\alpha|\le C\alpha^3B_\Lambda,
\]
\[
\boxed{\left|
\alpha^{-3}\mathfrak G^G
 -\frac{\nu_N^3}{6n_\Lambda^3}B_\Lambda^2
\right|\le C\alpha B_\Lambda^2.}
\tag{BG21}
\]
The constants are uniform in \(N\ge N_0,\Lambda,\alpha\le1/3\). In addition,
\(\mathfrak G^G\asymp\alpha^3B_\Lambda^2>0\)
with uniform constants on this strength interval.

This last strict positivity also holds for each fixed \(N\ge1\), and passes to its full infinite-source limit, using the same Gaussian/resolvent argument. It gives no positive lower bound uniform as \(N\to\infty\). No corresponding fixed-\(N\), \(\alpha\downarrow0\) claim for the reveal predictor follows from BG13.

## 5. Uniform reveal error

For sufficiently large \(N\), \(\lambda_N\ge1\), so \(t_x\le1\). The exact Bernoulli identity from AL16 is
\[
\kappa_j(1_{\{x\in\mathscr B\}})/\pi_x^j
=t_x^{1-j}P_{j-2}(t_x),
\]
where, for \(j=2,\ldots,6\),
\[
P_0=1,\quad P_1=1-t,\quad P_2=1-4t+t^2,\quad
P_3=1-11t+11t^2-t^3,\quad
P_4=1-26t+66t^2-26t^3+t^4.
\]
All five are bounded on \([0,1]\). Put \(\zeta^R(g)=Z^R(g)-T_\Lambda(g)\). The same finite calculation as AL17, now with volume \(N^3\), gives
\[
\kappa_{2\ell+1}(\zeta^R(g_1),\ldots,\zeta^R(g_{2\ell+1})\mid\sigma)
=d_N^\ell\alpha^{-2\ell}
 T_\Lambda\!\left(\prod_jg_jP_{2\ell-1}(t)\right),
\]
\[
\kappa_{2\ell}(\zeta^R(g_1),\ldots,\zeta^R(g_{2\ell})\mid\sigma)
=d_N^{\ell-1}\alpha^{-(2\ell-1)}
 N^{-3}\sum_\Lambda w_x\prod_jg_j(x)P_{2\ell-2}(t_x).
\tag{BG22}
\]
Odd orders keep a spin statistic; even orders are deterministic. Formula BG14 gives the required uniform bounds for \(g_\alpha\), its fixed products and the constant test. The valid spin moment envelope therefore applies uniformly in \(\alpha\).

For \(\Delta E=E_R-E_G\), the moment consequences through degree six are
\[
|\Delta E[X_\Lambda Z(1)^3]|\le Cd_N\alpha^{-2},\quad
|\Delta E[Z(g_\alpha)Z(1)^3]|\le Cd_N\alpha^{-3},
\]
\[
|\Delta E[\mathcal C^2]|
 \le C(d_N\alpha^{-4}+d_N^2\alpha^{-5}).
\tag{BG23}
\]
For clarity, the conditional sixth-moment difference at
\(m=T_\Lambda(1)\), \(s=n_\Lambda/\alpha\) is exactly
\[
20m^3\kappa_3+15m^2\kappa_4+6m\kappa_5
 +60ms\kappa_3+\kappa_6+15s\kappa_4+10\kappa_3^2.
\]
The fourth-moment correction in \(\mathcal C^2\) is also retained. The first two conditional moments match exactly.

The \(X\)-linear and linear-square score terms consequently match. Using
\(k_\alpha=O(\alpha^3B_\Lambda)\), the coefficient \(\alpha\) of the exact resolvent statistic, and BG23 yields
\[
\left|
 [2EX_\Lambda P^R-E(P^R)^2]
 -[2EX_\Lambda P^G-E(P^G)^2]\right|
 \le C\alpha B_\Lambda d_N .
\]
Here \(B_\Lambda\le2\), \(d_N\le1\), \(\alpha\le1/3\) absorb the quadratic-cubic coefficient terms. Combining BG13 and BG21 proves
\[
\boxed{\left|
\alpha^{-3}\mathfrak G^R
 -\frac{\nu_N^3}{6n_\Lambda^3}B_\Lambda^2
\right|
\le C\left(
 \alpha B_\Lambda^2+\frac{\varepsilon_N}{\alpha}
 +\frac{B_\Lambda d_N}{\alpha^2}\right).}
\tag{BG24}
\]
This is uniform over all sufficiently large real scales, admissible finite free boxes and \(0<\alpha\le1/3\). It includes the difference of the two complete linear benchmarks; it is not merely a comparison of scores against a deterministic trial baseline.

## 6. Actual full observation records and fixed-scale exhaustion

Fix \(N\) and \(\alpha>0\) before any limit in this section. The full source belongs to \(\ell^1\), and the following passages identify actual quantities, not arbitrarily chosen subsequential responses.

**Reveal record.** Since
\[
\sum_x\pi_x\le\alpha W_N/\lambda_N<\infty,
\]
the complete independent mask \(\mathscr B\) is finite almost surely. More is needed for the polynomial scores: if \(J=|\mathscr B|\), then for every \(u\ge0\)
\[
E e^{uJ}
=\prod_x[1+\pi_x(e^u-1)]
\le\exp[(e^u-1)\sum_x\pi_x]<\infty.
\]
For a tail set outside an increasing finite window, its count has the same bound with \(\sum_{\rm tail}\pi_x\to0\). In particular each fixed positive integer moment of that tail count tends to zero. This follows also by its factorial moments
\(E(J_{\rm tail})_k\le(\sum_{\rm tail}\pi_x)^k\).

At fixed \(N,\alpha\), uniformly bounded \(g\) has reveal coefficients
\[
\frac{b_Nw_x|g_x|}{\pi_x}
=b_N|g_x|(\lambda_N/\alpha+w_x)\le C_{N,\alpha}.
\]
Thus the full \(Z^R(g)\) is a finite random sum, with all fixed moments controlled by those of \(J\). The same bound gives vanishing fixed moments for its observation tails. Almost-sure finiteness alone is not being used as uniform integrability.

**Spin sources and coefficient arrays.** Extend finite-box \(C_\Lambda\) and \(v_\Lambda\) by zero outside \(\Lambda\), on the fixed \(\mathcal H_N\). Under the unitary map to counting \(\ell^2\), the covariance kernel is
\(\lambda_N^{-1}\sqrt{w_x}G_\Lambda(x,y)\sqrt{w_y}\),
with zero outside the box. Entrywise free-volume convergence and
\[
\sum_{x,y}\lambda_N^{-2}w_xw_y<\infty
\]
give Hilbert–Schmidt convergence to the full kernel \(C\). In particular \(C_\Lambda\to C\) in operator norm at each fixed \(N\). Entrywise convergence of the cross potentials, Gaussian \(\ell^1\) tails and their uniform bound yield \(v_\Lambda\to v\) in \(\mathcal H_N\).

Resolvent continuity now gives
\(g_{\alpha,\Lambda}\to g_\alpha=(I+\alpha C)^{-1}v\)
in \(\mathcal H_N\), hence at every individual coordinate. BG14 bounds all these arrays uniformly. Dominated convergence against \(\sum_xw_x<\infty\) also gives their weighted \(\ell^1\) convergence. All spin-source moments through order six therefore converge: truncate their coefficients to a common finite set, use local spin-moment convergence there, and bound the omitted sums by their deterministic \(\ell^1\) tails. In particular
\(n_\Lambda\to n_N\), \(B_\Lambda\to B_N\), and the cubic coefficients converge.

**Complete reveal-linear benchmark.** Couple all mask restrictions to this one full independent mask. Its support is almost surely contained in every sufficiently large box. For a realized finite mask, the covariance and cross vector converge to their true infinite-state values. The inverse remains bounded by \(\eta^{-1}\). Its conditional optimized energy is at most \(EX_\Lambda^2\le1\). Dominated convergence over masks proves
\[
Q_\Lambda^R\longrightarrow
Q_N^R=E_{\mathscr B}
 [(F^X_{\mathscr B})^{\mathsf T}G_{\mathscr B}^{-1}F^X_{\mathscr B}].
\]
This is the complete optimum separately for every actual finite mask, with the full infinite source. The zero observations at all other sites give only the independent mask information.

For reveal polynomial moments, condition first on that finite mask and pass its spin marginal and deterministic coefficients. The integrable bound \(C_{N,\alpha}(1+J^6)\) then permits averaging. This proves convergence of the complete cubic scores, including all sixth moments, without asserting a coupling or convergence of posterior laws.

**Gaussian record and complete linear projection.** On the prescribed full spin law, take independent normals at every lattice site and define the primitive \(U_x\) as in BG8. For every \(g\in\mathcal H_N\), the weighted noise series converges in \(L^2\) with variance \(\alpha^{-1}\|g\|_{\mathcal H}^2\). Its spin series is absolutely summable, since Cauchy–Schwarz gives
\(\sum_xw_x|g_x|\le W_N^{1/2}(\sum_xw_xg_x^2)^{1/2}\).
The resulting \(Z^G(g)\) has covariance \(C+\alpha^{-1}I\).

Coordinate tests are dense in \(\mathcal H_N\). Because the added noise makes this covariance norm equivalent to the Hilbert norm, their entire closed linear span is exactly the set of these \(Z^G(g)\). Thus
\[
Q_N^G=\alpha\langle v,(I+\alpha C)^{-1}v\rangle,\qquad
L_N^G=\alpha Z^G(g_\alpha)
\]
are the actual complete Gaussian linear energy and predictor, not a finite-test substitute. The operator and vector convergence above proves \(Q_\Lambda^G\to Q_N^G\). Weighted noise \(L^2\) convergence and Gaussian moments, together with the already established spin moments, pass the cubic scores as well.

No convergence of complete nonlinear posteriors is claimed. Every estimate BG13, BG21 and BG24 passes to these well-defined full-state records, with \(n_\Lambda\) replaced by \(n_N\).

## 7. All-scale calibration, physical cost and remaining amplitude

Define the actual calibrated reveal score
\[
\mathcal S_N(\alpha)=6r_N^{-3}\alpha^{-3}\mathfrak G_N^R(\alpha).
\]
BG4 and BG24 give
\[
\boxed{|\mathcal S_N(\alpha)-B_N^2|
 \le C\left(\alpha B_N^2+\frac{\varepsilon_N}{\alpha}
                   +\frac{B_Nd_N}{\alpha^2}\right).}
\tag{BG25}
\]
For every sufficiently large real \(N\), choose
\[
\alpha_N=N^{-1/6}\le1/3.
\]
Since \(B_N\le2\), \(\varepsilon_N\le CN^{-1/3}\) and \(d_N\le CN^{-1}\),
\[
\boxed{|\mathcal S_N(\alpha_N)-B_N^2|\le CN^{-1/6}.}
\tag{BG26}
\]
The weaker non-strict susceptibility bound suffices. The strict refinement improves \(\varepsilon_N=o(N^{-1/3})\); it is not needed to invent a rate for its divergent factor.

In particular, with any valid constant in BG26,
\[
[\mathcal S_N(\alpha_N)-CN^{-1/6}]_+
 \le B_N^2\le\mathcal S_N(\alpha_N)+CN^{-1/6}.
\tag{BG27}
\]
A positive tail lower bound for this score is equivalent to a positive tail lower bound for the original \(B_N\). Neither lower bound is proved here. The score may be slightly negative; it is a trial gain over the complete linear class.

The calibration error is absolutely integrable:
\[
\int_{N_0}^\infty
|\mathcal S_N(\alpha_N)-B_N^2|\,\frac{dN}{N}
\le C N_0^{-1/6}.
\tag{BG28}
\]
The actual functions are measurable. On a compact real-scale interval, their Gaussian coefficient tails are uniformly summable, finite matrices and masks depend measurably on \(N\), and the fixed-scale limits above are limits of such functions. No arbitrary subsequential selection is integrated.

The expected physical number of revealed sites and total Gaussian precision satisfy
\[
E|\mathscr B|=\sum_x\frac{t_x}{1+t_x}
 \asymp\sum_xt_x=\frac{\alpha W_N}{\lambda_N}
 \asymp\frac{\alpha}{d_N}.
\tag{BG29}
\]
For the schedule in BG26,
\[
cN^{5/6}\le E|\mathscr B|\le CN^{3/2},
\qquad E|\mathscr B|=o(N^{3/2})
\]
using the strict refinement in the last statement. The count is finite at every \(N\), despite the full Gaussian support. Its largest bounded-test reveal coefficient is
\(O(\sqrt{d_N}/\alpha_N)=O(N^{-1/3})\).
This is not a claim of convergence of the complete record law to Gaussian noise.

For comparison, the exact Gaussian cubic gain satisfies
\[
c\alpha^3B_N^2\le\mathfrak G_N^G(\alpha)
 \le C\alpha^3B_N^2,\qquad0<\alpha\le1/3.
\tag{BG30}
\]
This follows from the exact resolvent and self-source comparison, independently of the reveal approximation. Because \(B_N>0\) for each fixed \(N\), its strict positivity is an exact finite-scale fact. Passing \(N\to\infty\) still requires a nonvanishing original amplitude. At fixed \(N\), the reveal/Gaussian complete-linear error has order at most \(\alpha^2\varepsilon_N\); it cannot be ignored relative to an \(\alpha^3\) signal as \(\alpha\downarrow0\).

Finally, the credited spatial heat equivalence gives \(h_N(t)\ge c_*B_N/2\), \(0<t\le1\). Combining only established inequalities yields
\[
h_N(t)\ge \frac{c_*}{2}
 [\mathcal S_N(\alpha_N)-CN^{-1/6}]_+^{1/2}.
\tag{BG31}
\]
This identifies an actual full-bulk nonlinear observation certificate for the original heat amplitude. It supplies neither a positive value for that certificate nor the signed dissipation estimate required by GS12. It does not prove hidden boundary sufficiency, HI43, a complete nonlinear posterior limit, fixed pure-power normalization, full-field uniqueness or special conformal covariance.

