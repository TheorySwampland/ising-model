# Limited independent review of the uniform-strength Binder characterization

2026-10-08 UTC. Ising 3.3.4, batch 13. Reviewer: cumulants13. **Non-author of US.** I did not originate or write its interpolation construction. I read the complete US manuscript and independently checked the combination, the uniform constants, the supremum and scale/degree order, both directions of its characterizations, and the distinct erasure scope.

**Verdict: PASS for US1–US9 in the exact frozen version below, using the explicitly adopted GB lower theorem, independently reviewed MF bound, and peer MP2 fixed-cutoff theorem.** This is a limited non-author review of the new combination. It is not a new full audit of GB's complete proof history or of every upstream FO result. No mandatory mathematical repair was found.

The conclusion characterizes Binder collapse by complete Gaussian nonlinear response, uniformly over the entire small-strength interval. It does not determine whether collapse occurs, or prove a positive limiting amplitude in the actual critical model.

## RUS1. Exact reviewed object and participation boundaries

Reviewed [uniform-strength-binder-characterization.md](uniform-strength-binder-characterization.md):

- **7101 bytes / 119 LF**
- SHA256 **0d639be374a90627ddd42e39b4d7b0dbe77bbdadd8956b455253fde37900e590**
- Git blob **279fcbcc2cec65ca7370cda9f2b8e26e1876ffbd**
- Author: root. Actual reading: every line, including US1–US9 and all final qualifications.

The relevant inputs have the following exact identities and roles:

