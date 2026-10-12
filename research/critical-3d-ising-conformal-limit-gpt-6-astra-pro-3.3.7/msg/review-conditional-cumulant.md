# Conditional-cumulant v2 independent-review handoff

Ising **3.3.7**, batch **014**, 2026-10-12 UTC. Reviewer: **/root/weak_channel014**.

**Final independent disposition: PASS for the exact author v2 objects below. Outstanding required repairs: 0. Complete original Ising limit problem: OPEN.**

The complete proof review is [work/review-conditional-cumulant.md](../work/review-conditional-cumulant.md). This handoff records the exact version, actual reading, correction history, and scope of the vote. It does not certify the unpaid positive scaling lower bound CC26.

## 1. Exact reviewed author objects

| Final object | Bytes / LF / CR | SHA256 | Ordinary blob SHA1 |
| --- | --- | --- | --- |
| work/conditional-cumulant.md | 32822 / 475 / 0 | f15e3df6d24a65f4d1de1518dfb9f7153486c3bc19f7d40345af33b695c2b838 | 0f31bc91afb452a16bf23c863f7caef3dbb7d0ac |
| msg/conditional-cumulant.md | 19889 / 204 / 0 | 61407341e35f9eb21b8a53e1462481604972971fd7cd72e2c2c0c625c94b1018 | 1bf59cc43a2b3fed348fb2c542614f162c0757af |

I fully read both v1 files, reconstructed every argument, sent the required corrections to root and the author, and then fully read both corrected v2 files. The v2 combined display truncated part of its handoff; the entire 204-LF handoff was subsequently read separately without truncation. Final metadata was independently recomputed twice and matches the author freeze. All CC1–CC43 tags are present in order, and the three bare qquad errors are absent.

The initial v1 objects are preserved as review history:

| Original object | Bytes / LF / CR | SHA256 | Ordinary blob SHA1 |
| --- | --- | --- | --- |
| work/conditional-cumulant.md | 32786 / 475 / 0 | 2b4eb89fc672471a03e13a089a28b25e571ae920eca5cab73f48cfdb823c1851 | cbded2de6fd33549d43a3e787d80323afc8c577c |
| msg/conditional-cumulant.md | 15444 / 161 / 0 | bfd56fd10ea25d0380fbdd7e1d6f708b22143bbd8b1e011804082a3ea2c824a5 | fd3b772ec4f028ac787577647d636e19d9cd0d61 |

No vote is silently transferred from v1. The PASS is attached only to the corrected v2 bytes in the first table.

## 2. Independence and formation

I did not form the CC proof. Root supplied its pair-cumulant response identity and requested the sign investigation; the author supplied the physical fold, domain proof/application, reveal formula and infinite passage, cancellation construction, and induced-matching obstruction. The general Percus–Lebowitz method is credited to its original source. Root and the author are mathematical contributors and cannot provide the sole independent vote.

My separate WC author packet is not a CC theorem input. The current review reconstructed the CC arguments independently and requested corrections to their stated scope. Those corrections add no new sign proof or scale estimate. Root's three typography observations are explicitly attributed to its contributor synthesis reading, not counted as independent mathematical evidence.

## 3. What was analytically verified

**Physical finite fold.** The original configuration has one agreement/disagreement choice per reflected upper pair. Upper internal and attachment edges contribute \(2K\); plane edges contribute \(K\) once. The exact law is \(Z_q(D)Z_t((H\setminus D)\cup P)/Z_\Lambda\), with all free-spin factors. It is not an ordinary two-unconditional-copy law with a transplanted denominator.

**Domain lattice condition and weak sign.** I reconstructed the complete partition proof using nonnegative monomial expansions after summing the two exclusive domains and GKS on their intersection, then restoring missing cross edges. Each of the two ambient graphs satisfies the needed domain inequality separately. Their product is FKG in the disagreement set. The disagreement susceptibility is increasing and the agreement-sector even plane correlation is decreasing. Repeated-spin diagonal membership terms remain present. This proves the stated entrywise nonpositive covariance for finite nonnegative upper sources; it proves no signed-source Loewner order or strict positivity.

**Original infinite state.** Fixed finite-source cylinder moments pass through original symmetric free boxes first. I separately reconstructed IF's actual full-plane conditional-product passage: the DSS signed-field comparison gives a uniform local bound by the full-box plus magnetization, ADS critical continuity makes that bound vanish, and the two finite kernels are replaced before averaging the remote exterior. The resulting identity is \(E[Q_UQ_V\mid\mathcal B]=v_{UV}/2\). No infinite doubled-coupling state or volume/mesh interchange is used.

