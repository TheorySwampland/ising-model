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

Published commit: `38d25d72b23a54083776415d2c1b7c49863f7d09`, based on `95e6785cea30754d20d4e212bbdf3a82e15affae`. All eighteen changed blobs and the complete seventy-seven-file unit inventory were verified. No path outside this unit changed; the branch and report were read back after publication.

Result: [output/batch-05.md](../output/batch-05.md). Three proof lines were completed and independently reviewed, with one additional exact finite-current checker.

For the specified critical nearest-neighbor free state and any fixed exponent with 0 < 2 Delta < 3, strong distribution-space tightness of the full fixed-power family is equivalent to tightness of one prescribed positive probe, the corresponding block-variance power upper bound, and a full-scale two-point power upper bound. The sufficient direction gives a uniform negative-order Hilbert second moment and compact embedding, not just finite-dimensional tightness. This is an equivalence of still-unproved inputs when Delta > 1/2; it does not construct a nonzero field or a unique exponent.

The same full-scale upper bound supplies a Riesz majorant for the complete two-point measure and Wick majorants for all scalar kernels. It gives a finite-mesh collision budget C (a + epsilon)^(3 - 2 Delta), including repeated lattice labels. The earlier scalar contact and complete clustering arguments therefore no longer need the exact Riesz equality when full fixed-power tightness is available. These are scalar statements, with no removal of stress Ward contact terms.

For the actual nearest-neighbor model, an explicit diagonal-plane MMS comparison bounds every one-step difference by a reflected difference in a largest-coordinate direction. A positive spectral representation of the sum u_k + v_k gives the constant-10 bound; no positive measure is assumed for an individual off-axis correlation sequence. Combined with the power bound this yields annular equi-Lipschitz estimates. Separated smeared Riesz convergence consequently upgrades to local uniform pointwise convergence and full angular lattice asymptotics. For an arbitrary sparse sequence, a separate same-scale variance argument gives only the corresponding off-diagonal local upgrade; it does not fill gaps between scales or exclude diagonal mass by itself.

The true single-current source-cluster decomposition and GKS supermodularity prove that the probability of hitting a deleted vertex set is at least the relative loss of the source two-point correlation. Review strengthened the edge case to the probability that the edge is open in the actual source cluster. Its exact lower certificate is an original Ising energy derivative, with a strictly positive reverse-tilt denominator. Isolated vertices and edges shared by two deletion operations are treated explicitly.

Conditioning on a complete independent true source cluster turns that finite-domain inequality into an actual cluster-intersection certificate. The final four-point probability lower bound can also be recovered from the existing augmented-cluster deletion identity; the new proof controls the intermediate true-cluster intersection event itself. Its macroscopic averaged deleted-domain response is still unproved. A pendant tree has single/augmented occupation ratio (1 + sech K)^(-m), ruling out a graph-uniform reverse comparison without making a claim about the complete critical lattice.

The exact checker aggregates all current multiplicities into zero, positive-even and odd states at K = log 2. Four graphs, including the three-dimensional unit cube, give twenty-five edge checks and eighty-two nonempty deleted-vertex-set checks with rational arithmetic. No multiplicity cutoff, Monte Carlo extrapolation or estimate of the critical parameter is involved. The 2025 graphical-representation paper and two 2026 current papers were checked at their actual hypotheses; strict supercritical mixing and double-current topology were not imported as critical source-occupation estimates.

## Batch 06

Result: [output/batch-06.md](../output/batch-06.md). The start-of-batch remote main was `a610a3868632cfbd954ce8c7e64773efa5ed2dc7`; its complete tree preserved all seventy-seven own-unit blobs from Batch 05. Concurrent changes in other units were left intact. Publication is built on a freshly read main tree, with only this unit's reviewed changes staged.

Three research directions produced five main notes: actual deletion response, normal regularity, plane trace, boundary prediction, and a boundary-Markov inheritance audit. Each has an independent review. The root independently checked the deletion and transfer-operator proofs; the transfer branch reviewed both root boundary notes; the current branch independently reviewed the finite-cell and field-limit counterexample. The actual block-source upper bound also received a third independent check.

For the fixed complete critical nearest-neighbor Z3 model, the source law proportional to G_ab for distinct ordered pairs in a radius-R cube satisfies `E delta_ab(F) <= min(1,C|F|/R)` for every deterministic finite deleted-edge set. The proof cancels the original source weight, applies Lebowitz along the actual deletion path, bounds every translated block potential by its centered susceptibility using MMS, and controls the denominator after removing diagonal sources. A full-scale alpha-power upper bound improves R^-1 to R^-alpha. Finite outer volume is taken first at fixed R; target-independent random finite sets are permitted with the necessary size control. This is an upper bound, not the missing positive four-box random-cluster response.

Soft deletion of one edge is an explicit original-model energy-response multiple. The whole same-edge interpolation can be eliminated; the logarithmic two-point response is decreasing in that same coupling. Multi-edge aggregation does not inherit a universal comparison: a long cycle gives total loss divided by the baseline single-edge sum equal to 1/m, while a fixed-log(3), degree-three recursive double tree has total loss one and baseline single-edge sum at most (9/5)(3/5)^m. The correct formula retains intermediate models and source weights. Resampling the source current under changing couplings adds an exact score covariance; a bridge example has its whole derivative in that term. A path graph shows why deterministic-edge bounds cannot be used for edges selected from their own target pair.

