# Batch 12: independent replay of the two frozen exact checkers

Reviewer: source branch. Replay started 2026-10-06 at 16:47:36 UTC.

## Scope and result

The entire source-parity checker and the entire CJN partition checker were read. Each unchanged checker was then executed exactly once in the new directory

    /workspace/scratch/721cd34a7607/batch12-source-exact-replay/

Both executions exited with code 0. The source checker has three fixed fixtures; the law checker has four fixed fixtures. No fixture, parameter range, or scan was added. Every original report entry and every replayed report entry was read through the complete parsed comparison output. Each fixture key, input field, exact value, and ordered record list agrees. The two replayed report files are also byte-for-byte identical to their originals.

Before and after execution, SHA256 checks confirmed that both original scripts, both original reports, and the frozen TA1–TA44 proof were unchanged. The source script writes its report relative to its working directory, so its replay report was created in the new directory. The law script writes to stdout, which was redirected into that same new directory. Neither original report was overwritten.

This record verifies execution and exact finite enumeration. The mathematical interpretation and source-hypothesis audit remain in their respective proof and independent-review files. No infinite-volume inference is made from these fixtures.

## Commands

All commands below used the new replay directory as their working directory:

    uv run /workspace/scratch/721cd34a7607/batch12-source-vacuum-parity-check.py > batch12-source-vacuum-parity-check-stdout.json
    uv run /workspace/scratch/721cd34a7607/batch12-law-cjn-partition-explore.py > batch12-law-cjn-partition-explore-report.jsonl
    uv run compare-replay.py

The third command parses both original and replay reports, checks every complete record in order, records equality of every top-level fixture field, checks byte equality, and verifies the input hashes. Its complete output is preserved as comparison-report.json. The comparison script is preserved alongside it. It does not enumerate any additional graph or current configuration.

## Source-parity fixtures

The graph has edges, in order, (0,1), (1,2), (2,3), (3,4), (4,0). The recorded root is 0 and the neighboring endpoint is 1. The source boundary is obtained by toggling root 0 and every ordered port occurrence; repeated labels therefore remain occurrences while their parity cancels as required.

The checker integrates the complete integer-current law through parity-sector weights and the exact probability t_e² that an edge is present in the union when both individual currents have even parity there. It uses exact fractions throughout, with no current-count cutoff. The two negative fixtures use t = (1/2,1/2,1/10,1/2,1/10). The uniform fixture uses t_e = 3/5 on every edge.

| Fixture | Ordered ports | g | E K | E M | Deletion gain Γ | Augmentation gain α |
|---|---|---|---|---|---|---|
| negative_cycle | (2,3,4) | 134/267 | 2603/2403 | 50/2403 | 17/2403 | 67/2403 |
| negative_cycle_repeated_root_labels | (0,0,2,3,4) | 134/267 | 7409/2403 | 50/2403 | 17/2403 | 67/2403 |
| uniform_cycle | (2,3,4) | 285/421 | 871/421 | 72/421 | 3456/39995 | 10296/39995 |

| Fixture | Vacuum-parity covariance | Total rooted-connection covariance |
|---|---|---|
| negative_cycle | 2303/641601 > 0 | −95150/5774409 < 0 |
| negative_cycle_repeated_root_labels | 2303/641601 > 0 | −95150/5774409 < 0 |
| uniform_cycle | 63504/886205 > 0 | 30888/177241 > 0 |

For every fixture the script asserts total probability 1 for both laws, the correct vacuum-score mean g, every component-deletion ratio in [0,1], and the exact identities

    α = E M + Γ,
    Cov(Ψ⁰_e,K) = g α − t_e E M = (g−t_e) E M + g Γ ≥ 0.

It also asserts the exact negative rooted-connection covariance in each negative fixture. Adding the two root occurrences increases E K by exactly 2 and leaves the displayed response quantities unchanged. The replay's status is passed; its embedded script hash equals the original script's hash. All ten recorded fields match separately in each of the three fixtures.

## CJN partition fixtures

These are complete finite color enumerations for the unchanged prescribed edge lists and prescribed separation restrictions. Each edge receives one of three colors; the checker retains exactly the boundary and connectivity conditions implemented in the frozen script. A one-block record contributes +1 and a two-block record contributes −1. The sum is R.

For the first case the ordered edges are (u,v), (u,v), (u,j2), (u,j3), (v,j4), with restrictions (0,2) and (1,3). For the next two cases the ordered edges are (u,a), (a,v), (u,b), (b,v), (u,j2), (u,j3), (v,j4). The restricted case uses (0,4) and (2,5); the other has no restrictions. The fourth case has edges (u,j2), (u,j3), (v,j4), with restriction (0,2). Indices are zero based, and each restriction requires the indicated two edge colors to differ.

| Fixture | Number of retained records | R | Exact retained color vectors and signs |
|---|---:|---:|---|
| paper_remark_3 | 1 | +1 | (2,2,0,0,0): +1 |
| subdivided | 1 | +1 | (2,2,2,2,0,0,0): +1 |
| subdivided_no_restriction | 4 | −2 | (2,2,2,2,0,0,0): +1; (0,0,0,0,0,1,1): −1; (0,0,0,0,1,0,1): −1; (0,0,0,0,0,0,1): −1 |
| H2_sector_a | 2 | −2 | (0,1,1): −1; (0,0,1): −1 |

The one-block selected set is {j2,j3,j4,u}. The three two-block selected sets in the unrestricted subdivided case are respectively {j3,j4}, {j2,j4}, and {j4,u}. The fourth case retains {j3,j4} and {j4,u}. These selected sets, block counts, edge lists, restrictions, colors, signs, and sums all agree exactly with the original report, in the original order. All five top-level recorded fields match separately in each of the four fixtures. In particular, the restricted subdivided fixture retains the single positive contribution, while removing its restrictions restores the three negative contributions and gives R = −2.

## Hashes and preserved outputs

All hashes below are SHA256. Original and replay report bytes and hashes agree exactly.

| Artifact | Bytes | SHA256 |
|---|---:|---|
| original source checker | 5455 | 9a2a6fce4672058acca69647fc6c63e03bd2b6e965077af46ab03fab48103f7b |
| original and replay source report | 1837 | 25f56fbf9d44aa506a52fdc3e3e358bacc11d2bfb2f691fdf2bb95a4101052b3 |
| original law checker | 2152 | fac0bbdcc49d568cdf8a81f5207dfae1c03782bf8ae1cc885e76a1774e3da68b |
| original and replay law report | 1222 | 24a38c742a1aa86298b2621345ecd9e7bf074be3e39bef22745086b4341a9a00 |
| frozen TA1–TA44 proof, unchanged | 25207 | b7441204678109c89e16fb3fc1eefd6718aa21417e8e435c4597ecddc318102c |
| compare-replay.py | 4404 | 70b8e84e760f14577d47057af07243eb303f5292b8f3773dbd482712e1115d80 |
| comparison-report.json | 13422 | baf417093e5c2d506c6acb856d0b8937c949ee6bc1b5aeb351b17db96be546eb |
| input-hashes-before.json | 1212 | a44f8ec2d91da7c1ef12d0d4da532162e5c1d6d98a618539a1779c81b6a6e2f1 |
| source checker stdout | 109 | 0f39441112f1a640b6304785da2e0406193cbb99a24a0f87f338546106ddfd25 |

The complete comparison report has status passed. Every input-preservation flag, report byte-equality flag, parsed-object equality flag, fixture-count flag, ordered-record equality flag, source-metadata equality flag, and source embedded-script-hash flag is true. Every per-fixture unequal-fields list is empty. No further execution or test was needed after this comparison.
