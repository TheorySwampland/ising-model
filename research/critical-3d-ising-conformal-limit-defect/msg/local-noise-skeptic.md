# Adversarial review of the local-noise obstruction

Review date: 2026-10-08. This review checks [local-noise-obstruction.md](../work/local-noise-obstruction.md) as a self-contained argument from the finite-set Gibbs specification. It focuses on local dependence, the conditional probability space, interval concentration, and the boundary with the original bulk target. It does not repeat the scalar CLT or covariance audits.

**Verdict: the stated theorem passes.** No material gap was found. Its restriction to a fixed nonconstant function of finitely many spins in one longitudinal slice is essential and is retained throughout the note. The concentration estimate is uniform in the Gibbs state and deterministic centering; the argument does not use a Markov property of the infinite slice process.

## Conditional independence

For each fixed mesh, the selected union \(U_a\) is finite. Distinct components \(A\times\{k\}\), with \(k\in J_a\subset2\mathbb Z\), have no nearest-neighbor interaction edges between them. After conditioning on \(\sigma_{U_a^c}\), the conditional Hamiltonian is a sum of terms, each involving spins in exactly one component and fixed exterior spins. Its partition function factors, and its conditional law is therefore a product.

This conclusion remains true with arbitrary deterministic coupling signs and without translation invariance. Interactions mediated through unselected spins cause no remaining dependence because those spins have been conditioned on. No claim about conditioning on an infinite disconnected set or about the longitudinal Markov property is needed.

Every term \(F_k\) for \(k\notin J_a\) is exterior-measurable because the observable uses only slice \(k\). The infinite remainder of the Schwartz smear is exterior-measurable as well: the coefficients are absolutely summable at fixed \(a\) and the observable is bounded. Thus the remainder is genuinely a conditional additive shift, not an unaccounted random dependence on the selected blocks.

## Finite energy and coin extraction

The bound \(\varepsilon=2^{-|A|}e^{-2Kb_A}\) is valid. Every local assignment has exponent at least \(-Kb_A\), and the sum of all assignment weights is at most \(2^{|A|}e^{Kb_A}\). Distinct assignments with distinct \(F\)-values consequently supply at least \(\varepsilon\) mass at each of the two values, even if additional assignments have the same values.

The decomposition into mass \(2\varepsilon\) of a fair two-point law plus a residual law is exact. It can be performed independently at each selected component conditional on the exterior. The selectors have the same probability \(2\varepsilon\), independent of that exterior, so their number has the asserted binomial law. Residual laws may depend on the exterior; their values become part of the additive shift after the further conditioning. The case \(2\varepsilon=1\) causes no problem because the residual component is absent.

Choosing a fixed interval where \(h\) has one sign and \(|h|\ge h_0>0\) makes every retained coin increment have the same sign. A simultaneous exchange of the fair-coin labels makes all increments positive, with the lower bound \(d_a=d_Fh_0a^{1-\Delta}\). This removes any possible cancellation between selected coin increments. The number of selected slices is bounded above and below by constants times \(a^{-1}\), uniformly for all sufficiently small positive meshes.

## Concentration and exponent

The antichain argument is correct for arbitrary unequal positive increments. Two comparable index sets differ by at least one positive increment, so their sums cannot belong to an interval shorter than \(d_a\). The random-permutation proof gives the required Sperner bound directly. The draft covers a closed interval of length \(2M\) by intervals of length at most \(d_a/2\); this avoids an endpoint ambiguity when two sums differ by exactly \(d_a\). It also covers \(M=0\) and the event of zero active coins.

The binomial averaging estimate is sufficient as written. For \(n\sim\operatorname{Bin}(N,2\varepsilon)\), Chebyshev gives

\[
\mathbb P(n<\varepsilon N)\le\frac{2}{\varepsilon N}.
\]

On its complement, \((n+1)^{-1/2}\le(\varepsilon N)^{-1/2}\); the exceptional probability is also bounded by a constant times \((N+1)^{-1/2}\), after handling bounded \(N\). The estimate remains uniform in all exterior and residual variables. Therefore

\[
\frac{1+M/d_a}{\sqrt{N_a+1}}
\le C\left(a^{1/2}+M a^{\Delta-1/2}\right).
\]

For \(\Delta>1/2\), both terms tend to zero for fixed finite \(M\). In particular, \(\Delta=2\) produces the stated \(a^{1/2}+Ma^{3/2}\) bound. Uniformity in the interval center permits every deterministic mesh-dependent centering. Failure of tightness follows from interval concentration, not merely from a diverging variance.

A separate narrow calculation independently checked this binomial/Sperner step. An optional shorter averaging argument is the exact identity

\[
\mathbb E\frac1{n+1}
=\frac{1-(1-2\varepsilon)^{N+1}}{2\varepsilon(N+1)},
\]

combined with Cauchy–Schwarz. The draft's Chebyshev argument already proves the needed estimate and does not require replacement.

## Essential scope

Continuity of evaluation at a nonzero compactly supported smooth test transfers the one-dimensional non-tightness to any proposed \(\mathcal D'\) or \(\mathcal S'\) limit, including deterministic distribution-valued centerings. A vector observable is covered whenever one scalar projection is nonconstant. No symmetry or covariance hypothesis is needed.

The single-slice restriction cannot be silently removed. For independent spins, the fixed nonconstant two-slice observable \(F_k=\sigma_{k+1}-\sigma_k\) satisfies

\[
\sum_k h(ak)F_k
=\sum_k\bigl[h(a(k-1))-h(ak)\bigr]\sigma_k.
\]

At \(\Delta=1\), its variance is at most \(a\|h'\|_2^2\), so it converges to zero in \(L^2\), despite \(\Delta>1/2\). This is a finite-energy counterexample to a broader multiple-slice formulation, not to the theorem being reviewed. The draft expressly excludes that formulation and treats native-vector longitudinal linear filters through a separate theorem.

Fixed transverse mixing and nonlinear functions on a fixed transverse support remain within the proved obstruction. Mesh-dependent support, mesh-dependent coefficients, general multiple-slice functions, and contact-renormalized Schwinger functionals remain outside it. Deterministic centering alone is covered; subtracting a covariance contact term is a different operation.

Finally, the original bulk field sums over three spatial dimensions. Its independent microscopic-noise fluctuation scale is \(a^{3/2-\Delta_\sigma}\), which tends to zero for the requested \(\Delta_\sigma\in(1/2,1)\). The line theorem therefore provides a local operator-matching obstruction, not a contradiction of or a solution to the original bulk limit. The draft preserves that distinction.
