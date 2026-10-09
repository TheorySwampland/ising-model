# Complete nonauthor review: hit-conditioned IIC totals and the restart boundary

Ising 3.3.3; reviewer /root/new_unit_intake; author /root/transport_review; 2026-10-09 UTC. This review follows the separately frozen candidate-before-proof preparation and the HR-v1 author freeze. It covers all 175 LF of the main, HR1–16, every unnumbered statement, and all ten review-request items.

**Verdict: PASS for HR-v1 in its stated scope. Mathematical, theorem-scope, limit-order and attribution mandatory revisions: zero.** The proof identifies the complete total-current law after a deterministic hit and gives a strict finite-square obstruction to a universal single-current support replacement. It does not improve LM's same-scale meeting lower bound, establish an adaptive IIC restart, or pay MI's remaining scalar costs. The original non-Gaussian conformal-limit problem remains OPEN. This is one new HR review and zero new ancestor votes.

## 1. Exact object, independence and provenance

The accepted main is `hit-conditioned-iic-total-law-and-restart-boundary.md`, 17,834 B / 175 LF / 0 CR, SHA256 `e66cf733f50b96d254030e20d589b98400c8e291f6a215e8cbaa39dfb3862e39`, Git blob `36c607067a684f10e7b58b8dcc77f00bc2b3e178`. Its author freeze is SHA256 `58aebd266bb838aae20a0e07b90a5504072f34dc38ca2170b1426f498146fc2f`, Git blob `dfa4acd9a2502011d0f0333b9e7fd6d26b0684ee`. The exact inventory is 30 files, with 29 objects bound by that freeze. All were verified and preserved before substantive review and rechecked at the final review freeze.

My own 20-file / 19-bound preparation preceded access to the new formulas, proof, request and ledger: freeze SHA256 `c22d21febcb9570ccc94ebe98c6957b8de64b0e6e1f7a3e127d01ec4c953f9cb`, Git blob `df4216a5f515aaaec111cc15dc242fceeb7a0a45`. I supplied no HR switching, limiting or square-graph proof step before this review. Root supplied the research question and review coordination; the author ledger records no root proof contribution. The claim is assessed from the proof, not from this role declaration or prior PASS labels.

My earlier roles include CP/HC/RM and other history/posterior authorship, MC authorship, and AR/GM/UC/CK/DV/EH reviews. None is an HR coauthorship, and no ancestor is given a new vote. LM and IT were freshly read in the preparatory work without a second review vote. Transport's AR/GM/BI/MI/LM authorship and IT/EH reviewer roles are preserved. The historical AR screenshot/handoff correction is copied unchanged: no image was actually displayed by that old screenshot request, and AR has equations 1–17. HR introduces no new screenshot or primary-paper reading claim.

## 2. HR1–5: law, source normalization, all collisions and the finite switch

The starting law is one single-color current IIC rooted at a, independently multiplied by an ordinary critical free vacuum current. It is not a normalized singleton-source free-current partition law. The observation to be identified is the sum of the two integer arrays, not the original ordered color record. Repeated physical labels cancel in finite source sets only; at y=a the target event is certain and the right side is the sum of an independent vacuum and the same rooted IIC, with its summands interchanged.

I reconstruct HR5 directly at a fixed total integer current N. Color allocations with a prescribed boundary have equal factorial-weighted mass whenever that boundary has even parity in every total-support component. In the (ab,empty) sector, the total has boundary ab. The allocation with color boundaries ay and by exists exactly when a and y belong to the same total component: when a differs from b, a and b already share that component; when a=b this is precisely the additional feasibility condition for the equal pair sources ay,ay. Multiplying by an arbitrary bounded function of N preserves the allocation equality. Division by the square of the vacuum partition gives exactly

\[
 G_H(a,b)E_H^{ab,0}[1_{a\leftrightarrow y}F(N)]
 =G_H(a,y)G_H(b,y)E_H^{ay,by}F(N).
\]

