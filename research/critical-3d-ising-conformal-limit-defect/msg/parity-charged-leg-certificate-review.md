# Independent review of the charged-leg certificate

Review date: 2026-10-08. The research lead read the complete saved [charged-leg source](parity-charged-leg-certificate.md), equations (1)–(21) and (18a), after its mathematical freeze. The reviewer had requested the original normalization, path, zero-case, and notation qualifications but did not develop the mixed-charge identity, trial cancellation, norm estimate, or integrated bound. This is a nonparticipating actual-file proof review.

**Verdict: PASS.** The three full Gram trials give the stated nonisolated response certificate, including a polynomial integrated amount and fraction on the unchanged staircase. The proof does not establish a polynomial critical-endpoint floor. The checked source SHA-256 is `f4b4b23dfd5049fe09f3f03f3dbce56a87e431236c519eafdd3d67cf44fd2c9c`.

## Complete Gram form

The form (2) keeps the full positive kernel, its exact normalizer at each parity, and the actual vacuum parity average. The positive Gram expansion makes it symmetric and positive semidefinite. Pointwise positivity of the kernel and normalization give \(\Gamma(U,U)\le\|U\|_\infty^2\), even though \(U\) may have either sign. No incident-edge restriction enters this form.

The accepted doubled-clock covariance identity has factor \(1/2\). Differentiating the physical coupling has factor two because the clock interaction is \(2J_eg_e\). Thus \(\Gamma(S_{r,e},S_{r,e})=\tfrac14\partial_{J_e}c_r\), exactly as in (3). It applies to arbitrary integer charges here, including a vanishing character mean or norm. The same positivity supplies the derivative signs used later.

## Mixed charge and cancellation

When \(q,r\) have the same sitewise parity, the product of the two trial functions is invariant under the local covering ambiguity \((a_v,b_v)\mapsto(a_v+4,b_v+4)\). Its sign multiplier is \((-1)^{q_v+r_v+2d_{e,v}}=1\). Hence the normalized doubled-clock calculation is legitimate.

The first sine product equals half the difference of the two characters with charges \((\zeta,\alpha)\) and \((\alpha,\zeta)\) on the independent clock copies. The edge sine product equals \((g_e(\Phi)-g_e(\Theta))/2\). Global angle reflection eliminates each sine mean, also after multiplication by the cosine edge character. The resulting expectation is

\[
\frac12\left[c_\zeta\langle\cos(\alpha\cdot\theta)g_e\rangle
-c_\alpha\langle\cos(\zeta\cdot\theta)g_e\rangle\right].
\]

Replacing each mixed moment by half its coupling derivative plus its normalization term cancels those normalization terms and gives (4) with coefficient \(1/4\).

For the chosen shifts, \(\alpha_j=2\delta_{x_1}+\delta_{x_k}+\delta_{x_l}\) and \(\zeta_j=-\delta_{x_1}+\delta_{x_j}\). The displayed two-Ising clock representation has \(e^{2i\theta_x}=\sigma_x\tau_x\) and the positive mixed-spin formula for \(\cos(\theta_y+\theta_z)\). It therefore gives exactly \(c_{\alpha_j}=G_{1k}G_{1l}\), without an extra factor, and \(c_{\zeta_j}=G_{1j}\).

In the sum over three shifts, each derivative of a leg propagator occurs twice positively and once negatively. The full overlap is therefore \(\partial_{J_e}p_q/4\). This cancellation takes place before any absolute-value estimate or lower bound, and its final sign is ordinary GKS. The auxiliary shifts change only the trial vectors, not the target source or its independent endpoint weights.

## Trial norm and original mixture

The pointwise bound \(|\Psi|\le3\) gives \(N_{q,e}\le9\). The squared-norm inequality for a sum of three vectors gives \(N_{q,e}\le3\sum_j\Gamma(S_{r_j,e},S_{r_j,e})=3\partial_{J_e}a_q/4\). Thus (8) and both forms of (9) have the stated constants. A zero norm forces the overlap, and hence \(\partial_{J_e}p_q\), to vanish by Cauchy–Schwarz; the specified zero convention is valid.

The direct sum over edges and all four independently sampled marks uses the nonnegative weights \(b_e\omega_R\). Its target norm, overlap, and trial-norm allowance are respectively \(\mathcal D_b\bar c_R/4\), \(\mathcal D_b\mathfrak s_R/4\), and \(3\mathcal D_b\mathfrak a_R/4\). Cauchy–Schwarz gives exactly the factor three in (11). The normalization \(\bar c_R=D_R/(2A_R)\) remains the original one; \(A_R\) and the endpoint weights are fixed along the thermal path.

