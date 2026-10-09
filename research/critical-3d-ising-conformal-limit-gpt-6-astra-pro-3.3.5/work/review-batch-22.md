# Independent report and source-scope review of batch 22

Ising 3.3.5, research batch dated 2026-10-08 UTC. Review completed 2026-10-09 UTC. Reviewer: **batch22_report_review** (/root/batch22_report_review). Report author: root. This is a nonauthor, nonblind report and source-scope review.

**Disposition: PASS for the exact final report and its declared source/navigation scope.** The required report/navigation correction described in Section 7 is resolved. This review was frozen only after the final-ready message and the complete final report readback.

The acceptance sought here is that the batch report accurately synthesizes the separately reviewed FD, UC and GW results, the closed capacity screen, their actual source and execution scopes, and the still-open original goal. This is not an additional independent proof-review vote for every adopted ancestor, nor a claim that the original conformal-limit problem is solved.

## 1. Exact final subject and the acyclic binding boundary

| Exact object | Bytes | Literal LF | SHA-256 | Git blob SHA-1 |
| --- | ---: | ---: | --- | --- |
| [Final batch report](../output/batch-22.md) | 27698 | 312 | `5ebb8b411743c2d8038257dbff0796a6dba70f6f7718bec5a513ed82481ca094` | `57e22275a4290dd5eeafa4c25189f730942278c5` |
| [Frozen source record](../input/batch22-source.json) | 312240 | 5212 | `c31a7427049e2e7d6a9d10eca4ca8716251c982b916f982c1f940909b52f4d80` | `830013e24cf43025fd551ece6510fcaef01fd007` |

The source SHA-256 expressly bound by this review is **c31a7427049e2e7d6a9d10eca4ca8716251c982b916f982c1f940909b52f4d80**. All identities use raw UTF-8 bytes; literal LF means the count of byte 0x0a. Git blob identity includes the standard `blob <byte-length>` header followed by a NUL and the file bytes.

The complete final [report](../output/batch-22.md) was read after the author supplied its final-ready message. The initial 24,896-byte /304-LF report was also read completely, and the intervening changes were inspected. The review below concerns the final identity in the table, not merely the initial draft. The [source record](../input/batch22-source.json) fixes that report, the six main/mathematical-review files, the navigation files and the underlying records. Its identity does not depend on this later review or on the later binding audit. This review can therefore bind the already frozen source without a circular hash requirement.

The full relevant new main bodies and all three complete separate reviews were actually read. Their exact identities and scopes are as follows.

| Exact object | Bytes | Literal LF | SHA-256 | Git blob SHA-1 |
| --- | ---: | ---: | --- | --- |
| [finite-strength-deletion-energy.md](finite-strength-deletion-energy.md) — complete body | 16779 | 273 | `edcbd10879e669e1113897d7c43952dd7c10571640b96983a50cfb8d168b2f6a` | `8f3f6ab6b46b35a64af11e5e6fbd081345caed0f` |
| [review-finite-strength-deletion-energy.md](review-finite-strength-deletion-energy.md) — complete body | 17647 | 197 | `e5058b11bf9957be2eb6d7e1e3c24340cd0c03069f5af27572a79083be4ea0f8` | `834f036b6f95953ffa7b67fc8861ce03a9e1498e` |
| [uniform-cubic-posterior.md](uniform-cubic-posterior.md) — complete body | 15968 | 278 | `5c121b330f902572a18a55b5b38a7166b183d4eebe1d009aca4d9bec8da804c3` | `29600010dd0c2aa71d48c72d6f1f78b8e368fbbe` |
| [review-uniform-cubic-posterior.md](review-uniform-cubic-posterior.md) — complete body | 24601 | 343 | `246e3b39866e02eeb7443d1b5c4237d2af8e75a2ca2a9176890270880da8f56c` | `15e060d9d63247d99f5551a7b13c04ebc60fbd69` |
| [growing-scale-defect-propagation.md](growing-scale-defect-propagation.md) — complete body | 40715 | 1018 | `45f1206c384a526d29ca36b25b23be9799b6f3da8bc97fb89f28d0ce3fdb8814` | `4e50b2a2418e11e5469f9fcc0b0396da0227aafa` |
| [review-growing-scale-defect-propagation.md](review-growing-scale-defect-propagation.md) — complete body | 23839 | 189 | `a0938349fc1fb21474e0a9f9cd101a4e7e17b85c29c7706d59d63966edd613e5` | `50f149191ad837b89111fa9426e215e42f3665d5` |

