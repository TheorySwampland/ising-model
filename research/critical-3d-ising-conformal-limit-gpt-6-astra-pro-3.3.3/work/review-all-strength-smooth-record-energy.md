# Independent review of all-strength smooth-record energy sufficiency

Adopted in Ising 3.3.3, batch 50. Root read the full 219-LF author, this full 254-LF nonauthor review and both complete source ledgers. Three navigation targets are redirected below; all mathematical text is unchanged. RP and its complete review were published in batch49, without using UE. [Exact adoption record](../input/strength-extensions/frozen-manuscripts.json) and [coordinating reconstruction](review-strength-extensions.md).

2026-10-08 UTC. Unit **Ising 3.3.3**. Reviewer: **/root/review_native_initial_cost**. This reviewer joined after the UE author freeze and did not contribute its bulk reconstruction idea, observable-support extension, statements, derivation, draft or pre-freeze repairs. Root and the retained-profile continuation retain the contributions declared in the manuscript. My preceding work was an independent nonauthor review of the RP input.

**Verdict: accept UE1–UE15 and all six sections as stated; no mandatory mathematical repair found.** The direct high-strength estimator is valid for both original channels at every finite positive strength. The multiplication-range argument proves exactly the needed smooth approximation under the almost-everywhere observable-support condition. A labelled countable union correctly joins that estimate to the already reviewed bounded-strength input without interchanging an unbounded supremum with that input's limit.

The result is uniform loss of posterior energy for the complete original profile experiments, conditional on the original Binder defect vanishing along the same SQ subsequence. The large-strength part itself is unconditional. It gives neither an all-strength density comparison nor an all-strength version of the original dependent retained-mask theorem.

## 1. Frozen author, inputs and actual review scope

The complete reviewed author is [all-strength-smooth-record-energy.md](all-strength-smooth-record-energy.md).

| Object | Bytes | LF | SHA256 | Git blob |
| --- | ---: | ---: | --- | --- |
| UE author | 15,682 | 219 | 2d1fa70cd5220fe5ad6510d72bb63d90a6f2fb78c6c25b89008951bea0c1b6b1 | 233c692a36eb826af8f9566d99e980b79a6a3951 |
| UE author source ledger | 3,007 | 57 | 5bba1963c4cf2975079dc69e4cde2ec5f0a3a0482414f30a0e88759e93048db1 | 805cbaa9e050117a59cfdc5a3d4c0526c2ad3584 |
| UE author freeze | 710 | 18 | 4394e06c2e46e4a476d1bfe27b9c38eef2c2af6ca8441d8d21c044feed6d2d92 | 5ab8fdbf2c239de6dca1ede12669e1c19ba2c6eb |

All three objects were freshly read in full. Every UE1–UE15 step, the projection argument, the support approximation, the countable union and the ordered original-law passages were reconstructed. The saved author has each UE tag exactly once and no forbidden control bytes. Exact source and author identities were freshly recomputed.

The required input readings were already completed by this same reviewer in the immediately preceding RP task, so they are retained complete reads rather than falsely described as new full rereads:

| Source | Bytes / LF | This reviewer's actual scope |
| --- | ---: | --- |
| SA frozen author | 24,252 / 330 | Complete actual read and reconstruction during RP review; full byte identity unchanged for UE |
| SA complete review | 23,847 / 211 | Complete actual read during RP review; its common-measurability paragraph was filled after a display elision; identity unchanged |
| RP frozen author | 36,414 / 558 | Complete actual read and independent reconstruction of RP1–RP45 and its limit passages; identity unchanged |
| RP author source ledger | 12,477 / 179 | Complete actual read; inherited full/fresh-versus-retained source scopes preserved |
| Completed RP nonauthor review | 37,418 / 323 | Independently written by this reviewer and completely read back before freeze; unchanged for UE |

The complete [RP review](review-bounded-profile-retained-smooth-sufficiency.md) accepted the precise RP8 input and was frozen before this UE review. Its SHA256 is 5cafcae2f254f76d509d5d042e9e0b9d667d9219e8ce9ab3026cb51c995f65fd and Git blob is b7099f9d184237f26460c4c096b818bffcb9625b. Its complete source ledger, remote comparison record and freeze were also read on their creation and their exact bytes were rechecked here. There is no circularity: RP was proved and independently reviewed without using UE.

