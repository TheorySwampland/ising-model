# Batch 13 authors, complete nonauthor reviews and acceptance

Unit **Ising 3.3.8**. Root / Lacia. 2026-10-12 UTC.

Four frozen mathematical bodies have a complete, matching nonauthor
review. Three are principal derivations; CR is a new score-stability
lemma and explicit composition, including its separately credited
spectral corollary. These are internal independent mathematical
reviews, not external certification or formal proof-assistant checks.
The exact original problem remains OPEN.

## 1. Role separation

| Main | Formation responsibility | Complete nonauthor reviewer | Author acceptance |
| --- | --- | --- | --- |
| HC: homogeneous-cooling-window-batch-13.md | audit_base. Root's finite-difference extension suggestion and original Gaussian normalization check are formation/integration contributions. | audit_scale | audit_base, in cooling-attempt-batch-13.md; root read final review as integration check. |
| TC: thermal-field-coupling-batch-13.md | root / Lacia | audit_geometry | root, complete 212-LF review read and accepted in root-attempt-batch-13.md. |
| RL: covariance-relative-length-batch-13.md | audit_scale | audit_base | audit_scale, in relative-length-attempt-batch-13.md; root read main and review as integration check. |
| CR: cooling-relative-information-batch-13.md | root: Gaussian score lemma and length composition. audit_base proposed CR23a–d; root transcribed and checked this spectral corollary. | audit_geometry | root, complete 270-LF review read and accepted in root-attempt-batch-13.md. audit_base separately accepted its own spectral corollary as coauthor, in cooling-attempt. |

Root is not counted as HC's independent reviewer. audit_base is not
counted as a reviewer of its own CR spectral contribution, and its
coauthor check does not cover the remainder of CR. audit_geometry's
earlier complete TC review does not make it a TC author; it did not
form either part of CR. CR's review adopts HC/TC/RL at the accurately
stated source scope rather than relabeling all three as newly reviewed.

The separate report check by audit_scale is a scope/integration check.
That agent is the RL author and HC reviewer; its report check adds no
independent vote to RL, HC, TC or CR.

## 2. Exact reviewed bodies

| Main | UTF-8 bytes / LF | Frozen SHA256 |
| --- | ---: | --- |
| HC | 18,965 / 467 | aeabe18965a2e31c78027d09955258f01142e27af860d53f67d7945e14ced9df |
| TC | 19,822 / 467 | 1386ffe0e9e19a02b5e018dc2af75d3c7ae27e9e5f8e11647481477ac8a4a72a |
| RL | 22,574 / 606 | 30ec3d106503991bbcaf2917074d95a56ef75071096ad9589a0d471b75a6f90b |
| CR | 17,159 / 447 | c1873b6d5ae9973ff4ce3357ff49eab14effecb4d079f4e666c5f0ccdd8e34a7 |

| Complete review | UTF-8 bytes / LF | SHA256 |
| --- | ---: | --- |
| [HC review](review-homogeneous-cooling-window-batch-13.md) | 16,475 / 358 | b43e5837b0ee443b3e90ac152e919920952c62ddf3de1da5c4a11c3727434185 |
| [TC review](review-thermal-field-coupling-batch-13.md) | 16,751 / 212 | 854b0c8c961df2a4f15e4d6ee32aa3416af022b9e0cc7aab22d00cfa1d5d0eb2 |
| [RL review](review-covariance-relative-length-batch-13.md) | 13,752 / 303 | dfbd6e4a26b3e3e3b2e28fe893ef35b0ebd95ff640ab039335215599065e9fc1 |
| [CR review](review-cooling-relative-information-batch-13.md) | 15,860 / 270 | c5e416f32cfd5c7dcee7ff617d5070bf79552e0754b0e4d0b95a8b514b531daa |

All four decisions are PASS at each manuscript's explicit inherited
inputs and quantifiers. Main-file header words such as "pending"
record the author's pre-review freeze. The later exact-hash reviews
and these acceptance records supply the final status without editing
the object that was reviewed.

## 3. Corrections, interpretation and no extra mathematical claims

Before HC was frozen for the designated complete review, audit_base
corrected the Gaussian from exp(-|u|²/2) to the original exp(-|u|²).
The Poisson factor and exponent changed with it. The final HC review
explicitly rechecked pi^(3/2) N³ and exp(-|q+2pi Nl|²/4).
The review also requested the provenance correction crediting root's
finite-difference suggestion. That correction was made and the
revised attempt read; the main did not need revision during review.

TC's reviewer made the strong-S' transfer compactness argument
explicit in its section 8, using bounded E5 second moments and
compact E5-to-E6 embedding. Root accepted it. This does not assume
that the full strong dual is metrizable, and it does not give a
critical physical-scale contraction.

RL needed no post-review mathematical amendment. Its covariance
endpoint theorem controls the true Ising mixture after reweighting;
it does not require finite covariance total variation. Its J=0
examples calibrate a general criterion and are not original-model
counterexamples or proofs of the original non-Gaussian witness.

CR's phrase "before discarding the positive part" in section 3.1
is read as the **positive-part integral estimate in the proof of
HC16, used with r=phi**. The positive part is retained and bounded;
it is the negative contribution that was discarded in deriving a
one-sided variance upper bound. The coauthor and the independent
reviewer both separately checked this interpretation. CR23b–d
already contain the correct formulas, including the positive
N³ S_N/(2pi)³ prefactor and pi³ exp(-|xi|²/2) Poisson lower bound.
The clarification is recorded without changing the frozen main.

CR's comparison schedule is summable, but the common relative
length and covariance convergence remain unproved. Neither a
fixed-subcritical theorem nor a discontinuous temperature schedule
is differentiated or silently made uniform at the critical point.

## 4. Accepted record versions and proof boundaries

- [cooling-attempt](cooling-attempt-batch-13.md), SHA256
  ad5e468e08ef96aa24af554bc72d294ab97e6ef998f7136f2d8c23607a564619:
  HC author acceptance and CR23a–d coauthor receipt. The earlier
  attempt hash inside HC review is an intentional historical read
  object, preceding the author's appended acceptance.
- [relative-length-attempt](relative-length-attempt-batch-13.md),
  SHA256 ec2ea4c48d4cd67194cf8e09bce22bc2439ed5f77567333f80f4e195b76dea5d:
  RL formation, independent review receipt and acceptance.
- [root-attempt](root-attempt-batch-13.md), SHA256
  66bdcca8567c8b8a674f5aecdcb78f0bd45a8278fdcbb630da11a847a37b7b3f:
  TC/CR formation, actual primary reads, full review acceptance,
  interpretation above and the remaining critical inputs.
- [periodic-attempt](periodic-attempt-batch-13.md), SHA256
  a3b69b271e927b5624990f071a4f5343503daebb5d785f72451f04ad93100df6:
  rejected duplicate composition, not a new theorem or a reviewer vote.

No numerical test, symbolic identity scan, simulation, enumeration
or proof-assistant run was used as a proof. Python through uv only
computed static text identities and publication metadata. Other
units remained read-only; no newly read peer report was promoted
to an unearned full-proof or independent-review status.
