# Independent review of strong-to-weak source-coefficient summation

Adopted in Ising 3.3.3 batch99 for the [QNC manuscript](../../../../gaussian-interface/own99-intake/sources/strong-to-weak-source-coefficient-summation.md). This is native_query_intake's complete new nonauthor review; all ancestor roles and reading limits remain intact. Only this two-line navigation was added. See the [report](../../../../../output/continuation-strong-weak-quotient-2026-10-09.md), [source audit](../../../../strong-weak-quotient-source-audit.md) and [exact originals](../../../../strong-weak-quotient-intake/frozen-manuscripts.json).

Unit Ising 3.3.3. Reviewer: native_query_intake, complete independent nonauthor review. Research date: 2026-10-09 UTC.

**Verdict: PASS for QNC-v1, all QNC1--QNC24 and all unnumbered proofs, at the exact author freezes below. Mandatory mathematical or editorial changes: none.** The result is the stated finite and complete-countable physical-quotient comparison and its same-SQ plane corollary. It does not prove a native positive floor, a positive fourth-deficit amplitude, a raw paired-record theorem or the original non-Gaussian conformal scaling-limit conjunction.

## 1. Exact objects, complete reading and independence

The reviewer fetched both actual author blobs in full and independently reproduced their UTF-8 bytes, LF counts, SHA-256 and Git blob SHA-1. Both have CR count zero and a final LF.

| Author object | Bytes / LF | SHA-256 | Git blob |
|---|---:|---|---|
| strong-to-weak-source-coefficient-summation.md | 21,078 / 273 | 364b226e44350fd63316724510e1f69b4fca81075f757804cd1554578c4811df | 14a0df88856a0cd747fde2e496121d5ad2fef694 |
| source-and-freeze.json | 25,133 / 345 | 103d2898ab461b23aaaa62a7956b3c59825dd9a6e4adc53d624eae13eb72b4b9 | e0bce366f2881d236a185eb84063db8e4a5e5f0a |

The entire 273-LF main text was read in one untruncated output. The entire metadata was read in two contiguous character ranges, 0--14999 and 15000--25132, including its author-role, source-scope, historical-status and embedded identity-code fields. Embedded author/helper code was read as text and was not executed. The reported author final full-readback time, 2026-10-09 01:11:32 UTC, is coordinator provenance; this reviewer independently verified the actual immutable contents and identities, not that earlier wall-clock event.

The authors are review_native_initial_cost and root. Root's strong-end composition, density-sum comparison and degree-sensitive source cap are substantive authorship. The other author's checks and completed proof are also authorship; neither supplies an independent review of QNC. This reviewer previously performed only a separate P28/P29/FRA/RBC source intake and did not participate in the QNC derivation, propose its new estimates or repair its proof. The QNC manuscripts were received only after their author freeze. This review supplies no new theorem, extension or replacement argument to the authors.

The actual root AGENTS.md, blob a25aef365903faa0f4faed1f8b6255385620b25d, was completely read in the preceding intake and its identical applicable tree identity was checked here. AGENTS2.md was not read. No existing author, reviewer or peer object is modified.

## 2. QNC1--QNC5: original experiment and true reference densities

The target definitions retain the same original pair-Ising law, nonnegative source, variance V and two independent replicas. Zero-field symmetry gives E d=0, while the definition with the original variance gives E(m-1)=0. The source insertions are functions of the full allocation q by conditional expectation, not substitute independent signs.

For a fixed pair of physical spins, the quotient (absolute output values, product of output signs) removes exactly the common local orientation. Its conditional kernel therefore depends only on their product q_x. First conditioning on both full spin fields gives a product of independent copied noise kernels; since each factor already depends only on q, that product remains the conditional kernel given q. Repeated physical sites retain distinct independent noises and do not invalidate this argument.

One may represent a copied quotient kernel by giving the two raw local signs an independent uniform common orientation. Its density relative to two independent unbiased one-spin Gaussian-mixture outputs is 1+q_x T_i. This is a device to represent the quotient, not a claim about the original unquotiented joint spin record. Consequently QNC3 is the actual output density and signed source density after pushing forward to the quotient. The complete finite posterior is exactly the integral N^2/D under the displayed mixture reference. Equivalently, the squared posterior (N/D)^2 is integrated under the actual output D times that reference. Neither integrand is silently moved to another measure.

The local reference variables T_i are independent and symmetric. PAI's original one-spin filtering computation gives b(rho)<=min(rho,1), and independence of its two reference factors gives E T_i^2=b(rho_i)^2. These facts hold with copied physical labels because the reference noise coordinates, rather than the latent spin labels, index the product measure.

