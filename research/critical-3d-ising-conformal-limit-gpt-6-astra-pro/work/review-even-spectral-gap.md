# Self-review: the even spectral-gap window criterion

Research date: 2026-10-03. This is a self-review with exact regression checks. It does not certify a spectral gap for the critical model.

## Derivation audit

The Gaussian output variable is Y_s=sqrt(s)X+Z, with the Euclidean gradient in Y, not the rescaled filtering observation W_s. This accounts for the factor s in the exact identity E|grad f_s|^2=s I_H'(s). The input X is a finite sign vector and the conditional target is even. Replacing H by E[H|X] supplies bounded finite-mixture differentiation without assuming H itself has a finite range.

The even Poincare inequality gives a lower bound on the logarithmic derivative of I_H. Integration is backwards from the upper endpoint, so it provides an *upper* bound on the information at the smaller signal. The gap hypothesis is needed only on the stated window. The integrating-factor version handles a zero information value; no division by zero is used in the window theorem.

The finite-Ising application retains nonnegative source weights, matched independent replicas, zero magnetic field, and independent coordinate Gaussian observations. It uses the previously written finite posterior-FKG proof, not a covariance sign assertion for an arbitrary coarsening. The odd linear-projection estimate uses the full covariance I+sC. The source ratio r<=1 follows from the joint covariance matrix, and the variance of M^2 is 2V^2-D_4<=2V^2.

For gamma>1, alpha in equation (11) makes the negative term at most c alpha/2 while the positive term is at least c alpha. The restriction gamma>1 is essential to this choice. No hypothesis on the gap below alpha/B is needed.

In the converse, vanishing D_4 first gives a positive lower bound on I_e(alpha/B). Logarithmic integration then gives the Rayleigh witness at some point in the window. It is an actual posterior source function, not a claimed discrete eigenvector. The parameter alpha is chosen before N tends to infinity. The Gaussian benchmark uses an independent comparison distribution with *exactly* the same covariance; the actual output is never declared Gaussian from its covariance alone.

The old all-tilt covariance hypothesis implies the new gap hypothesis for a sufficiently small window through the earlier even Bochner argument. A converse or a strict separation within the critical model is not claimed. In particular, the deterministic large-covariance tilts in the new counterexample do not by themselves prove a failure of the output's averaged spectral gap.

## Executed checks

The checker passed 12 exact source-covariance certificates, 36 posterior parity/filtering algebra checks, 48 rational window-parameter certificates, 24 explicit fourth-defect constant checks, 27 Gaussian Hermite/response identities, and 27 Gaussian window checks. Rational powers in parameter conditions are checked by equivalent integer-power inequalities; no floating-point logarithm or approximate eigenvalue determines acceptance.

The checks verify finite identities and the displayed constants. They do not estimate an unknown critical spectral gap. The variational integration and finite filtering identities have complete written derivations; the missing critical lower bound is not included in any pass count. The report hashes all imported helpers.

## Status

A source-sensitive positive fourth defect now follows conditionally from an even gap strictly above one on one inverse-bubble window. A hypothetical Gaussian fourth-moment branch forces a low even Rayleigh witness on that scale. Whether the fixed critical cubic observation distribution excludes that witness remains unproved. Full scaling-limit existence, pure-power normalization, uniqueness, and conformal covariance are not established. No independent-agent review, proof-assistant certification, or literature-wide novelty is claimed.
