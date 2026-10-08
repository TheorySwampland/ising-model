# Integration review of pinning, junction, and endpoint response

Review date: 2026-10-08. **Verdict: PASS.** The final actual changes to [README.md](../README.md), [output/status.md](../output/status.md), and [research-direction.md](research-direction.md) preserve the six scientific groups' domains, constants, normalization, and completion limits. The wording clarifications below were reported first, applied by the research lead, and then verified in the saved files. No correction remains pending.

The audit read all three navigation diffs, the relevant actual canonical statements, and the complete associated review records. Separate readers checked the homogeneous-observation and prediction summaries, and the strict, dense, and periodic geometry summaries. The coordinating reviewer also checked the fused replica, junction, and residual-cut statements directly. This is a navigation and scope audit against the accepted scientific proofs; it does not rerun their old proofs, primary-input investigations, or numerical checks.

The coordinating reviewer contributed to development and promotion of the junction response. Its independent source and canonical proof audit is therefore credited to the separately authored [junction review](junction-ward-response-review.md), rather than presented as an independent discovery in this report.

## Reviewed batch

| Group | Scientific commit | Canonical result and review |
| --- | --- | --- |
| Homogeneous finite observation | bcfe1a1 | [Pinned-pattern theorem](../work/pinned-pattern-line-transfer.md), [source and canonical review](pinned-pattern-line-transfer-review.md) |
| Original-law prediction average | 8206709 | [Spatial prediction screen](../work/boundary-prediction-screen.md), [source and canonical review](boundary-prediction-screen-review.md) |
| Physical junction response | c113cd4 | [Junction theorem](../work/junction-ward-response.md), [source and canonical review](junction-ward-response-review.md) |
| Fused replica response | f739620 | [Replica theorem](../work/fused-vector-response.md), [source and canonical review](fused-vector-response-review.md) |
| Strict, dense, and periodic geometry | 607381d | [Strict contraction](../work/strict-junction-contraction.md), [dense and periodic theorem](../work/dense-kink-pressure.md), and their reviews below |
| Residual charge and critical endpoint | fce3632 | [Charged-cut theorem](../work/stopping-residual-charge-bonus.md), [complete source and canonical review](stopping-residual-charge-bonus-review.md) |

The commit labels match the inspected scientific groups. The junction relocation pointer belongs to the following geometric commit, as the direction record states. The residual-cut review includes the final canonical audit; its earlier pending status is not carried into the navigation.

## Scope clarification

The final saved navigation incorporates these clarifications:

* The logarithmic cardinality statement names Fisher information; it is not a logarithmic entropy claim.
* The homogeneous observation lies in one fixed physical plane perpendicular to the line, matching \(D\subset\{z=0\}\).
* The replica finite part uses a real scalar Schwartz test, distinct from the earlier vector-valued profiles.
* The periodic run-count statement specifies a nonconstant cyclic binary word.
* Every individual kink increment in the collective cancellation moves one row rightward, so their simultaneous motion is a translation.
* The periodic bound defines \(b_{\max}=\max_i\|\kappa^{i-1}-\kappa^i\|_1\).

These changes clarify domains and notation; none changes a scientific formula.

## Homogeneous observation

The pinning summary concerns the actual homogeneous softened-line family with parameters in \([0,1]\), observed on a finite set of physical spins in a single perpendicular plane. Transverse position and diameter are unrestricted. It is not a statement about observing the complete plane or a complete slab.

The saved status retains the exact coefficients
\[
I_D\le\mathcal I_k,\qquad
-\log\mathcal A(P_s^D,P_t^D)\le\tfrac14\mathcal I_k|t-s|^2,\qquad
J(P_s^D,P_t^D)\le(1+3\beta_c k)\mathcal I_k|t-s|^2,
\]
with \(\mathcal I_k=O(\log(k+1))\). The explicit unit-strength affinity exponent is \(12\beta_c^2K_{\rm IR}^2\), as in the canonical theorem. The square-observation radius \(\lfloor n/\log(en)\rfloor\), at amplitude separation at most \(1/n\), gives both entropy directions \(O(1/\log(en))\) without the former magnetization cutoff.

The conditional row tail is \(Ck^3/j^2\), and the finite-source truncation error is \(Ck^3|t-s|/N\). The score is the derivative of the actual finite-observation law. The ghost construction permits signed pins in the physical model, while GHS is used only in the positive reference. No global density between homogeneous infinite-line states is asserted.

