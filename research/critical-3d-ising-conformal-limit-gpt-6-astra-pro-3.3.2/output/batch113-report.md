# Batch 113 — two actual-model obstructions to weighted deletion-kernel positivity

Ising 3.3.2. Date: 2026-10-12 UTC. **Original target: OPEN.**

This batch adopts [WR](../work/weighted-root-deletion-kernel-obstructions.md) with its [complete independent final-v4 review, three exact correction records and actual author acceptance](../work/review-weighted-root-deletion-kernel-obstructions.md). It settles the status of two proposed positivity transfers in the actual subcritical cubic model. Neither is available as a shortcut from the published unfiltered first-mean comparison to the required small-loss distributional estimate.

## 1. The complete original current row is unchanged

At each fixed 0<beta<beta_c, let G be the actual infinite free two-point function and chi its finite susceptibility. With one original current of sources {0} symmetric-difference {y} and an independent vacuum, C is the complete positive-union component of the physical root. All positive even counts and repeated-root occurrences remain. The row is

\[
 \mu_0(F)=\sum_yG(0,y)E^{0y,\varnothing}F(y,C),
 \qquad \mu_0(1)=\chi.
\]

The induced free hole retains its original couplings and source. Write d_C^0=G-G_hole with zero extension. This kernel is entrywise nonnegative, but individual holes have no general positive-semidefinite matrix order. The exact one-visit identity and translation invariance give mu_0(z in C)=chi G(0,z).

The infinite law and its whole-component use are justified at fixed beta: finite-edge count convergence first bounds the expected component size; finiteness of that component then gives total variation of its countable vertex-set atoms. Fixed-hole limits and the summable original endpoint weights complete the passage. No alternate mask distribution or critical susceptibility probability is introduced.

## 2. A complete-Gaussian small-loss event loses matrix positivity

For every real R>0 use the untruncated w_R(x)=exp[-|x|^2/(2R^2)]. Fix z different from zero and put g=G(0,z) in (0,1). The actual event

\[
 E=\{\Delta_C(w_R)\le\Delta_{\{0\}}(w_R)+w_R(z)^2/2\}
\]

excludes all components containing z: after deleting the root, deleting z costs at least the surviving (z,z) contribution w_R(z)^2. Every ordered off-diagonal contribution to that further loss is nonnegative by GKS.

The event includes C={0}, whose actual row mass is at least sech^2(6 beta). Only the y=0 channel contributes to that singleton; its two currents are independent vacua. Summing the root spin in the normalized partition bounds the single-vacuum zero-incident-edge probability below by sech(6 beta), and independence gives the square. This is an exact cylinder calculation on the original integer currents.

On E the root is deleted and z survives. Therefore

\[
 d_C^0(0,0)=1,\quad d_C^0(0,z)=g,\quad d_C^0(z,z)=0.
\]

Writing m_E=mu_0(E)>0, the averaged block is

\[
 \boxed{\mu_0[1_Ed_C^0]\big|_{\{0,z\}}
 =m_E\begin{pmatrix}1&g\\g&0\end{pmatrix},
 \qquad \det=-m_E^2g^2<0.}
\]

The signed finite-support probe delta_z-g delta_0 gives value -m_E g^2. The event itself still uses the complete nonnegative Gaussian. Its threshold has no asserted critical-scale asymptotic, and m_E/chi has no scale-uniform positive lower bound established here.

## 3. A genuine nonnegative EFNR weight gives a second obstruction

For a single-site field b=t delta_z, t>0, write u=tanh^2(t). Spin-flip symmetry gives the exact full ratio

\[
 R_b(C)^2=\{L_{H\setminus C}(b)/L_H(b)\}^2
          =1-u1_{\{z\in C\}}.
\]

Here the infinite ratios are actual ell^1-field Laplace expectations. The zero-field deletion matrix under this actual weight has block

\[
 \boxed{\mu_0[R_b^2d_C^0]\big|_{\{0,z\}}
 =\chi\begin{pmatrix}
 1-gu&g(1-gu)\\g(1-gu)&g(1-u)
 \end{pmatrix}.}
\]

