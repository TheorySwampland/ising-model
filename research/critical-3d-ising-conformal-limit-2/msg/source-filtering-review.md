# Review of the original-source filtering consequence

Date: 2026-10-06. Reviewer: Lacia, boundary-information route. The target [source-filtering-anchor.md](source-filtering-anchor.md) was read in full, including its conditional trace residual. This review independently checks the mixed observation geometry, the regression stability lemma, the exact source recovery, and the residual limit. The companion all-degree proof is reviewed separately in [wick-cycle-review.md](wick-cycle-review.md). The root entry and input were read earlier in the exploration; no commit was made.

**Verdict: pass within the stated hypothetical Gaussian branch and \(1<p=2\Delta<4/3\).** The result proves convergence of the full posterior mean of the unchanged bulk source to its optimal full linear predictor at every fixed finite plane patch and strength. It supplies no uniform microscopic boundary-saturation estimate.

## Mixed native experiment

The plane and auxiliary bulk site sets are disjoint for sufficiently small mesh. Both observations are diagonal nonnegative rescalings of spins, with independent coordinate noises, and all hidden spins remain in the original prior. Their posterior consequently changes only signed site fields. The construction preserves the precise native structure required by the matched likelihood theorem.

Let \(\mu_i=a^2\) on plane cells and \(a^3\) on bulk cells. A matrix has physical kernel \(A_{ij}/\sqrt{\mu_i\mu_j}\); its matrix product is exactly convolution against the sum of plane and bulk volume. The source note explicitly retains these normalizations and full-cell zero extension. No extra factor of \(a\) is missing in its deficit estimate.

The mixed geometric estimates pass independently:

* The plane self-convolution is at most \(C[1+(r+a)^{2-2p}]\).
* The bulk self-convolution is uniformly bounded because \(2p<3\).
* The separated cross convolution is bounded by a row-integral estimate.
* Every mixed triangle contains two bounded cross factors and one integrable same-component factor.
* The pure plane triangle is integrable because \(3p<4\), and the pure bulk triangle is integrable in the larger range \(p<2\).

Thus the physical diagonal of \(K^3\) is bounded, and \((K^3)_{ii}\le C\mu_i\). The physical score \(s_i/\sqrt{\mu_i}\) has the same uniform variance, gradient energy, and entropy bounds on both components.

For the covariance deficit, the native squared estimate remains

\[
\mathbb E|F^{\mathrm{ker}}(z,w)|^2
\le k(z,w)k^{(2)}(z,w).
\]

Its plane pair-local integral is \(O(\varepsilon^{4-3p})\), and its bulk pair-local integral is \(O(\varepsilon^{3-p})\). For small \(\varepsilon\), no cross pair lies in the collision region. These are positive powers in the claimed range.

The map \(K:L^2(\nu)\to L^4(\nu)\) follows from Young's inequality on each component and boundedness of the cross kernels. The mixed measure of a small ball is at most \(C\varepsilon^2\). Consequently both the score-entropy truncation and the physical-index recovery in the companion Hessian proof extend to this mixed space.

The Gaussian branch supplies finite joint bulk and trace moments through the cited native covariance-regularity and slab argument. A positive smooth envelope on the disjoint union dominates the observed region and yields the same nonnegative Wick-gap argument as in the companion theorem. These stated inherited regularity inputs must be retained; abstract bulk weak convergence alone would not justify restriction to the plane. With them, the all-fixed-degree consequence and matched likelihood convergence apply to the full mixed experiment.

## Regression transfer

The measure-theoretic stability estimate is dimension independent. With \(Z=T-\ell(Y)\), \(g=\mathbb E_P[Z\mid Y]\), and clipped \(g_L\), the centering \(\mathbb E_Q[Z\mid Y]=0\) gives

\[
|\mathbb E_P[Zg_L]|
\le C_4^{1/4}L\delta^{3/4}.
\]

This follows from Hölder for the variation measure, whose fourth-moment integral is bounded by that under \(P+Q\). Posterior Jensen gives \(\mathbb E_Pg^4\le C_4\), and

\[
\mathbb E_Pg^2
\le C_4^{1/4}L\delta^{3/4}+C_4L^{-2}.
\]

