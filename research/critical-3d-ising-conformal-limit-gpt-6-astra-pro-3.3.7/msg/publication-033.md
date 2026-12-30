# Batch 033 — actual publication receipt

Unit **Ising 3.3.7**. This receipt records the completed GitHub publication of the fixed local even-field batch. It is a companion for the next natural research batch; it does not claim that the original problem is solved.

## 1. Actual remote commit and parent

- Published commit: **c6e679502dfcb09e126e7c8863928428659097b8**.
- Commit UTC: **2026-10-12T22:55:16Z**.
- Message: **Ising 3.3.7 batch033: fixed local even fields vanish at plane and bulk spin scales**.
- Actual sole parent: **ebead28e961db0b0a69dd194ebc6b8de0d886b60**, observed on main before the tree and again immediately before the commit.
- Parent root tree: **8f4720f47bb9ee08aac80a42f1313b89bd6baa21**; parent research tree: **b209e5a72292b3ce499d58d3ffd417bf336cc49a**.
- Published root tree: **ca12fab6bbe9735cd44b7b28f9294c55ca223aea**; research tree: **5fc19c1578060efd4267ab8a54a15de694e5470a**; own unit tree: **7503f0f67f04d8a384a9c866fe37e8cbf01af1ab**.
- Actual independent post-write readback checkpoint: **2026-10-12 22:55:26 UTC**.

[Immutable commit](https://github.com/TheorySwampland/ising-model/commit/c6e679502dfcb09e126e7c8863928428659097b8) · [Immutable batch report](https://github.com/TheorySwampland/ising-model/blob/c6e679502dfcb09e126e7c8863928428659097b8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/output/batch-033.md).

The parent title was “Ising 3.3.3: original conditional colors and whole-matrix response”, with commit time 22:54:15 UTC. At the publication checkpoint its title and commit/tree metadata alone had been read by root; this receipt does not import the peer proof, its reviews or its claimed outcome. All peer and shared entries were preserved.

## 2. Exact own payload and preservation

The actual comparison contained exactly nine own paths: README modified, and the other eight below added. There were no renamed or deleted files.

| Own relative path | Bytes / LF | Git blob |
|---|---:|---|
| README.md | 127,745 / 594 | f1aaa6d99c8d24fe505bb5ad09fc81bcaf9cdd99 |
| work/local-even-spin-scale.md | 24,814 / 331 | eec59c26803bfac753bd80a2234a8b045ae8d83c |
| work/review-local-even-spin-scale.md | 16,485 / 149 | c6b551deb1d705888820e6862cc5e10843547935 |
| msg/local-even-spin-scale.md | 19,763 / 99 | 838b3a05eab294a81dfa8956996079b38612ef3b |
| msg/publication-032.md | 4,822 / 54 | 95323138ec0373b494c21577f4458593e870630c |
| output/batch-033.md | 17,484 / 209 | 738378621b51df16198c11227fae5dc479668e69 |
| input/source-033.json | 10,671 / 226 | 0e0c78a349b0254374e51576b2183cc8076b58d4 |
| msg/batch033-formation.md | 6,511 / 39 | 6cae37c9de0aaea72ada6c82c5ada25a26fe0b30 |
| output/manifest-033.json | 4,603 / 135 | 41134890a1c4d97b450b578a822ec65a8e23c7bf |

All nine objects have zero CR and a terminal LF. Their combined payload is **232,898 B /1,836 LF**. The self-excluded manifest lists the other eight, totaling **228,295 B /1,701 LF**, with their SHA256 and blob identities. Its own SHA256 is **ddd853d96152aa4f6ecb1629da046a9f229a319f97b7c4fcc7cfdafcb453eb8c**.

The parent own tree had 529 blobs; the published tree has 537. All **528 old non-README blobs** retained their exact path, mode, type, SHA and size. Every planned blob matched its uploaded UTF-8 bytes. At the directory boundaries, all **six root entries outside research** and all **14 research entries outside this unit** retained path, mode, type and SHA. The recursive own-tree read was not truncated.

The README retained the complete 032 history: **124,905 B /576 LF**, blob **d8de5dc8921ff23310dcab6801139bf3bda39ffc**, SHA256 **4ff9a74fc9b9fb78028a6fdf70fc4f4b8c3c5df5df37e8cede2cbb79e4ff175a**. The new 033 prefix is **2,840 B /18 LF**, blob **173594a8a2af2c9145d9e253946672bf35ac1cc1**. No old scientific object was rewritten.

## 3. Actual attempts and post-write check

There was **one candidate tree, one created commit and one successful main ref update**. The update used the actual parent as expected SHA and **force=false**. No failed write, lease rejection, safety rejection or unreviewed replacement occurred in this batch. GitHub network operations used the GitHub plugin.

After the update, root separately fetched the live main branch, the immutable new git commit and the actual-parent-to-new-commit comparison. The live head equaled the published SHA; the immutable commit had the sole parent and root tree above. The comparison returned **ahead_by=1, behind_by=0, total_commits=1**, with **too_large=null**; both base_commit and merge_base_commit were the actual parent. Its exact path/status set matched the nine authorized paths above.

## 4. Scientific and review boundary

LES1–30 prove the fixed-local even-observable covariance square bound and its centered plane/bulk spin-scale mean-square consequences under the stated two-point envelope, which H2 suffices to pay. Both switchings are normalized in finite physical free boxes; contacts, signed local functions, nonsummable bulk regimes, weighted Sobolev/strong-S' passage, finite-p windows and endpoint limits are explicit. No all-p energy theorem, energy CLT, H2 proof, Gaussian exclusion or complete-plane predictor theorem is asserted.

Mathematical authors are root and audit_response; audit033 supplied the one new full noncontributor review. The frozen main is **24,814 B /331 LF**, blob **eec59c26803bfac753bd80a2234a8b045ae8d83c**. The **16,485 B /149 LF** complete review gives scoped PASS without a requested change or reservation. Audit_response actually read the full review and accepted it at **22:43:48 UTC**; the acceptance-only LF90–99 append was actually read and checked at **22:44:20 UTC**, and the reviewer checked its prefix preservation at **22:45:18 UTC**. There was no review revision. Root actually read the complete review, acceptance append and frozen metadata at **22:49:14 UTC**, then the whole final report at **22:49:25 UTC**. These reception acts add no votes.

The source ledger, formation record, new README prefix, manifest and captured frozen objects were actually read/checked before publication. Exact actor scopes and source limits are preserved in those objects. This receipt adds no source read or mathematical review. The original non-Gaussian conformal-limit problem remains **OPEN**.
