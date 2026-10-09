# TC v2 domain clarification: supplement to the frozen complete nonauthor review

Reviewer: audit_response, Ising 3.3.4, 2026-10-09 UTC. **PASS: the frozen TC v2 resolves the explicit domain correction, with no further required change.** This is a bounded revision supplement to the existing complete TC review. It does not provide an additional whole-manuscript independent-review vote. The original main, original ledger and original complete review remain unchanged.

## 1. Why the domain needs to be explicit

Root identified that the generic deterministic upper bound b_*(R) in TC §2 should explicitly satisfy 0<b_*(R)≤1, consistently with the actual choices 1 and TC6 already used throughout the proof. This has two separate roles.

First, if the counted target sector is empty, merely saying that b_* bounds b₀ on that sector imposes no restriction on b_*. A negative choice then makes a displayed linear upper budget negative while its actual nonnegative occupation is zero. Positivity makes the theorem cover empty masks without this vacuous-domain exception. On a nonempty sector, b₀>0 already forces b_*>0.

Second, the uniform coefficient comparison in TC11 uses c≤3 and b_*≤1:

\[
K_R=\max\{K_t,cMb_*\}\le\max\{4t^{-3},3M\}=K^\star.
\]

An arbitrary upper bound larger than one still bounds b₀ but does not by itself imply this displayed K_R comparison. Since every original two-point correlation is at most one, clipping a positive upper bound at one is always available. The revised formulation imposes this harmless normalization explicitly rather than relying on an unstated choice. This is a clarification of the quantified theorem domain, not merely a typographical repair.

My earlier complete TC review checked the valid actual choices b_*=1 and TC6 and reconstructed the weighted Hellinger, linear clock and union mechanisms. It did not separately flag these two generic-domain edges. This supplement records that omission candidly; the old PASS string is preserved rather than silently rewritten to suggest it had already reported this correction. Root's earlier formation contribution to TC's query-window extension remains disclosed. I did not contribute that extension, and this revision checking remains nonauthor work.

## 2. Mathematical effect and limits of the correction

I freshly reread the relevant complete passages around TC5–6, TC7–9 and TC11–13. They retain the same original μ, target-indexed P, genuine Q₁ and P₂, same nominal history, same first-exit stop and same nonnegative masks. No actual source distribution, response factor or probability law changes.

The local target-complement relation r₁r₂=1 and kernel interchange give the weighted comparison √(r₁/b₀)h₁²≤cMb₀√(r₂/b₀)h₂² on the retained likelihood sector. With the explicit positive normalized bound, this is at most cMb_* times the second-colour cost. The complete HG budget gives TC5≤2cMb_*l, including an empty sector. The domain change adds no assumption of positive frequency or a nonempty target class.

The direct linear estimates in TC8–9 keep J≤r₁<cMb_*. The whole-component source difference fixes at most two ordered targets per generating prefix. At a difference origin wxwy≤wz; in a Euclidean window |z|≤LR, wxwy≤exp(L²/2)wz. All surviving target masks lie in the same prospective-clock set, whose summed increments are at most sλ. Thus the coefficients 2cMb_*sλ/V and 2cMb_*exp(L²/2)sλ/V are unchanged. The all-real Gaussian comparison λ/V≤e³R⁻³ is unaffected. These sparsity claims still do not extend to the entire union of one-vertex projected certificates.

For the Hellinger union, HG matching, EA endpoint complement and TC are each charged pointwise to one second-colour chain. The once-counted union uses the maximum coefficient K_R, not the sum of separate full budgets. The new explicit upper domain justifies the same K^star in TC11–13. The same-H premise, 0<δ≤1/2 branch, macro-mark and prospective-clock localization, coefficient 9M+2K^star and final ordinary t⁻²δ subtraction are unchanged. Nothing introduces a uniform macro-retained witness or pays the arbitrary-order remote-common-origin linear occupation.

The exact choices b_*=1 and b_*=min(1,A_IR/(1+εR)) satisfy the new domain. All already derived fixed-source and macroscopic applications therefore retain their original mathematical meaning. No current-current comparison, finite fixture, counterexample or scaling theorem changes. The full non-Gaussian conformal-limit goal remains open.