All finite hypotheses are retained: nonnegative physical precisions, rho+<=rho0<1, the exact coordinatewise weak/strong ratio, e_i<=1/4, and the operator radius r<1 at t_i=atanh(2e_i). The factor two belongs to a coefficient majorant and is distinct from the physical precision ratio. A positive Hilbert--Schmidt cost H is allowed to be large.

## 3. QNC7--QNC11: repeated-label source caps and degree payment

Replica independence directly gives the three coefficient identities in QNC7. Conditional expectation defining d or m can be removed against any q-monomial, so the remaining expressions are ordinary spin moments. The formal labels are reduced only inside their spin products. Empty centered coefficients and the wrong global parity sectors vanish.

The stated old caps are valid. For the odd source, Cauchy--Schwarz and sigma_S squared equal to one give b_o<=1. For the even source, GKS and nonnegative w give nonnegative covariance, while X^2>=0 and sigma_S<=1 give E(X^2 sigma_S)/V<=1. Multiplication by G_S in [0,1] gives b_e<=G_S(1-G_S)<=1/4. These are coefficient statements, not pointwise positivity of the signed source functions.

The stronger degree-sensitive caps follow from the actual DL inequalities. For an odd formal list of length n, first-root pairing gives
\[
 E(X\sigma_S)\le\sum_{a=1}^n F_{x_a}G_{S\setminus a}
 \le n\sqrt{Vs_*}.
\]
Its square divided by V is at most n^2 s_*. For an even formal list, the connected two-source bound gives
\[
 \operatorname{Cov}(X^2,\sigma_S)
 \le 2\sum_{a<b}F_{x_a}F_{x_b}G_{S\setminus\{a,b\}}
 \le n(n-1)Vs_*.
\]
The additional replica factor is at most one. Formal repeated labels are allowed by DL7--9, including repetitions involving a physical source site. Each residual correlation remains in [0,1]. No distinct-site assumption is introduced.

Nonnegativity now proves b_h(S)^2<=n^2 s_* b_h(S). The elementary integer bound n^2<=2^(n+1) is valid at n=0,1,2,3 and propagates because ((n+1)/n)^2<2 for n>=3. Hence the squared coefficient can be paid by 2s_* and a factor two in each subset weight. The empty term remains zero.

For t_i=atanh(2e_i), the finite product/exponential identity QNC10 is exact. Its scalar factor c_(2e) is in (0,1]. Both signed-source exponential expectations are nonnegative: expand the finite spin exponential and use the nonnegative source coefficients for every formal power-series repetition. Thus discarding c_(2e) has the asserted upper-bound direction despite the source functions having both signs. This checks every equality and inequality in QNC11. The source factor is s_*a; it is not the finer sum e_i(F_i^2/V)^2.

## 4. QNC12--QNC14: the density sum and the correct Gaussian operator

Orthogonality under the product mixture reference gives the exact strong L2 sums in QNC8. Independent channel copies stay independent in this calculation even if their physical labels coincide. In the density sum the squared allocation coefficient is G_S^4. The inequalities
\[
 G_S^4\le G_S^2,\qquad e_S\le(2e)_S
\]
are valid for every formal subset, including the empty one. The remaining product has expectation c_(2e) E exp(sum t_i q_i), so its positive expectation is bounded by the exponential expectation. This is QNC12. There is no Wick inequality for a four-replica product field in this step.

The further comparison uses DL's original spin Wick recursion for the base moment, its first-root source inequality for d and its connected two-source inequality for m-1. For the even source, the Gaussian majorant is a connected covariance, multiplied by the other replica's Gaussian moment. It is not produced by subtracting unrelated moment upper bounds. All power-series coefficients needed at nonnegative t have the required nonnegative comparison.

The finite covariance realization may use separate source coordinates and copied observation coordinates, with t zero on the former and source weights zero on the latter. Identical physical labels then give duplicate rows of a positive semidefinite covariance, which is allowed. The original variance remains w^T Gamma w=V. The nonzero spectra of B=Gamma^(1/2)D_t Gamma^(1/2) and T=D_sqrt(t) G_I D_sqrt(t) agree, including singular covariance. The source vector z has norm one and satisfies z^T Bz=a.

Diagonalizing the standard-Gaussian bilinear tilt yields exactly the determinant and two resolvents in QNC13. Since 0<=B<=rI with r<1, their source factors satisfy
\[
 z^TB(I-B^2)^{-1}z\le a/(1-r^2),\qquad
 z^TB^2(I-B^2)^{-1}z\le ar/(1-r^2).
\]
The latter uses B^2<=rB, not an extra smallness assumption on H. The determinant estimate follows by applying -log(1-x)<=x/(1-r^2) to each squared eigenvalue, giving log Z<=H/[2(1-r^2)].

