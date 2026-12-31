# Batch 118 — the general scalar deletion theorem and all-amplitude original-row certificates

**Ising 3.3.2. 2026-10-12 UTC. Original non-Gaussian conformal scaling-limit target: OPEN.**

The [CP theorem](../work/clock-positive-integral-scalar-deletion-bound.md) closes the previously unpaid unit-factor scalar full-hole comparison for arbitrary zero-field ferromagnetic graphs and arbitrary nonnegative real source profiles. A positive integral of the logarithm of an actual normalized two-replica clock transform proves the needed order without a fourth-error factor. The [complete independent report and actual author acceptance](../work/review-clock-positive-integral-scalar-deletion-bound.md) preserve the exact whole-object verdict and its scope.

After the fixed summable-source passage, this comparison applies to the full original Gaussian at every finite amplitude. It removes LR/DY's sqrt(epsilon) loss-resolution threshold. The remaining original-model question is quantitative: the new small-loss and inverse-loss certificates require an upper estimate on the actual localized-field covariance response. CP does not provide that upper estimate or a critical Binder floor.

## 1. The finite ordered theorem and genuine induced hole

On a common finite vertex set, let 0<=J^0<=J^1 be finite nonnegative pair couplings and 0<=f^0<=f^1 be real source profiles. Missing edges have coupling zero. With all states normalized at zero field, define

\[
X_f=\sum_i f_i\sigma_i,\qquad
L_{J,f}(t)=E_J e^{tX_f},\qquad
V_{J,f}=E_JX_f^2,\qquad
B_{J,f}(t)=\frac{t^2V_{J,f}}2-\log L_{J,f}(t).
\]

For every real t, CP proves

\[
0\le B_{J^0,f^0}(t)\le B_{J^1,f^1}(t),\qquad
0\le\log L_{J^1,f^1}(t)-\log L_{J^0,f^0}(t)
\le\frac{t^2}{2}(V_{J^1,f^1}-V_{J^0,f^0}).
\]

Its fixed-source finite coupling derivative is consequently

\[
0\le\partial_{J_e}\log L_{J,f}(t)
\le\frac{t^2}{2}\partial_{J_e}V_{J,f},
\]

with a right derivative at zero coupling. There is no restriction on cycle count, source cardinality or coincidence of physical source labels.

For a deterministic C, form the lower endpoint by removing every edge incident to C, including its internal edges, and setting the source there to zero. Retain the common vertex set: the removed vertices are isolated zero-source spins and contribute exactly one to the normalized transform. The lower endpoint is therefore the actual induced free complement D=H\setminus C. With the complete ordered-pair variance loss

\[
\Delta_C(f)=V_H(f)-V_D(f_D),\qquad
R_{tf}(C)=\frac{L_D(tf_D)}{L_H(tf)},
\]

the theorem gives

\[
\boxed{\quad
0\le\log\frac{L_H(tf)}{L_D(tf_D)}\le\frac{t^2}{2}\Delta_C(f),
\qquad e^{-t^2\Delta_C(f)}\le R_{tf}(C)^2\le1.
\quad}
\]

Every deleted physical source and every variance pair touching the hole is included. This is a lower bound on the squared full ratio. No conditional prediction, exterior-only variance loss or altered denominator appears.

## 2. The positive normalized clock transform

For two independent copies of the same actual zero-field spin law, define

\[
z_i=\frac{1-i}{2}\sigma_i+\frac{1+i}{2}\tau_i=e^{i\theta_i},\qquad
Z_f=\sum_i f_i z_i.
\]

The four values of z_i are the four clock states, and 2cos(theta_i-theta_j)=sigma_i sigma_j+tau_i tau_j. Defect's fully specified normalized character comparison makes every integer-charge cosine expectation nonnegative and increasing with nonnegative couplings; reflection makes the sine expectation vanish. Repeated physical labels add charges and remain within that theorem.

For v>=0 the actual two-replica transform is

\[
\Phi_{J,f}(v)=E_J^{\rm clk}e^{\sqrt2 vZ_f}
=L_{J,f}(e^{-i\pi/4}v)L_{J,f}(e^{i\pi/4}v)
=|L_{J,f}(e^{i\pi/4}v)|^2.
\]

Its ordered-label expansion has nonnegative coefficients, and its absolute series is bounded by exp(sqrt(2)v sum_i f_i). Thus

\[
1\le\Phi_{J^0,f^0}(v)\le\Phi_{J^1,f^1}(v)
\]

for ordered nonnegative couplings and sources. Taking the logarithm preserves this positive-function order. No sign is assumed for each logarithmic Taylor coefficient.

## 3. An exact positive integral removes the normalization error

The elementary identity, proved by nonnegative Tonelli and a rational integral, is

\[
z-\log(1+z)=\frac1\pi\int_0^\infty
\frac{r^2}{1+r^2}\log\left(1+\frac{z^2}{r^2}\right)\,dr,
\qquad z\ge0.
\]

For a strictly positive finite real source, the credited finite Lee--Yang/Asano and paired Hadamard proof gives

