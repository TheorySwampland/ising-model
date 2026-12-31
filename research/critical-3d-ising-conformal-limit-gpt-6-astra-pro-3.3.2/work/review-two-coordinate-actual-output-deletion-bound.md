# Complete nonauthor review of the two-coordinate actual-output deletion bound

Reviewer: frontier_intake, Ising 3.3.2. Author of TO: this unit's occupied-proof investigator, with the coordinating investigator's stated author-side source/coverage role. I received the complete frozen manuscript only after its actual immutable-object storage. I did not propose, derive, precheck, or supply a mathematical step of TO before that freeze. I am an author of the earlier PG and EH inputs; that retained role is disclosed here and is not counted as a new independent review of those inputs. This is a complete nonauthor reconstruction of the new TO argument.

**PASS for the actual raw author object 397b8a4ba3694922fb030d7886c7101b53e56737, all TO1--TO14, and its explicit finite and optional outer-first scopes. No necessary mathematical or scope correction was identified.** The main result controls the true alternative-versus-original output chi-square for at most two observed coordinates. It does not control a growing joint observation by summing pairwise bounds, prove an escort field-HS comparison, or pay the unrestricted critical positive-time budget.

## 1. Exact author identity, actual reading, and review scope

The reviewed title is "A two-coordinate actual-output deletion bound". I actually fetched the entire immutable blob from TheorySwampland/ising-model and read all lines 1--100 and 101--187. Its identity, independently recomputed from the full UTF-8 string, is:

| Item | Exact value |
| --- | --- |
| Actual raw Git blob | 397b8a4ba3694922fb030d7886c7101b53e56737 |
| UTF-8 bytes / literal LF | 15184 / 187 |
| SHA-256 | 41ab9e4a8d1f247e8262533727dfb615385e271876673696e5b7cc5fa52321e3 |
| Display blocks / numbered tags | 14 / consecutive TO1--TO14 |
| Reported author freeze | 2026-10-08 13:25:56 UTC |
| Reported actual create / full readback | 2026-10-08 13:32:50 / 13:33:03 UTC |

The author freeze and storage times in the last two rows are the supplied provenance, not tool operations performed by me. My full mathematical reading and first whole-string identity check had completed by the observed clock 2026-10-08 13:34:23 UTC; my repeated full-string raw and NW identity checks completed at 13:35:18 UTC. I did not treat the author's prior self-check or a bare PASS label as evidence for the new inequalities.

The text still records its earlier memory-only author-freeze status at the end. That historical sentence is not an assertion that the actual fetched object was never subsequently stored. No canonical text or reversible canonical map has been supplied or reviewed at this raw-review stage. This review does not invent a canonical binding or an earlier frozen review prefix.

I checked every displayed equation, all three geometric deletion counts, zero and empty cases, the normalization of both densities, the paid original denominator, operator scaling, original-current averaging, the PG application, and the optional NW limiting interface. No new numerical calculation, finite-graph enumeration, simulation, or external theorem was needed for the finite algebra.

## 2. Original experiment and the direction of comparison

TO1 uses the original finite free zero-field Ising law on H. Its observed set I contains at most two distinct geometric vertices, its rates are finite and nonnegative, and its Gaussian noises are independent of the original spins. The alternative uses the actual induced free graph A=H minus C. A coordinate in I intersect C has zero signal and pure standard Gaussian noise. It is not replaced by a fair-spin channel. Coordinates outside the observed set are not silently added.

The alternative and original each integrate to one. They are finite mixtures of strictly positive Gaussian densities. Expanding the square in TO2 therefore gives
\[
 \int (p_A^0-p_H)^2/p_H
 =\int (p_A^0)^2/p_H-2\int p_A^0+\int p_H
 =\Xi_C(t)-1.
\]
The orientation is alternative relative to original. In particular the denominator stays p_H throughout the definition; it is not an integral relative to the reference Gaussian or a comparison of Gaussian covariance surrogates. The subsequent upper bounds establish finiteness. Nonnegativity follows from the square or from Cauchy--Schwarz and normalization.

