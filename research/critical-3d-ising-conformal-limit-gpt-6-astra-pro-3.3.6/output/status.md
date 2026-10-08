# Research status

Unit: Ising 3.3.6. Opened 2026-10-09. Initial current-main read: `58f69d8277dea1d611613445dac54b24bf2ee52d`. Frozen predecessor: `11f4cb071a9f4fc96087f31676fd34b64c152979`. The [full intake](../input/intake.md) records the complete entry read and concurrency boundary.

The complete original non-Gaussian conformal scaling-limit proposition is **unresolved**. No rigorous negation for the exact prescribed model has been obtained.

## Accepted finite and critical progress

| Result | Strongest claim and scope | Evidence |
| --- | --- | --- |
| Complete FK output and actual current coloring | Hidden original marks give full allocation-FK density \(\rho=C^{-1}\sum_DW_D^2\). The stronger projection of \((X^2+Y^2)/(2C)\) gives entropy at most \(\log(2-\delta)\), moments at most \(k!\), and an exact conditional FK-edge information budget. Source-averaged current escape probability is at most \(\sqrt{2-\delta}\) times the square root of the base colored-FK escape probability. The actual critical coloring and each fixed nonnegative summable source are identified. Complete current-record convergence is independently reconstructed from the frozen FK input, with prior FE/ID scope credited. | [Original interface](../work/current-fk-completion.md), [its review](../msg/current-fk-completion-review.md), [information strengthening](../work/fk-source-information-sharpening.md), [separate review](../msg/fk-source-information-sharpening-review.md), [primary coupling audit](../msg/source-variance-literature-note.md), [peer priority record](../msg/current-completion-peer-scope.md). |
| Original current-color bridge | Fair coloring of complete components of the original ordered-pair sourced-plus-vacuum current law gives exactly \(m\mu\); fixing the marked sign gives \(f\mu,g\mu\). The unforced coloring entropy is at most \(\log(2-\delta)\), with moments at most \(k!\). Sign prediction and the even change of law have an exact entropy separation. The general coupling is HJK's credited input, reconstructed here with all integer normalizers. | [Proof](../work/current-color-source.md), [nonparticipant review](../msg/current-color-source-review.md), fixed arXiv v2 proposition and appendix audited in both. |
| Physical source information | Same-smearing allocation source has entropy at most \(\log(3-\delta)\le\log3\), and every likelihood moment is bounded by \((2k-1)!!\). The full-allocation reveal gives the original nonnegative fourth-deficit telescope in finite volume and in the actual critical free state. The infinite conditional factorization is proved by an averaged free-FK boundary coupling and actual colored-cluster nonpercolation. | [Proof](../work/query-bridge.md), [independent review](../msg/query-bridge-review.md), exact finite `check/query-bridge-check.py`. |
| Two-observation response | Exact odd projection minus an explicit even-mode square; for sufficiently separated vertices, a two-site lower certificate follows with the original source. No many-site sum is inferred. | Equations (30)–(34) in the [same proof](../work/query-bridge.md). |
| Critical collar response | Original-average physical response and support-bridge count are at least \(cR^{-6}\); its inherited logarithmic fourth-response floor is \(cR^{-23}\). The original weights, window, tangent coordinate, and free-limit order remain. | [Proof](../work/endpoint-bridge.md), [independent review](../msg/endpoint-bridge-review.md). |
| Axial limitation | A positive spectral sequence obeys the given axial reflection and envelope inputs, but violates a uniform \(d_n\ge cg_n/n\). No complete spatial Ising realization is claimed. | E15–E16 in [the endpoint proof](../work/endpoint-bridge.md), same independent review. |
| Energy-record boundary | A real finite cubic ferromagnet has a negative complete-parity/physical-energy source insertion. Along an exact tree family, full positive source-law KL tends to zero while the fixed pair-normalized fourth amplitude loses any prescribed power. | [Proof](../work/energy-bridge.md), [independent review](../msg/energy-bridge-review.md), exact `check/energy_bridge_exact.py`. |
| Generic soft-source limitation | A symmetric product construction retains conditional association and all the numerical likelihood-moment ceilings, while both self-information budgets stay positive and the mutual deficit tends to zero. It is an abstract calibration, not the actual Ising source. | [Proof](../work/soft-source-information-boundary.md), [independent review](../msg/soft-source-information-review.md). |
| Actual chain even mode | At fixed \(t=\tanh J\), the exact long-chain source-variance/deficit ratio is \((1+4t+9t^2)/(1+4t+t^2)\). Its strong-coupling limit is \(7/3\). This is a necessary lower bound on any all-graph/all-coupling comparison constant, not a universal upper bound. | [Proof](../work/physical-even-mode-calibration.md), [independent review](../msg/physical-even-mode-review.md). |
| One-versus-three energy cut | A complete source-excluding cut on an induced cubic unicyclic graph has \(\mathbb E(X\mid p=+,E_B=4)=-H\tanh(2K)/6<0\), despite its positive full source kernel. Absolute-energy folding still gives a negative layer; the physical source log amplitude is strictly concave. Baseline couplings may all equal \(\beta_c\). | [Proof](../work/odd-cut-energy.md), [independent review](../msg/odd-cut-energy-review.md), exact integer/Laurent check. |
| Actual tree path and threshold | Exact path-overlap/connector formulas preserve the original physical source. A finite depth-six binary tree disproves a universal \(7/3\) upper constant. The largest fixed-coupling long-binary-tree ratio is \((32\sqrt2-33)/3\), also the limit under every joint approach to its moment threshold; regular branching at its corresponding threshold gives smaller ratios. No failure of every finite universal constant is asserted. | [Path proof](../work/query-even-mode.md), [threshold proof](../work/tree-threshold-appendix.md), [path review](../msg/query-even-mode-review.md), [threshold review](../msg/tree-threshold-appendix-review.md), dedicated exact certificates. |
| Distinct current compensation | Exact component-color kernels give \(2(\delta+\operatorname{Var}m)=B_{\rm col}-J_{\rm col}\), \(J_{\rm col}\ge0\), with a same-color likelihood-weighted collision. A fixed-coupling induced-path family has \(\operatorname{Var}(m)/(A-\delta)\to\infty\), while \(\delta,A\to1/2\) and \(\operatorname{Var}(m)\to0\). This rejects payment by \(A-\delta\), without rejecting payment by \(\delta\) or \(A\). | [Proof](../work/current-cluster-comparison.md), [nonparticipant review](../msg/current-cluster-comparison-review.md), exact three-vertex rational certificate and all-length formulas. |

