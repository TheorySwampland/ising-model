# Nonparticipant review: the original Gaussian source and weak observation

Unit: Ising 3.3.6. Review date: 2026-10-09, Asia/Shanghai.

## Decision and reviewed object

**PASS.** The complete spatial argument (WS1)–(WS13) in [weak-observation-gaussian-source.md](../../../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/weak-observation-gaussian-source.md) was independently reconstructed. No mathematical correction is required.

The reviewed mathematical freeze is SHA256

`8735f08d0ca3db1a63c42fd83cdddb63c62efa6584f5a512af8aef0912fdeb90`.

The research coordinator developed this manuscript. The query-bridge contributor performed this review and received no proof seed for its Gaussian convolution or spatial argument before the complete freeze. The reviewer jointly developed the preceding weak binary observation interface, including some of the abstract coefficient identities reused here. Those inherited identities are not being counted as a new independent review or as new spatial results. The present review concerns the Gaussian profile, the actual critical covariance, all spatial normalizations, the coefficient ceiling, and the conditional exponent diagnostic. No numerical experiment or enumeration was needed.

## 1. Original state, source, and order of operations

The covariance is that of the prescribed translation-invariant free critical state on the whole cubic lattice. Its nonnegativity, evenness, positive definiteness, and value one at the origin are sufficient for Sections 1–3. No infrared power law, radial monotonicity, finite susceptibility, or finite whole-lattice bubble is needed.

For each fixed real \(R\ge1\), the full source \(w_R(x)=\exp(-|x|^2/(2R^2))\) is nonnegative and summable. Consequently \(X_R\) converges absolutely and uniformly as a spin function, and every covariance and source sum in (WS1) is well defined. This is the lattice evaluation of the permitted Schwartz profile \(f(x)=e^{-|x|^2/2}\) at mesh \(a=R^{-1}\). Multiplication by the field-normalization amplitude cancels from \(s_i\), the source deficit, and the coefficient \(A\). The manuscript does not truncate the source to the observation ball.

The observation set \(I_R\) is finite at each fixed \(R\). Its covariance matrix \(c_{ij}=G(i-j)^2\) is the covariance of \(q_i=\sigma_i\tau_i\) under independent original replicas; in particular it is positive semidefinite and has diagonal one. The maximum finite-window row sum \(B_I\), the truncated spatial bubble \(\mathcal B(2R)\), and a potentially infinite full bubble are correctly distinguished.

## 2. Independent verification of the convolution comparison

Writing \(F_R(i)=\sum_yG(y)w_R(i-y)\), direct completion of the square gives

\[
F_R(i)=w_R(i)\sum_yG(y)w_R(y)e^{i\cdot y/R^2}.
\]

The summand is absolutely summable for fixed \(i,R\), since \(G\le1\). Pairing \(y\) with \(-y\) replaces the exponential by a hyperbolic cosine. Since the paired weights are nonnegative, the lower bound in (WS4) follows with exactly the factor \(w_R(i)\), not its square.

For the upper bound, \(w_R(n)\) is the characteristic function at \(n\in\mathbb Z^3\) of a centered Gaussian vector with covariance \(R^{-2}I\). Thus it is positive definite. Its summability makes its torus Fourier transform a continuous nonnegative function. If \(\gamma\) is the positive spectral measure of \(G\), then absolute summability of \(w_R\) permits interchanging its sum and the spectral integral. One obtains

\[
F_R(i)=\int e^{ik\cdot i}\widehat w_R(k)\,\gamma(dk),
\qquad
F_R(0)=\int\widehat w_R(k)\,\gamma(dk)=\lambda_R.
\]

The triangle inequality against the positive measure \(\widehat w_R\gamma\) proves \(|F_R(i)|\le\lambda_R\). Nonnegativity gives the stated upper comparison. The Gaussian parameter in this Fourier argument has the correct reciprocal covariance; no monotonicity of \(G\) away from the origin enters.

Multiplying both pointwise inequalities by \(w_R(i)\) and summing gives (WS5), since \(w_R^2=w_{R/\sqrt2}\). In particular the lower variance bound uses \(W_{R/\sqrt2}\), not \(W_R/\sqrt2\). For \(R\ge1\), both relevant Gaussian sums are comparable to \(R^3\), including the bounded range \(R/\sqrt2<1\). On the ball \(I_R\), \(w_R(i)^2\ge e^{-1}\), so dividing the squared pointwise bounds by the appropriate opposite variance bounds gives precisely (WS6).

## 3. The information coefficient, adapted normalization, and ceiling

For the uniform choice \(u_i^2=B_I^{-1}\), the matrix \(D_ucD_u=c/B_I\) has operator norm at most one by its maximum absolute row sum; \(B_I\ge1\) also ensures \(u_i\le1\). Differences of two sites in \(I_R\) have norm at most \(2R\), proving \(B_I\le\mathcal B(2R)\). Squaring the lower bound in (WS6), summing all \(N_R\) sites, and using \(N_R\asymp R^3\), \(W_R\asymp R^3\), proves every inequality and scale in (WS7).

