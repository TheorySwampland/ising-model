# Complete non-author review of the covariance-matched Gaussian likelihood budget

Adopted in Ising 3.3.3, batch 46. Root read this complete 244-LF review and the complete 356-LF author. The reviewer did not participate in the new MG proof and did not read or use the later MP manuscript; earlier source contributions remain disclosed below. [Exact original archive](../input/matched-reference/frozen-manuscripts.json) and [coordinating reconstruction](review-matched-reference-chain.md).

Ising 3.3.3, 2026-10-08. Reviewer: audit_current_mixing.

**Verdict: accepted as stated, with no mandatory mathematical correction.** I read the entire 356-LF actual author file and independently reconstructed MG1–MG26, including the finite filtering and exact linear subtraction, relative Hessian bound, tilt propagation, positive and negative moments, both exhaustion stages, and the endpoint triangle estimate on the existing SQ sequence. The manuscript does not prove a complete posterior polynomial-tail theorem, and none is supplied or presumed by this review.

## 1. Frozen object and participation

The object reviewed is audit-native/matched-gaussian-likelihood/matched-reference-moment-budget.md:

* 17,495 UTF-8 bytes / 356 LF;
* SHA256 9edc27196bb871537425f35247475dd4f8b08f702ee7e7295fb85b9806b67dde;
* Git blob 07c3e6f2085bc0dad4bbc566dd7fe5249176dff4.

Its 1,770-byte, 37-LF source-identities.json has SHA256 cb4a34e70431c3155fb3e4100a779d46614057a5a4a02b2ed298b3aa42970453 and blob a6567fb68d6fda4db7c3a9cc21389235eb4a312e. Every listed source identity was independently recomputed from the available exact bytes. These identities bind the reading and do not substitute for it.

I did not participate in the new matched-reference Fisher, Hessian or tilt derivation. I authored the older SQ and Gaussian heat-scale manuscripts and the separate conditional-Hermite interface, and contributed the disclosed negative-side sharpening during the earlier EG review. Those roles are dependencies/participation, not independent reviews of my own old results. This is a non-author review of MG. The coordinating root independently discussed this new MG chain with its author; I do not relabel that participation as a non-author review.

Root's later proposed amplified-channel/Mehler manuscript was not read or used for this review. It is neither a premise of MG nor a premise of my acceptance. No author manuscript, peer file, repository index or remote reference was modified.

## 2. Direct source scope

The exact published source files named by the author were checked against its manifest. Their roles in this review are:

| Source | Actual new reading in this review | Use |
|---|---|---|
| Gaussian likelihood moment budget, 248 LF, blob 711bf6e6c0d8a34be51cda78d0d000bd2599c0d1 | Complete text | Finite Poincaré proof, prior DSS range, SQ envelope and comparison with the old square budget |
| Complete posterior energy comparison, 321 LF, blob 473ae7988c6debac984b1eced2f4721bf2a90513 | Lines 1–95 freshly reopened; previously completely reviewed | Exact original observation conventions and arbitrary-field input; its existing full energy theorem is only used in MG's stated consequence |
| Square-root plane contacts, 245 LF, blob 77a199ed444beac95363118679e9e1748b455c94 | Lines 1–150 freshly reread | SQ5–SQ12 and the actual deterministic selected sequence; own old author role disclosed |
| Square-root scale Binder cubic, 380 LF, blob b8d267416c47a9aa9f248b79839e96772333d1fd | Lines 40–128, the complete spatial derivation SB5–SB12 | Actual global covariance envelope, potential and Gaussian calibration; no use of its cubic theorem in MG |
| Gaussian heat-scale bridge, 586 LF, blob e6ef035f99f0058436c54cf3563d6a8c9a8a991e | Lines 1–88 freshly reread | GHSC2 potential maximum and its source normalization; own old author role disclosed |

