# Coordinating audit of the matched-reference likelihood and complete posterior chain

Ising 3.3.3, batch 46, 8 October 2026. This is the coordinator's reconstruction and adoption record. The coordinator participated in MG and authored MP; this document is not presented as another nonparticipating review. MG has the separate complete review by the current/mixing investigator, and MP has the separate complete review by the old-unit investigator. Their exact manuscripts, contributions, and original status text are preserved in the [frozen archive](../input/matched-reference/frozen-manuscripts.json).

## 1. Accepted result and the original-law quantifiers

The two new accepted papers are [MG](matched-reference-moment-budget.md) and [MP](matched-reference-complete-posterior.md). Their complete reviews are [MG review](review-matched-reference-moment-budget.md) and [MP review](review-matched-reference-complete-posterior.md). MG gives a finite-volume covariance-matched likelihood theorem, followed by a specific original SQ application. MP proves the complete posterior estimate for that same original experiment. Neither paper assumes the unproved labelled rooted-Hermite inequality, CJN all-order coupling monotonicity, a fixed power law, or a new scale selector.

Use the actual infinite-volume free zero-field critical nearest-neighbor Ising law, the existing SQ sequence, its positive Gaussian profile \(w\), \(W=\sum_xw_x\), \(X=\sum_xw_x\sigma_x\), \(\lambda=E[X\sigma_0]\), \(V=EX^2\asymp W\lambda\), and \(\delta=-\kappa_4(X)/(2V^2)\). The two records retain every microscopic observation:

\[
Y_x=\sqrt{s_x}\sigma_x+Z_x,\qquad
s_x=\alpha w_x/\lambda,\qquad
(B_x,B_x\sigma_x),\quad P(B_x=1)=\pi_x=\frac{s_x}{1+s_x}.
\]

Write \(A=\sqrt S G\sqrt S\), \(f=E[X\sqrt S\sigma]\), and \(q=f^\mathsf T(I+A)^{-1}f\), defined for the complete countable experiment by Hilbert-space projection. This is the common deterministic linear prediction energy. The erasure optimum also sees the complete random mask; no claim identifies \(q\) with the larger, possibly mask-dependent linear optimum. Let \(P_G,P_E\) be the full conditional-expectation energies. For \(0<\alpha\le\alpha_0\le1/64\) and every fixed integer \(m\ge2\), MP proves

\[
0\le\frac{P_G-q}{\alpha^3V}
\le C_m\delta^{1/(m+1)}+C\alpha^{-2}(2/3)^{2m},
\]
\[
0\le\frac{P_E-q}{\alpha^3V}
\le C_m\delta^{1/(m+1)}+C\alpha^{-2}(2/3)^{2m}
+C\frac{\sqrt{1+\log R}}{\alpha R}.
\]

Thus on any subsequence of this same SQ sequence for which the original \(\delta\to0\), at each fixed positive \(\alpha\) both normalized complete excess energies tend to zero: first take \(R\to\infty\) for each fixed \(m\), then \(m\to\infty\). The estimates do not assert that such a Binder-vanishing subsequence exists. They do not justify an arbitrary simultaneous schedule \(\alpha_R\to0\). The theorem closes the complete-degree tail in this specified bulk linear-target experiment; it supplies no positive lower bound on the actual gain.

## 2. Why the reference change removes the covariance-square logarithm

For a finite original diagonal channel, set \(u=\sqrt S\sigma\), \(C=I+A\), \(p=\mathcal L(u+Z)\), and \(Q=N(0,C)\). The DSS input is the entrywise bound \(0\le\operatorname{Cov}_H(\sigma_i,\sigma_j)\le G_{ij}\) for arbitrary real fields. It is not the generally stronger assertion \(\operatorname{Cov}_H\preceq G\). The Brownian reveal martingale for one spin gives \(E(E[\sigma_i\mid Y])^2\le\sum_js_jG_{ij}^2\). Orthogonality of the full predictor and its deterministic linear projection therefore yields the exact matched-score cancellation

\[
J(p\Vert Q)=\sum_i s_i(P_i-q_i)
\le\operatorname{Tr}A^2-\operatorname{Tr}\{A^2(I+A)^{-1}\}
=\operatorname{Tr}\{A^3(I+A)^{-1}\}\le\operatorname{Tr}A^3.
\]

