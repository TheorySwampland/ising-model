# Independent nonauthor review of GO: Gram source operators and replication

Ising 3.3.5. Review date: 2026-10-12 UTC. Reviewer: /root/review_source_defect. Author of the GO candidate: /root/review_sixth_curvature. This reviewer did not derive GO, supply its mathematical edits or participate in the construction before receiving the frozen manuscript. The author's prior role as Z reviewer and separate AN authorship do not constitute a GO review. This file supplies one full independent nonauthor GO review, not another AM review.

## 1. Decision and exact frozen object

**PASS for GO1–GO21 and all unnumbered arguments and scope statements. No mandatory mathematical correction was found.** I independently rebuilt the complete-block replication, the actual-output supremum theorem, the calibration and connected approximation, the independent-spin estimates, the zero-Gram-overlap argument, and the final actual Gram-pair Hölder reduction. Acceptance is restricted to the finite model classes, source domains and fields stated in the manuscript.

| Object | Exact identity |
| --- | --- |
| Frozen GO body | /workspace/scratch/d781838df207/actual_tensor_research/gram-source-operator-replication.md |
| Body SHA-256 | e39f9297095b2b0326f0f798b433048236eaf72aad8a20966b3943eee87db67a |
| Body bytes / LF | 20,085 / 352 |
| Freeze | /workspace/scratch/d781838df207/actual_tensor_research/gram-source-operator-replication-freeze.md |
| Freeze SHA-256 | 020f467390c476f8e5f61ae506a54ebf471ccbf518e9be8493c323f4f2001b36 |
| Freeze bytes / LF | 794 / 12 |
| Recorded freeze time | 2026-10-12T07:27:56.842243+00:00 |

The complete body and complete freeze were read. Every labelled display and every paragraph, including the strict rate calibration, hidden-coordinate restriction, connectedness approximation, all moment domains, numerical-search disclosure and final limitations, is included in this review. The initial hash and size match the frozen identity. No frozen body or repository file was edited.

The valid obstruction is to a graph-uniform operator modulus that tends to zero with time. GO does not prove that the graph-uniform operator supremum is infinite, disprove a finite universal operator bound, or refute the original relative posterior energy upper. The distinction is essential to this PASS.

## 2. Reading scope and inherited premises

The AM v2 body, all-moment-source-defect-v2.md, has SHA-256 2fd52f50591b9e64fcabafb83b2929035ad5566b6f55907a48ed8eb9bfaade2d, 22,801 bytes / 359 LF. I previously read and independently reviewed that entire exact object, including every AM1–AM30 and all prose, after auditing the original v1 and the full v1-to-v2 repair. That existing review has SHA-256 e5e3e2726d12247175066492b7bc55753d77e9eb7cd03d62cef8e1eb7711313c. It is not reissued by the present GO task.

For GO I freshly read AM v2 local lines 1–56, 127–179 and 289–359, covering the actual finite experiment, activity and zero-energy rules, frozen map/Gram definitions, norm domain, complete source metric and the full moving-factor limitation. Its body hash was checked again. GO's map and its source restriction match those exact AM definitions. The already established finite scalar bound \(E\ell_i^{2p}\le z_{2p}\), together with nonnegative deficits, is the explicit AM premise retained in GO20. GO15 derives its independent-spin scalar moments directly; it does not need the general AM moment proof for those examples.

Root subsequently reported publication of the unchanged canonical AM body/review in batch 39 at commit e2b23524f92a8807ac1993f75d6ca8f174e81fa8, 2026-10-12T07:33:26Z. This is parent-supplied publication provenance, not a claim that I freshly retrieved that remote commit during GO review. The mathematical object used here is the exact previously reviewed local body.

The zero-field fourth-cumulant sign remains an inherited finite-ferromagnet premise. Its primary-source scope is the equation (6) statement in Camia–Jiang–Newman, arXiv:2207.12247v2, already identified in AM and in the author's previous Z review. I read the full Z body and full Z review in the batch-39 reception task, but did not freshly open or reprove the external article for GO. The stronger CJN fourth-cumulant coupling-derivative theorem used by Z is not needed for GO. No positive-field cumulant sign, coupling monotonicity, current deletion kernel, replica limit or critical-lattice estimate is inserted here.

