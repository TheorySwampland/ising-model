# Strength-homogeneous Fisher bounds and prediction from arbitrary observation subsets

Adopted in Ising 3.3.3, batch 75, with the [complete independent nonauthor review](review-strength-homogeneous-fisher-and-subset-prediction.md). The frozen 327-LF manuscript is unchanged. Its fixed original bulk normalization, fixed beta>0, genuine zero-field free prior, deterministic bounded rates and same-SQ defect-zero hypothesis remain essential. The older pending-review and unpublished-source notes retain their historical meaning. [Exact sources, roles and later PE comparison](../input/strength-homogeneous-source-audit.md).

2026-10-08 UTC. Unit **Ising 3.3.3**. New joint author manuscript by **root and retained_profile_continuation**. Complete independent nonauthor review of this new proof is required before adoption. The exact source identities, reading boundaries and contributions are recorded separately.

The theorem supplies a cubic, uniformly small-strength bound for the excess of the actual Gaussian posterior over its optimal deterministic linear predictor. The target can lie outside the observed sites. The prior is any genuine zero-field free induced domain, with zero signal at deleted sites, and all rates and defects retain the original bulk normalization. A quartic finite-window matched Fisher bound is proved on the way. The hypothesis that the original Binder defect tends to zero remains on the same prescribed SQ sequence.

## 1. Original quantities and the two precise input estimates

Use the original critical free nearest-neighbor Ising state \(\mu\) on \(\mathbb Z^3\), its covariance \(G\), and exactly the existing SQ tail on which the cited input bounds hold. Define
\[
 w_i=e^{-|i|_2^2/(2R^2)},\quad W=\sum_iw_i,\quad
 \lambda=\sum_iw_iG(0,i),\quad q_i=w_i/\lambda,\quad
 V=E_\mu\Big(\sum_iw_i\sigma_i\Big)^2,\quad
 \delta_R=-\frac{\kappa_4^\mu(\sum_iw_i\sigma_i)}{2V^2}.
 \tag{SHF1}
\]
The original estimates are \(V\asymp W\lambda\), \(G*w\le\lambda\), and \(\sum_iq_i=W/\lambda<\infty\) at each fixed \(R\). Neither \(V\), \(q\), \(\lambda\), nor \(\delta_R\) is recomputed after deleting spins or restricting observations.

Let \(H\) be a finite induced subset with the original couplings and free boundary, and set \(\zeta_i^H=\sigma_i\) on \(H\), \(\zeta_i^H=0\) outside \(H\). For a finite set \(L\), put
\[
 \xi=(\sqrt{q_i}\,\zeta_i^H)_{i\in L},\qquad
 K=E_H[\xi\xi^{\mathsf T}],\qquad 0\preceq K\preceq I_L .
 \tag{SHF2}
\]
Indeed \(0\le G_H(i,j)\le G(i,j)\); the Schur vector \(\sqrt{w_i}\) gives \(\|K\|\le1\). This uses an entrywise covariance comparison and the absolute-value quadratic form, not \(G_H\preceq G\).

The exact new input is the domain-uniform theorem DO10/DO14, whose frozen author and complete independent review were both read in full for this continuation. Choose its fixed \(0<\alpha_0\le1/64\), and fix once and for all
\[
 0<\beta\le\alpha_0 .
\]
For the actual strong channel
\[
 Y_\beta=\sqrt\beta\,\xi+N,\quad C_\beta=I+\beta K,\quad
 \nu_\beta(z)=
 \frac{dp_\beta}{dN(0,C_\beta)}(C_\beta^{1/2}z),
 \qquad z\sim\gamma_L=N(0,I_L),
\]
those inputs state
\[
 \epsilon_\beta:=\|\nu_\beta-1\|_{L^2(\gamma_L)}^2
 \le\beta^3 e_R,\qquad
 \big(E_{\gamma_L}\nu_\beta^{-2}\big)^{1/2}\le L_\beta<\infty .
 \tag{SHF3}
\]
The constants are uniform in the genuine finite \(H,L\). The bounded numbers \(e_R\) depend only on the original model and SQ calibration, and \(e_R\to0\) on any specified same-SQ branch with \(\delta_R\to0\). DO constructs them by an infimum of fixed-degree estimates; no rate in \(R\), existence of such a branch, or all-degree constant is presumed. One can take \(L_\beta=\exp(c_\beta\beta^3/2)\) with a scalar constant \(c_\beta\) supplied by DO10. The notation \(L_\beta\) will mean any fixed uniform bound in SHF3.