The FD and UC author is root. The GW authors are response_frontier22 and root. The FD and UC nonauthor reviewer is source_audit22; the GW nonauthor reviewer is capacity_frontier22. Their own review text explains their nonblind assignments and prior source work. Neither a coauthor's checking nor my reading of their source records is counted as another independent mathematical review.

The preparation status in a frozen main or source ledger is historical text. The subsequent separate review binds the main's exact bytes and records actual acceptance; it does not silently rewrite that earlier status or accept another draft.

## 2. Actual readings and material not inherited as read

In addition to the seven report/main/review files, I completely read the original problem wrapper, PE's complete old main and separate review, the complete capacity closed note and its separate review, and the following source-scope records: batch22-audit-peer-intake.json, batch22-response-source-manifest.json, batch22-response-v2-source-ledger.json, batch22-capacity-source-manifest.json and batch22-capacity-execution-ledger.json. The old PE pair was read to verify the precise comparison, not to replay its mathematical programs.

| Exact object | Bytes | Literal LF | SHA-256 | Git blob SHA-1 |
| --- | ---: | ---: | --- | --- |
| [Original problem](../input/problem.md) — complete | 2304 | 19 | `31ea07693014d989d8c1ad32ee69fce36a0a9407e9978ec1e393ff2d59848a4b` | `a7f72f81c2525372171d0ae3b6470d77a32bf8c6` |
| [Old PE main](posterior-cubic-energy.md) — complete | 18837 | 283 | `327ba2be1cfd1c3f543f8d360ac82964cd24a9373e518a310b428f5df8c2bd55` | `1839577089baefe3086f2005038ed7e530201b0d` |
| [Old PE review](posterior-cubic-energy-review.md) — complete | 21604 | 264 | `db9ac30265cdb98d4da70223878d58715f5d3df80b5e1290463350226744ec6d` | `5e69029cbc45b7341a44db0c937aa895d6038957` |
| `batch22-capacity-cumulant-proxy-floor.md` — complete text/metadata | 8131 | 146 | `e7d6b22d9f76596a9436b6666b6d316ff7b783df120758185d28ba3633d09158` | `aafc15af43f8fb35740969323935c836a795d2e6` |
| `batch22-audit-capacity-screen-review.md` — complete text/metadata | 15919 | 183 | `358e5a30609b7246db4646cac84f33e2cf4af76960f1e045f345daa63f83f9ed` | `b1371d95b064e8b47235365e4610016227dd222f` |
| `batch22-audit-peer-intake.json` — complete text/metadata | 26984 | 515 | `bc8a0ef1207e75786574a94efe64b98b7b74512ac6b1fd397cba5f15c24c5f1b` | `62ebf42ae6753e78d8eec14430015bd838ae6e2a` |
| `batch22-response-source-manifest.json` — complete text/metadata | 19361 | 523 | `f1d654c02b5fb132d85ec5ac4198511b61c820b315bbe181bda31bdef1ded6ea` | `8c15d6ba1740592e00ac3f8af187e2c49b56f899` |
| `batch22-response-v2-source-ledger.json` — complete text/metadata | 2553 | 48 | `c90a1b0c647d1b4f4e861af550fe10fb78446eda7222f12bc02c3a110b3034f3` | `da9ab288ec7e4051d869da59acf8cd2aceb9e4fd` |
| `batch22-capacity-source-manifest.json` — complete text/metadata | 22057 | 413 | `6a6c93be567a8b9df70cb3f4ed1b658bba8367c3bfecccb94093e30e48a95bd0` | `40b91a002b73e1e778077ed79408a90feb6d9490` |
| `batch22-capacity-execution-ledger.json` — complete text/metadata | 6330 | 180 | `552c2b3ab3f9f12d71a336861cf85c798383702692f32aa82565fd8d6be972de` | `e6e7ebcdaaf08d74319d2d50b54351810256db2b` |
| `batch22-response-late-manifest.json` — complete text/metadata | 9972 | 206 | `dadaa47d3b8e91dacd59f5c09280efb119baddd09e7fd8c44374947a48b33faf` | `6a42fc8b242390f751dce6618a01fce7b8a22e19` |
| `batch22-response-late-findings.md` — complete text/metadata | 10452 | 201 | `0957960dfcbedb354ad0ec9bc4d5819cdaad00198f4c17b781d9baf21c7ed03b` | `599cf612f05da7bde509b5a018b7ae649e7194b9` |
| `batch22-audit-fd-review-freeze.json` — complete text/metadata | 2426 | 60 | `c9519f967f20725a9572a5130902c20abfb1ce6a61a3a8f29c19aef5416fe183` | `0059acaeeaf49a35cf0e7b5426548c6d1191b44e` |
| `batch22-audit-uc-review-freeze.json` — complete text/metadata | 1808 | 39 | `a2512cf7cb9b692df0688b7497cb5e4998d8511a649680d87a7613eaaac16a5a` | `ad5ad1797182db17f87a175e09a702ee1bbc491f` |
| `batch22-capacity-gw-review-source-ledger.json` — complete text/metadata | 15257 | 367 | `a8f64f3b2b89915368f0c74b4b998091abb445eaacb472fc7b922f1a9967aae9` | `4997da17626495059cbb59130ae6cc1fa3e4f896` |
| `batch22-audit-fd-review-inputs.json` — complete text/metadata | 3444 | 72 | `56e7c8edac728f2b18a4f0a4c6071bdf3d9ae23379327a18489084f965f6b75c` | `cc85a1dfd080569a37a1e2225026f85576e0846f` |
| `batch22-audit-uc-review-inputs.json` — complete text/metadata | 5374 | 90 | `aacc3130b277ca033dce8f0c2851bdb16c2fcececdb6d2d854b81abc98658692` | `c046c14f3a5e8f9ad3c9c3aab2233cf5bc174c32` |
| `batch22-audit-capacity-screen-inputs.json` — complete text/metadata | 4229 | 73 | `7d8fddd8a4cfd6f6fe9c76e3b0429e079baa4fff207049b71de0ffbc6fe3af94` | `8cdf5bb3f236619c9424a3f139b88bcf58b1dcb5` |
| `batch22-audit-capacity-screen-review-freeze.json` — complete text/metadata | 1607 | 37 | `5753fe8e7a3795dbe726a187714f5272df1216a354b5f0e2c9344d162ea6966b` | `9aba36cb3dc384d8e11eb84ca3176fdf9d37f0cb` |
| `batch22-audit-concurrency-census.json` — selected metadata plus whole-file integrity | 326699 | 10910 | `fa671e60c462c670690af6f24cc97e30766c30a1b0c8a1cf63be4f35b75c03d2` | `d96e56f2184e902eb749f23a960e3efc8cc887f2` |
| `batch22-audit-full-unit-manifests.json` — selected metadata plus whole-file integrity | 1471713 | 1 | `5d384adbaf1d45ea80203ce97748edd31b0033e9982b24ef756f5360969d00ed` | `378c5b3b1639274718ddeeeb1ad66715c30ab6b6` |
| `batch22-navigation-baseline.json` — selected metadata plus whole-file integrity | 281498 | 7 | `481e8ec3606c652247d468b06d7cf552fa7b82ef566b624484fdc044fac1a4f6` | `09aca5ac06944af4ff4c48644e92f3506a17cfb3` |
| `batch22-own-initial-tree.json` — selected metadata plus whole-file integrity | 114562 | 1 | `7801d2feaf744a620c80f5733cfac953b7159184ec54b94154230e8d4f87aa11` | `7eb074bee9469428f04f9a43ae90dca2ba376c4a` |

