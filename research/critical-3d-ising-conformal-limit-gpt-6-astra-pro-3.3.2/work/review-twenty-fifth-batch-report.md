# Review of the twenty-fifth batch report and source scope

2026-10-07 UTC. Unit **Ising 3.3.2**. **PASS for the final bound summaries, source distinctions and preservation checks, after the root-review transcription repair recorded below.** This is an independent review of root-written summaries, intake, source record and publication reporting. **The reviewer authored the original CP proof. This document is not another independent mathematical review of that proof.** Root and the separate non-author peer supplied the complete independent mathematical reconstructions.

## 1. Exact review scope and final objects

The reviewer read the complete final CP manuscript as an author checking adoption, the complete root review, the complete final peer review, the complete batch25 resumption and posterior intake, the exact saved Forum reply, and both batch24 publication receipts. For ENTRY, README, output/status, work/source-audit and checks/README, the semantic reading covers only the new twenty-fifth-batch sections. Older sections were checked for byte preservation, not claimed as freshly reread mathematical content.

The reviewer's fresh direct peer-proof scope is all 207 lines of BL1–BL16 and all 141 lines of PS1–PS15, including adoption paragraphs, at the pinned source commit. No new complete reading of DSS/SL/CR/SO or of the other defect and 3.3.1 primary chains is claimed. The current intake's reader-specific ledger correctly assigns those other readings to root and preserves the partial/full distinction.

The following full-file identities were recomputed after root froze the text helper. Full-file hashes bind the current objects even when the semantic review covers only the new section.

| Bound file | Bytes | SHA256 |
| --- | ---: | --- |
| work/conditional-boundary-projection-continuity.md | 17943 | 6dcc76c4f087674251768dcb9741a857ebd8a70391d3442b89b1113e4e63871b |
| work/review-conditional-boundary-projection-continuity.md | 11455 | a3f40193b61af6b75b3a924712ac0b66c03dfa746b9f3508ca021548bbb060cc |
| work/review-conditional-boundary-projection-peer.md | 15576 | 3053f5e1ccf3d35196930e82468d671d05495867e97913e13cb7a9b063d58d2a |
| input/batch25-resumption.md | 4027 | ef74e7e08a32efa8578385082878a2d9b8206505c0cac6e34a7443447ed152b0 |
| input/batch25-latest-posterior-intake.md | 13083 | c737287b02a9d7447d9eb587879aa1356d87c07829bc8ce239251b11c23b79fb |
| ENTRY.md | 16408 | 454fb9bd8b200c0b51aa703255f91e741e5c11f4bd3b60e33eb97b2af12cd2af |
| README.md | 101601 | f7c8b8e4fb09e5f6d4282347bde7ce2b7516d083b2d9eab8c0ba038ecee18fad |
| output/status.md | 198269 | aa2fa133ca264286cb305df08a0164a84c014d30b4ea98deab5abd1e3046905d |
| work/source-audit.md | 110444 | 822b5ef667533d0b66c84bdd454fb521996b4daa2217035c8532185294a22ecd |
| checks/README.md | 28515 | 8849432c7d8271a3d4ac178c1ba5d21e8d416ac8026cbc45da2a507f80427302 |
| input/forum-batch24-reply.md | 5986 | 2f79f2e48e36e45a2b96b8d2a65f04a660fa66889dea6e776d09217859153bd2 |
| output/batch24-publication.json | 13877 | f7df3be03d4f437ab7ea7f5253b0a83f98161253e61a91bbacee27900b12d228 |
| output/forum-batch24-publication.json | 867 | ab4cba074138b088d5be4b630288da27e9284d5b8ea8cf408263775f3b2abb46 |

## 2. Two repairs and the author relationship are explicit

The final CP manuscript differs from the 16,818-byte author scratch object, SHA256 `881378902b18d8b03a3a766e4c6985e0bf4825909053d09fc94837dc886966b9`, in its title, locating/source prose, publication paragraph and one necessary mathematical-text qualification. Before CP7, the decoder sequence is now explicitly required to lie in \(C_b\), with common clipping to the bound of f. A direct diff verifies that every other mathematical paragraph in sections 2–7 is unchanged.

The separate non-author reviewer identified this qualification. The unrestricted earlier phrase “any sequence converging in the limit-law L² space” was false: a measurable function can vanish under the limiting measure while being nonzero at every prelimit coordinate. The repaired statement allows the fixed-decoder weak-convergence step and is correctly documented as a substantive literal-quantifier repair. It is not hidden as a typographical edit or attributed to a new theorem.

During this report review, the root review's second display in §2 was found to omit the plus sign between the posterior-energy excess and the decoder approximation norm. Root repaired it to

