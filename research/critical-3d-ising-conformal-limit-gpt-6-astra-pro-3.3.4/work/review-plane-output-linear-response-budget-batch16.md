# Independent review of complete plane linear prediction and the residual response

2026-10-08 UTC, batch 16. Reviewer: root. Author: plane16. **PASS for the exact LR v1 identified below, with LR27?–LR28? retained as unproved conditions.** No author correction was requested. The entire 329-LF manuscript, including its complete finite-to-infinite passage, Gaussian candidate qualification, full-plane reflection application and source boundaries, was read and independently reconstructed. One truncated display range in the initial tool output was explicitly reread before this decision.

Reviewed [LR v1](plane-output-linear-response-budget-batch16.md): 25,519 UTF-8 bytes / 329 literal LF; SHA-256 `1d1ec7d5b18261b812bd3db0a626be4cbca9e38d0628437e35c4430ed493b5e2`; Git blob `5fea82be8f215901e9b72fb593cdf442ea06b95b`. It agrees exactly with the author's preserved v1 snapshot. The historical pending-review banner remains a freeze record; this separate document supplies current adoption.

Root did not develop LR6–LR30 before receiving the author derivation. Root previously authored the adopted QT ancestor and independently reviewed PC in batch 15, identifying its logical wording repair. Those prior roles remain disclosed: this is an independent review of the new LR deductions, not a new independent vote on root's QT proof. The standard finite Bayes innovation mechanism is credited, including its overlap with peer JD; no historical priority claim is made for that mechanism or for linear regression.

## 1. Objects, sources and the exact scope of this audit

The new theorem concerns the original critical nearest-neighbor free Ising state, its existing SQ radii, and its actual variance normalization \(V_R\). The target is a fixed nonnegative smooth compact smear in the strict positive half-space, with a positive distance from the plane. The observation profile is either a fixed nonzero nonnegative smooth compact profile or the full Gaussian plane profile. A compact profile supplies its stated patch; the full separating-plane conclusion in LR29–LR30 is used only for the Gaussian profile.

For the new proof this reviewer freshly read the entire published PC main (361 LF) and complete PC review (76 LF), and the entire peer PD main (236 LF) and complete PD review (287 LF). PD's exact infinite-plane conditional product, including its uniform outer-boundary passage, was reconstructed below. QT is an adopted authored input; its actual source/scale definitions, QT10 envelope, QT25–QT28 covariance identification and QT36 half-jump passage were reread at literal ranges 1–108, 226–263 and 328–351. The QT review was not freshly reread in full in this subtask. The recorded earlier adoption and author/reviewer roles are not replaced by a false new ancestry audit.

The complete JD main (208 LF) was freshly read to compare the mathematical objects and their true output weights. Its companion review was not freshly read by root here; plane16's separate ledger records its complete author-side read. Accordingly root does not add a new independent adoption of JD's entire theorem. JD is not a premise of the target-residual identity. The companion MD main was read in full by root, while its final independent review is separately assigned. The other PS/CL/EH/DV bodies and reviews listed by plane16 are not represented as freshly read by this reviewer. Those author-side reading scopes remain separate.

The exact identities and read ranges are bound in the batch source index via `root16-lr-review-sources.json`. PC, PD and QT caches were independently rehashed and checked against the complete fixed `dd00d5dfbfb0e0529e90ae11a09eb07062a8cdaa` tree. JD was checked against the later complete `d7ce0b949db860c7a5d6458c148b97fc6431edb0` tree. The present finite martingale proof is analytic; no finite graph experiment or numerical scaling claim is used.

## 2. Every original coordinate and the erasure normalization

Write \(F_R(i)=E[Z_R\sigma_i]\). The deterministic nonnegative coefficient bound \(c_{R,x}\le C_fw_R(x)/\sqrt{V_R}\), original Gaussian convolution, and natural plane calibration give
\[
 a_R=\sum_iq_iF_R(i)^2
 \le C\frac{\lambda_R^2}{V_R}\frac{R^3}{\lambda_R}\le C.
 \tag{LRR1}
\]
This uses the actual profile of bulk height of order \(R\). No bounded-height experiment is substituted. Both the compact and Gaussian profiles have finite precision sum at each fixed \(R\), and the covariance operator \(\mathsf K_R\) is positive with norm exactly one by its defining normalization.

