# Independent review of the boundary observation bound

Review date: 2026-10-06. Reviewed the complete [boundary information note](boundary-information.md), equations (1)–(29), including the added reference diagnostic (17a) and slab discussion (28a)–(28c), and independently reconstructed its finite channel identity, plane summation, covariance normalization, entropy argument and Gaussian projection. The review also checked the primary DSS statement and the inherited Markov note's finite-box order of limits. A separate calculation by the exponent-search agent checked the whole-plane summation, natural-strength norm estimate and endpoint. The inherited diagnostic (17a) is credited to its previous exact derivation; that calculation and its historical arithmetic checker were not rerun.

## Verdict

The main design restriction is valid under its explicit covariance hypothesis. For every fixed bulk linear smear separated from the plane and every finite coordinatewise Gaussian observation of any part of that plane,

\[
\mathbb E\bigl[\mathbb E(U_a\mid Y_a)^2\bigr]
\le C_f a^{2\Delta-1}\|K_a\|_{\mathrm{HS}},
\qquad K_a=A_aG_{I_a}A_a,
\quad \tfrac12<\Delta<1.
\]

The constant is independent of the chosen plane set, its diameter and its diagonal precision profile. A uniformly bounded Hilbert–Schmidt budget therefore gives vanishing explained variance for this linear smear. This is a conditional exact-lattice theorem, not a Gaussian replacement calculation. Its covariance upper bound is not presently proved unconditionally for the target with any strictly positive anomalous exponent, but the note correctly derives it under the target's full pure-power second-moment convergence.

The natural surface experiment has bounded covariance operator norm on a fixed physical patch but divergent covariance Hilbert–Schmidt square. Its likelihood moments against standard white noise really diverge; the obstruction is not merely that an existing upper-bound proof fails. This conclusion is specific to that reference. It does not disqualify covariance-matched likelihoods, the operator-norm-based transport theorem or a source-specific posterior limit. Such a posterior limit would still need the separate uniform boundary saturation estimate identified in the note.

No assertion of non-Gaussianity, full scaling convergence or conformal covariance follows from this result. In particular, vanishing conditional mean of each linear smear does not itself establish independence of the bulk field and the observation, or vanishing Shannon mutual information.

## Finite identity and DSS scope

For a finite zero-field ferromagnetic Ising system, put $A=\operatorname{diag}(\sqrt{s_i})$, $s_i\ge0$, and use the Brownian record

\[
R_t=tA\sigma_I+W_t.
\]

Conditioning on the record gives the finite likelihood

\[
\exp\left(\sum_i\sqrt{s_i}R_{t,i}\sigma_i
             -\frac t2\sum_i s_i\sigma_i^2\right).
\]

The second term is constant. Thus posterior pair couplings remain nonnegative and only real, possibly signed, fields change. With the innovation Brownian motion $J_t$, the Bayesian quotient satisfies

\[
d\mathbb E(U\mid R_{[0,t]})
=\sum_i\sqrt{s_i}\operatorname{Cov}_t(U,\sigma_i)\,dJ_{t,i}.
\]

Itô isometry gives the note's derivative identity without an extra factor of two. Bounded spins and a finite source justify integration at this stage. The sufficient statistic at time one has the law of the stated Gaussian channel.

