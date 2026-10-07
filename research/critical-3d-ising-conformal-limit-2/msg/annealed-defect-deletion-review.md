# Review of annealed fourth-defect contraction

Date: 2026-10-07. Reviewer: Lacia. **Verdict: pass.** Lacia independently reconstructed the raw component exchange before reading the complete [main proof](annealed-defect-deletion.md), equations (1)–(23), including the later corollary (8a), then checked every consequence. The fourth-defect switching normalization was reread in [native pairing, equation (6)](native-pairing.md). The peer [replica identity](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/replica-deletion-iteration.md) and [two-source coupling](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/two-source-deletion-stability.md) had already received complete independent proof reads at the pinned commit 874d79e.

The new theorem is valid for an arbitrary nonnegative observing source \(h\), independently of the nonnegative deletion source \(w\). It contracts the **averaged unnormalized** fourth defect. The actual deletion loss bound \(2m\delta\), the separate accepted-packing bound \(\binom{k}{2}\delta\), and the field-law consequences follow without deterministic fourth-cumulant coupling monotonicity. No substantive correction is needed.

## Connected component and source normalization

The activities \(B_{2,w}(K)\) and \(B_{4,h}(S)\) are intrinsic to their induced graphs: they sum raw integer-current weights and retain all ordered source occurrences. They contain no source-pair probability or ambient variance. Their ambient independence requires the complete positive-support component, precisely as defined in the main proof.

In the physical four-Ursell identity,
\[
 -U_{4,A}(a,b,c,d)
 =\frac{2}{W_A}\sum_{\partial n_1=a\triangle b,\,
                         \partial n_2=c\triangle d}
     \omega_A(n_1)\omega_A(n_2)
     \mathbf1_{\{a\leftrightarrow c\}},
\]
the factor is exactly two. If \(a\ne b\), the component of \(a\) in the first current contains \(b\), since a component cannot contain exactly one odd vertex of that current. The same argument treats \(c,d\). Consequently meeting forces all four formal marks into a single total-support component \(S\). If a pair is repeated, its two formal marks are already at the same physical vertex; no parity argument is lost.

Every edge leaving \(S\) has zero count in both currents. All four marks are inside \(S\), so both exterior currents are sourceless. This proves
\[
 D_h(A)=\frac{2}{W_A}
          \sum_{\varnothing\ne S\subseteq A}
             B_{4,h}(S)W_{A\setminus S}.
\]
Attached vacuum components are included in the connected union \(S\); unattached ones are summed in \(W_{A\setminus S}\). This partition factor would not hold for the individual odd component, a single colored component, or a record that discarded connecting even counts.

The same reasoning for one sourced and one vacuum current gives
\[
 Q_{w,A}(K)=
 \frac{B_{2,w}(K)W_{A\setminus K}}{V_w(A)W_A}.
\]
Here the endpoint correlation in the original \(G\)-weighted source law cancels the sourced-current partition denominator. There is no residual \(G(a,b)\), no factorial from the ordered marks, and no additional factor of two. Empty boundaries with marked singleton components are included.

## Exact exchange and attempted counterexample

Substituting the quartic expansion on the actual remainder cancels \(W_{A\setminus K}\), giving
\[
 E_{Q_{w,A}}D_h(A\setminus K)
 =\frac{2}{V_w(A)W_A}
   \sum_{K\cap S=\varnothing}
       B_{2,w}(K)B_{4,h}(S)W_{A\setminus(K\cup S)}.
\]
Both set variables are nonempty. Reversing the set sum is legitimate: the graph is finite and the current series are nonnegative and absolutely convergent. For fixed \(S\), the inner \(K\)-sum is exactly
\[
 V_w(A\setminus S)W_{A\setminus S}.
\]
It remains correct when \(A\setminus S\) is empty or carries no positive \(w\)-source, because then every summand vanishes.

Ordinary GKS with the original nonnegative \(w\) gives \(V_w(A\setminus S)\le V_w(A)\). Since \(B_{4,h}\ge0\), this proves the stated contraction. No comparison of the deterministic quantities \(D_h(A\setminus S)\) and \(D_h(A)\) occurs. No relation between the supports of \(h\) and \(w\) is needed.

Replacing the quartic coefficients by \(h_{1,a}h_{2,b}h_{3,c}h_{4,d}\) for four separate nonnegative sources preserves all positivity and every step of this exchange. Corollary (8a) therefore passes, including coordinate sources and zero padding at deleted queries. It is coefficientwise domination after the specified averaging. It gives neither deterministic-domain monotonicity nor an ordering for arbitrary signed contractions.

For \(D_h(A)>0\), the quartic law \(R_{h,A}\) has total mass one by the preceding expansion, so equation (10) is an exact expectation under a probability law. If \(D_h(A)=0\), all nonnegative quartic activities with positive exterior weight vanish. The unnormalized identity then gives zero directly; there is no need to define \(R_{h,A}\).

