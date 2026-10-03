# Self-review: full binary channel bracketing

Date: 2026-10-03. This is self-review plus separately implemented exact finite checks, not an independent-agent review or proof-assistant certification.

* The binary parameter is squared reliability, not crossover probability. The Gaussian calculation uses means +/-sqrt(s) and unit noise variance, giving exp(4s), not exp(2s), in the chi-squared endpoint.
* The prediction gain is c^2 E[A/(1-m^2 A)], with c=Cov(H,X|O). No uniform conditional prior is assumed. This matters when replacing coordinates of a dependent Ising input.
* The derivative of F/(1+uF) is a nonnegative variance, not merely an unproved convex-order claim. The lower endpoint is fixed by the uniform prior; the upper endpoint is fixed by priors tending to a point mass. A vanishing c at the endpoint does not remove violations at nearby nondegenerate priors.
* Tensorization keeps every output and conditions on the other outputs. It is not a claim that less-noisy replacements of hidden internal nodes preserve a general network's information.
* The Gaussian bracketing is exact at every dimension and every nonnegative strength. The s+O(s^2) statement is used only after that bracketing; no sum of unproved small coordinate errors is taken.
* The all-square-free projection equals the mean-reliability binary experiment, not the full symmetric-output experiment. A two-spin exact positive-gap example prevents confusing projection with conditioning on the sigma algebra of all local statistics.
* Empty/zero-reliability coordinates can be dropped. Degenerate feature spaces are interpreted modulo null vectors. Scalar endpoint tests include zero and perfect reliability. Gaussian strengths are finite when the upper binary coefficient is asserted less than one.
* The output ordering controls every target separately and vector-target prediction covariances by polarization. It does not order differences of information terms and is not presented as Blackwell degradation.
* The lower symmetric-channel extremum is already in the checked primary literature. The proof here is self-contained and adapted to the source-information problem; no literature-wide novelty is asserted.

The checker passed 36 scalar prior comparisons, 36 gain-monotonicity checks, four explicit witnesses against smaller universal upper coefficients, 23 correlated-vector comparisons and complete square-free projection identities (992 empirical Gram entries and 120 source entries), six checks of the algebra following the Gaussian integral, and the exact amplitude-information guard. All accepted comparisons are rational. The universal analytic claims rest on the proof, not this finite sample. The critical Ising information bound remains to be proved.
