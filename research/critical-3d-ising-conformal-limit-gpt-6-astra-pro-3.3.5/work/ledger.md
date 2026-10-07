# Research ledger

## Goal

The complete proposition in [input/problem.md](../input/problem.md) remains the target. No weakening to a subsequential, Gaussian, similarity-only, or already-assumed CFT limit is accepted as completion. Other units remain read only and equal in status.

## Initialization

- Date: 2026-10-07.
- Starting repository ref: `ba4389f4a6f4f85a30cb3032da7c597db3e0a01c`.
- Starting unit: placeholder only.
- Initialization commit: `02bee1e083a3ded4c5a9e1aa195ae92d8c30e9fe`, on top of concurrent main `456fdeb8c46f4855dfd3f326c3b2bed2526785f3`.
- The entry and authoritative problem snapshot were created independently. The original upstream problem Git blob is reproduced byte-for-byte; provenance is in `input/README.md`.
- Direct command-line clone had no GitHub credential. The existing authorized GitHub connection supplies read access and Git object/ref updates. Each publication uses the freshly read parent/tree and a non-forced expected-head update; concurrent units are retained.

## Batch 01

Published commit: `e9ade21f1e1f951b75a4b66dd5d2e4cd69608ccd`, based on concurrent main `4a73a5201f04651cf8bdc34794c6c2f369728dc8`. All twenty-four changed blobs were verified against local content; no file outside this unit changed in the commit.

Scope: finite anisotropic response, cubic tensor completeness, raw stress fluctuation, exact auxiliary-field equivalence, physical second-order response, and a legal auxiliary Ward identity.

