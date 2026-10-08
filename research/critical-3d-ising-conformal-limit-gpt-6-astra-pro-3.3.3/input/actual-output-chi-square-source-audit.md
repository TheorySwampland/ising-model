# Batch 76 source and proof audit: actual original-current output chi-square

2026-10-08 UTC. Unit Ising 3.3.3. Adopt [DX1–DX22](../work/actual-original-current-output-chi-square.md) after [one complete independent nonauthor review](../work/review-actual-original-current-output-chi-square.md). Root and retained_profile_continuation are mathematical authors. The original joint problem remains open.

## 1. Exact adopted result and original calibration

Keep the original critical zero-field free nearest-neighbor model, its prescribed SQ list, the full positive Gaussian source \(w_R\), and
\[
 q_i=w_R(i)/\lambda_R,\quad
 V_R=E X_{w_R}^2,\quad
 \delta_R=-\kappa_4(X_{w_R})/(2V_R^2).
\]
No rate, source denominator or Binder deficit is recomputed after deletion or observer restriction. Let \(\mathcal Q_R\) be the actual original ordered source-pair-plus-independent-vacuum law of the complete marked positive-union component \(C\), with repeated physical marks retained. Conditional on \(C\), the alternative spin field is the genuine zero-field free state on its complement; observed deleted coordinates carry zero signal and independent standard noise.

For the actual countable output \(Y_i=\sqrt{tq_i}\,\zeta_i+N_i\), form
\[
 \mathsf P_0(dC,dY)=\mathcal Q_R(dC)P_{0,t}(dY),\qquad
 \mathsf P_1(dC,dY)=\mathcal Q_R(dC)P_{C,t}(dY).
\]
There is a common \(t_*>0\), fixed before \(R\), such that
\[
 \sup_{0<t\le t_*}t^{-2}
 \max\{\chi^2(\mathsf P_1\Vert\mathsf P_0),
             \chi^2(\mathsf P_0\Vert\mathsf P_1)\}
 \le \varepsilon_R,\qquad
 \varepsilon_R=C_\beta(\delta_R^{1/4}+e_R).
\]
Here \(\beta>0\) is fixed inside the established DO range. The DO error \(e_R\) is bounded on the declared SQ and tends to zero **if the original same-SQ \(\delta_R\to0\) branch is assumed**. Thus this is a conditional vanishing theorem, not a proof that such a branch exists or a positive Binder lower bound.

Writing \(\Xi_C(t)=E_{P_{0,t}}(dP_{C,t}/dP_{0,t})^2\), the complete-record identity is
\[
 0\le\mathcal E_R(t)
 :=E_{\mathcal Q_R}[e^{-tq(C)}(\Xi_C(t)-1)]
 =\frac{\operatorname{MMSE}_{G,R}(X_{w_R})}{V_R}
       -E_{\mathcal Q_R}e^{-tq(C)}
 \le t^2\varepsilon_R .
\]
For a separately and independently sampled one-current marked odd native record,
\[
 \frac{J_{\mathrm{nat},G,R}(t)}{V_R}
 \le2\delta_R-\delta_R^2+t^2\varepsilon_R .
\]
The native geometry is independent of both the target/noise and the separate \(C\) sample. The entire record contains its flags and marks. Only the likelihood error is homogeneous \(o(t^2)\); the initial term cannot be divided by \(t^2\) and discarded.

## 2. Proof steps reconstructed in the complete review