The repository root AGENTS was already read. AGENTS2 was not read. Only the designated scratch review is written for this task. No mathematical program, enumeration, simulation, numerical integration, symbolic package or theorem prover was used for this audit. The author's separate 160-model numerical probe was not read or rerun and is not evidence for this acceptance or for any general interacting-model bound. All calculations below are analytic.

## 3. GO2–GO4: full source, active fields and the exact AM normalization

The hypotheses are a finite zero-field pair ferromagnet with finite nonnegative couplings, nonnegative original source \(w\), rates \(q\), \(q_iF_i\le w_i\), covariance cap \(\rho\le1\), and \(Z_0>0\). The full map \(U_h\) has a source column for every physical site and retains all ordered observer triples in \(I^3\), where \(I=\{q_i>0\}\). The normalized operator alone restricts its source domain to \(S=\{a_i=q_iF_i>0\}\), so \(S\subseteq I\).

This restriction does not remove part of the actual source defect. If \(q_i=0\), its contracted source and defect coordinates are zero. If \(q_i>0\) but \(F_i=0\), nonnegative source weights and strictly positive correlations along any positive-coupling path imply that the entire connected component of \(i\) has no source weight. That component is independent of the full source under every site-field tilt, so its actual covariance with \(X\) stays zero. Hence \(a\) and the actual \(d=Q(F-c)\) do have support in \(S\). The full source \(X\), its covariance vector \(F\), and full-source expressions \(U_hw\) have not been projected onto \(S\).

All “real fields” in the supremum theorem are on \(I\), extended by zero on its complement. This is the correct support for the actual experiment. Nothing in the proof invokes Gaussian full support on a hidden zero-rate site.

The zero-field fourth sign makes every entry of \(U_0\) nonnegative; therefore \(H=U_0^{\mathsf T}U_0\) is both positive semidefinite and entrywise nonnegative. For \(i\in S\), the retained observer row \(iii\) in column \(i\) equals \(2q_i^{3/2}\). In particular
\[
H_{ii}\ge4q_i^3>0,\qquad
(Ha)_i\ge H_{ii}a_i>0.
\]
Every diagonal normalization and \(\nu_i\) used on \(S\) is thus strictly positive. Its total mass is one by \(Z_0=a^{\mathsf T}Ha\).

Substitution of \(\nu_i=a_i(Ha)_i/Z_0\) gives exactly
\[
Z_0^{-1/2}\frac{a_i}{\sqrt{\nu_i}}
=\sqrt{\frac{a_i}{(Ha)_i}}.
\]
This proves GO3's cancellation, with the same source, rates and full tensor as AM26.

For completeness, the initial norm can be checked directly without a Gram inverse. Put \(D_{ii}=\sqrt{a_i/(Ha)_i}\) on \(S\). Then \(\mathcal A(0)^{\mathsf T}\mathcal A(0)=DHD\), and the strictly positive vector \(v_i=\sqrt{\nu_i}\) satisfies
\[
(DHDv)_i
=\sqrt{\frac{a_i}{(Ha)_i}}\frac{(Ha)_i}{\sqrt{Z_0}}
=v_i.
\]
The symmetric, positive-semidefinite, entrywise nonnegative matrix \(DHD\) has weighted row bound one and eigenvalue one. Its largest eigenvalue is therefore one, giving \(\|\mathcal A(0)\|_{\rm op}=1\).

For each fixed model, conditional cumulants of finitely many bounded spin variables are globally bounded at all finite real fields by the finite moment-partition bound. The diagonal \(D\) is fixed and finite, and the number of rows/columns is finite. Consequently \(k_M(h)\) is continuous and globally bounded for that model. This bound may depend on the model; no graph-uniform constant has been proved at this point.

All normalized formulas throughout GO, including the independent-source formulas below, retain \(Z_0>0\). Columns \(e_i\) of \(\mathcal A\) are only for \(i\in S\); zero source weights outside that domain introduce no division by a zero \(\nu_i\). The zero-energy case is excluded exactly as in AM section 7.

## 4. GO5–GO7: complete physical replication and the cancellation of \(N\)