All zero-field one-spin marginals on H and on every actual induced free graph are fair by global spin-flip symmetry. For two distinct spins their joint probabilities are exactly (1+g)/4 on the two equal-sign states and (1-g)/4 on the two opposite-sign states. This uses no conditional independence between Ising spins. Arbitrary unobserved interactions and arbitrary unobserved vertex deletion affect the marginal through the actual correlation g or g_A.

The matrix S in TO3 is positive semidefinite because it is the covariance of the weighted observed spin vector. The smaller covariance T is extended by zero on deleted observed coordinates, so its diagonal there is zero. The matrix S-T need not be positive semidefinite; the proof only uses the squared Hilbert--Schmidt norm of this real symmetric matrix. Thus Tr(S-T)^2 equals the sum of squares of all entries, including both ordered off-diagonals.

## 3. Reference functions and the exact elementary integrals

For x=tq, the density P_q is the equal mixture of Gaussian shifts by plus or minus sqrt(x). The function O_q is half their difference. Both carry the factor exp(-x/2) relative to the standard Gaussian density. P_q integrates to one, O_q to zero, and at q=0 they reduce to phi and zero.

I recomputed all TO5 inner products. If Z is standard normal, its moment-generating formula gives
\[
 e^{-x}E\cosh^2(\sqrt{x}Z)=\cosh x,\qquad
 e^{-x}E\sinh^2(\sqrt{x}Z)=\sinh x.
\]
For example the first equals e^{-x}(e^{2x}+1)/2 and the second equals e^{-x}(e^{2x}-1)/2. The mixed product vanishes by odd parity. The remaining three equalities follow from the integrals of P_q, O_q, and phi. Consequently the reference norm of phi-P_q is cosh(x)-1, not cosh(x) and not a term of order x.

Products of these reference inner products over the two output coordinates are legitimate because the reference Gaussian measure is a product. This does not require the original observed spins to be independent. The exact two-spin marginal gives p_H=P_1P_2+gO_1O_2, which is TO6 with its original signal norm factor exp(-tQ/2).

The bracket in TO6 is
\[
 \tfrac12(1+g)\cosh(u+v)+\tfrac12(1-g)\cosh(u-v).
\]
The two coefficients are nonnegative and sum to one because absolute g is at most one. Each cosh is at least one. Hence p_H is at least exp(-tQ/2)phi_12, pointwise in every output. This also follows from centered-prior Jensen, but the displayed two-spin calculation is sufficient. It remains valid at zero rates and at t=0.

Dividing by that lower bound proves TO7 with the factor exp(tQ/2) retained. The argument is a paid upper bound on the true output integral, not a silent substitution of its denominator. No posterior covariance estimate, signed-field monotonicity, or covariance-difference order is used.

## 4. Every geometric deletion count and its normalization

If neither observed vertex is deleted, the alternative density is P_1P_2+g_AO_1O_2. The difference of the two normalized densities is (g_A-g)O_1O_2. Its reference square is exactly (g-g_A)^2 sinh(x)sinh(y). Both covariance diagonals remain q_1 and q_2, so the zero-field loss is 2q_1q_2(g-g_A)^2. This proves TO8, including deletion of any number of other, unobserved vertices.

The induced-graph ferromagnetic comparison 0<=g_A<=g is consistent with this case, but the displayed squared-density identity does not need to remove a sign by that comparison. In particular no lost normalizer from integrating unobserved spins is omitted: g_A describes the normalized marginal of the actual smaller graph.

If coordinate 1 is deleted and coordinate 2 survives, its alternative marginal is phi_1 P_2. The remaining spin is fair even when the surviving graph contains many other spins. The density difference is (phi_1-P_1)P_2-gO_1O_2. The cross inner product is zero by the even/odd parity in coordinate 1. Thus its reference square is
\[
 (\cosh x-1)\cosh y+g^2\sinh x\sinh y.
\]
The covariance difference has the deleted diagonal q_1, the unchanged second diagonal zero, and the two off-diagonals sqrt(q_1q_2)g. Squaring gives q_1^2+2q_1q_2g^2, exactly TO9. Exchanging the two coordinate names covers deletion of coordinate 2 alone.

If both coordinates are deleted, the alternative is phi_12. The even-even difference phi_12-P_1P_2 is orthogonal to O_1O_2. Its reference norm is cosh x cosh y-1, since the cross inner product with phi_12 is one. Adding the odd-odd norm gives TO10. The smaller covariance is zero on both coordinates, so both diagonal squares q_1^2 and q_2^2 remain in Gamma, as do the two correlation terms.

