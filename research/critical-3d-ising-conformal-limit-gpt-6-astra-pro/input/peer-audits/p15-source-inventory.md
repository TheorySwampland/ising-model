# P15 source identity and link inventory

Ising 3.3.1; survey_stress; 2026-10-08. Read-only publication preparation, not a new mathematical or historical proof audit. The four intake families are SQ8811, native7a89, native3697 and revised contact b444, with the existing SQ and SH reviews. The complete per-source inventory is [p15-source-inventory.json](p15-source-inventory.json).

The requested comparison is fixed to **29b0c25b8764898bb24a2923ecec48dee1841edc**. HEAD was 29b0 at the initial read, then the coordinator concurrently imported **cfa1732925ba7ed3974cf90fec4273e5ef629bcc**. I compared these same source paths at both exact trees. Only the three unit3.3.2 navigation paths changed again; all mathematical and provenance bindings have the same comparison status. This is not a reading of new cfa mathematics.

## Results and source registration

There are **41 distinct repository-path/blob bindings** after deduplicating the intake and review manifests. Every declared historical read commit matched its recorded tree blob. The two BR identities originally declared only retained bytes; they match 29b0, and the inventory does not invent an earlier read commit for them.

| Category | Distinct identities | Recommendation |
|---|---:|---|
| Mathematical authors, reviews and inherited own interfaces | 32 | Reuse current exact paths or existing source records; preserve the one changed old component source below |
| Source audits and manifests | 6 | Keep as provenance, with their existing reading limits |
| Historical ENTRY/README/status | 3 | Navigation only; optional exact TXT snapshots, not active theorem premises |

**36 sources still match at their original 29b0 paths.** The five differing identities are below. Twenty-two matching sources are not materialized in the partial checkout; the JSON gives exact scratch bytes for each. This is a local materialization issue, not a remote mismatch. A local validator can use those selected exact bytes without importing the peer's entire tree or its Markdown navigation graph.

Beyond the 12 requested author/review artifacts, the minimum additional mathematical archive is **one 12,150-byte TXT**. The old96 escape source is already archived in this unit. Preserve the two first-version SH artifacts if the publication is to retain the explicitly bound initial freeze; they do not add mathematical claims. No recursive expansion of every source listed inside a peer manifest is needed.

## Changed original paths

Paths in this table are relative to the named unit. The JSON records full paths, exact read commits, sizes, SHA256, all available cache locations and suggested locators.

| Source | Historical blob | 29b0 blob | Exact-byte action |
|---|---|---|---|
| defect `work/current-separator-clearing.md`, read at 3fe5fbdc | `aa8d9f4caf4349f450b03bfb9bfb9c35d4ba8be3` | `440d8d44244fcecfae0be17ece6f5d2b2bf9a54b` | New TXT from `peer-read/current-defect-3fe-intake/work/current-separator-clearing.md` |
| defect `work/collision-component-escape.md`, read at 96a3713d | `f76cef0f4037a4142e454224f67ac4aa6533d1be` | `703b7d359ea11c5fc8c07e22bdd0d04fad932147` | Reuse own `input/peer-audits/collision-component-escape-96-source.txt` |
| 3.3.2 `ENTRY.md`, read at 7a89aed0 | `8a1e28fd58fb7dcfcf22c79300a0880c700d0a59` | `7cce62f5c8d08959c7102229d25a2cfd3e01bc25` | Optional TXT from `peer-read/current-native-7a89-intake/ENTRY.md`; navigation only |
| 3.3.2 `README.md`, read at 7a89aed0 | `1d5845b50abb598b0bc88f8ba4eb180950445be0` | `78825a0904d36f438fdaf860aeaed5137b7b1410` | Optional TXT from the same directory; navigation only |
| 3.3.2 `output/status.md`, read at 7a89aed0 | `e606862e0529a851fab1b6f79864663db9ad864b` | `56b581eadea666b84c1f0510d5c7ac11be6423a8` | Optional TXT from that directory's `output/status.md`; cache only, not proof evidence |

Suggested new mathematical locator: own `input/peer-audits/p15-3fe5fbdc-current-separator-clearing.md.txt`. Its source record must retain the original 3fe read commit and path; it must not imply a fresh reading of the changed b444 component manuscript. Likewise retain the old96 identity when reusing the escape archive. This inventory does not assess whether the new peer texts are stronger or equivalent.

## Frozen artifact mapping and actual Markdown links

Preserve `peer-read/<relative name>` as own `work/<relative name>` for the following 12 files:

| Family | Proposed paths under own `work/` |
|---|---|
| SQ author | `current-sq-8811-intake/intake.md` and `.json` |
| SQ review | `review-current-sq-8811-intake.md` and `.json` |
| Historical native | `current-native-7a89-intake/intake.md` and `.json` |
| Collision/native | `current-native-3697-intake/intake.md` and `.json` |
| Revised contact | `current-contact-b444-intake/intake-revised.md` and `.json` |
| Contact review | `current-contact-b444-intake/review-intake-revised.md` and `.json` |

The scan of these six Markdown files found exactly **two relative destinations**, both in the contact review at line 5: `intake-revised.md` and `intake-revised.json`. Both resolve in the same proposed folder and are included above. There are **zero missing relative-link dependencies**. The other five Markdown files contain no relative Markdown links. The contact author's peer links use immutable b444 URLs; its primary links retain statement-only scope.

Plain filenames, code paths, historical scratch identities and JSON metadata are not Markdown links. The frozen manifests can retain their historical cache paths; new source records can supply repository locators without rewriting those manifests. There is no link-driven reason to copy all peer source Markdown into own work folders, which would introduce their separate navigation graphs. Use current same-blob source locators and TXT for exact historical bytes.

## Historical and contextual artifacts

The contact revision explicitly preserves its first `intake.md` (15,796 bytes; SHA256 `fa1ea18149403eb7a4a41285b97b528c73a8ba2bed10fe0cbd8130acc53b5f6e`) and `intake.json` (7,795 bytes; SHA256 `8d005d84a2ccb0b375fadebdb5c171f6034079b03b071fe9e71096093273f24b`). Store these as two historical TXT artifacts or in their original folder. They are not relative-link obligations or additional active theorem premises; they make the preserved correction boundary reconstructible.

Native3697's contextual OC, PC and MS blobs already resolve in 29b0 to `work/critical-collision-occupation-budget.md`, `work/positive-source-clock-and-defect-adoption.md` and `work/ordinary-fold-mesoscopic-source-separation.md`. The JSON lists their exact identities. Reuse the existing provenance rather than treating this inventory as a new independent proof review.

That same intake names the unpublished scratch AS note `peer-read/augmented-source-overlap-second-moment-boundary.md`, now rehashed as 11,166 bytes / blob `2904dbb0958ea03b9b4d99a35e94cec1f24a8ecf`. It is cited as earlier route context and a remaining budget. A TXT context archive would make it accessible, but should not create a newly reviewed theorem or expand P15. The 7a89 intake itself is already included above, so its historical mentions from SQ and native3697 require no extra copy.

Only new scratch inventory files were written. No frozen manuscript, peer source or repository file was modified; no assembly, gate, model computation or additional mathematical batch was run.