For \(N\) identical independent copies, the full original source is the sum of all \(N\) sources. The zero-field covariance with a spin in one copy equals the original \(F_i\): the other copies contribute \(E X^{(b)}E\sigma_i=0\). Thus \(F,a,w,q\) repeat by blocks, the adaptation is unchanged, and the observed covariance matrix is block diagonal with the same operator norm \(\rho\).

At every allowed deterministic field, and at the actual random field, the posterior factors into these independent copies. A joint cumulant vanishes when its argument occurrences split into independent groups. Hence a source-column tensor row can be nonzero only when its source and all three observer occurrences belong to one copy. Mixed-copy triples, including any repetitions within them, remain present as exactly zero rows. The direct-sum notation in GO5 is the nonzero row subspace together with this orthogonal zero subspace; it does not discard nonzero tensor entries.

It follows that the full source-column map and the zero-field Gram matrix are block diagonal, and
\[
Z_0^{(N)}=NZ_0,\qquad \nu^{(N)}_{b,i}=\nu_i/N.
\]
In AM26's normalization the factor \(1/\sqrt{NZ_0}\) is multiplied by \(a_i/\sqrt{\nu_i/N}\), so the factors involving \(N\) cancel exactly. Equivalently GO3 uses unchanged within-block \(a_i/(Ha)_i\). Each block of the normalized operator is therefore the original \(\mathcal A(h^{(b)})\).

The operator norm of the difference of two such direct sums is the maximum of the block norms. This proves GO6 with no averaging factor:
\[
K_{M^{(N)},t}=\max_{1\le b\le N}K^{(b)}_{M,t}.
\]
Under the original product spin law and independent Gaussian channels, these are genuinely independent identically distributed block variables.

For the unchanged full source, by contrast, orthogonal block supports give a sum of squared norms. Its expected numerator and its initial energy both multiply by \(N\), proving GO7. This is the original-source energy ratio; it is not the source-space operator maximum. \(Z_0=\mathcal T_0(a)\) and the original \(T_0=\mathcal T_0(w)\) are not identified with each other.

## 5. GO8: all positive-time uniform moments equal the all-field supremum

Fix any admissible model \(M\) and \(t>0\). In the coordinates \(I_M\), its actual field is
\[
h_i=tq_i\sigma_i+\sqrt{tq_i}\,Z_i.
\]
Each conditional Gaussian component has strictly positive definite diagonal covariance, because every \(q_i\) in this space is positive. It has positive density at every finite point; the finite mixture consequently has full support on \(\mathbb R^{I_M}\). The coordinates outside this space remain fixed at zero.

Let \(b_M=\sup_h k_M(h)<\infty\). Continuity implies that every level \(r<b_M\) is exceeded on a nonempty open set, and therefore with positive probability under the actual mixture. The actual essential supremum is exactly \(b_M\), even if the deterministic supremum is not attained.

For the independent block copies, the maximum is nondecreasing in \(N\), bounded by \(b_M\), and tends to \(b_M\) almost surely. Indeed the probability that every copy stays at or below any fixed \(r<b_M\) is \(P(K_{M,t}\le r)^N\), tending to zero. A countable sequence of levels increasing to \(b_M\) gives the almost-sure claim. If \(b_M=0\), it is immediate. Thus for every real \(p>0\),
\[
\lim_{N\to\infty} E K_{M^{(N)},t}^{p}=b_M^p.
\]
Bounded or monotone convergence is justified for the nonnegative powers. No moment bound uniform over \(M\) was used.

For any class closed under this replication, its moment supremum is at least \(b_M^p\) for each \(M\), while it is at most \((\sup_M b_M)^p\) by the deterministic bound. Taking the model supremum proves GO8 for extended nonnegative values. If the all-field supremum is infinite, arbitrarily large finite \(b_M\)'s supply the same conclusion for the moment supremum; no fixed-model infinite cumulant norm is asserted.

The time restriction \(t>0\) is necessary and correctly stated. At zero the actual field is the single point zero and \(K_{M,0}=0\). The theorem is not a zero-time full-support argument. It shows that a finite graph-uniform moment bound at even one positive time would imply a deterministic all-field bound, and conversely that such a deterministic bound controls all positive-time moments. It does not establish that either bound exists.

## 6. GO9, exact calibration, and the connectedness qualification

