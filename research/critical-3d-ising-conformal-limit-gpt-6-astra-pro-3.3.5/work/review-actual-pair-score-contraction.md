# Complete independent nonauthor review of AC, revised frozen version 2

Reviewer: /root/review_sixth_curvature. Mathematical author of AC: /root/advance_actual_average. Review date: 2026-10-12 UTC.

## 1. Verdict, exact objects, and the resolved v1 correction

**PASS for AC-author-v2, under the precisely identified inherited finite-Ising premises below.** I independently read the complete 431-LF v1 body, identified its missing signs in the unnumbered Bochner formula, then read the complete actual 431-LF v2 body and both complete source ledgers. I checked every assertion AC1–AC23, AC0's open status, and every unnumbered extension and boundary paragraph. This is one complete nonauthor review of the revised candidate, not a vote based only on the changed lines or the principal inequality.

All candidate files below are in /workspace/scratch/d781838df207/actual_average_research/.

| Frozen object | Bytes / LF | SHA-256 |
|---|---:|---|
| actual-pair-score-contraction-v2.md | 21,578 / 431 | 4d0f85b02f5d723ef4ae915b8c8581fd2061c619daf3420f0f2aa3f46d450030 |
| actual-pair-score-contraction-v2-source.json | 8,554 / 163 | e177997aaadbb74b7d61003d7eccb538d85602c8f8a99ef702cc1bc729b8ef6f |
| actual-pair-score-contraction-v2-author-freeze.json | 2,716 / 55 | cecbbfbc3b2bddf48875efb1e1fc316d76aa7ba61d6dc3479c0ecddb843e2a85 |
| actual-pair-score-contraction-v1-to-v2.diff | 638 / 13 | a0b63b91a95a10a51836a6a80ec0d56ec7f1344b54ea396bbe01ec121cc5a5d0 |
| Preserved v1: actual-pair-score-contraction.md | 21,576 / 431 | 4ecd4000e2edd40f8eec5d58f4a17736a71e46469ed31257a14d52cbb460f357 |
| Preserved v1: actual-pair-score-contraction-source.json | 6,741 / 128 | b0f01d22e831de56cf3bf31cc4d873a855883d16b57ea87d3eb0c5b9b115a1f2 |
| Preserved v1: actual-pair-score-contraction-author-freeze.json | 1,348 / 24 | 79beb55d17c4175f7b5e8607c8924b03d19cdd35a47a91537d4d0b4fe3da3f9c |

The v2 author freeze time is 2026-10-12T07:47:23.434318+00:00. Its recorded main Git blob SHA-1 is 2f6aa32af5e703565a1f52d4289a52457f8b2341, and its source Git blob SHA-1 is de6c3c6c4ae355c1a637521dfbbf07bed5bed437. I independently recomputed these local identities, all seven entries in the table, and every local dependency identity in the source ledger.

The precise v1 error was the omission of two literal plus signs between the three terms on the right of the unnumbered pointwise Bochner formula in Section 7. A formula with those terms merely concatenated is not the claimed Bochner identity. I reported this before issuing a verdict. The author preserved all v1 files and inserted exactly two ASCII plus signs in the separate v2 body. Independent byte comparison confirms that there are no other main-text changes. Removing the newly appended revision field from the parsed v2 source reproduces the complete v1 source object exactly.

The v2 pointwise formula now reads
\[
\frac12\mathscr D_t|\nabla f|^2
=\nabla f\cdot\nabla\mathscr D_tf
 +\|\nabla^2f\|_{\rm HS}^2
 +\nabla f^TK_t^{\rm out}\nabla f.
\]
This is the correct formula. The numbered AC23 itself already had the correct sum and sign in v1. **There is no remaining mandatory mathematical correction to v2.** The present PASS applies to the actual v2 bytes above; it is not a retrospective unconditional approval of the uncorrected v1 display.

There is a minor nonblocking typesetting detail in AC4: the exponents written as a comma followed by 2 or 3 on the zeta factors denote their ordinary powers, as uniquely fixed by AC1, the definition \(S_{C,D}=R_C^2R_D^2\), and AC4's correctly written density quotient. I reconstruct that equality explicitly in Section 4 below. No argument depends on giving the comma any mathematical meaning.

## 2. Independence, permissions, and what this review does not vote on

I was not an author of AC and supplied no part of its covariance-resolvent argument, summed Gram contraction, divergence estimate, or Bochner interface before its author freeze. I previously authored the separate AN and GO candidates and reviewed the separate Z candidate. That background is disclosed; none of those candidates, their conclusions, or their review votes is a premise for the present AC proof.

