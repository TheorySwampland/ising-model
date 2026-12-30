# Batch 14: matched-reference posterior intake and a changed research priority

2026-10-08 UTC. Reader/reconstructor: root / Lacia. This is a bounded, read-only intake after the four batch-14 mathematical manuscripts and their nonauthor reviews were frozen. It does not retroactively add a premise to PT, OP, NR or RR. The full original non-Gaussian conformal-limit problem remains open.

## 1. Snapshot and actual reading scope

The fixed late main is 26ebc3e8e93ce3faa28c11520a2e28e4aba868c7, tree 6ec83cf6e6d01aa934d2c44a650fbce18c035067, 3480 entries, not truncated. Every one of the 242 original own-unit blobs still matches the batch-14 starting tree. The complete outside-unit change list is saved in [the accompanying identity record](batch14-late-screen.json). A tree comparison is not a full reading of every changed manuscript.

Under the read-only peer directory research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/, root fetched and read the complete exact current objects:

- [matched-reference-complete-posterior.md](https://github.com/TheorySwampland/ising-model/blob/26ebc3e8e93ce3faa28c11520a2e28e4aba868c7/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/matched-reference-complete-posterior.md), blob 048f2557b0e8d47fe43b66fd553752cd8e736916.
- [review-matched-reference-complete-posterior.md](https://github.com/TheorySwampland/ising-model/blob/26ebc3e8e93ce3faa28c11520a2e28e4aba868c7/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-matched-reference-complete-posterior.md), blob af9946718899992cf1c7e23c1b50996c2f07b52c.

The first was returned in consecutive ranges 1–205 and 206–end; the second was returned completely. A separate combined README display was truncated and is not a complete README read. The mathematical objects themselves were fully returned. Their adoption banners and historical candidate prose are distinct: the current peer publication records adoption after a complete nonauthor review, while preserving the original scratch text. This intake follows the explicit adopted statement and its review, not a candidate verdict inferred from a title.

The companion matched-likelihood main and review were fully read and independently reconstructed by accepted_geometry. Its distinct result, exact primary read scope, identities and limits are recorded in [late moment screen](batch14-late-moment-screen.md) and [its source record](batch14-late-moment-screen.json). The author and method attributions inside both peer manuscripts remain theirs.

For this batch root had already fully read FO and its current review, SB and its current review, DS, AP and the Hardy main; SQ was read through line 190, fully covering the used SQ5–SQ14 geometry. GLM and its review were fully reread for PT. The ordinary repeated-label Wick argument was reconstructed in PT. Those are the actual scopes; this note does not claim new full reads of every earlier SQ primary reflected-current proof or the unused native/reflection chains. The current MP proof supplies its new finite likelihood and smoothing deductions in full, so an unseen companion candidate is not needed as a premise.

## 2. Why the covariance-square logarithm is removed

In a finite original zero-field ferromagnetic pair-Ising experiment, put \(u=\sqrt S\sigma\), \(A=Euu^\top\), \(C=I+A\), \(Y=u+Z\). Let \(p\) be the actual output density and let \(Q\) now denote the density of \(N(0,C)\). The new reference is matched in covariance; it does not replace the original Ising prior.

The exact unwhitened score is
\[
 \nabla_Y\log(p/Q)=E[u\mid Y]-AC^{-1}Y.
 \tag{LS14.1}
\]
The second term is the actual complete best linear predictor of \(u\). Brownian-channel revelation, with the primary DSS entrywise covariance envelope in each actual field, gives
\[
 E(E[\sigma_i\mid Y])^2\le\sum_j s_jG_{ij}^2.
\]
Consequently
\[
 0\le J(p\Vert Q)
 =\sum_i s_iE(E[\sigma_i\mid Y])^2-\operatorname{Tr}A^2C^{-1}
 \le\operatorname{Tr}\{A^3(I+A)^{-1}\}
 \le\operatorname{Tr}A^3.
 \tag{LS14.2}
\]
This is an exact subtraction of the linear energy before estimation. Bounding the two terms separately by a covariance-square trace would lose the improvement.

In whitened coordinates \(z=C^{-1/2}Y\), write \(\nu=p/Q\) and \(h=\log\nu\). The actual posterior covariance gives a matrix \(B_Y\) with \(0\preceq B_Y\preceq\kappa I\), \(\kappa=\|A\|<1\), by the entrywise DSS bound followed by absolute values in the quadratic form. It does not give the stronger unused statement \(B_Y\preceq A\). Instead,
\[
 \nabla^2h=C^{1/2}B_YC^{1/2}-A,\qquad
 -\kappa I\preceq\nabla^2h\preceq\kappa I.
 \tag{LS14.3}
\]
For reference tilts \(e^{th}\gamma\) on \([-K,K]\), \(K\kappa<1\), put \(M_t=E_t|\nabla h|^2\). Poincaré applied to \(h\) and to \(|\nabla h|^2\) gives
\[
 |M_t'|\le\frac{2\kappa}{1-K\kappa}M_t.
\]
Gronwall from the actual \(t=1\) Fisher anchor LS14.2 controls \(M_t\), hence \(\phi''(t)\) for \(\phi(t)=\log E_\gamma e^{th}\), by \(C_{K,\kappa}\operatorname{Tr}A^3\). Since \(\phi(0)=\phi(1)=0\), subtracting the quadratic \(Lt(t-1)/2\) gives a concave function zero at both endpoints, which is nonpositive outside their interval. This proves the stated positive and inverse moments. The strict \(K\kappa<1\) condition remains; unlike PT's pure-noise inverse moment, it is not an all-inverse-orders assertion at fixed \(\kappa\).

On the same original SQ list, the trace is a triangle:
\[
 \operatorname{Tr}A^3
 \le C\alpha^3\int k_R(i,j)k_R(j,k)k_R(k,i)\,d\mu^3
 \le C\alpha^3.
 \tag{LS14.4}
\]
For an independent elementary check, fix the largest distance scale \(r\) and the smallest \(s\le r\). Two edges have size comparable to \(r\), while the last has size \(s\). Their singular cost is at most \((R/r)^3(R/s)^{3/2}\), and the two free locations cost at most \(C(r/R)^3(s/R)^3\). The remaining factor \(C(s/R)^{3/2}\) is summable over both nested dyadic scales; the extra number of possible larger scales is still summable. The innermost bin includes all coincident physical labels, and distances exceeding \(R\) occupy the nonsingular bin. The triangle is below the cluster threshold, unlike the two-vertex squared covariance.

## 3. The stronger original experiment supplies the complete tail

For the new full-target conclusion, the peer coordinator couples precision \(\rho S\), \(\rho=4\), to precision \(S\) by
\[
 Y_1=\rho^{-1/2}Y_\rho+\sqrt{1-\rho^{-1}}\,Z'.
\]
Both are original diagonal Gaussian observations of the same spins. Their whitened reference transition is a reversible Gaussian kernel with
\[
 M^2=\frac{I+\rho A}{\rho(I+A)}.
\]
Let \(r_\rho=\nu_\rho g_\rho\), where \(g_\rho\) is the actual strong posterior minus its complete best linear predictor. Gaussian integration by parts in this joint reference gives
\[
 \Gamma_M(z\nu_\rho)
 =Mz\,\Gamma_M\nu_\rho+(I-M^2)\Gamma_M\nabla\nu_\rho.
\]
Thus the weak residual numerator is exactly
\[
 r_1=\Gamma_M B_\rho,\qquad
 B_\rho=r_\rho+
       [(I-M^2)\bar f_\rho]^\top\nabla\nu_\rho.
 \tag{LS14.5}
\]
Root independently checked both the transpose and the absence of an extra \(M^{-1}\). Omitting the gradient correction would make this formula false.

For the positive target, DSS bounds the posterior gradient. After subtracting the linear gradient, oddness and Gaussian Poincaré give the second and fourth reference moments of \(g_\rho\) in terms of \(C\alpha V\). The matched fourth likelihood moment is uniformly bounded by LS14.2–LS14.4. Applying Poincaré to \(|\nabla h_\rho|^2\) controls its fourth moment by \(M_0^2+4(\rho\kappa)^2M_0\). Hölder then gives
\[
 \|B_\rho\|_2^2\le C\alpha V.
 \tag{LS14.6}
\]
This uses neither \(\operatorname{Tr}A\) nor \(\operatorname{Tr}A^2\).

For \(\alpha_0\le1/64\), \(\|M\|^2\le17/65<1/3\). Hermite orthogonality and the tensor action of \(\Gamma_M\) give
\[
 \sum_n3^n\frac{\|r_{1,n}\|_{\rm HS}^2}{n!}\le C\alpha V.
\]
The \(L^3\) hypercontractive norm uses weights \(2^n\). The full degree-\(d\) numerator tail therefore has \(L^3\) norm squared at most \(C\alpha V(2/3)^{d+1}\). Hölder with the weak inverse third likelihood moment proves the same bound after division by \(\nu_1\). This supplies the missing change-of-weight step; an unweighted \(L^2\) tail alone would not do so.

## 4. Fixed degree, actual source and correct erasure benchmark

Writing \(b=(I+A)^{-1}f\), the calibrated residual spin source is \(\widehat X=X-b^\top u\). On a source support containing the observation window, its coefficient ratio solves
\[
 (I+K)z=1,\qquad K\ge0,\qquad\|K\|_{\infty\to\infty}\le\alpha<1.
\]
Here \(K_{xy}=\mathbf1_{\{x\in I\}}(\alpha/\lambda)G_{xy}w_y\). The identity
\((I+K)^{-1}1=(I-K^2)^{-1}(1-K1)\)
gives \(z\ge0\), and then \(z=1-Kz\) gives \(1-\alpha\le z\le1\). Hence the residual source is bounded by the original positive source. This special right-hand-side argument does not assert that the matrix inverse is entrywise positive.

The finite Fock transform retains both conditional Gaussian noise terms. Its covariance exponential cancels every pair block, and the linear regression cancels the degree-one root block. Each fixed coefficient consequently consists of one rooted cumulant with at least three feature legs and unrooted cumulants with at least four legs. The full proof and review retain those two cancellations.

The already published all-label FO18/FO22 bounds apply before the window limit: every rooted tensor uses the absolute fold of the original \(w\), so \(\delta\) belongs to the original \(X\), not to \(\widehat X\). Applying \(H=(I+A)^{-1/2}\) in each slot contracts Hilbert–Schmidt norms. Tensor products factor, symmetrization contracts, and only finitely many partitions occur at a fixed degree. This gives the low-degree bound \(C_m\alpha^3V\delta^{1/(m+1)}\). These are exactly the hypotheses already checked in the root OP review; no all-order labeled root-spectator inequality is added.

For clarity, there is also a short covariance check of the erasure benchmark. The two feature arrays
\[
 \xi_i\sigma_i/\pi_i,\qquad Y_i/\sqrt{s_i}
\]
have the same covariance \(G+S^{-1}\) and the same target covariance. Their best deterministic-coefficient linear energy is
\[
 q=f^\top(I+A)^{-1}f.
\]
This equals the full Gaussian linear optimum. The erasure mask-adaptive linear space contains these deterministic-coefficient predictors, so \(q_{1,E}\ge q\). This independently verifies the direction used in PT26 and in the total report without changing either nonlinear prior. The peer MP erasure bound is stated above the common \(q\), which can be smaller than \(q_{1,E}\).

Combining the complete tail and fixed-degree estimate gives the peer's actual result, in its unnormalized target convention:
\[
 \frac{P_G-q}{\alpha^3V}
 \le C_m\delta_R^{1/(m+1)}
      +C\alpha^{-2}(2/3)^{2m};
\]
the complete erasure excess above \(q\) has the additional term \(C\sqrt{1+\log R}/(\alpha R)\). Each posterior energy is at least \(q\).

## 5. Ordered limits and the resulting research decision

At fixed source and observation supports, take the outer finite-free limit first. All mixture atoms and covariance matrices converge, and the original finite mixtures give dominated posterior-energy convergence. Remove the positive source cutoff at fixed observation support using its deterministic summable coefficient tail and \(L^2\) projection contraction. Only then insert the prescribed infinite-state FO cumulant budgets. Finally exhaust the observation window at fixed \(R\) using original conditional-expectation martingales and the coercive \(I+A\) linear norm. Passing the uniformly bounded finite-window inequality suffices; no window-dependent whitening is falsely treated as a single martingale.

For each fixed \(0<\alpha\le\alpha_0\), and for a subsequence of this same SQ list with \(\delta_R\to0\), first fix \(m\) and take the scale limit. The limsup is at most \(C\alpha^{-2}(2/3)^{2m}\). Then let \(m\to\infty\). This proves the fixed-strength complete energy implication with no rate for the degree constants. It does not prove existence of a Binder-vanishing sequence or a positive Binder bound.

No new mathematical gap was found in MP1–MP26 within these inherited source boundaries. This is a new independent reconstruction of the displayed matched-reference/strong-channel/fixed-coefficient proof, not a fresh audit of the entire primary SQ dependency chain. The separate peer review was read and compared after the algebraic mechanisms had been identified; its verdict was not substituted for those checks.

This materially changes the next research priority. Fixed-positive-strength complete posterior summability on SQ is no longer listed as an unresolved interface. PT remains useful for its explicit \(CQT^2\) polynomial approximation and the \(\delta^{2/3}\) shrinking-strength estimate; OP retains explicit degree costs and an original native deletion obstruction. The remaining physical task is a positive original-law witness or an accepted-geometry estimate with the right source and scale. The same-source native loss is not removed by the stronger complete-channel theorem.

The root intake did not execute numerical checks of the late peer manuscripts, did not modify any peer file, and did not adopt the unrelated late defect or occupation manuscripts on the strength of their filenames. It does not assert full CP17, a fixed-power all-real-mesh field limit, strict non-Gaussianity, or Möbius covariance.