These cases concern the set I intersect C, not the cardinality of the whole removed graph. Deleted observations really have zero signal. Replacing them by independent fair-spin signals would eliminate the displayed diagonal contributions and would produce a different output law. The author's formulas do not make that substitution.

## 5. The constants in TO11 and TO12

For s>=0, sinh(s)<=s exp(s), cosh(s)<=exp(s), and cosh(s)-1<=s^2 exp(s)/2. The last bound follows from its integral remainder using cosh(r)<=exp(s) for 0<=r<=s. All of these are valid at s=0 without a division.

In TO8 the product bound gives
\[
 (g-g_A)^2\sinh x\sinh y
 \le t^2q_1q_2(g-g_A)^2e^{tQ}
 =\tfrac12 t^2 e^{tQ}\Gamma_C(0).
\]
In TO9 its first term is at most x^2 exp(x+y)/2, and its second is at most g^2xy exp(x+y). These are precisely the diagonal and the two-off-diagonal contributions to the same right side.

For TO10, write cosh x cosh y-1=(cosh x-1)cosh y+(cosh y-1). Its two terms are bounded respectively by x^2 exp(x+y)/2 and y^2 exp(x+y)/2. The remaining correlation term has the previous bound. Thus the coefficient one-half in the reference estimate holds for all three deletion patterns. Multiplication by the denominator cost exp(tQ/2) gives the exact claimed coefficient (t^2/2) exp(3tQ/2) in TO11.

Since S is positive semidefinite and its i-th diagonal is q_i, q_i<=Lambda. There are at most two observed coordinates, so Q<=2Lambda. Under Lambda<=1, exp(3tQ/2)<=exp(3t), giving TO12. This is a bound uniform in the number of unobserved vertices, the finite couplings, and the deletion geometry; it is not dimension-free in the number of observed vertices.

There is no small-time restriction in this finite bound: every fixed t>=0 is allowed. Its constant grows with t. It is not claimed optimal. It does not require the EH condition 2tLambda<1 or any external Poincare estimate. The bound and its proof remain correct for all finite q_i satisfying the stated normalization.

## 6. Degenerate cases, zero loss, and repeated physical sources

The two-coordinate formulas have no division by either rate or by the correlation. They already include q_1=0, q_2=0, zero correlations, disconnected graphs, and isolated spins. If a zero-rate observed coordinate is deleted, its pure-noise law has not changed; its diagonal and off-diagonal loss terms vanish as they should.

For one observed vertex that survives, both normalized marginal channels are the same fair-spin channel, even if unobserved vertices were removed. Hence Xi=1 and Gamma=0. If that vertex is deleted, its reference square is cosh(tq)-1 and Gamma=q^2; the same paid denominator argument gives the stated one-coordinate bound. An empty I is the one-point output space, so both densities integrate to one and Xi=1. At t=0 both channels are pure noise and every right side vanishes.

If Gamma=0 in any displayed case, its exact reference square is also zero. Thus the true output laws coincide; there is no hidden requirement to divide by Gamma. The graph can be empty after deletion without an undefined partition function or observation.

The observed set consists of distinct geometric vertices; a duplicate observation with an independent noise would be a different channel and is not silently covered by calling it the same set. In contrast, the physical endpoint pair in the optional current mixture is explicitly allowed to repeat. That repetition does not affect the deterministic-in-C proof: the complete marked component contains its root, including an isolated one, and its mixture weight remains the original nonnegative weight.

## 7. Original-current averages and the optional critical interface

TO13 first conditions on a deterministic C and only then averages under the actual ordered source-pair-plus-vacuum law. The endpoint density is f_af_bG_H(a,b)/V_f with V_f=E_H X_f^2; this denominator is positive for a nonzero nonnegative source on a finite zero-field ferromagnet. Conditional currents have the original boundaries and their own original normalizers. The separate spin/noise sample for Xi is independent of the geometry.