Root's actual-output direction and reminder to perform the common-output sum before the PSD spectral estimate are expressly author-side guidance. They are not counted as a review. My identification of the missing display signs and the author's subsequent correction are part of this independent review process.

I read the current local root AGENTS.md completely, and did not read AGENTS2.md. The root instructions identify exploration-unit boundaries and require Python execution through uv. I wrote only this review in the assigned scratch directory. I did not edit either frozen author version, any freeze, any source ledger, any repository path, another unit, or an external forum.

No mathematical program, symbolic checker, numerical example, finite-spin enumeration, simulation, or legacy mathematical test was run or relied on. The written derivations below are the mathematical checks. Python through uv run was used only for file identities and exact revision comparisons; those are provenance checks, not mathematical evidence.

This review supplies no additional vote for RP, DC, GL, MT, PM, the peer survey, AN, GO, Z, or their ancestry. It verifies the new AC deductions using the inherited premises with the scopes recorded below. It does not claim to reprove every earlier random-current decomposition or the full proof of DSS.

## 3. Personally read sources and the original target

The common local unit prefix for the following ledger is /workspace/scratch/d781838df207/ising-model/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/. Every byte/LF/hash entry matched the author's exact local-input record.

| Key and path relative to the unit | Bytes / LF | SHA-256 | Actual reviewer reading and use |
|---|---:|---|---|
| RP: work/root-pair-posterior-budget.md | 15,924 / 267 | 1db743cfe0728db9cf90b8f0cd2cf3f209285f8293bb4f354144a8b7dfab4522 | Complete body; original source-plus-vacuum root law, repeated-root channel, covariance/Hessian identity, fixed current Gram measure and shared-output quotient. |
| DC: work/gram-deletion-covariance-fee.md | 9,802 / 154 | ba60668197bb01a5d7296dec1db29d944b7eb3fabd23807cbdb331e4670fd129 | Complete body; scope of the initial 14/28/36 fees, which are not premises paying a positive-time AC cost. |
| GL: work/gram-likelihood-forest-payment.md | 21,138 / 331 | 2d4fcb63a4e3d35714ab5a4a66abdc50dfd18317ccd1db7c1e9fc039eb3aaa70 | Complete body; GL1–GL11 identities and the forest proof GL14–GL19. GL19 is used only for the forest corollary. |
| MT: work/multilayer-fourth-tensor-transport.md | 15,033 / 292 | 4e492bacbab180f1de52b67533ce031530cca14e4f37f42333ddf28383c8c695 | Complete body; distinction between the auxiliary annealed model and the actual posterior, including the retained exterior ratio. |
| MT review: work/review-multilayer-fourth-tensor-transport.md | 21,167 / 283 | 667662d294b55384934d0ca5001602ac3e54f15e58f287caf46f74c3eb1e26f8 | Lines 1–260; background review scope only. Its vote is not proof of an AC claim. |
| Survey: input/batch38-response-survey.md | 10,151 / 54 | 78ccd6af93eb41b44185c60b45703d44e50101910f6895ac025fff17dab4b38d | Complete report; existing lower-bound and fixed-scale completion context. Peer manuscripts are not independently adopted here. |
| PM: work/posterior-martingale-budget.md | 44,597 / 858 | 37133ab54453690a5a3f3f46c49d35637b2f19ba8a556eb5f40a72053bb5ba28 | Lines 385–530; actual posterior convention, labelled cumulant evolution, relative-upper scope, and distinction from the paid initial slope. |

These are the local cached bytes actually read. Their local Git blob hashes also matched the source ledger. I did not fetch a new remote canonical snapshot in this subreview, silently remove a terminal LF, or equate a cache blob with a differently normalized remote blob. Old canonical blob identifiers quoted inside predecessor manuscripts remain quoted provenance, not newly verified remote identities.

I also read the complete input/problem.md, 2,305 bytes / 20 LF, SHA-256 8c3ee8807f1bc07ca1e65bb12d6164369ae87946d41243e0ae56a62e9630cd2f, and ENTRY.md lines 1–50. The complete root AGENTS.md has 818 bytes / 31 LF, SHA-256 146f5a47e93f9dd0211e0f20a4b670cbebf694ac12c00a6583cb0f1156fcb333.

The original target is the nearest-neighbor, zero-field, unit-coupling critical free Gibbs state on \(\mathbb Z^3\). It requires a single exponent \(\Delta_\sigma\in(1/2,1)\) and normalization \(c>0\), full positive-mesh convergence without subsequences of \(c a^{3-\Delta_\sigma}\sum_x\sigma_xf(ax)\) in real tempered distributions, convergence of all real Schwartz mixed moments, the specified scalar OS axioms, non-Gaussianity, smooth separated correlations normalized by the Riesz two-point function, and covariance under every admissible Möbius transformation, including special conformal maps on their finite domains. AC proves none of this conjunction. AC0 is an intermediate original-source relative estimate which the candidate expressly leaves open.