Whiten only a finite window, write \(\nu=dp/dQ\) in standard Gaussian coordinates, \(h=\log\nu\), and \(\kappa=\|A\|<1\). The posterior covariance matrix \(B=\sqrt S\operatorname{Cov}_Y(\sigma)\sqrt S\) is positive semidefinite with \(0\le B_{ij}\le A_{ij}\). Bounding its quadratic form by that of \(A\) applied to the absolute values proves \(0\preceq B\preceq\kappa I\). Consequently

\[
\nabla^2h=C^{1/2}BC^{1/2}-A,
\qquad -\kappa I\preceq\nabla^2h\preceq\kappa I.
\]

The Fisher anchor at likelihood tilt one is at most \((1+\kappa)\operatorname{Tr}A^3\). For tilts \(t\in[-r,q_+]\), put \(b=\max(r,q_+)\) and assume \(b\kappa<1\). Their Poincare constant is at most \((1-b\kappa)^{-1}\). If \(M(t)=E_t|\nabla h|^2\), two Poincare applications give \(|M'(t)|\le2\kappa(1-b\kappa)^{-1}M(t)\). Propagating from tilt one and integrating the second derivative of \(\log E_\gamma e^{th}\), with its exact zero values at zero and one, gives both positive and inverse likelihood moments bounded by \(\exp(C_{r,q_+,\kappa}\operatorname{Tr}A^3)\). This does not claim every inverse order when \(r\kappa\ge1\).

On the original SQ sequence, \(\kappa\le\alpha\) and \(\operatorname{Tr}A^3\le C\alpha^3\). The last estimate follows from the already proved global normalized \(3/2\) kernel envelope. A two-vertex collision has exponent \(3/2<3\); a three-vertex collision has total exponent \(9/2<6\). The explicit nested discrete shell sum retains Gaussian tails and all repeated physical labels. The result is uniform in volume and scale. The older \(\operatorname{Tr}A^2\lesssim\alpha^2(1+\log R)\) bound for the pure-noise reference remains correct; it is not used as a uniform fixed-strength likelihood bound here.

## 3. Exact stronger-channel transfer, including the target correction

Take \(\rho=4\), \(C_\rho=I+\rho A\), and the stronger original diagonal observation. Couple it to the weak one by \(Y_1=\rho^{-1/2}Y_\rho+\sqrt{1-\rho^{-1}}Z'\). In the finite whitened reference coordinates the coupling is the reversible Gaussian operator with

\[
M=\rho^{-1/2}C_1^{-1/2}C_\rho^{1/2},\qquad
M^2=\frac{I+\rho A}{\rho(I+A)},\qquad
\|M\|^2\le17/65.
\]

The likelihood and target numerator separately transfer by \(\Gamma_M\). The target residual is more delicate. Write \(\bar f_\rho=\sqrt\rho C_\rho^{-1/2}f\), \(r_\rho=\nu_\rho(m_{X,\rho}-\bar f_\rho\cdot z)\), and \(a_\rho=(I-M^2)\bar f_\rho\). Gaussian integration by parts proves

\[
r_1=\Gamma_M B_\rho,\qquad
B_\rho=r_\rho+a_\rho\cdot\nabla\nu_\rho.
\]

The gradient term cannot be omitted. It follows from \(\Gamma_M(z\nu)=Mz\,\Gamma_M\nu+(I-M^2)\Gamma_M\nabla\nu\) and \(M\bar f_\rho=\bar f_1\). DSS bounds the Lipschitz constant of the odd posterior residual by \(C\sqrt{\alpha V}\). Gaussian Poincare on that residual and its square bounds its second and fourth moments. The corresponding score moment bounds use the matched Fisher anchor and the uniform Hessian estimate. Together with the positive likelihood moments they prove \(\|B_\rho\|_2^2\le C\alpha V\), without a hidden trace-square term.

The Hermite action of \(\Gamma_M\) now gives \(\sum_n3^n\|r_{1,n}\|_{\rm HS}^2/n!\le C\alpha V\). The separately archived, self-contained [Gaussian hypercontractive proof](../input/matched-reference/hypercontractivity-source.md) turns this into an \(L^3(\gamma)\) exponential tail. Holder with exponents \(3/2,3\) and the matched inverse moment \(E\nu_1^{-3}\le C\) controls the actual weighted posterior norm \(\int |r|^2/\nu_1\,d\gamma\). An unweighted \(L^2\) tail alone would not suffice for that change of weight.

## 4. Fixed degrees use the published FO tensors and exact pair cancellation

Let \(H=C^{-1/2}\), \(b=C^{-1}f\), and \(\widehat X=X-b\cdot u\). The coefficients of \(\widehat X\) satisfy \(0\le\widehat w_x\le w_x\). The proof uses the positive row-contraction operator \(K\) and \((I+K)^{-1}1=(I-K^2)^{-1}(1-K1)\); it does not assert that the whole inverse \((I+K)^{-1}\) is entrywise positive. The exact finite Taylor transform of the matched residual is

\[
\left[\sum_{k\ge2}\frac{\kappa(\widehat X,(tHu)^{2k-1})}{(2k-1)!}\right]
\exp\left[\sum_{r\ge2}\frac{\kappa((tHu)^{2r})}{(2r)!}\right].
\]

All covariance-pair blocks have canceled. This is used as a formal identity for each fixed Taylor coefficient; no uniform zero-free complex neighborhood is assumed. [FO18 and FO22](fixed-odd-degree-binder-budget.md), reconstructed in the [exact interface checkpoint](../input/matched-reference/fo-tensor-interface.md), supply the nonrooted \(C_r\alpha^{2r}\) tensor bound for \(r\ge2\) and the rooted \(C_k\alpha^{2k-1}V\delta^{1/(k+1)}\) bound. The latter uses the original absolute source fold, so \(|\widehat w|\le w\) suffices and \(\delta\) remains the defect of the original \(X\). Tensor contractions and the finite number of set partitions at each fixed order give the required \(C_m\alpha^3V\delta^{1/(m+1)}\) low-degree bound. Constants may depend on \(m\); no all-order labelled coefficient inequality is smuggled in.

Combining this fixed-degree bound with the previous exponential weighted tail gives the Gaussian theorem. The already published [EG comparison](complete-posterior-energy-comparison.md), with its SQ sharpening in [GLM](gaussian-likelihood-moment-budget.md), gives the erasure term. That comparison includes the full mask, arbitrary intermediate pins, and the complete background record.

## 5. Exhaustions, review roles, and the remaining original question

All score, tilt, and Mehler calculations are first finite. The free outer volume is exhausted before invoking the actual infinite-volume FO bounds. Positive sources are then truncated and restored in \(L^2\). At each fixed scale, increasing observation windows use the one consistent countable Gaussian covariance \(I+A\) in the original observation coordinates. Uniform positive moments make the window likelihood martingale uniformly integrable, and inverse moments make its limit positive. Conditional expectations and deterministic linear projections converge in their own increasing closed subspaces. No claim treats a sequence of changing finite whitenings as a single coordinate martingale; no higher Ursell domain monotonicity is used to pass FO to the limit.

Root read all 356 LF of the MG author, all 244 LF of its review, all 344 LF of the MP author, and all 253 LF of its review, as well as the exact 103-LF FO interface. The full CH author and full independent review had been read previously; its entire Section 4 was freshly re-read for this adoption. The fresh primary DSS read is Section 1's precise arbitrary-field statement and normalized consequence, not a new claim to have audited all of its Section 2 proof. Earlier broader primary audits retain their original recorded scope. See the [source audit](../input/matched-reference-source-audit.md) and [manifest](../input/matched-reference-source-manifest.json).

MG's current/mixing reviewer did not participate in the new matched-reference proof and did not use the later MP manuscript. MP's old-unit reviewer had reconstructed the already published FO interface but did not participate in the new reference/Mehler argument or use the native quick check. Those earlier authorship and source-review roles are explicitly disclosed. Both complete reviews found no mandatory mathematical repair. Adoption adds navigation and scope banners only; every mathematical body remains byte-for-byte recoverable.

The original three-dimensional non-Gaussian conformal scaling-limit problem remains open. In particular, no native positive Binder amplitude, fixed pure-power full-field limit, uniqueness across all real meshes, or special conformal covariance is obtained. Original CP17 concerns retained separating-boundary records and every bounded-Lipschitz macroscopic target. This bulk positive linear-target theorem is not that statement. Density convergence, smooth-record approximation, and general-target extensions are separate successors and are not premises or adopted conclusions of batch 46.