| Input | Identity | This review's use and reading |
|---|---|---|
| [MF v2](matched-cubic-complete-response.md) | 13507 B / 211 LF; SHA256 7f138e15c64aba199023056acbfc3ee902ec83a052283a7fec7ccb3315f1f533; blob 244b1c4cd61d409eafc6149454be5d3f7b95822e | Complete independent audit immediately before this task; its \(\alpha^2\) error and all-small-strength uniformity are retained |
| [MF review](review-matched-cubic-complete-response.md) | 21798 B / 256 LF; SHA256 d89a0a218610862746911205787b4080f64dede88f1d516e7dd82ea446c0db24; blob b1be7519385adc836b6f38e67a823d9c2d59b8fe | This reviewer's earlier frozen non-author certificate; not edited |
| [Peer MP](https://github.com/TheorySwampland/ising-model/blob/26ebc3e8e93ce3faa28c11520a2e28e4aba868c7/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/matched-reference-complete-posterior.md) | 22379 B / 346 LF; SHA256 560f40dd1d5c66b40a1bd54f798f0e28e45e29961aa9560721618bc30ed90531; blob 048f2557b0e8d47fe43b66fd553752cd8e736916 | Complete current body read during MF review, with MP2 and its \(m\)-independent tail constant retained here |
| [GB main](gaussian-binder-gain-sandwich.md) | 18110 B / 311 LF; SHA256 cc47b8f096ec61038807eebd81a270982a214a2bc461879a610c2651e9d130ec; blob bbc2f74df7528dd65b6de363372288d5a5e6b175 | Read lines 1–108 and 174–285 for finite/countable definitions, same-source specialization and explicit GB20 constant; not a new complete GB proof audit |
| [Root's GB review](review-gaussian-binder-gain-sandwich.md) | 9632 B / 142 LF; SHA256 8c7b22239c27507eddd9951b7352941153e12648f141c6d50f9093e039759561; blob 84fed4d1edc856449240fb00201e4aeef46ad258 | Complete review read; its non-author certification of the new lower-bound proof is the explicit adopted input |

The peer MP cache is bound to commit **26ebc3e8e93ce3faa28c11520a2e28e4aba868c7**, complete tree **6ec83cf6e6d01aa934d2c44a650fbce18c035067**, as independently checked in the MF source record. Root's GB review discloses its participation in the separate SW upper input; the new GB lower proof is the portion for which root is a non-author. This combination uses that lower theorem.

My authored OP14 improvement is not an input to US. US does use the peer MP fixed-cutoff theorem and its retained FO package. Neither my earlier FO reading nor the MF proof's smaller input list is recast as a new non-author certification of every MP/FO dependency. In particular this review does not transfer MF's absence of higher-order input requirements to the whole US proof.

## RUS2. The three estimates apply to one experiment and one normalization

All three inputs concern the prescribed infinite critical free zero-field Ising state, the full source \(w_R(x)=e^{-|x|^2/(2R^2)}\), the same variance \(V_R\), \(\lambda_R=(Gw_R)(0)\), and the existing SB/SQ radii. The actual diagonal precision remains \(s_i=\alpha w_R(i)/\lambda_R\).

In each Gaussian theorem the reference linear energy is the projection onto the complete closed span of the actual noisy coordinates. Thus \(q\) in peer MP2 equals \(q_G\) in MF and US. It is not a smoothed-record or truncated-degree baseline. GB20 uses this same complete linear optimum and the same target \(X_R\).

Choose a fixed common positive \(\alpha_0\) below both MF and MP thresholds and below one. GB20 applies to every such \(\alpha_0<1\). Its explicit uniform constant is
\[
c=\frac{4(1-\alpha_0)^2c_0^3}{15(1+\alpha_0)^3}>0,
\qquad
c_0\le \frac{V_R}{\lambda_RW_R}\le1.
\]
Therefore \(A_G(R,\alpha)\ge c\delta_R^2\) throughout \(0<\alpha\le\alpha_0\), with no lower strength cutoff and no scale/strength-dependent constant.

This is a statement about the complete countable record, not a limit of lower bounds for a smaller linear benchmark. The GB countable construction is already part of its adopted theorem. Its source, precision and full linear subtraction match the upper bounds exactly.

The polynomial native floor is unnecessary for US2–US4. It is used only in the later quantitative subrange US9. No radius is selected using the defect or by intersecting a second record sequence.

## RUS3. The interpolation cancels strength pointwise

Let \(p_m=1/(m+1)\), \(q=2/3\). The two upper bounds are
\[
A_G\le C_0\delta^{2/3}+C_1\alpha^2,\qquad
A_G\le K_m\delta^{p_m}+C_2\alpha^{-2}q^{2m}.
\]
The tail constants \(C_1,C_2\) are independent of \(m,\alpha,R\); \(K_m\) may depend arbitrarily on the fixed degree. That distinction is explicit in MF1 and MP2.

For nonnegative \(a,b,x,y\),
\[
\min(a+x,b+y)
\le a+b+\min(x,y)
\le a+b+\sqrt{xy}.
\]
The first inequality follows by separately increasing the first argument by \(b\) and the second by \(a\). It requires no choice of an optimizing strength and no assumption that the two error curves cross inside the permitted interval.

Substituting \(x=C_1\alpha^2\), \(y=C_2\alpha^{-2}q^{2m}\) gives
\[
A_G\le C_0\delta^{2/3}+K_m\delta^{p_m}
+\sqrt{C_1C_2}\,q^m.
\]
All powers of the positive strength cancel before any supremum or limit. Since \(0\le\delta\le1\) and \(p_m\le1/3<2/3\), \(\delta^{2/3}\le\delta^{p_m}\). Thus US2 holds with \(C_m=C_0+K_m\) and \(C=\sqrt{C_1C_2}\). The latter constant is independent of the degree, as required.

The bound \(0\le\delta\le1\) follows from the retained fourth sign and \(EX_R^4\ge V_R^2\), or from the meeting identity and the fixed-source passage. No new positivity or monotonicity of a higher cumulant is used in this final algebraic step.

Each fixed \(m\) may have its own scale threshold from the adopted MP input. Taking the maximum with the fixed MF/GB thresholds gives a threshold independent of \(\alpha\) and \(\delta_R\). Uniformity in \(m\) of that threshold is not needed for the following argument.

## RUS4. Supremum collapse and arbitrary prescribed strength schedules

Let \(R_k\to\infty\) be any sequence drawn from the original SQ list and assume \(\delta_{R_k}\to0\). For every fixed \(m\), the pointwise uniform bound implies
\[
\limsup_{k\to\infty}\sup_{0<\alpha\le\alpha_0}A_G(R_k,\alpha)
\le Cq^m.
\]
The degree-dependent Binder term vanishes with \(m\) fixed. Since the right side can then be made arbitrarily small by increasing \(m\), the supremum tends to zero.

Equivalently, for a given tolerance first choose one finite \(m\) with \(Cq^m\) below half that tolerance, then choose \(k\) large enough to pass that degree's threshold and make \(C_m\delta_{R_k}^{p_m}\) smaller than the other half. No growing-degree theorem or quantitative growth estimate for \(K_m\) is used. There is no exchange of the two limits.

The converse follows from \(c\delta_{R_k}^2\le A_G(R_k,\alpha)\) for every allowed strength, and hence from the same bound by the supremum. A supremum over the open interval need not be attained for either implication. This proves US3.

Now fix any prescribed schedule \(0<\alpha_k\le\alpha_0\). If the defect collapses, \(A_G(R_k,\alpha_k)\) is bounded by the same collapsing supremum. If that selected gain collapses, the same uniform GB lower bound implies \(\delta_{R_k}\to0\). This proves both directions of US4, including arbitrarily fast decay, nonconvergent strengths and oscillations between small and fixed values.

These are parameter schedules for the original family of experiments. No strength is chosen from the realized observation data, and no new adaptive observation experiment is introduced.

## RUS5. Positive lower bounds and limsup statements retain their quantifiers

The final discussion's correspondence of positive amplitudes is also justified, with the stated quantifier qualification. A positive Binder lower bound on a selected scale tail immediately gives a positive Gaussian normalized-gain lower bound throughout the entire strength interval by GB20.

Conversely, suppose a prescribed normalized gain is at least \(g>0\) on such a tail. Choose a fixed \(m\) so large that \(Cq^m<g/2\). Once past the threshold for that \(m\), US2 gives
\[
\delta_R\ge \left(\frac{g}{2C_m}\right)^{m+1}>0.
\]
Thus a uniform positive gain implies a uniform positive Binder lower bound there. If only a positive limsup gain is assumed, apply the same fixed-\(m\) argument on its witnessing subsequence; the conclusion is only a positive Binder limsup. The lower theorem gives the reverse limsup implication along every prescribed schedule.

This reasoning uses an assumed positive gain or defect. It does not supply either one for the critical model. US3–US4 are not an independent non-Gaussianity argument merely because both directions are now available.

## RUS6. Erasure remains a one-sided statement with a lower strength scale

The benchmark direction is unchanged:
\[
Q_{1,E}\ge q_G,\qquad
0\le A_E(R,\alpha)
\le A_G(R,\alpha)+C\frac{\sqrt L}{\alpha R}.
\]
The complete EG comparison is applied to the actual matched precision/probability pair. It is not a comparison of posterior laws, and the Gaussian lower certificate is not transferred to erasure.

On a Binder-vanishing SQ subsequence, a prescribed erasure strength with \(\alpha_RR/\sqrt L\to\infty\) makes the comparison error vanish. More uniformly, for \(0<a_R\le\alpha_0\),
\[
\sup_{a_R\le\alpha\le\alpha_0}A_E(R,\alpha)
\le
\sup_{0<\alpha\le\alpha_0}A_G(R,\alpha)
+C\frac{\sqrt L}{a_RR}.
\]
The two terms tend to zero under Binder collapse and the stated lower-threshold condition. This verifies US8 and its uniform-window extension. Arbitrarily small erasure strengths are not covered by this argument, and an erasure converse is not claimed.

For US9, the separately reviewed native floor and MF12 give the upper estimates throughout \(\sqrt L\,R^{-2/3}\le\alpha\le R^{-1/6}\). GB20 supplies the Gaussian lower side on the same interval. The interval is nonempty and below the common fixed \(\alpha_0\) eventually, as already checked in RMF9. This is an actual fixed-power quantitative subrange; it does not change the all-small-strength qualitative characterization.

## RUS7. Limit and dependency boundary

All three principal input estimates are already statements about the complete countable Gaussian experiment at each fixed \(R,\alpha\). US performs algebra on those scalar energies; it adds no current-event limit, no source cutoff linked to the scale, and no infinite-dimensional whitening construction. The only additional limiting step is the explicitly ordered fixed-\(m\), scale, then \(m\)-to-infinity argument in RUS4.

The source/sequence and coefficient conventions are unchanged throughout. The GB lower proof needs ordinary fourth sign and Wick moment control in its stated range. MF uses matched likelihood control and a third tensor. US also invokes the full peer MP cutoff theorem, including its fixed-degree cumulant inputs. The complete dependency list must therefore remain attached to US even though the new interpolation inequality is elementary.

No claim is made that the critical Binder defect actually tends to zero on a sequence, that it stays uniformly positive, or that every real mesh obeys the selected-scale inputs. Existing variance-normalized subsequential results retain their own scope. The original fixed-power full-field and full conformal-covariance conjunction remains unresolved.

## RUS8. Source record and frozen status

The companion cumulants13-uniform-review-sources.json binds all exact input and output identities, the late peer tree, the earlier MF review, GB's adopted lower-proof certificate and my actual bounded GB-main reading. It does not count root's GB primary-paper reconstruction as this reviewer's own reading or execution.

Every earlier manuscript and review remains frozen. I wrote only this new review and its separate scratch source record. No other unit was changed, and no commit, forum message, numerical simulation or formal verification is claimed. The PASS applies to the exact US object identified in RUS1 and its explicitly stated original-experiment quantifiers.