## 3. Preserved complete-review object and execution boundary

The earlier complete review is `review-next-batch-target-complement-clock-v1.md`, 26,614 bytes / 170 LF / 0 CR, Git blob `de80c2f5481dd90e53e9d7079afba6197d1cdaec`, SHA256 `7f9f4715ed481f4e2417edc91547b16e89f5cd86dacce3541e7c9a7b60c9a174`. Its complete-main reading and precise upstream source scopes remain those reported there; this bounded supplement does not repeat or inflate them. Original TC v1 is 23,610 bytes / 251 LF / 0 CR, blob `b63dcbb55566a54c704c54dbbc7f0b145ddadd14`, SHA256 `3b11f1ad48b27ac1af6a04a88085428eea31441d7da5ee88687aaca6ebda20a7`.

No mathematical program, simulation, finite enumeration, symbolic test or checker replay was performed for this supplement. File identity and exact-diff checks use `uv run --no-project python` only as provenance operations. No repository or frozen author/review file was edited. The final supplement below binds the new author main, revision record and ledger and records the actual reversible difference.

## 4. Final author objects, actual version reading and independent byte check

| Object | Bytes / LF / CR | Git blob | SHA256 |
|---|---:|---|---|
| next-batch-target-complement-clock-v2.md | 23616 / 251 / 0 | e5820c34fc4fc4f50eab9056f426e81c62d638fc | ed7883d6946ffce5532960f76a45f29642fdb9e82c7c84c8c4ce38067a057528 |
| next-batch-target-complement-clock-v2-revisions.json | 1614 / 33 / 0 | 480bb0d4d11f4e3370b141bf543f0217383490c2 | bbe443158356d322ae6a1844d4e040c810ed54a762afc1ab23cccf14cd7151f3 |
| next-batch-target-complement-clock-v2-sources.json | 14544 / 274 / 0 | 55fd5852fc245ab6d6db61698d39f41ba5076e06 | 87edf54e2371032f5996eaee4ff9002dc5ca9d7409140c9524e19c2e6f191deb |
| preserved next-batch-target-complement-clock-v1-sources.json | 13569 / 250 / 0 | ea5988100504ebcfba94e5f85c40774a5b9e1b41 | b13ef9b3030e80d0057feb8554c958adbe5f02ae89d5f41907f50cb33d3e5132 |

All paths in this table are directly under `/workspace/scratch/8e5a123ef71e/`. I read the complete 33-LF revision record, exhaustive main and ledger diffs, and the corrected main LF43–64. This supplements the earlier complete 251-LF main and 250-LF ledger reading. I did not perform or claim a second fresh full reading of all the unchanged v2 lines. The exact difference supplies complete coverage of the revision; unchanged mathematical text retains the prior full-review scope.

At LF49 the single string `If a deterministic \(b_*(R)\) bounds` becomes `If a deterministic \(0<b_*(R)\le1\) bounds`. There are exactly six additional ASCII bytes and no other main-file change. The replacement occurs once. I independently checked both directions: replacing the old string yields the complete v2 bytes, and reversing it recovers every original v1 byte. LF stays 251 and CR stays zero. The `diff` status 1 reports this expected difference and is not a failed mathematical test.

The v2 ledger retains exactly the same 17 source entries as the complete original ledger, in the same order with the same field values. Its only other changes bind the new manuscript/status and append the preserved v1, original ledger and version-record identities. I independently recomputed and checked all displayed identity fields for the two main versions, both ledgers, the version record and the old complete review. The old complete review still has precisely the identity recorded in §3. This is not a new peer-source retrieval or a claim of any subsequent publication.

The version record correctly assigns the domain issue to root's integration discovery, the minimal edit to the original author, and this supplement to the original nonauthor reviewer. It preserves root's earlier substantive TC formation role, so root's finding is not counted as a full independent TC review. The author reports zero new mathematical executions, and this reviewer likewise executed zero mathematical programs. All preserved freezes remain untouched.

**Final scope:** adopt TC v2 together with the frozen complete v1 review and this precise domain supplement. The bounds, actual-law interpretation, finite-prefix example limitations and open critical obligations are unchanged. There is no new independent review count and no implied solution of the original scaling-limit problem.