For the one newly used primary-paper premise I personally opened [Ding–Song–Sun, arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3), rendered lines 40–89, including the finite pair model, Theorem 1.1, Corollary 1.3, and the mixed-field monotonicity warnings. Corollary 1.3 covers every pair of vertices at arbitrary real external fields and bounds their truncated covariance by the zero-field two-point function. The model permits all finite nonnegative pair couplings used in AC. I adopt that statement; I did not re-audit the complete induction proof, a general-spin extension, or a higher-cumulant theorem.

FKG covariance nonnegativity and zero-field induced-domain two-point comparison are explicitly inherited finite ferromagnetic facts. RP's original covariance/current identity is another inherited premise. The new argument uses no arbitrary-field fourth/sixth sign, no spectral Loewner deletion order, and no Nishimori spin-glass statement. The primary-paper and ancestry boundaries in the source ledger are accurate.

## 4. AC1–AC6: full source, actual densities, and the original current Gram normalization

Every observer index ranges over \(I=\{q_i>0\}\). Physical fields outside \(I\) are zero. The full source \(X=\sum_xw_x\sigma_x\), including unobserved sites, remains inside every covariance and cumulant. The relation \(f_k=\sqrt{q_k}F_k\) shows why the physical-root component law is still normalized by \(F_k\), while its weighted tensor prefactor is \(f_k\).

The source-plus-vacuum law is exactly RP's complete union root-component law. Its normalization includes the square of the exterior zero-field partition ratio. When the two marked endpoints coincide, parity cancellation does not remove the marked physical root. Thus every component in an active \(Q_k\) contains \(k\). No different posterior component distribution has been introduced.

The zero-field induced complement has no fields, and its moment generating function is the partition ratio \(Z_{\Lambda\setminus C}(h)/Z_{\Lambda\setminus C}(0)\). This verifies AC1. Differentiation with respect to \(z_i\), not to the standardized output, inserts the weighted spin \(s_i\). Consequently
\[
\nabla\log R_C=m_C-m=-d_C,\qquad
\partial_{z_j}(d_C)_i=C_{ij}-(C_C)_{ij}.
\]
These are exactly AC2, with no extra \(t\) or \(\sqrt t\).

Conditional on a spin configuration, \(z=ts+B_t\) has density
\[
\varphi_t(z-ts)
=\varphi_t(z)\exp\{z\cdot s-t\|s\|^2/2\}.
\]
Here \(\|s\|^2=q_\Sigma\) is deterministic. Taking the original spin expectation proves the first AC3 density. On the same full coordinate space, the deleted signal is zero on \(C\cap I\), so its deterministic squared norm is \(q_\Sigma-M_C\). This proves the second AC3 density, including its Gaussian noise on deleted coordinates.

It follows directly that
\[
R_C=e^{-tM_C/2}\frac{p^0_{C,t}}{p_t},\qquad
p_tR_C^2R_D^2
=e^{-t(M_C+M_D)}
 \frac{(p^0_{C,t})^2(p^0_{D,t})^2}{p_t^3}.
\]
Equivalently the zeta expression is
\[
\varphi_t e^{-tq_\Sigma/2}
\frac{\zeta_{\Lambda\setminus C}^2\zeta_{\Lambda\setminus D}^2}
     {\zeta_\Lambda^3}.
\]
The exponent is \(M_C+M_D\), retaining overlap multiplicity; it is not a union mass. There is one actual density \(p_t\) to cancel four denominator factors. This proves every normalization in AC4. The fixed-pair mass \(\mathfrak Z_{C,D}\) is positive and finite, but generally is not one. Finite spin sums have at most exponential-linear growth in \(z\), whereas the Gaussian density has quadratic decay, justifying these finite integrals.

At zero field all means vanish. Domain comparison gives \(B_C\ge0\) entrywise, and \(B_C\) is symmetric. Because \(k\in C\), \((B_C)_{kk}=q_k\). In particular the complete ordered repeated channel has
\[
a_{kkk}=2f_kq_k,\qquad
g_k(C,D)\ge(B_C)_{kk}(B_D)_{kk}=q_k^2.
\]
An active root therefore implies \(T_0>0\). This is an actual repeated physical label, not a discarded diagonal. If \(F_k=0\), RP's unnormalized nonnegative current sum is zero term by term at zero field and hence at every real field after inserting its positive ratios; differentiating gives zero for that entire source-root cumulant channel. If there is no active root, every tensor in the asserted normalized expressions is zero and no division is taken.