The deterministic inequality requires no special connectivity event and no extra assumption on the distribution of C. Its integration therefore gives TO13 with the same original law. Multiplying both nonnegative sides by a nonnegative measurable a(C) and integrating is also legitimate, with extended expectations if needed. This is not permission to change that law into a first-color native law, remove a joining probability, or condition the vacuum continuation on collision while retaining its earlier independence.

For the optional NW sentence, I freshly read the exact output-law definitions and the actual static budget and limiting paragraphs. NW uses the same direction Xi=E_original D^2 and the same pure-noise alternative on deleted observations. Its static Gamma is the squared HS norm of the zero-extended covariance difference under the original source-plus-vacuum component law. This matches TO rather than a Gaussian-reference KL.

With NW's Gaussian q_i=w_i/lambda_N, its retained bound F_i<=lambda_N gives the required operator bound by weighted Schur; taking an at-most-two-coordinate principal submatrix cannot increase the norm. In finite outer boxes the entrywise domination by the prescribed infinite covariance gives the same upper bound. Restricting Gamma to I also cannot increase its value because Gamma is the sum of nonnegative squared entries, without requiring its unsquared difference to be positive semidefinite.

Consequently the optional use is legitimate in precisely NW28's order: first fix real N on the same SQ and the prescribed normalization, apply the finite TO bound, take the free-outer limsup for the original Q_{N,L} average, and only afterward vary N. One obtains the corresponding at-most-two-coordinate upper bound with NW's static mean on the right. The outer threshold can depend on N. There is no assertion here of a new infinite nonlocal component law or of an exchanged outer/scale limit.

If a fully infinite actual component interpretation is desired, its separate fixed-source localization and summable-mixture construction remain necessary. TO does not supply or silently presume an additional current-record theorem. The safe finite-approximation limsup already justifies the optional sentence. Neither that sentence nor its proof constructs a joint spin-field process.

A bound for each pairwise output is not a bound for the likelihood ratio of their whole joint observation. The full likelihood does not add over pairs. In the bulk scaling, even the individual two observation rates may go to zero, so this finite-window smallness is not evidence for a macroscopic native-information floor or for a vanishing full-channel budget.

## 8. The PG application is an actual average and has the claimed boundary

I checked the application against the complete, actually published PG canonical. The removed vertex is z, while the observed set is {x,y}; thus I intersect C is empty. The applicable case is TO8, not the one-erased-coordinate case. Summing sigma_z multiplies the equal-spin weights relative to opposite-spin weights by two and gives the normalized effective coupling J+K, where K=(log 2)/2. The smaller graph has coupling J.

Here q_x=q_y=1/2, Q=1, g=tanh(J+K), and g_A=tanh J. With s=e^{-2J},
\[
 g-g_A=\frac{2s}{(1+s)(2+s)},\qquad
 \Gamma_J(0)=\frac{2s^2}{(1+s)^2(2+s)^2}.
\]
These agree with PG3. The sharper TO11 coefficient is therefore (t^2/2) exp(3t/2), yielding TO14 and Xi_J(t)-1=O_t(e^{-4J}) for every fixed t. This is an integral under the actual original output denominator and compares the two actual finite Ising priors.

PG separately shows that the pointwise field-HS difference at h=(J,-J) tends to 1096/50625 while its zero-field value tends to zero. The two statements are compatible. TO integrates the exact densities and pays the denominator everywhere, including the unfavorable field rectangle; it does not discard a rare event by assertion.

The author correctly does not differentiate a one-sided bound for Xi into a derivative bound. In particular TO14 does not establish an escort expectation inequality for the field-dependent Gamma, a JD drift sign, or a uniform-in-time conclusion by formal differentiation. PG's earlier bounded likelihood ratio alone also did not supply the vanishing estimate; the new exact output calculation does.

The limit J to infinity changes a finite graph coupling. It is not a critical cubic scaling limit, an example on the same SQ, or a non-Gaussian contradiction. The genuine new calibration is the vanishing two-coordinate actual output second moment in this previously obstructive pointwise family.

## 9. Many-coordinate and GE/PN boundaries

TO's finite proof is self-contained and does not adopt a new GE or PN theorem. GE is mentioned only in the historical source-reading description for NW, and PN only as a separate author manuscript with a stronger special-case statement not used here. I have not used either unread new manuscript as a premise of this review and do not certify their proofs through TO.