There is no extra vacuum normalizer, factor two, or third current. If a=y or b=y, one switched sector is vacuum and the left event is certain; if all three marks coincide, both sides are vacuum products. The argument also treats a=b distinct from y. These cases are genuine physical-mark cases, not excluded diagonals.

For the free-volume passage I checked the actual FE statement, beyond a source-component summary. FE permits an arbitrary fixed finite mark set M and records all complete union components meeting M, including both colors' integer counts on every edge internal to their union. Add a,b,y and both endpoints of every cylinder edge to M. Every observed edge then has both endpoints in this union and its two counts are recorded; if endpoints belong to different components, both counts are necessarily zero. The hit event is also a function of that record. FE4 therefore supplies joint TV convergence for the nonlocal hit and all the cylinder counts, separately in sectors (ab,0) and (ay,by). FE15–18 and the corresponding full-count review verify that this is the actual product current law. Sources, marks, paths and cylinder remain fixed before exhaustion. The finite-path lower bounds keep all spin normalizers positive. No uniformity in the distant endpoint is invoked.

## 3. HR6–10: unchanged Gaussian prior and the exact tilted normalization

At each fixed width s, the original ordered pair prior is w_s(a)w_s(b)G(b-a)/V_s. Translating the first mark to zero and summing over a with d=b-a gives precisely q_s(d)=L_s(d)G(d)/V_s. The total mass is one, the diagonal is included, and all sums converge absolutely since the Gaussian is summable and 0<G≤1.

Multiply the already exhausted HR5 at (a,b)=(0,d) by L_s(d)/V_s. The resulting right mass is G(y)L_s(d)G(d-y)/V_s. Its sum is G(y)K_s(y)/V_s, so the correct normalized far-source law is L_s(d)G(d-y)/K_s(y). This verifies HR7–8, including the cancellation of the original factor G(d). For bounded signed F the absolute sum is at most its supremum norm times this finite positive mass. The short factor Q^{0y} is unchanged with d and remains independent of the far-source mixture. The tilted law is openly identified on the switched side; it is not relabeled as the original endpoint prior.

I also checked the actual old AR9–16 formulas. K_s(y) is Cov(X_w,X_{shifted w}), and both variances are V_s, giving K_s(y)≤V_s. Its strict positivity follows from positive Gaussian coefficients and positive finite-distance correlations. Translation invariance gives 2(V_s-K_s(y))=V(w_s-shift_y w_s). The old Gaussian difference bound and fixed-dilation variance bound yield 1-K_s(y)/V_s≤C|y|²/s² for fixed y and large s. This is a covariance statement, not a pointwise ratio G(d-y)/G(d) limit.

For any fixed finite D, Cauchy–Schwarz gives L_s(d)≤Σ_a w_s(a)²≤Cs³. The old Gaussian comparison gives V_s≥cs³λ_s, and critical susceptibility divergence gives λ_s→∞. Hence K_s(y)/s³→∞ by HR9, and the actual tilted mass of D tends to zero. This proves HR10 without assuming d avoids y beforehand: the d=y vacuum term is included and vanishes as part of this finite set. At y=0, K_s(0)=V_s and the same conclusions hold.

## 4. HR11–12 and HR3–4: both limits and full-array identification

The adopted Panis contract is the precise old AR/IT one: for a fixed finite number of colors, including the single-color case, the current IIC is the direction-independent local limit of the original finite-source infinite free current. I freshly checked IT §3's exact quantifiers; no new primary-paper proof audit or visual inspection is claimed. On a fixed finite edge set, the integer state space is countable discrete. Pointwise atom convergence to the probability law supplied by that theorem gives TV convergence. Tensoring with a fixed independent Q^{0y} and mapping to the finite sum array are TV contractions. A direction-independent limit is uniform outside a sufficiently large fixed displacement ball for the chosen local test and tolerance. HR10 removes the remaining mass inside this ball. This proves HR11 for every bounded total cylinder; no growing edge set is used.

