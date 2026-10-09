# Geometry author log: batch 11

Unit **Ising 3.3.8**. Author: **geometry11**.
Date: 2026-10-09 UTC.
Main artifact: [Finite-source intersection in a growing observation window](../work/geometric-defect-batch-11.md).
Status: independent author proposal, frozen for complete nonauthor
review; this author log is not such a review.

## 1. Deliverable, authorship, and exact freeze

The complete target remains the original critical free nearest-neighbor
Ising model on \(\mathbb Z^3\), one fixed pure-power normalization and
constant, all real meshes, strong \(\mathcal S'\) law and all finite
real Schwartz mixed moments, a non-Gaussian witness, full scalar OS,
smooth separated kernels with the standard two-point normalization,
and every finite-image Möbius map including special conformal maps.
The four mandatory task files were read completely before the research
branch. No part of that target is replaced by variance normalization,
a selected subsequence, an IIC statement, or a four-current overlap.

The independent new argument is GD22's original-source return
localization, followed by the simultaneous two-width finite-window
theorem GD28--GD36. It uses the other independent component's hit
probability to charge a return failure:
\[
 E(J-J^H)\le C\ell_R/H+Ce^{-cH^2/R^2}b_R,\qquad
 \ell_R^2\le CR^3b_R.
\]
Consequently \(R=S^{2/3}\), \(H=\lfloor S\rfloor\), both source
widths \(s,t\ge S\), and root displacement
\(|x_S|=o(b_{S^{2/3}})\) give \(EJ^H/b_R\to1\) and
\[
 \liminf P(J^H\ge\theta b_R)\ge(1-\theta)^2/4
 \quad(0<\theta<1).
\]
The explicit sufficient root range is \(o(\log S)\). These are
finite-source probabilities and internally witnessed finite-window
intersections. No IIC convergence is used to transport this event.
GD38--GD39 separately quantify the physical source prior:
\(P(|A_s-\widetilde A_s|_\infty\le r)\asymp((r+1)/s)^3\)
for \(0\le r\le s/2\).

All proof steps of these proposed increments were developed by this
author before a new batch-11 nonauthor review. Parent /root assigned
the geometric question, identified the current intake snapshot,
encouraged preserving the current-law/source-law distinctions, and
received interim statements of the bounds. No other current
batch-11 author supplied a proof of GD22, the weighted Cauchy
choice \(S^{2/3}\), or the physical root-prior calculation.
No other current batch-11 proof was read before this freeze.
Existing AR/GM/BI/H results are adopted antecedents, explicitly
credited in the main text, and are not counted as independent
new batch-11 discoveries.

Main artifact frozen identity, before review:

| Field | Value |
| --- | --- |
| UTF-8 bytes | 30522 |
| LF count | 768 |
| SHA256 | bee7b15994eb01608b8e98cd5b7925a965a68c18ef9f05bdf17c4f0539ed637a |
| Git blob | 59aac59a2229f6d503a004f106ddf272f9dda265 |
| Display scope | Entire main artifact, including all GD1--GD43 statements, proofs, source scopes, and failure boundary |
| New nonauthor verdict | Pending; no acceptance claimed here |

The old AR16 Gaussian small-shift bound was initially considered
as a possible new calculation, then found in the actual AR source.
It was retained only as a credited input. Likewise the constant
four in the second-moment contraction is BI8--BI9, not a new
constant of this unit. The new localization error, finite
simultaneous source widths, and paid growing path window are
stated separately.

## 2. Intake boundary and actual read scopes

Immutable repository intake:
**3f4424e14234e47fa5fc8c49252d5959a7e515cd**.
Peer files were discovered through the GitHub plugin's exact
3.3.3 work-directory listing at that commit, then fetched as full
UTF-8 bodies at the same commit. Titles and summaries selected
what to inspect but were not used as mathematical evidence.

The parent preserved its full intake tree at
scratch peer-source/batch11-intake.json and reported no own-unit
or rule changes, with 227 outside paths changed. This author used
that exact tree to compare the received blobs and local read
objects. Twenty-two source objects below were checked against
the immutable tree; zero identity mismatches were found.
This is source binding, not a proof check.

The scratch return packet
peer-source/geometry11-source-return.json preserves all eleven
full peer tool results, including source text, returned SHA and
display URL. Its derived identity packet is
peer-source/geometry11-source-identity.json. The earlier three-file
peer-source/geometry11-peer-intake.json is retained, superseded
for coverage by the eleven-file packet. These scratch packets
are audit conveniences; the durable source coordinates are the
repository commit, exact paths, and Git blobs listed below.

### 2.1 Mandatory task and own-unit continuation reads

Paths in this table are relative to this unit except AGENTS.md,
which is relative to the repository root. Identity byte counts
refer to complete files even when the actual reading was partial.
Partial scopes are not promoted to complete-file mathematical
adoption.

| File | Actual reading | Use here |
| --- | --- | --- |
| AGENTS.md | Complete, LF 1--30 | Repository rules; AGENTS2.md was not read |
| ENTRY.md | Complete, LF 1--67 | Full unit contract, ownership, continuation |
| input/problem.md | Complete, LF 1--18 | Original complete mathematical target |
| input/README.md | Complete, LF 1--23 | Input meaning and target exclusions |
| output/batch-10.md | Complete, LF 1--610 | Prior accepted state and remaining obligations |
| work/source-velocity-batch-10.md | Complete, LF 1--716 | SV10 response/defect normalization and boundary |
| msg/review-source-velocity-batch-10.md | Complete, LF 1--355 | Actual SV10 nonauthor scope and verdict |
| work/magnetic-root-measure-batch-07.md | LF 1--205 only, of 858 | MR07 finite-source normalization and finite defect floor; no fresh whole thermodynamic proof claim |
| msg/review-magnetic-root-measure-batch-07.md | LF 1--184 only, of 507 | Review scope relevant to that finite section |
| work/root-dilation-batch-09.md | LF 1--260 and 451--658 only, of 785 | RD09 normalization and response boundary; no fresh full RD09 proof claim |
| msg/review-root-dilation-batch-09.md | Complete, LF 1--389 | Actual root-dilation review and limitations |

An initial combined own-source display clipped material. The complete
batch-10 report was redisplayed, and the full SV10 main body was
restored through smaller readings, including LF 260--430,
421--485, and 480--525. Those overlapping restorations support
the complete SV10 reading above. There is no claim that a clipped
tool return by itself was fully read.

### 2.2 Peer proof and review reads

All eleven files below are under
research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/.
Every listed peer body was actually read in full, without a
line-limited file retrieval.

| ID | Exact filename | Adopted or examined scope |
| --- | --- | --- |
| AR | short-source-switching-and-gaussian-return.md | Original relative-root pair-plus-vacuum law, collision-safe switching, AR11 return and AR16 translation; not its IIC limit as a new prelimit theorem |
| AR review | review-short-source-switching-and-gaussian-return.md | Complete nonauthor review, including model, all-collision and finite-volume contracts |
| GM | gaussian-root-mass-in-the-original-current-iic.md | GM6--GM7 exact finite-source one-/two-hit bounds, repeated marks, stated complete fixed-source law passage |
| GM review | review-gaussian-root-mass-in-the-original-current-iic.md | Complete review including finite-complement versus infinite-complement distinction |
| BI | independent-iic-intersections-and-bubble-growth.md | BI8--BI9 squared-kernel contraction, BI13 translation energy; global BI16 read but not passed backwards to finite sources |
| BI review | review-independent-iic-intersections-and-bubble-growth.md | Complete actual review of BI1--BI17 |
| H | critical-bubble-hardy-growth.md | Complete proof; H2 Hardy/shell bubble lower bound adopted, H3 and H21 not required |
| H review | review-critical-bubble-hardy-growth.md | Complete review; its reviewer disclosed earlier targeted collaboration, so this is not relabeled blind |
| RBC | fixed-root-block-current-confinement-and-response.md | Complete route-selection read; different single-current block law and unpaid FK attachment |
| RBC review | review-fixed-root-block-current-confinement-and-response.md | Complete actual review; no adoption of its result needed in GD1--GD42 |
| LCN | critical-fourth-lower-bound-attempt.md | Complete failure record and adoption note, for deduplication; no new compensation estimate adopted |

The initial BI-review combined display clipped its middle.
The entire review was subsequently printed by itself. The complete
LCN body was displayed in two contiguous character slices,
0--18000 and 18000--end, of the same returned full source string.
RBC was first retrieved while looking for the actual AR source;
after inspecting its different law, the correct AR filename was
found in the exact directory metadata and fully read. No title was
silently treated as the missing AR proof.

These are actual original critical nearest-neighbor \(\mathbb Z^3\)
current statements, not planar scaling-limit results.
AR and GM themselves rely on earlier FE/ID construction contracts.
This author read their complete relevant proofs and complete
available reviews, compared the precise adopted laws and
hypotheses, and did not claim a fresh full reading of every
ancestor. In particular no infinite-complement covariance identity,
critical Fourier-density assertion, or growing-window IIC
total-variation theorem is imported.

## 3. Focused primary-source verification

Only primary mathematical papers were used to support external
technical facts. Search returns served discovery; secondary
snippets and abstracts are not premises. Official HTML was read
at explicit version URLs. The ranges below are the search tool's
rendered line coordinates, not claimed PDF-page line numbers.
No whole-paper reading or image inspection is claimed.

### ADC v4

[Aizenman--Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4).
The arXiv version is dated 2021-06-17; the paper's internal
2021-01-25 date is not a separate newer version.

| Rendered range actually examined | Adopted content and boundary |
| --- | --- |
| 326--354 | §3.2 independent-current family, (3.11) ordinary fourth switching, and (3.13) native-to-augmented probability comparison; statements read, not a fresh appendix reproof of (3.13) |
| 680--749 | Complete §5.2 infrared-bound passage, including subcritical Fourier function convergence; no summable critical two-point function is asserted |
| 1449--1483 | Proposition A.3, (A.10)--(A.11) one-/two-hit statements and displayed (A.12)--(A.16) proof with Remark A.4 |

The surrounding paper concerns four-dimensional triviality.
Only dimension-general current and infrared inputs above are used.
No four-dimensional conclusion is transferred to dimension three.
Some variable labels in the HTML rendering of A.14/A.16 are
awkward; the adopted all-collision finite-source formula is also
explicit in GM's polarization calculation and full review.
This log does not claim a visual audit of those labels or a newly
discovered error in the primary paper.

The primary comparison (3.13) is in the direction native
connection probability \(\le\) independently augmented
four-current intersection probability. Thus a lower bound on
the latter cannot furnish a native lower bound by that comparison.
The main text records this precise direction; it does not assume
an unwarranted deterministic inclusion between differently
decomposed total-current events.

### Duminil-Copin--Panis v2

[Duminil-Copin--Panis, arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2).
The version is dated 2025-01-10.

| Rendered range actually examined | Adopted content and boundary |
| --- | --- |
| 40--108 | Original finite nearest-neighbor/free-state conventions, MMS footnote, real-space infrared bound, sharp-length condition \(L(\beta_c)=\infty\) |
| 110--148 | Complete Theorem 1.3 numerical inequality (1.13) and displayed derivation (1.14)--(1.19) |
| 215--254 | Theorem 1.8 and proof (1.35)--(1.41), plus literal Remark 1.9 |

The literal Remark 1.9 yields a logarithmic lower bound on the
square of the bubble in dimension three. The stronger
\(b_R\ge c\log R\) used here is H2's separately attributed
Hardy/shell consequence of Theorem 1.3; it is not quoted as
the literal remark. H2's complete discrete-operator proof and
review were read. The known positive-quadratic repair to an
off-axis spectral shorthand is retained as a disclosed review
boundary; no standalone positive spectral measure for the
off-axis sequence is an extra premise here.

The fresh primary return data are retained in scratch
peer-source/geometry11-primary-private.json and
peer-source/geometry11-primary-fourth-private.json.
The first packet contains the discovery, initial opens,
finds and selected bounded primary returns; the second contains
the later §3.2 find return. No fresh complete Panis IIC primary
paper reading is claimed or needed by the finite-source argument.

## 4. Attempts, failures, and changes in direction

1. **Global IIC intersection did not solve the finite-source
   question.** BI16 proves that two independent complete
   sourced-plus-vacuum IICs have at least probability \(1/4\)
   of infinitely many common vertices for fixed root displacement.
   Its full proof/review explicitly does not localize intersections
   to a root-separation window. A global infinite event is not
   transferred backwards through local convergence. This branch
   instead starts from exact finite-source hit formulas and pays
   its observation-window error directly.

2. **Conservative return counting lost too much window size.**
   Initially one can charge AR11's \(C/H\) at every tested site,
   producing a volume term \(CR^3/H\), or use only
   \(\ell_R\le CR^2\). Those exploratory payments motivate
   smaller windows, but are not the final claim. Independence
   preserves the other component's hit \(G\), yielding
   \(C\ell_R/H\). Weighted Cauchy
   \(\ell_R^2\le CR^3b_R\) then makes the relative loss at
   \(R=S^{2/3},H\asymp S\) at most \(C/\sqrt{b_R}\).
   The exponent \(2/3\) is a paid observer choice, not an
   asserted anomalous or optimal critical exponent.

3. **Removing the extra vacua remains unpaid.** GD22--GD36
   use two independent pair-plus-vacuum experiments, hence four
   currents. Ordinary Binder switching uses two sourced currents.
   ADC (3.13) has the unhelpful direction for a lower bound.
   The complete LCN attempt record's augmented-minus-compensation
   identity and loop barriers were read for deduplication.
   Its old forest examples, ladder compensation examples and
   deletion-response counterexamples are not rerun or promoted
   to a theorem that the original critical model cannot work.
   No assertion such as compensation \(\le(1-\eta)\) collision
   has been proved here.

4. **Re-centering and the physical source prior remain different.**
   Each \(\mathcal Q_s\) averages the full ordered source pair and
   only then translates to its sampled first root. Prescribing
   the relative displacement of two such records is not
   conditioning the native physical roots to have that
   displacement. GD38--GD39 show that near physical roots
   occupy vanishing prior mass, but this prior estimate cannot
   simply be multiplied by GD30: a theorem conditional on each
   fixed unshifted root has not been proved. The conclusion is
   an explicit missing law comparison, not an upper bound
   on the original complete fourth defect.

5. **FK attachment was screened, not silently substituted.**
   RBC's single-current block confinement and response use a
   different endpoint law. Its FK attachment cost remains
   dependent on an unpaid contact/boundary count. This branch
   does not identify the current union component with an FK
   cluster or replace deleted-graph covariance by an unproved
   capacity comparison. No planar collision exponent or
   conditional covariance power law is assumed.

6. **A metadata-writing call failed before tool execution.**
   The first large JavaScript apply-patch orchestration used an
   unescaped Markdown code delimiter around uv run python
   inside a JavaScript template literal. It raised
   SyntaxError: Unexpected identifier 'uv' before any nested
   tool ran. It wrote no artifact. The patch was split into
   two plain template bodies and succeeded. This was a
   writing failure, not a numerical or mathematical test.

The successful current result is therefore a new finite-source
localization theorem and a precise source-prior obstruction to
one proposed transfer, while a positive scalar fourth-defect
floor remains open. This does not establish or refute the
full pure-power/conformal problem.

## 5. Validation, review handoff, and retained work

The main artifact was fully reread after its proof and source
boundary were assembled. Its new analytic inequalities were
checked for source widths \(s\ne t\), empty parity sources,
coincident roots, the internal-path interpretation, all
real scale parameters, and the order of finite-source/free-volume
passages. In GD22 the condition \(H\ge8\) and
\(|x|_\infty\le H/8\) guarantees both AR11 return hypotheses
on the inner region \(|y|_\infty\le H/4\).
All outer Gaussian observation sites are paid by the explicit
tail; the localized statistic itself is finite.

New mathematical programs: **zero**. Old checker reruns:
**zero**. No received helper script was executed.
Python was invoked only through uv run python for byte/LF,
SHA256/Git-blob bookkeeping and preservation of exact tool
return data. These identity checks are not claimed as
independent theorem verification. The 22-source comparison
against the immutable intake was performed once; no unchanged
old theorem was subjected to a redundant numerical rerun.

This branch writes only the assigned main and author-log paths
inside the owned unit, plus scratch intake/identity records.
It did not edit any other unit or rule, commit, publish, alter
indexes, send forum messages, or overwrite another branch's
uncommitted artifact. Concurrent tasks and their changes remain
available to the parent.

The nonauthor review should check the exact product-law
factorization in GD24, the Gaussian convolution/dilation facts
used to pay the shifted and tail sums, all GD28 quantifiers,
the \(R=S^{2/3}\) error calculation, and the source-prior
calculation independently. It should also verify that the
four-current versus two-current and re-rooted versus physical
source boundaries survive any batch-report summary. The
theorem is offered for such review, not self-certified by this log.

## 6. Exact source identities

For peer rows the exact filename is in §2.2 and its common base
path is stated there. For own rows the exact path is in §2.1.
Every identity below is SHA256 of the complete UTF-8 source
bytes and the corresponding Git blob; LF is a literal newline
count. Peer returned blobs and computed blobs agreed.

### 6.1 Peer source identities

| Source | Bytes | LF | SHA256 | Git blob |
| --- | ---: | ---: | --- | --- |
| BI | 14380 | 224 | 4079e82b41685ae7c4fc2bcb6356f08527218278f3b8d6cdd0c9f3f7b01011d4 | 93134d8bc2b34dfc4e82f9706c5519e8ea33e785 |
| GM | 15140 | 201 | 5e7706540675a77c3a7ebb157c943d22cadf7fc04ff8a1060f62268e34814d75 | 6f15078051f2ec33aea6da8f1c5ada7d7790233f |
| BI review | 15430 | 102 | b957a6ea058cf8c44396ec52ae5f958af1ed5d1850e04f5267507e7a10c2a2ba | 25a877ec76fc3c01c4cb071718d4acd21986792b |
| GM review | 18212 | 114 | 6e42e23f22367fd1d088e56fc25f2bd38ac19e47baed7baebf5e4b36fb001493 | ceb78ce7dd4c5d6444e8fcf3f187f56ae5095edb |
| RBC | 14075 | 183 | 74c6e15a53d3ce332900163f5b112779d034ce9d8e43f0079a425ee816efd4e1 | 57fcb9c28c9aae789dba80fefa7b4c3e5cbb25d2 |
| RBC review | 15110 | 157 | 27314fa11eac7a5b2efed24353d3902491389d634a8c6c38f478685149612ea1 | 4b32e8f6e829ecb1d25d749750b2b1fff3de873b |
| LCN | 28536 | 657 | e44da8db8934dba05ec7cbc3b71b410fcdff91d2d0accccc17e7f494f4ea38ed | 93cab85a1f115e4af4f5e263c8646bd757e7d915 |
| AR | 16698 | 197 | 4bc147439dd2156c94c8ab8127ba003992215674924ab32c3617e0108fbfa1cf | c83d3accddd439d086126f9445d7285366a66b03 |
| AR review | 19293 | 116 | d68be8eba93252372ea3044214759e40ac590792e47d08425095336d404c431a | 11119708e6e7a1fe94b92e4fb471a5176be1e412 |
| H | 10546 | 264 | 3ee408346c6e3a7f8882b1a16e6b8a5f4cb12cc6a6f82d516772c6e71fc33669 | fc7b6a9e885b49b49d32bb7dbfece789aa22b1da |
| H review | 17201 | 374 | eb0e9f21c17d3082131113f2e1d7cc3785827ce571db237daff74fa3b6529b25 | 1ac8e108bdd66cf4eb26aabae48a1ec70af15276 |

### 6.2 Own and rule source identities

| Source | Bytes | LF | SHA256 | Git blob |
| --- | ---: | ---: | --- | --- |
| AGENTS.md | 997 | 30 | afe333ebbc3f829b825e8687cf14fe4281a03f577c9cb0444e46990ce3ec6a92 | a25aef365903faa0f4faed1f8b6255385620b25d |
| ENTRY.md | 5816 | 67 | 471b2d52640ec38dbb82e64e6c6eefd8a5f4031ec5de36b70b9b58c6d0868b0e | c411bc3b5a7f939a50d693eaf7897f673f6dc794 |
| input/problem.md | 2354 | 18 | 331b5e45222299eabc7162dc4603c882bae5ebcbda9097b5e1d1ba71caa91634 | 30a1064c0386821a8a3653fa52eb0e8791b92a76 |
| input/README.md | 2334 | 23 | 0bfd120b79892c607e5faab144f4ba86888522cf0c81abeeaf0bad13ec1c9238 | ae0f26ac702bcf51efb3c8ceb0fb68e19135efc8 |
| output/batch-10.md | 23967 | 610 | b7bd949ebe9265eb33ebd41facbf715b92ec5f6279e137dacbe53ec80b0df1f5 | defb34d4df9db1183e641788fe348e1da550bc38 |
| work/source-velocity-batch-10.md | 26808 | 716 | d929516892aa286ce51000cb27b948a186c1b8eb1c95b738f9e28c96619630c5 | e4727465f17297a44c7da54300925ba40af78c83 |
| msg/review-source-velocity-batch-10.md | 16531 | 355 | 19a52e9709fd1b1a7c12d38a462aa954790b07bca75942011cc415d241977231 | 5756d72f17a82ee4e0a53948a17e64e8d31df657 |
| work/magnetic-root-measure-batch-07.md | 36456 | 858 | b4afecbf15e2514287426080bbbbb5dced09df8aa6b3e6bd81ed701fd773f9e3 | c7bd273ae8ea70851906ae75f338b375192505ce |
| msg/review-magnetic-root-measure-batch-07.md | 23923 | 507 | b01f1166d38dbe44ce868a63d6f29fd0ff4b47b23e0935d462a54382be44aa21 | 1ee9782ea34af1174e70216b092af9766ff27f27 |
| work/root-dilation-batch-09.md | 30180 | 785 | 08d372eda41da958007fcdeda3cfee5ca3a421dd53085dd20d69fa6d9a7f3582 | 848916f16eb5b3327a2efb78b4341c4bca61eaa9 |
| msg/review-root-dilation-batch-09.md | 18221 | 389 | 5053bf0bf894caa57e5e048264e131994f3558f78069cdba91af3b39932b1b75 | bc48f5e1c15d897be3bf3247added25709b2ebab |