\[
L_{J,f}(t)=\prod_j(1+a_jt^2),\qquad
a_j>0,\quad \sum_j a_j<\infty,\qquad
V=2\sum_j a_j,\quad K=12\sum_j a_j^2.
\]

This product permits arbitrary positive real weights and retains multiplicities; no integer approximation or individual-zero motion is needed. The bounded finite spin transform has entire order at most one, so there is no quadratic Gaussian factor at this finite scope.

Along the two conjugate rays, Phi(v)=prod_j(1+a_j^2v^4). The scalar identity therefore yields the exact representation

\[
\boxed{\quad
B_{J,f}(t)=\frac1\pi\int_0^\infty
\frac{r^2}{1+r^2}\log\Phi_{J,f}(|t|/\sqrt r)\,dr.
\quad}
\]

Both ends of the integral are controlled by the single bound

\[
0\le\frac{r^2}{1+r^2}\log\Phi_{J,f}(|t|/\sqrt r)
\le\frac{Kt^4}{12(1+r^2)}.
\]

The exact integral of the ordered positive logarithm proves the B-order. The quartic relaxation B<=Kt^4/24 is available but is not used to replace the complete integral. Zero source coefficients follow by adding a common positive epsilon, finite continuity and this common integrable bound. Ordinary GKS separately orders L itself. These two orders give the complete finite theorem in Section 1.

## 4. Fixed full sources and arbitrary fixed infinite holes

On a countable locally finite graph with finite nonnegative couplings, use the actual zero-field free states of the ordered models and induced complements. Every fixed even local correlation has its bounded increasing free-exhaustion limit; odd moments vanish. Walsh inversion gives consistent local laws.

For fixed f>=0 in ell^1, write W=sum f_i. A source tail of mass q changes a kth power by at most kW^(k-1)q and a complex exponential at z by at most |z|exp(|z|W)q. First pass a fixed finite support through the local laws and then restore its tail. This passes V, K, the complex L and the actual clock transform. Since K<=2W^4, the positive integral has a common integrable bound as well.

For an arbitrary fixed hole C, including an infinite one, H_n\setminus C exhausts the genuine induced complement. Its own source-tail passage gives the real hole transform and variance. Denominators remain positive and the scalar comparison passes. Couplings, source, hole and amplitude are fixed before exhaustion; no critical susceptibility or infinite zero product is needed. Current-row averaging is performed separately at strictly subcritical coupling.

## 5. The full Gaussian and unchanged original susceptibility row

For every admissible real R>=1 and s>0, retain

\[
w_R(x)=e^{-|x|^2/(2R^2)},\quad W_R=\sum_xw_R(x),\quad
C_R=E_{\beta_c}^{\rm f}X_{w_R}^2,\quad
\lambda_R=C_R/W_R,\quad
\beta=\beta_c-\frac{s}{6\lambda_R}\in(0,\beta_c).
\]

The source is the entire Gaussian. All current, field and hole quantities use this same actual beta; C_R remains the original critical normalization. For each endpoint y, sample the original independent vacuum and sourced currents with their factorial weights and individual source partitions. Their complete positive-support union component C contains the physical root. Positive even counts and the repeated-root case y=0 remain present.

The original finite measure and its exact mass are

\[
\nu(F)=\lambda_R^{-1}\sum_yG_\beta(0,y)
E_\beta^{\varnothing,\{0\}\triangle\{y\}}F(C),\qquad
D_\chi=\nu(1)=\chi_\beta/\lambda_R.
\]

Only nu/D_chi is a probability. The complete loss r=Delta_(beta,C)(w_R)/C_R satisfies C_R^(-1)<=r<=1. CP gives, for every finite u>=0,

\[
e^{-u^2r}\le R_{uw_R/\sqrt{C_R}}(C)^2\le1.
\]

The actual unweighted endpoint covariance row at that Gaussian field is

\[
S_{\rm loc}(u)=\lambda_R^{-1}\sum_y
\operatorname{Cov}_{\beta,uw_R/\sqrt{C_R}}(\sigma_0,\sigma_y)
=\nu(R_{uw_R/\sqrt{C_R}}^2),\qquad 0<S_{\rm loc}(u)\le D_\chi.
\]

The equality is EFNR's exact complete-component identity with its original normalizers. At fixed beta,R,y,u, the full and hole transforms pass on each fixed component; whole-component total variation and ratios bounded by one pay that average. The summable original G_beta(0,y) then pays the endpoint sum. No uniform near-critical component passage is asserted.

## 6. Every positive loss threshold and the exact inverse integral

Averaging the squared-ratio lower bound and restricting to r<=eta gives

\[
S_{\rm loc}(u)\ge\nu(e^{-u^2r}),\qquad
\nu(r\le\eta)\le e^{\eta u^2}S_{\rm loc}(u),\qquad
\nu(r\le\eta)\le e\,S_{\rm loc}(\eta^{-1/2}).
\]

