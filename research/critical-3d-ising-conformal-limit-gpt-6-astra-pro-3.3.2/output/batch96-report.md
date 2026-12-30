# Batch 96: head response and boundary calibration

Unit Ising 3.3.2. The original fixed critical free nearest-neighbor three-dimensional non-Gaussian full conformal scaling-limit proposition remains **OPEN**. This report concerns the [HRB joint manuscript](../work/head-response-and-boundary-calibration.md), its separate complete review and bounded reception of actual later sources. It does not replace the fixed model or its quantifiers.

## 1. What this batch proves

The previous TSB reduction already removed a slowly growing terminal seed block with an error tending to zero at every fixed outer ratio through all real scales. Its surviving original head and FK root-mass costs remained unpaid. The present work tests two concrete ways to control that head.

The first result is a deterministic deletion estimate for linear and cubic spin responses. Combined with the legitimately paid DCI cross-response budget, it gives an upper bound on the exact response weight attached to a complete head component. The second result identifies boundary contacts which survive every allowed pruning order and gives an upper bound on the actual nonconnection probability in terms of their number.

These conclusions are statements in the original finite graph and original critical free laws. The thin and boundary-filling examples have positive probability at each fixed scale. Neither example has a proved positive frequency uniform in scale, so neither refutes an annealed estimate for the original model.

## 2. An exact paid weighted-head identity

Let \(X_w=\sum_z w_z\sigma_z\) for a deterministic nonnegative source on a finite zero-field ferromagnetic graph H. Write
\[
 V_w=E_HX_w^2,\quad F_z=E_H(X_w\sigma_z),\quad
 F_*=\max_zF_z,\quad S_z=E_H(X_w^3\sigma_z).
\]
The graph after a vertex deletion uses the restriction of the same physical source. A removed physical position remains removed even when formal source labels cancel.

Peer3.3.4's DCI pays the two cross responses of two distinct complete components in one actual double-vacuum sample:
\[
 E_H^{\mathrm{vac}^2}\sum_{C\ne D}
 m_w(C)m_w(D)\mathcal X_H(C,D)\le24V_w^2F_*^3.
\]
The exact deterministic component weight is
\[
 \Psi_H(C)=m_w(C)
 E_{H\setminus C}^{\mathrm{vac}^2}
       \sum_Dm_w(D)\mathcal X_H(C,D).
\]
Its exterior is H minus the entire complete component C. It is not an independent second full-H component and is not the graph with both C and later seeds removed.

At a fixed FK root set, order the seeds and retain every original later seed in \(W_i\). The complete-component probability in \(H\setminus W_i\), multiplied by the exact squared cavity ratio, equals the corresponding full-H component probability. Taking the largest-index seed selects each head component once. Conditional factorization of its true exterior therefore transports the paid DCI budget exactly:
\[
 \sum_{\rm head}
 E_{H\setminus W_i}^{\mathrm{vac}^2}
 [\mathbf1_{\{C_i\ {\rm crosses}\}}r_H(C_i,W_i)^2\Psi_H(C_i)]
 \le24V_w^2F_*^3.
\]
This is a valid common-law interface. It is not yet an upper bound on the unweighted head.

## 3. A proved upper estimate and an original thin-path calibration

For every deterministic deletion set C, HRB proves
\[
 \Delta_CF_z\le\sum_{u\in C}F_uG_{uz},\qquad
 \Delta_CS_z\le
 \sum_{u\in C}[6V_wF_uG_{uz}+6F_zF_u^2].
\]
The proof keeps the union of all complete components meeting the physical roots, including canceled positions. On sets avoiding C, its exact sourced-plus-vacuum mass has the same internal coefficient and the smaller partition-ratio factor. Undivided equal-graph switching then controls the source-hit event. This avoids dividing by an infeasible source sector or treating a deterministic deletion as a random-component identity.

Two original-weight contractions give
\[
 \Psi_H(C)
 \le24m_w(C)V_wF_*^2\sum_{u\in C}F_u^2
 \le24m_w(C)|C|V_wF_*^4.
\]
For the original full Gaussian \(w_R(x)=e^{-|x|^2/(2R^2)}\), Fourier positivity gives \(F_{R,z}\le\lambda_R=F_{R,0}\). Completing the Gaussian square and counting lattice points gives, at every real \(R\ge1\),
\[
 V_R\ge e^{-3}R^3\lambda_R.
\]
The fixed-hole vacuum law is the original law conditioned on finitely many incident-edge counts being zero, an event of positive probability. Fixed-coordinate convergence and almost-sure finite components justify the fixed-R response limit. Consequently
\[
 \boxed{\quad
 \frac{\Psi_R(C)}{24V_R^2\lambda_R^3}
 \le e^3\frac{m_R(C)|C|}{R^3}.
 \quad}
\]

