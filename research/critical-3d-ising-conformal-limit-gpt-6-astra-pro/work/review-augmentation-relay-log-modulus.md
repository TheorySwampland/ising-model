# Self-review: independent-augmentation relay costs

Ising 3.3.1. Research date: 2026-10-06. Inspected baseline: `12782123354e8b789268e26249238e23b39b44c0`. This is mathematical self-review of [the finite proof](augmentation-relay-log-modulus.md), with independent spin/current and polynomial evaluations. It is not an independent-agent or formal certificate.

## Original laws and the forest calculation

The physical pair uses exactly two independently normalized sourced currents. Each augmented component uses its own sourced and sourceless currents, with all four mutually independent. The event is intersection of the two marked components, not arbitrary four-current connectivity. Native/augmented and augmented/augmented are different experiments.

On a positive-coupling forest, the unique odd source path is deterministic. Edges off it are independent even counts; taking two counts gives absence sech(K)^2 and presence tanh(K)^2. The same per-edge parameter is valid in the original physical union off both mandatory paths. All infinite current multiplicities have already been summed. Zero edges are removed before finding a unique path; impossible endpoint channels have zero source weight and no division is performed.

For two disjoint mandatory paths in the same tree, meeting outside the unique corridor would already force meeting at its corridor projection. The first failed edge of the left augmented cluster partitions the event. The right cluster must cover the entire remaining suffix, using an INDEPENDENT sample. The product for a failure at edge j is q(1-p_j), not q times a conditional probability in the same sample. Complete left crossing contributes q. This proves the exact relay sum without treating overlapping success events as independent.

Physical contact and one-native/one-augmented contact both equal q on the forest. The independent bond-spin representation separately yields the same normalized fourth cumulant for every ordering and every repeated-label case. On path overlap it gives probability one; on different positive components it gives zero.

## Logarithms, source averages and sharpness

The inequality sum(1-p_j)<=-log(product p_j) gives the fixed-channel logarithmic envelope. Its concavity, phi''=-1/x, has the correct direction for averaging under the original G-weighted endpoint distribution. The independent current normalization and direct source-spin fourth moment are both retained in the checker. The extension to delta=0 uses the actual zero channels, not an undefined logarithm.

At fixed q_0, choosing every p_j=q_0^(1/m) keeps each finite coupling admissible and approaches phi(q_0). This proves optimality only for fixed channels and the arbitrary-two-source class. The fixed-K four-distinct-label path family proves that no constant can work in all fixed endpoint channels, while its q itself decays exponentially. It is a finite free subgraph, not a marginal of the full critical cubic state. No common-diffuse-source or cubic-lattice counterexample is claimed.

## Articulation blocks and a genuine cycle

The exact block composition is stated for repeated sources at the two extreme ports. Each global current is sourceless. At a leaf block the other vertices have zero parity, so parity also vanishes at its unique articulation port. Induction proves independent block restrictions. This is where articulation geometry and free boundaries are used; it is false to assume such independence for overlapping cycles of a cubic box.

The first block not fully crossed by the left cluster yields a local contribution eta_j-q_j after the right cluster arrives from its side. The subtraction q_j is exact: if the left cluster reaches the opposite port, that port belongs to the right cluster automatically. The other block probabilities multiply. Adding the complete crossing case gives Q[1+sum(eta_j/q_j-1)]. A block with zero q is a disconnected case and is handled separately.

For one square, the no-odd-cycle probability for each double-current sample is (1+t^4)^(-2), not (1+t^4)^(-1). All four currents must have empty parity to reduce contact to the independent Bernoulli square calculation, giving the fourth power in eta. The polynomial coefficient checks independently enumerate both Bernoulli masks. The proof's rational positive factorization establishes the logarithmic upper inequality at ALL finite positive couplings, rather than interpolating from three evaluations.

The square-to-edge difference is strictly positive, despite identical port spin covariance. Thus eta is additional block data. Serial composition retains it. Raw current enumeration on two squares sharing one articulation and on an edge-square-edge chain checks the composition independently.

## Executed validation and research decision

The final checker was run twice and produced byte-identical reports. Four finite forests give 1,066 feasible fixed endpoint channels, including unequal couplings, equal and different source weights, source repetitions and zero mixed defect. Three square couplings and two cyclic serial graphs have independent raw-current checks. Four polynomial identities are checked coefficientwise after clearing denominators. The logarithmic bounds use exact rational lower approximations, obtained by range reduction and a positive atanh series. The growing fixed-coupling path witnesses are also checked algebraically.

An initial checker input used the integer `1` for a zero edge's sech, causing Python division in the inherited oracle to introduce a float. Its exact partition equality correctly rejected that test. The input was corrected to Fraction(1); no oracle, equality, tolerance or mathematical expected value was changed. Final computations use exact rational couplings throughout.

The tentative native branching estimate was not proved. The independent-augmentation route does not require a constant comparator: any uniform vanishing modulus would transfer the already established conditional positive augmented collision. The forest theorem and serial-square extension validate a logarithmic candidate in a concrete class but do not establish it in a genuine critical cubic volume. Small exploratory cyclic nonviolations are not used as proof or preserved as a claimed certificate. Further work must control an interacting block or establish native capacity spread, not keep increasing elementary graph counts.

No original O1--O5 obligation is completed. Other units are equal-status read-only sources. Only five new Ising 3.3.1 files belong to this batch. Ordinary Git transport failed DNS; no complete checkout was obtained. The full repository consistency checker and regeneration of central views were not run, and their requirements were not weakened. The publication manifest records actual remote parent checks and read-back hashes.
