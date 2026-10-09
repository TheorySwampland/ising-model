# Independent synthesis review of batch 006

**Unit:** Ising 3.3.7.  
**Reviewer:** batch006_audit.  
**Date:** 2026-10-09 UTC.  
**Verdict:** **PASS for the frozen batch report, source ledger, manifest and current index, within the scopes stated below.** No substantive correction is requested. The complete original Ising non-Gaussian conformal-limit problem remains **OPEN**.

This reviewer did not develop any of the five mathematical manuscripts. This record checks the synthesis, attribution, mathematical scope and artifact identities against the actual nonauthor reviews. The five complete mathematical review votes remain those of their named reviewers. No additional proof-review vote, external-paper full reading or mathematical checker execution is claimed here.

## 1. Exact frozen synthesis artifacts

The complete contents of all four files were read. Their sizes and SHA256 digests were independently recomputed from the local bytes and match the identities supplied before this review began.

| Artifact | Bytes | SHA256 |
|---|---:|---|
| [Batch report](../output/batch-006.md) | 34,363 | `144e907405eab7e71e3867037acf54d2082e51ad66a76fde9a8365bd99c58bc8` |
| [Source ledger](../input/source-006.json) | 39,681 | `b96322397eeefeb64f2afbc58dc322357d8d34a070c16e0b3d83445cd7067248` |
| [Manifest](../output/manifest-006.json) | 27,556 | `64b4bad718033e3bd42fb9219e9e57dcd040957bef0eeb0fdc7708f13ca9bd12` |
| [Current index](../README.md) | 29,485 | `1b5a66755bdfe7f0d3dbb3c86e26dc69983afe11fd501ffe880006e42b54f144` |

Their independently calculated Git blobs, in the same order, are `c254a3637fb82e8d33b60934d12b8f72197fd3d2`, `1aa6289b87e40f2ad8d12582a1ce5ce9b6aad366`, `54f44b5af844503d450af2fb05c4dd3b9ebb457c`, and `231c5fa0ba076ea897d9527b5cf895b18236c47d`.

The manifest intentionally omits its own digest and the digest of this later review. This review binds the final manifest and the other three synthesis files; the later publication tree can bind this review in turn. The reference to this review in the source ledger is a path and role record, with an explicit identity rule. It introduces no digest cycle.

## 2. Actual reading and mathematical review coverage

Before the preliminary audit, the complete root AGENTS.md, own [ENTRY.md](../ENTRY.md), [input/problem.md](../input/problem.md) and [input/README.md](../input/README.md) were read. AGENTS2.md was not read. All four initial author handoffs and the complete CA review, including its analytic addendum, were read at that stage. For the final audit, the complete four synthesis artifacts, all five complete final mathematical review records, the complete PT handoff, the GC correction trail and all three saved finite-check JSON outputs were read. The previously read CA review is unchanged at its final recorded digest.

The final subject identities were checked from bytes, including every nested local identity in the source and manifest records:

| Mathematical subject | Final bytes and SHA256 | Complete nonauthor review |
|---|---|---|
| GC1–GC44, Gaussian cluster | 47,436; `43dc04db079e75efec5b650263ba970f3f70178b025bfbf1ab06766f58e8e846` | [cubic_amplitude006](gaussian-cluster-review.md), PASS after the recorded GC20 event correction |
| PT1–PT12, pinning tangent | 14,055; `dae4248120f2ef5bbc0553c2fb57427dcc4308c39c03e2d694222116e617ce0d` | [cluster_spatial006](pinning-tangent-review.md), PASS |
| CA1–CA63, cubic amplitude | 39,466; `c2b08bc3a6402a479e365d01e4d43530f5824cae44b7fac9728fa8642f33a4cc` | [cluster_spatial006](cubic-amplitude-review.md), PASS for the original body and separate complete addendum |
| SC1–SC37, spatial compensation | 25,253; `aed373beb1a363614455943c8af8ea83a75e21ba31efe4d185020fd57b121eeb` | [root](spatial-compensation-review.md), PASS |
| AC1–AC30, amplitude contact | 21,664; `e151cfe2075502fe04b740fe97feaae489e4424bc174d0e549ffe90b64d9e624` | [cluster_spatial006](amplitude-contact-review.md), PASS |

The five review records themselves match their full sizes, SHA256 digests and Git blobs in both ledgers. Source `reviews` and manifest `review` are identical, as are their verification and forum records. Their summaries agree with the actual final review texts, rather than relying on an author's historical pre-review status line.

Root authored AC and PT, co-developed GC35, and contributed the CA real-source experiment and Lee–Yang comparison. The synthesis correctly counts root as the independent reviewer of SC only. The GC reviewer's direct Hilbert tightness supplement has a separately disclosed narrow check by cluster_spatial006. The PT reviewer's finite Laplace consultation with gaussian_cluster006 is also disclosed. Neither consultation is represented as another complete review of its host manuscript. The PT reviewer's additional scalar failure example and root's narrow check of that example are separately attributed; they do not give root a vote on root-authored PT.