For the five navigation files, I read every new or changed hunk and surrounding context against the exact saved baseline. Their unchanged historical bodies were not all freshly reread. For the census, I read the identity and comparison fields, current-observation fields, all thirteen unit summary rows, totals and stated limitations. The individual entry arrays and all twenty-two complete recursive manifests were parsed for identity, counts and tree reconstruction; this does not mean their peer proof bodies were read.

I parsed the entire final source archive and inspected its binding order, continuation, concurrency, census, mathematical-result registration, review receipts, reading policy and records, root additional-read rows, capacity status, execution boundaries and authorship fields. The three freeze receipts and the three direct-input records were read completely as metadata. These records describe their named readers; they do not assign their source-body readings to me.

All **26** checkpoint wrappers match the referenced local checkpoint bytes, literal LF, SHA-256 and Git blob identities. Embedded raw text re-encodes to the exact checkpoint bytes, and embedded parsed JSON equals its checkpoint value. In particular, the 146-LF capacity note and 183-LF separate review already read completely are embedded exactly. The eight script/output strings were included in this extraction check only; their implementations and result bodies were not semantically reviewed or executed. The already fully read author execution ledger remains the source of the reported finite-run counts.

All **12** artifact bindings match both the canonical files and my final snapshots: one report, six main/review files and five navigation files. Neither the source itself, this later report review nor the subsequent coordinator binding audit appears in that twelve-object binding list. Both raw census checkpoint identities match, and the thirteen summary rows, totals, compare scope and independent observation equal the raw census record. These exact checks are recorded in `batch22-report-review-source-integrity.json` and `batch22-report-review-supplemental-integrity.json`.