Only these finite estimates, the original covariance bound, and the elementary Gaussian analysis below are needed. DO's comparison of two actual output laws, its current-law average, and any later proposed output-\(\Xi\) estimate are not additional premises.

## 2. Actual anisotropic degradation and the correct reference kernel

Let \(S=\operatorname{diag}(d_i:i\in L)\) with
\[
 0\le d_i\le t,\qquad 0<t\le\beta/4,\qquad
 Y_S=\sqrt S\,\xi+N_S,\qquad C_S=I+\sqrt S K\sqrt S .
 \tag{SHF4}
\]
These \(d_i\) are multipliers of the original \(q_i\), so the physical spin precision is \(d_iq_i\). They may depend deterministically on \(R,H,L\), and no positive minimum is assumed.

Put \(D=\sqrt{S/\beta}\). On one actual experiment,
\[
 Y_S=D Y_\beta+(I-D^2)^{1/2}N',
 \tag{SHF5}
\]
where \(N'\) is independent. Conditional on \(\xi\), the total noise has covariance \(D^2+I-D^2=I\), exactly as required. The same kernel maps the matched Gaussian \(N(0,C_\beta)\) to \(N(0,C_S)\).

In whitened reference coordinates the forward relation is
\[
 z_S=M z_\beta+\eta,\qquad
 M=C_S^{-1/2}D C_\beta^{1/2},\qquad
 E[\eta\eta^{\mathsf T}]=I-MM^{\mathsf T}.
 \tag{SHF6}
\]
Indeed \(D C_\beta D+I-D^2=C_S\). In general \(M\) is not symmetric, and \(S\) need not commute with \(K\). The conditional reference law of \(z_\beta\) given \(z_S=z\) has mean \(M^{\mathsf T}z\) and covariance \(I-M^{\mathsf T}M\). Consequently define
\[
 (T_Mf)(z)=E\!\left[
 f\!\left(M^{\mathsf T}z+(I-M^{\mathsf T}M)^{1/2}Z\right)\right].
 \tag{SHF7}
\]
Then the actual weak matched density is \(\nu_S=T_M\nu_\beta\). This identity follows by pushing the actual and reference joint measures through the same kernel, or by testing their densities against a bounded function of \(z_S\).

Write \(r=\|M\|\). Since \(C_S\succeq I\) and \(K\preceq I\),
\[
 r^2\le \rho:=\frac{t(1+\beta)}{\beta}
 \le\bar\rho:=\frac{65}{256}<\frac13 .
 \tag{SHF8}
\]
This deliberately uses a bound that does not require commutation. The inverse likelihood moment requires no new anisotropic Hessian theorem: Jensen applied to the convex function \(x^{-2}\), followed by invariance of the Gaussian reference marginals, gives
\[
 \big(E_{\gamma_L}\nu_S^{-2}\big)^{1/2}
 \le\big(E_{\gamma_L}\nu_\beta^{-2}\big)^{1/2}\le L_\beta .
 \tag{SHF9}
\]
The density is positive, so this convex operation is legitimate. Zero multipliers cause no problem for SHF5--SHF9.

## 3. Exact degree cancellation and derivative smoothing

Write the orthogonal Gaussian chaos decomposition
\[
 \nu_\beta=1+\sum_{n\ge4}f_n,\qquad
 \sum_{n\ge4}\|f_n\|_2^2=\epsilon_\beta .
 \tag{SHF10}
\]
The degrees one and two vanish because the reference matches the actual mean and covariance; every odd degree vanishes by spin flip. Thus degree three also vanishes. These are exact finite-dimensional statements. DO supplies the full \(L^2\) density, so this expansion has no unproved tail premise.

For a homogeneous chaos \(f_n\), the Gaussian kernel preserves its degree and
\[
 \|T_Mf_n\|_2\le r^n\|f_n\|_2,\qquad
 \|\nabla T_Mf_n\|_2^2=n\|T_Mf_n\|_2^2 .
 \tag{SHF11}
\]
One verification uses orthogonal singular-vector changes of coordinates in SHF7, after which each normalized Hermite basis vector is multiplied by the product of the corresponding singular values. Equivalently this is the symmetric tensor action. The gradient identity is Gaussian integration by parts for the number operator; all repeated coordinate labels are already contained in the ordinary Hermite space.

The unconditional Gaussian hypercontractivity proof is the complete HC/RH18--RH19 section recorded among the sources. Its \(L^2\)-to-\(L^4\) form extends to Hilbert-valued polynomials without a dimension factor: the positive OU kernel obeys \(|P_\tau F|\le P_\tau|F|\), so the scalar inequality applies to the Hilbert norm. For a homogeneous Hilbert-valued polynomial of degree \(m\) this gives
\[
 \|F\|_{L^4(\gamma;\mathcal H)}
 \le3^{m/2}\|F\|_{L^2(\gamma;\mathcal H)} .
 \tag{SHF12}
\]
The extension follows first for finite-dimensional values, which are all that the finite gradients require.

Combining SHF11--SHF12 and using the triangle inequality followed by Cauchy--Schwarz over \(n\),
\[
 \|\nabla\nu_S\|_4^2
 \le\epsilon_\beta\sum_{n\ge4}n3^{n-1}r^{2n}
 =\epsilon_\beta\,
   \frac{27r^8(4-9r^2)}{(1-3r^2)^2}.
 \tag{SHF13}
\]
The same estimates applied to tails make the derivative series Cauchy in \(L^4\). Its \(L^2\) limit is the distributional derivative of the \(L^2\) density, and hence the classical derivative of the smooth finite Gaussian-mixture likelihood. This justifies the formula for the full density rather than only polynomials.

For later use, fix any deterministic physical direction \(p\), and put
\[
 v=C_S^{-1/2}p,\qquad a=M^{\mathsf T}v .
\]
Differentiating the finite reference kernel gives
\(\partial_v T_Mf_n=T_M(\partial_a f_n)\). The input derivative has degree \(n-1\) and squared \(L^2\) norm at most \(n|a|^2\|f_n\|_2^2\). Applying the degree-\((n-1)\) contraction and SHF12 therefore gives
\[
 \left\|\partial_v\nu_S\right\|_4^2
 \le \epsilon_\beta |a|^2
 \sum_{n\ge4}n(3r^2)^{n-1}
 =\epsilon_\beta |a|^2
   \frac{27r^6(4-9r^2)}{(1-3r^2)^2}.
 \tag{SHF14}
\]
The tail argument just given also justifies this entire directional series. There is no positivity assertion for Hermite coefficients.

## 4. Finite matched Fisher: the quartic strength factor

Hölder and SHF9 give the whitened Fisher bound
\[
 \mathcal I_\gamma(\nu_S):=
 \int\frac{|\nabla\nu_S|^2}{\nu_S}\,d\gamma_L
 \le L_\beta\epsilon_\beta
       \frac{27r^8(4-9r^2)}{(1-3r^2)^2}
 \le\mathfrak C_\beta t^4e_R .
 \tag{SHF15}
\]
For example the last inequality holds with
\(\mathfrak C_\beta=L_\beta A_0(1+\beta)^4/\beta\), where
\(A_0=108/(1-3\bar\rho)^2\); enlarging this constant below is harmless. It is uniform in \(H,L,S\) in SHF4, and \(\beta\) is fixed. No uniform claim as \(\beta\downarrow0\) is made.

The physical relative Fisher is at most SHF15 because its gradient is \(C_S^{-1/2}\nabla_z\log\nu_S\) and \(C_S\succeq I\). Also orthogonality and SHF11 yield
\(\chi^2(p_S\Vert N(0,C_S))\le r^8\epsilon_\beta\).
Neither observation is needed to pass an infinite-dimensional Fisher functional below; the posterior theorem will pass finite scalar energies instead.

## 5. The target direction: canceling the smallest precision exactly

First suppose every \(d_i>0\) in the finite set \(L\), and let \(X=u^{\mathsf T}\xi\) for any deterministic real vector \(u\). Define its actual nonlinear and optimal deterministic linear predictors by
\[
 m_S(Y)=E_H[X\mid Y_S=Y],\qquad
 \ell_S(Y)=u^{\mathsf T}K\sqrt S\,C_S^{-1}Y .
 \tag{SHF16}
\]
The latter formula follows from \(E[XY_S^{\mathsf T}]=u^{\mathsf T}K\sqrt S\) and \(E[Y_SY_S^{\mathsf T}]=C_S\succeq I\). The zero means imply that no intercept is required.

The relative score in the physical coordinates is
\[
 R_S(Y):=\nabla_Y\log\frac{dp_S}{dN(0,C_S)}(Y)
 =\sqrt S\,E[\xi\mid Y]-(C_S-I)C_S^{-1}Y .
 \tag{SHF17}
\]
It is orthogonal in \(L^2(p_S)\) to every linear coordinate of \(Y\). Put \(p=S^{-1/2}u\). Then its exact scalar projection is
\[
 p^{\mathsf T}R_S(Y)=m_S(Y)-\ell_S(Y),\qquad
 \Delta_{H,S}(u):=E m_S^2-E\ell_S^2
 =E(m_S-\ell_S)^2\ge0 .
 \tag{SHF18}
\]
This is the actual spin posterior and its actual linear subspace. It is not a Gaussian-prior substitution.

The norm of \(p\) can diverge as some \(d_i\downarrow0\); it will never be estimated. Only the direction \(a=M^{\mathsf T}C_S^{-1/2}p\) in SHF14 matters. The exact push-through identities are
\[
 \sqrt S\,C_S^{-1}=(I+SK)^{-1}\sqrt S,\qquad
 (I+SK)^{-1}
 =I-\sqrt S\,C_S^{-1}\sqrt S\,K .
 \tag{SHF19}
\]
They follow by multiplying out the corresponding finite matrices. Invertibility of \(I+SK\) follows either from the first identity when \(S>0\), or directly from the second two-sided inverse. Since \(\|K\|\le1\), \(C_S^{-1}\preceq I\), and \(\|\sqrt S\|\le\sqrt t\), the inverse has operator norm at most \(1+t\). Thus
\[
 a=\beta^{-1/2}C_\beta^{1/2}(I+SK)^{-1}u,\qquad
 |a|^2\le\frac{(1+\beta)(1+t)^2}{\beta}|u|^2 .
 \tag{SHF20}
\]
This is the cancellation of the smallest precision. It does not use a covariance inverse \(K^{-1}\), an inverse positive in every entry, or a commutation of \(S\) and \(K\).

In whitened coordinates SHF18 becomes
\[
 \Delta_{H,S}(u)
 =\int\frac{|\partial_{C_S^{-1/2}p}\nu_S|^2}{\nu_S}\,d\gamma_L .
\]
Apply SHF9, SHF14, SHF20, and \(r^2\le t(1+\beta)/\beta\). The result is
\[
 \boxed{\quad
 0\le\Delta_{H,S}(u)\le\mathfrak C_\beta t^3e_R\,|u|^2 ,
 \qquad 0<S\le tI,\quad 0<t\le\beta/4 .
 \quad}
 \tag{SHF21}
\]
One permissible common constant for SHF15 and SHF21 is
\[
 \mathfrak C_\beta=
 \frac{L_\beta A_0(1+\beta)^4(1+\beta/4)^2}{\beta}.
\]
Every factor follows before taking any limit. No inverse moment is evaluated under the wrong reference law: Hölder here is under \(\gamma_L\), precisely as in SHF9.

## 6. Zero precisions and targets outside the actual observation set

Let \(I\) be an arbitrary finite observed set, let the target have finite support \(J\), and put \(L=I\cup J\). Write \(X=\sum_{i\in J}b_i\zeta_i^H=u^{\mathsf T}\xi\), where \(u_i=b_i/\sqrt{q_i}\) on \(J\) and zero elsewhere. Keep all original positive multipliers on \(I\). At coordinates of \(L\) with multiplier zero, use an independent auxiliary channel with multiplier \(\varepsilon\), where \(0<\varepsilon\le t\). This makes SHF21 applicable.

For fixed \(H,L,R,t,u\), send \(\varepsilon\downarrow0\). The actual finite mixture means, covariances and numerator densities converge. If \(n_\varepsilon(y)=p_\varepsilon(y)E[X\mid y]\), then
\(n_\varepsilon(y)^2/p_\varepsilon(y)\le\|X\|_\infty^2p_\varepsilon(y)\).
The finite signal vectors stay in a bounded set. A common finite sum of Gaussian densities with bounded shifts, or the elementary envelope \(C\exp(-|y|^2/4)\), dominates uniformly in \(\varepsilon\). Dominated convergence therefore gives convergence of the nonlinear energies. The linear energies converge from SHF16 since every \(C_S\succeq I\).

At zero multiplier the coordinate is pure Gaussian noise independent of the target and all other output coordinates, so it contributes neither nonlinear nor linear prediction energy. Its removal yields precisely the intended \(I\)-only experiment. Consequently
\[
 \boxed{\quad
 P_{H,I,\boldsymbol d}(X)-P^{\rm lin}_{H,I,\boldsymbol d}(X)
 \le\mathfrak C_\beta t^3 e_R
       \sum_{i\in J}\frac{b_i^2}{q_i},
 \quad 0\le d_i\le t,\quad 0<t\le\beta/4 .
 \quad}
 \tag{SHF22}
\]
Here \(P=E|E[X\mid(Y_i)_{i\in I}]|^2\), and \(P^{\rm lin}\) is the squared norm of the projection onto the deterministic linear span of those same \(Y_i\). The target support need not be contained in \(I\). If \(I\) is empty or all its rates are zero both energies are zero. No score in \(I\) alone was applied to unobserved spins: the only score calculation was made on \(L\) with positive auxiliary rates, and only scalar energies were passed to the zero-rate limit.

## 7. Genuine outer domains, countable records and full targets

Fix \(R,t\) and all deterministic coefficients. A possibly infinite induced \(H\) is endowed with its free state from increasing finite free induced subsets, as in DO Section 5. For fixed finite \(I,J\), the corresponding finite spin marginal converges. All relevant target values and signal means are bounded, so the same mixture argument proves convergence of both energies. The input SHF3 and the bound SHF22 are uniform in the finite domain. They therefore pass to this actual infinite free state. No statement about every other boundary state on \(H\) is required.

Next fix a finite target \(J\), and exhaust an arbitrary countable observed set \(I\) with its given rates \(0\le d_i\le t\). On the original countable product experiment, conditional expectations converge in \(L^2\) as the observation sigma-fields increase. The deterministic linear subspaces also increase; their projections converge strongly to the projection on their closed union. Thus SHF22 passes to the complete observed record.

This linear limit has a concrete covariance formulation. On \(\ell^2(I)\), let \(S=\operatorname{diag}(d_i)\), and let \(K_{II}\) be the bounded restriction of the original \(q\)-weighted covariance on \(H\). Then
\[
 C_I=I+\sqrt S K_{II}\sqrt S,\qquad
 I\preceq C_I\preceq(1+t)I .
\]
The \(L^2\) series \(\sum_{i\in I}a_iY_i\) is defined for each \(a\in\ell^2(I)\) by its finite partial sums and covariance \(C_I\). For the target vector \(u\), its output covariance is \(f_I=\sqrt S K_{I,\mathbb Z^3}u\in\ell^2(I)\); its complete linear energy is
\[
 P^{\rm lin}_{H,I,\boldsymbol d}(X)
 =\langle f_I,C_I^{-1}f_I\rangle .
 \tag{SHF23}
\]
No actual Gaussian sample is assumed to belong to \(\ell^2\). Formula SHF23 is a bounded covariance-operator statement and also identifies the closed finite-coordinate linear span.

Finally allow any \(u\in\ell^2(\mathbb Z^3)\), equivalently any deterministic target coefficients \(b_i=\sqrt{q_i}u_i\) in the stated weighted space. At fixed \(R\), they are absolutely summable by Cauchy--Schwarz and \(\sum q_i<\infty\), so the spin sum is a bounded actual observable. More usefully,
\[
 E_H|X-X_J|^2\le\|u-u\mathbf1_J\|_{\ell^2}^2 .
\]
The nonlinear-minus-linear projection is itself an orthogonal projection, since the linear space is a subspace of the observation \(L^2\) space. Its norm is at most one. This target truncation therefore passes SHF22 to the complete \(X\), with the same right side \(\mathfrak C_\beta t^3e_R\|u\|^2\).

All passages just stated are performed at each fixed \(R,t\): auxiliary rates to zero in a finite experiment; genuine free outer exhaustion with finite target and observation; countable observation exhaustion; then target exhaustion. Since the resulting inequality is uniform in each deterministic graph, array, target and \(t\) in its declared range, one can afterwards take scale-dependent choices or their suprema. There is no assumption of a scale-uniform outer-box approximation, compatible finite whitenings, or monotonicity of a full-record Fisher functional.

## 8. Original Gaussian-enveloped targets and bounded profiles

In particular suppose the deterministic real coefficients, possibly depending on \(R\), satisfy
\[
 |b_i|\le B\,\frac{w_i}{\sqrt V}.
\]
Then
\[
 \sum_i b_i^2/q_i\le B^2\frac{\lambda W}{V}\le C B^2 .
 \tag{SHF24}
\]
Enlarge \(\mathfrak C_\beta\) once by the fixed bound for \(\lambda W/V\). Combining SHF22 with the ordered passages then gives, on the original same-SQ radii,
\[
 \sup_{\substack{H,I,\ |b_i|\le Bw_i/\sqrt V\\
                  0<t\le\beta/4,\ 0\le d_i\le t}}
 \frac{P_{H,I,\boldsymbol d}(X_b)
       -P^{\rm lin}_{H,I,\boldsymbol d}(X_b)}{t^3}
 \le\mathfrak C_\beta B^2 e_R .
 \tag{SHF25}
\]
Every \(H\) here has the declared genuine zero-field free law, including infinite induced domains defined above, and \(I\) may be finite or countable. The quantities use the original \(q,V,\delta_R\) irrespective of \(H,I,b\). The bound is finite-scale; on a specified same-SQ branch with \(\delta_R\to0\), its right side tends to zero. It covers arbitrarily small positive strength schedules in the displayed range.

For example an arbitrary deterministic bounded lattice profile \(0\le r_i\le L_0<\infty\), with original precision \(s_i=\alpha q_ir_i\), satisfies the theorem with \(t=\alpha L_0\) whenever \(0<\alpha L_0\le\beta/4\). The resulting excess is at most \(\mathfrak C_\beta B^2(\alpha L_0)^3e_R\). No smoothness, macroscopic support, or target-in-profile-support condition is needed. Taking \(r_i=\mathbf1_I\) recovers arbitrary observation subsets. This statement concerns the complete original Gaussian record and its deterministic linear span; it does not by itself compare that record with rational erasures or a dependent retained rule.

## 9. What is new relative to the checked sources

The full MP/MPR, WF/complete review, UE/complete review and coordinating strength audit were read before this manuscript was written. MP2--MP3 already prove the complete original positive-source Gaussian and erasure consequence for each fixed small strength. Its degree tail after cubic normalization is \(C\alpha^{-2}(2/3)^{2m}\), and its stated proof does not remove that strength dependence. The present Gaussian theorem uses the already available full matched density as the stronger input; differentiating its smoothed chaos, with the exact degree-four start, gives the uniform cubic bound in SHF25. The precision cancellation SHF19--SHF22 supplies arbitrary observed subsets and signed external targets.

WF7 already proves a finite whitened Fisher bound by \(\operatorname{Tr}A^3\) at every finite precision, and WF20 supplies a particular growing-strength output-TV window. Those are different estimates: they do not assert the vanishing quartic Fisher factor in SHF15. UE proves unnormalized smooth-record energy sufficiency at all finite strengths under its target-support condition; its high-strength estimator does not give SHF22 for an exterior target.

DO10/DO14 supplies the genuine-domain uniformity and the original strength-normalized density error; that contribution is fully credited. Its author v1 and independent review were frozen and actually read before the SHF author freeze. Their original statuses are preserved in the source ledger rather than silently treating a later adoption as an earlier event. The unconditional HC section supplies Gaussian hypercontractivity; its unrelated unproved labelled Hermite inequality is not used.

The separately read peer 3.3.2 CG manuscript and complete review concern an original independent vacancy mask followed by fresh free spins, all Schwartz cumulants, concentration of the random covariance and Gaussianized field limits at bounded dose. They supply no posterior/Fisher estimate used here and are recorded only for the narrow overlap check. Their actual spin law and normalization remain distinct.

## 10. Remaining original gap and authorship

The result has no informative hard-spin background. Conditioning on a native record or boundary spins creates signed fields and potentially a different conditional mean/covariance; DO's zero-field genuine-free-domain fourth budget has not been proved for that posterior. One cannot replace it by a fresh free model with the same surviving sites. Thus SHF25 does not give the missing positive order-\(tV\) lower bound in the original independent-native-plus-Gaussian experiment, an actual deletion-output likelihood second moment, or high-strength hard recovery.

For the natural microscopic-plane experiment with a fixed nonzero compact profile \(0\le\zeta\in C_c^\infty(\mathbb R^2)\), QT29--QT30 defines \(\lambda_{\rm pl}=\|\sqrt\zeta\,G_{PP}\sqrt\zeta\|\asymp\lambda/R\) on its stated SQ. Its precision \(\alpha\zeta(i/R)/\lambda_{\rm pl}\) equals \(d_iq_i\) only with \(d_i=\alpha\lambda\zeta(i/R)/(\lambda_{\rm pl}w_i)\) on that plane. The Gaussian \(w_i\) is bounded away from zero on the fixed rescaled support, and \(\zeta\) has a positive patch. Hence \(\sup_i d_i\asymp_\zeta\alpha R\). At fixed natural strength this is outside \(d_i\le t\le\beta/4\). Applying the bulk theorem at vanishing plane strength does not pay the required scale-first, high-strength plane response or mean-screen tail. No bound on an unbounded-height profile follows. QT and its complete review were fully read in the preceding CT audit; the exact normalization sections were reread here.

Root proposed the initial strong-to-weak degree-four Fisher estimate, the small auxiliary-channel extension for exterior targets, and checked the intended physical-score interpretation and limit restrictions. The retained-profile continuation independently reconstructed these steps, supplied the non-symmetric reference-kernel conventions, the inverse-moment transfer by Jensen, the unified direction \(p=S^{-1/2}u\) and cancellation avoiding a support split, the zero-rate and countable projection passages, and this complete manuscript. Both are authors of SHF. The writer's earlier independent WF review and earlier UE/HG/CS/IH author roles do not constitute independent review of this new proof. DO's independent reviewer did not contribute to SHF before its freeze.

No numerical test is needed for these Gaussian identities and projection limits. No frozen source or other unit file is changed. The requested fixed pure-power, all-mesh non-Gaussian field limit with all Schwartz moments and full Möbius covariance remains open. A new nonparticipating reviewer should reconstruct this exact manuscript before adoption.

## Exact source references

The companion ledger binds every freshly fetched full body to its exact Git blob and actual read scope. The following immutable repository paths provide the previously published mathematical inputs and overlap sources; DO's frozen blobs are separately identified until their adoption mapping is available.

- DO main: Git blob 350c05e2e7992b55309039eebf542ad85f05e141; full independent review: 1a747268b1b55c4fd9721744a401142d80696947.
- [MP and its review](https://github.com/TheorySwampland/ising-model/blob/0eb10c152860aa4cde9131324bb10ef709541679/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/matched-reference-complete-posterior.md).
- [WF and its review](https://github.com/TheorySwampland/ising-model/blob/0eb10c152860aa4cde9131324bb10ef709541679/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/whitened-fisher-and-growing-strength.md).
- [UE and its review](https://github.com/TheorySwampland/ising-model/blob/0eb10c152860aa4cde9131324bb10ef709541679/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/all-strength-smooth-record-energy.md).
- [HC: exact unconditional hypercontractivity proof](https://github.com/TheorySwampland/ising-model/blob/0eb10c152860aa4cde9131324bb10ef709541679/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/matched-reference/hypercontractivity-source.md).
- [Peer CG and its complete review](https://github.com/TheorySwampland/ising-model/blob/0eb10c152860aa4cde9131324bb10ef709541679/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/independent-vacancy-schwartz-gaussianization.md).
- [QT plane calibration and its complete review](https://github.com/TheorySwampland/ising-model/blob/d7ce0b949db860c7a5d6458c148b97fc6431edb0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/sq-plane-trace-and-profile-height.md).