**Response identities.** Reflection fixes the plane and cancels exactly the two crossed pair-products in the fourth-cumulant expansions, including coincident plane labels. A plane-measurable finite tilt keeps the actual half kernels fixed and is the limit of the corresponding tilted free boxes. CC18 applies in the ferromagnetic range. The binary identity \(e^{sW}=\cosh s+W\sinh s\) gives CC19, with a nonnegative edge-deletion change only.

**Reveal interface.** The conditional lattice condition makes the likelihood ratio under a newly revealed disagreement bit increasing. It yields \(\delta a_k,\delta b_k\ge0\). Orthogonality of Doob increments gives the exact finite CC22. Keeping finitely many terms before the free-box limit gives CC24, whose factor 2 is fixed by the physical conditional-product identity. Finite-energy positivity justifies the limiting conditional ratios. No exhaustive infinite reveal equality is claimed.

**Normalization and Gaussian branch.** Cauchy–Schwarz, GKS, and the zero-field four-point bound prove the stated variance denominators. Under exactly H2 plus the extra fixed-bulk-source Gaussian law hypothesis G, the fully read PK33 gives conditional covariance concentration in every finite \(L^p\). CC32 follows even for growing finite witnesses by the same pointwise normalized covariance inequality. CC26 would exclude G on H2, but no positive CC26 lower bound is proved.

**Finite cancellation.** I summed the two-spin conditional kernels analytically, checked both partition functions and conditional means, and included the once-counted plane edge in \(w_+=r^3(r^2+3)^2\), \(w_-=(3r^2+1)^2\). The polynomial has exact values \(-159\) at 2 and \(352\) at 3. At its intermediate root, \(g=1/3\) and \(\kappa_4(U-\theta U)=0\) while the conditional variance is nonconstant. The total-cumulance coefficient is 12. This is a finite-temperature, six-site counterexample to a fourth-cumulant-only inference, not a critical infinite-state scaling result.

**Induced-matching cost.** Conditional on all other physical spins, an induced matching gives independent two-spin kernels with endpoint fields bounded by \(5\beta_c\). Their edge-product log odds have half-absolute value at most \(6\beta_c+2s_0\). Thus each conditional variance is at least the displayed \(c_0\); total variance gives \(F''\ge c_0N\). The integrated second difference proves CC41 for \(|s|\le s_0\), including negative \(s\). Since the candidate \(s_a\to0\) and \(N_as_a^2\to\infty\), its likelihood budget diverges. No actual defect exponent or matching budget upper bound is inferred.

The work review also spells out why the growing-\(N_a\) bounded-budget necessity has no hidden large-strength loophole: convexity makes the chi-squared log cost nondecreasing along either ray from zero, forcing a bounded-budget sequence eventually inside any fixed bounded-strength interval. This checks the existing consequence; it does not add a positive macroscopic response.

## 4. Required repairs, preserved honestly

The author implemented the complete finite batch and refroze both files:

| Class | Locations and correction | Mathematical significance |
| --- | --- | --- |
| Three typography fixes | CC17, CC21, CC36: restore the backslash in qquad | No coefficient, sign, or mathematical relation changes |
| Four weak-sign prose fixes | Main Sections 1 and 6 and handoff Section 1 use nonpositive; the post-CC19 change is nonnegative | The v1 prose had asserted strict signs beyond the proved weak inequalities |
| One logical-qualifier fix | Main Section 10 now calls CC26 and the response-gap bound related sufficient targets | CC24 is one-sided and has no proved exhaustion equality, so the v1 equivalence was unsupported |

The five prose changes are genuine strictness/scope repairs, not merely formatting. No displayed mathematical content changed except the three missing backslashes. The v2 handoff preserves the exact v1 identities, all formation/source disclosures, the complete exploratory source and numerical table, and the distinction between these repair classes. Outstanding required changes are zero.

## 5. Full and targeted reading, with sources

Full local reading for this review: CC v1 main 475 LF and handoff 161 LF; CC v2 main 475 LF and handoff 204 LF; PK main 605 LF and review 100 LF; IF main 159 LF. Targeted reading: the complete original-plane applicability Section 9 of LS review, LF227–244. Initial PK review and v2 handoff combined-output truncations were repaired by separate complete reads. The work review's identity table pins each adopted local object.

Primary [Lebowitz 1974](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf): complete returned renderer LF0–201 plus actual viewed printed pp.88–91, using existing /tmp/hg013-lebowitz-page-2.png through page-5.png. The image reading covers the needed setup and entire domain proof, not just an abstract or secondary summary. The existing PDF identity is 545349 B / 2759 LF / 4315 CR, SHA256 6a2d4be706b72c7c1a040b27ce95fbc3e65c4fa05cc975909d61801f36e51e20, ordinary blob 71843beba8ed45474f6dd0e95bd4e986db7acb78. Those LF/CR values count raw bytes, not readable lines.

