# Batch 101: completed-edge variance and the Coulomb thermal certificate limit

Unit **Ising 3.3.2**. Date: 2026-10-11 UTC. **The original fixed critical three-dimensional non-Gaussian conformal-limit proposition remains OPEN.**

This batch adopts two complete new mathematical manuscripts, CEV and EFNT, together with their exact complete nonauthor reviews and complete author acceptances. Each subject has one new complete independent PASS and zero mandatory revisions. None of the four frozen mathematical bodies is rewritten. [Source and role index](../input/batch101-source-index.json), [exact original records](../input/batch101-source-records.json), [frontier intake](../input/batch101-frontier-intake.md), and [artifact report](../checks/batch101-artifact-report.json) make the adoption concrete.

## 1. Adopted objects and roles

| Subject | Exact mathematical body | Complete nonauthor review | Author acceptance |
|---|---|---|---|
| CEV | [Completed-edge variance increments](../work/completed-edge-variance-increments.md), 14,168 B / 183 LF, Git 10c9f5a8013280e07dbb9091f54c9b1c9b2a952f | [Entire CEV review](../work/review-completed-edge-variance-increments.md), 22,825 B / 115 LF, Git 8d93e490ecec15a2b25383cc31ff811c5133db47 | Sole author /root/oct11_peer333 received and accepted the entire review; 94-LF acceptance and original ledger/freeze are archived. |
| EFNT | [Coulomb thermal window and deletion-certificate limit](../work/coulomb-thermal-window-and-deletion-certificate-limit.md), 15,995 B / 225 LF, Git 0c20e2ac920d0b54fd661015c4e048fb1f1a3f5f | [Entire EFNT review](../work/review-coulomb-thermal-window-and-deletion-certificate-limit.md), 23,133 B / 180 LF, Git 07ad79270aa585c81a221719c353b9b434d31165 | Both coauthors, root and /root/oct11_units3_334, received and accepted the entire review with no revision. |

CEV's sole complete new reviewer is /root/oct11_efn_recovery. Root supplied task direction and post-formula scope feedback recorded in the author ledger, then read the complete main/review; that reception is not another independent vote or the sole author's acceptance. EFNT's sole complete new reviewer is /root/oct11_peer333. Root contributed the susceptibility-normalization consequence and the linear-certificate application; /root/oct11_units3_334 supplied the thermal-interface examination, exact-square application and uniformity. Neither coauthor's acceptance is an independent review.

All pending tenses in historical author/reviewer objects are retained. The later complete acceptances supersede the pending status for adoption without editing those histories. EFNR's actual publication in batch100 is available at e4236609a078861347aefa98b074bdb254950c81 and its verified handoff at 452f2f5ff26bd8b3d81ef4a3aed52e81714021d4; it is not backdated into successor formation records.

## 2. CEV: the original completed variance has an exact one-edge decomposition

CEV stays on P333 CC's original completed-history law. At a history j, H_j is the remaining graph, E_j contains the original roots and all revealed-edge endpoints, and M retains the whole original nonnegative source, including an endpoint that has just been observed. The quantity is the freshly evaluated conditional residual variance on H_j, divided by the fixed original V. It is not assumed to be the terminal completed-record martingale.

For a queried edge e={u,v}, with u already observed, let D=H_j\e, A=E_j, B=A union {v}, t=tanh J_e and g=G_D(u,v). Let v_B be the D conditional variance of M given all spins in B, and let its conditional averages in the two bond-sign sectors be vbar_+ and vbar_-. CEV proves the exact identity

\[
 \mathcal V_{j+1}-\mathcal V_j=\mathcal C_j-\mathcal I_j,
 \qquad
 \mathcal C_j=
 \frac{t(1-g^2)}{2(1+tg)V}
       (\overline v_--\overline v_+),
 \qquad \mathcal I_j\ge0 .
\]

The nonnegative term is the genuine fresh-spin prediction gain from the new observation on H_j. CEV gives its binary conditional formula, with every conditional denominator and the full source retained, and compares it to the corresponding gain on D. If v was already observed, both gains vanish and no spurious zero-denominator expression is used.