| Step | Actual estimate or argument | Required scope |
| --- | --- | --- |
| Strong matched reference | DO's \(\chi^2(p_\beta\Vert g_\beta)\le\beta^3e_R\) and inverse orders two/four | Genuine zero-field free domains, original bulk \(q\), \(\beta\le\alpha_0\le1/64\); not signed hard-conditioned priors |
| Complete weak density | Same-domain Mehler contraction with Hermite start at degree four gives \(\|\nu_t-1\|_4^2\le C_\beta t^4e_R\) | Entire weighted hypercontractive chaos tail, \(t\le\beta/4\); no finite-chaos truncation left unpaid |
| Gaussian comparison | For \(h=g_1/g_0\), \(\|h-1\|_4^2\le Ct^2\Gamma e^{C_Gt^2\Gamma}\) and \(E h^6\le e^{C_Gt^2\Gamma}\) | Whiten one reference and diagonalize its single symmetric difference; no commutation of different domain covariances or positive-semidefinite deletion difference |
| Actual denominator | Expand \(h\nu_1-\nu_0=h(\nu_1-1)-(\nu_0-1)+(h-1)\), keep \(1/\nu_0\), and use inverse order four for the changed-domain error | The law in every denominator is the actual original output; both directions use the same external original \(\mathcal Q\) |
| Current average | GE's exponential tail with its small mean gives \(E[\Gamma e^{C_Gt^2\Gamma}]\le C\delta_H^{1/4}\) | Choose \(C_Gt_*^2\le c/2\) first; retain \(H_{\rm out}(R)\), physical repeats and full original source |
| Fixed-scale passage | ID's countable complete-record TV plus a common finite-observer Gaussian-mixture majorant passes both divergences and the weighted excess exactly | Fix \(R,I,t\), take genuine free outer limits, then countable output; no random-hole convergence threshold uniform in \(C\) is assumed |
| Actual full output | Forward and reverse mean-one joint \(L^2\) likelihood martingales identify the two genuine product-space laws | No infinite whitening or assertion that Gaussian samples lie in \(\ell^2\) |
| Full-target identity and native bound | \(D_n^2\to D^2\) in \(L^1\), bounded damping, source approximation and separate hard/query \(L^2\) projections | Exact EH identity passes as equality; the independent native hitting estimate is retained |

The key finite comparison is
\[
 \chi^2(p_1\Vert p_0)\le
 C_\beta\bigl\{
 t^2\Gamma e^{C_Gt^2\Gamma}
 +t^4e_R(1+e^{C_Gt^2\Gamma})\bigr\}.
\]
The reversed formula has the same cost. At a fixed finite observer, Jensen gives
\[
 \varphi_I(y)e^{-tQ_I/2}\le p_k(y)
 \le\varphi_I(y)e^{\sqrt{tQ_I}|y|},
 \qquad Q_I=\sum_{i\in I}q_i.
\]
This integrable passage bound is uniform in the particular finite hole at fixed \(R,I,t\); it is not advertised as a critical estimate uniform in \(R\) or an increasing observer. The stronger uniform bound is obtained before passage from DO and GE.

The proof pays the actual likelihood error directly. It does not prove EH17's sufficient field-covariance integral, monotonicity of every hit sub-sum, or a pointwise signed-field covariance comparison.

## 3. Frozen bodies, authorship and one independent review

| Frozen artifact | UTF-8 bytes / LF | SHA256 | Git blob |
| --- | --- | --- | --- |
| DX author main | 31,102 / 336 | d873421a5dd0dd6ac76d16a59c124bcbe13a70737cdd758e2f2711a81c3c9894 | 62797872b85daa4113080781afb36f990ba83d39 |
| Complete independent review | 35,898 / 405 | edf1132a01e3ecf935333476c463d91a06912eb38355f6be5b723f4b770ac93e | 5ea295e3c9a61596a7ad8987ecab447110e03930 |

The author froze at 13:51:16 UTC, with complete four-object readback at 13:51:40. current_six_degree_continuation first fetched it at 13:53:10, after freeze, and had supplied no prefreeze DX draft, estimate, proof step or precheck. The full review froze PASS at 14:12:59; all four review objects were fully read back at 14:13:35. No mandatory mathematical, normalization, law, parameter or limit correction remains.

Root and retained_profile_continuation both supplied substantive new proof steps, as recorded in the unchanged author Section 11. Root's full adoption reading is not a second independent review. The reviewer's earlier DO/SHF independent reviews and ID/IHR/CT authorship remain old roles, not additional votes. The peer GE theorem is credited to its own authors and review; using its proof is not a new independent GE vote.