Every entry needed in these finite Gram matrices is expressed by bounded local clock or spin moments and their finite-edge derivatives. Free exhaustion therefore passes the undivided identities and positive semidefinite matrices at fixed source scale and parameter. Positivity of the actual limiting \(\bar c_R\) is used only afterward for division. This is not an assertion of an infinite conditional Gram-label measure or pointwise convergence of parity conditionals.

## Critical spatial allowance

Reducing the shifted charges modulo four gives two negative and two positive unit charges. The two-Ising expansion produces \(c_{r_j}=(H_q-A_j+\sum_{h\ne j}A_h)/2\), and summation produces \(a_q=(3H_q+\sum_jA_j)/2\). The four-spin pairing inequality gives both stated upper bounds in (12). Separated supports and critical domination make every pairing product \(O(R^{-2})\), uniformly along the original cooled path.

The local derivative estimate retains the deleted-edge normalization \((1+\gamma t)^2\). Its nonnegative quadratic numerator obeys \(tN'(t)\le2N(t)\); converting \(t\) to \(J\) gives precisely \(2(\coth J_e-G_e)c_r\). The positive physical coupling floor makes its constant uniform. Therefore the full trial norm satisfies (13), without deleting any feature from the trial.

At criticality, the original inverse-square lower propagator estimate gives \(p_q\ge cR^{-6}\) for every positive-weight tuple. Apply Cauchy–Schwarz to the mixture before bounding its norm. The overlap is at least \(cR^{-6}\Lambda_{R,e}\), and the norm is at most \(CR^{-2}\), yielding \(\mathscr R_{R,e}\ge cR^{-10}\Lambda_{R,e}^2\). The exact response normalization contributes \(1/\bar c_R(0)\ge cR^2\), with the critical tangent coefficient bounded away from zero. This proves both inequalities in (14); the last uses only \(|W_R|\le CR^3\). The unknown lower size of \(\sum_e\Lambda_{R,e}\) is not hidden in this statement.

## Time integral and original staircase

The tangent coordinate in (15) satisfies \(du/ds=(1-t^2)/t\), so \(-\partial_uJ_e=a(s)\mathbf1_{W_R}(e)\), with the stated \(a(s)=\sinh(2J)/2\). Thus (11) along the path gives exactly \(z_R\le-\dot{\bar c}_R/\bar c_R\). The derivatives of all three masses have the required signs. Where \(-\dot{\mathfrak a}_R=0\), the undivided inequality forces \(\dot{\mathfrak s}_R=0\), so defining the certificate to be zero loses no time overlap.

For the time Cauchy–Schwarz inequality, use factors \(\sqrt{z_R}\) and \(\sqrt{3\bar c_R(-\dot{\mathfrak a}_R)}\). Their product is \(-\dot{\mathfrak s}_R\), including the zero set. This proves the first line of (17). Monotonicity of \(\bar c_R\) then proves its second line with the correct denominator direction. A positive star-mass drop forces a positive denominator. No volume factor or path-length factor is introduced.

The critical envelopes in (18) follow from the same fixed separated supports. The improvement (18a) is valid tuple by tuple: \(A_j/p_q=G_{kl}/(G_{1k}G_{1l})\le CR^3\). Multiplying by the original positive tuple weights and summing bounds both denominator masses by \(CR^3\mathfrak s_R(0)\). The proof does not replace separately averaged factors by a product of averages.

The accepted original staircase barrier has prefactor \(CR^4\) and exponent at least \(12\log R\), hence its source-1/source-2 correlation is at most \(CR^{-8}\). The other two separated legs remain at most \(CR^{-1}\) by critical domination. Thus the same original path has \(\mathfrak s_R(\tau_R)\le CR^{-10}\), while \(\mathfrak s_R(0)\ge cR^{-6}\). The relative drop in (19) follows. No cooled lower propagator bound is used.

In (17), bound the shifted-clock drop above by \(\mathfrak a_R(0)\) and then use both inequalities in (18a). The factor \(\mathfrak s_R(0)^2\) cancels against the squared relative drop, giving exactly \(\int z_R\ge cR^{-6}\). The existing fan bound gives the actual total logarithmic loss at most \(CR\); dividing proves the fraction \(cR^{-7}\) in (21). The upper fraction one follows pointwise from (16).

## Scope

The new conclusion is polynomial capture by this explicit full-kernel certificate over the prescribed cooling path. The actual response itself already has a stronger integrated lower bound, which the source acknowledges. Nothing transfers the new capture to the critical endpoint or makes it a pointwise fraction along the path.

The exact isolated-tree ensemble has an exponential relative cap, whereas these trials retain all incident features; their different conclusions are consistent. The original smooth profiles, independent source sums, actual normalizer, physical collar, and staircase are preserved. No continuum fourth amplitude or complete bulk scaling theorem is inferred. Only this new review was written; no source, canonical file, navigation file, old verifier, numerical scan, or commit was changed.