I also completely read `batch22-response-late-manifest.json` and `batch22-response-late-findings.md`, and compared the report's final added paragraphs with them. The manifest identifies the fixed pin 2fb25beaf5786d42a502d798d1b724bf7f97befc. Its named intake reader read three reports and the BQC, GO and VO mains completely for context, plus two explicitly partial navigation portions. All eight local peer snapshots match that manifest's byte/LF/hash identities. I did not myself semantically read those peer bodies or their linked reviews. The report retains this distinction.

The late comparison is accurate at that recorded scope: BQC concerns original-vacuum component counts with bubble control; GO/VO concern their allocation or nonnegative linear-observer classes, distinct from UC's actual single-replica Gaussian posterior. GO15 is credited as another occurrence of the already retained critical sliding input. The 3.3.4 and 3.3.9 report summaries keep their transverse or extra-vacuum remainders unpaid. None is retroactively installed as a premise of the already frozen FD, UC or GW proofs. I did not independently evaluate the external article or archive mentioned in the source archive; its bounded-public-passage lookup and nonadoption are the author's expressly recorded scope.

The exact reading and identity ledger is retained in `batch22-report-review-initial-scope.json`, the final `batch22-report-review-final-scope.json`, and the other `batch22-report-review-*` scratch records. The initial scope record is separate from the final one, so the corrected report is not retroactively identified with the initial draft. Truncated combined tool displays were not counted as complete reading: the report and each relevant main/review body were subsequently displayed in complete bounded reads, including GW LF1–520 and LF521–1018.

I did not freshly read every NW, DE, TE, SPC, RF, SD, CT, singleton-transport or primary-paper ancestor. Their directly used statements are explicitly present in the new mains and their full separate reviews; their deeper provenance remains the scope recorded by those authors and reviewers. I likewise do not inherit the many peer-body readings reported in the source manifests as my own. This review checks the report against that recorded intake and the direct new bodies actually read.

I read root AGENTS.md and followed its exploration instructions. AGENTS2.md was not read. Only the assigned review and scratch records were written by this reviewer.

## 3. Original target and unchanged probability objects