## Completion obligation

| Original requirement | Current position |
| --- | --- |
| Exact critical nearest-neighbor free state | Retained as the target; auxiliary finite graphs are labeled separately. |
| Existential pure-power exponent and normalization | Not established. |
| Full-mesh convergence in \(\mathcal S'(\mathbb R^3)\) | Not established. |
| Every real Schwartz mixed moment | Not established for the required full limit. Finite likelihood moments are a different object. |
| Non-Gaussian limiting spin law | No positive macroscopic fourth-deficit lower bound has been proved. |
| OS regularity, Euclidean invariance, symmetry, reflection positivity, clustering | Not established as a package for the target limiting field. |
| Smooth separated correlations and exact Riesz two-point normalization | Not established by this unit. Peer conditional regularity is not silently assumed. |
| Full admissible Möbius covariance | Not established. |
| Rigorous negation of this exact statement | Not obtained. |

## Next estimate

The most useful new reduction is the physical source with its marks integrated out and its exact [original current-color realization](../work/current-color-source.md). It removes an auxiliary logarithmic source-certification cost, while retaining the original sourced-plus-vacuum current marginal. With \(S\) the marked component's fair sign and \(r(q)=\mathbb E(S\mid q)\), the remaining physical estimate is
\[
\delta=\mathbb E_\mu[m^2r^2]-\operatorname{Var}_\mu m.
\]
The first term predicts the sign; the second measures the common change in the unforced coloring law. A positive information quantity alone does not pay the second term. The two-point current identity identifies the even allocation coefficient with enhanced connectivity in the entire current union, not just occupation of the marked component.

The one-source/three-source geometry has now been tested on an actual induced cubic loop and does not restore pointwise energy positivity there. That obstruction retains the source partition but still lacks the full homogeneous lattice, smooth macroscopic source and thick collar. The endpoint branch should seek a new spatial/reflection input or a controlled amplitude transfer; the volume-count improvement alone has reached its natural limit.

The actual tree calculation is now complete and independently reviewed. It raises the necessary value of a universal source-variance/deficit comparison constant to \((32\sqrt2-33)/3\), and proves a finite joint-limit ratio at the putative divergent moment threshold. Neither approaching that binary threshold nor increasing regular branching there yields an unbounded comparison ratio. This targeted calibration has reached a natural stopping point; the next investment should return to a physical current or spatial response comparison.

The full FK-output argument is now independently reviewed. It keeps the original currents and adds only the prescribed Bernoulli edges after their component coloring. The complete FK output has a bounded source density after the marks and integers are hidden. The exact source-averaged tail transfer, the frozen actual colored-FK nonpercolation result, and local current generating functions identify complete current records and their actual coloring. Every fixed nonnegative summable source is recovered by an explicit uniform mark-tail comparison.

The prior-completion audit located broader FE/ID current-record and summable-mixture conclusions already published by Ising 3.3.3. Those conclusions are credited, and this unit's independent proof uses no unreviewed peer argument. The new information interface is distinguished from the already known qualitative completion.

The subsequently reviewed two-replica projection strengthens the full FK information ceiling to \(\log(2-\delta)\) and its moment ceiling to \(k!\). The entropy splits into the allocation-source information and the actual conditional FK-edge information. The stronger estimate was developed after the original FK review and has a different nonparticipant reviewer; no review vote is reused for its new mathematical content.

The next actual-source comparison must retain the same-color likelihood kernel. The scalar augmentation correction \(A-\delta\) cannot uniformly pay \(\operatorname{Var}(m)\), as the exact path theorem proves. Nor can a lower geometric estimate be passed backward from the containing FK graph to its original current subgraph. A bound on \(B_{\rm col}\), a controlled comparison of the original even variance with \(\delta\), or a direct original-current response lower bound remains necessary.

No new evidence supports enlarging the generic finite-graph sweeps. Their code and outputs are retained in the [attempt record](../msg/global-transfer-attempt.md), with no theorem claim. The [research direction](../msg/research-direction.md) records these decisions and the next unresolved question.

## Publication

The [first batch record](batch-01.md) fixes the accepted proof scope and independent review boundary. Publication uses the observed current `main` tree, changes only this unit's paths, and advances the branch without force under an expected-head check. Concurrent work remains in the parent tree. A later batch records the resulting commit identifier, which cannot be embedded in the commit that creates this record.

Batch 01 is published at [b8490728](https://github.com/ACACIA0047/ising-model/commit/b8490728fd7e6368fde0f9ba0a750b19ee18b92c). The remote parent-to-commit comparison verified exactly 26 additions, all in this unit. The [second batch record](batch-02.md) adds the reviewed physical energy and chain calibrations; the [publication record](publication.md) retains observed commit transitions.

Batch 02 is published at [40a65e18](https://github.com/ACACIA0047/ising-model/commit/40a65e18d97b7b21f10f904f526867d3f30b98f2), with exactly eight additions and three modifications in this unit. The [third batch record](batch-03.md) fixes the tree proofs, exact checks, separate reviews and research stopping decision.

Batch 03 is published at [0a928b37](https://github.com/ACACIA0047/ising-model/commit/0a928b3757f899a2073b4c42a5d622ac3fa355f5), with exactly 15 changed paths in this unit and all intervening peer work retained. The [fourth batch record](batch-04.md) states the current-color interface and its precise information scope.

Batch 04 is published at [af963525](https://github.com/ACACIA0047/ising-model/commit/af963525edfaa99e6a50b92c84ebebe627a43117), with exactly seven changed unit paths. The [fifth batch record](batch-05.md) contains the reviewed complete FK output, original-current limit identification, source-scope audit and distinct-compensation boundary.

Batch 05 is published at [0ca839d1](https://github.com/ACACIA0047/ising-model/commit/0ca839d19f3fb81fa032fba6a413e91c56888cbe), with exactly 12 changed unit paths. The [sixth batch record](batch-06.md) fixes the separate information strengthening. The [continuation checkpoint](continuation.md) states the most useful exact interfaces, retained failures and next unresolved estimate without changing the full target.