Taking \(L=\delta^{-1/4}\) gives \(C(C_4)\delta^{1/2}\). The definition \(\delta=\|P-Q\|_{L^1}\) is used consistently; no density lower bound is needed. Marginalization to \((T,Y^P)\) can only reduce this distance.

## Exact original-source recovery

The auxiliary scalar has the exact normalization

\[
T_a=\sum_xa^{3/2}f(ax)Y^B_{a,x}
=c a^{3-\Delta}\sum_xf(ax)\sigma_x+Z_{f,a}
=U_a+Z_{f,a}.
\]

The added noise is independent of the complete plane record and has bounded variance. Thus its conditional mean given that record is exactly the original source posterior.

The full matched Gaussian reference has the exact true joint covariance. Its conditional mean of \(T_a\) given the plane coordinates is therefore

\[
(c_a^P)^{\mathsf T}(I+K_a^P)^{-1}Y_a^P,
\]

which is also the actual optimal full linear predictor for \(U_a\). No projection onto finitely many smooth plane statistics occurs at this step.

The uniform fourth-moment check is sound. A positive source envelope bounds the signed source's fourth moment. For \(v=(I+K^P)^{-1}c^P\), positivity and the linear prediction inequality give \(\|v\|^2\le\operatorname{Var}(U)\). The inherited output log-Sobolev estimate then bounds the fourth moment of the centered linear predictor even when \(v\) has mixed signs. Under the matched Gaussian law, the corresponding residual is Gaussian with bounded variance. These facts justify application of the stability lemma and prove (14).

## Conditional trace residual

The finite symmetric free-box identity is exact:

\[
\mathbb E\operatorname{Var}(M_a\mid Y_{a,R,\alpha})
=C_a-\mathbb E(\mathbb E[U_a\mid Y_{a,R,\alpha}])^2.
\]

The source theorem identifies the second term's limit at every fixed \(R,\alpha\); the hypothetical joint moment limit identifies \(C_a\). The final source note strengthens the diagonal box exhaustion from [boundary-information.md](boundary-information.md#the-additional-saturation-gap) by choosing one expanding patch \(D_{R(a)}\) and one symmetric free-box sequence for all strengths. Its finite spin marginal approximates the infinite-free law within total variation \(\eta_a\), where \(\eta_a(1+\|U_a\|_\infty^2)\to0\). Gaussian-channel contraction is uniform in strength. Since squared-loss minimization can restrict predictors to the source's bounded range, both the explained variance and reflected covariance change by at most \(C\|U_a\|_\infty^2\eta_a\), uniformly over smaller patches. This verifies that the same \(M_a\) sequence works for every fixed \(R,\alpha\). No infinite-half-space conditional independence is required, and (16) follows with the stated limit order.

For the product test \(f(t,z)=\eta(t)g(z)\), let \(\rho=(3-p)/2\in(1/2,1)\). At tangential frequency \(q>0\), the normal covariance is a nondegenerate positive Laplace mixture of \(e^{-r|t|}\), with density proportional to \((r^2-q^2)^{-\rho}\) for \(r>q\). Its mass at \(t=0\) is finite. For \(t,u>0\),

\[
Q_q(t+u)-\frac{Q_q(t)Q_q(u)}{Q_q(0)}>0
\]

is a positive multiple of the covariance of two strictly decreasing functions of the same nondegenerate random variable. Smearing with nonzero \(\eta\ge0\) and integrating against \(|\widehat g(q)|^2\) preserves strict positivity. The support and smoothness hypotheses ensure the required finite integrals.

Monotone Gaussian projection as patch size and strength increase gives the full trace explained variance, in either iterated order. Therefore (17), with \(r_f>0\), follows from (16). This is a conditional native residual identity and does not contradict finite-volume locality. Exclusion of the Gaussian branch would additionally require a saturation estimate taking the mesh limit before the growing-patch and large-strength limits.

## Scope

The mixed experiment removes the fixed-strength original-source posterior gap in the strict range \(1/2<\Delta<2/3\), conditional on the stated Gaussian branch and inherited comparison inputs. It neither establishes that branch nor settles the endpoint, the wider target exponent range, conformal covariance, or microscopic saturation. No marked pair theorem or unproved source-profile compactness assertion is substituted into the argument.