All source coefficients are strictly positive here: the \(x=i\) term of \(F_R(i)\) is \(w_R(i)G(0)>0\). Thus (WS8) needs no zero-denominator convention in this particular source. For \(z_i=\sqrt{s_i(cs)_i}\), the adapted choice satisfies \(u_iz_i=s_i\) and hence

\[
(D_ucD_uz)_i=u_i(cs)_i=z_i.
\]

The conjugate by the positive diagonal matrix with entries \(z_i\) is a nonnegative matrix with every row sum one. Similarity therefore gives spectral radius one, and the symmetric positive semidefinite matrix \(D_ucD_u\) has operator norm one. The diagonal term in \(cs\) gives \(u_i\le1\). The stated Cauchy–Schwarz proof of (WS9) uses exactly the weights \(s_i^{3/2}/\sqrt{(cs)_i}\); its second inequality is the row bound \(s^Tcs\le B_I\sum_i s_i^2\). This establishes feasibility and comparison with the uniform choice, with no optimality conclusion.

For (WS10), the physical odd variable is indeed

\[
d=E(X_RX_R'/C_R\mid q).
\]

The original replicas are independent before conditioning, so the squared latent variable has mean one. Conditional expectation is an \(L^2\) contraction, giving \(Ed^2\le1\), and \(E(dq_i)=s_i\). Set \(v_i=u_is_i\). Then

\[
A^2=\left[E\left(d\sum_i u_iv_iq_i\right)\right]^2
\le Ed^2\,v^TD_ucD_uv\le A.
\]

For \(A=0\) the conclusion is immediate, and otherwise division by \(A\) proves \(A\le1\). This argument correctly uses the independent-replica second moment; it does not require a Gaussian law for \(X_R\), independence after conditioning, or any new bound for an even source density.

The conditional implication (WS11) has the correct direction. Combining the inherited odd-projection lower bound with \(V_m(t)\le K_{\rm ev}t^2A\) would give a positive fixed multiple of \(A\) by choosing a fixed sufficiently small \(t\) within the claimed uniform interval. Equation (WS7) then supplies the displayed spatial ratio. Neither the uniform even estimate nor a nonvanishing lower bound on that ratio is proved in this manuscript. Their explicit separation is essential and is correctly retained.

## 4. Conditional power calculation and the boundary of the observation ball

Under the expressly hypothetical two-sided envelope (WS12), a lower shell sum up to \(R\), with \(w_R\ge e^{-1/2}\), and an upper Gaussian-weighted shell sum give \(\lambda_R\asymp R^{3-\alpha}\) for \(0<\alpha<3\). The bubble orders follow from summing shells of \(r^{2-2\alpha}\); the logarithmic case is exactly \(\alpha=3/2\).

The uniform row comparison also holds for sites near the boundary. If \(|i|\le R/2\), displacements of norm at most \(R/2\) stay inside the observation ball. Otherwise, with \(e=-i/|i|\), the cone condition \(z\cdot e\ge|z|/2\) gives

\[
|i+z|^2\le |i|^2-|i||z|+|z|^2\le |i|^2
\]

when \(|z|\le R/2<|i|\). In each sufficiently large dyadic annulus below that radius, an interior Euclidean ball with radius a fixed fraction of the annulus radius fits inside the cone. Its lattice-point lower bound is uniform in the orientation and center once the radius exceeds a numerical constant. For \(\alpha<3/2\), the large-radius shells supply the power lower bound; at equality each annulus supplies a constant and their number supplies the logarithm; for \(\alpha>3/2\), the diagonal supplies the required constant lower bound. Bounded \(R\) and the finitely many small shells are absorbed by fixed constants. The upper row bound follows from the enclosing \(2R\) ball.

Combining these rows with (WS6) gives \(s_i\asymp R^{-\alpha}\) uniformly on \(I_R\) and

\[
(cs)_i\asymp R^{-\alpha}\mathcal B(2R).
\]

Thus both the uniform and adapted coefficients are comparable to \(R^{3-2\alpha}/\mathcal B(2R)\), yielding every case of (WS13), in both directions. The threshold conversion \(\alpha=2\Delta_\sigma\) gives \(\Delta_\sigma=3/4\) as stated. The diagnostic does not assert that the actual critical model obeys (WS12), even with an unspecified exponent, and it does not establish a full-mesh limit or conformal covariance.

## 5. Scope of the accepted result

The accepted unconditional spatial result is (WS4)–(WS10) for the actual fixed summable Gaussian source and its finite observation ball, at each real \(R\ge1\). The elementary constants in the spatial bounds are uniform in \(R\); the field is still the actual original critical free field. The outer-volume/fixed-summable-source construction is an inherited reviewed input, and no uncontrolled simultaneous source-truncation or growing-window limit is introduced by the spatial sums.

Equation (WS11) remains conditional on a uniform quantitative even-mode estimate. Section 4 remains conditional on a two-sided power envelope. The passage from nonvanishing normalized fourth deficit to the full original scaling-limit claim would still require the separate convergence and regularity conclusions in the problem. No result in this review fills those missing steps, and no such claim is made by the manuscript.

After this review, the author updated only the header and final review-status metadata. The final canonical manuscript SHA256 is

`0fbd8b4b89148c296f70a4780185a1bfe14edff27be1926a6e76e501030b7939`.

The mathematical review object remains the freeze recorded above.