This audit used the complete mathematical review texts to check the report's adoption boundaries. It did not repeat the five full author-proof audits or the original literature proofs. The source ledger's reader-by-reader statements retain that distinction.

## 3. Original target and the three distinct Gaussian/radial scopes

The report and README retain the original critical zero-field free state of the unit-coupling nearest-neighbor model on the cubic lattice. They retain the existential fixed normalization and exponent, the full real mesh, all real Schwartz mixed moments, the non-Gaussian criterion, full OS requirements including clustering, smooth separated kernels, the normalized two-point power and the complete finite-domain Möbius requirement. The variance-one Gaussian source is consistently presented as an auxiliary research interface. Its normalization is not substituted for the fixed pure-power field of the problem.

The GC and PT summaries keep three different conclusions separate.

**Auxiliary Gaussian-sign field.** The fractional Gaussian precision produces a long-range sign law on the lattice. Its full real-mesh strong-distribution Gaussian Riesz limit, mixed moments, positive association, reflection positivity and Gaussian OS/Möbius conclusions apply to that auxiliary law. The finite positive-probability neighbor-sign conditioning witness explicitly distinguishes it from every nearest-neighbor Ising Gibbs law. The fair-color representation does not identify limiting open-edge components, determine an arbitrary partition from colored spins, or establish an annealed Lee–Yang/GHS/Lebowitz property. The report also explicitly limits its compatibility claim to the previous fixed-rank tail obstruction; it does not assert that this auxiliary law passes every new SC inequality.

**Original-coupling radial return.** The Gaussian precision in a finite containing set retains diagonal \(6\beta_c\), so it is a nonsingular Dirichlet Gaussian precision. At hard radius one that diagonal is sign-independent, and the sign endpoint is the original finite free Ising law with internal couplings \(\beta_c\). The report preserves this distinction. The positive Gaussian fourth-deficit derivative is first a finite-box derivative, then an outer-volume limit at fixed real source width, and only then a large-width asymptotic. The coefficient \(C_{1/2}N(1+o(1))\) is not assigned to the original Ising critical exponent. GC35 retains fixed \(K,R\), arbitrary sufficiently containing \(H\), and its explicit volume factor multiplying \(t^{-1/2}\). The consequent joint hard-pinning/volume limit is on fixed cylinders. No growing-source moment passage or critical-mesh interchange is inferred.

**Covariance-stationary tangent.** PT's bounded correction uses the diagonal of the same finite Gaussian covariance. The entire covariance derivative vanishes at zero, while the contracted normalized fourth-deficit derivative remains strictly positive for a nonzero real source. The correction preserves radius one and the same Ising endpoint. The report does not extend the vanishing derivative to positive-time covariance matching or criticality. It also records that the coefficient can depend on the containing box and does not construct a consistent intermediate infinite-volume path. The uncentered logarithmic tangent is discussed as orthogonal to the second Gaussian sector; the complete PT review separately distinguishes this from the centered score's orthogonality to all polynomials of degree at most two.

The three conclusions coexist without providing the missing integrated signed lower bound at macroscopic source scale. This is stated explicitly in the report's result section, continuation and final limits, and is retained in the README and machine-readable scope records.

## 4. Original-state force, spatial covariance and contact summaries

### Bounded force response

The CA summary retains the common Gaussian spatial profile and the zero-field heat-bath definition of the force, including under the actual magnetic tilt. It states the compact complex-parameter expansion with absolute error \(O(\alpha_NN^{-1/2})\), and the normalized bounded odd response with error \(O(N^{-1/2})\). The lower as well as upper scale bounds on \(\alpha_N\) are retained.

The even coefficient \(C_N(z)=O(N^{-1})\) is present in the full transform. Only the selected odd-force extraction removes it exactly. The Lee–Yang bracket compares the main coefficient with the same unknown \(D_N\); the report does not infer a finite-scale sign when that signal is below its error or a positive deficit gap. It also explicitly notes that the unnormalized sine response tends to zero with \(\alpha_N\). The sharper inherited cubic projection and the fixed-degree Hermite statements are distinguished. Fixed parameter compacts and fixed Hermite degrees are not upgraded to growing degrees or an infinite-series interchange. These statements match the complete CA review.

### Conditional spatial FK covariance

The SC summary uses ordinary one-replica physical FK and a positive unit-variance probe basis. Its diagonal covariance bound, trace estimates and spectral event apply to the actual conditional Gram matrix. The probability at least \(3/4\), the eigenvalue threshold \(1/4\), the rank restriction \(k\le m/512\), and the conditional/unconditional error bounds \(m/4\) and \(3m/16\) agree with the complete SC review.

