# Route and architecture reassessment

Review date: 2026-10-04. Pinned main: `1840897ac3b1bbfa3254aeeddf0844a6f51a7b25`; unit tree: `856c50331b7ed3c7830dde9f17750d98cd73aa25`. The predecessor remains read-only. This review preserves all existing derivations, source records, executable checks and their reports. It changes the current decision layer and adds a narrow, independently reconstructed dependency repair.

## 1. Verdict against the original target

The [fixed target](../input/problem.md) concerns one specified infinite-volume critical free nearest-neighbour Ising state on Z^3: a fixed pure-power normalization, full random-distribution and moment convergence without subsequences, a non-Gaussian limit, all stated OS requirements, and smooth separated correlations covariant under the permitted Moebius maps. It does not ask only for a comparison theorem, nor for a classification of all microscopic energy operators.

Recent work contains reusable mathematics. Finite all-probability dilution, source-specific FK transport, retained upper Ursell transport, and correct local finite-tilt passages through outer free boxes remove real technical restrictions. The transition from a periodic symmetry closure to a nonuniform positive-strengthening closure is a genuine scope improvement. These deserve preservation rather than deletion.

Nevertheless, none of the original obligations was completed by the recent thermal-window series. Most of that series establishes increasingly strong consequences of an assumed small fourth defect. No actual critical-lattice lower response or contradiction to that hypothesis was obtained. Enlarging a conditional stability window is not by itself closer to proving non-Gaussianity unless it can be compared with an independently established response at a compatible scale. Proof volume, successful finite-test counts, and a more general auxiliary theorem are not substitutes for that missing implication.

The recent work also needs comparison with the *whole* inherited project, not merely the immediately preceding batch. The predecessor's [Coulomb thermal constraint](../../critical-3d-ising-conformal-limit/work/coulomb-thermal-constraint.md) already contains a conditional growing weakening window and entire energy/spin-field independence on its selected Coulomb branch. Its [adaptive dilution proof](../../critical-3d-ising-conformal-limit/work/thermal-stability.md) already avoids a positive source-potential floor and does not use the disputed monotonicity below. Recent finite-domain, two-sided and quantitative variants may extend those conclusions, but presenting independence or source-floor removal as wholly new project advances was inaccurate. That inherited chain is not fully re-certified in this review.

**Decision:** retain the comparison toolkit, stop defaulting to another thermal-window generalization, and resume only tasks with a named route to an original obligation or a genuinely unresolved indispensable premise. The most immediate completed work in this reassessment is repair of a lost dependency warning and the valid response lemma beneath it.

## 2. A material source-status regression

The predecessor's [cumulant monotonicity audit](../../critical-3d-ising-conformal-limit/work/cumulant-monotonicity-audit.md), preserved at blob `91cb708419e5b4b7b8a2ce66a79022783cfa0ce6`, already records a false auxiliary assertion in the cited CJN monotonicity proof. The continuation did not carry that warning forward and repeatedly treated CJN Theorem 1 (7) as an independently settled input. That was an evidence and handoff failure in this continuation.

Primary sources were checked again: Camia--Jiang--Newman, arXiv:2207.12247v2, Proposition 2 (43), and Borgnia--Chung--Shapiro, arXiv:2609.25348v1, Appendix A. The latter was submitted 2026-09-21 and explicitly distinguishes the auxiliary counterexample from the full monotonicity assertion. No independent repaired proof of the needed monotonicity was verified in this review. This is not a claim that no repair exists.

For reproducibility take J={u,j2,j3,j4}, distinguished pair {u,v}, and seven current edges

\[
 uj_2,\ uj_3,\ vj_4,\ ua,\ av,\ ub,\ bv,
\]

with ambient edge uv carrying zero current. Require ua and uj2 to have different class labels, and ub and uj3 likewise. Every current edge is assigned to one of three labelled classes. The full 3^7 enumeration gives

| Partition sum | One marked block | Two marked blocks | R |
|---|---:|---:|---:|
| Unconstrained | 1 | 3 | -2 |
| Constrained | 1 | 0 | 1 |

At k=2, the constrained assertion requires -R>=0; the result is -1. Its sole surviving assignment puts the three leaf edges in the first class, none in the second, and both two-edge u-v paths in the third. The construction satisfies the written restrictions. Suppressing those paths in the proposed induction makes a forbidden restriction on the distinguished uv edge.

**Exactly what follows:** auxiliary (43) is refuted; the cited proof of Theorem 1 has a material gap; the theorem's coupling-monotonicity statement is not refuted by this construction. The unconstrained sum above has the expected sign. Alternating zero-field cumulant signs, including -kappa4>=0 and kappa6>=0, are separate Shlosman inputs and remain available. Confusing signs of cumulants with signs of their coupling derivatives would overcorrect the record.

