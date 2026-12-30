# A quantitative matched-reference cubic reduction without the logarithmic tail cost

2026-10-08 UTC, research batch 13. Author: root. **New combination candidate, pending non-author review.** The original full conformal-limit problem remains open. This note was written after the publication refresh at `26ebc3e8e93ce3faa28c11520a2e28e4aba868c7` revealed 3.3.3's already adopted matched-reference MG/MP theorems. Their reference change, Fisher cancellation, triangle budget and exact matrix Gaussian transfer are credited to those papers. Root read both complete mains and their coordinating audit and reconstructed the displayed arguments before making the combination below.

The additional step here is to amplify the precision by \(\rho=\eta/\alpha\), with \(\eta\) fixed, use the complete **fifth-and-higher** tail, and retain the existing \(\delta^{2/3}\) cubic source bound. It combines MG/MP with this batch's earlier [PT](gaussian-complete-posterior-tail.md) and [PC](full-posterior-cubic-reduction.md); it is not a claim to have preceded MG/MP's fixed-strength complete-posterior theorem. The earlier pure-noise-reference proofs remain valid and frozen. The same variable-amplification combination was independently rederived by posterior13 during the late source intake after this draft was written; that contribution check is not its non-author review.

## 1. Statement on the unchanged experiment

Use the original full Gaussian source, original SQ radii, parameters and complete prediction gains of [BF1–BF2](binder-only-complete-response.md):

\[
X=\sum_xw_x\sigma_x,\quad w_x=e^{-|x|^2/(2R^2)},\quad
V=EX^2,\quad\lambda=E[X\sigma_0],\quad
\delta=-\kappa_4(X)/(2V^2),\quad L=1+\log R,
\]
\[
s_i=\alpha w_i/\lambda,\quad\pi_i=s_i/(1+s_i),\quad
\Delta_G=P_G-q_G,\quad\Delta_E=P_E-Q_{1,E}.
\]

**Theorem MF.** There are fixed \(C,R_0,\alpha_0>0\) such that for every retained SQ radius \(R\ge R_0\) and every \(0<\alpha\le\alpha_0\),

\[
\boxed{\quad
0\le\frac{\Delta_G}{\alpha^3V}\le C(\delta^{2/3}+\alpha^2),
\qquad
0\le\frac{\Delta_E}{\alpha^3V}\le
C\left(\delta^{2/3}+\alpha^2+\frac{\sqrt L}{\alpha R}\right).
\quad}
\tag{MF1}
\]

The constants and threshold are uniform in this whole strength interval. In particular no inverse-likelihood factor of order \(\exp(C\alpha^2\log R)\) remains. At fixed positive \(\alpha\), MF1 alone still leaves \(C\alpha^2\). The peer MP theorem separately eliminates the complete gain on Binder-vanishing SQ subsequences at fixed strength, by taking its fixed-degree cutoff to infinity after the scale limit. These are different, compatible assertions.

## 2. Matched finite reference: credited inputs and exact normalization

First use a finite, zero-field ferromagnetic pair-Ising prior, a positive linear source \(X\), and a finite observed set. Set

\[
u=\sqrt S\sigma,\quad A=Euu^T,\quad f=EXu,\quad
C=I+A,\quad b=C^{-1}f,
\quad Q=N(0,C).
\]

Let \(z=C^{-1/2}Y\), \(Y=u+Z\), let \(\nu\) be the actual observation density relative to \(Q\), expressed in the standard Gaussian variable \(z\), and put

\[
r(z)=\nu(z)\{E[X\mid z]-(C^{-1/2}f)\cdot z\}.
\]

Then, exactly,

\[
\Delta_G=\int r^2/\nu\,d\gamma.
\tag{MF2}
\]