The navigation expressly leaves positive complete-plane overlap and logarithmic complete-slab reverse entropy open. It does not remove the slab's transported conditional-susceptibility issue by the finite-plane theorem.

## Replica finite part

The fused statement uses the pointwise identity \(|V|^2=v^2\), so the negative component-traced fourth cumulant at two coincident pairs is \(4C(n)^2\). The actual scalar observable \(W=V^{(1)}\cdot V^{(2)}\) on two independent twist copies has covariance \(\Gamma(n)=2C(n)^2\). Its product-pushforward spectral measure has finite inverse-gap moments of every order strictly below four; this supplies no lower comparison to the native measure.

Both finite-mesh counterterms and their signs are retained:
\[
\mathcal R_a(f)=a^{-2}\left[
\operatorname{Var}Y_a(f)-\chi_W\|f_a\|_{\ell^2}^2
+M_2\|\Delta_1f_a\|_{\ell^2}^2\right]\ge0.
\]
Here \(M_2=\sum_{n\ge1}n^2\Gamma(n)\), and the test \(f\) is real scalar Schwartz. Along a common native spectral subsequence, the limit is
\[
2\int_0^\infty k(r)^2
\left[r^2\|f'\|_2^2-\|f(\cdot+r)-f\|_2^2\right]\,dr.
\]
The ordinary separated covariance kernel is \(2k^2\); the canonical separated statement uses positively separated compact supports. Reflected self-pairings are nonnegative, without claiming a nonnegative pairing for arbitrary two different tests.

Full convergence for every test is equivalent to existence of the native limit \(\lim_n n^2C(n)\). Vanishing for one fixed nonzero test detects the zero-tail case. Neither criterion is asserted to hold. If the full limit is \(\kappa\), the multiplier is \((\pi\kappa^2/3)|\xi|^3\), with the stated Fourier convention.

The navigation consistently describes a renormalized covariance of an actual replica observable. It does not turn the two covariance subtractions into subtraction of random variables, claim convergence of the unmodified displacement-normalized field, transfer the replica's endpoint moments to the native vector, or replace four separately smeared bulk legs by repeated microscopic legs.

## Junction response

The exact response identity is for the canonical sharp straight unit junction:
\[
s\operatorname{Cov}_J(X_1,F)=\mu_J(F)-\mu_J(\mathsf t_-F).
\]
The constants \(s=\sinh(2\beta_c)\), \(a=(\cosh(2\beta_c)-q)/s\), and \(q<1\) agree with the canonical normalization. The positive covariance profile has contact \(K_0=\operatorname{sech}^2\beta_c\), total mass \(2a/s\), and positive-side off-contact mass \((1-q)/s^2\). The exact transport \(a|h|\) concerns the entire selected energy/allocation column.

The connected translation identity keeps the product \(s^2K_{n-1}K_{m-1}\). Its full diagonal third-response sum is \(-s\sum_jK_jK_{j+k}\), and its total anchored susceptibility is \(-4a^2/s\). The stationary-energy formula retains both absolutely convergent series, including the half-diagonal third-response term. The navigation does not infer its sign or a little-o inverse-square estimate from the full-diagonal identity.

The response probability is not substituted for a stationary spectral measure. No native-vector tail, positive infinite-plane Perron overlap, or second inverse-gap endpoint follows from this bridge in the summaries.

## Dense geometry

The [strict source review](strict-junction-contraction-review.md), [strict canonical review](strict-junction-contraction-canonical-review.md), [dense source review](dense-kink-pressure-review.md), [periodic source review](periodic-kink-ward-review.md), and [dense canonical review](dense-kink-pressure-canonical-review.md) support the combined navigation.

The strict operator statement uses arbitrary critically dominated signed transverse fields, finite free cross-sections, and the common positive vertical coupling \(+\beta_c\). Each endpoint transfer is divided by its own Perron eigenvalue. The physical one-step lower bound yields \(u''\ge(1+2c_1)u\), and the normalized mean is bounded by \(q_*I\), with \(q_*<1\) uniformly in width. No infinite-width transfer operator is claimed.

The finite-run bound is pressure-subtracted:
\[
cr\le-\log H_I+p|I|\le(2\beta_c+p)|I|,\qquad c=-\log q_*>0.
\]
The count \(r\) is the number of maximal shifted runs, and every positive unchanged gap is allowed. The cyclic pressure claim concerns nonconstant binary words. The canonical straight unit shift has \(p=0\); arbitrary finite free widths retain their actual pressure difference.

The zigzag has an exponentially vanishing bare ratio while remaining within one mesh of the straight segment. Its connector length remains macroscopic and its kink count diverges. The navigation therefore limits the obstruction to bare Hausdorff continuity and leaves perimeter or corner counterterms possible.

For the closed periodic palette, every unit move has the same rightward direction, with minimum cyclic gap \(d\ge2\). The bound
\[
\left|\sum_iF_i\right|
\le2\zeta(2)K_{\rm IR}^2b_{\max}^2k/d^2
\]
controls a signed sum, not \(\sum_i|F_i|\). The finite palette retains its common positive vertical coupling and finite transverse difference support. The balanced actual straight-line word has the separate individual duty-cycle bound \(\pi^2\beta_c^2K_{\rm IR}^2/d^2\), at fixed period \(2d\). Its finite-width symmetry requires compatible cylinders. Neither comparison between different balanced periods nor a generic ribbon-force improvement is inferred.

## Prediction average

The spatial screen is applied in the prescribed critical free spin law. Its credited peer input is the unconditional one-spin exterior-screen estimate, not a white-tangent consequence. The variance bound
\[
P_B^c(x,x)\le\min\{1,12K_* /(1+2\operatorname{dist}_\infty(x,B))\}
\]
has no observer-cardinality factor.

For the original four-profile stopping law, the connected active core supplies the surface-crossing count. The actual average deletion bound is
\[
\mathbb E_{\zeta_0}\mathcal M_e(F)
\le C\min\{1,[m_R(1+d_R(e))]^{-1}\}.
\]
The source-distance convention, the minimum critical propagator \(m_R\), and the original record law remain fixed. Finite summation gives the deterministic window budget. The optimized prediction cost is compared with the separately clipped envelope only up to a fixed factor; no coefficient-one replacement is asserted.

The logarithmic lower improvement for \(m_R\) makes cost per edge vanish uniformly at source distance \(R^2/\log R\). A growing window's total still carries its edge count. The summaries do not claim source-scale or thermal-scale positivity, a core-cardinality bound, or applicability of the critical screen in an arbitrary cooled background. Development provenance and the independent clipping check remain accurately credited.

## Endpoint floor

The charged-cut theorem requires a feasible residual charge and a complete remaining cut \(B=\partial_HU\) with nonzero net charge. Its floor is
\[
\delta_q(H;B)\ge h(Q_U)\operatorname{sech}^4\left(\sum_{e\in B}J_e\right),
\]
with \(h(1)=h(3)=1\), \(h(2)=2\). The summaries correctly place coefficientwise positivity at the unnormalized clock covariance and retain integration before division by the positive endpoint character.

For a residual star, eligibility requires the full remaining star to lie in the original finite window. The uniform cubic constant is \(\varepsilon_0=\operatorname{sech}^4(95/48)\). Edge packing prevents double counting and gives the displayed half-weighted charge bonus. The bonus is always added to the signed prefix term under the same four-profile law, including for charges created by neutral excursions. The negative raw prefix and packed certificate exceeding three belong to the stated sufficiently long finite two-port cycles.

The endpoint construction keeps the original \(P,\eta,\Omega,W_R\), four smooth profiles, and their weights. Its complete nested distance cuts enclose source one and no other source, are edge-disjoint, and stay inside the original thermal collar. The total \(O(R^3)\) edge budget supplies \(cR\) cuts of size \(O(R^2)\). Original endpoint weights are summed before critical free exhaustion and division, giving
\[
\delta_R(0)\ge cR e^{-CR^2}.
\]
The physical-coupling logarithmic response differs by the fixed factor \(a_c^{-1}\), as stated. The navigation correctly distinguishes this unconditional but very small endpoint floor from the earlier large response at some softened parameter and from a nonzero continuum fourth amplitude.

## Completion boundary

All three navigation files retain the full bulk problem as unresolved. Full-mesh convergence, every Schwartz moment, the existential pure-power normalization, non-Gaussianity, and full Möbius covariance remain the original obligations. The new replica quadratic form, finite-plane information theorem, junction hierarchy, dense geometric cost, remote prediction average, and charged-cut endpoint floor do not substitute for those obligations.

The defect limitations also remain explicit: the actual noncontact tail and nonzero amplitude, native second inverse-gap endpoint, shape Ward identification, individual kink normalization, generic one-logarithm ribbon tension, positive complete-plane overlap, and logarithmic complete-slab reverse entropy are not claimed solved.

Only this integration review was written by the coordinating audit. Navigation corrections were made by the research lead and checked afterward. No shared navigation was edited by this audit, no old proof or numerical test was rerun, and no commit was made.