The report preserves the full original target: the fixed nearest-neighbor zero-field critical free state, an existential fixed exponent in (1/2,1) and positive constant, convergence on all real meshes without subsequence extraction, every real Schwartz mixed moment, the scalar OS conditions with clustering, a non-Gaussian law, smooth off-diagonal kernels with the unit Riesz two-point normalization, and covariance under every finite-admissible Möbius transformation, including special conformal transformations. A conditional moment or OS bridge does not replace the missing fixed pure-power full-mesh law.

The report's Gaussian source, response, variance and rate definitions agree with all three new mains. At each fixed radius the source is the full summable lattice Gaussian. The normalization is the original infinite-state response at the origin. Finite observed coordinates retain the marginal of the whole free outer graph, and the finite free graph may not be replaced by a free graph consisting only of the observed sites. The record is one original spin sample plus independent Gaussian noise. The nonlinear and linear prediction energies are defined in this same actual output experiment.

The report also retains the ordered physical-label convention. Coincident source and feature marks are not removed from tensor sums; only current source parity is reduced by symmetric difference. No double-replica BSC allocation law is identified with this single-replica Gaussian observer.

The fixed-radius order of limits is correctly described. Source/spin moments and fixed finite observation experiments are passed first; the full observation is obtained using increasing closed spaces in L2. Only then do scale and strength vary in an inequality whose constants were already uniform. The report does not claim to differentiate an infinite-dimensional likelihood or transport a current law between radii.

## 4. FD is the precise all-strength upper theorem

The report's FD summary has the correct likelihood direction: the actual deleted free-spin output, with pure noise at deleted observers, is compared relative to the actual original output. Its weighted covariance deletion matrix is entrywise nonnegative, but it is not assumed positive semidefinite. The nonnegative trace quantities are justified by their Hilbert–Schmidt representations.

For the actual quadratic statistic, the original-law mean minus the deleted-law mean is exactly t Tr(B_C^2). The fourth-cumulant contribution to its original-law variance is nonpositive because both coefficient factors are entrywise nonnegative. Cauchy–Schwarz consequently supplies a lower bound on the likelihood cost. The passage from the rational denominator to the cubic polynomial lower bound is global for every finite t; it is not a finite Taylor expansion asserted to have a scale-uniform remainder.

The report correctly keeps the separate signs when multiplying by the occupation exponential. In the original sourced-plus-vacuum mixture, the quadratic deletion term and both cubic deletion terms then cancel against their counterparts in the exact occupation decomposition. The remaining term is bounded by 2t^4 after the original Gaussian operator normalization. Hence the report's

\[
0\le N_R(t)/V_R\le t^3J_3(R)+2t^4,
\qquad R\ge1,\quad t\ge0,
\]

is the conclusion actually proved by FD. SQ and a logarithmic strength window are absent from this theorem. SQ enters only when using the separately retained small-Binder upper estimate for J3.

FD supplies a lower likelihood cost and an upper nonlinear advantage. It does not provide a fixed-positive-strength likelihood upper bound from small deletion covariance, a matching lower cubic approximation, or an estimator at its enlarged strengths. The report assigns the latter two new conclusions to the separate UC proof. That attribution matches both complete reviews.

## 5. UC has the stated all-real scope and actual estimator

The source-adapted finite assumptions used by UC are both paid by the original normalization: the covariance operator has norm at most one, and q_i F_i is at most w_i. The latter implies Af<=f. The grouped Neumann expansion acts on this particular vector; it does not assert that the inverse matrix is entrywise positive on every vector. Continuity covers t=1. Thus the effective source after subtracting the exact linear predictor stays between (1-t)w and w.

UC's cubic is normal-ordered with the actual observation covariance I+tA. Its linear/cubic cross term generally does not vanish in the actual non-Gaussian output law. The report explicitly retains that term and the resulting effective-source cumulant. This is essential to the sign of the estimator correction and to the reverse energy comparison.

The sixth-moment calculation in the report agrees with the full proof: six fully crossing pairings, nine crossing-covariance/four-cumulant terms, and one six-cumulant. The nine-term contribution is nonpositive. The six-cumulant is bounded above using the ordinary finite even-moment pairing estimate, which UC reconstructs by source switching, including zero sectors and repeated occurrences. No general sixth- or higher-cumulant sign is assumed.

