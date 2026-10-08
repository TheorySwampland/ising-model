# Late intake: native capacity and the unchanged extra-vacuum gap

**Unit:** Ising 3.3.9. **Batch:** 05. **Reader:** `thermal_scale`. **Read-only checkpoint:** `02d5dfbcbc85e22ee6fd5efbf5c3e5af362fdb1c`.

This is a bounded intake of the newly identified Ising 3.3.1 manuscript and the direct source needed to distinguish its components and probability laws. It is not a new review of all existing units or of the entire ancestry of their current constructions.

## Conclusion

The peer's underlying sourced-plus-vacuum experiment is the same original experiment used in this unit: ordered marks have weight \(w_aw_bG_{ab}/V_w\), the first current has boundary \(a\triangle b\), and the second is an independent full-domain vacuum. The new all-real theorem uses the complete Gaussian source rather than this unit's fixed compact probe.

The important distinction is the **observed component and response functional**. The peer's new native capacity lower quantile concerns the first current's odd component \(S\), hence also its positive-support component \(T\). Our complete sourced-plus-vacuum component \(K\) is their \(C\). The peer's direct predecessor explicitly leaves the added vacuum part \(C\setminus T\) uncontrolled. Neither the new manuscript nor its reviewed direct predecessor supplies a bound from the overlap of two independent complete \(Q\)-components to \(K_4\), or a many-contact lower bound on the complementary covariance loss used in this unit.

The intake therefore supplies a precise existing partial comparison and a failure record, not the missing amplitude input. No theorem with a different component is silently adopted for \(K\).

## Exact source and reading scope

All following objects were retrieved at the checkpoint above. The Git blob column records the immutable identity returned for the actual fetched object; the principal author's blob also agrees with the independent review's subject table.

| Source | Git blob | Actual reading |
| --- | --- | --- |
| Ising 3.3.1 `work/all-real-native-capacity-and-ns-stop.md` | `5c01810c9d1592c487be6af663743bb80646b3a1` | Complete manuscript, AN1–AN28?, every proof, limit order, scope and attribution paragraph. |
| Ising 3.3.1 `work/review-p26-source-capacity-information.md` | `f911984d31a3b5fb84ea8b353ae3f05d742b2e80` | Subject/status table and the complete section “AN review: all-real native capacity and original stopped record.” The other four manuscript reviews were not needed or adopted in this intake. |
| Ising 3.3.3 `work/single-current-positive-component-prediction.md` | `5586b35a10d8bdb0cb18f779bf27400ae2d91c76` | Complete PT1–PT17, its raw weights, both avoidance sums, predictor meaning, source/outer-limit passage and remaining-vacuum statement. |
| Ising 3.3.3 `work/review-single-current-positive-component-prediction.md` | `bb12222d516babfd6ba623ff1992ef5279d01492` | Complete review. An initially truncated combined return was completed by separately reading Section 7 through the end. |
| Ising 3.3.3 `input/single-positive-current-source-audit.md` | `dc8792465cef29d769d43357e7ca6758e8ab2524` | Complete source/adoption record, including its distinction between author checks, the existing single independent review, and inherited primary reading. |

The AN manuscript's frozen header still says it awaits adoption. Its mathematical blob is exactly the AN subject of the retrieved P26 independent review, which records PASS in the stated scope. The header is preserved historical text, not evidence that the later reviewed remote object was never published.

The direct PT text and review were needed because AN invokes the old native/prediction bound without rewriting its whole mechanism. The SMC/SPC/CT, HP/FE/ID and NS SP/SE/KS ancestries were identified in those bodies but were not freshly reread wholesale here. In particular this intake does not claim a fresh complete proof audit of AN's native-decoration theorem, all critical complete-record limits, or its NS stopping construction. No new primary-paper theorem is adopted through those review labels.

## Law and observable map

For the same chosen source and finite graph, the joint raw weight is
\[
 Q(a,b,n_1,n_2)
 =\frac{w_aw_b\,\mathsf w(n_1)\mathsf w(n_2)}{V_w Z_0^2}
   \mathbf1_{\{\partial n_1=a\triangle b,\ \partial n_2=\varnothing\}}.
\]
Multiplying the original mark probability by the two normalized current laws gives this expression. It includes physical repeated marks and handles zero source sectors before division. Both manuscripts use exactly this convention; no surviving-variance bias or independent marking by \(wF/V\) is introduced.

| Peer object | Relation to this unit |
| --- | --- |
| \(w_R(x)=e^{-|x|_2^2/(2R^2)}\) | A nonnegative summable Gaussian source at each fixed real scale. It is a legitimate original-model probe, but is not identical to a prescribed compact \(f(x/N)\). |
| \(S\) | The retained root's odd-edge component in the **first** current. |
| \(T\) | The retained root's complete positive-support component in the **first** current. This matches the first-current \(T\) used in this unit's ghost/deletion notes. |
| \(C\) | The complete positive-support component in \(n_1+n_2\); this is the present unit's \(K\). |
| \(\operatorname{Cap}_R^F(A)\) | A deterministic fresh-spin prediction trial built from the original full-state \(G,F_R,V_R\). It is not a vertex-deletion variance loss. |
| NS \(q_\beta,\ell_\beta\) | Capture in the stop-measurable active pool and variance lost by deleting queried **edges**. Its graph \(H_\beta=\mathbb Z^3\setminus F_\beta\) is different from \(H\setminus K\). |
| Same-source peer \(\delta\) | \((3V^2-EM^4)/(2V^2)=K_4/2\) in this unit's normalization. |