The Gaussian bilinear exponential with polynomial source insertions is absolutely integrable in this domain. The absolute bilinear form is bounded by the sum of the two corresponding half quadratic forms; strict r<1 gives an integrability margin for the polynomial factors. This justifies summing the coefficient comparison. QNC14 therefore has exactly the displayed factors 2s_*a and 2s_*ar. H is the squared Hilbert--Schmidt norm of the spin-G operator; its summand contains G^2. It is not the Hilbert--Schmidt cost of the overlap-G^2 operator, whose summand would contain G^4.

## 5. QNC15 and QNC6: the actual moving-reference denominator bridge

The reviewer freshly read the complete QNB proof rather than substituting its review status. It applies to these unchanged q priors and signed centered targets. Its common OU flow acts on the balanced local-orientation representation, the actual output, its signed source measure and the mixture reference. The coordinatewise quotient is preserved by equivariance. The changing reference has Hessian at least cI, where c=1-rho0.

The relative-density power calculus includes the time derivative of that reference. Its reverse norm curve p'=2c(p-1), starting at p=1/2, reaches p=-2 at log(6)/(2c); the forward curve starting at p=2 reaches p=7 at the same time. The latter also controls L4. QNB justifies crossing p=0 with its finite-coordinate exponential lower bound and treats a signed source numerator by a positive majorant, so no positivity of m-1 is needed.

Writing B+=E(D_+^2) and S_h+=E(N_(+,h)^2), the reverse norm inequality and
\[
 1\le(E\sqrt{D_+})^{2/3}(ED_+^2)^{1/3}
\]
give E(D_-^-2)<=(B+)^2. Actual-denominator Holder and the forward source estimate give J_-(h)<=S_h+ B+. Further coordinatewise degradation preserves these bounds by reference Jensen and actual conditional projection. These are precisely the hypotheses and inequalities imported in QNC15.

Each of B+ and the source sum has at most one factor Z from QNC14. Their product, or (B+) squared, is therefore bounded by exp(H/(1-r^2)), proving every factor in QNC6. The inverse moment is under the weak product-mixture reference. It is not inferred from a denominator-free projection or from a raw-output comparison.

The degenerate cases cause no division problem. Empty or wholly zero effective observations have D=1 and zero centered source posterior. If r=0, the positive observation operator vanishes. If a=0, the two source bounds vanish. The proof never divides by a, r or s_*.

## 6. Fixed physical sources, actual critical state and countable completion

For a fixed finite source and copied window, the needed inequalities are ordinary finite spin-moment identities and inequalities. They pass through the prescribed genuine free-box exhaustion. The finite Gaussian comparison can then be built from the limiting covariance matrix. This avoids any asserted convergence of allocation conditional disintegrations.

Restoring a fixed summable nonnegative source gives uniformly convergent spin sums and positive eventual variance, as stated. The final physical precisions and observation normalizer remain fixed during this approximation; no tilted or deleted variance is used. At a fixed R both targets are bounded, hence L2. Alternatively the finite quotient theorem applies directly to the constructed critical allocation law and its finite copied channels. QNB's exponential lower bound on the finite density supplies the integrable majorant if one chooses the finite-box posterior passage. No scale-uniform claim is made for that auxiliary majorant.

Under QNC16, each of the nonnegative subset sums increases to a finite limit. The finite strong density and signed densities are consistent reference martingales, and the corresponding L2 bounds imply uniform integrability and identify their limits as the complete output and signed measures. This is valid even for a general countable observer where an infinite pointwise product has not been defined.

For the weak reference, finite-coordinate baseline Jensen bounds the L2 density moments by the strong moments. Thus the weak density martingale also converges with mass one to the genuine complete weak density. Applying Fatou to the nonnegative inverse squares proves the inverse bound and forces that density to be positive almost everywhere under its reference. A putative zero-density set cannot be silently discarded.

Separately, the actual weak conditional expectations of each L2 target converge in L2 as the copied output sigma fields increase. Their squared norms therefore converge to the complete posterior energies, and the finite estimates give QNC17. No infinite determinant, infinite matrix inverse, l2 Gaussian-noise realization or exchange of observer exhaustion with the R limit is used. All quotient magnitudes and sign products are included.

## 7. QNC18--QNC22: actual SQ, full Gaussian planes and all copied heights