The finite matched theorem MG proves, using the actual field-dependent spin covariances, the Fisher bound
\(J(p\Vert Q)\le\operatorname{Tr}A^3\), the whitened Hessian bound \(\|\nabla^2\log\nu\|\le\|A\|\), and positive/inverse likelihood moments controlled by \(\operatorname{Tr}A^3\). For a fixed exponent \(q\ge1\) or inverse exponent \(t\ge0\), its sufficient range is \(\max(q,t)\|A\|<1\), with a fixed margin. It does not require or assert the Loewner inequality \(\operatorname{Cov}_Y\preceq G\).

On the original SQ experiment, MG's explicit triangle sum gives, uniformly in finite windows and free boxes,

\[
\|A\|\le\alpha,\qquad\operatorname{Tr}A^3\le K\alpha^3.
\tag{MF3}
\]

Its discrete proof uses pair exponent \(3/2<3\), total triangle exponent \(9/2<6\), the full Gaussian source, and all coincident labels. The constant \(K\) is fixed by the same SQ inputs. Thus matched positive fourth and inverse second moments are uniformly bounded at a fixed sufficiently small strength. These MG statements and their finite filtering/Poincaré proofs are explicit adopted inputs, not consequences of the older square-trace GLM bound.

## 3. Variable amplification and a scale-uniform source budget

Fix \(0<\eta\le1/64\). Restrict
\(0<\alpha\le\eta/[6(1+\eta)]\), and put \(\rho=\eta/\alpha>1\). A subscript \(\rho\) denotes the stronger original diagonal precision \(\rho S\), not a different spin prior. Define

\[
C_\rho=I+\rho A,\quad
\bar f_\rho=\sqrt\rho\,C_\rho^{-1/2}f,
\quad M=\rho^{-1/2}C^{-1/2}C_\rho^{1/2},
\quad a_\rho=(I-M^2)\bar f_\rho.
\]

All the matrix factors commute, and

\[
M^2=\frac{I+\rho A}{\rho(I+A)},\qquad
\|M\|^2\le\frac{1+\eta}{\rho}
=\frac{(1+\eta)\alpha}{\eta}\le1/6.
\tag{MF4}
\]

Let \(g_\rho=E[X\mid z_\rho]-\bar f_\rho\cdot z_\rho\), \(r_\rho=\nu_\rho g_\rho\), and let \(\Gamma_M\) be the reversible Gaussian kernel with conditional mean \(Mz\) and noise covariance \(I-M^2\). The exact identity MP15, whose proof is valid for every \(\rho>1\), is

\[
r=\Gamma_M B_\rho,\qquad
B_\rho=r_\rho+a_\rho\cdot\nabla\nu_\rho.
\tag{MF5}
\]

It follows from degrading the stronger physical channel, the identity \(M\bar f_\rho=C^{-1/2}f\), and Gaussian integration by parts in \(\Gamma_M(z\nu_\rho)\). The gradient term is retained. A weak residual is not obtained by simply smoothing the stronger residual.

The covariance block inequality gives \(|f|^2\le\alpha V\). DSS for the original nonnegative target, followed by whitening, gives the odd function \(g_\rho\) the Lipschitz bound

\[
\operatorname{Lip}(g_\rho)
\le(\sqrt{1+\eta}+1)\sqrt\rho\,|f|
\le C\sqrt{\eta V}.
\tag{MF6}
\]

For an odd \(L_g\)-Lipschitz function under standard Gaussian measure, Poincaré applied to \(g\) and \(g^2\) gives \(Eg^2\le L_g^2\), \(Eg^4\le5L_g^4\). At the stronger precision, \(\|\rho A\|\le\eta\), \(\operatorname{Tr}(\rho A)^3\le K\eta^3\), so MG (with \(4\eta<1\) for the fourth likelihood moment) gives

\[
E\nu_\rho^4\le C_K,\quad
E|\nabla h_\rho|^2\le C_K\eta^3,\quad
\|\nabla^2h_\rho\|\le\eta,\qquad h_\rho=\log\nu_\rho.
\]

The middle inequality is MG's Fisher-tilt propagation to the reference tilt zero. Applying Gaussian Poincaré to \(|\nabla h_\rho|^2\) further yields