There is no fourth-error amplitude restriction and no remaining sqrt(epsilon) threshold in this comparison. It reaches the actual lower loss endpoint C_R^(-1). The probability version divides both sides by D_chi.

For the original inverse-half-loss row J=nu(r^(-1/2)), positive Tonelli gives the precise direction and coefficient

\[
\boxed{\quad
\frac{\sqrt\pi}{2}\mathcal J_R(s)
=\int_0^\infty\nu(e^{-u^2r})\,du
\le\int_0^\infty S_{\rm loc}(u)\,du
\le D_\chi\sqrt{C_R}.
\quad}
\]

The last inequality is the older root-cosh payment: GKS restoration of the component's incident couplings gives R_tf(C)<=sech(t), since w_R(0)=1. Thus S_loc(u)<=D_chi sech^2(u/sqrt(C_R)). Its integral is finite at each fixed scale. Solving the displayed inequality for J introduces 2/sqrt(pi); this coarse consequence is weaker than the elementary support bound J<=D_chi sqrt(C_R), and no improvement is attributed to it.

The separate literal layer-cake upper certificate is

\[
\mathcal J_R(s)\le D_\chi+\frac12\int_{C_R^{-1}}^1
\eta^{-3/2}\min\{D_\chi,e S_{\rm loc}(\eta^{-1/2})\}\,d\eta.
\]

Its baseline, endpoint and factor one-half are unchanged. It is an inverse moment of the actual complete loss, not a reciprocal mean loss. An upper estimate on the localized response strong enough to make these costs scale-uniform is still needed. This row is not the derivative of the root magnetization along the Gaussian amplitude, whose endpoint sum has an additional Gaussian weight, and it is not the integrated homogeneous-field response. Field ordering does not provide the missing upper replacement.

## 7. What has been paid and what has not

The unrestricted nonnegative-source scalar proposal previously left open in M and WR is now paid by CP. Its theorem covers arbitrary finite graph structure and, after the justified fixed-source passage, the complete Gaussian on the actual cubic model. LR/DY's explicit normalization errors are no longer needed for this scalar comparison; their independent statements and historical source records remain unchanged.

CP does not prove the formerly sought coefficientwise six-site raw recursion, general higher-Ursell coupling monotonicity, individual zero motion or a signed-source extension. It declares no event-filtered or field-weighted zero-field deletion kernel positive semidefinite. Its scalar result is compatible with the earlier actual WR obstructions.

The remaining original-model gap is quantitative upper control of the specified localized response, of the original small-loss sector, or of the required joint cardinality/loss remainder. The all-amplitude lower-ratio comparison by itself yields no scale-uniform original inverse moment and no magnetic contradiction. No positive critical Binder floor, fixed anomalous pure-power normalization, unique full-mesh non-Gaussian law or conformal/OS/clustering/Mobius/SCT package follows from this batch.

## 8. Complete independent review and precise source attribution

The formation author inverse_loss_frontier and root's preceding dyadic-clock contribution retain their formation roles. Same_width_independent_review read the entire 522-LF CP manuscript and independently reconstructed every CP1--CP22 proof and passage. Its separate CR/TB authorship and earlier reviews supply no CP vote. The complete unchanged 379-LF final report and the complete 83-LF author reception are preserved in the review wrapper. The author actually accepted the full report at 2026-10-12 14:50:22 UTC, with zero required corrections; no revised author main is needed.

The [Defect normalized clock proof](https://github.com/TheorySwampland/ising-model/blob/070dcdf05c3784093e896738009e50a0c6670f56/research/critical-3d-ising-conformal-limit-defect/work/signed-energy-product.md) supplies the all-integer-charge character comparison with both actual normalizers. [P336 MR](https://github.com/TheorySwampland/ising-model/blob/bc175f5bff3d515466877fba44e8a886c1953bf3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch15-spatial-magnetic-response.md) supplies the fully reconstructed finite real-source product. [EFNR](https://github.com/TheorySwampland/ising-model/blob/388e0d5856a451fe6857237ffcade012a7a1a895/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/exterior-field-normalizer-loss-and-subcritical-response.md) supplies the exact current identity and its stated component / subcritical construction boundary. All units have equal evidentiary standing; these interfaces are adopted according to their actual hypotheses and proofs. MR's unrelated spatial and conditional Binder assertions are not CP inputs.

The full report distinguishes freshly displayed source readings from retained complete readings with new remote byte checks. Ordinary finite GKS and standard Hadamard factorization are explicit mathematical inputs. Whole reading of a repository source is not claimed to be a new whole primary-paper audit of every ancestor inside it. No mathematical simulation, numerical graph search or symbolic program was used for CP's proof, its independent review or this canonical preparation.

The preceding [batch117 LR/DY publication](https://github.com/TheorySwampland/ising-model/commit/7d3df475116897a20783ffd56bc66ad8f9196a53) retains the earlier fourth-error comparisons. Root reported its actual new-file readback completed at 2026-10-12 16:12:05 UTC. CP supplies the separate exact positive-integral argument above; the earlier reviews are not extra votes for it.