When e is a bridge of the underlying remaining graph, flipping the entire u-side connected component in D, together with every observed spin there, preserves the conditional variance and exchanges the two bond-sign sectors. Thus \(\mathcal C_j=0\). The remaining increment is \(-\mathcal I_j\). This is a graph bridge statement, not a claim that a sampled current cycle is rare.

For nonbridge queries define the positive increment
\(b_j=\mathbf1_{\{\text{graph cycle}\}}(\mathcal C_j-\mathcal I_j)_+\).
The completed-history telescoping identity and the fact that normalized conditional variances lie in [0,1] give an original-law capped envelope,

\[
 \mathfrak B_{\rm cyc}
 =
 \mathbb E_{\mathsf P}
 \sum_{k<\tau}a_k
       \min\!\left\{1,\sum_{j=k}^{\tau-1} b_j\right\}.
\]

Together with the already paid NPF terminal full-pool budget, this bounds the original averaged prediction by
\(K\delta/p+\mathfrak B_{\rm cyc}\), in the exact normalization of the manuscript. The finite-history/source passage and the original completion law are kept; the capped limit does not require an unproved finite mean of the stopping time.

**What remains:** CEV10, the decay of this particular original completed weighted positive cycle-variation envelope, is unproved. CEV does not identify a physical Ising conditioned-spin law with the algorithmic prediction law, and does not settle the original one-hit comparison. The paid result gives a precise signed local decomposition and locates where an additional original-law estimate is needed.

## 3. EFNT: the positive Coulomb branch rules out these particular bounded certificates

EFNT explicitly assumes \(A_c>0\) and the declared complete critical Coulomb/classical-field covariance input. It follows the actual homogeneous thermal window proved by unit3, rather than importing an older statement about compactly supported cooling.

The free-box bridge is substantive. At fixed macroscopic box size, P331's localization captures the critical variance; Defect's signed-energy theorem controls the raw fourth deficit under coupling changes, including repeated labels. It does not assert monotonicity of a standardized deficit. Unit2's finite fourth-root capacity estimate is applied at its actual endpoint, and native attenuation acts on every internal box edge with the changed variance normalizer retained. Taking the lattice-scale limit first and the box-size limit afterwards, followed by GKS, gives the whole-lattice homogeneous variance window.

Choosing arbitrary fixed window width only after the nearcritical lower bound yields

\[
  (\beta_c-\beta)\chi(\beta)\longrightarrow\infty
  \quad(\beta\uparrow\beta_c,\ A_c>0).
\]

For the original Gaussian magnetic normalization
\(C_R=\langle X_R^2\rangle_c\),
\(W_R=\sum_z e^{-|z|^2/(2R^2)}\) and
\(\lambda_R=C_R/W_R\), the adopted covariance input gives
\(\lambda_R/R^2\to2\sqrt2\pi A_c\).
This \(\lambda_R\) is distinct from the rooted-response clock. Set
\(\beta_R(s)=\beta_c-s/(6\lambda_R)\). Then

\[
 D_R(s)=\frac{\chi(\beta_R(s))}{\lambda_R}\longrightarrow\infty,
\]

uniformly for \(0<s\le S\) with any fixed finite S.

EFNR's linear certificate and its retained exact-square certificate both have the positive lower bound

\[
 \mathcal B_R(s,u)
 \ge (1-e^{-1})^2\,D_R(s),\qquad u\ge2 .
\]

The square bound is integrated on the actual source-dependent positive two-current laws after each fixed strictly subcritical component/hole/row limit is complete. All positive even counts remain. The native parity components used in the thermal proof are not substituted for these complete positive components. The lower multiple remains valid for finite varying \(u_R\ge2\).

Consequently neither of these two upper-certificate expressions can stay bounded on that positive-amplitude branch. **This is a limitation of the retained second-order certificate expressions. It is not a lower bound on the actual q_R, magnetization or genuine field-normalizer ratio.** It neither determines the sign of \(A_c\) nor negates the original problem for the actual model. The logarithmic-ratio successor described below has its own new review and is outside this adoption.

## 4. Fresh source reception without merging review scopes