For the erasure coordinate \(U_i=\sqrt{\alpha q_i}B_i\sigma_i/\pi_i\), its mean is zero and its diagonal second moment is \(\alpha q_i/\pi_i=1+\alpha q_i\). At different sites the independent flags leave \(\alpha\sqrt{q_iq_j}G(i-j)\). The covariance with \(Z_R\) is \(\sqrt\alpha\,v_R(i)\). These calculations match the Gaussian coordinates exactly. Global spin flip also makes every centered flag orthogonal to the target and every signed revealed coordinate, including its own site. Thus adding linear combinations of the flags cannot improve the linear predictor. Their nonlinear information is still part of the complete erasure posterior.

Finite-coordinate spans are unchanged by these nonzero deterministic coordinate rescalings. Their \(L^2\) closure is the image of all \(\ell^2\) coefficients under the bounded covariance form \(I+\alpha\mathsf K_R\). This map is also bounded below by the \(\ell^2\) norm, so its image is closed. Consequently minimizing the entire quadratic error, with no finite-test restriction, gives the coefficient \(\sqrt\alpha(I+\alpha\mathsf K_R)^{-1}v_R\) and exactly LR8. A countable Gaussian noise need not be an \(\ell^2\)-valued random variable for these \(L^2\) linear functionals to exist. In the erasure experiment the almost surely finite success set also does not imply a finite expected squared norm of the rescaled record; the manuscript uses the correct covariance interpretation.

The upper bound in LR9 needs the stated nonnegative spin coefficients. For every actual previous-coordinate hybrid, pinning the next spin to plus or minus and applying the adopted DSS half-jump comparison bounds the target half-difference by its original \(F_R(i)\). Erasure gain is at most \(\pi_iF_R(i)^2\le\alpha q_iF_R(i)^2\); scalar Gaussian gain is at most \(\alpha q_iF_R(i)^2\). Orthogonal reveal increments, first for finitely many coordinates and then by conditional-projection convergence, sum to \(P_C\le\alpha a_R\). The variance bound is a separate projection inequality. Subtracting LR8 gives
\[
 \alpha a_R-L_R(\alpha)
 =\alpha^2\langle v_R,\mathsf K_R(I+\alpha\mathsf K_R)^{-1}v_R\rangle
 \le\frac{\alpha^2}{1+\alpha}a_R,
 \tag{LRR2}
\]
because \(k/(1+\alpha k)\le1/(1+\alpha)\) for \(0\le k\le1\). This proves LR10 for all finite strengths, with a useful small-strength consequence only. It is not a bound tending to zero as strength increases. For a general signed target, the exact linear formula remains valid, but replacing its positive envelope by its signed covariance vector in the half-jump upper bound would be unjustified; LR explicitly excludes that use.

## 3. The vector limit is additional to the operator limit

The adopted PC norm convergence is under the cell isometry that takes a lattice coefficient to \(R\) times that coefficient on a cell of area \(R^{-2}\). Thus the embedded normalized matrix is \(A_R/\tau_R\), with \(A_R\to A_\zeta\) in operator norm and \(\tau_R\to\tau>0\). This proves LR12 without any new scale selection.

For the new target vector the normalization must be checked independently. The exact identity at cell values is
\[
 \frac{R\sqrt{\zeta_R}}{\sqrt{\lambda_R^\zeta}\sqrt{V_R}}
       \sum_x f(x/R)G(x-i)
 =\tau_R^{-1/2}\sqrt{\zeta_R}\,
       \frac{R^3}{V_R}\sum_x f(x/R)G(x-i).
 \tag{LRR3}
\]
The fixed distance of the source from the plane puts every compact source/plane pair in an off-diagonal covariance region. The local uniform convergence of \(R^6G/V_R\), followed by the three-dimensional Riemann sum with mesh volume \(R^{-3}\), therefore gives exactly the stated potential \(\psi_f\). The source-potential bound gives a constant upper bound for \(\psi_R\) over the entire plane. Multiplication by the square root of the compact or Gaussian profile supplies an integrable squared tail, uniform on the scale tail. This proves the \(L^2\) vector convergence LR15. An operator limit alone would not have supplied it.

Both ambient resolvents have norm at most one. Their difference is bounded by \(\alpha\|U_R\mathsf K_RU_R^*-\mathsf B\|\). On the cell subspace the ambient resolvent is the embedded lattice resolvent, while the embedded vector is zero on its orthogonal complement. The operator and vector convergence hence prove LR16, uniformly over every fixed compact strength interval including zero. Combining \(a_R\to a\) with LRR2 gives the ordered small-strength statement LR17 for the **complete** nonlinear records. It does not imply their convergence at a fixed positive strength.