The complete source locators and versions are in [the new source record](../input/sources/reassessment-2026-10-04.json). The new [exact checker](../checks/check_cjn_free_repair.py) reconstructs this count without using the predecessor's checker as a black box. Publication status or a successful finite derivative test does not repair a general combinatorial proof.

## 3. Dependency correction and constructive continuation

The [new repair note](cjn-free-response-repair.md) reconstructs the predecessor's current-component argument in full. It differentiates an exact current decomposition, separates an edge inside the root component, inside its complement, or crossing its boundary, and obtains

\[
 \partial_{K_f}\partial_{K_e}E M^2\le2P_{ef},\qquad
 \partial_{K_e}^2E M^2=-2G_e\operatorname{Cov}(M^2,\sigma_e)\le0.
\]

It uses switching, GKS and the ordinary four-point sign; it never assumes coupling monotonicity of a fourth cumulant. The independently checked marked-edge occupation identity is what supplies the interior-component derivative.

This replacement repairs the old all-probability sparse certificate with its original constant:

\[
 D_4\ge2\sum_iw_i^2F_i^2+2p\mathcal E-16p^2k^2BA,
 \qquad0\le p\le1.
\]

The same note reconstructs the inherited clipped-selector bound

\[
 \left(\sum_e\beta_e Q_e\right)^2
 \le D_4\left[\lambda\sum_e\beta_e
       +4\sum_{e,f}\beta_e\beta_f\left(\sum_{i\in e,j\in f}G_{ij}\right)^2\right],
 \qquad\lambda=\max_e\beta_e/K_e.
\]

It supplies a better instantaneous starting point than rebuilding a common-selector estimate. Both are finite results for arbitrary nonnegative sources and free graphs. Neither allows D4 at a perturbed coupling to be replaced by its initial value without a separate argument.

Current affected-chain status is recorded at claim level in [research-plan.json](../input/research-plan.json) and rendered in [status](../output/status.md):

* Repaired or retained: the sparse lower certificate and instantaneous response bounds; exact one-edge Gibbs loss; source-specific FK curvature; upper strengthening tensor/resolvent transport using alternating signs; positive-only parts of the transitive and nonuniform bootstraps after the Hessian replacement.
* Conditional as written: raw-defect monotonicity under weakening/deletion, its monotone square budget, linear many-deletion budgets, original-D4-controlled complete weakening, the recent finite-tilt independence proof, and signed/weakening add-ons which use those steps.
* Not newly reaudited: the full older Holder/Coulomb route, entire parity-core chain, all inherited tangent-field claims, and all historical checkers. A narrower alternative proof may recover a statement; it must be recorded with its actual hypotheses and dependencies rather than silently certify every version.

An individual historical file can contain both valid and conditional statements. For example, upper bounds in `ursell-resolvent-strengthening.md` use cumulant signs, while its lower inequality D0<=Dt uses coupling monotonicity. The new overlay names the retained portion. This review does not declare an entire file true or false from one cited dependency.

No current status may promote a claim depending transitively on the flagged input to an established result. The consistency script enforces that rule *for declared dependencies*. It does not infer all mathematical dependencies from prose or certify completeness of this selective audit.

## 4. Calibration of the thermal route before further work

There is also a conceptual issue independent of the CJN gap. The observable used in the recent response certificates is a centred nearest-neighbour energy sum divided by chi_N. Its interpretation must be checked before demanding a positive response.

For a diagnostic only, suppose the desired pure-power spin scaling and an additional lattice-to-CFT energy matching both hold, with dimensions Delta_sigma and Delta_epsilon. Then

\[
 \chi_N\asymp N^{3-2\Delta_\sigma},\qquad
 N^{\Delta_\epsilon-3}\sum_e b_e(\sigma_i\sigma_j-G_{ij})
 \ \hbox{has a nonzero energy-operator limit}.
\]

Under these *additional* matching assumptions the old energy score therefore has relative amplitude

\[
 {1\over\chi_N}\sum_e b_e(\sigma_i\sigma_j-G_{ij})
 \ \sim\ N^{2\Delta_\sigma-\Delta_\epsilon}\,E_\epsilon(b). \tag{1}
\]

The bootstrap central values in arXiv:2411.15300v2 are Delta_sigma=0.518148806 and Delta_epsilon=1.41262528, giving

\[
 2\Delta_\sigma-\Delta_\epsilon=-0.376327668.
\]

These are numerical conformal-bootstrap data, not a rigorous construction of the lattice limit. Equation (1) is conditional power counting, not a proof of lattice decay or a new critical exponent. It nevertheless shows why vanishing response of the old score need not distinguish a Gaussian candidate from the intended non-Gaussian Ising CFT. For a comparable fixed plateau, the earlier efficiency gamma has the same scaling as chi_N^{-1}sum_e Q_e. Demanding gamma bounded below can thus be a poorly calibrated objective rather than a promising missing lemma.