[Ding–Song–Sun, arXiv:2107.09243v3](https://arxiv.org/abs/2107.09243v3), last revised 2022-03-28, Corollary 1.3, equation (1.4), allows arbitrary signed external fields on a finite graph with nonnegative pair couplings. The archived primary TeX and the live version record were checked. Ferromagnetic association gives the other side of the entrywise bound. Consequently

\[
\bigl|\operatorname{Cov}_t(U,\sigma_i)\bigr|
\le\sum_x|w_x|G(x,i)=F_i.
\]

This is an entrywise absolute-source estimate, not the generally invalid Loewner inequality $C_h\preceq G$. It does not use CJN coupling monotonicity. Integrating and applying Cauchy–Schwarz yields

\[
\mathbb E\bigl[\mathbb E(U\mid Y)^2\bigr]
\le\sum_i s_iF_i^2
\le\left(\sum_i s_i^2\right)^{1/2}
     \left(\sum_iF_i^4\right)^{1/2}
\le\sqrt B\left(\sum_iF_i^4\right)^{1/2},
\]

because $K_{ii}=s_i$ and $B=\sum_{ij}K_{ij}^2$. Each step preserves arbitrary signed source coefficients. A dense readout with independent standard noise would have a nonconstant quadratic spin penalty and is outside this argument.

## Plane summation and limit order

The later source-hypothesis amendment was also checked. The decreasing axial correlation $q(n)$ and the inequalities $q(|x|_1)\le\tau(x)\le q(|x|_\infty)$ are stated in [Duminil-Copin–Panis, arXiv:2404.05700v2, footnote 1](https://arxiv.org/html/2404.05700v2). A fixed nonnegative smooth test which is at least one on a sufficiently small cube gives order $n^6$ lattice pairs at spacing $1/n$ with displacement norm at most $n$. Its normalized variance is therefore at least $c n^{2\Delta}q(n)$. Full second-moment convergence bounds this variance at every large integer $n$, proving $q(n)\le Cn^{-2\Delta}$ and then the full covariance upper envelope. The proof needs no Gaussianity. The amendment correctly avoids claiming that an arbitrarily sparse scaling subsequence suffices.

Let $p=2\Delta$, and assume $G(x,i)\le C(1+|x-i|)^{-p}$. For a source supported at distance at least $d>0$ from the plane, the compact-support proof of (8) is correct. In fact it extends to a real Schwartz source with the same separation: the triangle inequality gives

\[
|ax-ai|^{-p}
\le C_d(1+|ax|)^p(1+|ai|)^{-p}.
\]

The weighted Schwartz sum is uniformly $O(a^{-3})$, so

\[
F_{a,i}\le C_f a^\Delta(1+|ai|)^{-2\Delta},
\qquad
\sum_{i\in P}F_{a,i}^4
\le C_f a^{4\Delta-2}.
\]

The last bound is over the entire plane, using integrability of $(1+|z|)^{-8\Delta}$ in two dimensions. Enlarging a sparse or remote observation support cannot evade it. The power $a^{2\Delta-1}$ after taking the square root is correct.

For each fixed lattice spacing and finite observation set, exhaust the prescribed free state by finite free boxes before varying the observation set or the spacing. Finite real-field reweighting depends on finitely many spins, has a positive denominator, and passes through finite-marginal convergence. Hidden spins must remain integrated in the marginal; the induced free graph on the observed sites would be a different measure. The note uses the correct marginal.

For separated Schwartz sources, source truncation is harmless at fixed $a$: the coefficient sum is absolutely convergent, so the source and its conditional expectation converge uniformly in the truncation radius. One may also extend the bound to a countable plane record by increasing finite observed subsets and applying the $L^2$ martingale convergence theorem whenever the global budget is finite. This extension needs no density of the infinite record relative to white noise.

The saturation argument must remain a finite-box statement followed by a diagonal choice of symmetric outer boxes. Such a choice can approximate the nonlinear explained variances as well as moments: for fixed $a$, the target is bounded and squared-loss minimization can restrict its predictors to that same bounded range. Thus the minimum squared error is continuous under total-variation convergence of the finite spin marginal and its Gaussian output kernel. Choosing boxes large enough for a growing finite list of $(R,\alpha)$ experiments is legitimate. No infinite-half-space conditional-independence assertion is needed.

## Natural normalization and endpoint

On a regular fixed patch with $|I_a|\asymp a^{-2}$, the normalized cell vector is $a^{-1}\mathbf1_{Q_i}$. The coefficient of the piecewise constant trace $c a^{-\Delta}\sigma_i$ is $c a^{1-\Delta}\sigma_i$. Therefore the natural diagonal precision is exactly

\[
s_a=\alpha c^2a^{2-2\Delta}.
\]

For $1/2<\Delta<1$, the plane row sum and plane square sum give respectively

\[
\|K_a\|_{\mathrm{op}}\le C_D\alpha,
\qquad
|I_a|s_a^2\le B_a
\le |I_a|s_a^2\sum_{z\in\mathbb Z^2}\tau((0,z))^2.
\]

The final series converges because $4\Delta>2$. Hence the exact order is $B_a=\Theta(a^{2-4\Delta})$ for fixed positive $\alpha,c$ and patch. This strengthens the note's diagonal lower bound but does not change its conclusion.

At $\Delta=1/2$, the main inequality has no vanishing power. The covariance upper bound alone yields only $B_a=O(\log(1/a))$ and a positive constant lower bound at natural strength. Logarithmic divergence needs a matching plane covariance lower bound; independent spins demonstrate why the upper bound alone is insufficient. Under Coulomb two-sided asymptotics the natural budget does grow logarithmically. The Gaussian trace screening residual then vanishes, consistently with the ordinary GFF. At $\Delta=1$, the surface Riesz singularity is no longer locally integrable. Neither endpoint is covered by the stated theorem.

Positive limiting linear prediction at natural strength requires the additional separated directional asymptotic in (18), or a suitable nonzero lower cross-covariance profile. The upper envelope alone does not prove it. Under (18), the note's source kernel normalization

\[
u_a(z)=c a^{-\Delta}\operatorname{Cov}(U_a,\sigma_i)
\]

is correct. In normalized cell coordinates the cross-covariance vector is $\sqrt\alpha\,a u_a(i)$, so finite normal equations give precisely

\[
q_\alpha=\alpha\langle u,(I+\alpha K_D)^{-1}u\rangle.
\]

The near-diagonal Schur bound is $O(\epsilon^{2-2\Delta}+a^{2-2\Delta})$ and vanishes in the stated order. Away from the diagonal, (18) gives uniform convergence. Thus the claimed operator-norm convergence is justified without Hilbert–Schmidt convergence. Nonnegative nonzero $f$ makes $u\ne0$ and $q_\alpha>0$; a general signed source needs that nondegeneracy separately.

## Entropy and reference dependence

The output covariance is $I+K$ because the prior mean vanishes. With $q=N(0,I+K)$ and $\gamma=N(0,I)$, both the Gaussian covariance decomposition and the scalar integral estimate are exact:

\[
H(\nu\mid\gamma)
=H(\nu\mid q)+\frac12\sum_j[\lambda_j-\log(1+\lambda_j)]
\ge\frac{B}{4(1+\kappa)}.
\]

All quantities are finite for a fixed finite Gaussian mixture. Jensen under $\nu$ gives $\log\mathbb E_\gamma(d\nu/d\gamma)^p\ge(p-1)H(\nu\mid\gamma)$ for each fixed $p>1$. The written theorem uses this precise range and makes no divergence claim for Rényi orders below one.

There is a useful stronger corollary that needs no bounded-operator assumption. Since $K\succeq0$,

\[
\kappa\le\sqrt B,
\qquad
H(\nu\mid\gamma)\ge\frac{B}{4(1+\sqrt B)}.
\]

Thus any diagonal plane profile retaining a positive amount of the bulk smear's explained variance forces $B_a\to\infty$ and consequently divergent white-reference entropy and every fixed $p>1$ likelihood moment. Conversely, uniformly bounded such likelihood moments force bounded $B_a$, and hence vanishing explained variance. The claim concerns prediction of the linear smear, not all possible bulk observables.

The Gaussian Riesz record itself is singular relative to white noise: the affinity formula (22) has the correct constant and tends to zero because $K_D$ is not Hilbert–Schmidt. This supports the reference qualification rather than a non-Gaussianity claim. The inherited [covariance-matched observation note](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/covariance-matched-observation-reference.md) already gives the independent-sign countercalibration where raw covariance Hilbert–Schmidt divergence coexists with proximity to the covariance-matched Gaussian. That diagnostic was not recomputed in this review. It does not prove a matched-reference estimate for the critical model.

## Saturation and remaining gap

In a finite symmetric free box, reflection fixes the complete separating-plane configuration, and nearest-neighbor locality conditionally separates the two sides. Thus $C_a=\mathbb E M_a^2$. A noisy plane record is conditionally independent of the two sides given that configuration, yielding the exact projection identity

\[
C_a-\mathcal I(U_a;Y_{a,R,\alpha})
=\mathbb E\operatorname{Var}(M_a\mid Y_{a,R,\alpha}).
\]

Recovering finitely many spins at fixed $a$ by sending precision to infinity is correct. It is insufficient to reverse the order with the scaling limit. The Gaussian trace residual in (26) is strictly positive for the stated product test: the transverse covariance is a nondegenerate positive mixture of $e^{-r|t|}$, and the covariance of the two strictly decreasing functions $e^{-rt}$ and $e^{-ru}$ is positive. The mixture is integrable exactly in the parameter range used. This independently checks the sign and the endpoint distinction; it does not identify the trace with an arbitrary boundary germ.

Accordingly (27) and the missing estimate (28) are logically consistent. A fixed-strength posterior limit would identify the first iterated limit but cannot supply uniform saturation. The final Poincaré criterion (29) is also correctly normalized: its gradient is $A\operatorname{Cov}(\sigma_I,U\mid Y)-v$. The operator-norm constant remains bounded on fixed natural-strength patches, but the source gradient budget is only bounded, not shown to vanish. The note retains that missing input rather than concluding nonlinear prediction from zero-field moment convergence.

## Slab extension

The amended slab discussion makes the correct distinction between surface and volume observations. On a bounded three-dimensional set, the Riesz covariance square is locally integrable exactly when $4\Delta<3$. Thus its fixed positive-width slab is not excluded by the plane Hilbert–Schmidt obstruction. Application of the inherited all-strength volume theorem still requires that theorem's full hypotheses; this review does not independently certify that broader proof. At $\Delta=3/4$, the volume covariance square has the stated logarithmic divergence.

For a complete microscopic separating slab, conditioning gives independent sides but generally different conditional means $M_a^+$ and $M_a^-$. The observation depends only on the slab and independent noise, so conditional total covariance yields exactly

\[
\mathbb E\operatorname{Cov}(U_a^+,U_a^-\mid Y_a)
=\mathbb E\big[(M_a^+-\mathbb E[M_a^+\mid Y_a])
                 (M_a^--\mathbb E[M_a^-\mid Y_a])\big].
\]

This is (28a); Cauchy–Schwarz gives the asserted product of residual $L^2$ norms. A finite patch record may be used because it is generated from the complete slab, although finite-patch noiseless reconstruction by itself need not determine the complete-slab conditional means.

For a Bernoulli erasure mask independent of the spins, conditioning on its recorded spin pattern deletes the pinned variables and adds real external fields at adjacent unpinned sites. The remaining pair couplings are unchanged and nonnegative. DSS therefore bounds each conditional central covariance by the zero-field covariance on that same deleted graph. Ferromagnetic association supplies nonnegativity, proving (28b). The sources lie outside the observed slab, and their nonnegative coefficients allow direct summation, giving the normalization $c^2a^{6-2\Delta}$ in (28c). The probability $p_a=\alpha c^2a^{3-2\Delta}$ is understood for sufficiently small $a$ at fixed $\alpha$; a definition at arbitrary spacing can replace it by $\min\{1,p_a\}$.

The deleted-graph inequality is only a sufficient screening criterion. Its right-hand side has not been shown to vanish at this density, and removing the signed fields can discard useful predictive information. Neither exact lattice locality nor fixed-strength volume posterior convergence supplies the uniform bound. The note also correctly requires a separate positive Gaussian residual in the matching slab observation limit; its plane trace calculation alone does not prove that stronger assertion.

The complete written note passes this review as a conditional design restriction with explicit remaining estimates. The review establishes neither a critical boundary approximation nor the inherited all-strength volume theorem beyond its stated use.
