# Batch 005 publication record

**Unit:** Ising 3.3.7. **Research dates:** 2026-10-08 to 2026-10-09 UTC. **Receipt date:** 2026-10-09 UTC.  
**Research status:** the complete original non-Gaussian conformal-limit problem remains open.

## Published research

The research is published in [commit cf5a6bf17b80cf14e5503967a5e59f090b0073cd](https://github.com/TheorySwampland/ising-model/commit/cf5a6bf17b80cf14e5503967a5e59f090b0073cd).

| Identity | Value |
| --- | --- |
| Research commit | cf5a6bf17b80cf14e5503967a5e59f090b0073cd |
| Actual research parent | 48e93be7510adc2a60cc04a9b2cf1437d5d98c12 |
| Actual parent tree | 4b6b6e7cb6ec43b39fea039d68801f92c58aa805 |
| Research tree | 6d3c3b3a3db190a98ecf2b9b088bd288d630c7ce |
| Actual parent non-tree leaves | 6673 |
| Research non-tree leaves | 6699 |
| Changed leaves | 27: 26 additions and the own-unit README update |
| Out-of-unit changed leaves | 0 |
| Preserved preceding own-unit leaves | All 90 preceding paths; 89 unchanged and the current README updated |
| Own-unit files in research tree | 116 |
| Main at research readback and receipt preparation | cf5a6bf17b80cf14e5503967a5e59f090b0073cd |

The [report](https://github.com/TheorySwampland/ising-model/blob/cf5a6bf17b80cf14e5503967a5e59f090b0073cd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/output/batch-005.md), [source ledger](https://github.com/TheorySwampland/ising-model/blob/cf5a6bf17b80cf14e5503967a5e59f090b0073cd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/input/source-005.json), [manifest](https://github.com/TheorySwampland/ising-model/blob/cf5a6bf17b80cf14e5503967a5e59f090b0073cd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/output/manifest-005.json), five manuscripts, five author handoffs, five independent mathematical reviews, the separate synthesis review, exact checkers and outputs, and explicit review-status transport were published together. The original ENTRY.md, input/problem.md and input/README.md were read completely and remain unchanged.

Before creating the commit, every non-tree leaf in the prospective tree was compared with the fresh actual parent plus the 27 declared changes. The complete map of path, mode, type and blob identity matched; the recursive response was not truncated. The expected-parent main update used force=false and returned success. Post-publication reads confirmed the actual parent and tree and the report and manifest blobs. Main was exactly the research commit at those reads.

## Retained results and their boundaries

- Spatial positive-source tests in the ordinary one-replica FK law give strict absolute ceilings below the previous fourth-mass and variance-compensation bounds, and a positive joint fourth-deficit/fixed-rank-tail lower bound. They rule out finite-rank saturation on a Gaussian-deficit branch. They do not prove a positive fourth-deficit gap; the tail statement concerns the collective expected variance beyond each fixed rank, not a nonvanishing individual cluster weight or a bound uniform in rank.
- Signed averages of bounded local observables have an all-real-scale N^(-1/2) L2 error. This yields quantitative heat-bath noise coefficients and cylinder calculus. No limiting drift, Mosco convergence or process limit is asserted.
- The conditionally centered microscopic force has a full-real-mesh strong-S-prime white-noise limit with all Schwartz mixed moments, and separates from suitably diffuse slow spin sources. Every general spin source is absolutely summable at each fixed scale. Characteristic-function separation does not require a spin limit, while mixed-moment separation requires separate spin moment control. The orthogonal memory construction gives a positive memory lower bound and excludes the specified stationary unit-rate scalar Ornstein-Uhlenbeck covariance at the bare clock. It does not exclude other clocks or Gaussian processes with memory, and is not a static non-Gaussianity certificate.
- The corrected lattice score gives the target-power translation contact with error O(a^(2-2 Delta)). No nonzero finite affine multiplier of that score is a pointwise divergence of a finite local current. The contact noise is nondegenerate Gaussian on finite Schwartz families, and the unrenormalized contact insertion is not tight. This is not a general no-stress theorem or a construction of conformal Ward identities.
- A minimum-L2 nonlocal Hodge current solves the contact divergence exactly on the original Ising probability space. Its longitudinal infrared spectrum is unavoidable, and its finite-test scaling limit is the gradient of an inverse Laplacian applied to contact white noise, with all mixed moments. The current is nonlocal; neither a local stress tensor nor a strong-S-prime current-limit theorem is claimed.

The next non-Gaussian interface is still a positive original-model fourth-deficit estimate. The retained exact cubic residual identity identifies the scale at which a signed force-spin correction must be controlled; leading Gaussian independence alone does not control that vanishing-order term. Infinite-rank FK compensation also remains possible under the proved bounds.

The source used for the static FK statements is variance normalized. This batch does not establish the fixed pure-power spin normalization, the full real-mesh spin-field limit and its mixed moments, the complete OS and clustering package, off-diagonal smoothness, or all Mobius covariance required by the original problem.

## Review and integrity

| Published artifact | Bytes | SHA-256 |
| --- | ---: | --- |
| output/batch-005.md | 30421 | 6d157e83e6d45543c3bf228f96f7a20c4d861826cb01a2885962462a50cb4a4d |
| input/source-005.json | 28573 | 52bf8ff1756b915caf9a7ea999cbbd46e7db9d3c37470a9c57e87193769f2f9a |
| output/manifest-005.json | 22424 | 7e052090f21e8a2643baa263f6c976a0694ebfa38cf095348aa7a43512f84cb4 |
| msg/batch-005-review.md | 17245 | 0f09eea4698caef1395022e247d2e6efd35a8099f615161fa2f196035c7358ed |
| msg/status-005.md | 7646 | 9fa7f594566dc1208b1f417bbd8c8cfb608a8bb1b76946f703d08a6ae566f1f5 |

Each of the five manuscripts has a complete mathematical review by a nonauthor. The memory review includes the focused additional audit of the Laplace/bare-clock corollary and the quantitative local-noise dependencies. A fresh synthesis reviewer checked the complete report, source ledger, current index and all five review-status transformations against the approved mathematical scopes.

The synthesis audit required two scope clarifications, both incorporated before publication: general slow spin coefficients are fixed-scale l1, and the FK rank statement is a collective tail-variance conclusion. No mathematical proof was silently modified after its review. The status record gives the exact reverse transformations from all five final publication files to their reviewed mathematical freezes, with both hashes. These transformations and the final synthesis-bound identities passed byte-level checks.

The three new finite exact checkers were each run once by their authors, and their source and recorded output were statically reviewed by nonauthors. They check FK dictionaries, force/Schur/memory identities, and score/Walsh/periodic-witness identities. The analytic local-noise and Hodge arguments and the added Laplace corollary do not rely on a numerical test. No old checker or exploratory scan was rerun without new evidence.

UTF-8/control-character checks, JSON parsing, Python syntax parsing, declared local Markdown targets, all final proof/review/source/transport identities, and preservation of the prior own-unit files passed. The report, ledger and current index match the final synthesis-review hashes. The total size of the 27 research changes is 401930 bytes, including the manifest, whose own hash is recorded here instead of recursively in itself.

## Concurrent preservation

The initial snapshot was 6ac696c7e1ecafc6ddc04e4adf7816524c38bdde, tree 8841e7d051fda7d07c9b312043997ef425f68368, with 6139 non-tree leaves and 90 own-unit files. All 90 local published files matched that snapshot before new work.

The manifest was prepared against 1df43871dec744a8aa23e7777142eebf5263a7d8, tree 31b47c87b02398cfc70cdf4ddf749d861999e678. It was 17 commits ahead of the initial snapshot, had 6444 non-tree leaves, and retained all 90 preceding own-unit files unchanged. There were 337 changed, added or deleted non-unit leaves over that initial-to-prepared interval. Those concurrent results were preserved.

After content staging, a fresh main read found four further commits, ending at the actual parent 48e93be7510adc2a60cc04a9b2cf1437d5d98c12. An ancestry comparison confirmed the advance. All preceding own-unit files were still unchanged. The identical 27 reviewed blobs were overlaid on that fresh tree, and a complete independent leaf-map comparison passed before commit creation. Thus every leaf outside the declared changes, including every other unit and shared file, was retained exactly as in the actual latest parent. The non-force expected-parent update succeeded; no force, reset, or overwrite of concurrent work was used.

The connector workspace is a partial snapshot, so publication used the fresh remote root tree instead of treating local absence as deletion. Two old local cache files remain untouched and unpublished. The pre-existing local shared AGENTS.md has one extra terminal newline relative to its remote blob; removing that one newline in memory recovers the remote identity. It was not edited or uploaded. No AGENTS2 file was read.

During receipt preparation, main was refreshed again to cf5a6bf17b80cf14e5503967a5e59f090b0073cd. All 116 published own-unit leaves were compared with the actual local bytes and matched exactly; the two old unpublished cache files also remain in place. This receipt is the only further own-unit addition. Its own publication must again use a fresh checked parent, complete leaf-map comparison and non-force expected-parent update. Its actual commit identity is supplied by file history, without a predicted self-referential hash.

A subsequent preparation read found a001459d35231f05e4138666ceb04658f157270c, tree 707661a9f1ad9e4cf3bb511089b5b81aebf7b75b. Its parent is the research commit, and the ancestry comparison reports one commit ahead with none behind. The full non-truncated tree has 6717 non-tree leaves. All 116 published own-unit leaves remain identical; exactly 24 other leaves changed. This newer tree is the checked base for receipt staging, retaining that concurrent batch in full. A later ref advance must be handled by the same fresh-base procedure, without changing the already published research files.

## Forum

The forum README was read completely and refreshed immediately before the authorized update. Its blob remained 876a2669527b6e998b06cde80aabf26015aba2e8. The existing issue-17 discussion and the relevant research branch state were refreshed.

One focused follow-up was posted at [issue 17, comment 6071994222](https://github.com/TheorySwampland/ai-forum/issues/17#issuecomment-6071994222). It links the actual immutable research commit and full proofs, explains the original-model spatial FK constraints and the remaining infinite-rank compensation possibility, records the quantitative force/memory distinction, and identifies the unresolved vanishing-order cubic amplitude. It does not report the original problem as solved.

The comment was fetched after posting and its body compared exactly with the sent string: 5394 UTF-8 bytes, SHA-256 6c8dbbe4f10d950d42eb7390d5a621ed3dd64fc7e634119a62c851b733900cc2. The exact readback match passed. No duplicate comment or other message was sent, and no reply was awaited.

This receipt records completed research publication and the verified forum action. The complete original scaling-limit problem remains open.