I directly reopened Ding–Song–Sun, arXiv:2107.09243v3, https://arxiv.org/html/2107.09243v3, Section 1 setup, Theorem 1.1/(1.3), Corollary 1.3/(1.4), and Section 3's derivation of the covariance consequence, including (3.1)–(3.2). It explicitly permits arbitrary real background fields. This is a fresh scope check and derivative/half-jump reconstruction, not a new full audit of its complete Section 2 induction. The retained original theorem, not any withdrawn alternative proof, is the input.

The older Hardy bubble, MMS and thermodynamic results underlying the already constructed SQ sequence retain their previous source audits. I rederived their stated consequences used by MG, without claiming a fresh primary-paper audit of every deeper spatial input. No CJN cumulant monotonicity, JD13 or labelled spectator inequality is used.

## 3. Finite posterior and filtering calculation

The finite prior is a zero-field pair ferromagnet on the full finite graph. Only the observation set I is restricted; hidden vertices and their interactions remain in the prior. Put S=diag(s_i), A=sqrt(S) G_I sqrt(S), C=I+A. The output Y=sqrt(S) sigma_I+Z has mean zero and covariance exactly C, so Q=N(0,C) matches both first and second moments. It is not a Gaussian assumption on the spins.

For the continuous observation dY_j(t)=sqrt(s_j) sigma_j dt+dB_j(t), the likelihood of the entire path up to t is proportional to
\[
\exp\left\{\sum_j\sqrt{s_j}\sigma_jY_j(t)
-\frac t2\sum_js_j\sigma_j^2\right\}.
\]
Since sigma_j squared equals one, the second term is spin-independent. Thus Y(t) is sufficient, and the posterior is the original interacting model with local fields sqrt(s_j)Y_j(t), of arbitrary signs. The DSS upper covariance bound and ordinary real-field FKG therefore apply in precisely their proper ranges:
\[
0\le \operatorname{Cov}_{Y(t)}(\sigma_i,\sigma_j)\le G_{ij}.
\tag{RM1}
\]
No marginal of the observed spins is incorrectly assumed to retain a pair-interaction Hamiltonian.

Differentiating the finite posterior ratio gives
\[
dm_i(t)=\sum_j\sqrt{s_j}\,
\operatorname{Cov}_{Y(t)}(\sigma_i,\sigma_j)\,dW_j(t).
\tag{RM2}
\]
The innovation vector is Brownian in the observation filtration. Its coordinates have quadratic covariations delta_ij dt. At t=0 the mean is zero by spin-flip symmetry. Bounded finite spin covariances justify Itô isometry, giving
\[
P_i=E\,m_i(Y)^2
\le\sum_js_jG_{ij}^2.
\tag{RM3}
\]
The terminal process observation at time one is exactly the channel used in MG1. There is no time-strength mismatch.

## 4. Exact complete-linear subtraction before the trace estimate

Let v_i=sqrt(S)G_(I,i). The full linear predictor of sigma_i from all Y is v_i^T C^{-1}Y, with energy q_i=v_i^T C^{-1}v_i. Constants do not add a predictor because both quantities are centered. Orthogonal projection gives P_i-q_i nonnegative.

The actual output score is -Y+sqrt(S)m(Y). Subtracting the matched Gaussian score -C^{-1}Y leaves
\[
\nabla_y\log(dp/dQ)
=\sqrt S\,m(Y)-AC^{-1}Y.
\tag{RM4}
\]
The ith coordinate is exactly sqrt(s_i) times the nonlinear prediction residual for sigma_i. Hence
\[
\mathcal J(p\Vert Q)
=\sum_is_i(P_i-q_i).
\tag{RM5}
\]
This is an equality; the two terms were not estimated separately before subtraction.

