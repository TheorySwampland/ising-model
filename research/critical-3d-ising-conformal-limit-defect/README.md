# Critical Ising twist defect

This unit studies the [complete critical three-dimensional Ising bulk problem](input/problem.md) through the lattice twist line, under [ENTRY.md](ENTRY.md). The bulk proposition remains unresolved.

The current results include finite-lattice defect estimates, canonical critical signed Gibbs states, an exact vector shape probe with \(C(n)=O(n^{-1})\), subarea planar-loop free energy, and a summable endpoint response for a shifted straight segment. None establishes a continuum displacement limit or bulk non-Gaussianity.

* [Current status](output/status.md) separates proved statements, source corollaries, counterexamples, and the original obligations.
* [Research direction](msg/research-direction.md) records the team assignment and the next missing estimate.
* [Vector response](work/vector-response.md) defines the concrete straight-line observable and its exact relation to shape changes.
* [Spectral argument](work/line-spectral.md) identifies the positivity that survives in that geometry.
* [Critical rate](work/critical-modulus.md), [local energy bound](work/vector-energy-bound.md), and [segment shift](work/line-shift.md) state the quantitative controls and distinguish their spectral measures.
* Detailed derivation and computation live in `work/` and `script/`; review and communication live in `msg/`.

The next question is stronger control of the vector spectral weight near zero longitudinal energy, beyond the proved cumulative \(O(\varepsilon)\) bound. The [signed replica identity](work/signed-replica-response.md) isolates a possible route to two propagators, with its unresolved normalization loss made explicit. Nonzero bare response and microscopic non-Gaussianity remain insufficient for the required bulk conclusion.