Using RP's covariance identity and two field derivatives gives AC5's initial tensor. Squaring the original component mean proves that \(\Pi_0\) has total mass one. Expanding the same mean with \(R_C^2\) proves AC6 exactly:
\[
\sum_{C,D}Q_k(C)Q_k(D)
  \mathfrak Z_{C,D}\langle B_C,B_D\rangle
=E_{P_t}\Big\|E_{Q_k}R_C^2B_C\Big\|_{\rm HS}^2.
\]
The component probabilities and \(T_0\) are fixed prior quantities. All ordered observer pairs and roots are present, and the two components share the same output \(z\).

The current Gram law \(\Pi_0(k,C,D)\) must be kept distinct from a source-column Gram law such as the \(\gamma_{ij}\) in the separate GO work. Their index spaces, marks, and normalizations are different. AC uses only \(\Pi_0\); no result for a physical source-column Gram pair was substituted for this component pair. Likewise AC's matrix \(U_k\) is not a source-column tensor map.

## 5. AC7–AC12: covariance caps, entrywise curvature, and parity

DSS on the full graph and FKG give \(0\le C(z)\le A\) entrywise. On an induced complement, DSS first bounds its arbitrary-field covariance by that complement's own zero-field covariance. Zero-field domain comparison then bounds that matrix by the full \(A\), after extending deleted coordinates by zero. This establishes all of AC7, including repeated indices and zero-extended entries.

For any of these covariance matrices \(K\), covariance gives \(K\succeq0\) independently of entrywise order. For a signed vector \(x\),
\[
x^TKx\le |x|^TK|x|
\le |x|^TA|x|\le\rho\|x\|^2.
\]
Thus AC8 is valid. It does not claim \(K\preceq A\). The difference of two entries in \([0,A_{ij}]\) has absolute value at most \(A_{ij}\), proving AC9 with coefficient one, not two.

The constant \(\mathfrak Z_{C,D}\) disappears from field derivatives of the logarithm but remains essential to all subsequent unnormalized expectations. Differentiating the exact AC4 density gives
\[
\nabla^2V=t^{-1}I+3C-2C_C-2C_D.
\]
The lower Loewner estimate drops \(3C\succeq0\) and uses \(C_C,C_D\preceq\rho I\); the upper estimate drops their negative contributions and uses \(C\preceq\rho I\). For each entry the correction lies between \(-4A_{ij}\) and \(3A_{ij}\). This proves AC10–AC11, including the sharper entrywise constant four. No mixed-field monotonicity along a field ray is assumed.

All zero-field induced priors have simultaneous spin-flip symmetry. Hence their zeta functions and the fixed-pair density are even under \(z\mapsto-z\); \(m,m_C,d_C\) are odd. In particular \(E_\nu d_C=E_\nu d_D=0\), and the same conclusion holds for any other fixed deletion score under this pair's even density. Coordinatewise symmetry is unnecessary and generally unavailable.

For \(4t\rho<1\) the curvature constant is \(\kappa=t^{-1}-4\rho>0\). The functional Poincare bound is \(\kappa^{-1}=t/(1-4t\rho)\); Section 6 gives a semigroup justification with the correct normalization. Applying it to every linear coordinate functional yields AC12's covariance matrix bound. Finite Gaussian tails justify the first moments and the passage from bounded smooth cutoffs.

The full-\(I\) operator assumption \(\rho\le1\) is made explicitly in AC. Adaptation alone need not constrain rates in a wholly source-free component; AC does not silently derive a full-\(I\) bound from that vacuous part of \(qF\le w\). Such components remain in the experiment. Their full and complement factors agree for a component rooted elsewhere, so the corresponding ratio, score, deletion-matrix, and source-cumulant contributions cancel or vanish exactly.

## 6. AC13–AC15: independent reconstruction of the finite covariance lemma

Set \(K=t^{-1}I-4A\). Its least eigenvalue is \(\kappa>0\). The entrywise Hessian bound implies global Lipschitz continuity of the drift and a uniform lower Hessian bound. The finite-dimensional Langevin SDE with diffusion coefficient \(\sqrt2\) is therefore nonexplosive, has the specified invariant probability density, and contracts synchronously at rate \(\kappa\). These facts can also be read directly from the differential inequality for distances of two solutions. The strictly convex potential supplies Gaussian tails and convergence to its unique invariant law.