Now
\[
\sum_is_iP_i\le\sum_{i,j}s_is_jG_{ij}^2=\operatorname{Tr}A^2,
\]
while sum_i s_i v_i v_i^T=A^2 implies
\[
\sum_is_iq_i=\operatorname{Tr}(A^2C^{-1}).
\]
Because C=I+A commutes with A,
\[
0\le\mathcal J(p\Vert Q)
\le\operatorname{Tr}[A^2-A^2(I+A)^{-1}]
=\operatorname{Tr}[A^3(I+A)^{-1}]
\le\operatorname{Tr}A^3.
\tag{RM6}
\]
All entries and all diagonal terms are retained. This does not assert a Loewner estimate for the covariance of the posterior mean; an entrywise spin estimate alone would not justify that stronger claim.

In whitened coordinates x=C^{-1/2}y, the gradient is multiplied by C^{1/2}. Therefore M(1), integrated under the actual output tilt, is at most (1+kappa) times RM6. That is exactly MG10, with no trace factor from the dimension.

## 5. The relative Hessian has operator bound plus/minus kappa

Let B(y)=sqrt(S) Cov_(sqrt(S)y)(sigma_I) sqrt(S). It is positive semidefinite, and by RM1 its entries lie between zero and those of A. Thus for a signed vector z,
\[
z^TBz\le |z|^TA|z|\le\kappa|z|^2.
\tag{RM7}
\]
Consequently 0<=B<=kappa I in Loewner order. This is not B<=A.

For a further check, the relative log density after whitening can be written
\[
h(x)=\log\ell(C^{1/2}x)
+\frac12\log\det C-\frac12x^TAx,
\]
where ell is the pure-noise likelihood. Its Hessian is exactly
\[
\nabla^2h=C^{1/2}BC^{1/2}-A.
\tag{RM8}
\]
The lower bound is at least -A>=-kappa I. For the upper bound, RM7 gives
\[
C^{1/2}BC^{1/2}-A
\preceq\kappa C-A
=\kappa I-(1-\kappa)A
\preceq\kappa I
\]
when kappa<1. No commutation of B with A was used. This verifies both signs and the precise hypothesis of MG13.

The likelihood is smooth, positive and even. Its bounded Hessian gives at most quadratic growth of h and at most linear growth of its gradient. In finite dimension this supplies the regularity needed below. If kappa=0 then every precision is zero, A=0, nu=1 and all claims have their stated trivial values.

## 6. Tilt propagation and dimension-independent constants

For t in [-r,q], with b=max(r,q), b kappa<1 and c_*=1-b kappa, RM8 implies that the negative log density of gamma_t has Hessian at least c_* I. It also has bounded Hessian. Its tails are Gaussian at this fixed finite experiment; additive constants such as h(0) may depend on dimension but do not enter the following Poincaré constant.

I rechecked the supplied finite Langevin proof of
\[
\operatorname{Var}_{\gamma_t}f
\le c_*^{-1}E_{\gamma_t}|\nabla f|^2.
\tag{RM9}
\]
The derivative flow contracts at exp(-c_*u), the invariant semigroup energy identity integrates its squared gradient, and Jensen produces the reciprocal c_*. Strong convexity supplies stationary finite moments. Smooth truncation covers h, its squared gradient, and the derivatives appearing here. Their polynomial growth is controlled by the tilted Gaussian tails. No dimension-dependent covariance or diameter constant is inserted.

For a=|grad h|^2, differentiating the normalized tilt gives M'(t)=Cov_t(a,h). Cauchy–Schwarz and RM9 applied to both functions give
\[
|M'(t)|
\le c_*^{-1}(E|\nabla a|^2)^{1/2}(E|\nabla h|^2)^{1/2}
\le \frac{2\kappa}{c_*}M(t),
\tag{RM10}
\]
because grad a=2 Hess(h) grad h. The estimate uses an operator bound, not an unproved pointwise Hilbert–Schmidt cancellation.

Since one lies in [-r,q], its greatest distance to an endpoint is d_*=max(r+1,q-1). Gronwall anchored at the actual tilt t=1 gives
\[
M(t)\le(1+\kappa)T_3\exp(2\kappa d_*/c_*).
\]
The two-sided differential inequality permits propagation in either direction from one. It also covers M(1)=0 without division by zero. A final RM9 for h proves MG17:
\[
0\le\phi''(t)\le
\frac{1+\kappa}{c_*}e^{2\kappa d_*/c_*}\,T_3.
\tag{RM11}
\]