The linear compression can mix all colors but must be chosen from geometry before sampling those colors. The result concerns a simultaneous probe vector. A single scalar retained as one factor, a nonlinear encoding or a color-dependent map is not included. The all-real packing uses changing real widths and integer centers; it is a uniform inequality rather than convergence of a growing test family. The exterior-energy lower bound is collective, without a designated cluster or cluster tuple. The \(Cn/R\) estimate averages local conditional variances and is not a self-averaging assertion for the conditional variance of one broad source. Excluding a common nonconstant global factor does not exclude spatially varying random covariance or resolve the one-source fourth-order compensation. These limitations are present in all four synthesis artifacts where relevant.

### Amplitude contacts

The AC summary distinguishes the chosen smearing exponent from the freely selectable contact weight. The amplitude error \(O(a^{3-2\Delta})\) and combined primary-action error \(O(a^{2-2\Delta})\) agree with the review. Polynomial conformal vector fields are handled by sums of contact expectations; no unweighted infinite square-integrable insertion is asserted. The source-operator and cylinder-derivation commutator conventions retain their opposite signs.

The adjacent-star calculation excludes the specified simultaneous conditional-mean tangent while leaving other compatible perturbations available. A formal primary contact action is not presented as a vanishing Ward expectation or a geometric Gibbs symmetry. The four-component Gaussian contact result is restricted to finite Schwartz families, with all fixed contact mixed moments. Slow-source separation retains its coefficient-square condition and separate spin-moment uniform-integrability requirement. Non-tightness uses a nondegenerate Gaussian limit and shrinking intervals. Neither a strong-distribution contact theorem nor a renormalized local stress tensor is asserted. The original exponent, spin limit and Möbius covariance remain unproved.

## 5. Corrections, failures and source attribution

The correction and addition trails remain recoverable. A read-only byte check confirms that the first 30,985 bytes of CA have SHA256 `2e2ff8e1d4856ccbc7c17c4a5b7469b51bf8ace472509b826b25f0ad51180aa8`, and the 8,481-byte suffix has SHA256 `5af0d36b6a6a073351394efe7f88511759f5c5b4e0cb59763a6fb723b53322c6`. The complete review covers both parts.

For GC20, the [handoff](gaussian-cluster.md) preserves the exact original and replacement paragraphs. The replacement intersects the small-leading-contribution event with the all-plus selected-color event, and the corrected inequalities appear in the final review. Replacing that paragraph in memory occurs exactly once and restores the original 47,358 bytes and SHA256 `381f0240630682501f17e042ea15873a19ec743f90c39c084c8e3d7e4ccbb30a`. This independently verifies the recorded single-paragraph revision boundary. Both finite checker identities remain unchanged.

The two radial nonmonotonicity examples are correctly distinguished:

| Path and source of result | Recorded large-\(t\) expansion | Scope |
|---|---|---|
| Unmodified GC path, GC43 and its saved exact output | \(D_t=34/25+4582/(125t)+O(t^{-2})\) | Heterogeneous independent finite coordinates with diagonals 1 and 100 |
| Corrected PT path, reviewer-authored Section 9 and root's narrow scalar check | \(D_t=34/25+9334/(125t)+O(t^{-2})\) | The same finite diagonal setting under the different corrected radial law |

The report and source ledger neither conflate these coefficients nor treat either counterexample as a result about the original homogeneous cubic path. The PT additional calculation is identified as analytic, with no new checker run. The other failed shortcuts retain their exact scope: averaged determinants versus conditional rank, signed-source association, arbitrary partition reconstruction, first-order mass cancellation by a coefficient that changes the hard radius, and formal contact algebra without Gibbs compatibility.

Source roles are also preserved:

- Lupu–Werner supplies the finite conditional radius/sign/Ising/FK dictionary, rederived in GC. No continuum loop-soup or partition-uniqueness theorem is imported.
- FKG is used in its stated finite lattice and random-cluster settings. The continuous rectangular Gaussian passage is explicitly proved; arbitrary conditioning or signed conditional variances are not granted association.
- BDW reading is specified by actual sections, theorem, proof and reader. The direct Hilbert supplement and its narrow consultation are separately credited. Root is not assigned a fresh complete-paper read.
- The Aizenman–Duminil-Copin current/MMS material retains its dimension-independent interface; no four-dimensional triviality theorem is used in dimension three. Critical continuity and signed infrared inputs retain their earlier approved provenance and supply no new quantitative boundary rate.
- The fractional-field survey supplies terminology only. No theorem adoption or full reading is manufactured from its abstract and opening definition.
- The three current peer batch reports supply report-level awareness. The separately read CT proof and actual CT review retain exact immutable blobs, the new use of CT27–CT28, and the review's CT1–CT32 scope. The peer growing-rank tail and its boundary ancestry are credited without becoming a new proof of this unit or an unreviewed premise of SC.