Local convergence alone would not pass the complete hit on the left of HR8. The candidate supplies the necessary separate estimate. For H_L={0 connected to y within Λ_L}, full hit minus H_L is exactly the AR return event. Thus for a bounded signed cylinder F,

\[
 \left|E_{\mathcal Q_s}[(1_{\mathrm{hit}}-1_{H_L})F]\right|
 \le\|F\|_\infty\mathcal Q_s(\mathrm{hit}\setminus H_L)
 \le2\|F\|_\infty S_L(y).
\]

AR11 is uniform in the original Gaussian width after the fixed-source free-volume passage, so it is uniform in s here. Choose L large enough to contain the fixed cylinder and y. The test 1_{H_L}F is local, and the original q_s mixture therefore converges to its IIC expectation. After this s-limit, increase L. Every fixed-vertex connection has a finite path witness, so H_L increases to the full hit under the limiting law; bounded convergence applies even though the root component is infinite. The displayed uniform remainder tends to zero. This proves joint convergence of the hit with F, which is strictly stronger than merely knowing the hit probability.

Combining this limit with HR9 and HR11 proves HR4 for all cylinder indicators. Both sides are finite measures on the countable product of total integer edge counts; cylinders form a generating pi-system including the whole space. Uniqueness of finite measures extends the equality to the full product sigma-field. Taking F=1 yields mass G(y), positive by a finite-path bound; dividing gives HR3. Translation yields every fixed a,y. This full-array equality is a consequence of the established fixed-cylinder identities, not a claim of full-array TV convergence in s or of a uniform error for moving events.

The support consistency check is sound. Under Q^{ay}, finite-source component finiteness and parity force a,y into the same finite component when they differ. Under the single-color IIC at y, local parity is odd only at y; a finite y-component would violate the finite handshake identity. Hence that component is infinite, and their summed current joins a,y to infinity. At a=y the zero-length path handles the same assertion. None of this identifies the ordered original colors conditionally on the hit.

## 5. HR13–15: independent exact square calculation and its scope

The four vertices form a genuine induced nearest-neighbor square in the cubic lattice. At every fixed J>0 the even-edge current sum is C=cosh J, the positive-even sum is E=C-1, and the odd sum is S=sinh J. On a square the vacuum parity solutions are empty and the complete cycle, whereas adjacent pair sources admit exactly the direct one-edge path and the complementary three-edge path. Therefore the two unrestricted sums are C⁴+S⁴ and SC³+S³C, and their all-four-positive restrictions are E⁴+S⁴ and SE³+S³E. This is the exact integer-current law without count truncation or an odd-support substitution.

For an independent algebraic reconstruction put u=E/C and t=S/C. Then t²=2u-u², and division first gives p_ab=(u³+t²u)/(1+t²)=2u²/(1+2u-u²) and p_0=(u⁴+t⁴)/(1+t⁴). Expanding the latter numerator gives u²(2u²-4u+4), as stated. The cross-multiplied difference after removing u² is

\[
 (2u^2-4u+4)(1+2u-u^2)-2(1+4u^2-4u^3+u^4)
 =-4u^4+16u^3-18u^2+4u+2
 =2(1-u)^2(1+4u-2u^2).
\]

Thus HR15, including its denominator and constant, is exact. Since 0<u<1 for every finite J>0 and 1+4u-2u²=3-2(1-u)²>0, the difference is strictly positive. No value or approximation to β_c is needed; setting J=β_c is permitted. I performed this recomputation analytically, with zero mathematical programs, symbolic executions or numerical samples.

The event that all four counts are positive is increasing both in integer-coordinate order and in positive support. Its lower probability under the pair-source law refutes that law's stochastic domination over vacuum support on this finite graph. Consequently a rule claimed uniformly over all retained cubic graphs fails. The example does not assert failure on the undeleted infinite lattice, after adding a specified IIC current, or for the particular two-root meeting event. The main explicitly preserves these distinctions, and I accept only that narrow obstruction.