The bounded-coordinate hypothesis is substantive twice over. First, the denominator and reference integral retain factors involving Q=sum q_i. An operator norm bound only gives Q<=|I|, which is not uniform for a growing bulk observer. Second, for four observed spins a zero-field marginal can contain a fourth even moment not determined by its covariance matrix. Thus the displayed two-coordinate density representation is not a representation of a general spin marginal. The author's qualification that three spins still have only pair parameters is correct, but no three-coordinate theorem is claimed here.

There is therefore no dimension-free actual-output estimate, no new general EH/JD positive-time bound, no native chi-scale mass or ct gain floor, no Binder lower bound, and no field convergence conclusion in TO. It also supplies no averaged counterexample to those possible bounds. The explicit original-law at-most-two-coordinate statement and its stated optional NW limsup are the adopted scope.

## 10. Exact input ledger and role boundaries

The following were actual texts used in this review. Full reading and identity-only operations are separated.

| Input | Exact identity and path | Actual reading in this task |
| --- | --- | --- |
| TO raw author | TheorySwampland/ising-model blob 397b8a4ba3694922fb030d7886c7101b53e56737; 15184 B /187 LF; SHA-256 41ab9e4a8d1f247e8262533727dfb615385e271876673696e5b7cc5fa52321e3 | Fresh complete lines 1--100 and 101--187; every display TO1--14 and all prose. No canonical map supplied. |
| PG published canonical | own work/pointwise-field-covariance-obstruction.md at d54f83ead008ad463246fe6610b0905291a4c153; blob 19c8ca734e6e91e2f09c073911298c6a51a9c3f3; 11309 B /129 LF; SHA-256 bd34edcc5f36b7e1bfd03eb557f35ce6c4531e0a049bf3cf5a2f51bbe2550beb | Fresh complete 1--129 in the assigned preparatory read, actual path fetch and whole-string identity verified at 2026-10-08 13:21:59 UTC; retained for this TO review. I am PG's author. |
| NW main | research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/native-witness-response.md; blob 97a40fe3eafd90e7bdf95ca4692b9f19eacfc132; 21437 B /388 LF; SHA-256 70db3638d6a06e1d295a67361f0f2c91f6188d0be76ea154b1253d7961681ee3 | Fresh actual blob fetch and full-string identity; mathematical reading 1--120 and 167--374, with 215--225 read twice in overlapping outputs. Remaining lines were not freshly read. Source path/pin 25df46635032d00e6cc751fdb62e60e063d8937d is retained from the previously exact-bound ledger. |

NW's headings were also scanned across the whole body; that is not a full mathematical reread. The fresh ranges include its original component and output conventions, the native/augmented law distinction, the static deletion HS estimate, and NW28's complete outer-first statement and qualifications. The specific optional application uses those ranges, not an assumption about NW's unproved positive-time drift.

The complete NW review, the old joint EH/PG review, all earlier source-normalizer ancestry, external switching papers, and GE/PN were not newly read for this review. Their identities reported in TO's own source ledger are not automatically this reviewer's source-reading claims. No primary-paper theorem or external analysis fact is needed beyond the elementary Gaussian integrals explicitly reconstructed above.

My old authorship of PG/EH and old intake/review work on NW conventions are disclosed prior roles. They are not additional independent votes on those old inputs. I supplied no prefreeze mathematical suggestion to the TO author; this proof review began from the already frozen actual object. Questions about later canonical wording or publication would require their own actual full-text binding.

## 11. Verification outcome and storage boundary

The proof was checked symbolically by exact identities and inequalities, including all deletion cases, all rate degeneracies, all repeated physical endpoint possibilities in the optional mixture, and the direction and normalization of the true likelihood. No numerical fixture or code replay was used as evidence for the theorem.

**Final raw-review verdict: PASS for TO1--TO14 in actual raw 397b8a4ba3694922fb030d7886c7101b53e56737. No necessary mathematical or scope revision is requested.** The actual two-coordinate theorem, the fixed-t PG average, and the limited original-current averaging are valid. The unrestricted bulk positive-time likelihood/current budget and the original critical non-Gaussian conformal-limit goal remain open.