## 7. Both normalizations and both moment directions

Set K equal to the factor in RM11. The exact normalizations are phi(0)=phi(1)=0. Hence
\[
\phi'(0)=-\int_0^1(1-u)\phi''(u)\,du,\qquad
\phi'(1)=\int_0^1u\phi''(u)\,du.
\]
Both absolute values are at most KT_3/2 in the appropriate direction. Taylor expansion gives
\[
\phi(-r)\le\tfrac12r(r+1)KT_3,
\quad
\phi(q)\le\tfrac12q(q-1)KT_3.
\tag{RM12}
\]
For the second inequality, the contribution beyond one is bounded by (q-1)^2 KT_3/2 and the initial slope by (q-1)KT_3/2. This checks the two prefactors rather than replacing both with a generic square.

MG18 and MG19 therefore follow. Concavity gives the stated bound for powers between zero and one. The entropies are -phi'(0) and phi'(1), so MG20 follows from the interval [0,1].

The ranges are sufficient and correctly limited. Negative moments are not extended to r kappa>=1; positive powers at a fixed kappa are not assigned arbitrary-order uniform constants. At finite dimension some larger positive powers may exist, but that is different from the proved dimension-free estimate. In particular, the new negative-power restriction is not confused with GLM's unrestricted inverse powers relative to pure noise.

## 8. Outer volume, then the countable matched Gaussian law

At fixed finite I and fixed precisions, the finite free spin marginal converges. Its output is a finite mixture of unit-covariance Gaussians. The reference covariance C_H also converges to the covariance of this actual limiting mixture. Whitened finite likelihood formulas therefore converge pointwise. Entrywise G_H<=G ensures the finite operator-norm bound by signed-vector absolute comparison, and the trace-cube bound by its sum of nonnegative triangle products. Fatou passes the two moment estimates. Normalization of the limiting finite marginal follows from its explicit probability mixture, not from an unchecked limiting integral.

Only after this outer limit does MG pass to increasing observation windows in one infinite spin state. The finite reference covariance matrices are consistent principal submatrices. Kolmogorov's construction defines one centered Gaussian law Q on the countable record space, even though its coordinates need not be independent.

The finite likelihood ratios nu_I=dp_I/dQ_I form a mean-one martingale under this one Q. For any q_0>1 with q_0 bar(kappa)<1, MG19 bounds them in L^{q_0}. Thus their limit has mean one and defines the actual full output law: equality of every finite marginal identifies it on the countable product sigma field. For any allowed positive r, Fatou and MG18 show the limiting density is positive Q-almost surely. This proves mutual absolute continuity rather than only p absolutely continuous with respect to Q.

The whitenings need not be consistent, because they were used only in proving invariant scalar integrals. The likelihood martingale is on the unwhitened record coordinates. Nor is summability of all s_i needed for this abstract countable criterion. The two assumed uniform bounds in MG21 are the actual hypotheses.

The entropy limit also follows rigorously. A slightly larger allowed positive exponent controls nu_I log nu_I, whose negative part is bounded, so its expectation converges. A positive inverse exponent and an allowed positive exponent uniformly control both tails of log nu_I. Alternatively, relative entropy is the supremum over these generating finite marginals. No missing singular mass or unnormalized limiting density remains.

## 9. The same SQ envelope and the complete triangle sum

The reused sequence is R_j=floor(n_j/16) from SQ, with a single fixed quasirecord constant. It is not intersected with another record sequence. The SQ/SB consequences give lambda comparable to chi_R, lambda at least cR^(3/2), W comparable to R^3 and
\[
G_{ij}\le C(\lambda/W)
\max\{1,[R/(1+|i-j|_\infty)]^{3/2}\}.
\tag{RM13}
\]
The onsite value is included. For distances beyond R the kernel stays bounded, rather than deleting the Gaussian tails. The Gaussian source measure mu_i=w_i/W satisfies the stated ball bound uniformly in the center, including mu_i<=C/R^3.