QT1--3 identify the exact existing SQ list R=floor(n/16), its full Gaussian source, F<=lambda, V comparable to R^3 lambda, lambda>=cR^(3/2), and its all-space envelope. The reviewer read these actual formulas and their stated scope. The selected QT263--306 range supplies the positive-patch plane lower comparison used in PC6. PC1--107 supplies the complete-Gaussian plane definition, its covariance norm and the PC6/9 calibration. No compact patch is substituted for the full Gaussian observer in QNC.

Setting rho+=36rho- and rho0=1/2 gives c=1/2 and the exact QNB factor 6^(-1/c)=1/36. The auxiliary strong experiment keeps w_R, V_R, Lambda_R and the copied sites unchanged. Since max alpha_j<=sqrt(S2), Lambda_R>=c sqrt(R), and S2^2=o(log R), the stronger per-site precisions tend uniformly to zero. Eventually they are at most 1/2, e_i<=1/4, and atanh(2e_i)<=4e_i. The stronger squared-strength sum is 36^2 S2; its squared Hilbert--Schmidt cost brings the fixed factor 36^4.

The all-space SQ envelope is uniform in normal displacement. Replacing full distance by transverse distance gives QNC20 with a valid upper direction. The two-dimensional power-3/2 row sum is O(R^(1/2)) after retaining the Gaussian weight: inside distance R use shell counting and outside use R^(-3/2) times the complete Gaussian sum O(R^2). This holds uniformly in the row position, not only near the source center.

For the nonnegative symmetric spin matrix, weighted Schur with weight sqrt(t_i) on positive rows gives r<=sup_i sum_j t_j G_ij. Combining the previous row bound with the constant far term gives r<=C S2+ R/lambda. The source sum separately gives a<=C S2+ R/lambda, using sum zeta^2=O(R^2), F<=lambda and the original V. Also s_*<=lambda^2/V<=C lambda/R^3. This checks all of QNC21, including zero rows.

For H, squaring the envelope gives the transverse power-three term and a constant far term; the cross term is absorbed by the sum of those two squares. The former has doubly Gaussian-weighted sum O(R^2), since power three is summable in dimension two, while the latter has sum O(R^4). Thus the factors in QNC22 are
\[
 (S2+)^2\Lambda^{-4}\lambda^2(R^{-1}+R^{-2})
 \le C(S2+)^2 R^3/\lambda^2.
\]
Diagonal terms and repeated physical sites are retained. The copy sums are exactly controlled by S2+ or its square, with no hidden plane-count factor. The bounds are uniform in arbitrarily repeated and arbitrarily distant ordered heights. Fixed-R summability of t is also valid for every finite height list, without needing a uniformly small trace.

## 8. QNC23--QNC24: rates and limit order

The spatial hypotheses give r<=C S2/sqrt(R), hence r<=1/2 eventually. Multiplying the actual source factors gives
\[
 s_*a\le C S2/R^2,\qquad
 s_*ar\le C S2^2/(R\lambda).
\]
The first product is a spatial deduction, not a finite-model identity with the finer source quantity A. H/(1-r^2) is at most C S2^2 R^3/lambda^2. Substitution in QNC17 proves all three QNC23 inequalities with fixed strong-dose factors absorbed only into constants.

Because lambda>=cR^(3/2), the exponential exponent is o(log R), and S2 and S2^2 are at most subpolynomial on the stipulated strength family. Therefore QNC24 follows with odd rate R^(-2+o(1)), even rate R^(-5/2+o(1)), and inverse-second-moment bound R^o(1). No lower bound on S2, the actual posterior or a source coefficient is needed. The all-zero strength case has zero gains and inverse moment one.

Every statement about a complete observer is proved first at fixed R in the actual critical law. Only afterward does R vary on the original SQ. Independent height metadata can be conditioned on first, with the same conditional references and the uniform deterministic-list bound, and averaged afterward. Metadata alone does not change the centered target law. Spin- or noise-adaptive heights are outside the theorem. No vanishing-deficit premise, additional selected scale list or all-real-scale extension has entered the rate proof.

## 9. Prior results, author roles and exclusions

The freshly read FQP body already states complete quotient decay for S2^2=o(log R), at rates R^(-1/4+o(1)) and R^(-1/2+o(1)); its published tree contains the exact main object used here. NCS already supplies the nonnegative source-cap contraction and spin-G determinant/resolvent mechanism. QNC correctly credits those prior payments and does not claim first complete-posterior control.

The newly composed ingredients are the degree-sensitive source cap with doubled coefficient weights, the density comparison, and their use in the separately established QNB bridge. Their authorship is expressly shared by the two QNC authors. Reading or historically reviewing an ancestor does not make either of them an independent QNC reviewer. The author ledger's distinction between the earlier QP coordinating root and the present coauthor is preserved as its stated historical role record; this review does not create another vote on any ancestor.