To identify the limit at infinite strength, start with smooth tests compactly supported in \(\Omega=\{\zeta>0\}\), where \(\sqrt\zeta\) and its reciprocal are smooth. The map \(u\mapsto\tau^{-1/2}T(\sqrt\zeta u)\) extends by the bounded covariance form to all \(L^2\) coefficients on \(\Omega\); it is zero on the complement. These smooth supported coefficients are dense. Conversely any smooth compact trace test \(g\) in \(\Omega\) is obtained with \(u=\sqrt\tau\,g/\sqrt\zeta\). The two closed linear spans therefore agree. This argument covers zeros of a compact profile without asserting smoothness of its square root across that zero set.

For a covariance eigenvector of zero eigenvalue the associated trace random variable has zero \(L^2\) norm and has zero covariance with the target. For finite positive-eigenvalue subsets, the projection energy is \(\sum |v_j|^2/\beta_j\le\operatorname{Var}\Phi(f)\). Increasing those subsets gives LR18 without a spectral gap. The nonlinear trace conditional expectation can have greater energy. Equality follows under a jointly Gaussian bulk/trace law, but Gaussianity is not assumed elsewhere in the new theorem.

## 4. The exact finite original-output martingale

Fix the finite graph, finite observation set, bounded centered target and terminal time \(t\). The drift experiment is \(O_s=s\xi+B_s\). Its whole observed path up to \(s\) is sufficient through the endpoint because the signal is constant. In the Ising experiment \(\|\xi\|^2=\sum_iq_i\) is independent of the spins, so its exact posterior is the original spin prior tilted by the real field \(h_s=\sqrt Q O_s\). The deterministic self-likelihood term cancels from normalized spin probabilities. No alternative spin graph is present.

Differentiating those finite normalized Bayes weights gives \(dm_A=\operatorname{Cov}_{h_s}(A,\xi)\cdot dW_s\), where \(W_s=O_s-\int_0^sm_\xi(u)du\) is the original innovation. Its conditional drift is zero and its quadratic covariance is the identity times \(ds\), so the finite-dimensional martingale characterization identifies standard Brownian motion. Bounded signals on a fixed finite time interval justify Itô isometry. These finite bounds are not claimed uniform in volume or scale.

The covariance of \(O_t\) is \(t(I+t\mathsf K)\), while its target covariance is \(tv\). Hence the exact best linear predictor is \(\ell_t=r_t\cdot O_t\), with \(r_t=(I+t\mathsf K)^{-1}v\). The key point is to condition this **terminal** linear predictor at an intermediate time:
\[
 E[O_t\mid\mathcal F_s]=O_s+(t-s)m_\xi(s),\qquad
 M_s=E[Z-\ell_t\mid\mathcal F_s]
     =m_Z(s)-r_t\cdot[O_s+(t-s)m_\xi(s)].
 \tag{LRR4}
\]
At zero time its mean is zero; at terminal time it is the nonlinear predictor minus its complete linear projection. In differentiating the bracket, the drift \(m_\xi ds\) from \(dO_s\) cancels the derivative \(-m_\xi ds\) of its remaining-time factor. Its stochastic part is \([I+(t-s)\operatorname{Cov}_{h_s}(\xi)]dW_s\). Thus the residual martingale coefficient is exactly
\[
 \operatorname{Cov}_{h_s}(Z,\xi)
 -(t-s)\operatorname{Cov}_{h_s}(\xi)r_t-r_t
 =\operatorname{Cov}_{h_s}(Z-(t-s)r_t\cdot\xi,\xi)-r_t.
 \tag{LRR5}
\]
This independently reconstructs LR22–LR24, including the signed corrected target. Omitting the correction or bounding it as an unsigned original source would change the claimed identity. Orthogonality of the complete linear projection makes \(E M_t^2=P_G(t;Z)-t\langle v,r_t\rangle\). Itô isometry therefore gives precisely LR25, with the **original output expectation** and all finite strengths. Zero rates and singular covariance cause no inverse problem because the inverse is \(I+t\mathsf K\).

For the algebraic Gaussian-prior check, the conditional covariance vector is \((I+s\mathsf K)^{-1}v\) and the conditional signal covariance is \(\mathsf K(I+s\mathsf K)^{-1}\). Inserting \(v=(I+t\mathsf K)r_t\) into LRR5 gives zero identically. This checks the time correction and sign; it is not evidence that the critical field is Gaussian. The general finite identity is a standard Bayes martingale deduction newly applied here to the complete target-linear residual, rather than a claimed new filtering principle.

## 5. Volume, record exhaustion and the actual remaining tail

At a fixed \(R,t\), the target has finite lattice support. Fix a finite observation set and use finite free outer boxes, keeping the original fixed-scale normalization and rates. The finitely many relevant spin probabilities converge to the prescribed free state. Appending their fixed Gaussian kernels preserves joint total variation; bounded-target posterior energies therefore converge. The finite covariance vector and matrix converge as well, giving convergence of their nonsingular linear regression expression. Consequently the **entire** nonnegative integral has a limit through its exact energy identity.