Keeping the physical field, prior and source fixed while replacing \(q\) by \(cq\) gives
\[
a\mapsto ca,\quad U_h\mapsto c^{3/2}U_h,\quad
H\mapsto c^3H,\quad Z_0\mapsto c^5Z_0,\quad
\nu\mapsto\nu.
\]
The powers in the normalized operator cancel, proving GO9. For a finite model with strictly positive source weights, a sufficiently small positive \(c\) satisfies every adaptation inequality and the covariance cap for a given positive rate shape. Strict positivity matters to that statement: the manuscript does not use this scaling to force a positive rate through a zero source-weight constraint.

GO9 compares deterministic maps at the same physical field. The actual field distribution at an unchanged time changes with the rates. The manuscript expressly preserves this distinction and does not claim arbitrary scaling preserves an externally fixed exact normalizer.

The exact subclass \(q=w/\max_iF_i\) is nevertheless closed under identical-copy replication: \(F\) is repeated by blocks, so its maximum and the original \(\lambda\) are unchanged. Therefore the repeated rates are exactly the rates required by that formula in the product model. No use of GO9 is needed for this closure.

The connectedness argument is a separate approximation, not an assertion that connected graphs are closed under disconnected replication. For fixed \(n\), a path of coupling \(\eta>0\), source \(w_i=1\), and exact rates \(q_i=1/\lambda_\eta\), with \(\lambda_\eta=\max_i(G_\eta w)_i\), converges as \(\eta\downarrow0\) to the independent-spin experiment. All finite Ising probabilities and \(G_\eta\) are continuous; the maximum defining \(\lambda_\eta\) is continuous and tends to one. Adaptation holds exactly in the required inequality form, and the original Schur bound gives \(\rho\le1\).

For this fixed \(n\), every retained normalization denominator tends to a strictly positive independent-spin value. The finite posterior cumulants are continuous in \(\eta\) and their fields, with uniform bounded-spin estimates for all fields. The expected operator power can be written as a finite sum over spins of standard-Gaussian integrals, with the actual field \(tq_\eta\sigma+\sqrt{tq_\eta}z\). This integrand converges pointwise and has a uniform bound for small \(\eta\), because the normalization and the finite dimensions stay controlled. Dominated convergence therefore proves convergence of each actual operator moment.

One first selects \(n\) and then a sufficiently small positive \(\eta\). No uniformity in \(n\) of that approximation is required. Thus connectedness alone, when arbitrarily weak positive couplings are allowed, cannot restore a vanishing graph-uniform modulus. This construction imposes neither the fixed critical coupling nor the cubic geometry and Gaussian source of the original lattice problem.

## 7. GO10–GO12: the exact independent-spin operator and both limits

For independent unbiased spins with \(w_i=q_i=1\), \(G=I\), \(F=a=\mathbf1\), \(H=4I\), \(Z_0=4n\), and \(\nu_i=1/n\). The strict algebraic calibration is \(q=w/\max F\), and \(qF=w,\rho=1\).

Every mixed-site cumulant vanishes also after observation. At the single surviving row \(iii\),
\[
\mathcal A_t e_i=-\tfrac12g(m_i)e_{iii},
\qquad
g(m)=-2+8m^2-6m^4,\qquad
\mathcal A_0e_i=e_{iii}.
\]
With \(\ell_i=m_i^2\), the column difference is
\[
(-4\ell_i+3\ell_i^2)e_{iii}.
\]
The columns are orthogonal and \(0\le\ell_i<1\), proving GO10. The scalar \(4x-3x^2\) reaches \(4/3\) at \(x=2/3\), which corresponds to finite nonzero fields. Full support gives positive probability near this maximum at every positive time. Independence then proves GO11 for every real \(p>0\).

The supremum over finite \(n\) of the actual \(p\)-th moment is therefore \((4/3)^p\) at every fixed \(t>0\). A putative bound by a function \(\omega_p(t)\) valid for all these finite models must be at least this positive constant at every such \(t\). It cannot tend to zero. This is a failure of a uniform modulus, not an assertion that \(EK_t^p=(4/3)^p\) for any fixed finite \(n\).

