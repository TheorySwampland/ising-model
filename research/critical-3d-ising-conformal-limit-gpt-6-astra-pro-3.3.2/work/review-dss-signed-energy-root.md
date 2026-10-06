# Root review: the corrected matrix theorem and strict native energy response

Date: 2026-10-06. The complete [matrix theorem](fourth-cumulant-matrix-and-field-comparison.md), [signed-energy addendum](gaussian-law-flow-signed-energy.md), and [primary audit](review-dss-hessian-and-loewner.md) were read. The root independently derived the signed Hessian argument, the quantitative Gram projection, strict native response, and scale-wise lower bound. All mathematical claims in the final versions pass. A missing backslash before `qquad` in the addendum's (6.2) was the only correction requested in this final review; it does not change the mathematics. The final proof hashes and drafting-to-repository filename map are in [the source record](../input/gaussian-law-flow-sources.json).

## 1. The quantifier that changes the conclusion

The primary source is [Ding–Song–Sun, arXiv:2107.09243v3](https://arxiv.org/pdf/2107.09243v3), dated 28 March 2022. The root read its finite setup, Theorem 1.1, the full induction and Lemma 2.1 in Section 2, and both proofs of Corollary 1.3. The independent author and source auditor also checked this proof. The needed field is finite, arbitrary, and signed; no subcriticality or nonnegative background-field premise appears in the adopted corollary.

For each fixed marked pair and arbitrary real vector r, set

\[
F_r(t)=\operatorname{Cov}_{tr}(\sigma_a,\sigma_b).
\]

The external inequality applies to every t and gives \(F_r(t)\le F_r(0)\). Finite-dimensional analyticity and the maximum at zero therefore give

\[
0\ge F_r''(0)=\operatorname{cum}_0(\sigma_a,\sigma_b,r\cdot\sigma,r\cdot\sigma)=-r^TD^{ab}r.
\]

This derivative has precisely the three fourth-cumulant subtractions, including two equal cross terms. It remains valid with coincident marks. The direct repeated-mark formula \(D^{aa}=2G_{\cdot a}G_{\cdot a}^T\) independently verifies that boundary case.

The initial exploratory checkpoint and its structural review missed this Hessian consequence. Their valid Schur, tree and replica calculations are preserved [in the archive](archive/fourth-cumulant-matrix-before-dss.md), along with the [old review](archive/review-fourth-cumulant-matrix-before-dss.md). Their missing-PSD status is superseded. The current theorem does not infer a Loewner order from the entrywise order of two fixed matrices; it uses the inequality's entire signed-field dependence.

## 2. Two-pin Schur reduction and its quantitative form

With \(g=G_{ab}\in(0,1)\), the marked block is \(A=2g\left(\begin{smallmatrix}1&g\\g&1\end{smallmatrix}\right)\). The remaining Schur complement is exactly \((1-g^2)(C^- - C^+)/2\). The coefficient is positive and the direction is therefore opposite-pin covariance greater than aligned-pin covariance. The old independent review checked this identity before the Hessian observation, and the new source audit derives it independently using the four pin probabilities.

For fields \(H\ge|h|\), adjoining edges \((H_i+h_i)/2\), \((H_i-h_i)/2\) to two new zero-field spins produces precisely H under aligned pins and h under opposite pins. A positive finite edge between the new spins makes \(g>0\), including the all-zero attachment case; it contributes only a constant after conditioning. Thus

\[
C_h\succeq C_H\qquad(H\ge|h|)
\]

follows on every finite graph. This conclusion permits signed test vectors. It does not compare an arbitrary mixed-sign field's covariance to zero field in Loewner order.

For an arbitrary vector r, the marked entries of \(D^{ab}r\) are \(2g((Gr)_a,(Gr)_b)\). Projection in the positive-semidefinite Gram space gives

\[
r^TD^{ab}r\ge\frac{2g}{1-g^2}(s_a^2+s_b^2-2gs_as_b)\ge g(s_a^2+s_b^2),\qquad s=Gr.
\]

The last step uses \(s_a^2+s_b^2-2gs_as_b\ge(1-g)(s_a^2+s_b^2)\). The repeated-mark case gives equality in the final bound; disconnected marks give zero. Summing with positive source weights yields exactly the factor two in

\[
-\operatorname{cum}(Z,Z,Y,Y)\ge2\sum_a f_a(Gf)_a\operatorname{Cov}(Z,\sigma_a)^2.
\]

This controls a signed direction with positive marks. It is different from an entrywise sign after one-sided multiplication by \(G^{-1}\), so it does not settle the separate one-leg amputation problem.

## 3. Positive-source convexity and the raw convolution statement

For \(\mathcal F(f)=-\kappa_4(f\cdot\sigma)\), the Hessian on the positive cone is \(-12\kappa_4(r\cdot\sigma,r\cdot\sigma,f\cdot\sigma,f\cdot\sigma)\), hence nonnegative in every signed direction. The diagonal marked terms give \(\mathcal F(f)\ge2\sum_a f_a^4\), ensuring strict positivity for a nonzero positive source.

Convexity of the unit sublevel set, together with degree-four homogeneity, proves the triangle inequality for \(\mathcal F^{1/4}\). Taking a fourth root of a general convex function would not justify that step; the full homogeneous-gauge argument is present. Finite convex mixtures of integer translates contract this gauge. Absolute-source convergence then gives the same statement for every integer probability convolution in the stationary free state. This contracts the raw fourth defect and supplies no comparison with the simultaneous change of variance.

## 4. Infinite-volume passages and strictness at every N

At a fixed real N, both the Gaussian source and its center derivatives have summable coefficients. Their spin sums and exponential tilts are bounded by deterministic constants depending on that fixed N and the fixed real tilt. Reflected finite boxes therefore pass every required moment and tilted covariance to the prescribed free state by local convergence and source truncation. No analyticity of an infinite-volume pressure is required. For the nonnegative series in the quantitative bound, first keeping finitely many marked sites and then increasing their set gives the required inequality by monotone convergence.

Reflection kills \(\mathbb E Z_iY_N\) and kills the mean of each gradient also under the real Gaussian tilt. The native covariance \(\operatorname{Cov}(K_N,Y_N^2)\) is consequently the sum of the relevant connected fourth cumulants. Off-center families need not have that exact Wick cancellation; the proof does not assume it there.

The bipartite DLR specification gives the elementary signed variance coercivity

\[
\operatorname{Var}(r\cdot\sigma)\ge\tfrac12\operatorname{sech}^2(6\beta_c)\sum_xr_x^2.
\]

Each Gaussian gradient has a nonzero coefficient vector for every N>0. Thus its covariance with the individual spins cannot vanish identically. Since \(f_a>0\) and \((Gf)_a\ge f_a\), the quantitative fourth bound is strictly positive. This proves the strict native negative covariance for all N>0 without a scaling hypothesis.

For ordered nonnegative real tilts, the Loewner comparison and the reflection-zero gradient means make \(Q_N(z)=\mathbb E_zK_N\) nonincreasing in z≥0. Spin flip makes it even. Its second derivative at zero is the already strictly negative native covariance. Analyticity at fixed N first makes \(Q_N(z)<Q_N(0)\) near zero; monotonicity extends strictness to every real z≠0. No uniform-in-N neighborhood or imaginary-field inequality is asserted.

## 5. The all-scale quantitative bound has no missing normalization factor

The retained spectral coercivity gives a fixed lower gradient variance and a fixed-ratio Gaussian variance bound. A gradient tail outside radius RN is dominated by \(Ce^{-R^2/8}b_Nw_{\sqrt2N}\), so its L² norm is uniformly small for a fixed sufficiently large R. The addendum chooses that norm at most \(\sqrt{v_0}/2\). Since \(\operatorname{Var}Z_i\ge v_0\), its covariance with the truncated gradient is at least half its variance; no upper-variance constant is missing from this choice.

Within the retained window, restricting the covariance convolution to the susceptibility cube gives \((Gf)_a\ge c_Rb_N\chi_{\lfloor N\rfloor}\) and \(f_a\ge c_Rb_N\). The Cauchy–Schwarz denominator is therefore at most \(C_RN^3/\chi_{\lfloor N\rfloor}\); the two factors of \(b_N\) cancel. The quantitative Schur bound yields

\[
-\operatorname{Cov}(K_N,Y_N^2)\ge c\chi_{\lfloor N\rfloor}/N^3.
\]

Its rescaled strict divergence uses the already credited and fully reviewed original-unit susceptibility refinement. It is an all-large-real-scale gradient-response result. It does not replace or improve the earlier Binder estimate merely by comparing their differently normalized expressions.

## 6. Raw monotonicity, the phase correction and the actual open estimate

In the native fourth flow, multiplication by \(V_N^2/N^{12}\) exactly cancels \(4c_NB_N\). Combining the quantitative response with \(V_N\asymp N^3\chi_N\) gives a negative term of order \(\chi_N^3/N^9\), while the center error remains exponentially small. The resulting raw quantity eventually decreases strictly and tends to zero by the infrared variance upper bound. This is not a positive critical Binder anchor.

The real characteristic equation for \(H_N(z)=z^2/2-\log M_N(z)\) has velocity \(\dot z=-c_Nz\). Its energy term is negative along that moving-amplitude characteristic. The fixed-amplitude standardized marginal law follows a different comparison, so no law convergence is inferred.

For the center average, differentiating the raw fourth cumulant produces the coefficient 12 in front of the gradient cumulants. Each has the required sign even when its Wick cross covariance is nonzero. Center periodicity removes the Laplacian exactly. If the random center is instead made part of the scalar law, its fourth cumulant contains the additional term \(-3\operatorname{Var}_{\mathrm{phase}}(\operatorname{Var}(W_N\mid\mathrm{phase}))\) in the negative-cumulant convention. The proof retains it and does not transfer exact monotonicity to that mixture by approximation.

The remaining standardized fourth response is \(\partial_{\log N}\log B_N=4c_N-12\theta_N+\text{integrable error}\), with \(\theta_N=-\operatorname{Cov}(K_N,Y_N^2)/B_N>0\). The error is integrable by the retained actual Binder lower bound. Neither a sign nor a convergent signed integral for \(4c_N-12\theta_N\) has been proved. The low Lee–Yang coordinates, the independent centered pure-power normalization integral, the entropy score-curvature term, and the full conformal target remain open.