Both site and bond reflection positivity were directly constructed in the critical free state, yielding a positive self-adjoint contraction T on the actual spin reflection Hilbert quotient. Under the already-stated full-scale power bound, integer quarter-gap shifts give finite reflection norms of separated point products; Wick factors exactly cancel all point-normalization mesh powers. Spectral multipliers then give every order of normal finite difference and a holomorphic positive-gap profile. Point configurations have analytic sublimits only. Complete fixed smooth multivariable packets are uniquely identified along the same actual field-law subsequence by full-moment convergence and the identity theorem. No arbitrary transverse or within-group derivative, full Conf_n regularity, or stress N bound has been obtained.

For 1 < alpha = 2 Delta < 2, the same actual power bound and the Batch-05 coordinate difference estimate imply a plane-field increment variance at most C_g |am|^(2-alpha). A two-dimensional near/far shell sum is the essential step. Positive normal layer averaging consequently approximates the actual plane magnetization with mean-square error O(epsilon^(2-alpha)), after mesh tends to zero. Two-dimensional Hermite H^-4 bounds provide strong trace tightness and an L2 Hilbert-valued limit. Along any existing bulk-law subsequence, the plane trace is uniquely identified as a measurable linear mean-square restriction of the same bulk field, with all fixed bulk/trace mixed moments. Its covariance is the planar restriction of the already-identified continuous off-diagonal bulk covariance; a separate planar collision budget handles the diagonal. This is a boundary restriction, not the stress-tensor trace.

Finite-box DLR and reflection yield the exact prediction-square identity `E|M-P|^2 = E X+X- - 2 E X+P + E P^2`, where M is the microscopic full-plane conditional mean and P is a fixed macroscopic boundary polynomial. This expression passes first through the outer-volume limit and then through bulk/trace joint moment convergence, without asserting an infinite-half-space conditional-expectation limit. For a unit Riesz Gaussian candidate with Delta in (1/2,1), the explicit normalized positive spectral mixture gives a strictly positive plane Schur residual d. Thus a single fixed P with actual limiting error below d would prove non-Gaussianity. That actual inequality BP remains unproved.

Every field with the same two-point kernel has the same best-linear prediction floor d; a nonlinear improvement is required. Spin parity removes even predictors. For Q = Y^3 - 3 VY, a fixed cubic correction has error d + delta_l^2 - 2 u b + u^2 v, where b is the actual mixed fourth cumulant and v is E Q^2. The criterion b^2 > v delta_l^2 is a quantitative interface, not a newly established fourth-cumulant lower bound. In particular, nonzero b itself is already an unproved non-Gaussian witness.

The inheritance audit supplies a fixed-K K(2,3) ferromagnetic cell with complete three-color boundary information. Independent cells on a planar mesh converge jointly, in a fixed distribution Hilbert topology and in all fixed moments, to Gaussian white noise. Nevertheless, the two sides remain conditionally correlated after the full limiting boundary field is given. At K = log 2 the exact residual is 46656/2837275. The microscopic cubic boundary statistic becomes an extra independent Gaussian field in the limit. An auxiliary Gaussian atom example also preserves a Riesz boundary-law limit while losing conditional independence. Neither example is the fixed critical Z3 lattice or has the required positive macroscopic normal gap.

The sufficient repair requires uniform L2 approximation by fixed continuous or polynomial macroscopic cylinders, not merely conditioning on finitely many exact real-valued smears: those can encode every finite spin configuration with an unstable decoder. The stronger zero-error condition is not needed if the weaker BP threshold can be crossed. Markov inheritance, positive high-order boundary response, and the critical power itself remain open inputs.

Primary-source checks covered LSSW's restriction theorem and external fractional harmonic decomposition; Kallianpur-Mandrekar's Lemma 4 necessary RKHS locality, independently paired with a fractional Dirichlet cross-energy calculation; Barbie-Gupta's stronger information-topology hypothesis; and Aru-Powell's already-assumed harmonicity and classical scaling. The unavailable full Rozanov theorem was not used. Gaussian restriction normalization and the sufficient-only wording of the LSSW integer statement were corrected during review.

Two new rational checkers passed. Deletion-response checks use four cycles, three independently enumerated recursive graph depths, twelve soft tilts and exact recursion bounds. Boundary checks enumerate thirty-two original Boltzmann configurations at each of four rational exp(K) values, invert the full boundary covariance matrix, and compare against an independently derived tanh(K) expression. None of these finite checks supplies a critical lower bound.

## Continuation checkpoint

[open-estimates.md](open-estimates.md) fixes N/F, the fixed-power tightness criterion, the positive-probe/true-current targets, and the nonlinear boundary-prediction condition BP with their normalization and limit order. Common translation has yielded an actual vanishing estimate; the next local Ward work must address rotation, the stress trace or local source structure. Conditional scalar upgrades now include complete moments, collision control, clustering, local two-point regularity, normal analytic packet profiles and a jointly identified plane trace. The genuine new estimates still needed are the critical power and normalized limit, a positive random-deletion response or nonlinear boundary-prediction gain, and the appropriate local tensor response.

The complete original target remains open. A fixed-power nonzero full scalar limit has not been constructed; once an actual law limit exists, all Schwartz moment quantifiers are covered by the reviewed ferromagnetic bridge. Full fixed-power tightness also suffices for the reviewed scalar upgrades, but neither joint plane-trace convergence nor directional analyticity closes the remaining conditional-information and full off-diagonal-regularity gaps. The exact normalized two-point kernel, a complete source-calibrated tensor insertion, stress-trace/virial control, higher-point off-diagonal smoothness, rotations, a strict non-Gaussian defect and special-conformal tail control are still missing. Scalar collision estimates do not remove stress Ward contact terms. Any obstruction to raw probability tightness must not be misread as excluding renormalized Schwinger insertions.
