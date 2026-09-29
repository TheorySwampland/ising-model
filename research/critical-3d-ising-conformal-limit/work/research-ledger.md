# Research ledger

Last updated: 2026-09-29. The full joint proposition in [the problem](../input/problem.md) is the unchanged objective. No proof or exact-model counterexample has been established.

## Requirement audit

| Requirement | Current evidence | Remaining obligation |
| --- | --- | --- |
| Specified critical free state | Critical spontaneous magnetization vanishes; the archived continuity theorem supplies the critical-state baseline. | No state-selection repair is needed. |
| Existential exponent \(\Delta\in(1/2,1)\) and constant \(c>0\) | [Exponent obstruction](exponent-obstruction.md) proves any successful candidate has \(\Delta\leq3/4\). | Prove an exponent and a fixed amplitude exist in the remaining interval. |
| Full law limit in \(\mathcal S'\) with pure-power normalization | Reviewed variance-normalized compactness; convergence on both dyadic and triadic meshes suffices for the full law limit. | Prove those convergences and a positive constant amplitude, rather than only a slowly varying normalizer. |
| Every mixed Schwartz moment | [Compactness route](compactness-route.md) proves this follows automatically from law convergence for this Ising family. | Construct the target law limit; there is no separate moment-convergence gap thereafter. |
| Nonzero unit two-point function | Under the target, reviewed gradient control upgrades smeared convergence to uniform isotropic pointwise asymptotics. Unconditionally, nonzero off-origin tangent profiles exist along regular scales. | Prove uniqueness and identify the normalized covariance for the actual model. |
| OS regularity and symmetry | Reviewed fixed-seminorm factorial moment bound verifies a stated OS0 convention; spin-flip and permutation symmetry pass to every limit. | Construct the target limit; complete its remaining OS symmetry requirements. |
| Euclidean invariance | [Symmetry reduction](symmetry-reduction.md) proves continuous translation and cubic orthogonal symmetry of the proposed limit. | Prove restoration of all rotations. |
| Reflection positivity | Reviewed conditional-independence argument passes coordinate reflection positivity through the moment limits and extends to the Schwinger test algebra. | Construct the target limit; rotations remain separate. |
| Clustering | Reviewed association estimate shows the target's separated two-point decay suffices for clustering of all Schwartz moments. | Construct the limit and establish its stipulated two-point kernel. |
| Non-Gaussian law | Equivalent normalized Lee–Yang and fourth-cumulant criteria; separated probes suffice after covariance identification. Boundary-regression and matching upper magnetic response give alternative sufficient routes. | Prove a quantitative current, zero, response, or boundary approximation estimate for the exact critical model. |
| Smooth separated \(n\)-point functions | The reviewed OS analytic theorem makes every existing limiting moment distribution real analytic away from coincidences once full rotations hold. | Prove full rotations and construct the target limit; smoothness is no longer an independent obligation. |
| All Möbius maps on the stated domain | The convention is consistent; full pure-power convergence already forces dilation covariance. | Prove special conformal covariance, including its passage to finite transformations. |

## Route assignment

The first research pass used independent agents for formulation audit, rigorous-source audit, compactness, random-current non-Gaussianity, and the conformal bridge. The coordinating agent derived automatic symmetry and the necessary exponent range. File ownership was separated, and only explicit paths are staged for commits.

The second pass pursued normalization dynamics, covariance regularity, the current/FK lower-bound bridge, and exact lattice Ward identities. The coordinating agent derived the finite-scale susceptibility bound and helped identify a microscopic obstruction in the proposed Ward autocorrelation estimate. New files again had separate owners; all consequential deductions were sent for independent review.

The third pass pursued geometric scale drift, projected Ward scores, transfer of boundary conditional independence, Lee–Yang and magnetic-response criteria, and the exact reconstruction theorem's regularity consequences. The coordinating agent derived the positive-measure domination that excludes higher-order contact terms after covariance identification. New notes again had separate owners and independent mathematical reviewers.

The fourth pass concentrated on Ising-specific boundary information. Separate agents investigated nonlinear conditional regression, upper plus-boundary magnetization, and current-cluster deletion. The coordinating agent constructed and checked a finite-cell obstruction, derived a sharper near-critical length input with the source agent, and helped isolate covariance capacity from the missing Ising deletion response. Independent reviewers checked both positive deductions and failed implications.

## Review record

* The rigorous-source agent independently checked the entire exponent-obstruction proof against Duminil-Copin–Panis, arXiv:2404.05700v2. It confirmed the MMS directions, pair count, free-state applicability, bubble theorem, separated-smearing lower bound, and exact axial amplitude squeeze.
* The formulation-audit agent independently checked the symmetry reduction, including the scaling factor, deterministic translation estimate, contact exclusion, and uniqueness argument. All passed under their stated conditional premises.
* The compactness note received two independent reviews. They checked pairing bounds with repeated sites, the block cover, strong-\(\mathcal S'\) tightness against the primary functional-analytic source, all-test moment quantifiers, the exact OS0 convention, reflection positivity, and association-to-clustering. A further review confirmed the Paley–Zygmund upgrade from law convergence to all-moment convergence.
* The non-Gaussian note received two independent reviews of the current identity, repeated labels, Wick-defect constants, signed-test passage, augmented-current comparison direction, and the marginal theorem's scope. The author repaired finite-volume notation and restricted a factorial formula to \(n\geq2\).
* The conformal lemma received an independent sign, factor, and domain review. Its final normal form handles all admissible tuples without an intermediate-pole assumption.
* The coordinating agent read every route note in full. The new arXiv archive's hashes and extracted bytes were verified against its metadata and original tar members. Whitespace checks are applied to authored material; unchanged archived author source retains its original whitespace.
* A one-off check of the 11 authored/index Markdown files verified all 54 local links and balanced inline/display math delimiters. These checks validate the record's integrity, not the truth of the research conjecture.

## Second-pass review

* The unconditional susceptibility proof received a complete independent check, including exact shell counts, the interpolation estimate, fixed-scale comparisons, smooth-test variance, and the limitation of the stronger proposed \(N^{3/2}\) inference.
* The covariance regularity proof received an independent check and a coordinating-agent review. Both checked the positive spectral combination, diagonal-reflection bracket, interpolation away from zero, isotropic identification under the target, and the regular-scale nonzero result. No argument relies on the apparently reversed relative ratio in the source's Proposition 5.9.
* Two independent reviews passed the normalization-flow argument, including ratio positivity, the two scalar variance criterion, regular variation, endpoint restrictions, covariance-to-exponent implication, amplitude condition, and the two-geometric-sequence law theorem. A minor action-domain clarification was incorporated.
* Two independent reviews passed the logarithmic and periodic Gaussian countermodels. Their reflection-positivity claim was explicitly restricted to the open-half test algebra justified by the mollifier.
* The current/FK audit received independent checks of both path counterexamples, the mandatory-separator comparison, fixed-root IIC limit quantifiers, cluster-mass cancellation, and the Gaussian reflected-inequality comparison. A direct Fourier argument supplies the needed uniformity in direction for the latter example.
* The exact spin Ward and Gaussian-lift identities received independent algebraic review. Further review established that the proposed raw-score heat-bath criterion is impossible: its integrated autocorrelation is \(\Theta(a^{-5})\). The six-spin coefficient, separated-block variance, spectral lower bound, and variational upper bound were independently checked in the final written proof. The restricted inserted-cancellation criterion remains open.
* The coordinating agent reran [ward-check.py](ward-check.py) with `uv run --no-project python work/ward-check.py`. Exact rational checks passed over all 256 configurations of the free eight-site box and all 128 states of a seven-site star. These verify finite algebraic signs and constants; the general arguments remain in the written proof.
* The ADC archive's metadata, abstract and source-archive hashes, and all six extracted members were checked against the original tar bytes. The imported dimension-three lemmas were inspected in their stated scope; the four-dimensional main theorem was not imported into the target model.
* A second one-off integrity check passed for all 17 authored/index Markdown files: 87 local links resolve, heading anchors exist, and inline/display math delimiter counts balance. Authored-file whitespace checks also passed.
* An independent integration audit checked the status against the detailed proofs and verified the recorded commit IDs. Its two wording corrections were incorporated: the probability-weighted cumulant formula uses nonnegative tests, and the zero-correlation statement applies to each local Ward summand away from its central site, not to the global score against arbitrary separated insertions.

## Third-pass review

* The correlation-measure proof received independent review of atomic positivity, pairing domination including repeated sites, vague and tensor-product convergence, entire-distribution identification, the local integrability range, and collision control. The extension to four separated nonnegative non-Gaussian probes was independently checked afterward.
* The scale-drift proof received a full independent review and an additional check of the strong-\(\mathcal S'\) convergence criterion. The finite two-spin and three-spin sign calculations and the negative quartic interaction after star decimation were checked exactly. The note distinguishes convergent drift, integrable deviation, and integrable signed characteristic drift.
* Two independent agents reviewed the projected Ward proof in its final written form. They checked the Gaussian density ratio, skew-symmetry cancellation, Gaussian orthogonality, uniform tail control, strong weighted-\(L^2\) convergence, polynomial equivalence, cutoff scope, and the rotation specialization. Boundedness is explicitly distinguished from the unproved vanishing estimate.
* Two independent reviews passed the boundary Markov route. They checked finite-box conditional factorization, the order of the thermodynamic and approximation limits, Gaussian polynomial regression, strict Riesz trace-screening failure, the lattice trace passage, and the finite ferromagnetic counterexample. The proof never assumes conditional independence is stable under weak convergence.
* The Lee–Yang product, cumulant and zero constants, infinite-state local tilt comparison, response-bound direction, and GHS finite-size inequality were independently reviewed. Primary theorem scopes were checked separately, including the missing three-dimensional point-to-set upper bound. The coordinating agent also inspected that statement in arXiv:2510.23423v2 after Theorem 1.12.
* The OS regularity reduction passed independent source and full-draft reviews. The argument uses the original-distribution analytic identification, adapts the local proof to three dimensions, and covers all separated tuples by rotation charts. The source record explicitly distinguishes indexed primary text from a downloaded PDF. Contact exclusion and similarity covariance remain separate premises where needed.
* The coordinating agent read each completed note in full and incorporated the resulting changes in the requirement audit. No new numerical experiment is used to establish a critical scaling limit.
* The final integrity check passed for 25 authored/index Markdown files, 126 local links and heading anchors, and balanced inline/display math delimiter counts. Whitespace checks passed for the authored changes. These checks concern the research record, not completion of the mathematical target.
* An independent integration review checked the summary against the completed notes. Its corrections were incorporated: the projected norm limit requires a convergent field subsequence, and the compactness note no longer lists separated smoothness as an obligation independent of rotations.

## Fourth-pass review

* The finite-cell obstruction passed two independent mathematical reviews. They checked the exact conditional means, full microscopic linear projection, Gaussian joint moment limit, missing cubic boundary observable, and finite-grid recovery using an explicit monomial test family. The induced nearest-neighbor nine-site cell has the same obstruction. The coordinating agent read and ran [boundary-cell-check.py](boundary-cell-check.py) with `uv run`; exact rational checks passed for all three graphs.
* The actual-lattice regression bound passed independent reviews of the mixed-field Taylor coefficient, projection splitting, Ding–Song–Sun comparison scope, current finite-energy estimate, and collapsed-cumulant normalization. The bounded-variance boundary cubic remains visible to a bulk spin, but its contribution can be a linear-spin component; the result does not assert a positive nonlinear defect for the critical model. The six-neighbor DLR expansion and its limitations were checked separately.
* The current deletion note passed source and full-draft reviews. The coordinating agent inspected the archived ADC Appendix A, including the established deletion identity and joint-occupancy inequality. The finite-box order of limits, mass second moment, covariance-energy estimate, capacity lower probability, endpoint logarithm, and thin-path upper bound all passed. The finite-leaf counterexample is explicitly limited to refuting a graph-independent Gaussian substitution.
* The conditional magnetic bound passed independent checks of real-space bubble interpolation, the direction of susceptibility integration, and the Aizenman–Fernández assumptions and logarithmic endpoint. The original susceptibility inequality was visually checked in its primary scan, and its field-response statement was checked in the primary text. No three-dimensional conclusion is imported from a high-dimensional application without establishing its bubble hypothesis.
* An additional independent review checked the sharpened near-critical susceptibility and length estimate directly against the archived DCP proof equation (1.19). It handles the truncated interpolation cutoff and uses no unproved finite-volume covariance asymptotic. The EGPS boundary induction was checked with the original contraction threshold \(1/2\); its exponent is below one, so no change-of-threshold theorem is needed. Both the power case and the endpoint logarithms passed checks of parameter order and finite base scales.
* The coordinating agent recorded the unconditional near-critical version of the earlier \(n^{4/3}\) susceptibility bound. A separate review confirmed that the infrared bound alone supplies this endpoint of the interpolation, uniformly for \(\beta\in[\beta_c/2,\beta_c)\) and \(n\leq L(\beta)\). In particular \(L(\beta)\leq C\chi(\beta)^{3/4}\) requires no additional critical exponent hypothesis.
* The coordinating agent read all four new notes in full. Final written-proof reviews passed, and an independent integration check verified the status against them. Its clarifications were incorporated: Fourier-mode vanishing concerns the uniform side average, thin-path deletion requires separation from the probed endpoints, and both geometric lower bounds for the current cluster are probabilistic.
* The integrity check passed for 29 authored/index Markdown files and 149 local links and heading anchors. Inline/display math delimiters and code fences balance, and authored changes pass whitespace checks. These are record-integrity checks, not evidence that the full conjecture has been proved.

## Commit record

* `06f52cd`: reviewed exponent and symmetry constraints, formulation and conformal audit, and the new primary-source archive.
* `2bd92d7`: compactness reduction, current criterion, frontier update, and integrated first-pass status.
* `3a8a736`: unconditional susceptibility and normalization bounds.
* `d67befb`: all-direction covariance regularity, tangent profiles, and the underlying source archive.
* `8bf55d3`: normalization flow, geometric-sequence reduction, and comparison fields.
* `f4a51b0`: current/FK and lattice-Ward audit, exact rational check, and integrated second-pass status.
* `403dd79`: positive correlation measures, collision control, and separated non-Gaussian witnesses after full covariance identification.
* `b147d94`: exact geometric scale drift and finite Ising checks against proposed monotonicity arguments.
* `af3aae1`: projected Ward-score bound, strong norm limit, and precise cancellation criterion.
* `073b9c9`: boundary-regression and Lee–Yang/magnetic-response criteria, with their missing quantitative input and scope checks.
* `d04c4be`: reduction of separated regularity to rotations and integrated third-pass status.
* `ba88519`: exact finite-cell boundary regression obstruction, its nearest-neighbor variant, and rational verification.
* `8560c8d`: actual-lattice conditional fourth-cumulant bound and persistent collapsed-cumulant contribution.
* `e7c1ff7`: established current deletion identity, conditional cluster mass and capacity bounds, and the missing lower response comparison.
* `0796c9b`: conditional magnetic response and boundary decay, the sharpened near-critical length bound, and its unconditional susceptibility extension.

## Next decisive question

The central construction bottleneck is identifying a scale-independent normalization and one continuum law. The normalization-flow result reduces the law problem to convergence along two incommensurate geometric mesh sequences, while two scalar variance limits would already force regular variation. A convergent sum of logarithmic scale errors is still required for a positive constant amplitude. The Gaussian examples show that those remaining issues cannot be removed by the existing positivity and compactness bounds alone.

For non-Gaussianity, the exact current deletion representation now separates available geometry from the missing response estimate: under the candidate covariance power law, current-cluster mass and covariance capacity already have useful lower probability bounds. One still needs a lower bound on the free Ising correlation loss caused by such a random cluster. Neither a thin path nor a graph-independent Gaussian capacity formula supplies it. Uniform boundary regression or a matching upper magnetic response remains an alternative route. The conditional magnetic bound advances the upper part of the exponent interval but leaves the matching power or endpoint logarithm unresolved. Microscopic boundary composites require their own normalization and cannot be discarded using smooth bulk Wick convergence. For symmetry, fixed Gaussian smoothing yields a finite projected score whose limit detects the required cancellation. Its boundedness does not prove that cancellation. These routes remain distinct from constructing the normalized law.

## Continuation classification

The launch turn made progress: it read the entry in full, checked the exact input, located a newer applicable theorem, and established a reviewed conditional restriction on the target's exponent. This is not a verified completion of the research objective and is not an external-blocker event.

The second turn also made progress: current-state inspection confirmed the previous clean committed work; the new susceptibility, gradient, normalization-flow, and transfer-obstruction results change the available next steps. The full original proposition is still unproved, and no exact-model negation was found. This is not an external-blocker event.

The third turn made progress after verifying the committed state and rereading the entry and exact problem. New proofs identify geometric drift, exclude higher-order contact terms after covariance identification, control the projected Ward norm, isolate boundary and response estimates for non-Gaussianity, and remove separated smoothness as an independent obligation after rotations. The original proposition remains unproved and has not been strictly negated; no external blocker is asserted.

The fourth turn made progress after verifying the clean committed state and rereading the entry. It derives conditional boundary decay from a bulk power upper bound, proves an exact-model collapsed-cumulant obstruction, tests boundary regression by rational finite-cell calculations, and controls current-cluster mass and covariance capacity while isolating the missing Ising deletion lower bound. The target is unchanged, unproved, and not strictly negated. This is not an external-blocker event.