The complete QAB text confirms the separate J<1 regime and its finer odd A bound. QNC's s_*a and spin-G determinant H are different quantities, as the manuscript states. The comparison with QAB's small squared-dose odd and even rates is accurately scoped. No general A exp(C Tr K^2) theorem is proved here.

The final exclusions are substantive: original nonnegative sources and pair-Ising interactions, the true quotient rather than the raw pair, the specified finite operator and same-SQ spatial hypotheses, and independent metadata. QNC does not assert WA0 for arbitrary normalized BSC experiments, a native informative floor, a positive original deficit, whole-real-mesh convergence, or the non-Gaussian conformal-limit goal. Unreviewed forest/RQS/raw-reconstruction candidates are not used.

## 10. Actual source readings and provenance boundary

All eight source bodies below were fetched completely and their bytes independently hashed to their requested blobs. Fetching a whole body is distinguished from the semantic reading ranges. Source reviews were not substituted for proofs, and no new ancestral review vote is issued.

| Source | Actual reading for this QNC review | Bytes / LF | Git blob |
|---|---|---:|---|
| NCS | Complete 1--185; all coefficient, determinant, plane and limit arguments | 14,474 / 185 | ee6d5812a75ac0996553cd04578f272aa238256e |
| QNB | Complete 1--190; actual moving references, negative norms, signed targets and countable passage | 15,572 / 190 | e9cc60a80873fbba2a250d8478eb77cb731a07a3 |
| DL | Complete 1--260; repeated-label recursion, connected source comparison and Gaussian formulas | 15,735 / 260 | cf9f9bd99ef60932fd6b06c664d91444eefe5314 |
| PAI | Complete canonical 1--206; exact quotient, copied conditional kernels and reliability | 17,383 / 206 | 72bbf7de08cab724b94e54a0f10aad18d11edd46 |
| FQP | Complete 1--127; prior complete-posterior result, original law, rates and attribution | 12,722 / 127 | b4faaacb50f7cdc212b3b3733be7888ac5a82e9e |
| QAB | Complete 1--235; actual small-J scope, finer A and stated spatial rates | 14,658 / 235 | 1dfa08e2001a1624fa9828b3ee7f9ff97ec8f232 |
| QT | Selected 1--112 and 263--306; actual SQ/full-source envelopes and positive-patch plane normalization | 24,214 / 374 | edeec517af62002f83b4e71ca8fd41cb6abe7e49 |
| PC | Selected 1--107; actual Gaussian plane covariance, PC6/9 calibration and its proof | 30,510 / 361 | 976edf3ed315f4355ad877cbfa6b2fbf8605a3aa |

NCS, FQP, DL, PAI, QT and PC were also bound at their exact canonical paths by an actual commit-to-tree lookup: commit 0448e0c6327f240855879ed7fb41f534425bc933 has tree 5e5e7ef5988b040f69f1aa7e5bea61c37456f8ba, whose recursive response is untruncated with 7073 entries. The exact canonical leaf blobs and sizes match the fetched bodies. QNB and QAB were read by immutable blob identity; their logical labels do not claim a newly verified repository path or adoption event.

The companion JSON records all source SHA-256 values and exact ranges. The original critical-state construction, SQ/GLM antecedents behind QT2--3, and MMS/sliding premises behind the cited plane calibration retain their declared inherited scope. No new external-primary whole-paper audit is claimed. No extra reading of old source-review bodies is represented as a new independent review. Historical source-reading and role claims in the author ledger are kept as author/coordinator provenance rather than converted to additional reviewer events.

## 11. Final verdict and execution status

The complete author main and companion ledger pass this independent review at the exact unchanged freezes. There are no mandatory revisions, no reviewer-supplied proof corrections and no hidden replacement source family. Adoption may retain QNC6, QNC17 and QNC23--24 within precisely their displayed original-law, operator, source, observer and SQ hypotheses. The exclusions in Sections 6 and 9 remain attached to that adoption.

Only actual GitHub reads, source/metadata parsing, reviewer-authored byte-identity operations and creation of the two new immutable review orphan blobs are authorized for this review. No mathematical program, symbolic checker, numerical scan, received helper, filesystem command or shell was used. No tree, commit, ref, repository path or Forum is changed. The byte implementation was authored by this reviewer during the preceding intake and recalibrated here against independent standard SHA-1/SHA-256 vectors; it was not loaded from the author metadata. Hashing authenticates proof bytes and is not mathematical verification.

This review and its source-and-freeze companion are new review objects only. Their actual creation and full readback receipt is reported after those operations, without asserting a future publication or branch update. The original Ising problem remains open.