## 6. Original meeting law, colors, histories and all unpaid limits

The auxiliary s-mixture is a proof of the specified IIC law. It never changes the actual source scale R, the full Gaussian pair prior π_R, its product across two experiments, or the prescribed SQ family. In MI's IIC reference the second endpoint labels remain physical marks but are not source charges. Repeated labels in that reference therefore do not turn an IIC into an ordinary vacuum. This is compatible with the distinct cancellation rule for the finite short current Q^{ay}.

HR3 conditions on a fixed vertex's membership and on nothing else. Choosing y from the current, imposing a first-hit rule, or conditioning on failed earlier meetings supplies additional events or weights. The displayed law does not erase that information. Even in its valid deterministic case, the short factor is Q^{ay}, not vacuum. Adding a new independent vacuum to each of two switched pairs would provide two IIC-plus-vacuum subconfigurations but enlarge four colors to six. The candidate correctly states that the cost of this change has not been paid.

EH's history kernel has a different conditioning field: the full original infinite component is revealed before exterior two-vacuum component exploration. It does not regenerate an IIC through the root component. IT supplies probability one for global intersection and qualitative fixed-inner-radius mixing, not a uniform finite-radius success hazard along a failed-meeting history. These uses agree with the actually read old texts. LM's cϑ_R internal meeting lower bound and its source/bubble ratio retain their original attribution and hypotheses.

The two limits in HR16 remain uncommuted. Fixed-R exhaustion of the observation radius follows from global meeting, but no bound here controls the R-first limsup of Ω_R(M). The one-sided finite-source discrepancy E_R(M) and augmentation gap Γ_R also remain. The manuscript neither proves a new positive scale-independent meeting amplitude nor supplies the original non-Gaussianity, η>0, uniqueness or conformal covariance target. Those conclusions cannot be inferred from this review verdict.

## 7. Reading depth, execution and final disposition

The main175 LF and request16, contribution ledger19, author-preparation narrative35 and supplementary-reading record65 were read completely. The candidate-preparation packet's exact source scope remains unchanged: 1395 fresh old-source LF and 605 disjoint retained LF. In this review the additional fresh mathematical-source selections are AR27–177 (151), AR-review1–86 (86), IT20–74 (55), FE1–50 plus139–190 (102), and FE-review71–109 (39), totaling433 LF. Of these,145 repeat fresh ranges in the pre-candidate preparation. The combined distinct fresh source coverage is therefore1683 LF, with458 LF retained from the original preparation after excluding newly reread AR ranges. The rest of the additionally copied FE texts is not credited as newly read. Administrative rereads and duplicate displays are not added to these mathematical-source totals.

The full FE source strings were bound through their existing frozen source packet, but only the displayed selections receive current reading credit. AR/IT provide the inherited Panis contract; no new external retrieval or external whole-paper audit occurred. GM and CK supplements were copied as part of the unchanged author packet and their reading ledger was examined; their bodies were not newly read for this review and are not extra premises. Metadata files verified by hashing are not counted as mathematical text read.

There were zero mathematical programs, numerical/symbolic scans, received helpers, remote GETs, primary-paper retrievals or repository mutations in this review. Two self-written uv metadata invocations verify/copy originals and freeze the final packet; both succeeded. One display of the long verification JSON was truncated and is treated only as a partial display of metadata, not as source reading. Historical preparation failures remain in its unchanged execution account and are not relabeled as current successful work. Archived author/preparation scripts are inert evidence.

All ten request items are discharged by the reconstruction above and the accompanying evidence map. The original author30 and independent-preparation20 objects remain exact. HR-v1 is accepted without a revision request, with one new nonauthor review vote and no increase in any ancestor vote count.
