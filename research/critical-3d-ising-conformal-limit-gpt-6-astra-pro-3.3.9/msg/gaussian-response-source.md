# Batch 09 handoff: original Gaussian-correlation sources and actual source response

Unit: **Ising 3.3.9**. Author: Lacia / `patch_response`. Date: 2026-10-09.

## 1. Frozen deliverable and adoption status

The new mathematical manuscript is `work/gaussian-response-source.md`.

| Identity | Value |
|---|---|
| Bytes | 18,399 |
| LF count | 433 |
| SHA256 | `fb6a56e40bda923d46f7bdd4eafb1ebfd48df392f3d46f273dc6712aa2064dce` |
| Git blob | `2cd0b4f79089aec7018c0809806f3afbba44d07f` |

The assigned entry documents, including the complete own `ENTRY.md`, `input/problem.md`, `input/README.md` and repository `AGENTS.md`, were read in full at the start of this batch. `AGENTS2` was not read. The parent supplied previous published head `f9c68afedf7071bc7c718cbdfdea2b9ce52cad5d` and new read-only frontier `96ba7624f113684ccb593facf70e3261f019304d`. This branch wrote only this handoff and its new manuscript before the separately assigned radial-source review. No other unit was modified, no finite-search experiment was repeated, and no publication or external message was sent by this branch.

GSR1--31 are proved finite statements and an analytic counterexample. GSR32--35 record source scope and a precise invalid inference; general EF13 remains unpaid here. The parent reported a complete independent mathematical PASS of the frozen manuscript and a matching independent reading of Newman's original Section 3. A separate formal review file is to be written by that nonauthor; this handoff is the author's record.

## 2. What is new and what was already available

For one fixed zero-field ferromagnetic pair-Ising law, let `0 <= w^- <= w^+`, `V=E(M_+)^2`, `v=E(M_-)^2`, and `d=1-v/V`. With each final source normalized by its own variance, GSR5 proves at every real `t`:

- pressure difference at most `d t^2/2`;
- actual magnetization difference at most `d |t|`;
- actual susceptibility difference at most `d+4|t| sqrt(d)`;
- magnetic relative-entropy difference at most `d t^2/2`.

GSR26 sums these into `epsilon(1+T+T^2)+4T sqrt(epsilon)` whenever `d <= epsilon`. Hence any `T=o(epsilon^(-1/2))` is a uniform actual-response window. The two independent spins in GSR29--31 show a strictly positive pressure and entropy discrepancy at `t=c/sqrt(d)`: the limits are `log cosh(c)` and `c tanh(c)-log cosh(c)`. This is a symbolic proof with no numerical input.

The pressure interpolation itself is the ordered-weight extension of old DG17. The manuscript explicitly credits `work/deletion-geometry.md`, DG16--22, and does not present pressure source erasure as a new result. The additions are direct differentiation of the actual response functions, the all-real centered-tilt bound used in susceptibility, the normalization argument that preserves interval widths, and the joint polynomial window with its endpoint obstruction.

Only the source changes in this theorem. The more general ordered-coupling comparison in `work/patch-response.md`, PR31--36, still has its established logarithmic window. GSR26 does not erase couplings, identify a conditional source with an actual magnetic source, or supply a critical patch amplitude. In particular, `q >= c_f > 0` alone is not the small-loss assumption `d -> 0`.

## 3. Primary-source acquisition and exact reading record

No article text is copied into the repository. The manuscript uses short mathematical statements, the author's own new proof, and exact source locations. No direct quotation was needed.

### 3.1 Newman 1975: original PDF obtained, relevant proof read

**Bibliography:** C. M. Newman, *Gaussian correlation inequalities for ferromagnets*, Z. Wahrscheinlichkeitstheorie verw. Gebiete 33 (1975), 75--93, DOI `10.1007/BF00538350`.

- DOI/landing: <https://link.springer.com/article/10.1007/BF00538350>.
- Successful original 19-page PDF: <https://link.springer.com/content/pdf/10.1007/BF00538350.pdf>.
- The landing page showed a subscription preview, while the direct publisher PDF was returned normally through the retrieval tool. No credential, browser session or access-control workaround was used.
- Read in full: Sections 1--3, including every theorem and the complete graph-counting proof; Section 5 and its proof.
- Additional reading: Section 4 definitions, Theorems 6--8 and the associated scope/proofs/strong-derivative convention. No claim of a full independent audit of all later Section 4 examples is made.
- Original-page images checked: printed pp. 80, 81, 82, 83, 84 and 87. In particular, the conjectural status of (3.11), the multigraph counting and the distinction between normalized and unnormalized notation were checked against the original pages.

The compact adopted scope is recorded once in GSR32--33. The nonnegative-field boundary follows either from the stated finite result or continuity from strictly positive fields. Repeated marked occurrences are explicitly permitted. The negative conclusion in GSR34--35 is an independently written product-rule calculation, not a claim that the article disproves EF13. The author's publication listing was used only as a bibliographic locator, not as theorem evidence.

### 3.2 Lebowitz 1974: original author archive obtained

**Bibliography:** J. L. Lebowitz, *GHS and other inequalities*, Commun. Math. Phys. 35 (1974), 87--92, DOI `10.1007/BF01646608`.

- Successful original six-page PDF: <https://cmsr.rutgers.edu/images/people/lebowitz_joel/publications-archived/jll.pub_101.pdf>.
- Entire text read; original-page images for printed pp. 89--91 checked, including formulas omitted by OCR.
- The unsuccessful unarchived author path was <https://cmsr.rutgers.edu/images/people/lebowitz_joel/publications/jll.pub_101.pdf> (404).
- The publisher PDF route redirected to the subscription landing page; its metadata was not used as a proof substitute.