Result: [output/batch-01.md](../output/batch-01.md). Proofs, failed shortcuts, source applicability, and independent reviews are indexed there. Four exact checks passed. Important refinements made during review were the distinction between auxiliary representative dependence and physical response independence, all higher contact terms for an auxiliary null score, the precise \(\mathcal S'\) law topology, and the moment/exponent condition for the geometric generator error.

This batch does not prove a stress insertion limit or a critical exponent. Its strongest positive step is an exact continuous-variable formulation whose magnetization full-law and full-moment target is equivalent to the original model in the required exponent range. Its strongest exclusion is non-tightness of raw local bond and specific auxiliary quadratic stress smears, rather than merely divergent variance.

## Batch 02

Published commit: `66048fce5e40b02eb7fc7667822444dd1790d708`, based on concurrent main `a25b1e3114364f5108e687f4b1ffdf67f267ae2b`. All thirteen changed blobs were checked against local content; no file outside this unit changed in the commit.

Result: [output/batch-02.md](../output/batch-02.md).

The finite-range pair obstruction is proved, including arbitrary-amplitude exterior additions and derivative improvements whose local radius shrinks in physical units. A nonzero constant source region preserves interior pair noise. The proof was independently reviewed and the fifth exact checker passed.

The conditional stress-to-non-Gaussian certificate is proved by a positive Hilbert norm, one uniformly bounded functional, and an explicit Wick kernel. The degree-two angular projection has Gaussian order `s^(4 Delta + 4)`, while a finite stress response of order `s^3` forces squared norm of order `s^6`. Their strict exponent gap for `Delta > 1/2` gives a positive connected projection and then one real Schwartz test with a nonzero fourth cumulant. Independent review improved the constant using Rodrigues' formula and removed the need for a full OPE or spectral classification. A radial stress state is a sufficient realization, not an established Ising input.

Failures retained: neither arbitrary tensor normalization nor singular infinite-norm stress provides the required bounded functional; arbitrary angular polarization can have zero stress overlap; the endpoint `Delta = 1/2` is not excluded. Ordinary Euclidean stress variance is distinct from a separated reflection Hilbert norm.

## Batch 03

Published commit: `9a6f54e80dde7256554c160575daefc5797b2065`. The complete forty-six-file unit inventory was verified after publication; only this unit's paths were changed by the batch.

Result: [output/batch-03.md](../output/batch-03.md). The proof files and all three independent reviews are indexed there.

The plane OS proof removes radial dilation and spectral assumptions. An exact two-spatial-direction pair difference then removes angular quadrature and directly accesses the cubic diagonal-traceless channel. Its Wick reference is an elementary positive second difference of the Riesz kernel, with order `s^(4 Delta + 4)` and an explicit coefficient.

The finite-lattice reflection Gram certificate is proved directly in the specified free state. It needs an actual positive-half spin candidate, but no separate continuum stress limit or bounded ordinary stress variance. At each fixed smooth packet, the original second and fourth smeared moment quantifiers suffice to pass the certificate. A further reduction takes a point limit only in the explicit Wick reference, so one finite smooth packet already witnesses nonzero fourth cumulant; actual four-point off-diagonal smoothness is not required for this particular implication.

The separated-source note identifies the two mixed estimates as physical affine coupling derivatives. Its auxiliary second-contact bound holds uniformly in the spin configuration and, more strongly, in every fixed finite auxiliary `L^p` norm. A fixed physical gap makes this representation error smaller than every mesh power for polynomial source amplitudes. It does not control the remaining critical physical covariance.

Independent review corrected or clarified the sign condition on a lower bound before squaring, the dependence of Wick/connected pieces on a specified quadratic representation when sites repeat, fixed rather than source-dependent centering, uniform approximation constants, and the distinction between a finite smooth witness and an unconstructed point-pair state. The trace estimate was strengthened from a product of support volumes to their smaller volume. A direct `L^p` contact estimate was added and independently checked.

The sixth exact checker passes on all 512 configurations of a free three-by-three planar graph. A preliminary scan restricted to integer pair coefficients in `[-2,2]^3` found no positive connected projection; this was not interpreted as nonexistence. The structured choice `(1,-3,1)` gives a positive projection and a distinct probe `(1,-2,1)` yields a strict positive Gram lower bound. Two repeated-point zero functions verify nontrivial Wick/contact cancellation. The finite test is explicitly not a critical estimate.

## Batch 04

Published commit: 95e6785cea30754d20d4e212bbdf3a82e15affae, based on concurrent main 902ef49686749aa4fd7dbe0a9d89c94c959ef4f7. All twenty-eight changed blobs were verified against local content; the complete unit then contained sixty-eight files. No path outside this unit changed in the commit.

Result: [output/batch-04.md](../output/batch-04.md). This batch follows the existing anisotropic, Ward and alternative current routes through actual estimates and independent reviews.

The fixed-model critical bubble divergence theorem, positive-probe tightness and MMS comparison give the necessary exponent bound `Delta <= 3/4`, without assuming a pointwise exponent already exists. The endpoint remains admissible to this argument; an arbitrary lacunary subsequence is not covered by the full-scale conclusion.

Three new 3.3.4 notes were read at the pinned `9a6f54...` snapshot and independently re-proved for their actual use: field law convergence implies all Schwartz mixed moments, a common regularity bound controls complete Schwinger test functions, and real block-variance normalization gives tight nonzero subsequential fields. Those constructions are attributed to that unit. This unit adds a common prelimit seminorm, full-kernel moment convergence, and the actual auxiliary estimate `E ||Y_a - Psi_a||_-6^2 <= C a`, using the fixed critical Simon lower bound. The block norm has not been identified with a pure power.

The common-translation auxiliary Ward insertion is now bounded by `O(a^2)` for fixed smooth macroscopic packets, unconditionally for the real variance-normalized auxiliary family. Higher order stencils give any prescribed even order. This preserves the full cutoff Ward quantity and does not assert microscopic residual tightness. Full fixed-power law convergence, when available, automatically gives dilation covariance; subsequences only give scale orbits. A positive-mass log-periodic Gaussian example records why the distinction matters.

For the actual NN Eg source, the available absolute-value baseline is still `O(a^-4)`. A three-layer finite box disproves a signed Wick upper bound at every positive coupling, and the corresponding infinite strip has an exponentially growing actual reflection-norm/Wick ratio at fixed coupling. Perron vacuum weights were included and independently checked. These are method counterexamples, not counterexamples to the original full Z3 model.

Conditional on an actual scalar law limit and its Riesz two-point distribution, all scalar moment kernels are positive densities dominated by Wick products; they have quantitative collision-mass bounds and local Lp regularity, without a claim of off-diagonal smoothness. An association proof transfers two-point decay to bounded cylinders, polynomials with an explicit logarithmic loss, and complete Schwartz tensor clustering.

The exact true-current averaged crossing criterion and its positive-probe coefficient were established. Two-sided scalar powers give an augmented-cluster intersection lower bound below `Delta = 3/4`, but the comparison has the wrong direction for a true-current lower bound. A long-bridge example rules out a graph-uniform multiplicative reverse comparison. A genuine single-current occupation condition H is stated as an unproved sufficient input. A separate MMS lemma shows that full-family tightness and one nonzero separated scalar covariance supply the two-sided powers, once those scalar inputs exist.

For every actual Ising law limit, Lee–Yang closure now makes non-Gaussianity equivalent to a strictly negative fourth cumulant of some fixed nonnegative compact smooth probe. The Newman product gives explicit all-moment defect bounds and nearest-zero bounds. Both the stress certificate and true-current criterion connect to this same scalar target. The nearest normalized zero can still escape to infinity; its location on the imaginary axis is not a non-Gaussian lower bound.

Three additional exact checkers passed. A displayed raw remaining-moment formula was rejected by ten repeated copies of one Ising spin (`944 > 630`); the proof uses a directly established Gaussian remaining factor instead. All significant new statements have independent review files, with source applicability and failed paths retained.

## Batch 05

Result: [output/batch-05.md](../output/batch-05.md). Three proof lines were completed and independently reviewed, with one additional exact finite-current checker.

For the specified critical nearest-neighbor free state and any fixed exponent with 0 < 2 Delta < 3, strong distribution-space tightness of the full fixed-power family is equivalent to tightness of one prescribed positive probe, the corresponding block-variance power upper bound, and a full-scale two-point power upper bound. The sufficient direction gives a uniform negative-order Hilbert second moment and compact embedding, not just finite-dimensional tightness. This is an equivalence of still-unproved inputs when Delta > 1/2; it does not construct a nonzero field or a unique exponent.

The same full-scale upper bound supplies a Riesz majorant for the complete two-point measure and Wick majorants for all scalar kernels. It gives a finite-mesh collision budget C (a + epsilon)^(3 - 2 Delta), including repeated lattice labels. The earlier scalar contact and complete clustering arguments therefore no longer need the exact Riesz equality when full fixed-power tightness is available. These are scalar statements, with no removal of stress Ward contact terms.

For the actual nearest-neighbor model, an explicit diagonal-plane MMS comparison bounds every one-step difference by a reflected difference in a largest-coordinate direction. A positive spectral representation of the sum u_k + v_k gives the constant-10 bound; no positive measure is assumed for an individual off-axis correlation sequence. Combined with the power bound this yields annular equi-Lipschitz estimates. Separated smeared Riesz convergence consequently upgrades to local uniform pointwise convergence and full angular lattice asymptotics. For an arbitrary sparse sequence, a separate same-scale variance argument gives only the corresponding off-diagonal local upgrade; it does not fill gaps between scales or exclude diagonal mass by itself.

The true single-current source-cluster decomposition and GKS supermodularity prove that the probability of hitting a deleted vertex set is at least the relative loss of the source two-point correlation. Review strengthened the edge case to the probability that the edge is open in the actual source cluster. Its exact lower certificate is an original Ising energy derivative, with a strictly positive reverse-tilt denominator. Isolated vertices and edges shared by two deletion operations are treated explicitly.

Conditioning on a complete independent true source cluster turns that finite-domain inequality into an actual cluster-intersection certificate. The final four-point probability lower bound can also be recovered from the existing augmented-cluster deletion identity; the new proof controls the intermediate true-cluster intersection event itself. Its macroscopic averaged deleted-domain response is still unproved. A pendant tree has single/augmented occupation ratio (1 + sech K)^(-m), ruling out a graph-uniform reverse comparison without making a claim about the complete critical lattice.

The exact checker aggregates all current multiplicities into zero, positive-even and odd states at K = log 2. Four graphs, including the three-dimensional unit cube, give twenty-five edge checks and eighty-two nonempty deleted-vertex-set checks with rational arithmetic. No multiplicity cutoff, Monte Carlo extrapolation or estimate of the critical parameter is involved. The 2025 graphical-representation paper and two 2026 current papers were checked at their actual hypotheses; strict supercritical mixing and double-current topology were not imported as critical source-occupation estimates.

## Continuation checkpoint

[open-estimates.md](open-estimates.md) fixes N/F, the fixed-power tightness criterion and the alternative positive-probe/true-current targets with their normalization and limit order. Common translation has yielded an actual vanishing estimate; the next local Ward work must address rotation, trace or local source structure. On the scalar route, the remaining two-point work is the actual power and normalized limit, since the moment, collision, clustering and local two-point-upgrade implications are already proved. The true-current route now has an original-model deleted-domain response target, rather than only an unavailable reverse comparison with an augmented cluster.

The complete original target remains open. A fixed-power nonzero full scalar limit has not been constructed; once an actual law limit exists, all Schwartz moment quantifiers are covered by the reviewed ferromagnetic bridge. Full fixed-power tightness also suffices for the reviewed scalar collision and clustering consequences. The exact normalized two-point kernel, a complete source-calibrated tensor insertion, trace/virial control, higher-point off-diagonal smoothness, rotations, a strict non-Gaussian defect and special-conformal tail control are still missing. Scalar collision estimates do not remove stress Ward contact terms. Any obstruction to raw probability tightness must not be misread as excluding renormalized Schwinger insertions.