\[
E|\nabla h_\rho|^4\le
(E|\nabla h_\rho|^2)^2+4\eta^2E|\nabla h_\rho|^2
\le C_K(\eta^6+\eta^5).
\tag{MF7}
\]

Since \(|a_\rho|^2\le|\bar f_\rho|^2\le\rho|f|^2\le\eta V\), Cauchy–Schwarz, \(\nabla\nu_\rho=\nu_\rho\nabla h_\rho\), and MF6–MF7 give

\[
\|r_\rho\|_2^2\le C_K\eta V,\quad
\|a_\rho\cdot\nabla\nu_\rho\|_2^2\le C_K\eta V,\quad
\boxed{\|B_\rho\|_2^2\le C_K\eta V.}
\tag{MF8}
\]

All constants here can be fixed uniformly for \(0<\eta\le1/64\) with fixed \(K\). Only one such \(\eta\) is subsequently used. The factor \(\rho\) has been paid by \(|f|^2\le\alpha V\); no hidden constant grows with \(\rho=\eta/\alpha\).

## 4. The full matched tail and the cubic tensor

Spin flip makes \(r\) odd. Its first Gaussian Hermite coefficient vanishes by exact linear orthogonality. Since \(\Gamma_M\) preserves each Gaussian chaos, MF5 and the dimension-free \(L^2\)-to-\(L^4\) hypercontractive inequality give

\[
\|r-\mathsf H_3r\|_4^2
=\|\Gamma_{I/\sqrt3}\Gamma_{\sqrt3M}\Pi_{\ge5}B_\rho\|_4^2
\le(3\|M\|^2)^5\|B_\rho\|_2^2
\le C_\eta\alpha^5V.
\tag{MF9}
\]

Here the projection contains the entire higher tail. The last factor is bounded by \(C_K3^5(1+\eta)^5\eta^{-4}\alpha^5V\), so fixed \(\eta\) makes it uniform in \(R,\alpha\). The weak matched inverse second moment is bounded by MG, and Hölder yields

\[
\int |r-\mathsf H_3r|^2/\nu\,d\gamma\le C\alpha^5V.
\tag{MF10}
\]

Put \(H=C^{-1/2}\) and \(X^\circ=X-b\cdot u\). The exact third coefficient is

\[
T_{ijk}=\kappa_4(X^\circ,(Hu)_i,(Hu)_j,(Hu)_k),
\quad\|\mathsf H_3r\|_2^2=\frac1{3!}\sum_{ijk}T_{ijk}^2.
\tag{MF11}
\]

One direct check writes the actual residual as \(X-b\cdot Y\). It is orthogonal to every component of \(z\), whose actual covariance is the identity. Thus its third Wick moment equals its joint fourth cumulant with three z coordinates. The independent Gaussian noise contributes no fourth cumulant. The remaining spin cumulant is exactly MF11. This retains all repeated indices and the linear-noise covariance cancellations.

The map \(H\) contracts the Hilbert–Schmidt tensor norm, since \(\|H\|\le1\). The residual coefficients are bounded in absolute value by \(Cw\) from the same finite weighted Neumann calculation as PC; for this positive target they also satisfy \((1-\alpha)w\le w^\circ\le w\). The reviewed SB/PC cubic source bound therefore gives

\[
\|\mathsf H_3r\|_2^2\le C\alpha^3V\delta^{2/3}.
\]

Gaussian third-chaos hypercontractivity and the weak inverse moment give the same bound for \(\int|\mathsf H_3r|^2/\nu\). Combining this with MF10 and the weighted two-term square inequality proves the Gaussian part of MF1. No higher pure-spin sign theorem, all-degree cumulant estimate, or positive-cone polarization is used in this quantitative proof.

The already reviewed EG/GLM comparison gives \(|P_E-P_G|\le C\alpha^2V\sqrt L/R\). The common deterministic linear benchmark satisfies \(Q_{1,E}\ge q_G\). Consequently \(0\le\Delta_E\le|P_E-P_G|+\Delta_G\), proving the erasure part of MF1 without equating the two linear optima.

