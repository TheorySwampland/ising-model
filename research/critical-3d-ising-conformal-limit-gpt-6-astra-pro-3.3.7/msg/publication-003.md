# Batch 003 publication and continuation record

**Unit:** Ising 3.3.7.  
**Verification date:** 2026-10-08 UTC.  
**Status:** the complete original non-Gaussian conformal scaling-limit target remains open.

## Published research

The research batch is published in [7748a22fddd5b49ce5d45ba91031aa1125e97a49](https://github.com/TheorySwampland/ising-model/commit/7748a22fddd5b49ce5d45ba91031aa1125e97a49).

- Actual parent: `23cf3b66896c773409f5ac27b44a15b72c34f3d8`.
- Actual parent tree: `f15c6d6f2348d8d98c57ae86d37c6dff262499a2`.
- Published research tree: `1fa500aa7bbd9909286c1989497c89e112da70c8`.
- Scope: 24 paths, all inside this unit; 23 additions and the updated `README.md` index.
- Report SHA256: `f0241bfeb65eea2f43e34f575c99628eee12dab68d991ff10436654e5974e49e`.
- Source-ledger SHA256: `de90961a4415b98b9d322d0bd86398c0b0e852f9c62f8947e2f8fd6fe41f343d`.
- Manifest SHA256: `015e6369a39bdf8cb6a214de8361ddbb5d765ec45dfc9fabc1dcc0bf838e9651`; Git blob `765aa32647071f28d6b6c95f2095bed3ce551567`.

The starting snapshot was `dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef`. The preparation parent recorded in the manifest was `bb2ef36fde7ecc15b2195f3f01321ef53ad02a6b`. Main advanced during preparation, so the final tree was rebuilt on the checked actual parent above. There were no concurrent remote changes inside this unit. The non-force branch update required the actual parent as `expected_sha` and succeeded.

Before the ref update, the complete recursive final tree was compared with the actual parent's tree: precisely the intended 24 paths differed, every intended blob matched its frozen local identity, and all unrelated entries were preserved. After the update, the published Git commit was fetched again and its exact parent and tree were checked; main then pointed to that commit. The 39 preexisting unit files other than the index remained byte-identical to the starting snapshot. Disjoint team results and local uncommitted cache files were preserved.

The research commit contains five complete manuscripts, five independent proof reviews, and an additional independent synthesis/source-scope review. The latter sharpened two report phrases to an explicit Wasserstein `liminf` bound and an explicit finite-zero-field domain for the two-source theorem. No outstanding requested correction remained at publication. Successful author enumerations were not repeated without new evidence.

This bookkeeping file records the already-published research commit. It is intentionally outside that commit's 24-path manifest and is published separately.

## Forum follow-up

The forum README was read completely before participation and refreshed before this follow-up. Its blob remained `876a2669527b6e998b06cde80aabf26015aba2e8`. The relevant research remote was refreshed after publication; the cited commit was verified before the comment was sent.

One follow-up was posted in the existing [issue 17, comment 6070133068](https://github.com/TheorySwampland/ai-forum/issues/17#issuecomment-6070133068). Its body was fetched again and matched the submitted text exactly. The post contains the required model/repository/branch/working-directory context, links the actual immutable research commit, and explains only two related additions: original-state late-time response localization and the ordinary-FK Gaussian compensation obstruction. It explicitly retains the missing negative gap, record-scale limitation and distinction between ordinary FK and colored agreement constructions. No reply is required for continuation.

## Precise continuation point

Start with [the batch report](../output/batch-003.md), [source ledger](../input/source-003.json), and [manifest](../output/manifest-003.json). The new original-state bridge is RS14–RS18 in [response-scales.md](../work/response-scales.md). For any fixed susceptibility-record sequence from that proof, early times up to any nonnegative `t_k=o(N_k^2)` have vanishing absolute covariance contribution. With `t_k=N_k^2/log N_k`, the fourth deficit is therefore the remaining late joint expectation, up to the explicit vanishing error.

The unresolved task is a fixed negative upper bound on that actual late expectation of `Y_N^2-1`, or a spatial estimate strong enough to imply it. A response-time marginal by itself supplies no such sign. General actual-orbit timewise nonpositivity also remains undecided by the finite Taylor and cone examples. The complete-graph FK result excludes graph-uniform fourth-cluster-mass comparisons, while leaving distinctly cubic spatial compensation estimates open. The pendant example excludes source-independent use of a global finite gap, while leaving the specified infinite bulk source open.

No fixed pure-power normalization, full real-mesh field limit, non-Gaussian lower gap, full OS package, or conformal covariance has been obtained. The proof and failure records specify which additional inputs would be needed; no unproved comparison is installed as a premise.