For the derivative flow,
\[
J'_u=-(t^{-1}I+E_u)J_u,\qquad |E_u|\le4A.
\]
Variation of constants gives the Volterra inequality in AC14. Iterating its nonnegative kernel gives
\[
|J_u|\le e^{-u/t}\sum_{r\ge0}\frac{u^r(4A)^r}{r!}
=e^{-uK}.
\]
The actual Hessians need not commute in time; only the deterministic majorant is exponentiated. Its entries are nonnegative by this series. The omitted-tail step in the iteration is legitimate on every finite time interval since the Hessians, and hence the derivative flow there, have a deterministic finite bound.

Differentiating the flow expectation gives
\[
\nabla P_u g=E[J_u^T\nabla g(Z_u)].
\]
The transpose causes no loss: \(e^{-uK}\) is symmetric. Thus a deterministic componentwise bound \(|\nabla g|\le v\) implies \(|\nabla P_u g|\le e^{-uK}v\). Reversibility, integration by parts, and convergence imply
\[
\operatorname{Cov}_\nu(f,g)
=-\int_0^\infty\frac{d}{du}E_\nu[fP_u g]\,du
=\int_0^\infty E_\nu[\nabla f\cdot\nabla P_u g]\,du.
\]
There is no factor two in this covariance formula for the generator \(\Delta-\nabla V\cdot\nabla\). Consequently
\[
|\operatorname{Cov}_\nu(f,g)|
\le u^TK^{-1}v
=t\,u^T(I-4tA)^{-1}v,
\]
where in this last display \(u,v\) are the fixed gradient-majorant vectors, as in AC13. This proves AC13–AC14. Bounded scores are already sufficient for the application; general smooth functions with bounded gradients follow by the stated Gaussian-tail cutoff argument.

For clarity, the same flow gives the functional Poincare statement, rather than just a covariance estimate for globally Lipschitz functions. The Euclidean derivative-flow bound yields
\[
|\nabla P_u f|^2\le e^{-2\kappa u}P_u|\nabla f|^2,\qquad
\operatorname{Var}_\nu f=2\int_0^\infty E_\nu|\nabla P_u f|^2\,du
\le\kappa^{-1}E_\nu|\nabla f|^2.
\]
This verifies the normalization used in AC12. All these arguments concern the normalized pair law.

For \((d_C)_i\) and \((d_D)_j\), the gradient-majorant vectors are the corresponding rows of \(A\). Their means vanish. AC13 therefore gives
\[
\big|E_\nu(d_C)_i(d_D)_j\big|
\le [A K^{-1}A]_{ij}
=t[A^2(I-4tA)^{-1}]_{ij}.
\]
This is AC15. It applies equally to any fixed additional deleted set's score, since oddness and the same deterministic derivative bound remain valid.

The Neumann series proves entrywise nonnegativity of the resolvent and \(H_t=A^2(I-4tA)^{-1}\). Their PSD property follows separately by spectral calculus for \(A\succeq0\). The scalar function \(\lambda^2/(1-4t\lambda)\) is increasing for \(0\le\lambda\le\rho\), so
\[
\|H_t\|_{\rm op}=\frac{\rho^2}{1-4t\rho}.
\]
No trace estimate or observation-count factor is introduced at this stage.

## 7. AC16–AC19: restoring the pair masses before the spectral bound

The fixed initial matrices are symmetric and entrywise nonnegative; they need not be PSD. For example a weighted two-spin deletion with positive covariance \(r\) has matrix
\[
\begin{pmatrix}q_1&\sqrt{q_1q_2}r\\
\sqrt{q_1q_2}r&0\end{pmatrix},
\]
whose determinant is negative when both rates and \(r\) are positive. Thus the order of AC18's operations is a substantive point, not an optional presentation choice.

Expanding the square in AC16 under its single actual output gives exactly
\[
E_{P_t}\|v_k\|^2
=\sum_{C,D}Q_k(C)Q_k(D)\mathfrak Z_{C,D}
 E_{\nu_{C,D,t}}[d_C^TB_CB_Dd_D].
\]
The entries of \(B_CB_D\) are nonnegative even though this product need not be symmetric or PSD. AC15 can therefore bound its contraction entry by entry:
\[
E_\nu[d_C^TB_CB_Dd_D]
\le t\sum_{ij}(B_CB_D)_{ij}(H_t)_{ij}
=t\,\operatorname{tr}(B_CB_DH_t).
\]
Symmetry of \(H_t\) justifies the trace orientation. No claim about the sign of the score cross moment itself is required.