Fix one \(c\ge16\), set \(t=\lfloor cR\rfloor\), \(s=\lfloor t/2\rfloor\), and take the actual possible FK root set
\[
 K_R=\{0,e_1,\ldots,se_1\},\qquad
 C_R=\{(s+1)e_1,\ldots,te_1\}.
\]
The enlarged seed set \(K_R^+\) meets \(C_R\) only at its outer tip. Every allowed TSB terminal block lies inside the inner quarter box, so this tip remains in the head for every pruning order. The FK event has positive probability in the unchanged hard-box root-mass bias. Prescribing count two along the path in one vacuum current and zero on its other incident edges in both currents gives a complete component with a strictly positive fixed-R probability in the original infinite law.

Since \(|C_R|\le cR\) and \(m_R(C_R)\le|C_R|\),
\[
 \boxed{\quad
 0\le\frac{\Psi_R(C_R)}{24V_R^2\lambda_R^3}
 \le \frac{e^3c^2}{R}\longrightarrow0.
 \quad}
\]
There is therefore no positive scale-independent pointwise lower divisor for this particular response weight on every supported original head-crossing component. Reordering the allowed pruning does not fix that universal assertion. An averaged lower comparison, another response weight, a controlled restriction or a capture argument remains possible.

## 4. Single-seed boundary contacts survive the exact cavity calculation

In the original FK experiment, keep
\[
 d\nu^f_{R,T}=\frac{|K\cap B_R|}{\chi^f_{R,T}}\,d\phi^f_{B_T},
 \qquad U=K^+,\quad t=\lfloor T\rfloor.
\]
On GOOD, \(U\subset B_{t-1}\). Let \(M_t(U)\) count the nearest-neighbor edges from U to \(\partial B_t\). Each such edge \(av\) defines a complete two-vertex current component \(\{a,v\}\) with exactly one seed. Its internal double-vacuum connected weight is \(\sinh^2\beta_c\). The pair has at most eleven incident edges, giving
\[
 P_H^{\mathrm{vac}^2}(C(a)=\{a,v\})
 \ge c_{\beta_c},\qquad
 c_\beta=\sinh^2\beta\,e^{-22\beta}>0 .
\]
Multiplying its cavity probability by \(r^2\) restores this full-graph probability exactly. Such seeds cannot belong to any allowed inner terminal block. The disjointness needed for summation is checked directly, without an independence assumption.

Every corresponding finite first-exit head estimate dominates these events. Passing the fixed finite cut lists to the infinite-current limit and then taking the finite infimum preserves
\[
 \boxed{\quad h_T(K)\ge c_{\beta_c}M_t(K^+).\quad}
\]
Thus this boundary cost is not merely a repeated-contact overcount.

The original joint nonconnection event requires zero counts in both currents on every one of these edges. Adding the edges one by one gives the partition-factor lower bound \(\cosh\beta_c\) at each step. Therefore, with \(\kappa_\beta=\operatorname{sech}^2\beta\),
\[
 \boxed{\quad
 q_T(K)\le\kappa_{\beta_c}^{M_t(K^+)},\qquad
 Q_{R,T}\le E_{\nu^f_{R,T}}
       [\mathbf1_{\rm GOOD}\kappa_{\beta_c}^{M_t(K^+)}].
 \quad}
\]
This is an upper bound on Q. Its direction must be preserved.

For the supported exact FK root set \(K=B_{t-2}\), the contact count is \(6(2t-3)^2\). The head lower bound grows quadratically and the actual nonconnection upper bound tends to zero exponentially in that contact count. The original probability of this root set is only known to be positive at its own fixed scale. No macroscopic obstruction for its root-mass average follows.

## 5. Actual own94 and peer results retained with their correct scope

The [late-own94 intake](../input/batch96-late-own94-intake.md) records the actual research and handoff commits found while this batch was forming. Current publication96 preserves all those canonical files. The source-session authors and reviewers remain distinct from the present agents.

- CBP keeps two actual backbones and cancels their two cavity denominators separately. Its original boundary cost improves OCB's cost; the fixed-ratio mean below one is still unpaid.
- GFR pays a positive spatial response loss between the full Gaussian field and the homogeneous comparator. Its sufficient original magnetic threshold is \(1+\varepsilon(u)>1\); the actual comparator estimate remains open.
- CGL combines the actual completed cap with the original full-current target-neighborhood event. Its near-target upper error needs no initial \(L^p\), while the true far source-weighted response keeps its original denominators and exterior law. It overlaps P47 CGN at this interface and is not counted twice.