The possible internal-contraction loss is paid by the original-source bound p<=2A^2f, giving p^T A p<=4V. This is the reason the argument has no observer-count or trace factor. The report's displayed variance budget and rational reverse inequality therefore have the correct normalizations and powers of t.

Combining that reverse inequality with FD gives the stated error at most 11t after division by t^3V. The direct actual-law estimator-error square gives at most 13t after the same normalization. The old bound J3<=2/3 is available uniformly and is used in the numerical constants. These errors are absolute after cubic normalization; they are not relative errors divided by J3, which may be very small.

For the full observation, a square-summable coefficient tensor alone would be insufficient. The report accurately identifies UC's second tail control: the nonnegative internal contraction tails are dominated in ell2 by 2A^2f. It is that control, together with the tensor tail, which makes the finite covariance-normal-ordered polynomials Cauchy in actual output L2. The linear and nonlinear projections pass separately. Thus the new estimator is a well-defined function of the complete actual record.

The stated schedule consequence holds for every prescribed positive strength tending to zero on every diverging real scale sequence. It requires neither SQ nor Binder collapse. At a fixed positive strength the bounds leave a fixed error, and the report does not promote them to fixed-strength vanishing remainders or positive-amplitude witnesses.

## 6. The comparison with the old PE is accurate

PE's original result applies on the retained SQ list, with L=1+log R, in its window 0<t<=a/(3sqrt L). Its cubic-normalized energy and actual-estimator errors are bounded by

\[
C\{t\sqrt L\,J_3(R)+t^2L^2\}.
\]

Its stated vanishing-error schedule is tL->0. The estimate can be valid without becoming small at the upper edge of its allowed window. PE's polynomial uses noise covariance I in its Wick subtraction; UC uses I+tA and its different finite sixth-moment argument.

The report therefore correctly describes a new uniform proof and a new estimator representation. It neither rewrites PE's frozen proof as an all-real theorem nor silently treats the two displayed polynomials as identical. The prior energy definition and the same-SQ bounds retain TE/DE/PE priority. UC does not extend the separate erasure-energy comparison to all real scales or identify an erasure posterior with the Gaussian posterior.

## 7. GW's directional windows and the corrected SQ interface

The report's forward Binder bound has the correct constant 64 and exponent 1/(2b^2-1), with b>=1 and R>=1. The target-radius normalization removes a growing prefactor; it does not change the original positive four-position measure. The same mechanism for the existing five-position square uses the normalizer lambda^3 V and gives the distinct constant 2^(15/2) for j=(3/2)J3.

For backward propagation, centering the common translation yields three volume powers. The actual critical CT susceptibility comparison supplies response power two and variance power five. The resulting Binder exponent is 2*5-3=7, and the cubic exponent is 3*2+5-3=8, for R>=r>=R0. The general Fourier-only powers nine and twelve remain valid in their separately stated ranges. No unknown exact critical exponent is assumed.

The report's interval centered at an original SQ scale s_n starts with the explicit assumptions s_n->infinity and delta_(s_n)->0. The existing same-SQ upper bound J3(s_n)<=C delta_(s_n)^(2/3) is then propagated to the stated real interval with backward divisor twelve and forward square-root factor. For any positive tau_n->0, the uniform FD response consequence follows by bounding the supremum by sup J3+2tau_n. No coupling between the different-radius experiments is required for this supremum of numerical energies.

I required one report correction before acceptance. The initial report reused L_n=log(1/delta_(s_n)) from that SQ-originating interval when turning to arbitrary bad radii R_n. GW15 instead defines the defect at those arbitrary radii. The final report now explicitly assumes R_n->infinity and delta_(R_n)->0, resets ell_n=log(1/delta_(R_n)), keeps s_n in the unchanged SQ list, and states the two directional conditions as sufficient:

\[
\ell_n-7\log(R_n/s_n)\to\infty\quad(s_n\le R_n),
\qquad
\ell_n(R_n/s_n)^2\to\infty\quad(s_n\ge R_n).
\]