For the fixed-\(n\) limit as \(t\downarrow0\), use the actual one-time representation with the same spins and standard normals. Then
\[
\frac{\ell_i(t)}t
=\frac{\tanh^2(t\sigma_i+\sqrt t Z_i)}t\longrightarrow Z_i^2,
\qquad
\frac{\ell_i(t)}t\le(|Z_i|+1)^2\quad(0<t\le1).
\]
Thus \(K_t/t\to4\max_iZ_i^2\), with a Gaussian polynomial majorant having every fixed positive moment. Dominated convergence proves GO12 for all real \(p>0\) and also \(K_t\to0\) in every such moment at fixed \(n\). This common-normal coupling is used only for one-time expectations; it does not replace an asserted actual path law. The two orders of limits are correctly distinguished.

## 8. GO1 and GO13–GO17: exact action on the actual defect

In the more general independent-spin example, for \(i\in S\) one has \(F_i=w_i\), \(a_i=q_iw_i\), and \(H_{ii}=4q_i^3\). Hence
\[
Z_0=4\sum_iw_i^2q_i^5,\qquad
\nu_i=\frac{4w_i^2q_i^5}{Z_0},
\qquad
\mathcal A_t e_i=-\tfrac12g(m_i)e_{iii}.
\]
This verifies every power of \(q_i\) in GO13. The formulas are on the standing positive-energy source domain; source-free columns with \(w_i=0\) contribute no weight and are not divided by \(\nu_i\).

The exact covariance with the full source is \(w_i(1-m_i^2)\), so \(\ell_i=m_i^2\) and \(d_i=q_iw_i\ell_i\). The raw difference column is
\[
(U_h-U_0)e_i=-2q_i^{3/2}\ell_i(4-3\ell_i)e_{iii}.
\]
Multiplication by the actual \(d_i\), squaring all orthogonal rows and dividing by \(Z_0\) gives precisely
\[
\frac{\|(U_h-U_0)d\|^2}{Z_0}
=\sum_i\nu_i\ell_i^4(4-3\ell_i)^2
\le16\sum_i\nu_i\ell_i^4.
\]
There are two factors of the same defect coordinate before squaring, one from tensor motion and one from the source. The formula retains that actual correlation. It is a weighted average over all contributing observer rows, not an operator maximum.

For integer \(k\ge1\), the actual single-spin filter is \(dm_i=\sqrt{q_i}(1-m_i^2)dW_i\). Applying Itô directly to the smooth polynomial \(m_i^{2k}\) gives
\[
\frac{d}{dt}E\ell_i^k
=k(2k-1)q_i E\big[\ell_i^{k-1}(1-\ell_i)^2\big].
\]
This also covers \(k=1\) without an apparent negative power at zero. All coefficients are bounded on the compact mean interval. The initial positive moments vanish, and the zeroth moment is one. Integrating the recursion with \(0\le(1-\ell_i)^2\le1\) proves GO15 by induction:
\[
E\ell_i^k\le(2k-1)!!(q_it)^k.
\]
The induction and the displayed double factorial concern positive integers \(k\), exactly the moments used in GO1 and GO16.

For \(k=4\), the scalar constant is \(7!!=105\). Multiplying by 16 proves the complete bound \(1680t^4\sum_i\nu_iq_i^4\le1680t^4\), since the active rates in this section satisfy \(q_i\le1\). This proves GO1 on its stated independent-spin class. It is not a bound for arbitrary interacting models.

For every integer \(p\ge1\), Jensen with the deterministic probability weights gives
\[
\left(\sum_i\nu_i\ell_i^4\right)^p
\le\sum_i\nu_i\ell_i^{4p}.
\]
GO15 at \(k=4p\) then supplies precisely \(16^p(8p-1)!!t^{4p}\sum_i\nu_iq_i^{4p}\), verifying GO16. No independence between an operator factor and its source defect was used.

When every active \(q_i=1\), the weighted sum in GO14 divided by \(t^4\) converges in expectation to \(16\sum_i\nu_iEZ_i^8=16\cdot105=1680\), for every fixed finite positive source. The bound \(\ell_i/t\le(|Z_i|+1)^2\) provides domination of its fourth power, and \(4-3\ell_i\to4\). Thus the claimed leading constant is exact. The arbitrary-source statement in this paragraph belongs to the adaptation class; only the equal-weight example in section 5 is additionally claimed to have \(q=w/\max F\) with all \(q_i=1\).