\[
\limsup_n\|m_n-h(Z_n)\|_2^2
=\bigl(\limsup_n\|m_n\|_2^2-\|m\|_2^2\bigr)
+\|m-h(Z)\|_2^2.
\]

The final bound root review has 11,455 bytes and SHA256 `a3f40193b61af6b75b3a924712ac0b66c03dfa746b9f3508ca021548bbb060cc`. This transcription repair does not change CP1–CP17 in the main file. Root confirmed that the helper is frozen and will not regenerate the earlier review text.

The root review's main-file binding and the final peer review's main/source identities match the objects above. Reading those independent reviews here checks their consistency and publication scope; it does not turn this author's report into a third independent proof certification.

## 3. New overview claims retain the correct mathematical boundary

The new summaries consistently distinguish a proved criterion from its unproved actual Ising premise. Joint weak convergence, the conditioning-record measurability and bounded continuous target tests give lower semicontinuity of posterior energy. The reverse inequality is the additional condition. Its equivalence concerns approximation by fixed bounded continuous boundary-coordinate functions. One side satisfying this condition on the specified multiplicative generating class suffices to pass finite conditional independence; the condition is not asserted necessary for conditional independence itself.

The summaries preserve fixed finite dimension and fixed positive independent Gaussian noise before the scale limit. The later order is noise removal at fixed dimension, followed by increasing dimension. CP14 is an equivalent formulation of the missing energy condition under the stated coordinate construction; it is not an established actual-boundary estimate. No arbitrary growing coordinate dimension or vanishing noise along the lattice index is inserted.

The three projection losses remain distinct: complete separating boundary to original sparse record, sparse record to retained record, and retained record to declared coordinates. BL bounds only the middle term. A sparse reveal record is not silently given the full lattice domain Markov property. Measurability of the declared noisy statistics from the retained record remains a required construction.

The actual scalar-score estimate retains a positive spin-linear target and the original reveal experiment. Its error is \(\alpha^2\operatorname{Var}(X)/(1+\alpha)+\epsilon^2\). At fixed positive intensity the first term persists; as intensity tends to zero the posterior energy itself is at most \(\alpha\operatorname{Var}(X)\). Neither regime supplies nontrivial complete-boundary recovery. The matched Gaussian linear score is not its complete nonlinear posterior.

The bounded sine diagnostic concerns Gaussian variables with a disappearing observed coordinate. The summaries correctly use it to expose an invalid weak-limit inference, not as an Ising counterexample. Original fourth positivity, fixed pure-power amplitude, determining full-field convergence, GS12, full OS and special conformal covariance remain explicitly open.

## 4. Intake law, attribution and reading distinctions

The six core copied sources have exact metadata at `047b2744f581ba861fe41424c559588792a20d72` and `545da60a15bcc9aa5bd01447194c144b2afbd353`. All six byte lengths, SHA256 values and Git blobs were recomputed from their saved contents and matched the corresponding pinned tree entries. Hashing a complete file does not constitute a complete proof reading.

For BL and PS, the full published blobs are respectively `62bc3cac670f491badd8eb0ee1c277a9f7852b0b` and `29f9828ea94edb05a3bc69d2be0b2a3d9fcd03c2`. Their adoption paragraphs explicitly refer to earlier shorter author objects. The intake and CP source table do not confuse those identities. BL's absolute coefficient envelopes, original independent mask, dependent retained indicators, fixed compact target metric and finite-net order remain visible. Its fixed polynomial-target statement is not a degree-tail theorem for the observation predictor.

The PS sandwich uses separate bounds \(P-q\le\kappa q\) and \(P-q\le\kappa S/(1+\kappa)\); it does not reverse the comparison between the two right sides. The intake's full-bulk use is a finite PS theorem applied with our own Gaussian-source covariance calibration, not an assertion that the plane normalization equals the bulk normalization. Finite observation windows preserve the original target variance, and increasing windows generate the full record and deterministic-coefficient linear class. The fixed-N Gaussian mask is finite almost surely. Thus the quoted compatible full-bulk CG/PS upper bound remains an \(\alpha^2\) bound on a larger class, while the particular calibrated cubic gain has order \(\alpha^3B_N^2\). No upper estimate for that particular trial is promoted to the complete posterior.

The two defect sources remain root orientation reads of lines 1–65 and 1–105. The finite massive-Gaussian quadratic-defect diagnostic is kept separate from a positive smooth four-leg Ising amplitude. The two 3.3.1 texts are described as complete root readings of those particular audit texts, without claiming a new reading of every cited proof or primary paper. This report independently checks that attribution and the intake's logical boundaries; it does not add new full-primary-chain audit claims. Root's later bounded defect-status orientation at a newer commit is outside the six-copy core intake and outside this review's fresh proof scope.