## 5. Ordered limits and an enlarged Binder-only interval

All likelihood, gradient and Gaussian-kernel arguments above are finite. The same dominating infinite-state SQ covariance supplies MF3 in finite free boxes. At each fixed \(R,\alpha\), first pass the free outer box with a fixed finite positive source containing the observed set; then restore the fixed summable Gaussian source; then exhaust the observation set. Finite mixture convergence and the uniform matched moments pass the finite estimates. The full posterior and linear energies converge by their increasing projection spaces. The infinite-state SB fourth tensor is used only after the source/volume passage, or via the converging finite fourth-cumulant mass as in PC §8. No fourth-cumulant domain monotonicity is needed. The strengthened ratio \(\rho\) is fixed during every one of these passages, though it varies with \(\alpha\) between experiments.

The reviewed same-SQ native floor \(\delta_R\ge cR^{-1/2}\) now absorbs both errors whenever

\[
\boxed{\quad \sqrt L\,R^{-2/3}\le\alpha\le R^{-1/6}.\quad}
\tag{MF12}
\]

For large R this interval is nonempty and lies below the fixed \(\alpha_0\); its endpoint ratio is \(\sqrt L\,R^{-1/2}\to0\). Throughout it, \(\alpha^2\le R^{-1/3}\) and \(\sqrt L/(\alpha R)\le R^{-1/3}\le C\delta_R^{2/3}\). Thus the two Binder-only bounds BF4 hold uniformly on the larger interval MF12. In particular a convenient balanced deterministic schedule is

\[
\alpha_R=R^{-1/3}L_R^{1/6},\qquad
\alpha_R^2=\frac{\sqrt{L_R}}{\alpha_RR}
=R^{-2/3}L_R^{1/3}=o(\delta_R^{2/3}).
\tag{MF13}
\]

The earlier BF interval and schedule remain valid. This strengthens their upper-strength range and removes their logarithmic tail cost by explicitly adding the newer peer reference theorem.

More generally, MF1 gives vanishing complete Gaussian normalized gain whenever \(\delta_R\to0\) and \(\alpha_R\to0\). For erasure add \(\alpha_RR/\sqrt{L_R}\to\infty\). At fixed positive strength, the stronger qualitative conclusion is the separately adopted peer MP theorem, not a consequence of MF1 with its residual \(\alpha^2\) term.

## 6. Source and novelty boundary

The new fixed source checkpoint is `26ebc3e8e93ce3faa28c11520a2e28e4aba868c7`, complete tree `6ec83cf6e6d01aa934d2c44a650fbce18c035067`:

- [MG, matched-reference-moment-budget.md](https://github.com/TheorySwampland/ising-model/blob/26ebc3e8e93ce3faa28c11520a2e28e4aba868c7/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/matched-reference-moment-budget.md), especially MG9, MG13, MG17–MG19 and MG25.
- [MP, matched-reference-complete-posterior.md](https://github.com/TheorySwampland/ising-model/blob/26ebc3e8e93ce3faa28c11520a2e28e4aba868c7/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/matched-reference-complete-posterior.md), especially MP14–MP19 and the exact matched third coefficient in MP23–MP24.
- [Their coordinating audit](https://github.com/TheorySwampland/ising-model/blob/26ebc3e8e93ce3faa28c11520a2e28e4aba868c7/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-matched-reference-chain.md), read in full as the peers' contribution and adoption record. Its author participated in MG/MP; it is not another nonparticipating review. The two separate peer reviews it links were not freshly read by root for this combination.

The root and posterior13 late-intake records state their own full-main reconstruction scopes independently of those peer acceptance labels. This note's variable amplification and third-layer quantitative bound require their own non-author review. The exact new source identities accompany the batch source index. All other units stayed read-only.

No positive complete nonlinear gain or original positive limiting Binder defect has been obtained. Fixed pure-power normalization, uniqueness on the full real mesh, and the full non-Gaussian conformal field required by the original problem remain unresolved. Previously established properties of variance-normalized subsequential fields are retained in their original scope.