Next restore every mass as its exact actual expectation and complete both original sums:
\[
\begin{split}
&\sum_{C,D}Q_k(C)Q_k(D)\mathfrak Z_{C,D}
           \operatorname{tr}(B_CB_DH_t)\\
&\qquad=E_{P_t}\operatorname{tr}
 \left[\left(\sum_CQ_k(C)R_C^2B_C\right)
       \left(\sum_DQ_k(D)R_D^2B_D\right)H_t\right]
=E_{P_t}\operatorname{tr}(U_k^2H_t).
\end{split}
\]
At this point \(U_k\) is symmetric, hence \(U_k^2\succeq0\). Since \(0\preceq H_t\preceq\eta_tI\),
\[
\operatorname{tr}(U_k^2H_t)
\le\eta_t\operatorname{tr}(U_k^2)
=\eta_t\|U_k\|_{\rm HS}^2.
\]
This proves the entire AC18 chain. In particular the manuscript does not use the unjustified pairwise replacement of \(\operatorname{tr}(B_CB_DH_t)\) by \(\eta_t\langle B_C,B_D\rangle\). It also never replaces a squared component mean by a component second moment.

Multiplying by \(4f_k^2/T_0\) and summing proves AC17 with exactly \(t\eta_t\mathcal L(t)\). The unnumbered matrix-mark extension is correct: for fixed nonnegative marks \(M_C\) with \(|I|\) columns and any common number of rows, the expansion uses \(M_C^TM_D\); the common-output sum is \(U^TU\succeq0\). Rectangular marks introduce no extra factor. Symmetry is required only for writing \(U_k^2\) in the original case.

Finally,
\[
\partial_{z_j}(R_C^2)=-2R_C^2(d_C)_j,\qquad
(\operatorname{div}\mathfrak A)_{ki}
=-4f_k(v_k)_i.
\]
The divergence energy consequently has prefactor \(16f_k^2\), whereas \(E\|\mathfrak A\|^2\) has prefactor \(4f_k^2\). This verifies AC19's factor \(4t\eta_t\), and AC6 gives \(E\|\mathfrak A\|^2=T_0\mathcal L(t)\).

The constant is dimension independent relative to this likelihood-weighted energy. The theorem has not replaced that energy by \(T_0\). On a finite forest, GL19 supplies the pointwise original-component Gram inequality and hence \(\mathcal L(t)\le1\). Its forest branch proof and unchanged endpoint mixture were read in full. The resulting original-\(T_0\) specialization of AC17–AC19 is valid. Extending the former active-block notation to AC's full \(I\) merely appends the zero deletion blocks described in Section 5; it does not change the actual experiment. This corollary claims no new full posterior tensor theorem on trees.

## 8. AC20–AC21: the full-gradient trace and the still-moving tensor

For the complete gradient,
\[
\partial_{z_\ell}\mathfrak A_{kij}
=-4f_kE_{Q_k}[R_C^2(B_C)_{ij}(d_C)_\ell].
\]
Squaring and summing over all four indices produces
\[
E\|\nabla\mathfrak A\|^2
=16\sum_kf_k^2
 \sum_{C,D}Q_k(C)Q_k(D)\mathfrak Z_{C,D}
 g_k(C,D)\,E_{\nu_{C,D,t}}[d_C\cdot d_D].
\]
Here the two deletion matrices are contracted into their original scalar Gram coefficient before the score indices are summed. AC15 yields only
\[
E_\nu[d_C\cdot d_D]\le t\operatorname{tr}H_t=t\Xi_t.
\]
The remaining component sum is \(E\|U_k\|^2\). This proves AC20 with the stated factor four. It is the full uncontracted matrix-score square of GL11, and is not the vector contraction paid in AC17.

For \(n\) independent spins with \(w_i=q_i=1\), adaptation and \(\rho=1\) hold, \(A=I_n\), and
\(\Xi_t=n/(1-4t)\). This exactly demonstrates that the displayed coefficient is not dimension independent. It does not demonstrate that the actual full-gradient ratio grows in this way, and it supplies no counterexample to AC0 or to a better gradient inequality. The manuscript keeps that distinction.

To reconstruct AC21, differentiate \(r_k=f_kE_{Q_k}R_C^2\) twice:
\[
\partial_i\partial_j(R_C^2)
=-2R_C^2(B_{C,h})_{ij}+4R_C^2(d_C)_i(d_C)_j
=-2R_C^2(H_C)_{ij}.
\]
Since \(\partial_i\partial_jr_k=\kappa_{4,h}(X,s_k,s_i,s_j)\), its square has prefactor \(4f_k^2\). Expanding its component mean and restoring AC4 gives exactly
\[
\frac{E\|\kappa_{4,h}(X,s,s,s)\|^2}{T_0}
=E_{\Pi_0}\left[
\frac{\mathfrak Z_{C,D}}{g_k(C,D)}
 E_{\nu_{C,D,t}}\langle H_C,H_D\rangle\right].
\]
Every denominator is the strictly positive original Gram factor; every moving factor stays inside the actual pair expectation. No sign is assigned to a fixed pair's moving inner product.