Primary [DSS arXiv:2107.09243v3](https://arxiv.org/pdf/2107.09243v3): the model, Theorem 1.1, complete Section 2 proof and Corollary 1.3 proofs were already read during WC formation; this review reconstructs the IF use of the finite signed-background comparison. It does not claim a new full-paper DSS read or a fresh infinite-state theorem supplied by DSS.

Primary [ADS author PDF](https://www.unige.ch/~duminil/publi/Ising3d.pdf): newly opened and actually read returned LF0–454, including the model convention, Theorem 1.2 and the explicit nearest-neighbour applicability in Corollaries 1.4–1.5. Its full 33-page proof was not newly audited; critical continuity is the clearly identified inherited theorem.

Web source refs available to root are turn497view0 for Lebowitz and turn502view0 for ADS. Root must independently open a source before citing a subagent ref. The browser source open and actual local image views are distinguished: I made no new screenshot requests, PDF downloads, or page renders. No CMR or MMS theorem was adopted. No new primary-proof audit of PK's distant Hardy/Cramér/ZZ or BS/LS ancestors is claimed.

## 6. Execution and write scope

The CC author reports exactly **one new floating-point mathematical Python invocation**, covering **20** geometry/temperature cases and the nonzero nonnegative source grid. The entire source and the twenty displayed maxima were read. It was not a Monte Carlo run, an exact-rational proof, a critical-temperature calibration, or a full-strength sign certification. The original program also printed maximizing tuples; the handoff retains no fictitious standalone output path.

This independent review ran **0 new mathematical programs, 0 simulations, 0 numerical calibrations, and 0 old checker reruns**. No numerical issue warranted reproducing the finite exploration. Prescribed-runtime uv Python was used only for raw bytes, LF/CR, hashes, ordinary blob-header identities and the simple CC tag/typography check. These are administrative checks, not mathematical experiments. No failed mathematical execution occurred.

My CC review writes are only the two assigned new files. I never edited either CC author file. Root separately authorized one brief return to my WC author files for its independent reviewer's genuine post-WC49 quantifier correction; those were refrozen as WC v3 and have remained frozen. That separate repair, its exact earlier-version history, and its pre-tool JavaScript parsing failure are recorded in the WC handoff. It supplies no CC proof input and is not counted as a CC numerical execution.

No Git or Forum action, guide edit, other-unit edit, historical-proof edit, or shared synthesis write was made.

## 7. Review object and final decision

| Review object | Bytes / LF / CR | SHA256 | Ordinary blob SHA1 |
| --- | --- | --- | --- |
| work/review-conditional-cumulant.md | 29858 / 287 / 0 | f591aa2be6133ec469c71c7fff271ce6028735b0ee95c242b2f085546a4da1ad | 722189a111d477cd4166539d97d2a9a7233fb963 |

This handoff does not contain its own self-referential identity. Its final identity is sent to root after writing, together with the work review's identity.

**PASS for the two exact author v2 objects in Section 1.** The increment is the original weak plane-response sign and controlled reduction, plus the two proved finite/likelihood obstructions. It is not a proof of strict original continuum-source non-Gaussianity, CC26, full-source recovery, or any complete field-limit/OS/conformal target. H2 and the positive lower-bound problem remain unpaid; G remains unexcluded. **Complete original target: OPEN.**

## 8. Reviewer-record v2: provenance-only correction

Root's complete reading of the final review identified one overstatement in work review Section 10: “reproducing its complete source and outputs” exceeded the retained output scope. The corrected phrase is “reproducing its complete executed source and the twenty reported numerical maxima”. The original maximizing edge/source tuples were not fully retained, and no complete saved stdout is claimed. The handoff's earlier Section 6 already states this narrower preservation scope.

The reviewer-record v1 objects are preserved exactly:

| Previous review object | Bytes / LF / CR | SHA256 | Ordinary blob SHA1 |
| --- | --- | --- | --- |
| work/review-conditional-cumulant.md | 29820 / 287 / 0 | ad5d5631a09ef1ca4c694e18739f012c87364578e9276d1a3c6341e675183ff7 | 09451bf57361900b36880d9ac7e5c932e08a1e66 |
| msg/review-conditional-cumulant.md | 13405 / 95 / 0 | 0ff49d5cb1ef9743285a317d803c68e53b0e47b9dada49168a0dbdfdcc1038db | c231bc3146d21506bf312d30ccae92a7de9608b6 |

Root saved these objects at /tmp/ising337-batch014-cc-review-v1-work.md and /tmp/ising337-batch014-cc-review-v1-msg.md; I verified both saved identities before the correction. A metadata-only comparison verifies that the work review changed by exactly the stated single phrase. This handoff updates its main-review identity and adds this history. No mathematical argument, author CC or WC file, execution count, or review decision changed. No new mathematical program or re-review of the unchanged proofs was performed. **PASS remains attached to the unchanged exact CC author v2 in Section 1; only the review record is now revision 2.**
