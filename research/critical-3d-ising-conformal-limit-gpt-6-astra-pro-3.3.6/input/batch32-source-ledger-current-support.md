# Source and formation ledger: current-support native-kernel obstruction

**Unit:** Ising 3.3.6. **Reader/developer:** `/root/native_covariance_development`. **Date:** 2026-10-12 UTC. **Scope:** the separate complete manuscript `current-support-native-kernel-obstruction.md`, equations HC1–27. This is an author-side formation and reading record, not an independent review. The frozen NQ work and its review are separate.

## 1. Canonical primary source

Ulrik Thinggaard Hansen, Jianping Jiang and Frederik Ravn Klausen, *A General Coupling for Ising Models and Beyond*, **arXiv:2506.10765v2**, canonical versioned HTML [https://arxiv.org/html/2506.10765v2](https://arxiv.org/html/2506.10765v2). The retrieved HTML header at renderer LF46 identifies version 2 and **05 Aug 2026**; LF47–49 give the title and authors. The source renderer reported **951 total lines**. The line numbers below are the web reader's HTML renderer coordinates, not PDF pages, source-TeX line numbers or local-file LF counts.

The operative primary items are the complete Proposition 3(a,b), its complete Appendix B.2 proof, and the finite definitions and Appendix A identities used by that proof. Theorem 1 and its proof were also read completely. The source primarily states the coupling for traced currents. The present manuscript credits that coupling and gives a separate elementary multiplicity-current proof with the normalized spin partition. No new-coupling novelty is claimed.

## 2. Exact primary reading scope

All ranges in the following table were returned and read; requests that did not produce their intended anchor are identified in Section 3. Overlapping output windows were used to cover complete statements and proofs, rather than treating a requested line as proof of what was returned.

| Primary item actually read | Inclusive renderer range | Completeness and use |
|---|---:|---|
| Version, title, authors and introductory material | LF46–65 | Versioned bibliographic identification; context. |
| Theorem 1 | LF66–82 | Complete statement, all four parts. |
| Proof of Theorem 1 | LF114–128 | Complete proof. |
| Finite Ising and current definitions, support convention and parameter notation | LF136–182 | Complete finite setup through the notation paragraph; distinguishes original-strength current supports from their multiplicities. |
| Proposition 3(a,b) | LF188–203 | Complete statement, including both marginals and both conditional laws. Operative source for the coupling attribution. |
| Discussion immediately after Proposition 3 | LF204–209 | Read as context; its percolation comments and separate counterexample assertions are not used as proofs here. |
| Proposition A.25 and Proof A.26 | LF499–510 | Complete statement and proof. |
| Lemma A.27 and Proof A.28 | LF513–535 | Complete statement and proof. |
| Consequence labeled equation (19) | LF536–538 | Read completely. |
| Lemma A.29 and Proof A.30 | LF543–558 | Complete statement and proof. |
| Conditional-measure simplifications in B.0.1 | LF587–602 | Complete subsection. |
| Appendix B.2, proof of Proposition 3 | LF612–625 | Complete proof, through the final displayed current marginal before B.3 starts at LF626. |

The complete union of returned, read HTML windows is **LF0–269 and LF415–640**. Additional material inside those windows was read as surrounding context; it is not adopted as a mathematical input to HC1–27. **LF270–414 and LF641–950 were not read in this task.** There is no full-paper reading claim. No PDF was downloaded, hashed or page-rendered, and no source-TeX package was fetched. There is no claim of an arXiv HTML byte hash: the canonical versioned locator and exact observed renderer ranges are the source binding.

## 3. Retrieval audit

The first round was made before the substantive checkpoint; the second round reconfirmed the operative source details during preparation of the full manuscript. All successful windows below belong to the same versioned canonical HTML page.

| Round | Requested entry or approximate starting line | Actual returned inclusive renderer window |
|---|---|---:|
| Initial | Open canonical HTML | LF0–160 |
| Initial | Open near LF158 | LF143–185 |
| Initial | Open near LF433 | LF415–459 |
| Initial | Open near LF512 | LF493–562 |
| Initial | Proposition 3 anchor click | LF0–162; anchor did not land at the proposition, so a later direct line request supplied it |
| Initial | Open near LF186 | LF181–209 |
| Initial | Open near LF575 | LF560–615 |
| Initial | Open near LF610 | LF587–640 |
| Initial | Open near LF450 | LF421–507 |
| Initial | Open near LF210 | LF188–269 |
| Full-manuscript check | Open near LF136 | LF122–185 |
| Full-manuscript check | Open near LF188 | LF168–232 |
| Full-manuscript check | Open near LF499 | LF489–544 |
| Full-manuscript check | Open near LF543 | LF520–581 |
| Full-manuscript check | Open near LF612 | LF590–640 |
| Full-manuscript check | Open near LF46 | LF0–94 |
| Full-manuscript check | Open near LF110 | LF95–160 |

An initial abstract-page request returned title/metadata, and an Appendix B.2 anchor click returned only a title. Neither is counted as a full abstract or proof read. The direct HTML ranges above supplied the needed proof. Root's prior abstract reading was a lead; it is not substituted for this agent's statement-and-proof reading. All full-manuscript source checks were completed by **2026-10-12 15:38:42 UTC**, the tool-clock observation immediately after the last two source reads.

## 4. Normalization and applicability checks

The source's finite statement uses a connected graph with positive strengths. HC1–11 instead prove their stated finite result directly and therefore also cover disconnected graphs and zero strengths whenever the sourced partition is positive. The explicit obstruction uses a connected `K4` with all six original strengths finite and strictly positive, so it lies inside the source's original finite setting.

The source spin partition is the unnormalized sum over spins. HC1 uses the sum divided by `2^|V|`; the factors in HC3, HC9 and HC10 were derived directly. The support law denoted by the source's bold current symbol discards positive multiplicities. HC5–11 first retain integer multiplicities and then trace them. The displayed `a,b,t` in HC15 are `tanh(2J_e)`, whereas the two constituent original currents have strengths `J_e`. These distinctions were retained in the positive-probability witnesses HC17 and the native integration HC18–20.

Only the source specialization with first source set empty is used. HC9–11 give the exact tilt `K_T rho/g_T`; HC12 defines the same component-color function for both current laws, and HC13 then follows by conditional expectation. The additional support monotonicity that HC27 would require is not stated as a consequence of HJK. Its failure is the new development result of this manuscript.

## 5. Developer-side formation record

| Input or contribution | Origin and treatment |
|---|---|
| HJK current-coupling lead | Supplied by `/root` after its abstract reading. This agent subsequently performed the primary statement-and-proof reading above. |
| Direct original-overlap identity and native-strength convention | Earlier shared Ising 3.3.6 development; rederived from the two-replica change of variables in HC1–4, so the new theorem does not depend on an earlier unpublished proof. |
| Current multiplicity normalization and parity-splitting proof | Recalculated by `/root/native_covariance_development` in this task. The traced coupling is credited to HJK. |
| Sourced expectation difference HC13 | Developed by this agent from the normalized sourced coupling; an identity, not a covariance sign theorem. |
| Exact `K4` support obstruction and parameter family | Hand analytic development by this agent, first recorded in `checkpoint-01.md`; extended to HC15–27 in the complete manuscript. |
| Root's scope instructions | Preserve the two positive-probability supports and original/native strength distinction; retain the general covariance sign as open; place this work in a later batch outside frozen NQ. These instructions were followed. |

The checkpoint was written at **2026-10-12 15:29:34 UTC** and read completely before its receipt. Its immutable binding is **7857 bytes / 130 LF / CR0**, SHA-256 `ee10ce54c020679cb2c331c735cc602d91521e6da21f4cc663ce7d2f86a53a33`, Git-blob digest `fccecfcaaf7754097dcaedcd69771b5d7faa4854`. `checkpoint-01-receipt.json` records the same identity.

The earlier NQ context is `../native-kernel-covariance-continuation/native-kernel-shared-root-separator-response.md`, frozen at **29417 bytes / 407 LF / CR0**, SHA-256 `6b05894258e734b02d9276b2ec3244b495845a9795937494a54ac61318a8dcca`, Git-blob digest `2931c1ed0f8293da8b9bbaef24fa05f3456e5fb0`. Its author-freeze record has SHA-256 `11de464fe26be884bff5c9f43bedc91d1f61bb3839d29bf63ffe77e9c42a74ef`. This agent authored and fully read NQ during the preceding task and reread its complete freeze record during this task. Those are developer-side activities, not an independent vote. NQ is context, not an operative proof dependency of HC1–27, and remains byte-immutable.

No canonical GitHub repository source, WB ancestor, other agent's manuscript, or Cammarota subgroup-conditioning result is used as an additional proof input here. No whole-source reading is inferred from a snippet, an abstract, an inherited summary or a document hash.

## 6. Completion and open scope

The author freeze binds the complete new manuscript, this ledger, the machine-readable manifest and checkpoint records. Final readback verifies text integrity and author completeness; it is not independent mathematical review. All algebra and rational evaluations were done by hand. Python was used only through `uv run --no-project` for text formatting, JSON, files and byte/hash/LF metadata. The prose-math delimiter correction before the freeze was text formatting; it did not evaluate any formula. No mathematical program, numerical or symbolic program, enumeration, parameter scan, simulation or Actions run occurred. No received helper script was run and `AGENTS2.md` was not read.

This manuscript proves failure of a monotone support test and the exact current expectation identity. It does not prove a negative native covariance or either sign of the general nonseparating disjoint-pair covariance. It provides no new critical macroscopic variance or conformal conclusion. Those targets remain **OPEN**.