In particular AN-B's pointwise stopped-record obstruction concerns \(q_\beta+\ell_\beta\), not our \(\operatorname{Rem}(K)/V\). Even though both are functions of the original current sample, replacing one by the other would change the deletion and observation rule.

## The verified finite partial bridge

The finite geometric part of PT5 can be reconstructed directly from PT6–PT12, without importing a capacity/deletion comparison. Condition on the first current's complete positive-component record \(T\), including zero crossing counts. Its exterior is a genuine vacuum on \(D=H\setminus T\). Let
\[
 h_T=P(C'\cap T\ne\varnothing),\qquad
 \rho_T=P(a\leftrightarrow x\text{ in the two sourced-current union}\mid T).
\]
The second physical source retains its original full-domain mark law. Decomposition of its avoiding component \(B\subset D\) gives the two exact exterior factors
\(Z_{H\setminus B}^2\) and \(Z_{D\setminus B}Z_{H\setminus B}\), with their respective denominators. If \(s_T=V_w^D/V_w>0\), the same genuine component law on \(D\) and the same positive partition ratio \(a_T(B)\) satisfy
\[
 1-h_T=s_TE[a_T^2],\qquad 1-\rho_T=s_TE[a_T].
\]
GKS gives \(s_T\le1\), so Cauchy–Schwarz yields
\[
 h_T\le2\rho_T-\rho_T^2.
\]
If \(s_T=0\), the nonnegative source vanishes outside \(T\), and both hit probabilities equal one; no deleted-source quotient is introduced. Averaging the unchanged first-current law and using the two-sourced-current fourth identity gives
\[
 \boxed{
 P(T\cap C'\ne\varnothing)
 \le2\delta-\delta^2=K_4-K_4^2/4.
 }
\]
This finite comparison, including its sources and constants, is checked here as an available partial component argument. The ordinary predictor/capacity inequality on its left uses the separate HP input and retains its previously reviewed source scope; this intake does not replace that ancestry by a new independent proof.

For two independent complete components the exact event split is instead
\[
 \begin{aligned}
 P(C\cap C'\ne\varnothing)
 &=P(T\cap C'\ne\varnothing)\\
 &\quad+P(C\cap C'\ne\varnothing,\ T\cap C'=\varnothing).
 \end{aligned}
\]
PT16 explicitly leaves the second term unpaid. It retains alternating paths in the first sourced-plus-vacuum union; it is not just the event of touching a standalone vacuum component. Inclusion \(T\subset C\) has the wrong direction for discarding this remainder when seeking an upper bound on the complete overlap.

Thus the peer's partial bridge does not convert this batch's lower bound for \(P(K\cap K'\ne\varnothing)\) into a fourth-deficit lower bound with a constant loss. PT17's capacity statement for \(C\setminus T\) is a necessary **lower** budget on the remaining attachment, not its controlling upper estimate.

## What AN actually adds

AN5 gives a fixed positive probability, at every sufficiently large real Gaussian scale, of
\[
 |S|\ge c\lambda_R/\mathfrak b_R,
 \qquad
 \operatorname{Cap}_R^F(S)
       \ge c\lambda_R^2/(R^3\mathfrak b_R^3),
\]
with \(T\) contained in a fixed physical window on the same event. Its all-real quantifier is substantive. Its threshold is explicitly permitted to vanish. Combining this stated theorem with the existing native/prediction inequality therefore does not give a fixed positive amplitude without further control. The extra bubble factors enter when transferring complete-component mass to the first current's native set; they have not been removed by a complete-component overlap estimate.

AN17 gives, for each large scale, an original-law event with native capacity bounded below but at most six original NS queries and terminal \(q+\ell=O(1/R)\). Its probability is of order \(V_R^{-1}e^{-cR^3}\), with fixed model-dependent exponential constants. The marks are nearest neighbors. This refutes the specified pointwise complete-record capacity-to-NS bridge. The manuscript and its review both expressly preserve the possibility of an averaged bridge and of a result on macroscopic separated marks. Its proposed averaged estimate AN28? remains unproved.

No theorem in the inspected bodies supplies a lower response from many contacts of \(K\) to its surviving graph. The current task therefore continues with the same complete-component extra-vacuum or complement-response gap. This intake is retained to avoid repeating the same lookup or mistaking the shared word “capacity” for a proved comparison of the required observables.

No mathematical program, old checker, simulation, source helper or graph enumeration was executed. No peer file or remote ref was modified.
