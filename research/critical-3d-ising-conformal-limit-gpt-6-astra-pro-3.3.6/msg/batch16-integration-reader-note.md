# B16 integration report: limited source-to-summary reader note

Unit: Ising 3.3.6. Reader: b16_posterior / Lacia. Date: 2026-10-09 UTC.

This is a bounded editorial and mathematical-summary reading of the integration report. It is not a complete independent mathematical review of CF, MC or HO, supplies no additional author-manuscript review vote, and does not certify an unread final report revision. The reader is the HO author. All three author manuscripts, their freezes, navigation files and the scratch report stayed unchanged during this reading.

## Exact report and reading scope

The complete report draft named batch16-report-draft.md in the session scratch directory was read from its actual first to last byte. Its identity is 25,168 UTF-8 bytes /323 LF /0 CR, ending in LF, SHA256 6eb7d242b600b03b1e050fabecce826a534d73d5293e415a6443f2280b322cfd, Git blob 198ae354b07f04d7112c96948ad4f3514ea931ea. The coordinator will preserve that exact original text in the originals field of input/batch16-integration-revision.json and place the revised report at output/batch-16.md. This note names those repository destinations without inventing an accessible repository link to the scratch draft.

The draft's then-current statement that CF had a complete PASS review while MC and HO were frozen and awaiting their separate full reviews was treated as a historical integration state. Final review and publication status must be updated only from actual completed reports and an actual resulting commit. No pending MC or HO review was opened for this task.

The exact source-to-summary comparison used these actual texts and scopes:

| Source | Exact identity | Actual scope of this limited reading |
| --- | --- | --- |
| work/batch16-cycle-retained-margin-counterexample.md | 23,164 bytes /438 LF; SHA256 98111d27e882778e97aaf72c5a9929b7f36f3e2c89e658ec6f803130f5efb337 | LF1–114 and LF169–438, read completely in bounded segments. These cover the source/normalization, constant-mode formulas, displayed fourth-deficit formula, rational sign, physical cone, dense family, persistence, articulation requirement, failure records and declared attribution. The omitted transfer-derivative interior LF115–168 was not fully reviewed. |
| work/batch16-magnetic-crossover-boundary.md | 31,130 bytes /466 LF; SHA256 dd80873419d373b647ff45be5b98b74cb40cb87406c5a330d121484ceba32cc3 | LF1–182, LF184–410 and LF446–454, read completely. These cover every mathematical statement summarized in the report: original field, crossover, necessary all-scale cost, boundary envelope and order of comparisons, radius, density selection, finite-input certificate and source/verification boundary. The separate scaling diagnosis was only seen in targeted search snippets and was not fully reviewed. |
| work/batch16-posterior-off-diagonal.md | 33,792 bytes /535 LF; SHA256 db6f4c965822ed6e90bb66bd57b9c189551f55b9126c29d8f3caba4e1b75ff2a | Entire final author text had been read before the exact author freeze and its unchanged identity was checked here. Report statements were compared to HO1–HO39 and their stated source, finite/countable-record and critical-scale scope. This is author-side summary checking, not a nonparticipant review of HO. |
| msg/batch16-review-cycle-retained-margin.md | Completed root review, 16,876 bytes /196 LF; SHA256 a858d4646e05f3b48327c86f5600d3662b21649e84a6a58e5070dc92c02c2dce | Only LF67–88 plus targeted ratio-search snippets were read, solely to locate the report's additional exact upper ratio bound 2.0008. That range explicitly records the completed review's rational bracket. No new verification program was executed and no full extra review is claimed. |
| input/problem.md | 2,354 bytes /18 LF; SHA256 331b5e45222299eabc7162dc4603c882bae5ebcbda9097b5e1d1ba71caa91634 | Entire formal problem and both precision/scope paragraphs freshly read to check the report's remaining obligations. |

Heading and label searches routed the bounded reads above. A search named a nonexistent guessed reviewer-output filename alongside existing files; it returned useful matches from the existing completed review and a missing-file diagnostic. The actual bracket was then read directly in that completed review. No guessed artifact was treated as a source. Large exact integer snippets returned from the already saved author certificate were not represented as a full new reading of that output.

The report's repository-wide tree counts, starting-file count, historical publication receipts and future nonforce publication procedure were outside this source-to-summary assignment. They remain coordinator evidence, not independently revalidated operational claims by this reader.

## Required exact report corrections

1. **Compensation is a non-strict necessary bound.** Draft LF96 says a uniform coefficient must exceed alpha_req. CF30 proves alpha at least alpha_req, with alpha_req strictly greater than 2.002. Replace the introductory words by “must be at least” and retain the displayed value and its strict lower bound. Equality with the exact example's ratio is not excluded by that example. This changes no author theorem.

2. **Repair both parity subscripts.** Draft LF224–227 literally contains a brace followed by an LF and the text “m even”, and the analogous “m odd”. Both must be replaced by valid parity labels using \(\mathrm{even}\) and \(\mathrm{odd}\). The original draft has zero CR bytes; the original LF sequences must be preserved in the integration archive as they actually exist. The intended exact polynomials are
\[
D=\sum_{\substack{B\subset I\\ |B|\ \mathrm{even}}}m_B^2T_B,\qquad
N=\sum_{\substack{B\subset I\\ |B|\ \mathrm{odd}}}U_B^2T_B.
\]

