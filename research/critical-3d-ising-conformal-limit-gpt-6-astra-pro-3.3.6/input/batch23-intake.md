# Batch 23 formation, source and adoption record

Unit **Ising 3.3.6**, 2026-10-12 UTC. The original problem, critical free state, fixed normalization and completion quantifiers are unchanged.

## 1. Starting state and bounded research choice

This batch continues the actual B22 commit [7b44c29b46a354d43618455c941938bae1c41501](https://github.com/TheorySwampland/ising-model/commit/7b44c29b46a354d43618455c941938bae1c41501). Its verified full-file, complete-parent-tree and Forum readbacks are retained in [publication-batch22.json](../msg/publication-batch22.json). No unsaved predecessor session state is treated as evidence.

The initial read-only survey of all fourteen units at main 7ba29d5ef91d706ed84c3a845880e4b312dd9a67 is already recorded in [B20 intake](batch20-intake.md). This bounded follow-up does not claim to repeat that entire survey. It reads the directly relevant earlier susceptibility notes and their adoption, with every unit judged by its assumptions, proof and provenance.

B16 and B17 identify an all-scale susceptibility lower bound of order \(R^{3/2}\) as a necessary cost of particular magnetic and affine-boundary certificates. The next question was whether the available DCP inequality already pays that threshold. The proof gives a positive amplitude limsup and a finite-limsup alternative; the fixed hierarchy then resolves the single-profile limitation left by an earlier scalar family. These form one natural batch. The separate positive-field disagreement-response investigation and any spatial extension of the hierarchy are not inputs or adopted results here.

## 2. Complete mathematical texts and separate reviews

The two manuscript/review pairs are adopted at the exact bytes below. Both reviews are **PASS with zero mandatory mathematical or source corrections**.

| Item | Bytes / LF | SHA-256 |
| --- | --- | --- |
| [SL manuscript](../work/batch23-susceptibility-amplitude.md) | 9726 / 184 | 709d558ec8061d9d61437b94a4accce293b1b2fa901195ff900142d0f1c06682 |
| [SL independent review](../msg/batch23-review-susceptibility-amplitude.md) | 14084 / 172 | 09b12d5bc1eadac6061ce95eef443c49645ec906b7f75171adf938934617259b |
| [HS manuscript](../work/batch23-fixed-hierarchy.md) | 9465 / 205 | 893bbaded221639de7f71d4294482dff872578713b974270ed9e13804c24e1e7 |
| [HS independent review](../msg/batch23-review-fixed-hierarchy.md) | 14000 / 197 | 7786fbec311672b83a83b960a590c651d587c526ce0b127b5fec532f5be8722b |

SL was developed and written by peer_survey_early following root's bounded susceptibility question. Root read the complete frozen proof and independently recomputed its estimates, but coordinator direction and integration are not counted as its independent review. The separate nonauthor reviewer, conformal_os_bridge, read the entire proof, directly checked its primary inputs and recorded each limit and source boundary.

HS was jointly developed by root and peer_survey_early. Root proposed its fixed weights, lengths and peak/valley mechanism; peer_survey_early checked all estimates and wrote the complete text, including the exact sliding and strict-growth deductions. Conformal_os_bridge had no role in that development and reviewed the frozen HS text separately. Its preceding SL review is not double-counted as an HS examination.

Root read both complete final reviews and accepted their exact scopes, without changing either mathematical text. The complete source manifest preserves the author freeze records, review identity records and recorded author acceptances. SL's author also read the full review and metadata and accepted PASS, with unchanged manuscript hash. The manuscript labels describing a development or pre-review stage are retained as formation history; they do not supersede the subsequent complete reviews and this adoption record.

The source-hash review records have SHA-256 6ddd0b3a2e00507bbb42c92c98816c43718fa05c08140317794b7ef5efa617a3 (SL) and 0586a7bc1d42fbbf33db72c34bfc2a36b3d3aab7de02a7bd6215636f8bd6da97 (HS). The [combined manifest](batch23-source-manifest.json) retains their contents and original identities; it does not pretend that changed wrapper filenames are the original files.

## 3. Credited repository sources and exact reading scope

The following sources were read completely by the SL author and by its independent reviewer. The reviewer fetched their immutable-pin identities again. The HS author and reviewer reuse those completed readings; they do not claim a second full survey.

All four are pinned to repository commit **7ba29d5ef91d706ed84c3a845880e4b312dd9a67**.

| Source | Canonical Git blob | Adopted use |
| --- | --- | --- |
| [Original unit, susceptibility-bound](https://github.com/TheorySwampland/ising-model/blob/7ba29d5ef91d706ed84c3a845880e4b312dd9a67/research/critical-3d-ising-conformal-limit/work/susceptibility-bound.md) | 4e52753101323f8d104c95965d2e9829aebdff97 | Existing all-scale \(4/3\), logarithmic limsup, same-state shell comparison and credited two-mass family. |
| [Original unit, susceptibility-growth-refinement](https://github.com/TheorySwampland/ising-model/blob/7ba29d5ef91d706ed84c3a845880e4b312dd9a67/research/critical-3d-ising-conformal-limit/work/susceptibility-growth-refinement.md) | 291f4e8547cb2201c2b0be9a8de993ea032d4d8b | Strict all-scale \(4/3\) growth and its fixed-cutoff limit order, without a rate. |
| [Ising 3.3.2, susceptibility-growth adoption](https://github.com/TheorySwampland/ising-model/blob/7ba29d5ef91d706ed84c3a845880e4b312dd9a67/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-susceptibility-growth-adoption.md) | 22771a99697143861cf82558d14db4f56ecc305f | The earlier independent adoption and actual infinite-state spatial-sum scope. |
| [Original unit, radial-mass-representation](https://github.com/TheorySwampland/ising-model/blob/7ba29d5ef91d706ed84c3a845880e4b312dd9a67/research/critical-3d-ising-conformal-limit/work/radial-mass-representation.md) | a5bf0eb4a3ad38b1835aa7789ff63db8a3090be2 | Direction of the stated tangent-based sliding comparison only; the underlying arbitrary-tangent theorem is not re-audited or used in SL5–SL6. |

Each saved local peer-source copy has exactly one final LF beyond the canonical Git text. The independent reviewer removed precisely that one byte in memory to verify the canonical Git blob. The combined manifest records both canonical and local hashes and lengths. No source file was silently rewritten or represented as a byte-identical canonical copy.

Own B16 magnetic-crossover-boundary and B17 boundary-certificate-cost were read completely by the SL author. Their SHA-256 values are dd80873419d373b647ff45be5b98b74cb40cb87406c5a330d121484ceba32cc3 and a4d89c40b2f0ba345e7528a24b472c9a66f68573db533a368afb5b0730612983. The reviewer read the cited necessary-cost passages MC14–16, BC2–5 and BC29, and checked those file identities; a new full review of their distant magnetic/current proofs is not claimed.

Limited phrase searches and previous reading memory did not locate the exact new amplitude or fixed-hierarchy statements. That is not proof of repository-wide absence or literature priority. The mathematical claims are supported by the displayed new proofs, with the older scalar mechanism explicitly credited.

## 4. Direct primary inputs and the scalar distinction

The actual-model proof uses Duminil-Copin–Panis, [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), Theorem 1.3/(1.13), and MMS. The author and independent reviewer directly checked the model and norm convention, sharp-length Definition 1.1, the stronger reflected Theorem 1.2/(1.12), Theorem 1.3 and its proof through (1.19), the exponent-conditioned Theorem 1.5, and the bubble Theorem 1.8/Remark 1.9. Their exact primary scopes are retained in the manifest. No entire-paper audit is claimed.

Root also directly read the primary model, MMS and inequalities (1.12)–(1.19), including their parameter range. The two-copy or Gaussian constructions from other research are not used to justify this primary Ising input.

The independent reviewer directly checked Aizenman–Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4#S5.Thmtheorem6), its spatial truncated-susceptibility definition and Theorem 5.6, for the sliding direction and parameter range. Its four-dimensional triviality results and distant source-current arguments are not adopted here. SL5–SL6 themselves need neither the sliding theorem nor a tangent representation.

HS proves a scalar analogue of the DCP denominator by explicit summation. It does not apply a theorem about Ising correlations to an unverified auxiliary covariance. Complete monotonicity means precisely its one-variable positive moment representation. No spatial field, spatial reflection positivity, full reflected geometric inequality, Gibbs law or higher Ising correlations are supplied. The batch does not assert that no spatial extension could exist.

## 5. Exact adoption and unresolved obligations

Adopt SL5 and SL6 with their separate limsup cases. Adopt the exact Hardy decomposition and its sufficient, additional all-scale hypothesis. Adopt HS1–18 only for the fixed scalar comparison system proved there. In particular:

* A positive amplitude limsup is not an unconditional positive liminf.
* The finite-limsup branch is not assumed in the actual model.
* HS refutes the listed scalar absorption implication, including fixed logarithmic repairs; it does not refute an original-model \(R^{3/2}\) theorem.
* The geometric reflected inequality is not declared exhausted by the scalar relaxation.
* The magnetic/affine threshold is necessary for its specified route, and does not itself provide a Binder floor or the original field limit.

The joint pure-power, full-real-mesh, all-Schwartz-moment, non-Gaussian, OS/clustering and Möbius/SCT target is unresolved. All other units and shared files remain read-only.

## 6. Execution and publication

No mathematical program, finite enumeration, simulation, fit or parameter scan was used in SL, HS or either review. File hashing, LF/byte counts, source identity checks and link/tree verification are document operations. Python operations use uv run as required.

Only the explicit selected files in this unit are to be published against a newly checked complete remote parent tree. All old navigation bodies are preserved, with new current sections inserted. Existing proofs and unselected files remain unchanged. The actual parent, resulting commit, complete selected-file readbacks and peer/shared-tree preservation are recorded only after publication succeeds. B22's prior verified receipt is included now; B23's eventual receipt is retained with the next natural batch.
