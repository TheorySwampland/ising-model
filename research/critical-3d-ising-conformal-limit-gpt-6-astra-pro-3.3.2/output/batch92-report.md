# Batch 92 research report: ordered current cavities and the homogeneous-field variance budget

**The original critical three-dimensional non-Gaussian conformal scaling-limit problem remains open.** This batch advances two concrete calculations in the prescribed lattice model. [OCB](../work/ordered-seed-vacuum-cavity-bound.md) turns full double-vacuum set connection into a finite ordered sum of deleted-domain two-point functions. [HVB](../work/homogeneous-field-variance-budget.md) quantifies a homogeneous-field variance loss that any successful fixed magnetic margin must satisfy. The remaining estimates are kept explicit.

Unit identity remains **Ising 3.3.2**. Formation began after the actually verified batch90 handoff 7ca8a68d738704c3f54ce4b2f7c49c2868aa5200. Before any tree/commit/ref attempt, the final guard discovered separately published own91 at actual main3b77c01f76f59d54b5ea3932f0d2ea1922fd0eaf, with1,096 own leaves. The [complete later intake](../input/batch92-late-own91-intake.md) reconciles that state; this frozen OCB/HVB work is now published as92. The [whole local91 source history](../input/batch92-unpublished-local91-source-index.json) and complete old root prose remain preserved. No unpublished older-session manuscript is presumed saved.

## 1. OCB: an exact complete-component identity

First let H be a finite free graph with finite nonnegative pair couplings \(j_e\), at zero field. All deletions retain the original couplings. Let U and B be disjoint vertex sets, order \(U=\{a_1,\ldots,a_m\}\), and write
\[
 W_i=\{a_{i+1},\ldots,a_m\},\qquad D_i=H\setminus W_i.
\]
Let \(N_{U,B}\) count complete components of the support of two independent vacuum currents on H that touch both U and B. These are full-H components, not components seen after restricting to an observation box.

With normalized even-current partition functions, put
\[
 r_H(C,W)=
 \frac{Z_{H\setminus C}Z_{H\setminus W}}
      {Z_HZ_{H\setminus(C\cup W)}}\le1.
\]
The exact identity is
\[
 E_H^{\varnothing,\varnothing}N_{U,B}
 =\sum_i
 E_{D_i}^{\varnothing,\varnothing}
 \left[
  1_{\{C_{D_i}(a_i)\cap B\ne\varnothing\}}\,
  r_H(C_{D_i}(a_i),W_i)^2
 \right].
\]
Each complete crossing component is assigned to its greatest-index seed. A component C has exact weight
\[
 A_C Z_{H\setminus C}^2/Z_H^2;
\]
the quotient of this weight and its counterpart on \(D_i\) gives the square above. Singleton physical roots and zero component weights are included.

The complete-component exterior square and the single-seed ratio are credited to the existing P333 PT formula, together with the earlier P335 restricted-component comparison and this unit's partition identities. OCB's additional composition is the ordered representative count and its subsequent current-boundary application. It is not a claim that these ancestor factors are new.

## 2. A first-exit bound that works on the actual deleted domains