The matched thermal perturbation would scale as N^{-(3-Delta_epsilon)}, while the old fixed multiplier uses N^{-(3-2Delta_sigma)}. A logarithmic or double-logarithmic multiplier does not bridge their predicted positive power difference. None of this invalidates the finite inequalities or proves that every alternative thermal strategy fails. It changes priority: reopening this route requires an independently justified response scale or operator correspondence. The original spin-field target itself does not require proving all energy-sector identifications.

## 5. Architecture: an intact evidence archive but a weak decision layer

The pinned tree contains **293 files**: 145 in work, 49 executable checks, 50 output files, 42 input files and seven at the unit root. The 145 work files comprise 70 other derivation/working notes, 44 self-reviews and 31 ledgers; these are file categories, not counts of distinct theorems or independent reviews. The recent comparison from `8f945715910d` to the baseline adds 65 files and modifies the two front summaries over nine commits.

Positive features remain: full proofs, raw source provenance, archived exact reports, scoped writes and many executable checks. Keeping those records is essential. The weakness is that the entry and status primarily privilege the latest batch, each new batch adds another ledger/review/source package, and hypotheses/source warnings have no single current dependency index. A new researcher can follow every local link and still miss an older disqualifying source note. This happened here, so the maintainability concern is demonstrated rather than speculative.

The adjustment is deliberately small and non-destructive:

* ENTRY fixes the reading order and evidence rules. README stays a short stable orientation rather than a latest-result essay.
* `input/research-plan.json` is the one live decision and declared-dependency registry. `output/status.md` is generated from it, with original obligations, source alerts, affected claim states and route decisions.
* `CATALOG.md` is a complete generated index of the preserved archive and current additions. Historical proofs, tests, reports, ledgers and source records are not moved, renamed or overwritten. The immutable baseline inventory records paths and provenance, not a false claim that all files were downloaded or all proofs rechecked.
* `checks/check_research_consistency.py` checks missing referenced paths, duplicate identifiers, dependency cycles, unsafe status promotion, generated-file drift and archive coverage. Its snapshot mode explicitly distinguishes indexed-but-unmaterialized history from a full checkout. It cannot validate a proof or discover an undeclared premise.

Only the three front documents are replaced. Old assertion text remains readable for provenance, but the generated status and source overlay explicitly supersede its source-status labels. No new automatic batch-specific review/ledger is required for each lemma. A single integrated note can hold a calculation, proof, limitations and review; split only when it materially helps reuse or verification.

## 6. Next route and stopping rules

The next research unit of work is the actual-lattice non-Gaussianity route through sourced current meeting. First reread and audit the complete same-source averaging proof in `parity-core-source-comparison.md`; retain its comparison only within its proved quantifiers. Then select one native-lattice positive meeting/contact estimate with fixed smooth-source and scale assumptions. A reformulation, another arbitrary-graph counterexample or a better cutoff constant alone is not its success criterion.

Normalization, full-limit uniqueness, and conformal covariance stay visible as separate open obligations, not hidden behind O3. The inherited scale-flow and tangent arguments must be dependency-audited before they are used as established inputs. Do not infer that excluding a single Coulomb branch proves every required scaling property.

Thermal-window refinements are parked unless a calibrated nonvanishing response or a previously indispensable missing input is identified. Posterior/deleted-domain routes reopen only with a concrete microscopic transfer or absorption mechanism on the prescribed lattice. Keep at most one active route and one materially different challenger. After two consecutive auxiliary-only batches, compare the information gained with the named original obligation before doing a third. This is a review trigger, not a declaration that difficult research must produce immediate solutions.

The present batch has already continued mathematical work: it independently re-enumerated the source counterexample, reconstructed the nonmonotone Hessian proof, repaired the sparse bound without a constant loss, and recovered the existing adaptive rate as a usable input. It did not solve a critical positive-response, meeting, normalization or conformal problem. Correcting that distinction is part of the research result.

## 7. Verification boundary

The new arithmetic checker uses integers and rational numbers. It reports the 2,187 auxiliary assignments, 409 marked-edge occupation identities from a separate untruncated current computation, 1,803 indexed Hessian checks with repetitions, 100 source Hessians, 35 sparse certificates and 13 adaptive certificates on seven finite models. It never uses the disputed coupling-monotonicity statement to accept a repaired inequality. General claims rest on the written switching/component proof and attributed finite inequalities.

The architecture checker is exercised with deliberately corrupted registries, not only the valid one. Publication is accepted only after a scoped remote diff, all new/changed blob hashes, the final main ref and the unchanged predecessor tree are checked. No computation uses GitHub Actions. No claim is made to full independent audit of 293 files, rerunning all 49 historical checkers, independent-agent review or proof-assistant certification.