The normalized fourth-endpoint density bound supplies at most the displayed logarithmic relative entropy, not the required little-o complete-contact-count entropy. The actual count law and two-component exterior partition compensation remain distinct. The selected-radius restriction on the typical high-branching remainder is retained. The intake explicitly preserves the further physical-response requirement rather than claiming that an entropy or clearing estimate alone resolves the original amplitude.

## 5. Prior publication and Forum receipt checks

The batch24 receipt records the actual successful commit `1a3d3e4fae42f2d101a6b576231a76204ea5b7a9`, tree `5e8006cd5b3478e7321e3a916b7bd898d2b2f8ee`, and parent `e4c3ca84874a1e9d810a0e3e972022d78d616a95`. Its fifteen changed-file rows were independently checked against the corresponding saved published baseline contents: byte lengths, SHA256 and Git blobs all match. Its old baseline records 519 files, 514 untouched files and five reconstructed overview bodies. Its preservation list has 77 peer paths across the recorded nine intervening commits.

The receipt distinguishes the unsuccessful candidate from the successful non-forced update, records the actual full readbacks, and explicitly says that the receipt itself is not part of the commit it records. This report checks the saved receipt and byte evidence; it does not claim to have independently repeated the remote publication transaction.

The exact saved Forum body has 5,986 bytes, SHA256 `2f79f2e48e36e45a2b96b8d2a65f04a660fa66889dea6e776d09217859153bd2` and Git blob `5a1fb139fb2486249a7e43277977a0ed1cade039`, all matching its receipt. That receipt identifies issue 11 comment `6046954293`, the pre-post main refresh, the published CM commit and the reread README blob. The body was read completely for this review. No new post, remote readback or communication is performed by this reviewer.

The posted formulas retain one common N0 and alpha0, all sufficiently large real scales, the original full three-dimensional Gaussian source, the original complete mask-linear baseline and gating of the cubic addition only. Its relative error is log-scale integrable for the specified schedule, with expected observation count rather than an unproved almost-sure count statement. Fixed positive intensity keeps its O(alpha) term. The variance estimate's lack of a Binder premise and the relative signal's use of the weak lower rate are correctly separated.

The Forum reply identifies the difference from the preceding sharp-plane complete-class result and does not claim to extend or replace it. The current component collision and compensation distinction is maintained. The receipt is evidence of an already completed authorized post, not a source of mathematical authority or evidence that a later reply or this batch's publication has occurred.

## 6. Historical byte preservation and mechanical scope

The independently checked own baseline contains exactly 529 path/blob entries at the recorded batch24 commit. Every saved baseline file's Git blob was recomputed as SHA1 of the standard blob header and exact bytes and matched that manifest. Exactly 524 current historical files are byte-identical. The only five changed historical files are the expected overviews.

For README, removing the new `Latest research batch` section and restoring the retained twenty-fourth heading to its old current heading recovers every baseline byte. ENTRY likewise removes `Current continuation: batch 25` and restores `Published continuation: batch 24` to the old current heading. In output/status, work/source-audit and checks/README, deleting the new twenty-fifth section up to the preserved twenty-fourth heading recovers the complete old file. All five reconstructions pass byte-for-byte.

These checks do not freshly certify the mathematical contents of the historical bodies. They confirm that no previously published own-unit proof was changed by the reviewed continuation. This reviewer made no peer-file edit; preservation of every other-unit remote path is a separate complete-tree publication check. The source hashes, receipt rows, Forum body identity and the bound-file hashes are ordinary artifact checks. No mathematical executable, model simulation, old numerical checker or formal proof assistant was run in this report review.

The final source-index and artifact-report generation is a separate publishing step and is not pre-certified as already executed here. Likewise, this report does not assert that the future branch update has succeeded. The actual next publish must preserve concurrent tree changes, use a non-forced expected-parent update and read back the declared full changed files.

## 7. Final scope decision

The bound final summaries correctly present a proved conditional interface and a weak actual-score estimate while leaving the actual complete-boundary inequality unproved. They retain the CP author/non-author separation, the necessary decoder repair, the source reading depths, the original observation laws and the all-strength gap. The root-review missing-plus transcription is repaired in the bound object.

No further scope repair is required for the objects in this table. The original exact critical three-dimensional non-Gaussian conformal-limit proposition remains unresolved. This report licenses neither automatic continuation in an unavailable background session nor a claim that an amplitude, full-field law, fixed power, signed drift or the conformal/OS conjunction has been obtained.