It also retains divergence of the selected radii when applying a selected-scale asymptotic, and the corresponding condition on each infinite side-subsequence if the choices alternate. The new open-estimates paragraph received the same correction and explicit forward/backward ranges. This repaired notation and quantifiers in the report and navigation; it required no amendment to GW's mathematics.

The report does not claim these sufficient conditions are necessary for an intersection, does not prove that the actual SQ list meets them, and does not assert the existence of a Binder-vanishing SQ branch. These are material boundaries of the result.

## 8. The scalar obstruction has exactly its declared scope

GW's constructed susceptibility and variance share one normalizer. Its strict record set is the actual record set of that scalar susceptibility, with positive lower logarithmic density, and the positive Laplace representations and derivative conditions hold simultaneously. The example therefore supplies more than unrelated density and defect examples.

Nevertheless it does not construct an Ising covariance, a DLR spin state, the original H-based SQ list, the five-position J3 tensor, or the FD observation experiment. The report states these omissions explicitly and calls the construction a failure of the listed deterministic inference. It does not present it as a counterexample to the fixed critical cubic model or to the original goal.

In particular, SD's susceptibility-record density remains valid at its own scope. That set is not automatically the RC/IB/TE SQ list. The actual-model relation or quantitative gap estimate needed to bridge that distinction remains unpaid.

## 9. The capacity screen is a proxy limitation, not a stochastic counterexample

The full closed note and its full independent review agree on the adopted stopping point. Specializing the repeated-port singleton-product transport inequality and smearing the unchanged source gives

\[
Q_w(i,j)\ge2G_{ij}\max(F_i^2,F_j^2),\qquad
L_{ij}=Q_w(i,j)/(2V)\ge U_{ij}/2.
\]

The diagonal identity supplies the exact factor two, including coincident marks. With the original source kernel, all deterministic observer coefficients are nonnegative, so the report's comparison between E_U and E_min is termwise valid. It extends to countable nonnegative sums in the stated Tonelli sense.

The report preserves both logical separations: the deterministic factor-two comparison is already proved, while interpreting the smaller proxy as an upper bound for the actual T energy would additionally require the still-unproved factor-one visit inequality. Neither the displayed proxy lower bound nor the existing bubble upper estimate becomes a lower bound on the actual averaged random energy.

Consequently the screen closes this particular pair-coefficient replacement as a way to remove a bubble power. It does not close the mass-adapted random-energy target, disprove every capacity route, or provide an improved Binder floor. The report's corrected attribution distinguishes the already proved peer transport theorem from the new specialization in this screen. The late peer capacity/record observations remain intake for route selection at their stated law and hypothesis scopes.

The author execution ledger records four finite scripts, with 18, 9, 3 and 3 fixtures respectively, plus a separate two-matrix diagnostic. Those counts agree with the report. I did not read or execute these mathematical scripts or their result bodies; this report review does not independently endorse their implementation, exact finite output, or absence of a counterexample. They are retained as the author's finite exploratory record and are not premises of FD, UC, GW or CP3–CP8.

## 10. Census, concurrency and historical byte protection

The report's census matches the recorded complete-tree data: thirteen units, nine changed, 778 added blobs, 31 modified blobs and zero deleted blobs, for 809 blob changes between the published baseline and the pinned mathematical-source commit. The compare API reports thirty-nine commits and exactly 300 file entries; the report properly refuses to treat the capped file list as the complete census.

As an identity check, I independently reconstructed all 474 root/subtree hashes in the twenty-two distinct nontruncated recursive manifests. Every hash matched. The thirteen report rows agree with the corresponding pinned blob counts and added/modified counts. This verifies the recorded tree identities and arithmetic, not the mathematical contents of all those blobs.

The current-observation record says that the later observed main still had the same owned tree and showed one branch, no open PR and no queued, in-progress or waiting Actions. The report correctly treats those observations as neither a lock nor proof that the old backend stopped. It also does not claim that unpublished old content was recovered. A fresh full-owned-tree comparison and a nonforced expected-parent update remain the coordinator's publication obligations; this review performed no remote mutation or publication.