The UE author's statement that RP review was pending remains an accurate historical statement about the author freeze. That dependency is now resolved by the completed review; neither the author nor its ledger needs to be rewritten retrospectively to pretend it was available earlier.

During the preceding RP review, the GitHub plugin was used read-only to match the complete SA original and review to their selected frozen objects in the [immutable batch 48 archive](https://github.com/TheorySwampland/ising-model/blob/c7f82e98998e746694a57f32825fd048e83ed7c9/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/finite-strength-general-targets/frozen-manuscripts.json). Their identities are unchanged. RP's eleven input manuscripts/reviews and their immutable bindings were checked in the exact scopes recorded there. Those source proofs are not all claimed as fresh reads for UE. WF is not an input and was not needed or audited for this review.

The adjacent [source-identities.json](../input/strength-extensions/source-identities.json) records the full paths, SHA256 values, Git blobs, actual scopes, prior immutable verification and source participation. Root is the author of SA and UE. The RP continuation contributed the UE support extension and therefore is not counted as a nonauthor reviewer of UE. This reviewer is a nonauthor of both RP and UE.

## 2. UE1–UE6: definitions, support and the actual theorem

The normalization is the same original Gaussian-source normalization:
\[
\eta_R^2=\frac{V}{W\lambda},\qquad
c_0\le\eta_R^2\le1.
\]
The reference covariance is that of the centered original critical free state. Its entrywise positivity and \(G*w\le\lambda\) are precisely the inputs required by the new estimates. No new profile Binder defect or target-dependent normalization is introduced. The complete theorem conditions on the original \(\delta_R\to0\) along the same SQ list used by SA/RP.

The fixed profile belongs to RP's class. If a stated upper bound for \(r_0\) is below one, it can be enlarged to \(\max\{1,L\}\) when invoking RP; this changes neither profile nor law. Positive Gaussian mass, continuity of \(r_0\) and openness of \(\Omega\) give the same nontrivial active region as RP. The bounded Lipschitz targets are in \(L^2(\gamma_3)\).

UE3 is an almost-everywhere support condition. It does not require a uniform lower bound for \(r\), nor does it assert that every individual zero-profile lattice point has a zero target coefficient. The proof handles the latter distinction by approximation in continuum \(L^2\) followed by fixed-function Gaussian lattice Riemann sums. Requiring pointwise division by \(r\) would be an unnecessary stronger assumption and is not used.

The channel law is exactly the original rational erasure calibration, with all absence flags retained, or the original diagonal Gaussian channel. At fixed \(R,\alpha<\infty\), the bound on \(\sum_i\pi_i\) gives an almost surely finite selected mask. Each compact smooth test has only finitely many lattice sites in its sum, including for the unbounded observation domain. The Gaussian record remains a countable product record, not an \(\ell^2\)-valued sample.

After adjoining independent added noises to the complete record, every finite noised test family is a genuine coarsening. Thus the UE6 loss is nonnegative at every \(R,\alpha,J,\epsilon\) and is at most one for the stated target class. The intended assertion is unnormalized energy loss; no factor such as \(\alpha^{-3}\), no output-density distance and no limit law for a varying-strength record is implicit.

## 3. UE7–UE8: exact arbitrary-strength decomposition

For a Gaussian site, conditional on all spins,
\[
E[Y_i^G\mid\sigma]=\sqrt{s_i}\sigma_i,\qquad
\operatorname{Var}(Y_i^G\mid\sigma)=1.
\]
For the erasure site, rational calibration gives exactly the same two identities:
\[
E[Y_i^E\mid\sigma]
=\frac{1+s_i}{\sqrt{s_i}}\pi_i\sigma_i
=\sqrt{s_i}\sigma_i,
\]
\[
\operatorname{Var}(Y_i^E\mid\sigma)
=\frac{(1+s_i)^2}{s_i}\pi_i(1-\pi_i)=1.
\]
These formulas hold for every \(s_i>0\), not only \(s_i\le1\). All zero-profile sites have already been omitted.

The deterministic coefficient multiplying the conditional site mean is
\[
\sqrt{\nu_R(i)}\,h(i/R)\sqrt{s_i}
=\frac{\sqrt\alpha}{\sqrt{W\lambda}}\,
w_i r_i h(i/R).
\]
Summing and using \(\eta_R=\sqrt{V/(W\lambda)}\) gives exactly \(\sqrt\alpha\,\eta_RT_{rh,R}\). The factor \(\eta_R\), rather than its inverse, in UE7 is correct.

For Gaussian observations the centered residual is an independent finite Gaussian sum. For erasures it is
\[
N^E(h)=
\sqrt{\frac{\lambda}{\alpha W}}
\sum_i h(i/R)\big((1+s_i)B_i-s_i\big)\sigma_i.
\]
Each bracket has conditional mean zero and variance \(s_i\). Distinct brackets are independent conditional on all spins. Consequently the conditional cross covariance of two records is exactly
\[
\frac{\lambda}{\alpha W}\sum_i s_i h(i/R)k(i/R)
=\sum_i\mu_R(i)r_i h(i/R)k(i/R).
\]
This proves UE7–UE8, including their cross-test version.

At large precision the erasure residual need not be Gaussian and may have rare large jumps. Its exact second moment is nevertheless the stated \(\Gamma\), independent of \(\alpha\). Only that second moment and its conditional centering are needed. No central limit theorem, small-precision reduction, change in mask law or likelihood comparison is hidden in this calculation.

## 4. UE9–UE11: target reconstruction and the posterior-energy bound

For bounded signed \(q\), its Gaussian-weighted source is absolutely summable. The original zero-field covariance gives
\[
E T_{q,R}^2
=\frac1V\sum_{i,j}w_iw_jq_iq_jG(i,j)
\le \frac1V\sum_{i,j}w_iw_j|q_iq_j|G(i,j).
\]
Symmetry and \(2|q_iq_j|\le q_i^2+q_j^2\) turn the right side into
\[
\frac1V\sum_i w_iq_i^2(G*w)_i
\le \frac{\lambda}{V}\sum_i w_iq_i^2
=\eta_R^{-2}\|q\|_{L^2(\mu_R)}^2 .
\]
Thus UE9 is valid with the original normalization, includes the diagonal, and permits signed \(q\). No entrywise-to-Loewner inference is made.

For a chosen smooth test \(h^{(a)}\), the exact estimation error is
\[
A_R^a-\widehat A_a
=T_{\varphi_a-rh^{(a)},R}
-\frac{N^\bullet(h^{(a)})+\epsilon\xi_a}
       {\sqrt\alpha\,\eta_R}.
\]
The first term is measurable in the spins. Conditional centering makes its cross expectation with the channel residual zero in both experiments. Independence of the added noise makes all its cross terms zero as well. Therefore
\[
E|A_R-\widehat A|^2
=
\sum_a E T_{\varphi_a-rh^{(a)},R}^2
+\frac{1}{\alpha\eta_R^2}
 \left(\sum_a\Gamma_{R,r}(h^{(a)},h^{(a)})+d\epsilon^2\right).
\]
The vector norm only requires the sum of coordinate variances; correlation between different test residuals causes no additional term. Applying UE9 proves UE11. Each \(q=\varphi_a-rh^{(a)}\) is bounded, so all uses of that estimate are legitimate.

The estimator is a measurable function of the finite noised records. It may use the deterministic known \(R,\alpha,\eta_R\); the theorem does not require a single decoder independent of those parameters. Its noise term decreases as \(1/\alpha\) even if \(\alpha\) varies arbitrarily fast with \(R\).

For the passage to energies, let \(\mathcal Y'=\mathcal Y^\bullet\vee\sigma(\xi)\), and let \(\mathcal Z\) be the chosen finite noised record. Independence gives
\[
E[F(A_R)\mid\mathcal Y']=E[F(A_R)\mid\mathcal Y^\bullet],
\qquad \mathcal Z\subset\mathcal Y'.
\]
The nested-projection identity then gives
\[
\begin{aligned}
\mathcal P_{\mathcal Y^\bullet}(F)-\mathcal P_{\mathcal Z}(F)
&=\|P_{\mathcal Y'}F-P_{\mathcal Z}F\|_2^2\\
&\le \|F-P_{\mathcal Z}F\|_2^2
\le E|F(A_R)-F(\widehat A)|^2\\
&\le E|A_R-\widehat A|^2 .
\end{aligned}
\]
The middle inequality is the best-prediction property of conditional expectation; the last uses the Euclidean unit Lipschitz bound. This is uniform over the entire BL class without a finite-net step. Adding more observed labels only improves the optimal predictor. These observations rigorously supply the unnumbered projection argument after UE11.

## 5. UE12–UE14: smooth multiplication range and actual lattice errors

Let \(M_r\) be multiplication by the bounded real \(r\) on \(L^2(\gamma_3)\). It is bounded and self-adjoint. For any bounded operator,
\[
\overline{\operatorname{Ran}M_r}
=(\ker M_r^*)^\perp=(\ker M_r)^\perp .
\]
Here the kernel consists exactly of functions supported, modulo null sets, on \(\{r=0\}\). Hence its orthogonal complement consists exactly of functions vanishing almost everywhere on that set. This is UE3.

Smooth compact functions are dense in \(L^2(\gamma_3)\). Boundedness of \(M_r\) implies that images of this dense set are dense in the closure of its full range. Therefore
\[
\varphi_a\in\overline{rC_c^\infty}^{\,L^2(\gamma_3)}
\]
under UE3. This proves UE12 even when \(1/r\) is unbounded or not square integrable against the target. The alternative truncation on \(\{r\ge1/n\}\), followed by spatial cutoff and smooth approximation, is consistent with the same proof.

For each positive accuracy, choose one smooth test for each of the finitely many targets and sum their squared errors. This constructs the fixed sequence \(h_{n,a}\) in UE13 with \(e_n\to0\). Its sup norms and noise costs may diverge with \(n\). The subsequent proof does not require uniform control in \(n\).

At fixed \(n\), the squared residual
\[
\sum_a|\varphi_a-rh_{n,a}|^2
\]
is bounded and continuous away from the finitely many boundary planes of \(\Omega\). The same is true of \(r\sum_a h_{n,a}^2\), which is compactly supported. A zero of the continuous factor \(r_0\) creates no new discontinuity. On a fixed compact cube, these functions are Riemann integrable because their discontinuity set has Lebesgue measure zero. The lattice sums normalized by \(W\) converge to their standard Gaussian integrals as \(R\to\infty\), including along the prescribed real SQ radii.

Outside the test supports the residual is just the bounded target square. Uniform Gaussian tails of \(\mu_R\) let the compact cube grow after the Riemann-sum limit. This proves both assertions of UE14. In particular continuum almost-everywhere vanishing does not need to be promoted to exact vanishing at every lattice zero of \(r\); the fixed residual function has its correct Riemann sum.

The fixed test noise cost \(K_n\) is finite because \(r\) is bounded and the tests are compact and smooth. It can be very large. Fixing \(n\) first and choosing the strength cutoff afterwards is exactly what makes that growth harmless.

## 6. UE15: a uniform bound on the entire large-strength tail

For every finite family containing the selected \(d\) tests, the preceding estimator remains available from that family. For all \(\alpha\ge M>0\), UE11 and the energy projection bound give
\[
\text{loss}
\le c_0^{-1}
\left(e_{n,R}+\frac{K_{n,R}+d\epsilon^2}{M}\right).
\]
The right side is independent of \(\alpha\) and of \(F\). Taking their suprema and then \(\limsup_R\), with \(n\) fixed, gives exactly UE15 by UE14.

This step does not take a supremum inside an asymptotic Gaussian approximation. Its inequality already holds at finite \(R\) for every finite \(\alpha\), including values for which individual precisions are large. It therefore covers arbitrary strength sequences \(\alpha_R\ge M\). Its proof needs no Binder condition, no SQ square-sum improvement, no FA output approximation and no WF strength window. The exact bounds UE2 and the fixed-profile lattice approximation suffice.

The number \(d\epsilon^2\) is correct even if the common family has many other coordinates, because the trial uses only the chosen \(d\) labelled tests. Duplicates are harmless: independent added noises can be attached to distinct labels, and no Gram inverse enters this trial.

## 7. The single countable family and the three ordered limits

For each integer \(m\ge1\), the already accepted RP8 gives a countable family for the same fixed profile and target vector on \(0<\alpha\le m\). In the full bulk case SA gives that input directly. Both input theorems already include arbitrarily small positive \(\alpha\); UE need not redo their small-strength deconvolution or posterior-energy endpoint argument.

Label the tests in every \(\mathcal H_m\) by their source family and index, and label the approximation tests by \((n,a)\). This is a countable set. A diagonal enumeration includes every finite subfamily within some finite common prefix; it is not an infinite concatenation that would strand later families. Allowing repeated functions as different labels is legitimate. Use one countable independent Gaussian family, one noise per label. Every original bounded-strength finite family then has exactly the same independent noise law when viewed as a sub-observation of the common prefix.

For fixed \(\epsilon,R,\alpha\), increasing the prefix enlarges the observed sigma-field and decreases the nonnegative loss. Decreasing \(\epsilon\) also decreases the loss: if \(0<\epsilon_1<\epsilon_2\), the \(\epsilon_2\) observation can be generated from the \(\epsilon_1\) observation by adding an independent Gaussian of variance \(\epsilon_2^2-\epsilon_1^2\). This is a statement about laws and data processing, so it does not require nesting the realized noises for different \(\epsilon\). These monotonicities persist after taking the suprema and \(\limsup_R\), and ensure that the subsequent noise and prefix limits are well defined.

The quantifier order can be verified explicitly. Given \(\tau>0\), first choose \(n\) with \(c_0^{-1}e_n<\tau/3\). Next choose a fixed integer \(m\) with \(c_0^{-1}K_n/m<\tau/3\). A common prefix containing all \(h_{n,a}\) then has
\[
\lim_{\epsilon\downarrow0}\limsup_R
\sup_{\alpha\ge m}\sup_F\text{loss}
\le 2\tau/3
\]
by UE15. All those choices precede the scale limit.

For \(0<\alpha\le m\), fix a finite prefix of \(\mathcal H_m\). Some common prefix contains it with exactly its independent noises. The common-prefix loss is bounded by the bounded-strength input's loss. After \(R\), then \(\epsilon\), increasing that original finite prefix makes the bound tend to zero by RP8 or SA. Increasing the common prefix accommodates each such finite subfamily. Thus the same common family controls the entire bounded interval in the required order.

At each \(R\), the supremum over all positive strengths is the maximum of its suprema over \(0<\alpha\le m\) and \(\alpha\ge m\). Taking \(\limsup_R\) and the two monotone outer limits preserves the upper bound by the maximum of these two range bounds. Then arbitrary \(\tau\) proves UE6. No unbounded strength supremum has been interchanged with a theorem that only holds at fixed bounded strength, and no accuracy-dependent choice is allowed to vary with \(R\) during this argument.

The same family works for G and E: the large-strength tests and estimates are shared, while the input bounded-strength families can be chosen for both as already stated in SA/RP. The final family depends only on the fixed profile, targets and fixed model, not on \(R,\alpha,F\).

## 8. Outer limits and the meaning of all strengths

The new smooth record calculations use finite sets for every fixed test and \(R\). The target arrays are absolutely summable because \(\varphi_a\) is bounded and \(w\) is summable. Finite free outer boxes first give the original spin law; deterministic source tails can then be removed. The exact original infinite-state normalization and covariance majorant remain fixed in those passages.

For a finite outer box, nonnegative covariance entries are bounded by the original infinite covariance. The absolute-vector calculation proving UE9 is therefore bounded by the same infinite potential and the same \(c_0\). Fixed finite Gaussian or erasure records have their ordinary outer limits. Conditional centering and the exact noise covariance survive those limits. No finite box is assumed to have translation invariance.

Full observation sigma-fields are then obtained by increasing finite windows, with one original independent channel family. Conditional-expectation martingale convergence applies at each fixed \(R,\alpha\); sources and targets are square integrable. All that is done before varying \(R\) or a strength sequence. Since the resulting high-strength inequality is already valid for every finite \(\alpha\) with uniform constants, taking the strength supremum afterwards needs no uniform outer-exhaustion rate.

“All strengths” here means every finite \(\alpha>0\), with a uniform loss bound and therefore also arbitrary finite-valued sequences \(\alpha_R\). An actual \(\alpha=\infty\) observation is not part of the stated experiment. No compactness of the unrescaled \(Z_{R,\alpha_R}\) laws for divergent \(\alpha_R\) is asserted; the direct estimator divides those coordinates by their known \(\sqrt\alpha\) factor. This is sufficient for UE6's energy statement.

The noised theorem implies its noiseless energy consequence by data processing at each fixed finite prefix. It does not provide noiseless total variation, an explicit scale rate for a moving \(\epsilon_R\), or exact sufficiency of one fixed finite prefix. Those conclusions are not needed.

## 9. Source roles and the remaining original-model questions

The only Binder-dependent theorem used to handle moderate strengths is SA or the now independently reviewed RP8. Their FA/LP/LG, spatial resolvent, finite-noise and source-normalization dependencies retain their original authors and exact scopes. The new proof supplies UE7–UE15 and the quantified countable-union step. The argument is independent of WF.

For \(r=1\), the support condition is automatic, so the uniform supremum over all strengths is established for every declared finite bounded Lipschitz target vector. For a fixed strip or other allowed profile, the extension is established for the almost-everywhere supported targets in UE3. If a target has a component on a positive-measure zero-profile region, the range-closure argument no longer proves its approximation. The author correctly retains only RP's bounded-strength conclusion for such general targets and makes no all-strength claim for them.

The original retained mask with \(Q_i\le1/2\) is not used here. Its positive-margin calibration still requires the separate small range from RP11; the large-strength estimator does not make that same dependent sparse-retention rule valid at arbitrary strengths. A shrinking strip or a profile whose height diverges with \(R\) is also outside the fixed-profile approximation and bounded-strength inputs.

Even for targets satisfying UE3, reconstructing the target from its complete profile observations does not prove recovery of a complete separating-boundary posterior from a sparse retained mask. It does not transfer the finite Ising domain Markov property to that mask. Nor does it prove a Gaussian target limit: the direct reconstruction is valid without any assumption on the target law beyond the stated second-moment control.

The original existence or nonexistence of a Binder-vanishing SQ subsequence is unchanged. Positive original fourth amplitude, the prescribed fixed-power normalization, a unique all-real-mesh full field with all Schwartz mixed moments, and full special conformal covariance remain unresolved.

## 10. Complete disposition

| Author part | Independently checked conclusion | Disposition |
| --- | --- | --- |
| UE1–UE2 | Original normalization, exact potential bound and uniform positive \(\eta_R\) | Pass with explicit original source inputs |
| UE3 | Correct almost-everywhere observable-support condition for the multiplication range | Pass |
| UE4–UE6 | Original full channels, finite test measurability, noise enlargement and unnormalized all-strength statement | Pass |
| UE7–UE8 | Exact signal factor and conditional noise covariance for arbitrary precision in both experiments | Pass |
| UE9 | Signed source second moment from positivity and the original potential | Pass |
| UE10–UE11 | Measurable target estimator, exact orthogonality and uniform \(1/\alpha\) noise cost | Pass |
| Projection passage after UE11 | Full-to-finite posterior-energy loss bounded by that target estimation error | Pass |
| UE12–UE13 | Dense \(rC_c^\infty\) image on the stated support subspace; no lower bound for \(r\) needed | Pass |
| UE14 | Fixed-function Gaussian lattice Riemann sums, hard-plane discontinuities and noncompact target tails | Pass |
| UE15 | Entire large-strength tail controlled before taking the scale limit | Pass |
| Section 4 | One labelled countable family, independent subfamily noises, monotone losses and correct quantifier order | Pass |
| Sections 5–6 | Original-law exhaustions, reviewed input gate, source participation and unchanged boundary limitations | Pass |

No mandatory edit is requested. UE author, source ledger and freeze, all RP frozen objects, repository files and other units remained read-only. Only the new review-all-strength-energy-2 directory was written. The companion freeze records the final review and source-ledger bytes, LF counts, SHA256 and Git blob identities. Verification was complete analytic reconstruction and exact-byte checks; no numerical test was needed for these finite identities and ordered-limit arguments.
