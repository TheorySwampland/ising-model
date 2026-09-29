# Research ledger

Last updated: 2026-09-29. The full joint proposition in [the problem](../input/problem.md) is the unchanged objective. No proof or exact-model counterexample has been established.

## Requirement audit

| Requirement | Current evidence | Remaining obligation |
| --- | --- | --- |
| Specified critical free state | Critical spontaneous magnetization vanishes; the archived continuity theorem supplies the critical-state baseline. | No state-selection repair is needed. |
| Existential exponent \(\Delta\in(1/2,1)\) and constant \(c>0\) | [Exponent obstruction](exponent-obstruction.md) proves any successful candidate has \(\Delta\leq3/4\). | Prove an exponent and a fixed amplitude exist in the remaining interval. |
| Full law limit in \(\mathcal S'\) with pure-power normalization | A reviewed variance-normalized compactness theorem gives nonzero subsequential fields. | Identify the target normalization and rule out distinct subsequential laws. |
| Every mixed Schwartz moment | [Compactness route](compactness-route.md) proves this follows automatically from law convergence for this Ising family. | Construct the target law limit; there is no separate moment-convergence gap thereafter. |
| Nonzero unit two-point function | Under the target, MMS transfers smeared covariance convergence to two-sided lattice power bounds. | Prove normalized covariance convergence for the actual model. |
| OS regularity and symmetry | Reviewed fixed-seminorm factorial moment bound verifies a stated OS0 convention; spin-flip and permutation symmetry pass to every limit. | Construct the target limit; complete its remaining OS symmetry requirements. |
| Euclidean invariance | [Symmetry reduction](symmetry-reduction.md) proves continuous translation and cubic orthogonal symmetry of the proposed limit. | Prove restoration of all rotations. |
| Reflection positivity | Reviewed conditional-independence argument passes coordinate reflection positivity through the moment limits and extends to the Schwinger test algebra. | Construct the target limit; rotations remain separate. |
| Clustering | Reviewed association estimate shows the target's separated two-point decay suffices for clustering of all Schwartz moments. | Construct the limit and establish its stipulated two-point kernel. |
| Non-Gaussian law | A surviving negative smeared fourth cumulant would suffice. | Obtain a positive lower bound for the relevant sourced-current connectivity at macroscopic scale. |
| Smooth separated \(n\)-point functions | Not established in dimension three for the target limit. | Construct the functions and control all separated configurations. |
| All Möbius maps on the stated domain | The convention is consistent; full pure-power convergence already forces dilation covariance. | Prove special conformal covariance, including its passage to finite transformations. |

## Route assignment

The first research pass used independent agents for formulation audit, rigorous-source audit, compactness, random-current non-Gaussianity, and the conformal bridge. The coordinating agent derived automatic symmetry and the necessary exponent range. File ownership was separated, and only explicit paths are staged for commits.

## Review record

* The rigorous-source agent independently checked the entire exponent-obstruction proof against Duminil-Copin–Panis, arXiv:2404.05700v2. It confirmed the MMS directions, pair count, free-state applicability, bubble theorem, separated-smearing lower bound, and exact axial amplitude squeeze.
* The formulation-audit agent independently checked the symmetry reduction, including the scaling factor, deterministic translation estimate, contact exclusion, and uniqueness argument. All passed under their stated conditional premises.
* The compactness note received two independent reviews. They checked pairing bounds with repeated sites, the block cover, strong-\(\mathcal S'\) tightness against the primary functional-analytic source, all-test moment quantifiers, the exact OS0 convention, reflection positivity, and association-to-clustering. A further review confirmed the Paley–Zygmund upgrade from law convergence to all-moment convergence.
* The non-Gaussian note received two independent reviews of the current identity, repeated labels, Wick-defect constants, signed-test passage, augmented-current comparison direction, and the marginal theorem's scope. The author repaired finite-volume notation and restricted a factorial formula to \(n\geq2\).
* The conformal lemma received an independent sign, factor, and domain review. Its final normal form handles all admissible tuples without an intermediate-pole assumption.
* The coordinating agent read every route note in full. The new arXiv archive's hashes and extracted bytes were verified against its metadata and original tar members. Whitespace checks are applied to authored material; unchanged archived author source retains its original whitespace.
* A one-off check of the 11 authored/index Markdown files verified all 54 local links and balanced inline/display math delimiters. These checks validate the record's integrity, not the truth of the research conjecture.

## Commit record

* `06f52cd`: reviewed exponent and symmetry constraints, formulation and conformal audit, and the new primary-source archive.
* The construction reduction, current criterion, frontier update, and integrated status form the scoped batch titled `Record compactness theorem and remaining Ising construction gaps`. No unrelated repository file is included.

## Next decisive question

The central construction bottleneck is identifying a scale-independent normalization and one continuum law. A subsequential limit with its variance fixed is useful only if the relation to \(c a^{3-\Delta}\), uniqueness, and continuum symmetries can be proved. The geometric non-Gaussianity route and the local-operator conformal route require different additional estimates and should remain separate until an actual bridge is obtained.

## Continuation classification

The launch turn made progress: it read the entry in full, checked the exact input, located a newer applicable theorem, and established a reviewed conditional restriction on the target's exponent. This is not a verified completion of the research objective and is not an external-blocker event.