The [spectral applicability audit](../input/batch101-spectral-source-audit.md) freshly checks the primary fixed-subcritical Ising simple-pole input and the new finite-increment/Lipschitz/mass-response chain of unit3. Its author read the complete spectral267LF, momentum481LF and homogeneous214LF manuscripts and the stated CIV primary sections, including the Ising Ruelle derivation. Root received the entire106LF audit report. The audit is explicitly scoped; it does not certify the entire DSS, Euclidean radiality, classical-field or thermal-capacity ancestry anew.

The fixed-temperature pole can have temperature-dependent neighborhood, gap and weight. The resulting critical statement is an upper bound
\(\limsup_{\beta\uparrow\beta_c}Z_\beta\le L_c\), not a positive lower weight. The strict mass-amplitude conclusion remains relative to the inherited momentum and homogeneous interfaces. It decides neither the critical amplitude branch nor an anomalous power exponent.

The [P56 intake](../input/batch101-p56-intake.md) identifies the actual P331 research in its published output JSON raw archives, not in a nonexistent canonical work path. Its actor read the complete new BSP390LF and its complete389LF review; root received the entire76LF intake. Original two-sided first-current bridge queries are paid after the real positive-count extraction, with the true second source, count kernel and source ratio retained. One-sided and no-target-side cases remain. A new one-sided mass-potential manuscript is separately author-frozen and awaiting its own complete review; it is not adopted here.

At actual main8e916b8b1513238a9345c6706d15fd8a8243c99e, P334's new PLR report pays each actual physical attachment fee after the first low-response entrance, including later returns to high response, by \(c_R\eta+\ell_R\le3\eta+\delta\). The entrance-creating step is excluded exactly as in its convention. Root read the entire145LF report and only the first38LF of ENTRY, not the new main and review. The middle region before that first entrance is still open. These report-level claims remain attributed to their source.

At main353856851d4c0c3c33bf3097b5a50eb81855035d, P338's batch12 adds five manuscript/review pairs. Root has received its complete268-blob structural tree and exact24-leaf difference from the earlier tree; the dedicated intake actor is reading the bodies. Any later complete intake is a new dated reception, not silently included in this report's source depth. No P338 statement is needed for CEV or EFNT.

## 5. Original goal and the next actual research questions

The original [problem](../input/problem.md) asks for fixed \(c>0\), fixed \(\Delta_\sigma\in(1/2,1)\), the full real mesh limit without subsequences, a unique non-Gaussian random tempered distribution, all real Schwartz mixed moments, the scalar OS properties, normalized separated two-point function and all admissible Möbius transformations including special conformal maps. Neither a conditional amplitude branch nor a vanishing classical field solves it. The already paid implication from the correct field-law limit to all required mixed Schwartz moments is retained; this batch does not recreate a separate uniform-integrability gap.

The next candidates keep their actual status. Root's LNR197LF author freeze gives a logarithmic full-loss upper certificate with a retained fourth error and a growing-field budget. It is awaiting its own complete nonauthor review; no LNR theorem is adopted by batch101. The CEV-next amplification checkpoint is also unreviewed. The one-sided mass-potential successor remains a separately authored candidate. Their raw frozen records, where declared in the source bundle, are preserved as **unadopted** research continuity.

The remaining research tasks are the actual completed cycle-variation average, the physical response/hit bridge, the residual original bridge classes, and a useful original field-normalizer response estimate. Beyond them, the fixed exponent and amplitude, full field-law uniqueness, a non-Gaussian witness and complete OS/conformal covariance remain open. These are mathematical gaps, not publication or source-label questions.

## 6. Publication and preservation boundary

The starting navigation is the actual batch100 handoff, whose own tree c85b14a25938a3a588ff13c3bb5537de36a578e5 has 1222 blobs and was unchanged at the read-only main35385685 check. AGENTS and every shared root entry are unchanged. New root, research and complete own-tree comparisons against the actual final parent are required before the nonforce expected-parent update. Only this unit's declared files may differ.

Every changed file will be fetched in full at the actual resulting immutable commit and compared byte for byte before an execution receipt is written. This report does not pre-certify a future commit or readback. Historical navigation is preserved by exact reversible edits; peers remain read-only and equal in status. Mathematical programs, simulations, enumeration, symbolic/formal checkers and received helpers have not run. No external person-directed message has been sent.