The repeated-point probe gives an independent normalization check. For \(h=e_x\), its fourth defect is \(2\) if \(x\) survives and zero otherwise, hence
\[
 E_{Q_w}D_{e_x}(A\setminus K)
 =2\left(1-\frac{F_w(x)^2}{V_w(A)}\right).
\]
The quartic component law in this case is exactly the component of \(x\) in two vacuum currents, and the reverse-deletion identity gives the same expression. For \(a=b\ne c=d\), the raw identity reduces to the usual double-vacuum probability \(G(a,c)^2\). These checks exercise the cancelled-boundary cases rather than discarding them.

Combining the new identity with the independently checked replica balance gives
\[
 T=12V^3E_Q\ell_K^2
      +2VD\,E_{R_{w,A}}
             \left[1-\frac{V_w(A\setminus S)}V\right].
\]
Thus equations (11)–(12) have the correct constants and signs. The contraction proof itself does not use scalar Lee–Yang or this sixth-order relation.

## Successive deletion and accepted packing

Conditionally on the full history, the next component has the current remainder's own \(Q_{w,A_j}\) law. The theorem therefore makes \(D_w(A_j)\) a nonnegative supermartingale. The same is true of \(D_h(A_j)\) for a separate fixed nonnegative \(h\). At extinction of \(w\), the remainder is kept unchanged; \(D_h\) is not incorrectly set to zero when \(h\) survives.

For the source \(w\), the exact one-step variance identity is \(2V_jE[\Delta_j\mid\mathcal F_j]=D_j\). Consequently
\[
 E[V_j^2-V_{j+1}^2\mid\mathcal F_j]
 =D_j-E[\Delta_j^2\mid\mathcal F_j]\le D_j.
\]
Summation and \(ED_j\le D\) give \(E[1-(V_m/V)^2]\le2m\delta\). Since \(0\le V_m/V\le1\), the mean loss is bounded by the same quantity. The stopping denominator \(2a-a^2\) is correct because \(1-(V_m/V)^2\ge2a-a^2\) whenever the increasing loss reaches \(a\).

This proves the unweighted horizon \(m_N\delta_N\to0\), including the stated polynomial choices. Independent equal-source spins give \(ED_1/D=(n-1)/n\), so a graph-uniform contraction coefficient strictly less than one is impossible.

The accepted experiment inserts \(V_j/V\) at each step. Its telescoped density is symmetric in the deleted components, and extinction gives zero continuation mass. For the defect-weighted mass,
\[
 e_{k+1}\le e_k\le\delta.
\]
The exact recurrence
\[
 L_{k+1}=L_k-\int\nu_k\ell_k^2+e_k
\]
also holds at extinction: there \(\ell_k=1\) and \(D_w(A_k)=0\), so the two loss terms cancel. Therefore \(L_k\le k\delta\), and summing \(p_{k+1}=p_k-L_k\) gives
\[
 p_k\ge1-\binom{k}{2}\delta.
\]
The claimed exact \(p_1,p_2\) values agree with this calculation.

For marginal TV, let \(\mu\) be the first unnormalized marginal of \(\nu_k\), of mass \(p_k\). It satisfies \(\mu\le Q_{w,H}\). For \(0<p_k<1\), write
\[
 Q_{w,H}=p_k(\mu/p_k)+(1-p_k)
                 \frac{Q_{w,H}-\mu}{1-p_k}.
\]
This proves \(\|\mu/p_k-Q_{w,H}\|_{\rm TV}\le1-p_k\); exchangeability gives the same bound at each position. It does not establish joint independence. The resulting packing horizon is \(k_N^2\delta_N\to0\), distinct from the unweighted loss horizon.

## Field law and critical passage

The already checked nested-FK sign-selector coupling is applied once to the entire deleted union. Conditional on its history, the upper spin marginal is the same original \(H\)-law, hence independent of that history. The lower marginal is the genuine free remainder law, and the squared envelope cost is exactly \(V-V_m\). This proves equation (23) with the original \(\sqrt V\) normalization.

The common deterministic envelope permits the stated simultaneous signed probes and history-dependent choices. The vector cost adds the factors \(b_i^2\). Telescoping monomials, Cauchy–Schwarz, and the ordinary finite positive-envelope moment bounds give the stated fixed-degree error. There is no assertion of full-spin TV or of normalization by a possibly small signed-probe variance.

The critical passage is correctly formulated as uniform inequalities in actual free outer boxes. At fixed finite source and fixed deletion count, the original second and fourth moments converge. The finite-box bounds thus give the stated limsup estimate for loss and field distance and liminf estimate for accepted mass. The deleted finite-source variables are bounded at this stage, so subsequential field laws suffice; no whole-current limit or unique Gibbs law on an arbitrary infinite random domain is required. Only afterward may the source scale and deletion count vary.

This is a stronger annealed theorem than the peer's valid factor-four result. It does not validate the older deterministic CJN-dependent comparison. It supplies no lower bound forcing the actual source-scale deletions to destroy a positive fraction of the critical covariance, and therefore no Gaussian exclusion. This review is an analytic audit; the separately reported finite diagnostic checks are not used as the proof.
