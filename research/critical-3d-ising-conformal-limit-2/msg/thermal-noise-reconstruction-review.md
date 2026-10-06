# Review of thermal reconstruction from an increasing noisy bulk record

Date: 2026-10-06. This is a fresh complete mathematical review of [thermal-noise-reconstruction.md](thermal-noise-reconstruction.md), equations (1)–(18). The full main note was read, and its imported exponential and tail bounds were checked against the relevant parts of [native-energy-independence.md](native-energy-independence.md), including (10)–(13) and (24)–(29). The finite posterior comparison and joint reconstruction identity also received an independent algebra audit.

**Verdict: pass.** The actual Gaussian record recovers the critically centered energy in mean square at strength \(\alpha_N/N^p\to\infty\), and one critical posterior kernel reconstructs the complete stated thermal family in total variation. Choosing \(\alpha_N=N^pL_N\), with \(L_N\to\infty\) and \(L_N=o(N^{3-2p})\), makes each individual observation precision tend to zero. This conclusion uses only the upper critical power envelope with \(1<p<3/2\), together with the stated profile bounds. It has no Gaussian-limit or lower-power premise.

## Posterior comparison

For a finite record, the conditional spin density at output \(y\) is proportional to

\[
\exp\!\left\{\sum_i\sqrt{s_i}y_i\sigma_i\right\}P(d\sigma).
\]

The omitted Gaussian quadratic term is constant because \(\sigma_i^2=1\). Thus conditioning adds site fields and leaves every pair coupling unchanged. Arbitrary signs of these fields preserve the ferromagnetic FKG lattice condition. Hidden spins remain part of the same Gibbs law; they need not be deleted or independently resampled.

For the general oscillation bound (1), flipping coordinate \(i\) from minus to plus changes \(A\pm F\) by \(2\ell_i\pm\Delta_iF\ge0\). Hence both observables are increasing on the full configuration space. Their posterior covariance is exactly

\[
\operatorname{Cov}(A+F,A-F\mid Y)
=\operatorname{Var}(A\mid Y)-\operatorname{Var}(F\mid Y).
\]

FKG proves the nonnegative sign. This is a comparison of the variances of these two specific observables; it does not assume any signed-field bond-covariance domination.

The predictor \(\widehat A=\sum_i\ell_iY_i/\sqrt{s_i}\) has error \(\widehat A-A=\sum_i\ell_i\xi_i/\sqrt{s_i}\). Independent unit-variance noises give its exact risk \(\sum_i\ell_i^2/s_i\), without an assumption on the spin covariance or external field. Optimality of conditional expectation proves (4). Every coordinate with \(\ell_i>0\) must be observed at strictly positive precision, as the main note explicitly requires. Zero coefficients may be omitted.

For the infinite free state, fix \(N\), the finite record, and \(y\) before taking the enclosing free volume to infinity. The local field density and the observables in this argument are bounded at that fixed \(y\). The normalized tilted expectations therefore converge, and finite-volume FKG passes to the posterior. The subsequent observation expectation is legitimate directly under the resulting joint law. No uniform bound on the local density as \(y\) varies is needed.

## Energy coefficient and strength

The energy flip difference is

\[
\Delta_iE_N(b)=\frac{2}{\chi_N}\sum_{j:\{i,j\}\text{ selected}}b_{N,\{i,j\}}\sigma_j.
\]

Its absolute value is bounded by \(2\ell_i\), with the stated incident absolute-coefficient sum. The bound remains valid for either sign of the profile and when many selected bonds meet at one vertex. Cubic degree six and double counting give

\[
\sum_i\ell_i^2
\le\frac6{\chi_N^2}\sum_i\sum_{e\ni i}b_{N,e}^2
=\frac{12}{\chi_N^2}\sum_e b_{N,e}^2.
\]

For \(s_i=\alpha/\chi_N\), this yields the first bound in (8) exactly. The common fixed-box profile class has \(\sum_e b_{N,e}^2\le CN^3\), giving \(CN^p/\alpha\). Constants depend on the common envelope and box, not the profile or its signs. The normalization is used algebraically here; the critical covariance estimate enters the later imported exponential bounds.

The proposed choice of strength gives residual variance \(O(L_N^{-1})\) and site precision \(N^{2p-3}L_N\to0\). The strict inequality \(p<3/2\) leaves room for the two conditions on \(L_N\), including its logarithmic example. The theorem does not assert this simultaneous regime at the endpoint.

## Fisher information

