# Self-review: fourth-cumulant cycle control

Date: 2026-10-03. The claim is the finite-graph tensor theorem and the conditional lattice convolution estimate, not a critical continuum construction.

* The pure overlap cumulant uses T^2-a^2-b^2-c^2. Its negative part must be bounded too. GKS supplies T>=max(a,b,c), while the upper Wick inequality controls the positive part. No sign of the fourth overlap cumulant is assumed.
* Every squared four-edge diagram sums to tr(C^4), including repeated indices. The factor 36 is 4 from squaring the coefficient in (2), times 3 from Cauchy-Schwarz, times 3 identical cycle sums.
* The matricized cumulant is not assumed PSD. Signed operator tests use both signs of the matrix. The weighted Schur bounds used from the previous batch were inspected rather than inferred from scalar correlation bounds.
* Gaussian convolution gives s^2 at the tensor level and s^4 for the squared tensor norm. Whitening is applied on all four legs and has norm at most one. No posterior or information bound is inferred from this low-order tensor estimate.
* The spatial convolution extends a nonnegative finite sum to Z^3. Its tail is summable although w itself is not summable. The near and far regions, the radius-zero case and all diagonal contributions are included.
* The pointwise bound G<=K/(1+r) and, when used, B>=bL are explicit extra hypotheses in the scaling corollary. This batch does not derive them from field convergence, nor does it certify them for the exact critical lattice.
* The mixed source tensor Gamma_4 has five cumulant slots and is not the four-slot tensor bounded here. Conflating these tensors would incorrectly appear to close the source-prediction route.

The exact checker passed all nine models and three finite kernel boxes. The proofs do not depend on the test-set size. The checker and its helper hashes are in the report. No independent agent or proof assistant participated; no literature-wide novelty claim is made.
