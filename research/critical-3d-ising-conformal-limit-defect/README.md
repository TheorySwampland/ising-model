# Critical Ising twist defect

This unit studies the [complete critical three-dimensional Ising bulk problem](input/problem.md) through the lattice twist line, under [ENTRY.md](ENTRY.md). The bulk proposition remains unresolved.

The current results include canonical critical signed Gibbs states, an exact vector shape probe with \(C(n)=O(n^{-2})\), normalized disorder composition, and free-energy bounds of order \(N\log N\) for square planar loops and \(\ell\log^2\ell\) for arbitrary closed loops of length \(\ell\). They also control finite deformations in arbitrary critical signed backgrounds. Each scalar line component has a Gaussian contact limit in \(\mathcal S'\) with every mixed Schwartz moment. A finite-word classification rules out nondegenerate ordinary displacement random-field limits for every fixed finite-range local probe. These are defect results; the complete bulk problem remains open.

* [Current status](output/status.md) separates proved statements, source corollaries, counterexamples, and the original obligations.
* [Research direction](msg/research-direction.md) records the team assignment and the next missing estimate.
* [Vector response](work/vector-response.md) defines the concrete straight-line observable and its exact relation to shape changes.
* [Spectral argument](work/line-spectral.md) identifies the positivity that survives in that geometry.
* [Spatial folding](work/replica-localization.md) proves the summable vector bound without a growing partition-ratio loss.
* [Line limit](work/line-average-limit.md), [moment bound](work/line-moment-bound.md), and [distribution limit](work/line-distribution-limit.md) establish the scalar Gaussian contact field; [contact response](work/vector-contact-response.md) identifies its quadratic subtraction.
* [Local-noise obstruction](work/local-noise-obstruction.md), [longitudinal filter](work/longitudinal-filter-obstruction.md), and the full [local difference classification](work/local-coboundary-obstruction.md) constrain ordinary displacement random-field constructions.
* [Smooth bulk response](work/smooth-bulk-response.md) compares a normalized defect response to a cumulant with four separately smeared bulk legs and quantifies its collective error; [smooth bulk allocation](work/smooth-bulk-allocation.md) gives a second lower certificate through complementary FK connectors.
* [Boundary-step response](work/boundary-step-response.md) controls a plane-summed susceptibility, optimal allocation transport, and the entropy of a translated line; [planar free energy](work/planar-free-energy-fold.md) records submodularity and the limit of uncoupled-layer comparisons.
* [Planar prism bound](work/planar-prism-bound.md) proves \(F(S_N)=O(N\log N)\) through a normalized comparison to the coupled positive reference.
* [Disorder composition](work/disorder-composition.md) controls normalized finite changes in arbitrary signed backgrounds; [nonplanar loop bound](work/nonplanar-loop-bound.md) extends the geometric upper estimate to every closed lattice twist.
* [Physical slice response](work/physical-slice-response.md) proves finite endpoint energy susceptibility and a logarithmic Fisher bound for the complete spin slice. [Collective response](work/collective-response-transfer.md) and [allocation block](work/allocation-collective-lower.md) give polynomial bulk lower bounds whose critical-normalized right sides still vanish.
* [Growing-segment amplitude](work/finite-segment-amplitude.md) controls full-spin entropy and affinity for coupling changes of order \(N^{-1/2}\). [Packet budget](work/packet-amplification-budget.md) proves that positive refinements of the current single-hub bulk witnesses cannot make their standardized yield stay positive.
* [Current localization](work/current-localization.md) places each hub product inside the physical two-current collision component. Summing these products gives a collective occupation lower bound; its conditional occupation divisor still needs a critical-scale estimate.
* [Critical rate](work/critical-modulus.md), [local energy bound](work/vector-energy-bound.md), and [segment shift](work/line-shift.md) state the quantitative controls and distinguish their spectral measures.
* Detailed derivation and computation live in `work/` and `script/`; review and communication live in `msg/`.

The next question is stronger control beyond the proved cumulative \(O(\varepsilon^2)\) spectral bound, including its second inverse-gap endpoint and a shape Ward identification. The [endpoint bridge](work/segment-vector-bridge.md) isolates the translated ground-state factor that prevents an immediate transfer of stronger control. The leading contact limit and nonzero bare response do not establish the required bulk non-Gaussianity.