The final comparison against the exact 457-blob owned baseline finds **452 unchanged old blobs, exactly the five intended navigation modifications, and no missing old blob**. The saved navigation baseline matches those five pinned old blob identities. I read every final changed hunk; all inherited historical mathematical bodies remain unchanged. The final navigation identities are:

| Exact object | Bytes | Literal LF | SHA-256 | Git blob SHA-1 |
| --- | ---: | ---: | --- | --- |
| `ENTRY.md` — final changed hunks read | 15428 | 109 | `b5c882b16909750c9c13918b4ffe90840c5a96db41b54fb0bbf7bd8dcd892a8b` | `f11605d145bc228dba66c81c614f8d2ab683647c` |
| `README.md` — final changed hunks read | 44107 | 212 | `c703019aaf68e0d781d49b49c15d18b1143d010460200bf04fc02445cc834193` | `2add177bd0108ead41f61f0ff3205773ee1a4512` |
| `input/README.md` — final changed hunks read | 20294 | 164 | `6fe2a959edec5e4403ddfb05b2549f2a8c2b0ee2d1e824f41e04c95e3f33b3bf` | `17264324c655c9274c1e269ddeb1c6adf4ae5258` |
| `work/ledger.md` — final changed hunks read | 118155 | 767 | `b9271d5661437a7f84ccbdb3054acf1163fe0188d1e6cf5f0da5e818977d82da` | `ea5121aebd1b804f903d9a3c7a602debc1a8d71f` |
| `work/open-estimates.md` — final changed hunks read | 89520 | 1136 | `27e9942d28378d5685b43a932347363c08adaa764af63d763360d910b4d7b7aa` | `a1c166144e0cca1fa43e02ab4842f10439aa34c6` |

Local own-unit Markdown file-target checks found only the two deliberately forthcoming targets at the pre-review stage: this review and `input/batch22-source-binding-audit.json`. Writing this review supplies its target. The coordinator's later binding audit remains intentionally outside this review's acceptance and hash boundary; it must be supplied by that later step. Historical navigation links were parsed only for file existence; anchors and external or peer targets were not independently link-verified. The final baseline and hunk record is `batch22-report-review-baseline-final.json` with `batch22-report-review-navigation-final.diff`.

The frozen source's late observation records five commits and 88 changed file entries after the mid observation, with the owned tree still unchanged. That is an observation at its stated pin, not a promise of the eventual publication parent. Later publication-safety observations and the actual publication receipt belong to the coordinator's subsequent records.

The root-guide final-LF discrepancy was left untouched. Metadata preservation is not a mathematical test, and none of these checks authorizes changes to peer units or root files.

## 11. Final disposition and execution

The final report is an accurate account of the stronger all-real cubic response/estimator estimates, the directional growing-scale windows, the explicitly limited scalar obstruction, and the deterministic capacity-screen closure. It preserves all original source laws, the exact points at which SQ hypotheses enter, the independence and nonblind character of the mathematical reviews, and the distinction between full body reading, partial intake, metadata verification and author-reported computation.

The reported log-defect and sufficient-condition correction is resolved. No other substantive report or navigation correction remains within this review's actual scope.

**Mathematical programs executed by this reviewer: zero. Old checker executions: zero.** Python through uv was used for exact snapshots, JSON parsing, byte/LF/SHA256/Git-blob identities, tree reconstruction, protected-baseline comparison, extraction equality and local link checks. These are integrity operations. This reviewer neither replayed the capacity scripts nor reclassified the old PE reviewer's reported computation as a new run.

Only work/review-batch-22.md and scratch batch22-report-review-* objects were written by this reviewer. The report, main proofs, other reviews, source archive, navigation, check directories, peer units and root guidance were not edited. No external or person-directed message, Git mutation or remote publication was performed.

The fixed positive Binder/cubic/native amplitude, the fixed-exponent pure-power unique full-real-mesh law, and the full original moment/OS/smooth-kernel/Möbius conjunction remain **OPEN**. The accepted report does not claim otherwise.