In particular \(\mathfrak A(z)=2f_kE_QR_C^2B_C\) equals the initial tensor at zero, but is not the actual moving tensor. The current covariance difference \(B_{C,h}\), the rank-one score square, and their cancellation have not been paid by the contraction theorem. DC's initial fees do not carry the likelihood weight \(\mathfrak Z_{C,D}\), and MT's annealed model and exterior partition identity do not identify this actual quotient. The manuscript's three-way distinction between mass, full score trace, and moving Hessian is mathematically necessary and accurately stated.

## 9. AC22–AC23: quotient generator, Bochner sign, and the residual boundary

Let \(N(z)=E_0[Xe^{z\cdot s}]\), \(\zeta=\zeta_\Lambda\), and \(\mu_X=N/\zeta\). The full original source can include unobserved coordinates; it does not affect the deterministic identity \(\sum_{i\in I}s_i^2=q_\Sigma\). Therefore
\(\Delta N=q_\Sigma N\) and \(\Delta\zeta=q_\Sigma\zeta\). Expanding \(\Delta(\mu_X\zeta)\) and cancelling the shared term gives
\[
\frac12\Delta\mu_X+m\cdot\nabla\mu_X=0.
\]
Furthermore \(r=\nabla\mu_X\) and \(\partial_km_i=C_{ik}\). One field derivative yields
\[
\frac12\Delta r_k+m\cdot\nabla r_k
=-\sum_iC_{ik}r_i=-(Cr)_k.
\]
This proves both identities in AC22. There is no missing trace of a higher cumulant or alteration of the source.

At a fixed \(t>0\), the actual density satisfies
\[
\nabla\log p_t=m-z/t,\qquad
-\nabla^2\log p_t=t^{-1}I-C.
\]
Thus \(\mathscr D_t=\Delta+(m-z/t)\cdot\nabla\) is its reversible spatial diffusion generator. It is different from the filtering generator \(\frac12\Delta+m\cdot\nabla\) appearing in AC22. The manuscript uses the correct relation:
\[
\mathscr D_tr_k
=-2(Cr)_k-(m+z/t)\cdot\nabla r_k
=-\mathscr S_{k,t}.
\]
The coefficient two, the plus inside the residual, the minus outside it, and the factor \(1/t\) all follow from this identity.

For smooth finite-spin posterior functions, the integrated Bochner formula is
\[
E_{P_t}(\mathscr D_tf)^2
=E_{P_t}\|\nabla^2f\|_{\rm HS}^2
 +E_{P_t}\nabla f^T(t^{-1}I-C)\nabla f.
\]
To verify its sign, differentiate the drift: its Jacobian is \(C-t^{-1}I\). The pointwise Bochner curvature is its negative, \(t^{-1}I-C\), with a plus sign. Integration of the corrected v2 pointwise formula kills \(E\mathscr D_t|\nabla f|^2\), and self-adjointness gives
\(-E\nabla f\cdot\nabla\mathscr D_tf=E(\mathscr D_tf)^2\). This proves the displayed integrated identity with no factor \(1/2\) on either right-hand term.

Apply it to every \(r_k\). Its Hessian is exactly the complete weighted fourth cumulant, so summing over \(k,i,j\) gives AC23. Coincident physical labels remain separate derivative occurrences throughout. No symmetry quotient, factorial, \(6V\), or source-column trace is introduced. Roots with zero source covariance contribute identically zero and can be included in the same sum.

All derivatives of fixed-order finite-spin posterior expectations are bounded by finite constants depending on this finite model, source, and rates. The only additional growth in \(\mathscr S\) comes from the linear factor \(z/t\). The actual density is a finite Gaussian mixture. Cutoffs therefore justify all spatial integrations and their limits for every fixed finite model and \(t>0\). This is not an observation-exhaustion or scale-uniform bound.

For \(t\rho<1\), AC8 gives \(K_t^{\rm out}\succeq(t^{-1}-\rho)I\). Hence the added gradient term is favorable, and a bound
\[
\sum_kE_{P_t}|\mathscr S_{k,t}|^2\le C_tT_0
\]
would imply AC0. AC supplies no such bound.