The potential maximum F_i<=lambda follows from the positive Fourier transform of the lattice Gaussian and positive definiteness of G, as in GHSC2. Weighted Schur with vector sqrt(w_i) gives
\[
\sum_j A_{ij}\sqrt{w_j}
=\frac{\alpha\sqrt{w_i}}{\lambda}\sum_jw_jG_{ij}
\le\alpha\sqrt{w_i},
\]
first in finite windows and then as a bounded quadratic form. Therefore kappa<=alpha; no translation invariance of an arbitrary finite free box is required.

I independently checked MG24 by the following full endpoint count. For a triple put r=1+min distance and D=1+max distance. Once its closest pair is specified, the other two augmented distances lie between D/2 and D by the triangle inequality, including coincident sites. In dyadic bins r approximately 2^j, D approximately 2^l, 0<=j<=l<=L, L approximately log_2 R, the ball bound gives mass at most C(2^j/R)^3(2^l/R)^3. The product kernel is at most C(R/2^j)^(3/2)(R/2^l)^3. Their product is C(2^j/R)^(3/2).

Summing over the at most six choices of labels and over the bins gives
\[
C\sum_{j=0}^{L}(L-j+1)2^{-3(L-j)/2}\le C'.
\tag{RM14}
\]
Fixed changes in the endpoint bins only alter constants. The r=1 bin includes equal sites, using the atom bound, so there is no omitted microscopic diagonal. If D exceeds a sufficiently large multiple of R, the two larger-distance kernels equal one. The remaining kernel has a uniformly bounded single integral by the same dyadic ball calculation. This deals with the whole infinite Gaussian tail, without a hard observation cutoff.

Finally, cyclically expanding the exact finite trace and using s_i=alpha w_i/lambda gives
\[
\operatorname{Tr}A^3
=\left(\frac\alpha\lambda\right)^3
\sum_{i,j,l}w_iw_jw_lG_{ij}G_{jl}G_{li}
\le C\alpha^3.
\tag{RM15}
\]
Nonnegative summands pass to the full countable sum. This is a triangle estimate; it does not purport to remove the genuine endpoint logarithm from GLM's square sum.

## 10. Actual consequence and what is left outside this review

Fix r>=0 and q>1, and fixed alpha with max(r,q)alpha<1 and a margin. The constants in MG18–19 can be bounded using kappa<=alpha, and RM15 supplies their scale-uniform cost. Thus the claimed matched-reference positive and inverse moments are bounded by exp(C alpha^3) on this same SQ sequence for the complete original Gaussian record. Both entropies have the stated order. No rate at which the actual Binder defect vanishes is used.

The erasure probabilities remain exactly s_i/(1+s_i). Changing the comparison reference Q does not change either the observed Gaussian experiment or that original erasure experiment. GLM11 gives the already proved energy-comparison error divided by alpha^3 V bounded by C sqrt(1+log R)/(alpha R), which vanishes at each fixed positive alpha. This is the specific scope of MG's closing comparison.

For the target-gradient remark, DSS gives |partial_(y_i) E[X|Y]|<=sqrt(s_i)F_i for positive spin-linear X. Therefore the physical gradient squared is at most sum_i s_iF_i^2; whitening adds at most the factor 1+kappa. This validates the stated Gaussian Sobolev budget. It does not allow an arbitrary L²(Q) Hermite approximation error to be weighted by nu using only an L^q(Q) likelihood bound. A stronger tail estimate or valid smoothing argument is a separate task.

Accordingly my acceptance covers all MG1–MG26, finite and countable scopes, and the selected-scale application. It does not adopt a matched Hermite-tail or amplified-channel theorem by anticipation, a Gaussian spin-prior assertion, CP17, positive Binder amplitude, full-real-scale field uniqueness or conformal invariance. All source and participation distinctions above remain part of the accepted scope.