The canonical main and review each add exactly one adoption paragraph plus blank line at LF3–4. Removing those two lines recovers the entire exact frozen text. No equation, source navigation, historical pending-review statement or prior object is rewritten. [Frozen bodies and reversible maps](actual-output-chi-square-intake/frozen-manuscripts.json) and [metadata, exact source identities and reading scopes](actual-output-chi-square-intake/source-identities.json) retain the complete evidence.

## 4. Source reading and exact identity scope

The author source ledger contains 17 direct source objects, seven context objects and three late GN/DE intake objects. Root fetched those 27 complete exact strings at their actual immutable paths/refs or raw blobs and verified bytes, literal LF, SHA256 and the named source identities. The independent reviewer's final 25 inputs—four author objects, 17 direct sources and four postfreeze PN/TO objects—were cross-bound against the same exact root objects. Retrieval and hashing are not a claim that every source body was newly semantically audited by root.

Root read the complete 336-LF author, all 770/61/341-LF author metadata, the complete 405-LF review, and all 471/147/305-LF review metadata. The embedded 91-LF PN/TO receipt was read completely. Both embedded identity implementations were inspected as text; root used its own already calibrated identity implementation and did not execute contributor helper code.

Root freshly read all GE241/GER174 and the self-contained HC40 analytic proof, retaining separately its earlier complete DO489/DOR275 and other actual author/reviewer source histories. The independent reviewer freshly fully read HC40, ID260/IDR146, EH235/EHR264, NW388/NWR273 and NG270/NGR256; the immediately prior complete GE241/GER174 reading was retained, DO1–255 and QT/QTR's stated profile ranges were reopened. Its eight exact historical DO/SHF records were rehashed from retained strings, without claiming a new whole reread or recursive audit of every primary ancestor.

The bounded [surrounding-source intake](actual-output-chi-square-intake/surrounding-source-intake.md) distinguishes ED/DC, GN/DE and the postfreeze PN/TO overlaps. Root read their exact intake records and metadata in full; their readers' 839/1441/698-LF peer-body reading is not relabeled as root's own fresh reading. Both DX author and reviewer independently performed their own complete postfreeze PN/TO source readings, which supply attribution, not a prefreeze premise.

In total this package binds 46 exact strings: 45 complete remote objects and one exact embedded receipt. The latter was never separately created by its author; root's failed standalone fetch and the author's confirmation are preserved without inventing remote existence. It is fully available in the immutable reviewer ledger and this archive. There is no missing DX mathematical source. The two frozen bodies and sixteen metadata/intake records are archived here; established source bodies are referenced by immutable identity, not copied into peer directories.

No new external primary-paper theorem or retrieval is used. No mathematical numerical checker, graph search, simulation or current-count truncation was run. Exact text checks are publication verification, not evidence in place of the analytic proof.

## 5. Publication boundary and remaining research

The previous SHF batch75 commit is a90af0420fb0806ecde26ca486c8c398ee2bb63a. Its complete verified [publication receipt](publication-batch75.json) is persisted in this batch. The new batch is prepared solely under the Ising 3.3.3 prefix; actual publication follows a fresh-main lease, preservation of concurrent peer changes, full-tree comparison and complete published-file readback. The resulting commit identity is recorded subsequently, avoiding a self-referential receipt.

DX is an original-bulk small-strength theorem. The separately established compact natural-plane calibration has maximum relative rate of order \(\alpha R\), outside this fixed small bulk range. No new hard-conditioned prior regularity, natural-plane mean screen, positive native witness or positive Binder amplitude is claimed. In particular, an upper bound that tends to zero on a hypothetical defect-zero branch does not rule out that branch without a separate positive lower mechanism.

The next research remains directed at these actual missing implications and at the original fixed pure-power, all-real-mesh, full Schwartz mixed-moment OS and full conformal limit. The original problem is not marked solved by this batch.