There is a useful exact check of the stated trace-cancellation warning: putting \(z=0\) in AC22 gives
\[
\operatorname{tr}\nabla^2r_k(0)=-2(Af)_k.
\]
Thus the term \(2Cr\) already contains the compensating trace of the initial Hessian. Separately estimating it and the directional-derivative piece can expose a squared trace instead of the original Hilbert–Schmidt square. The candidate neither proves a uniform estimate of those separate pieces nor claims one is impossible. Keeping the explicit combined residual is the correct sufficient interface.

As a fixed-finite-model normalization check only, write \(T_k=\nabla^2r_k(0)\). Under \(z=\sqrt t\,Z+ts\), parity and smoothness give
\(\mathscr S_{k,t}\to Z^TT_kZ-\operatorname{tr}T_k\) in \(L^2\) as \(t\downarrow0\). Its second moment tends to \(2\|T_k\|_{\rm HS}^2\). On AC23's left, the root-\(k\) tensor contribution and the positive gradient-curvature contribution each tend to \(\|T_k\|_{\rm HS}^2\). This written Gaussian moment check agrees with every coefficient in AC23. It asserts no graph-uniform Taylor remainder and is not needed for the finite-time proof.

## 10. Coverage, paid conclusions, and precise unpaid interfaces

The complete audit coverage is as follows.

| Assertions | Independent check and conclusion |
|---|---|
| AC0 and the original goal | Accurately stated as open; no finite interface is promoted to the conformal theorem. |
| AC1–AC2 | Original partition normalization and weighted-coordinate derivatives agree with RP; full source and zero-rate conventions retained. |
| AC3–AC4 | Actual and deleted densities on the same coordinate space; exact \(p_t^{-3}\), mass exponent, pair normalization and finiteness. |
| AC5–AC6 | Complete ordered tensor, retained repeated root, strictly positive original Gram denominators, probability normalization and common-output likelihood energy. |
| AC7–AC9 | Personally verified DSS premise plus inherited FKG/domain order; distinction between entrywise and Loewner orders; derivative constant one. |
| AC10–AC12 | Correct curvature matrix, entrywise constant four, normalized-law Poincare bound and global parity. |
| AC13–AC15 | Complete Jacobian comparison, transpose, semigroup covariance factor, inverse and score covariance bound; arbitrary fixed deleted-score extension. |
| AC16–AC18 | Exact original component-square expansion, every mass restored, common-output sum before PSD spectral comparison, correct rectangular-mark extension. |
| AC19 | Divergence factor \(-4f_k\), energy factor \(4t\eta_t\), and forest-only use of GL19. |
| AC20 | Complete-gradient factor \(4t\Xi_t\); trace loss is explicit and the example is scoped correctly. |
| AC21 | Exact signed moving tensor and inverse Gram factor; no replacement by the initial-matrix tensor. |
| AC22 | Quotient eigenfunction identity and its complete derivative with the original source. |
| AC23 and its unnumbered proof | Correct actual-density drift, residual, Bochner sign/factors, all ordered indices, cutoffs, favorable-time interval and unresolved residual estimate. |
| Source, revision, and author-boundary paragraphs | Reading scopes and actual dependencies distinguish adopted premises, background, and search-only topics; full v2 identity verified. |

The new paid result is a finite positive-time contracted-score estimate relative to the unchanged original Gram likelihood energy, and its divergence version. AC also supplies a valid trace-dependent full-gradient estimate and an exact lower-derivative Bochner interface. These statements have the asserted dimension-independent coefficients where explicitly stated; their remaining right-hand quantities have not been bounded by silently changing the normalization.

The following remain unpaid and are not defects concealed by the candidate:

- A graph- and original-scale-uniform upper bound on \(\mathcal L(t)\) for the general cyclic-graph class, or on each fixed-pair normalizer.
- A dimension-independent payment of GL11's full uncontracted matrix-score square, or its cancellation with the mass term.
- A comparison paying the signed moving \(H_C,H_D\) in the original actual kernel.
- A relative estimate for the combined Bochner residual in AC23.
- A passage of these currently unbounded quantities to a complete original observation record with the required uniform original-source normalization.
- The original fixed-small-positive-time \(T_0\)-relative upper, and the complete non-Gaussian conformal scaling-limit conjunction.

**Final mathematical verdict: PASS for the exact frozen AC-author-v2 main/source pair identified in Section 1.** The v1 transcription correction is resolved by a separately frozen version and a full reread. There is no outstanding mandatory mathematical repair. This review creates exactly one AC v2 independent nonauthor review, preserves all author freezes, and does not add predecessor or peer review votes.