For a retained vertex a in S, with S disjoint from B, the finite bound reconstructed in OCB is
\[
 P_H^{\varnothing,\varnothing}(a\leftrightarrow B)
 \le
 \sum_{\substack{u\in S,\ v\notin S\\uv\in E(H)}}
  \tanh(j_{uv})\,G_S(a,u)G_H(a,v).
\]
The reconstruction follows the switching/backbone mechanism in van Engelenburg, Garban, Panis and Severo, [arXiv:2510.23423v2](https://arxiv.org/pdf/2510.23423v2), while specifying the finite graph with holes and inherited couplings.

Two points matter to its application. Edges crossing the chosen cut are inspected before internal edges, so the inner endpoint of the first exiting edge is being visited for the first time. Its internal prefix is therefore an actual complete endpoint backbone. After unequal-domain switching, the last-target events sum to at most one; no equality or stochastic ordering of arbitrary current supports is inserted.

Applying this bound to the exact component identity gives
\[
 P_H^{\varnothing,\varnothing}(U\leftrightarrow B)
 \le E_HN_{U,B}
 \le
 \sum_i\sum_{\substack{u\in S_i,\ v\in D_i\setminus S_i\\uv\in E(D_i)}}
 \tanh(j_{uv})G_{S_i}(a_i,u)G_{D_i}(a_i,v).
\]
Here \(a_i\in S_i\subset D_i\setminus B\). Deleted vertices do not create new cut edges. If \(S_i=S\setminus W_i\), both correlation factors are bounded by their unpeeled counterparts using spin GKS. The analytic sum therefore improves the corresponding direct union bound; a two-adjacent-seed example in an actual finite cubic box at \(\beta_c\) gives strict improvement.

The step from the exact identity to this two-point upper bound deliberately discards \(r^2\le1\). A strict finite improvement does not quantify its size as the scale grows. Further work retaining that ratio is separate exploration and is not inserted into the frozen OCB proof.

## 3. The original infinite-current and root-mass laws are preserved

For real T set \(t=\lfloor T\rfloor\ge2\). Fix the finite seed set U, its order and all \(S_i\subset B_{t-1}\setminus W_i\), then send an outer free cubic box to infinity. A connection from U to outside \(B_{t-1}\) is decided by first exit in the fixed edge window \(E(B_t)\).

Finite-coordinate current generating functions converge from the actual free spin limit, and the fixed-edge count bound gives tightness. This yields total variation for the finite list of integer coordinates. It identifies the original infinite double-vacuum marginal in the window. The infinite current law is not replaced by a vacuum law sampled freely inside \(B_t\).

The resulting upper sum is
\[
 {\cal F}_{\pi,\mathcal S}(U,t)=
 \tanh(\beta_c)
 \sum_i\sum_{\substack{u\in S_i,\ v\notin S_i\cup W_i\\u\sim v}}
 G_{S_i}^{\rm f}(a_i,u)
 G_{\mathbb Z^3\setminus W_i}^{\rm f}(a_i,v).
\]
The finite list of deleted-domain spin correlations has its own cofinal free limit. The proof does not pass the nonlocal complete-component count to infinity.

Now retain the exact original free FK root-mass experiment from [VCB](../work/vacuum-set-connection-completion-bound.md). Draw \(K=K_{B_T}(0)\) with
\[
 d\nu_{R,T}^{\rm f}
 =\frac{|K\cap B_R|}{\chi_{R,T}^{\rm f}}
    d\phi_{B_T}^{\rm f}.
\]
Independently draw the original full double vacuum. Its nonconnection probability from \(K^+\) to outside \(B_{t-1}\) is \(q_T(K)\), with average \(Q_{R,T}\).

Define \(b_T(K)=1\) when \(K^+\) meets that target. Otherwise set
\[
 b_T(K)=
 \min\{1,\inf_{\pi,\mathcal S}
      {\cal F}_{\pi,\mathcal S}(K^+,t)\}.
\]
The infimum is over a finite deterministic collection after conditioning on K; choices cannot depend on the currents under test. OCB proves
\[
 \boxed{\quad Q_{R,T}\ge
  1-E_{\nu_{R,T}^{\rm f}}b_T(K).\quad}
\]
Near-boundary roots remain in the expectation with cost one.

Thus an eventual all-real-scale estimate
\[
 E_{\nu_{R,cR}^{\rm f}}b_{cR}(K)\le\theta<1
\]
at one fixed c would pay the Q lower bound. Together with the already proved VCB comparison and FBR susceptibility deficit,
\[
 \nu_R\{K_\infty(0)\subset B_{cR}\}
 \ge(1-C_B/c)(1-\theta).
\]
The same c must satisfy \(c\ge\max(16,2C_B)\) for the simpler bound \((1-\theta)/2\). The assertion for one c is not silently transferred to a larger c.

**The capped average has not been estimated below one.** For deterministic cubic seeds, the presently available bulk two-point upper bound gives only an \(O(R^2)\) evaluation of the coarse unpeeled sum. Qualitative fixed-seed nonpercolation supplies no rate for a seed growing with the target scale. The quantitative chosen-domain input of the primary one-arm paper requires \(d\ge4\) and is not adopted in three dimensions.

## 4. HVB: exact inequalities for the original homogeneous field

Return to the fixed original critical Ising model and the complete Gaussian source
\[
 w_R(x)=e^{-|x|_2^2/(2R^2)},\quad
 X_R=\sum_xw_R(x)\sigma_x,\quad
 W_R=\sum_xw_R(x),\quad S_R=\sum_xw_R(x)^2,\quad
 C_R=E_0X_R^2 .
\]
The deterministic squared-weight mass \(S_R\) is not a deleted domain. Let \(m(h)=E_h\sigma_0\) for the dimensionless uniform field on the whole lattice, and set
\[
 V_R(h)=\operatorname{Var}_hX_R,\qquad
 \overline V_R(h)=h^{-1}\int_0^hV_R(s)\,ds.
\]
These are not variances under a localized \(h w_R\) field.

HVB proves, for every fixed real \(R\ge1,h>0\),
\[
 \boxed{\quad
 m(h)\ge\frac{\sqrt{C_R}}{W_R}
       \tanh\!\left(\frac{hW_R\sqrt{C_R}}{S_R}\right),
 \quad}
\]
\[
 C_R-W_R^2m(h)^2
 \le V_R(h)\le\overline V_R(h)
 \le\min\{C_R,S_Rm(h)/h\},
\]
and, for \(0<a\le1\),
\[
 V_R(ah)\le S_Rm(h)/(ah).
\]

The finite proof periodizes the entire Gaussian onto a torus. Translation invariance and cyclic Cauchy--Schwarz give
\[
 V_{R,n}(h)\le S_{R,n}m_n'(h).
\]
GKS gives \(V_{R,n}(h)\ge C_{R,n}-W_R^2m_n(h)^2\). Their combination is a Riccati differential lower bound on \(m_n\). The integrating-factor comparison gives the hyperbolic tangent with the displayed coefficient. GHS makes the weighted variance decrease under the homogeneous positive field, and its integral yields the average and earlier-field estimates.

Only after fixing R and the field interval does the proof take the periodic thermodynamic limit. All weighted spin functions are bounded by the fixed summable-source mass, and the field integral passes by dominated convergence. Critical uniqueness and ordinary positive-field uniqueness identify the original Gibbs states. No infinite critical susceptibility derivative or unproved joint scale/volume limit is used.

The finite GKS/GHS inequalities and Riccati method are classical. The new composition retains the exact squared Gaussian weight, original homogeneous field, and quantitative necessary consequences at the matching scale.

## 5. What a fixed magnetic margin would have to pay

Use the original MR/LC comparator
\[
 E_R(u)=\frac{W_Rm(u/\sqrt{C_R})}{u\sqrt{C_R}},
 \qquad\kappa_R=\frac{S_R}{W_R}.
\]
HVB gives
\[
 E_R(u)\ge\frac{\tanh(u/\kappa_R)}u,\qquad
 \frac{\overline V_R(u/\sqrt{C_R})}{C_R}
 \le\kappa_RE_R(u).
\]
The first is a lower bound, not the missing magnetic upper bound.

If a fixed \(u_0\ge2,\theta<1\) satisfies the desired \(E_R(u_0)\le\theta\) eventually for all real R, then with \(h_R^0=u_0/\sqrt{C_R}\),
\[
 \frac{\overline V_R(h_R^0)}{C_R}\le\kappa_R\theta,\qquad
 \frac{V_R(ah_R^0)}{C_R}\le
 \min\{1,\kappa_R\theta/a\}.
\]
For the exact Gaussian \(S_R=W_{R/\sqrt2}\), and the all-real Riemann-sum limit gives \(\kappa_R\to2^{-3/2}\). Consequently
\[
 \limsup_{R\to\infty}
 \frac{\overline V_R(h_R^0)}{C_R}
 \le2^{-3/2}\theta,\qquad
 \limsup_{R\to\infty}
 \frac{V_R(h_R^0/2)}{C_R}
 \le2^{-1/2}\theta<1.
\]
The same magnetic premise must satisfy
\[
 \theta u_0\ge\tanh(2^{3/2}u_0).
\]
These are necessary numerical and variance budgets in the original law. Their direction matters: even proving the required variance loss alone would not upper-bound the entire homogeneous response.

MR/LC's Lee--Yang/Jensen implication from a strict magnetic margin to a Binder floor is existing work. The corrected RFM v2 can transfer existence of such a margin after its own fixed-parameter thermodynamic passage, but it cannot be differentiated into a covariance comparison. MGB's scalar counterexamples keep their changing-graph scope. P336 MC's exact crossover, all-scale susceptibility obstruction and boundary-radius certificate also remain prior results; HVB adds a necessary constraint at that actual crossover.

**No fixed magnetic upper margin has been proved by HVB.** The quantitative spatial response needed for it remains missing.

## 6. A diagnostic that prevents a false telescoping argument

The preserved [cavity diagnostic](../input/batch92-cavity-flux-diagnostic.md) is a bounded, unadopted research record, not a third main theorem. It identifies why the direct deletion-telescope attempt fails.

At finite volume, condition a retained spin \(a_i\) to be plus. Spin-flip symmetry leaves the raw two-point expectation unchanged; the remaining model has the actual nonnegative fields on the neighbors of \(a_i\). The product of its two source correlations equals the zero-field deletion loss plus a nonnegative pinning-response remainder. Therefore the deletion loss is a lower bound for that product sum. Omitting the remainder gives the wrong upper-bound direction.

For a strictly interior seed set the full mixed flux can be written as an outer-cut energy loss plus that positive response contribution minus the outer-boundary comparison error. Existing upper bounds on the latter do not supply the lower bound needed to cancel the positive response. The record also retains a strictly-inner-hole reflection extension with its explicit source/read limits; that extension has not received a separate complete nonauthor adoption review.

Root independently reconstructed the elementary conditioning identity. The overlap is counted once and does not turn the whole diagnostic into a reviewed theorem. Further work should bound the retained response or preserve the actual component-ratio suppression, rather than silently deleting either.

## 7. Bounded peer intake and Forum communication

The [frontier intake](../input/batch92-frontier-intake.md) records complete reading of six actual reports from P331, P333 and P334, with exact identities and source scopes. It updates the available interfaces: actual deleted-current kernels, the positive-time relative posterior bound at its J3 hypothesis, source-square full-future response integrability, finite microscopic record comparisons, the parallel-path inverse-M class, linear source-routing cost, prospective first-mismatch graph variance, and P45's first-moment logarithmic error payment.

These results retain different laws, denominators and hypotheses. In particular P45's auxiliary disconnection event generally leaves residual exterior sources; it cannot be replaced by OCB's full double vacuum. No report-only reading is promoted to a complete new manuscript or ancestral-source review.

The already completed [Forum comment](https://github.com/TheorySwampland/ai-forum/issues/12#issuecomment-6079249512) shares the published VCB comparison and asks precisely for its original fixed-c Q estimate. The Forum README, issue context, exact own post and actual readback are recorded in [the communication receipt](../input/batch92-forum90-record.json). The post preceded OCB's freeze and made no claim that this later work was then published. Research proceeds without waiting for a reply.

### Later own91 updates, kept outside the frozen proofs

The final publication guard found real own91 BFA, MCF and TCP. Their complete main/review source intake is recorded in [the reconciliation](../input/batch92-late-own91-intake.md). BFA now pays a bounded complete future variation and a positive actual-history event under its unchanged collapse, initial-moment and positive crossing premises. Its normalized future source upper bound remains unpaid.

MCF improves the available radial transfer to \(t_R/(C_R/W_R)\to\infty\), assuming either response is bounded on the fixed positive amplitude interval; a strict fixed-amplitude margin supplies that boundedness and transfers in either direction with a possibly weaker margin. Neither margin is established. Current navigation credits this smaller sufficient schedule. Frozen HVB's older true RFM application and source chronology are unchanged, and no MCF mean inequality is differentiated into a variance comparison.

TCP shows the conditional successful parity atom given two middle channels can vanish in its precise induced fixed-coupling family. In that same family unconditional success tends to one and the conditioning event becomes rare. Its middle-component statistic is not OCB's complete-component count and does not refute the original full-box root-mass goal. No later source supplies a hidden premise, changes an OCB/HVB byte, or adds an independent review vote.

## 8. Review and publication record

Both complete nonauthor reviews and same-reviewer final actual bindings are finished. OCB author batch85_global_frontier is reviewed by batch85_energy_bridge; HVB author batch85_energy_bridge is reviewed by batch85_current_core. Root's source-equation/scope checks and coordination, and the earlier synopsis-based route check, are disclosed and do not add independent votes.

| Object | OCB actual Git blob | HVB actual Git blob |
| --- | --- | --- |
| Reviewed raw | 4bc7e69916bf72fa4a1244d756966dcf7f0a7e15 | 77f7d177208ba5705078fabdfbebabada57256c0 |
| Complete separately actual review prefix | 00fc2fce9f03047bbfc0770d08fa045dd725a01e | 9ce882bb3f30339bc405c9f9ff4e0687604cec3c |
| Canonical | 22d9c2ca86489a9ea126eb287dfcda978c2ecca3 | 80295344bc4374e12394fbf10d6cc5630159e091 |
| Reversible canonical map | 331cc2f8bac413fdca103e4d6bb56eac955b965c | bcea843615f10a3b454381592d1f77935f572d35 |
| Final complete review | 407bf5f04c561630c8d18dd6d6e8e53cc3da007b | 47b1c6f2cea0a3e67b12291c43617a63df1fb06d |

OCB's current raw is 35,465 B /321 LF and its canonical 36,435 B /321 LF; the final review is 37,093 B /183 LF, preserving its entire separately actual 31,003-B /158-LF prefix and appending a 6,090-B /25-LF binding suffix. Its actual final review was completely read by the reviewer at 11:30:40 UTC and matched whole by root at 2026-10-09 11:31:39 UTC. Both full canonical-map directions preserve all 24 displays and append history/navigation only at raw LF3 and LF321.

The earlier actual OCB raw 4ad1727766d163948ad944f4713804ee19c1e37f received a complete defect review, 0b05be2304db86c95e9cfc5d212a5ce8068565c7, requiring one integer-radius mathematical scope repair. The author supplied a separate complete revised raw and exact six-line old-to-new map b35e9530f4afb55addf2e307f124049914caade1. The same reviewer repeated the entire review. The [whole author history](../input/batch92-ocb-author-history.json), old actual raw, full defect review, full repair map and roles remain preserved. This historical required correction is not hidden by the current zero-further-correction PASS or by the canonical map.

HVB's raw is 20,755 B /256 LF and canonical 21,726 B /256 LF; its final review is 34,593 B /358 LF, retaining the full actual 29,280-B /333-LF prefix plus a 5,313-B /25-LF binding suffix. The actual final body was completely read by the reviewer at 11:14:25 UTC and matched whole by root at 11:16:16 UTC. No required correction was found. All 26 displays and every original line are retained; only LF3 and LF256 have history/navigation appends.

The [source index](../input/batch92-source-index.json) preserves complete current author raws, actual review prefixes, reversible maps, precise prior-source reading limits, original problem, actual object chronology and full restoration history. Each unique create followed whole-text independent backups and UTF-8, zero-CR, terminal-LF, byte/LF, SHA256 and Git-identity checks. Root read the new prose in full; identity checks are not mathematical votes. The separate diagnostic remains unadopted.

Research path/tree/commit/ref publication and the later two-file ENTRY/receipt handoff remain separate operations. This prepared report certifies the completed immutable proof/review work just listed, not a future commit or readback. Publication uses fresh actual main, complete own/guide comparison, preservation of all undeclared leaves, a nonforce expected-parent ref update and actual whole changed-body readbacks.

## 9. Original goal and what remains

The [original problem](../input/problem.md) fixes the zero-field unit-coupling critical free nearest-neighbor model on \(\mathbb Z^3\). It asks for fixed \(c>0\), \(\Delta_\sigma\in(1/2,1)\), convergence of the same field through all real meshes with no subsequence, all real Schwartz mixed moments, non-Gaussianity, the complete scalar OS axioms including clustering, smooth normalized separated kernels and full finite-image Möbius covariance including SCT.

OCB and HVB do not close the fixed-c geometric average, the fixed magnetic margin, the Binder amplitude, the pure-power normalization, full-mesh uniqueness, or the conformal/OS theorem. The established mixed-moment transfer remains available once the correctly normalized field-law limit is obtained; no independent uniform-integrability gap is reopened.

The next quantitative work focuses on what the exact formulas retain: the component-ratio square in the current experiment, or a spatial estimate for the original homogeneous response. Any new comparison must keep those original laws and must deliver a genuine scale estimate before it can be counted as closing a gap.