At fixed \(N\), a compact energy is bounded. The tilted spin likelihood and its output marginal can therefore be differentiated under the integral on every bounded parameter interval. Their scores are, respectively,

\[
E_N-E_tE_N,
\qquad
E_t[E_N\mid Y]-E_tE_N.
\]

The law of total variance gives the exact difference of Fisher informations in (11). Each actual tilted prior remains a pair ferromagnet on the stated parameter interval. Applying the posterior lemma separately to that prior gives the same coefficient bound, independent of the fields and parameter. Centering at the original critical mean affects neither the score variance nor the flip differences. This part requires no scaling-limit or exponential-moment input.

## Reconstruction on the joint space

Let \(D=e^{\lambda E}/Z\), where \(Z=E_0e^{\lambda E}\). The perturbed joint law has density \(D(\sigma)\) relative to the critical spin-and-record law. Its output marginal has density \(E_0[D\mid Y]\) relative to the critical output marginal. Applying the critical posterior kernel to that output makes the reconstructed joint density exactly \(E_0[D\mid Y]\). This proves the equality in (14) on the joint space. Projecting to the full spin configuration can only decrease total variation; it does not require interpreting a record-measurable function as a spin density.

The exponential estimate in (14) has a valid constant. Set \(m=E_0[E\mid Y]\), \(r=\|E-m\|_2\), and \(M_2=E_0e^{2\lambda E}\). Conditional contraction gives

\[
E_0|e^{\lambda E}-E_0[e^{\lambda E}\mid Y]|
\le2E_0|e^{\lambda E}-e^{\lambda m}|.
\]

The elementary inequality \(|e^u-e^v|\le|u-v|(e^u+e^v)\), followed by Cauchy–Schwarz and conditional Jensen, yields

\[
E_0|e^{\lambda E}-e^{\lambda m}|
\le |\lambda|r\left[\sqrt{M_2}+\sqrt{E_0e^{2\lambda m}}\right]
\le2|\lambda|r\sqrt{M_2}.
\]

After division by \(2Z\), this is the stated upper bound. Critical centering ensures \(Z\ge1\). The native energy theorem supplies a uniform \(M_2\) after choosing a sufficiently small common signed radius, and supplies it on every fixed weakening interval for nonnegative profiles. Its compact and weighted exponential arguments use the upper critical envelope, independently of the Gaussian hypothesis used elsewhere in that theorem.

Thus the residual estimate gives (15), uniformly over the declared profile and parameter classes. The critical posterior depends only on the observation channel and critical state. It is the same kernel for every profile and parameter in such a class, and it is driven by the actual perturbed output law. This verifies the claimed reconstruction of the full thermal experiment rather than just its energy marginal.

## Decaying profile

For the class (16), the coefficient estimate

\[
\sum_e(b_{N,e}^{(R)})^2\le CN^3
\]

is independent of \(R\), since the squared envelope is summable. Using the coefficient form of (8) therefore avoids an expanding-box volume factor. The selected finite record includes both endpoints of every retained bond.

For \(3<m_0<m\), the discarded coefficients are bounded by a constant times \((1+R)^{-(m-m_0)}(1+|x|/N)^{-m_0}\). Equation (28) of the native energy theorem supplies precisely the asserted uniform \(L^2\) tail. If \(\Pi\) denotes conditional expectation on this finite noisy record, \(I-\Pi\) is an orthogonal projection, so

\[
\|(I-\Pi)E_N(b)\|_2
\le\|(I-\Pi)E_N(b^{(R)})\|_2
+\|E_N(b)-E_N(b^{(R)})\|_2.
\]

This proves (17). Applying the reconstruction estimate to the original full energy and its weighted exponential moment proves (18). The output law belongs to the full decaying perturbation; truncation is used only to estimate the energy residual. At each fixed \(N\), absolute summability identifies that full Gibbs density by free exhaustion. Uniformity in the scaling limit comes from the stochastic tail, not from a deterministic microscopic bound. Any finite \(R_N\to\infty\) is consequently allowed, with a finite record at each \(N\).

## Verification boundary

The theorem establishes sufficient increasing observation strengths and their reconstruction error. It does not establish a necessary threshold. It proves neither energy-variance vanishing nor a positive macroscopic thermal response. Under a hypothetical Gaussian spin limit, the earlier fixed-strength blindness theorem has no uniformity in the increasing-strength regime used here, so the two conclusions are consistent. No Gaussian exclusion follows.

No correction to the main proof was needed. This review changed only its own file; no unrelated historical checker or external theorem search was used.
