# A bounded peer refresh during batch 9

Date: 2026-10-07. Root reading checkpoint:
[240b360649f468716071ad53cf954038372e038c](https://github.com/TheorySwampland/ising-model/tree/240b360649f468716071ad53cf954038372e038c).
The complete tree differs from the batch start 52d694c8 in 17 blob paths, all in other units, with no deletion. The 116 existing research files in this unit were unchanged remotely. This note records new evidence and its exact adoption boundary; it does not rewrite the fixed inputs of the four main batch-9 proofs.

## 1. Root's complete reads

| Fixed file | Git blob | Scope of this refresh |
| --- | --- | --- |
| [plane-erasure-prediction.md](https://github.com/TheorySwampland/ising-model/blob/240b360649f468716071ad53cf954038372e038c/research/critical-3d-ising-conformal-limit-2/msg/plane-erasure-prediction.md) | c3d27434ab2d4ad7bb91d3eaa2633e26bb521464 | Complete original (1)–(16) and baseline supplement (17)–(25) |
| [plane-erasure-prediction-review.md](https://github.com/TheorySwampland/ising-model/blob/240b360649f468716071ad53cf954038372e038c/research/critical-3d-ising-conformal-limit-2/msg/plane-erasure-prediction-review.md) | 0b25145441bcbbe575312bd64f75b94a73a4066c | Complete historical review and separate supplement review |
| [plane-clearing-variation.md](https://github.com/TheorySwampland/ising-model/blob/240b360649f468716071ad53cf954038372e038c/research/critical-3d-ising-conformal-limit-2/msg/plane-clearing-variation.md) | 35959933d88594eedba15bcfaa181e128930151d | Complete (1)–(14), clock, selection and source-survival limits |
| [plane-clearing-variation-review.md](https://github.com/TheorySwampland/ising-model/blob/240b360649f468716071ad53cf954038372e038c/research/critical-3d-ising-conformal-limit-2/msg/plane-clearing-variation-review.md) | 030ddaf9242d73731d0512066947c3c374cdc5ec | Complete non-author review and corrected decomposition record |

The root separately rederived the elementary finite formulas summarized below. The selected-scale square-root contact theorem, its full upstream native spectral argument, and the spatial mixed-response theorem used by the variation note remain credited inputs. This bounded read does not assert a new complete audit of all their historical dependencies. No historical numerical checker was rerun for this source refresh.

The six unit 3.3.3 boundary-observation source files used in [boundary-observation-clock.md](boundary-observation-clock.md) retain exactly their start-of-batch blobs in this refreshed tree. Unit 3.3.3's new navigation, continuation report and publication metadata were identified by the full tree, but not adopted as additional proof sources.

## 2. Exact spin erasure now has a quantitative reverse comparison

For a finite graph, a fixed positive linear source \(U\), and an independently revealed mask \(B\) on a finite patch \(\Pi\), write
\[
 F_z=E[U\sigma_z],\quad A=\sum_{z\in\Pi}F_z^2,\quad
 \kappa_\Pi=\max_{z\in\Pi}\sum_{v\in\Pi,\ v\ne z}G(z,v).
\]
Let \(P_U(B)=E[E(U\mid\sigma_B)^2]\), and let \(H_U(B)\) be the separate two-vacuum clearing loss. The previously established current-prediction identity has the exact nonnegative remainder \(S_U=H_U-P_U\).

For a probability-\(p\) independent mask, the peer proves
\[
 \frac{pA}{1+p\kappa_\Pi}\le\overline P_U
 \le\overline H_U\le pA,\qquad
 0\le\overline S_U
 \le\frac{p\kappa_\Pi}{1+p\kappa_\Pi}\overline H_U .
 \tag{BR1}
\]
The lower bound is directly checkable from the true record-measurable statistic
\(T=\sum_z{\bf1}_{z\in B}F_z\sigma_z\):
\(E UT=pA\) and \(E T^2\le pA(1+p\kappa_\Pi)\).
Projection and Cauchy–Schwarz give the first bound. The exact singleton clearing mass \(F_z^2\) and the current union bound give the last. Subtraction gives the remainder estimate. Zero \(pA\) requires no division. Neither a replacement posterior nor a positive-semidefinite claim about the entrywise nonnegative remainder is used.

For the selected plane and positive fixed two-block source shapes,
\(p_R(\lambda)\kappa_{\Pi_R}\le C\lambda\).
The cross remainder obeys
\(\overline S_{+-}\le \frac12\overline S_{U^++U^-}\).
The existing positive clearing mass is of order \(\lambda V_R\) at small strength, whereas this remainder is \(O(\lambda^2V_R)\). The resulting original spin cross predictor therefore captures a fixed positive fraction of the clearing mass. Conditional FKG makes that cross predictor increase when another spin is revealed, extending the positive fraction to every strength for those fixed source shapes. At small strength its relative error tends to zero.

The new baseline supplement retains the actual pinned covariances
\(c_z(Y)=\operatorname{Cov}(U,\sigma_z\mid B,\sigma_B)\).
With \(K=1+\kappa_\Pi\), total covariance and the two original erasure doses give
\[
 E\sum_z F_zc_z(Y)\ge(1-pK)A,\qquad
 E\sum_z c_z(Y)^2\ge(1-pK)_+^2A .
 \tag{BR2}
\]
The first inequality subtracts the mixed prediction against
\(L=\sum F_z\sigma_z\); its absolute value is at most \(pKA\) by the two variance doses and \(\|G_\Pi\|_2\le K\). The second is Cauchy–Schwarz.

A new independent probability-\(q\) mask has the true centered statistic
\(\sum_z{\bf1}_{\text{new }z}\,c_z(Y)(\sigma_z-E[\sigma_z\mid Y])\).
Its conditional mixed moment is \(q\sum c_z^2\), and its conditional variance is at most \(q(1+q\kappa_\Pi)\sum c_z^2\). Signed-field covariance domination applies to the original pinned ferromagnet. The two masks' flags are ancillary given their union and its spins. This proves
\[
 \mathcal P_U(p+q-pq)-\mathcal P_U(p)
 \ge \frac{q(1-pK)_+^2A}{1+q\kappa_\Pi}.
 \tag{BR3}
\]

The cross analogue has
\[
 E\sum_z c_z^+(Y)c_z^-(Y)\ge[J-2pQ]_+,\quad
 J=\sum_zF_z^+F_z^-,\quad
 Q=(F^+)^{\mathsf T}G_\Pi F^- .
 \tag{BR4}
\]
Pointwise this follows from
\((F_z^+-c_z^+)(F_z^--c_z^-)\ge0\),
then total covariance and the two original positive-source mixed doses. Under exponential reveal clocks of rate \(a\), its exact cross-prediction derivative is
\[
 \frac{d}{d\lambda}\mathcal P_{+-}(1-e^{-a\lambda})
 =aE\sum_{z:v_z>0}\frac{c_z^+c_z^-}{v_z}
 \ge a[J-2p_\lambda Q]_+ .
 \tag{BR5}
\]
Pinned terms are zero. There is no extra survival factor outside this expectation. On the stated selected scales this gives a positive normalized increment between any two strengths in one fixed small interval, even after a nonzero baseline.

All predictor identities keep the original finite posterior atom denominator. The fixed finite patch and source supports permit the ordinary free-volume limit before the selected radius grows. BR2–BR5 can become uninformative at a large baseline; they do not prove all-strength residual coercivity or recovery of the complete separating-plane conditional mean.

This progress is compatible with the new observation-tail estimates in our BO note. Positive explained variance of a positive bulk source is different from a positive nonlinear residual after subtracting its *complete* microscopic linear predictor. BO25 and BO37 still leave that retained signed residual unresolved.

## 3. The vacuum clock has small variation, but a random compensator

In the rooted two-vacuum query at \(z\), keep the original observing source \(w\) and write
\(F=E[M_w\sigma_z]\), \(U=-\kappa_4(M_w,M_w,M_w,\sigma_z)\).
The exact replica identity gives
\[
 E\Delta V=F^2,\qquad
 E D_{\rm after}=D_{\rm before}+6E(\Delta V)^2-4FU .
 \tag{BR6}
\]
The root recomputed the fourth coefficient: if
\(f(t)=Ee^{tM}\), \(b(t)=E[\sigma_ze^{tM}]\), the coefficients of \(f^2\) and \(b^2\) at order four are
\(\mu_4/12+V^2/4\) and \(F(3VF-U)/3\).
Together with \(E\Delta V=F^2\), this gives exactly BR6. The coefficientwise mixed annealed contraction then yields \(E(\Delta V)^2\le2FU/3\).

Reveal one original double-vacuum record by independent first-arrival clocks at the plane sites. Complete-component factorization and exponential memorylessness leave a fresh two-vacuum law at every surviving query. With the original fixed \(V_0\), its fractional loss has compensator
\[
 \Lambda_t=\frac a{V_0}\int_0^t
         \sum_{z\in A_{s-}\cap\Pi}F_{A_{s-}}(z)^2\,ds .
\]
The mixed nonnegative \(U_A(z)\) is an annealed supermartingale under these queries, whereas ordinary GKS gives the pathwise bound \(F_A(z)\le F_H(z)\). Therefore the squared-jump sum and the compensated martingale have expectation bounded by
\[
 B_\lambda=\frac{2a\lambda}{3V_0^2}
                \sum_{z\in\Pi}F_H(z)U_H(z).
 \tag{BR7}
\]
The peer's original spatial-response estimate makes \(B_\lambda\le C\lambda\delta_R\) on its selected scales for its compact block or smooth source shapes. This latter spatial input is not proved anew in this refresh, nor extended here to the full Gaussian source.

The selection consequence is especially precise: even coefficients chosen after seeing the full history satisfy
\[
 E\left|\sum_i c_i\Delta\ell_i\right|
 \le \sqrt{m\,B_\lambda}\quad\hbox{if }\sum_i c_i^2\le m
 \ \hbox{pathwise}.
 \tag{BR8}
\]
These are the additive increments in that same revealed history. They are not the loss from deleting an arbitrarily chosen subunion afresh. The compensator remains random, so a small martingale proves no deterministic concentration of the total loss.

The peer also bounds the removed-source contribution by \(O(\lambda h_R)\), using the exact double-vacuum visit \(G(x,z)^2\). Its already positive total clearing loss then leaves a positive mean loss between surviving source pairs. Thus a hypothetical \(\delta_R\to0\) branch can still have a positive total covariance loss and many individually small jumps. No contradiction follows from BR7 alone.

Our [plane-clearing-bridge.md](plane-clearing-bridge.md) supplies a separate accepted-measure exchange and a full-lifetime capture martingale for the actual \(Q_w\) history. It does not identify the two clocks. The new peer variation estimate is accordingly retained as distinct evidence, not inserted into that history without a new change-of-measure estimate.

## 4. Integration boundary

The purpose of this refresh is to avoid continuing from an obsolete statement that plane clearing has no quantitative relation to an actual spin predictor: BR1–BR5 now provide such a relation for the specified independent erasure records. What remains missing is the stronger signed or all-strength response needed by the original non-Gaussian problem.

Likewise, the variation result answers a specific additive-clock question, but it is compatible with the vanishing mark-counting certificate in PB36. The exact squared partition interaction in [augmentation-transfer.md](augmentation-transfer.md) remains present in the physical comparison. It is neither bounded nor cancelled by the finite-patch erasure inequalities.

Other updated peer navigation is preserved in the complete remote tree without being promoted into additional reviewed theorems. Any further directed readings during this batch are recorded separately below and in the batch source index. The original fixed-power, full-law, non-Gaussian and full conformal target remains unresolved.


## 5. Directed second read: retained cover and source selection

The plane task subsequently read these four peer files in full at the same 240b360649f468716071ad53cf954038372e038c commit. The root's integration uses that recorded non-root reconstruction and the explicit calculations below; it does not relabel these four reads as root's complete peer-file audit.

| Fixed file in research/critical-3d-ising-conformal-limit-2/msg/ | Git blob | New reading |
| --- | --- | --- |
| [retained-cover-growth.md](https://github.com/TheorySwampland/ising-model/blob/240b360649f468716071ad53cf954038372e038c/research/critical-3d-ising-conformal-limit-2/msg/retained-cover-growth.md) | cd477d2c2d086f8e88d25ea2d458739b6aa86c3b | Complete proof and normalization |
| [retained-cover-growth-review.md](https://github.com/TheorySwampland/ising-model/blob/240b360649f468716071ad53cf954038372e038c/research/critical-3d-ising-conformal-limit-2/msg/retained-cover-growth-review.md) | bfbd2014a8d364e39b844c184dc79df475cd284d | Complete independent-review text |
| [plane-vacuum-clearing.md](https://github.com/TheorySwampland/ising-model/blob/240b360649f468716071ad53cf954038372e038c/research/critical-3d-ising-conformal-limit-2/msg/plane-vacuum-clearing.md) | e39f83ea54d14ea2c8072afc47f96e87500d5aed | Complete updated text and three supplements |
| [plane-vacuum-clearing-review.md](https://github.com/TheorySwampland/ising-model/blob/240b360649f468716071ad53cf954038372e038c/research/critical-3d-ising-conformal-limit-2/msg/plane-vacuum-clearing-review.md) | fd4ba969ad4997a03efcac111257d45c693eabc5 | Complete updated review and supplements |

The formerly adopted plane finite-clearing proof through (16), its ordered-limit/source sections, and the original review portion were textually compared to 52d694c and remained unchanged. PB's original proof premise was not silently replaced.

The new retained-cover example analytically sums all multiplicities on a binary tree at \(\tanh^2\beta=1/4\). The normalized retained-cover ratio obeys
\[
 r_h=(r_{h-1}/4+3/2)^2,\qquad
 r_h-r_{h-1}=\frac{(r_{h-1}-2)^2+32}{16}\ge2.
 \tag{BR9}
\]
The actual two- and four-current spanning-union masses retain their specified factor \(\alpha^{|E|}\). Thus the ratio grows without bound, excluding every fixed constant in the stated **termwise** cover inequality. The one-edge rooted attachment keeps the required environmental ratios, with factor \(3/4\). Widely separated rooted copies connected by long stems make \(\delta\) approach \(1/m\); sufficiently small positive additional source coefficients then preserve each strict finite-graph counterexample by continuity. This verifies that merely assuming a small defect does not repair that termwise claim.

These are finite ferromagnetic comparison graphs. They neither disprove an averaged global retained-cover inequality nor supply a critical \(\mathbb Z^3\) counterexample. The previously cited global forest \(1+t\) bound was not re-audited in this directed reading. Our PB exchange and quartic identities use exact activities, not the failed termwise domination, so they do not inherit this failure.

The plane supplements also show, for their stated compact two-block original source:

- A \(Q_w\) history with \(m\delta_R\to0\) cannot capture a positive fraction of the independent plane mark seed by that horizon.
- Biasing one component by its plane contact count, or conditioning it to hit independent plane marks, keeps its mean original-source loss at most \(C\delta_R\); the latter is uniform in positive strength.
- Whole-plane contact can be localized in the same \(P^{xy,0}\) law using its stated escape screen. No fresh-box law is substituted.

The second point motivated the independently written [gaussian-plane-selection.md](gaussian-plane-selection.md). Its GP1–GP16 keep the entire original Gaussian source, use the exact visited-loss tensor and Gaussian translation bound, and separate two quantifiers: count bias at every real source scale; uniform mark-hit selection on the selected radii. The source-weighted loss denominator stays \(V_H\), and a single finite-box tail is fixed before taking the strength supremum. Its [non-author review](review-gaussian-plane-selection.md) checks those extensions rather than assuming that the compact-source statement already covers them.

Together these readings sharpen the retained-interaction and history-localization questions. They do not produce a nonvanishing physical fourth amplitude, change the target normalization, or eliminate the squared partition interaction.