The adopted input is precisely finite pair-Ising GHS with nonnegative fields, together with FKG/GKS as specified in GSR7. The duplicate-spin proof's active-set FKG argument was read; no general connected odd-source comparison was extracted or assumed. The current manuscript separately derives the repeated-index cases needed for linear sources in GSR8.

### 3.3 Sylvester 1975: author's uploaded text obtained; appendix read

**Bibliography:** G. S. Sylvester, *Representations and inequalities for Ising model Ursell functions*, Commun. Math. Phys. 42 (1975), 209--220, DOI `10.1007/BF01608973`.

- Successful author-uploaded article text: <https://www.researchgate.net/publication/38328356_Representations_and_inequalities_for_Ising_model_Ursell_functions>.
- The page identified the upload as by the author, dated 26 March 2015. The article body, rather than its abstract alone, was returned.
- Read: the introduction and finite-model scope; the complete Appendix, printed pp. 219--220, including the proof associated with (A.1)--(A.2).
- Not claimed: a complete reading of Sections 2--4 or visual verification of an original PDF. The PDF download link failed, and one displayed appendix formula was degraded in text extraction.
- Failed access paths also included the publisher PDF route, CERN record 697527, and attempted Euclid record/download access. These yielded no proof input; none was retried as if metadata sufficed.

The appendix confirms the unnormalized bipartition scope. Its path-flip cancellation was checked against the clean original Newman proof. No normalized higher coupling derivative or general sign rule was adopted from the abstract or the unreviewed sections.

### 3.4 Brydges--Fröhlich--Spencer: original preprint obtained; relevant section read

**Source:** D. Brydges, J. Fröhlich and T. Spencer, *The Random Walk Representation of Classical Spin Systems and Correlation Inequalities*, IHES/P/81/44.

- Successful 59-page original preprint: <https://repo-archives.ihes.fr/FONDS_IHES/I_Prepublications/FROHLICH/1981-2002/P_81_44/P_81_44_web.pdf>.
- Read: introduction/model and Theorem 2.2 scope; Section 5 in full, including the proof, on printed pp. 45--48. All four relevant original-page images were checked.
- No complete reading of all 59 pages is claimed.

The relevant result concerns raw Gaussian domination for positive-coefficient polynomial tests in the specified continuous-spin potential class. Its test-function derivative is not a coupling derivative, and its right side is not the connected energy comparison GSR35. It supplies no adopted improvement over the finite GHS input used in Theorem 1.

### 3.5 Located but not promoted to proof inputs

The search also returned *Monotonicity of Ursell functions* (Camia--Jiang--Newman, arXiv `2207.12247`, publisher DOI `10.1007/s00220-023-04693-x`). Only the returned abstract/reference metadata was consulted in this batch. The previously unresolved general-first-zero/source chain was not reopened or silently repaired. No claimed three-dimensional amplitude, general EF13 result or source-scale condition was taken from this lead. Search-result summaries, publication lists and secondary mirrors served only as locators.

## 4. Proof and scope checks for independent review

The proof can be reconstructed in five finite steps.

1. For every interpolation source `X_s`, GHS gives `0 <= p_s''(r) <= E X_s^2 <= 1` at `r >= 0`. Zero-field spin reversal extends the same bound to all `r in R`. Taylor integration therefore controls a negative increment even when it crosses zero. The resulting centered tilted fourth moment is bounded by `16(E X_s^2)^2` using a tail integral, and the absolute third cumulant is at most `4(E X_s^2)^(3/2)`.
2. For `D=(M_+-M_-)/sqrt(V)`, positivity gives `b=E D^2 <= d` and `integral_0^1 E(X_sD) ds=d/2`. `D` has nonnegative coefficients but is not pointwise positive. GHS bounds its tilted variance by `b`.
3. GSR15 differentiates all four actual response functions under the source interpolation. In particular, susceptibility has both `2 Cov_t(X_s,D)` and `t kappa_3_t(X_s,X_s,D)`; entropy has exactly `t^2 Cov_t(X_s,D)`. No pressure inequality is differentiated.
4. The centered fourth moment and tilted `Var(D)` give the susceptibility interval `[-4t sqrt(b),d]` at the common raw field. Own-normalization contributes the different interval `[-d,4q(1-sqrt(q))t]`. Adding these intervals gives GSR25 and then GSR5.
5. Pressure, magnetization and entropy use a common interval above the same `Z` value; their final error is the interval width, not twice that width. The two-spin endpoint proof checks the scale without introducing any new graph limit.

Important boundaries are explicit: zero-field original law; finite pair interactions; arbitrary positive source support; no mixed-sign field-ray assertion; raw `h` versus normalized `t`; `d=0` handled directly; nonzero smaller source for its normalization. Repeated source labels, the sign of susceptibility, and the absence of a patch-amplitude conclusion are also stated in the manuscript.

## 5. Next use

The original Newman PDF is now a resolved source-acquisition lead. Its strong unnormalized results should not be reread as normalized EF13 without a new argument paying GSR34. The useful new quantitative input is GSR26 for source truncation or approximation **within one law**. Applying it to a particular critical source requires an actual small variance-loss bound for that source change. A genuine free-patch fourth-amplitude or complementary-graph pressure cost still requires a separate mechanism.
