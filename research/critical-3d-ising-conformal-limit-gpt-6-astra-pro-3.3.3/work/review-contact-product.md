# Independent review of the contact-product check

Reviewed 2026-10-06. The inspected file is [contact-product-check.md](contact-product-check.md), including its equation (9) and the paragraph on the translation-difference quotient. Its SHA-256 at review was `1f947596b7c36ac1f7efff16c3f08f3e89eaedc53dba13535b9e558aed36907e`. The review checks the actual hard-spin observable and states all continuum assumptions separately.

**Verdict.** Equations (4), (6), (7), (8), and (9) are correct with their stated qualifications. No correction of the proof is required. The note supplies an exact limitation of an inference from an integrated-vector estimate to coincident products. It neither constructs a virial current nor obstructs conformal covariance.

## 1. Identity, normalization, and sign

At every mesh and for every spin configuration,

\[
\sigma_x b_i(x)=\sigma_{x+e_i}-\sigma_{x-e_i}.
\]

Changing variables in the two absolutely convergent Schwartz sums gives the bracket \(f(a(x-e_i))-f(a(x+e_i))\). Consequently the right side of (4) has prefactor

\[
2c a^{3-\Delta}\frac1{2a}=c a^{2-\Delta},
\]

exactly the prefactor in (3). The finite difference tends to \(-\partial_i f\). Thus the limit is \(-2\Phi(\partial_i f)=2(\partial_i\Phi)(f)\), with the conventional distributional-derivative sign. There is no missing factor of lattice volume or boundary remainder.

Equation (2) is conditional, as the note correctly says. The exact identity (4), by contrast, needs neither \(B_N=o(N)\) nor a scaling limit. In particular the note does not claim that the integrated bilinear has already been proved to vanish in the actual critical state.

## 2. Continuity and the meaning of the error bound

Let

\[
p_{N,m}(g)=\max_{|\alpha|\le m}\sup_z(1+|z|_\infty)^N|\partial^\alpha g(z)|.
\]

Taylor's formula and cancellation of the term odd in the integration variable give, for \(0<a\le1\),

\[
p_{N,m}(D^-_{a,i}f+\partial_i f)
\le \frac{2^N}{6}a^2p_{N,m+3}(f).
\]

Every continuous Schwartz seminorm is bounded by a constant times a finite collection of these seminorms. Assumption (5) therefore proves (6), including its rate, for a fixed Schwartz test and jointly for any finite list of tests. Slutsky's lemma then proves (7) under the stated field-law convergence. The distinction between a same-mesh \(L^2\) estimate and convergence in law to a possibly uncoupled field is essential and is correctly retained.

The power-envelope alternative in section 2 must use the same exponent as the normalization: \(G(z)\le C(1+|z|)^{-2\Delta}\), with a constant independent of the mesh. For \(0<2\Delta<3\), it gives a uniform Schwartz bound. The exact diagonal contributes at most a Schwartz seminorm times \(a^{3-2\Delta}\). The off-diagonal sum at physical separation at most one is bounded by the integrable Riesz singularity; at larger separation a Schwartz \(L^1\) bound suffices. Thus the diagonal is included, not discarded.

The alternative using convergence of every fixed-test second moment is also valid. Each map \(T_a:g\mapsto\Phi_a(g)\) is continuous from the Fréchet space \(\mathcal S\) to the same space \(L^2(\mu_{\mathrm{crit}})\). For a fixed test, second-moment convergence controls all sufficiently small meshes. On any remaining interval \(\varepsilon\le a\le a_0\), the deterministic bound

\[
\|T_a g\|_2\le c a^{3-\Delta}\sum_x|g(ax)|
\]

is uniform by Schwartz decay. The family is therefore pointwise bounded on \(\mathcal S\). Uniform boundedness on this barrelled space yields the continuous seminorm in (5). Mere finite-test convergence in law would not justify this particular second-moment argument.

The derivative limit need not be nonzero for an arbitrary nonzero random distribution: a random constant field is an elementary exception. The note avoids that loophole by imposing nonzero Riesz covariance when asserting nonvanishing. In the target range, its Fourier covariance is positive away from the origin, and multiplication by \(k_i^2\) gives positive variance for a test with Fourier mass away from \(k_i=0\).

## 3. Product normalization and the quotient warning

With the densities defined in the note,

\[
a^3\sum_x f(ax)\phi_a(x)v_{a,i}(x)
=c a^{1-\Delta}\sum_xf(ax)\sigma_xb_i(x)
=a^{-1}\mathcal C_{a,i}(f).
\]

Thus (8) is correct. The finite derivative limit belongs to the product with its additional factor \(a\). The unrenormalized density product has a \(1/a\) derivative contribution. Nothing here says that multiplication of an \(L^2\)-vanishing random variable by a single bounded global random variable has a nonzero limit. The microscopic multiplier varies inside the sum; deterministic smooth-test estimates do not automatically extend to that random, rapidly varying test.

The nonideal example (9) is exact. In fact

\[
E_i b_i=1-\sigma_{e_i}\sigma_{-e_i}=\tfrac12 b_i^2.
\]

Its constant Walsh coefficient and its two-site coefficient occupy distinct translation orbits, so its translation-difference quotient is nonzero. There is also an independent argument in the actual state: every finite translation difference has mean zero, whereas

\[
\langle E_i b_i\rangle=1-G(2e_i)=2\mathbb P(\sigma_{e_i}\ne\sigma_{-e_i})>0.
\]

For the zero-field, unit-coupling nearest-neighbor model at finite \(\beta\), conditioning on all spins except \(\sigma_{e_i}\) even gives the explicit lower bound \(2/(1+e^{12\beta})\). Thus the nonideal claim does not depend on a continuum interpretation or on a formal Taylor expansion.

## 4. Precise implication for the conformal program

The exact quotient used for integrated observables is a vector-space quotient, not an algebra of local products. Likewise, ordinary \(L^2\) control of an integrated lattice field does not provide continuity of multiplication by a coincident, renormalized local insertion. Any lattice-to-continuum matching used inside a Ward derivation must separately identify these local fusion or contact terms and their normalizations. The present example computes one such derivative contribution exactly.

This does not contradict matching statements restricted to separated insertions, and it does not exclude the possibility that the derivative contact is precisely the required symmetry action. The note makes both restrictions explicit. No claim about exclusion of all Osterwalder–Schrader local operators follows from this raw random-field calculation.

The argument is an exact algebraic and functional-analytic check; no numerical experiment is required.