3. **Define the truncated susceptibility.** The draft uses chi(R) repeatedly without giving its definition. Add
\[
G(x)=E(\sigma_0\sigma_x),\qquad
\chi(R)=\sum_{|x|_\infty\le\lfloor R\rfloor}G(x).
\]
This is MC1's truncated susceptibility. It must not be confused with the infinite critical susceptibility, which diverges. This definition makes the all-real-scale necessary lower bound unambiguous.

4. **Retain the stated positive row parameter.** In the HO summary, make the range explicitly \(0<\rho<1/\sqrt3\), as in HO6. The actual zero-correlation case is included by choosing a positive upper parameter; the explicit constants need not be interpreted at a zero denominator in their displayed definitions.

The coordinator accepted these corrections during the reading. This note records the original issues and proposed exact scope; it does not claim that a later final file had already incorporated them when this note was written.

## Small scope and notation clarifications recommended

The remaining summaries have the intended hypotheses in context, but the following short additions make them unambiguous as standalone statements.

* Describe the finite HO experiment explicitly as zero-field free pair Ising with a nonzero nonnegative source, so \(C>0\), and put \(a=0\) if there are fewer than two observed sites. These are the actual HO assumptions and convention.
* Before the boundary envelope, define \(\Lambda_L=[-L,L]^3\cap\mathbb Z^3\), \(W_{S,R}=\sum_{x\in S}w_R(x)\), and \(B_{R,L}(S)=\sum_{x,y\in S}w_R(x)w_R(y)Q_L(y-x)\). The source scale R can then be suppressed consistently in a displayed \(W_S\) if desired.
* In the final research allocation, qualify the posterior lower-certificate route by its independent local symmetric q-only experiment. HO does not exclude unrelated raw-spin, nonlocal-input or adaptive experiments merely because their physical sites satisfy the same pair-correlation geometry.
* Clarify the CF source sentence as full CB main and review, together with CC Sections 1–4 and the corresponding review Sections 1–4. The CF author records precisely those fresh CC scopes. Calling the existing reviews complete is not itself false, but should not suggest a new whole-file CC reading in the CF branch.

## Comparison findings

Subject to the exact corrections above, the report preserves the three distinct meanings of information and fourth deficit. CF uses raw \(K=(3C^2-EX^4)/2\), while \(K/C^2=\delta\). Its \(\mathcal E/C^2\) is a linear overlap projection. HO uses the complete conditional expectation of \(XX'/C\). The report does not identify those two projections or replace their original covariance and variance.

The CF parameter choice, common positive division by \(F^4\), all three displayed formulas, strict sign certificate and positive source-cone membership agree with the author statement. Its fixed-circumference family changes finite graph size and coupling and is correctly kept separate from the original critical cubic limit. The persistence under source-free subdivision and attached trees, survival of the retained coefficient three and bare-cycle inequality, and rejection of the negative-articulation amplification are accurately summarized. The draft's upper ratio 2.0008 is supported by the completed root review's exact bracket, not merely its decimal approximation.

The MC source variance, dimensionless field convention, infimum/plateau definition and field-to-Binder coefficients agree with MC1–MC16. Bounded crossover is correctly equivalent only to the stated fixed-amplitude homogeneous comparator. The all-scale susceptibility lower bound is necessary and is not called sufficient. No nonexistent low-susceptibility subsequence is asserted. The boundary proof order is correctly FKG, then GKS graph/field completion, then GHS on the covariance derivative. The coefficient eta/16 is in the present deficit normalization. The report does not use the false domain covariance comparison or infer a boundary-amplitude bound from the radius bracket alone. Positive lower logarithmic density is not upgraded to bounded gaps or an all-scale linear radius.

The HO report preserves the actual finite source and density polynomial, distinct physical labels, correct grouping before geometry, algebraic cycle majorant and conditional-amplitude fourth-moment step. Its row/trace restrictions remain explicit; its countable density is constructed from uniformly bounded finite-prefix densities. Fixed-source and fixed-scale record limits precede the critical-scale passage. The hard-window size, spacing, maximal-correlation order, squared posterior error, relative source allocation and J/delta bounds match HO. The retained-domain statement is about fresh ordinary free replicas on the same actual current-made domain. An upper bound on odd information is not mislabeled as an upper bound on the physical deficit.

The CF failed first candidate and subsequent two distinct checks are kept in their declared order. The HO single new finite check and MC's lack of a mathematical computation are correctly distinguished. Prior RS, NLC, 3.3.9 boundary/density mechanisms and the partially read QVL/SRT/sparse candidates retain their separate attribution and reading boundaries. No unpublished peer assertion is promoted merely from its filename or hash.

## Original target and limited verdict

The opening obligation paragraph and final research-allocation section preserve the original proposition's full scope: one exponent in (1/2,1), one positive normalization constant, the fixed-power lattice field, convergence without subsequences through every real mesh, all finite real-Schwartz mixed moments, a non-Gaussian scalar test, the full stated OS axioms and clustering, smooth separated n-point functions, the exactly normalized Riesz two-point function, and Möbius covariance on every distinct finite tuple with finite images. This includes special conformal transformations and does not reduce the target to similarities. No variance-normalized one-source limit is declared to solve that proposition.

**Limited verdict:** the source-to-summary comparison is satisfactory subject to the four required report edits and the listed scope clarifications. No change to any frozen mathematical author conclusion is requested. The next physical estimates, their unpaid boundary/even-sector costs, and the original conformal goal remain accurately separated. Acceptance of the revised report requires checking its actual replacements against the preserved original; this note supplies no extra independent review vote for any of the three author manuscripts.