For GO17, using \(a\) in place of \(d\) leaves \(\sum_i\nu_i(4\ell_i-3\ell_i^2)^2\), bounded in expectation by \(16\sum_i\nu_i E\ell_i^2\le48t^2\). Also \(|g(m)|\le2\) gives \(\|U_ha\|^2\le Z_0\) pointwise. The same diagonal calculation with the original source \(w\) gives \(\|U_hw\|^2\le\mathcal T_0(w)\) in this independent example. Therefore no original full-source energy-upper counterexample is hidden in the nonvanishing operator modulus.

## 9. GO18–GO19: zero initial overlap really gives no moving term

The array \(\gamma_{ij}=a_iH_{ij}a_j/Z_0\) is nonnegative, symmetric and has total mass one. Only pairs in \(S\times S\) can have positive weight or a nonzero defect product. Define \(B_t=U_{h(t)}-U_0\), with the full original source-column map as in the candidate.

For retained \(i,j\), the zero-field repeated-spin identity is
\[
-\kappa_{4,0}(\sigma_j,\sigma_i,\sigma_i,\sigma_i)=2G_{ij}.
\]
The observer row \(iii\) in columns \(i\) and \(j\) is therefore respectively \(2q_i^{3/2}\) and \(2q_i^{3/2}G_{ij}\). Every product contributing to \(H_{ij}\) is nonnegative. Their particular product gives the manuscript's bound
\[
H_{ij}\ge4q_i^3G_{ij}.
\]
There is no missing \(q_j\): \(j\) is a source-column index in this row, while all three observation weights are \(q_i\). Since \(i\in S\), \(q_i>0\).

If \(i\) and \(j\) are connected by positive couplings, the finite high-temperature expansion has a strictly positive path contribution to the numerator of \(G_{ij}\), with a positive denominator, so \(G_{ij}>0\). For \(i=j\), \(G_{ii}=1\). Thus \(H_{ij}=0\) for a retained pair forces two different positive-coupling components.

The posterior at arbitrary allowed real fields continues to factor over those components. A tensor column for a spin in one component has nonzero rows only when all three observers are in that component. Columns from the two components have disjoint row supports, at zero and at every posterior field. Their differences \(B_te_i,B_te_j\) also have disjoint support; hence their inner product is exactly zero. This proves that the convention \(\mathcal R_t(i,j)=0\) at \(H_{ij}=0\) discards no contribution relevant to the actual defect. Pairs outside \(S\times S\) already have zero defect product.

Expanding the complete squared norm, and using this genuine zero-term argument at vanishing denominators, gives exactly GO19:
\[
\frac{\|B_td\|^2}{Z_0}
=\sum_{ij}\gamma_{ij}\ell_i\ell_j\mathcal R_t(i,j).
\]
The moving Gram entries may have either sign; only the full squared norm is asserted nonnegative. The proof does not assume entrywise positivity of a moving Gram matrix, divide by a nonexistent overlap, or discard a small but nonzero overlap.

## 10. GO20–GO21: same-record Hölder and replication averaging