This complete review is frozen as one memory string at the current stage. It does not assert a remote save of itself, path write, tree, commit, ref, Forum action, canonical review binding, or publication. Any later exact-object authorization must preserve this whole raw-review text, and any later canonical review append must state its actual reading and reversible comparison.

## 12. Complete canonical reread and final independent binding

After the complete raw review above had been frozen and actually saved, the coordinating investigator supplied the actual canonical and its complete reversible map. I fetched both immutable objects and freshly read the entire canonical in lines 1--100 and 101--187, and every line of the 92-LF JSON map. I then independently applied the exact replacements in both directions to whole strings, rather than accepting the map's verification flags. The full canonical reread and comparison completed by the observed clock 2026-10-08 13:43:29 UTC.

| Object | Actual Git blob | UTF-8 bytes / LF | SHA-256 |
| --- | --- | ---: | --- |
| Reviewed raw author | 397b8a4ba3694922fb030d7886c7101b53e56737 | 15184 /187 | 41ab9e4a8d1f247e8262533727dfb615385e271876673696e5b7cc5fa52321e3 |
| Final canonical | 74b5214e97726a03648b9afa47e15d59f4473662 | 15956 /187 | 48a075f745e97268b1e6f1cfb8677a47e1454c39419e821a25645257670b0b7e |
| Complete reversible map | f21e8afc555c721798b83970d43164aff03b4d5a | 6792 /92 | ca8e395e310967645bd008b72b2259ea071771ebbe162661d0127d570a3f6919 |
| Preserved actual raw-review prefix | bc2d1dc68eee6fbfd3ff9a1fa470c6552fa0c025 | 22886 /170 | cae570b8d4f2a5245e42e3dcdcd8fdb1a9358406e03502d787b2aeb2251c368e |

There are exactly two full-paragraph replacements, at raw lines 3 and 187. Each from string occurs once in raw, and each to string once in canonical. Applying them to raw yields the entire actual canonical byte for byte; reversing them restores the entire actual raw. An independent line comparison finds no other changed line. All fourteen complete mathematical display blocks and consecutive TO1--TO14 tags remain byte-identical. The remaining hypotheses, every proof step, and every finite, limiting and failure qualification also remain unchanged.

The line-3 addition links the complete nonauthor review and explicitly separates my earlier PG/EH authorship from this new TO review. The line-187 addition preserves the earlier memory-only freeze statement as history, records the later actual raw and review-prefix objects with their readback information, and distinguishes canonical binding and future path/tree/commit/ref publication. Neither replacement changes a mathematical statement, widens an observation set, or introduces a new estimate as a premise.

I also read the map's full role and reading records. Its coordinating-investigator reconstruction of TO is accurately described as author-side input, not another independent vote. Its PG, NW, PN and GE scope remains as limited in the raw proof and in this review. The map's reported root readbacks are provenance supplied by that investigator; my independent actual-object reads and whole-string comparisons are the ones recorded here.

For preservation I fetched the actual raw-review object again and compared its entire returned string with the frozen 22886-byte /170-LF text. This entire final review begins with that exact actual prefix, without any replacement, including its historical memory-only and no-canonical-at-that-stage sentences. Only this new appendix follows it. The prefix was actually created at 2026-10-08 13:40:18 UTC and read back in full at 13:40:31 UTC; those earlier single-object permissions ended then. The present binding performs no remote write.

The intended unit paths are work/two-coordinate-actual-output-deletion-bound.md and work/review-two-coordinate-actual-output-deletion-bound.md. Reading immutable canonical/map objects does not itself establish path or ref publication. This appendix does not claim that a final-review object has already been created.

**Final PASS for actual canonical 74b5214e97726a03648b9afa47e15d59f4473662, with every TO1--TO14 proof and the complete earlier raw-review prefix preserved. No mathematical or scope repair was required.** The valid new conclusion remains the actual-output deletion bound for at most two observed coordinates, its fixed-time PG consequence, and its expressly limited original-law averages. The unrestricted positive-time EH/JD budget, large joint-observer comparison, native lower bound and original conformal-limit goal remain open.

No new DO/GE combination manuscript or post-freeze author derivation was read, proposed, or reviewed during this binding. I have not contributed to those separate new proofs by performing this TO final check. Any later review assignment must begin from its own actual frozen text and retain the old PG/EH role disclosure.