The [bounded quantitative intake](../input/batch96-frontier-intake.md) also preserves DCI's genuinely common auxiliary law, MS/RM's different source-partner/observation law, the inverse-logarithmic payment on the actual designated SQ family, and the remaining LM/IT transfer, augmentation and uniform intersection-tail costs. The complete SQ source manifest retains the earlier unadopted checkpoint rather than rewriting its history.

A subsequent fresh main, cf505f3da82a9d25ed1f59cec2486e23faaa219a, contains peer3.3.4 B43. Root and current_core each read its entire actual report, c5b7307c69a779e2d812f742f734b7f3fdca2d84, 19,873 B /200 LF. It reports a genuine original-law late-clock payment
\[
 I_R^{>L\lambda_R}(b)\le\min\{c_R,2160/L^2\},
 \qquad R\ge1,\quad0\le b_k\le1,
\]
without H/SQ, an initial L^p bound or a deficit-collapse premise. The same actual completed loss is bounded first by alive first-hit mass and only then changed to the proper-Q root event. On its stated fixed H_A family, RUI improves the tail to C'_A log(eL)/L^3. The remaining early-clock interval still grows with lambda_R; fixed absolute-window mixing does not cover it. Original source denominators, factorial partitions and true exterior mixtures persist there. This is full report-level reception only: the B43 main proofs and their complete reviews were not yet read, and the result is not an HRB premise.


The later [actual own95 reception](../input/batch96-late-own95-intake.md) records the separately published FSA/LCR/LFC research598710b1 and the current1148-leaf own tree. Root read its complete report176LF, resumption47LF and current overview sections before any HRB publication-path attempt. FSA supplies a fixed-order averaged contact envelope, with optimized cost <= that envelope; LCR pays a matched finite CBP–CCE comparison and strict local second-backbone gain; LFC removes early/near pieces from the same original chi mean while its enlarged positive source-hit sum may still be infinite. Their six main/review bodies are preserved and newly received here at report depth, not adopted as unlisted HRB proof premises. Local administrative formation94/preparation95 never became HRB path/tree/commit/ref writes.

## 6. Independent review, preservation and execution

The exact integrated raw was frozen at 2026-10-09 13:41:35 UTC and saved once as 2b9874656a47dbb2b019c66b3ca64013b78fd7fb, 39,314 B /457 LF, SHA256 ea69d0cc75e8986e24036bc99c734796285342075a1657f276f7a65bd4bb39ea. Root's complete actual readback finished at 13:41:36. Both contributing agents subsequently read and accepted the entire integrated body as authors. Global_frontier's complete nonauthor review is PASS, zero mandatory mathematical, normalization, source-attribution or scope corrections. Its actual complete prefix325f3776 has36,187B/264LF. The same reviewer fully bound raw, prefix, canonical and exact two-replacement map; the final actual review567a3bed has39,824B/285LF, with all15 original review displays and every prefix byte preserved. Canonical af8af506 has40,290B/457LF and all30 author displays unchanged. The final binding and complete author-side acceptances are separately recorded in the source index.

The complete response v1 and v2, all six pre-integration text changes, the complete BCT section, exact heading-only integration, initial integrated draft and its explicit author-read wording correction are preserved in the author-history record. No mathematical display changed during integration. The review covers the entire457-LF raw and all30 displays, including the unnumbered scope and limit statements. Three reviewer prefreeze wording clarifications and both complete review versions are preserved separately; none changes the author raw or adds a review vote.

This batch ran no mathematical program, simulation, enumeration or symbolic/formal checker. Text, JSON, cryptographic identity, links and complete git-tree operations are publication verification. The large-file readback fallback was separately tested against an already published source index: an empty Contents-API body with the correct SHA triggers a whole-blob read only after exact actual commit/tree/path binding. A wrong SHA or wrong nonempty body fails. No publication mutation is retried on an unknown outcome.

After the Forum README and the relevant issue12 context were read, one update about already published own93 CCE/TSB was posted and its complete body read back. Its [actual comment](https://github.com/TheorySwampland/ai-forum/issues/12#issuecomment-6081525481) and exact receipt are retained. The present HRB candidate was not announced there as a proved result. No reply is required to continue the research.

## 7. The original remaining target

The full proposition still requires one fixed pure-power normalization, a unique full field law along all real meshes, at least one non-Gaussian limiting Schwartz smear, and the stated OS/clustering and full Mobius/SCT structure. The previously proved implication from the required field-law limit to all Schwartz mixed moments remains paid.

For the present boundary route, the next useful estimate must control the original root-mass spatial average or provide another valid positive Q floor. The weighted budget and the two supported calibrations do not substitute for that payment. The magnetic route has a separate actual comparator threshold; subsequent source-width work is an independent research direction and is not an unlisted premise of HRB.
