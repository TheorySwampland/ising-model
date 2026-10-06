# Self-review: common-source forest contact

Ising 3.3.1. Research date: 2026-10-07. Baseline `963ae7ef54f2d3bf9b47753747e2bd0b19d5be41`. This is self-review of [the complete derivation](common-source-forest-comparison.md), with independent finite spin and current calculations. It is not independent-agent, external-referee or proof-assistant certification.

## Source and graph boundary

The same nonnegative source occurs in both ordered pair laws. Endpoint masses are w_aw_b G(a,b)/V; diagonal occurrences are retained. The physical experiment uses two sourced currents, while independent augmentation uses two additional independently sampled sourceless currents. Source-scale multiplication cancels from both experiments. No source-fan, changed temperature or conditioned rare endpoint event enters the comparison.

Deleting zero couplings first leaves a forest. For a remaining edge, the two sides refer to its own tree, not all disconnected components together. Their zero-field free correlations agree with the corresponding full-tree entries, by branch summation. Cut potentials are nonnegative and may be zero. Both the positive cumulant formula and the exact relay sum include isolated vertices and sources on internal or hidden vertices.

## Cumulant derivation

At finite magnetic tilt, integrate branches to obtain a binary Markov chain on a path. Affinity of a binary conditional mean proves the covariance product, with internal variances in the denominator. All these variances are positive. Writing it in normalized-edge form exposes both endpoint variance derivatives; omitting these would lose the positive vertex term in (6).

The exact two-spin marginal has normalized correlation t sqrt((1-x^2)(1-y^2)/((1-t^2x^2)(1-t^2y^2))). The derivatives x'(0),y'(0) are the original cut potentials, not full potentials. Its second derivative uses only these first responses; cubic cavity coefficients cannot enter a function whose first derivative in x,y vanishes at zero. The source contraction across an edge is ordered and equals 2t a b. The factors of two in delta V^2=(3V^2-E M^4)/2 are retained.

No field inequality is assumed. The formula is obtained by direct finite differentiation, so it does not rely on the disputed CJN monotonicity, GHS, a normalized-correlation monotonicity theorem on cyclic graphs, or a critical exponent.

## Contact contraction and remainder

The first-failed-corridor decomposition is the old forest calculation, reconstructed with its actual even-current parameter t_e^2. An edge belongs to the corridor precisely when both marks of one pair lie on one side and both marks of the other pair on the opposite side. The product of both original G factors and the physical corridor probability contracts to t_e^2 a_e^2 b_e^2 for each orientation. Thus the relay sum has a factor two and the common V^2 denominator.

The positive remainder in (16) is verified algebraically before estimating it. The maximum edge tangent tau bounds each t_e, and all source potentials are nonnegative. No claim of sharpness is made for 1+tau or two. The proof does not imply a constant at each fixed endpoint channel, nor for sources with unrelated supports.

The comparable-profile corollary is a separate positive-kernel argument. After pair symmetrization, the weight ratio is a hyperbolic cosine bounded between one and (R+R^-1)/2. The unnormalized augmented mass uses the upper bound and the unnormalized physical mass uses the lower bound. Both are finally divided by the same V_w V_v, so no source-variance ratio has disappeared without cancellation.

## Check and limiting example

The immutable source-fan oracle has its original SHA-256 checked before import. Its computations of spin moments and grouped integer-current laws are unchanged; the subclass only memoizes results and counts visited fixed channels. The final script was run twice with identical bytes. Seven finite forests check 508 distinct physical endpoint channels, 153 pair-cumulant curvature identities, 153 finite-field covariance products, 21 genuine cut-side comparisons and 949 nonzero current count-class states. These are finite regressions, not evidence about the full cubic lattice.

The negative fixed-channel example has ratio 57/25>2 on a five-vertex path with four distinct marks. A uniform square has true G(0,2)=225/353, whereas the proposed tree-path product is 65025/124609. The latter rejects the cyclic factorization only; it is not a counterexample to a possible common-source cyclic contact bound. The code does not count unproved cyclic nonviolations as a result.

The n=3,8,32,64 path cumulants are checked by an independent two-state moment transfer, not by the claimed cavity expression. The contact value for those larger instances is explicitly labeled as evaluation of the proved formula, not direct enumeration. The limiting coefficients 47/8 and 7 at t=3/5 follow from summable geometric boundary corrections at fixed t. The subsequent t-to-one limit is separate; no uniform double limit or optimal constant is asserted.

## Research decision and maintenance

This batch changes the source-averaging diagnosis: a fixed-channel logarithmic loss is not an obstruction to a common-source linear theorem. The active missing comparison should retain common-source symmetry and handle genuine cycle interactions, rather than seek a false linear bound at every fixed endpoint. The finite forest result itself does not supply a positive critical defect or a forest approximation to the critical cubic law. All original O1--O5 remain open.

Only new Ising 3.3.1 files belong to this batch. Other units are read-only and equal-status. Ordinary Git transport was attempted and failed DNS. A full checkout, the full repository consistency checker and central view regeneration were not obtained. No checker rule was weakened or replaced with a partial inventory. Actual commit and byte read-back are recorded after publication.