Use the product of the actual output probability with the deterministic probability array \(\gamma\). Since the entire GO19 sum is nonnegative, replacing its individual moving entries by their absolute values gives an upper bound. Hölder with integer \(p\ge2\), \(p'=p/(p-1)\), gives
\[
E\frac{\|B_td\|^2}{Z_0}
\le
\left(E\sum_{ij}\gamma_{ij}\ell_i^p\ell_j^p\right)^{1/p}
\left(E\sum_{ij}\gamma_{ij}|\mathcal R_t(i,j)|^{p'}\right)^{1/p'}.
\]
For every pair, Cauchy–Schwarz under that same actual output law yields
\[
E(\ell_i^p\ell_j^p)
\le\sqrt{E\ell_i^{2p}\,E\ell_j^{2p}}
\le z_{2p}(t).
\]
Summing the deterministic weights of total mass one proves GO20 with the exact factor \(Z_0z_{2p}(t)^{1/p}\). This step uses no independence of the two defects or of a defect and a moving Gram entry. The last factor is a new explicitly unpaid quantity in interacting models.

For a fixed finite model it is a well-defined finite quantity: only finitely many positive \(H_{ij}\) occur, and each numerator is bounded over fields. This statement supplies no uniform bound when small positive overlaps vary with the model.

Under independent replication, \(H\) and \(B_t\) have the already proved block structure and \(Z_0\) multiplies by \(N\). Hence a within-block pair has \(\gamma^{(N)}_{b,i;b,j}=\gamma_{ij}/N\), its \(\mathcal R^{(N)}\) is the corresponding unchanged block quantity, and every cross-block pair has zero contribution. Summing \(N\) identical actual expectations proves GO21. This is an average, whereas GO6 is a maximum. The equalities are expectation statements under the actual replicated experiments, not an equality between individual random block values.

In the independent-spin example only diagonal pairs remain, and their ratio is
\[
\mathcal R_t(i,i)=(4\ell_i-3\ell_i^2)^2.
\]
GO15 indeed gives the required small-time moments. If \(p'\) is not an integer, one may for example use \(1<p'\le2\) and
\[
E|\mathcal R_t(i,i)|^{p'}
\le16^{p'}E\ell_i^{2p'}
\le16^{p'}(E\ell_i^4)^{p'/2}
\le16^{p'}105^{p'/2}(q_it)^{2p'}.
\]
Thus the statement about these moments does not require extending GO15's integer induction to noninteger orders without justification. The sharper complete action was already obtained directly in GO14–GO16.

The manuscript does not assert a universal implication between this Gram-pair condition and the operator-moment condition. Its proved advantage here is invariance under replication; a small nonzero \(H_{ij}\) may still make its ratio difficult. No interacting-model payment is supplied by this reformulation.

## 11. Display disposition, final scope and integrity

| Display | Disposition |
| --- | --- |
| GO1 | Correct complete independent-spin defect-action bound, with constant 1680 and positive \(Z_0\). |
| GO2–GO4 | Correct full-source/active-domain definitions, exact AM normalization, and finite-model bounded continuous increment. |
| GO5–GO7 | Correct independent physical-block tensor decomposition, \(N\)-factor cancellation, maximum for operators and sum for full-source energies. |
| GO8 | Correct for every replication-closed admissible class, \(t>0,p>0\), including an infinite class supremum. |
| GO9 | Correct deterministic rate homogeneity; its distributional and exact-calibration limitations are retained. |
| GO10–GO11 | Correct sharp independent-spin \(4/3\) operator cap and graph-uniform nonvanishing obstruction. |
| GO12 | Correct fixed-finite-\(n\) small-time moment limit for every positive real \(p\). |
| GO13–GO14 | Correct source-weight/rate powers and exact correlated complete defect action. |
| GO15–GO16 | Correct positive-integer scalar and action moments, including all constants and rate factors. |
| GO17 | Correct deterministic-source increment and pointwise energy comparison in the independent example. |
| GO18–GO19 | Correct probability Gram array and exact norm expansion, with zero denominators justified by component support. |
| GO20 | Correct actual-output/Gram-pair Hölder reduction with no independence assumption. |
| GO21 | Correct replication-invariant averaged moving factor. |

The exact-calibration and connectedness paragraphs, all support restrictions, the zero-energy exclusion, the sharp leading coefficient, and the unused exploratory-search disclosure were checked as part of the full body. There is no mandatory correction or hidden additional hypothesis needed for these stated results. The standing source domain \(S\), positive initial energy, positive-time full support, and integer-versus-real moment domains must remain attached to the corresponding formulas when cited.

GO excludes an unnecessarily strong vanishing operator modulus, even in an exactly calibrated independent subclass. It leaves open whether a finite universal all-real-field operator constant exists in the interacting class. Such a finite constant would still be sufficient for the operator factor in AM29. It also leaves open the interacting Gram-pair moment in GO20 and the original small-positive-time relative energy budget. Artificial finite-block replication and arbitrarily weak connecting edges are not transferred to the prescribed critical cubic-lattice Gaussian-source family. No conclusion of failure or resolution of the original non-Gaussian conformal scaling limit follows.

Only this scratch review was written for GO. The frozen body and freeze are rehashed after the full review readback before handoff, with their exact identities reported separately. This file does not recursively embed its own final hash.

**One full independent nonauthor GO PASS. New AM/Z/CI/AN votes from this document: zero. Original problem: OPEN.**