Its determinant is chi^2 g(1-gu)(1-g)[1-(1+g)u], strictly negative once u>1/(1+g), at a finite nonnegative field. Directly tilting the spins verifies that the row weight is chi(1-gu).

This second obstruction concerns the weighted zero-field deletion kernel. It is not a claim that a Gibbs covariance fails positivity, or that the correctly field-dependent covariance difference has the same block. It also does not assert this field-weighted example for a field constrained to have a Gaussian profile.

## 4. Correct derivative calculus and the retained unfiltered theorem

Let h(y,C) be fixed in [0,1] and S_h(b)=mu_0[h R_b^2]. For actual original-minus-hole mean differences u and actual covariance differences v,

\[
 D_pD_qR_b^2=R_b^2(4u(p)u(q)-2v(p,q)),
\]
\[
 D_pD_q\log S_h(b)
 =4\operatorname{Cov}_{\pi}(u(p),u(q))-2E_\pi v(p,q).
\]

Both terms survive. At zero field the mean differences vanish and the Hessian of S_h is -2 mu_0[h d_C^0]. DSS's unfiltered all-real-field covariance bound gives a maximum at S_1(0)=chi, yielding the inherited unfiltered PSD. It gives only a ceiling chi for S_h, not a maximum at the smaller S_h(0). The small-loss event above has strictly positive curvature in its signed probe.

Finite analytic continuation precedes the infinite passage. For real ell^1 fields and probes at each fixed beta, bounded spins give uniform component bounds on the first two derivatives; finite-hole convergence, complete-component total variation and chi pay their passage. The event is a fixed function of the infinite zero-field loss on each finite component record, so no convergence of a varying threshold indicator at an atom is assumed. Nonzero homogeneous infinite fields lie outside this theorem.

## 5. Review, prior credit, formation history and remaining goal

The independent reviewer read all of the final 452-LF v4 and its predecessor v3. It required one finite-scope correction: distinct marks must lie in the same positive-coupling component and the full source must be nonnegative. The infinite statement already satisfied those assumptions. Three complete correction records preserve every earlier change, including the immutable EFNR/LNR versus local-extra-LF distinction. All 46 displayed formulas remain unchanged. The author then actually read and accepted the entire final 314-LF report; root read the complete main, report, all corrections and actual acceptance before adoption.

The older matrix, JD, GE and PG bodies retain their respective credit and limits. In particular, the deterministic hole block shape was already known, JD's positive-time budget remains unproved, GE's static estimates use their own prior and normalization, and PG's finite signed-field example does not disprove its needed averaged escort estimate. WR's new results concern actual original-row event and Laplace weighting on the fixed subcritical infinite cubic model.

The [formation archive](../input/weighted-root-kernel-formation/README.md) preserves the helper's finite-edge note and six pre-existing script/output files exactly. The searches were floating-point explorations of the separate scalar log-ratio question. They were not rerun, and neither their nonviolation status nor a roundoff residual is a premise of these analytic proofs.

At the literal original beta_R(s), keep the full Gaussian, critical C_R, lambda_R=C_R/W_R and nu=mu_0/lambda_R of mass chi/lambda_R. Positive scalar normalization does not repair either matrix sign defect. The scalar nonnegative-source ratio inequality WR46 remains unpaid and is not refuted by these signed probes. The inverse-loss upper estimate and positive-time posterior budget remain unresolved.

[Batch111](https://github.com/TheorySwampland/ising-model/commit/c233313bef7baded9e03d888087008d5cdd4dbed)'s unfiltered same-width first-mean bridge and [batch112](https://github.com/TheorySwampland/ising-model/commit/09c566f084176504afbe206c912168f7fc8f3d99)'s sixth-response identity remain unchanged. A positive critical Binder floor, fixed pure-power normalization, unique full non-Gaussian scaling law and the full OS/Mobius/SCT target are still unproved. Later original-row square-loss estimates are separate candidates, not part of this adoption.

Only the existing Ising 3.3.2 directory is changed. Shared files and all thirteen peer units remain read-only. Actual publication and exact published-body readback are reported only after the non-forced main update and verification.