These are checks of the ledger against the actual author/reviewer records. This synthesis reviewer did not independently reread those external papers or peer proofs, and makes no additional source-reading claim. Failed retrievals remain labelled as such and are not treated as theorem evidence.

## 6. Artifact identity, saved checks and concurrent preservation

The following read-only checks were made with the prescribed Python runtime. They are metadata and syntax checks; no mathematical checker was executed or imported.

| Check | Result |
|---|---|
| All 24 artifact entries in manifest `changed_file` | Actual byte lengths, SHA256 digests and Git blobs match |
| Every nested local identity in source and manifest | Matches the actual file; common review, verification and forum arrays agree |
| Declared overlay | 26 unique unit-relative paths: 25 new paths and the existing README |
| Digest exclusions | Exactly the manifest itself and this subsequent synthesis review |
| Prior own inventory | All 117 recorded paths exist; the sole changed prior blob is README; the other 116 remain identical |
| Declared artifact text and syntax | UTF-8 and control-character checks pass; all five JSON artifacts parse; all three new Python sources parse as ASTs without execution |
| Relative file targets | Checked throughout the 17 previously present batch Markdown artifacts; the sole deliberate forward target was this review |
| Preserved extra local files | The same two pre-existing unsubmitted cache files remain outside the declared overlay |

The complete three saved exact-check outputs were read and compared with the report's counts and boundaries. CA records 432 spin atoms, 784 one-step inequalities, 11,712 even-set/two-spin cases including 9,176 coincidence cases, and 1,824 checks of each crossing bound. SC records the two six-cycle laws, 128 spin atoms and 128 FK configurations in total, 72 pair bounds, 72 fourth identities, 512 Cauchy–Binet identities, six trace bounds and three edge failures. GC records its nine finite check categories, including 160 interaction patterns; its embedded script digest matches the actual script. All saved statuses are PASS. Their nonauthor mathematical code reviews remain the respective full review records. AC, PT and the analytic appendices have no artificial numerical checker.

The root-supplied prepublication summary at `/tmp/ising337-batch006-prepublication-check.json` was read and matches the frozen synthesis identities and declared overlay. This reviewer also directly compared the complete cached initial and prepared trees, using every non-tree leaf's path, type, mode and SHA. The initial cache contains 6,774 non-tree leaves; the prepared cache contains 6,998. Their 253 changed, added or deleted leaves contain no path in this unit. All 117 prior own blobs match in both caches, and all five peer intake path/blob entries match the initial cache. Reconstructing the prepared root Git tree object gives exactly `28e529bc35cde5436cef9bc6e55c17230620f098`, the manifest's prepared tree. These are independent checks of the cached preparation evidence, not a fresh network or commit-ancestry audit.

The repository guide has one already recorded transport distinction. The local complete guide is 998 bytes, Git blob `7420ad91d0284bae8b03d6ade14b414c04de92a6`. Removing only its final extra LF in memory gives 997 bytes and remote Git blob `a25aef365903faa0f4faed1f8b6255385620b25d`. The latter is present unchanged in both cached remote trees and is explicitly the **remote** identity in source-006. Root confirmed the existing transport provenance and the complete remote reading. No guide was edited or scheduled for upload. The source record therefore makes no false local-byte equality assertion.

The report preserves the difference between the initial intake commit `4c5ab3950fe35f0e3679c61fe2e936183966ab2c`, the preparation parent `009526ef8b64a2f777a3fdf6db9b485290c2c8dd`, and the later actual publication parent. A future remote advancement must still be reconciled under the manifest's fresh-parent, non-force overlay rule. This review performs no GitHub, forum or other remote write and supplies no final landing/readback receipt. The cache comparison does not freeze concurrent work after preparation.

## 7. Final adoption boundary

The report's strongest original-model claims match their complete nonauthor reviews, and its auxiliary results remain explicitly auxiliary. The new bounded magnetic response still measures an unknown deficit. The quenched spatial spectrum still leaves one-source relative compensation unresolved. The radial and corrected paths have exact finite derivatives and fixed-cylinder endpoints without a controlled macroscopic critical path. The primary contact action still lacks a compatible vanishing Ward variation.

No fixed original exponent and normalization, positive original-Ising non-Gaussian amplitude, full spin-field and Schwartz-moment limit, original OS/clustering conclusion, smooth separated original kernels or complete original Möbius covariance has been silently obtained by synthesis. The continuation states these gaps as new estimates to prove, rather than completed consequences.

**Final disposition: PASS for the frozen synthesis and artifact record identified in Section 1.** The original target remains **OPEN**. The only file written by this reviewer is `msg/batch006-review.md`; no author proof, earlier result, checker, other unit or shared file was modified.
