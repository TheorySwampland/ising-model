# Session handoff — 2026-10-06

## Readiness and authority

The pro unit is ready for the next session to resume the **published research route**, with the evidence limitations below. This is a handoff repair, not another mathematical research batch. The fixed original target is unresolved. Start at [ENTRY.md](ENTRY.md), then this document and [current status](output/status.md). The [catalogue](CATALOG.md) indexes actual repository paths; the [recovery manifest](input/recovery/manifest.json) separately lists archived members that are not installed as active work files.

The audit read live `main` at `af2cfee5ba27e5cc4e9b71d02ba26905b43466f0`, whose tree was `b88ad62a3fbfd950a36fe9bf7eafd1f8a57a88b4`. Its parent `f529cc566b7aaeec43d44eae9048e4701b6af027` published the cycle-budget note. The pro tree at that baseline was `827a730a01a176c84f4e3c0b244bf307253fdd2c`. Read the current branch ref before writing; this baseline is provenance, not a claim that the branch never advances.

Only this pro unit may be modified. The original unit tree `bc5e56f23a2038a2aa6cc7f804ce2fb5a5c00b04` and the parallel second-unit tree `0889eaa218c96a1a1c48f051e6f108013b705d44` were read and left unchanged. No temporary remote branch or Actions computation is required.

## Original problem and remaining obligations

The [authoritative problem](input/problem.md) concerns the nearest-neighbor, unit-coupling, zero-field Ising model on Z^3 in its specified critical infinite-volume free state. It asks for constants c>0 and Delta_sigma in (1/2,1) such that c a^(3-Delta_sigma) sum_x sigma_x f(ax) converges without subsequence extraction in S'(R^3), with every required Schwartz mixed moment. The limiting law must be non-Gaussian and satisfy the stated scalar OS axioms, including Euclidean invariance, reflection positivity and clustering. Separated n-point functions must be smooth, the two-point function normalized to |x-y|^(-2 Delta_sigma), and the entire hierarchy covariant under the permitted Moebius maps.

* **O1:** A fixed pure power and one constant, the strict exponent range and exclusion of slowly varying factors remain unproved.
* **O2:** Full distribution-space convergence, uniqueness without subsequences and the target moment conjunction remain unproved. Normalized tangents are auxiliary results.
* **O3:** No scale-uniform positive fourth defect or independent macroscopic non-Gaussian response has been established for the target source sequence.
* **O4:** Retained tangent symmetry/reflection-positivity work does not supply the specified final field and its whole OS conjunction.
* **O5:** Special conformal covariance and the full normalized smooth separated hierarchy remain unproved.

The original 81 claim declarations and 21 source statuses are preserved verbatim in [the pre-handoff registry](input/research-plan.pre-handoff-2026-10-06.json), with its own historical baseline. This handoff does not re-certify their mathematics. The [current registry](input/research-plan.json) is a publication/navigation overlay and explicitly references that archive.

## Published route and what it actually supplies

Read these documents in order, including their individual source records:

1. [Overlap buffer saturation](work/overlap-buffer-saturation.md): selected-free full-overlap disintegration and fixed-source saturation. This does not assume or certify uniqueness of all Gibbs states on random doubled domains.
2. [Fragment variance brackets](work/fk-fragment-variance-brackets.md) and [fragment field transport](work/fragment-field-transport.md): omitted source variance controls the physical defect bracket, reconstructed local field law and all fixed mixed moments. The geometry must remain that of the original model.
3. [Boundary-normalized capture](work/boundary-normalized-variance-capture.md): the original-temperature plus-boundary source mean divided by the original free standard deviation is a sufficient approximation input, without an extra growing source-mass factor.
4. [Fixed-dilation obstruction](work/fixed-dilation-boundary-obstruction.md): at each fixed finite dilation the boundary ratio has a positive limsup. Full-sequence vanishing at fixed dilation is an invalid next target. This is not a liminf, a failure of actual variance capture, or a CFT counterexample.
5. [Published cycle-budget obstruction](work/cycle-budget-variance-capture.md): preselected low-cycle query graphs cannot capture the required critical variance. A spanning forest chosen after observing open bonds is outside its restriction.

The [native-current comparison](work/source-averaged-current-transfer.md), [two-port closure](work/two-port-contact-closure.md), [bridge toolkit](work/bridge-gram-transfer.md), and [min-cut obstruction](work/mincut-contact-and-source-benchmark.md) remain auxiliary alternatives. Preserve the same positive source average, repeated marks and original normalization. Do not identify added-current collisions with the two-sourced-current physical meeting.

## Next session: one active question and one challenger

The active question is a **native growing-source scale estimate**, not another recoloring variant. Investigate the ordered limit lim_(L->infinity) limsup_(N->infinity) b_(N,L)=0, or bound the actually omitted colored-fragment variance directly. Independently obtain a positive geometric/fourth-defect mechanism. Approximation error tending to zero cannot by itself produce non-Gaussianity.