Next exhaust the observation set in that same infinite state. The conditional-prediction energies increase to the complete energy, and the finite linear spans increase to the closed full-coordinate linear space. Their two monotone limits identify the limit of their difference. The difference need not be monotone. No convergence of the time-dependent integrand, exchange of a derivative with a critical limit, or unconditional interchange of these integrals is asserted. This is exactly the safe meaning of LR26. All these limits precede changes of \(R\) and strength.

At fixed \(t\), LR16 gives \(\limsup_R P_G(R,t)=L(t)+\limsup_RN_G(R,t)\). The first term has a finite increasing limit. The left side is increasing and bounded in \(t\), so the difference also has a limit in \(t\), even though the finite-scale residual itself need not be monotone. Therefore PC28 is exactly equivalent to LR27? with allowance \(P_T-L(\infty)\). PC's separately proved finite-trace lower bound supplies the reverse tail inequality but cannot pay the missing upper inequality. Under a Gaussian candidate the allowance is zero; otherwise discarding it would require additional trace linearity. The stronger condition \(N_G(R,t)\to0\) for each fixed \(t>0\) is sufficient, and remains unproved.

The inherited all-strength comparison is \(P_E(R,\nu t)\le P_G(R,t)\), where the erasure probabilities remain their actual rational ones. Thus the Gaussian PC28 bound would imply the erasure bound after the declared limits. Neither the comparison nor the common initial slope proves that bound. The original scalar output law, rather than an escort/current law, remains in every new residual expression.

## 6. The exact full-plane hard energy and its nonzero possible excess

The adopted PD proof supplies more than finite reflection symmetry. Its full text and complete review control finite half-box laws uniformly over every plane pattern and every admissible outside field. A common monotone coupling and DSS bound their fixed local TV differences by the full-box plus magnetizations. The established vanishing critical magnetization sends that deterministic error to zero. In the actual DLR state the two outside configurations can remain correlated: first replace their two local kernels with the common free-outer kernels using the uniform bound, then condition only on the plane, and only then pass to the limit. This proves the original full microscopic half-space conditional product. The new application uses that result at each fixed \(R\), not an unproved weak-limit continuity of a whole boundary conditional expectation.

For the strict-half-space linear \(Z_R\), PD therefore gives \(P_H(R)=E[Z_R\theta Z_R]\). On the already chosen bulk subsequence both smears have joint convergence and uniform fourth moments, so their product expectation converges to the stated \(H\). The limiting joint bulk/trace law is reflection invariant, and the trace is fixed by reflection. Testing conditional means against every bounded trace-measurable function shows the two target conditional means agree. Hence
\[
 H-P_T=E\operatorname{Cov}(\Phi(f),\Phi(f\circ\theta)\mid\mathcal T)\ge0.
 \tag{LRR6}
\]
The sign is an averaged projection consequence; pointwise conditional association is not assumed. This removes the hard-energy limsup for this fixed linear target and full plane. It neither treats a compact observed patch as a separator nor makes the average zero. Even LR27? alone would only identify the common soft/hard tail as that excess. A separately vanishing deletion-screen mean together with PC28 would make it zero, but concentration around an unknown mean does not provide that mean limit.

## 7. Cross-route boundaries and adoption

JD differentiates a source-component-weighted covariance-deletion Hilbert–Schmidt budget. Its true squared likelihood, deleted prior's innovation drift and tensor-score cross term are essential to that different expression. LR instead applies the same standard finite original Bayes mechanism to a fixed target's optimal linear residual. It has no deleted prior, component sampling, alternative partition ratio or escort. Its exact time integral is not a solution of JD's positive-time stability condition. Root's full JD-main comparison confirms this distinction without claiming a fresh full review of JD's ancestry.

The companion microscopic information result likewise does not pay the new integral: a deterministic small set of spins is different from a macroscopic smear and a covariance vector indexed by the whole increasing plane. The signed strength-dependent correction in LRR5 makes a naive summation of positive local bounds still less applicable. Covariance-operator convergence by itself supplies no Loewner domination for arbitrary field-dependent posterior operators.

All LR1–LR30 are accepted in their stated roles: exact identities and limits where proved, and explicit conditions where marked with question marks. No numerical rerun is necessary for this analytic proof. No old proof, other unit, navigation file or remote object was changed during the audit. Complete-record trace sufficiency, the vanishing average in LRR6, a positive original normalized connected four-point amplitude, the fixed pure-power full-real-mesh non-Gaussian field and the original full conformal limit remain open.
