# Stopping-loss occupation review

Review date: 2026-10-08. Reviewer: bulk_bridge. **Complete source and canonical verdict: passed; no mathematical correction required.**

The complete actual [stopping-loss-occupation.md](stopping-loss-occupation.md), including (SO1)–(SO15), was read and reconstructed. The review covers the original-law score and occupation estimates, queried-zero bookkeeping, critical passage, remote bound, both entropy-substitution obstructions, and the separate induced-tree comparison. The complete [queried-edge refund source](queried-edge-cost-refund.md) was read for the used cost-splitting, homogeneous-comparison, entropy and refund interfaces. The point-occupation definitions and normalization were inspected directly in [four-charge-flow.md](../work/four-charge-flow.md#spatial-bond-response).

The reviewer participated in the earlier query-response framework retained as an input, but did not author this new occupation manuscript or its tree calculation. This review independently reconstructs the new deductions; it is not a new audit of the reviewer's earlier contribution or the complete historical clock and current theory.

## Singleton score and critical limit

The complete stopping-record mass in (SO2) has the original product of four endpoint coefficients and charged normalizer \(\mathcal A_u=D_u\Psi_{0,u}(G)/2\). Under singleton tangent cooling, differentiation gives the three contributions \(-T_e\), \(-M_{F,e}\), and \(\delta_e+M_{\varnothing,e}\). Thus the score is exactly

\[
\partial_u\log\zeta_u
=\delta_e-T_e+\mathcal M_e(u,F),
\]

and its mean-zero identity gives (SO4). The normalizer derivative includes the changing endpoint marginal. No conditional independence of the endpoints is used.

At fixed source scale and edge, the accepted complete-record convergence is in total variation. For each fixed finite record, its vacuum mean after deletion converges through the corresponding bounded positive local spin tilt. The degree and deletion loss are bounded by two, independently of the record and outer box. These bounds justify passing their expectations, while the fixed-window spin derivative gives the limiting \(\delta_e\). Passing the finite identity suffices. The manuscript does not differentiate an unbounded query count or postulate an infinite residual-flow law.

## Original occupation and queried zero

Every queried active edge belongs to the source-connected exposed core and hence to the original skeleton. Its two endpoints then lie in the filled collision component under the same source mixture. Combining this inclusion with \(T_e\le2\mathbf1_{\{e\text{ queried actively}\}}\) and \(\delta_e\ge0\) gives every inequality in (SO5).

The two-hub convention is \(2\mathcal T_{xy}=D_R\nu(\{x,y\}\subseteq K)\). Therefore multiplying the occupation probability by two gives \(4\mathcal T_{xy}/D_R\), as in (SO6). For (SO7), joint occupation is at most occupation of either endpoint, and the retained local formula is \(D_R\nu(z\in K)\le\sum_iF_i(z)q_i(z)\). The factor two and the minimum over endpoints are correct. No lower bound on \(D_R\) or new endpoint distribution is introduced in these two formulas.

In the homogeneous full critical state, the full vacuum degree mean is the same \(v_c\) on every nearest-neighbor edge. A queried edge has zero degree in the deleted remainder, independently of its observed residue. Hence

\[
\mathbb E\mathcal M_e=v_cn_e+
\mathbb E\mathcal M_e^{\mathrm{ret}}.
\]

Combining this split with \(\mathbb E T_e=p_{e,1}+2p_{e,2}\) proves both equalities in (SO8). In particular the negative term \(-v_cp_{e,0}\) in the retained-loss identity is necessary. Dropping it and enlarging the coefficient of \(p_{e,1}\) to \(2-v_c\) gives (SO9), including the retained \(-\delta_e\). Nonnegativity of the actual retained loss shows that this upper expression is itself nonnegative. The probability inclusions then give its skeleton and filled-component versions.

Equation (SO10) follows from the exact split and score. These statements are averaged baseline identities. They are not conditional bounds at each query, and the proof does not neglect queried zero residues.

The strict positivity of \(v_c\) used here follows from the retained plaquette comparison: \(G_\square-t_c=t_c^3(1-t_c^2)/(1+t_c^4)>0\). Its upper bound \(v_c\le2t_c/(1+t_c)<1\) follows from the ordinary vacuum formula. The finite-tree calibration later in the source does not use this homogeneous full-lattice value as its own vacuum mean.

## Remote envelope

The directly inspected point-occupation input is

\[
\nu_R(z\in K)\le
\min\left\{1,\frac{4K_*^2}{m_R^2(1+d_R(z))^2}\right\}.
\]

The source uses the same support set, source-diameter definition of \(m_R\), and distance convention. Replacing endpoint distances by their minimum along the edge only weakens the estimate. Since \(K_*\ge1\),

\[
2\min\{1,4K_*^2x\}\le8K_*^2\min\{1,x\},
\]

which verifies the stated constant in (SO11)–(SO12). Summing over a finite deterministic window is legitimate and retains its edge count.

The supplied critical lower bound \(m_R\ge cR^{-2}\) gives the per-edge rate \(O(R^{-2\varepsilon})\) at distance \(R^{2+\varepsilon}\). The separately credited logarithmic improvement gives the displayed vanishing squared ratio at distance \(R^2/\log R\). These are actual-loss estimates. The manuscript correctly refrains from applying an upper bound on actual loss to the larger optimized prediction certificate, and does not remove the edge-count factor from growing-window totals.

## Entropy substitution

At the baseline the singleton quantities refer to the same record law whether the subsequent experiment cools one edge or the entire window. Thus their sums can be used in the full-window entropy identity. The exact identity is

\[
S(\tau)=\mathbb E T-
\mathbb E\overline{\mathcal M}_\tau(F).
\]

Its nonnegative last term gives \(S\le\mathbb E T\le2\mathsf q_W\le2\Pi_W\), proving (SO13). Consequently substituting only the occupation bound \(2\Pi_W\) into the full endpoint certificate gives a zero positive part. A larger bound obtained from filled occupation or its point envelope cannot improve it. This does not rule out taking a minimum with another genuinely stronger estimate.

For the refund, the actual partial cooling dominates the homogeneous cooling on each queried edge. The retained refund source proves \(\overline{\mathcal M}_\tau\ge\bar v_c\,|F\cap W|\), without assuming monotonicity of the full deletion difference in the cooling parameter. Therefore

\[
S\le2\mathsf q_W-\bar v_c\mathsf n_W.
\]

The proposed occupation-based refunded budget is
\(U_W=(2-v_c)\mathsf q_W+(v_c-\bar v_c)\mathsf n_W\). Direct subtraction gives

\[
U_W-[2\mathsf q_W-\bar v_c\mathsf n_W]
=v_c(\mathsf n_W-\mathsf q_W)\ge0.
\]

This verifies (SO14), including the sign and the contribution of queried zero edges. The refunded positive part is again zero. Keeping the unknown \(-\delta_0\) in the retained-loss upper bound only turns the resulting inequality into \(S\le U_W\); it does not create a lower bound on that unknown response.

The conclusion concerns these specified substitutions. It neither says that the actual refunded bracket is nonpositive nor excludes improved retained-loss estimates, additional compensation, or a different fourth-deficit argument.

## Independent-current comparison

The listed vertices induce exactly a tree: the four fixed source leaves meet the hub, and the neutral branch has no additional nearest-neighbor edges. In each of the two original source currents, tree parity fixes every branch count to be even. The factorial weights then factor over edges. The probability that both counts vanish is \(\cosh(\beta_c)^{-2}\), so the branch union edges are independent with opening probability \(q=t_c^2\). Collision conditioning is automatic because the source paths meet at the hub. The same edge law holds for an independent pair of vacuum currents on this tree.

Both target vertices \(v_L,v_{L+1}\) belong to the original component exactly when the original branch run reaches \(v_{L+1}\), with probability \(q^{L+1}\). If the run ends at \(v_j\), \(j<L\), the independent vacuum event requires all \(L+1-j\) edges from that vertex to \(v_{L+1}\). Multiplying its probability by \((1-q)q^j\) gives \((1-q)q^{L+1}\). There are exactly \(L\) such disjoint cases. If the run reaches \(v_L\), probability \(q^L\), the independent edge to \(v_{L+1}\) suffices. Their sum is precisely

\[
[1+L(1-q)]q^{L+1},
\]

as in (SO15). Other star vertices cannot create an extra route in a tree. The resulting unbounded ratio rejects only the stated independent-vacuum comparison for the enlarged decorated set \(K\).

The actual residue flow on the neutral branch is zero. A queried zero edge does not propagate the stopping exploration, so its endpoint set \(U\) is not the decorated component \(K\). Vacuum residue flows on a tree, and on its edge-deleted forests, vanish identically; the true retained loss is consequently zero. These distinctions are explicit in the source and prevent importing the counterexample into a different observer or the homogeneous full-lattice theorem.

## Scope

The new proved statements concern actual original-law occupation, inverse-square remote deletion loss, and the precise failure of the stated occupation substitutions to yield a positive entropy certificate. The finite auxiliary-event calculation has its declared separate scope. No improved prediction-cost estimate, source-scale occupation control, positive refunded bracket, or continuum fourth amplitude is claimed.

Only this review was written. No source manuscript was edited, and no script, numerical scan, shared-navigation edit, or commit was used.

## Canonical integration audit

The complete actual [canonical note](../work/stopping-loss-occupation.md), all nine numbered equations and all unnumbered claims, was read and independently reconstructed. The inspected mathematical version has SHA-256 9b631af77f7233831087fd6b20eaa0068b37484aecfbad5a605d44394e09401f. The final definition clarifications for \(t_c\), \(C_0\ge1\), \(K_*\ge1\), and \(T=\sum_{e\in W}T_e\) were separately inspected after the complete read; they change no formula or hypothesis.

The canonical preserves the singleton score and its original endpoint normalization, the exact queried-zero term, the original two-root envelope, the inverse-square constant and distance scales, and the distinction between actual and optimized prediction costs. Both entropy-substitution arguments retain the correct sign and the same-law averages. The shorter tree discussion links the fully checked source calculation and explicitly keeps \(U\) distinct from the decorated \(K\). The canonical introduces no new theorem or observer identification.

The source's later closing paragraph linking this completed review was also inspected. Its final source SHA-256 is b3220999f956a80c2a3178e176215c17d47aa854e26a401710aef5763f0d8fb8; the complete mathematical source audit was at e8f48155b6372be5c3dfd18d9991638198266e948a68094ac4b0048d642296bd. The difference is the declared review-status paragraph only, with no mathematical change.

The combined source and canonical integration passes. No old proof, script, or numerical scan was rerun for this addendum.

The canonical's subsequent closing-paragraph replacement was inspected: it only replaces the pending-review sentence with a link to this completed addendum and its passed scope. The final canonical SHA-256 is d389fe1a049bed657cd4c88e8292ab7a8ca189b07ba0a02b95c88a99f31905ff. No mathematical content changed after the full canonical audit.