The genuinely different challenger is a direct lower bound on the physical meeting of two sourced currents for the unchanged critical lattice and smooth-source sequence. General A<=2 delta, arbitrary-source edge monotonicity and h<=g remain unproved. Local forest/cube/bridge certificates do not settle the lattice problem. After two auxiliary-only batches, reassess against this scale obstruction; do not automatically extend thermal windows or increase finite test counts.

## Publication, recovered sources and pending integration

The pinned live inventory contains **538 pro-unit files**. The former catalogue indexed 421, omitting 117 already-published files; it did not list phantom files. The repaired catalogue covers that complete baseline and this handoff's files. The old generated fronts and checker are retained at their pre-handoff paths; they are historical records, not competing current entry points.

The runtime contained **41 source research ZIP archives**, whose names and SHA-256 values are recorded in the recovery manifest. They supplied 219 distinct candidate paths. Comparing their exact Git blobs to the live inventory identified **46 local-only files**: nine checker programs, nine proof drafts, source/overlay records and reports. Their exact bytes are preserved in ten recovery groups in one byte-verified repository bundle, together with original paths, archive member locations, lengths, Git blob hashes and SHA-256 hashes. They have **not** been silently installed at their original paths or merged into the established-claim registry.

Verify all recovered bytes with:

```sh
uv run --offline python checks/restore_handoff_sources.py
```

Expand a particular capsule only after deciding to review or integrate it:

```sh
uv run --offline python checks/restore_handoff_sources.py --apply <capsule-id>
```

The restorer checks the whole bundle before writing, accepts only pro-unit paths and refuses differing existing files. Expansion is recovery, not proof approval. Capsule IDs and scopes are in [the manifest](input/recovery/manifest.json).

Two distinctions are material. The `preset-cycle` capsule is a separate local extension that permits overlap-dependent selection; it must not overwrite or be attributed to the published `cycle-budget` version. The `overlap-boundary-historical` capsule contains a stronger random-induced-domain Gibbs-uniqueness assertion, which is **quarantined and not certified here**. It requires `--include-quarantined` even to expand. Use the published selected-free theorem instead. The `superseded-metadata` capsule is an old report, not a current check result.

Stale patches replacing the three front files are superseded by this reconciliation and must not be applied wholesale over main. No missing source text was invented. Of the mounted candidates, every one of the 46 local-only files has recoverable bytes; any still-unintegrated status is explicit rather than a lost attachment. This audit does not assert that every artifact ever mentioned in all earlier sessions was mounted. Source archives not listed in the manifest and inaccessible earlier material remain outside the recovery claim.

## Checks and failures

[Targeted replay results](output/handoff-math-replay-2026-10-06.json) record nine recovered checker programs, each run twice in an isolated expanded workspace. All 18 executions returned zero and matched their saved JSON; paired stdout hashes agree. This is finite regression evidence, not an independent-agent review, analytic-proof audit or proof-assistant certification.

The current metadata command preserves the legacy declared dependency tests, source warnings and rejection controls. Full mode requires actual historical bodies. Snapshot mode verifies the pinned availability inventory, all new handoff files, generated fronts, materialized Markdown links and capsule integrity, and explicitly reports unread historical bodies. Use:

```sh
uv run --offline python checks/check_research_consistency.py
uv run --offline python checks/check_research_consistency.py --snapshot input/handoff-inventory-2026-10-06.json
```

The second command is only for a partial connector workspace; its success is not a full-checkout success. [The handoff validation report](output/handoff-validation-2026-10-06.json) records actual results, including full-mode failures and the number of unread files. The old metadata checker failed in earlier partial fixtures because required historical/current bodies were absent. Those failures are not converted into successful full verification.

CJN auxiliary inequality (43) has a checked counterexample. Its main coupling-monotonicity assertion (7) is not refuted, but its proof gap remains unclosed; imports stay conditional. Alternating Ursell signs are separate. Read [the reassessment](work/reassessment-2026-10-04.md) before importing the thermal chain.

Normal Git transport was attempted and failed DNS resolution in this environment; the authenticated GitHub connection could read live state and exposes commit/ref actions. There is no exposed independent plugin-cache-clear operation. Refreshing discovery and reading the actual branch ref are not represented as clearing a hidden cache. Keep branch updates non-forced and preserve concurrent changes.

## Readiness boundary

The next session can resume from the repository alone: original target, current route, caveats, published proof locators, exact recoverable pending sources and validation commands are explicit. Pending mathematical integration and a full historical body/proof audit remain work, not concealed prerequisites or claimed achievements. Before the next write, reread main and review any concurrent pro-unit changes.
