# P48 complete independent nonauthor review: polynomial balls and actual post-source split

Reviewer: `/root/p42_nonauthor_review`. Unit: **Ising 3.3.1**.

**Review state: final frozen nonauthor review. Finalized UTC: 2026-10-09T12:51:13.858733+00:00.**

Created UTC: `2026-10-09T12:47:43.982662+00:00`.

**Verdict: PASS within the four frozen subjects' stated mathematical scope. The earlier bibliographic erratum has been corrected in the separately frozen PGN v2 ledger.** No required mathematical revision or open mathematical blocker was found. This is a fresh P48 review, not a reuse of the P47 vote.

## 1. Exactly four frozen subjects and personal new reading

| Subject | Bytes / LF / CR | Personal new read ranges (raw LF) | SHA-256 | Git blob SHA-1 |
|---|---:|---|---|---|
| `p48-polynomial-original-target-balls.md` | 22842 / 346 / 0 | 1–175, 176–346 | `746c7e8d0885e1aecf2217ccfbd682e5f40c9d8009d46cea02e493e3c22eab6c` | `0db20ecbd0b4cec593bac2ca49a2cad054bdafb6` |
| `p48-polynomial-original-target-balls-v2.json` | 42674 / 773 / 0 | 1–250, 251–510, 511–773 | `2e24b3de69c23f957bdf0129aadf4c1e4095fa58d3713fec69fd3e391b47dc39` | `59bbfcc63c131fd84f897dc0bff7087e9f20a13e` |
| `p48-signed-post-answer-source-hit.md` | 21976 / 322 / 0 | 1–165, 166–322 | `4f3b5d2b732f2dde202ec39f67cbe1ec6d27886a8de5e2c3c8b877d0173a17d0` | `ca478f4a25da407df7b7176eed08f55fbb4b8b24` |
| `p48-signed-post-answer-source-hit.json` | 22581 / 412 / 0 | 1–210, 211–412 | `fc2c83c6fd55150817aab11f3eeb2598689a8ad8b30be9ec51d29430bf2632b3` | `ab305920128e7e01cea4758b7956431d0b6d217f` |

All subject paths are in `/workspace/scratch/f437ce306642/`. Every listed line was personally read in untruncated outputs. Both complete ledgers were strictly parsed with duplicate-key rejection, and their manuscript bindings were checked. Root, A and B are author-side participants. I supplied no candidate or mathematical repair and count no old review as this new vote.

**33 analytical groups follow: PGN 14, SHR 16, COMMON 3.** The 19 source/binding/correction identity checks are separate metadata, not proofs. The four target freeze guards and earlier-artifact preservation checks are also separate.

## 2. Resolved bibliographic erratum and the exact replacement target

**P48-META-01, resolved.** The initially supplied PGN v1 ledger field `/primary_read/authors` said `Hugo Duminil-Copin and Christoforos Panis`. The personally read [official arXiv v2 page](https://arxiv.org/html/2404.05700v2), rendered line 36, names **Hugo Duminil-Copin and Romain Panis**. After my report, root created the separately frozen `p48-polynomial-original-target-balls-v2.json`, preserving v1. I personally read all 773 lines of v2 anew in the listed ranges, strictly parsed it, and verified that replacing the one incorrect name is the entire byte difference. I also fully read the 36-LF correction record `/workspace/scratch/f437ce306642/p48-pgn-author-name-correction.json`. The final four-subject vote binds v2; the original 773-LF v1 reading and correction record are history, not a fifth or sixth target. No mathematical author text changed and this reviewer supplied no mathematical repair.

## 3. PGN: independent analytical checks

### PGN-A01: The same critical full-Gaussian experiment and supported test remain

Scope: PGN1-PGN7. Verdict: **PASS within stated mathematical scope**.

- At fixed real R the generating marks retain w_a w_b G_G(a,b)/V and the independent ordered target pair retains its joint covariance-weighted pi. Only the pair is independent of the generating sample; x and y are not sampled independently.
- The actual h includes the original-heavy answered loss before nu<=T and the original continuation. Common L, xi, proper R, the two original residual sources, rho and the original event A are unchanged. Source ratios are only used on supported prefixes.
- The old exponents satisfy theta in (0,1), alpha>=0, alpha<1-theta/2, sigma in (0,1/2), and gamma=alpha+theta/2>0. PGN6 is exactly the strict complement of FD17 together with the old feasible-post-source maximum test.

Boundary: The analytic ball radius changes no kernel, source law, likelihood observation, initial event, retained FD test or physical scale.

### PGN-A02: The classical lower bound is an identified full-space input

Scope: PGN8 and DCP primary source. Verdict: **PASS within stated mathematical scope**.

- The personally opened DCP v2 source uses the free zero-field nearest-neighbour model and the infinity norm. Its (1.7) supplies c/|x|^(d-1) at criticality away from zero. At d=3 translation invariance and a decreased c0<=1 give c0/(1+||x-y||_infinity)^2, including G0(x,x)=1.
- The estimate is applied only to the original undeleted lattice correlation G0. No deleted-graph, finite-ball or outer-boundary lower bound is used.
- Equation (1.7) is an attributed classical input. The new theorems later in that paper, the existence of a critical exponent, and a pure-power asymptotic are unnecessary for PGN.

Boundary: The initially supplied v1 ledger's second-author error was corrected in separately frozen v2. I newly read all 773 v2 lines as the current target. The official version and mathematical input are unchanged.

### PGN-A03: The fixed analytic exponent and explicit threshold preserve strict separation

Scope: PGN9-PGN10. Verdict: **PASS within stated mathematical scope**.

- eta_*=min(gamma/4,(1-theta)/6) is positive and gamma/2-eta_* is positive. eta_* is an analytic radius exponent, not the physical critical exponent eta.
- For delta<=delta0 the definition of delta0 gives sqrt(c0) delta^(-gamma/2)>=6 delta^(-eta_*). The original strict G0<delta^gamma makes 1+distance strictly greater than that quantity.
- Since delta<=1/2, delta^(-eta_*)>=1 and floor(delta^(-eta_*))>=1. Thus distance>6 delta^(-eta_*)-1>=5 delta^(-eta_*)>4 floor(delta^(-eta_*)). The strict original threshold has not been weakened or reselected.

Boundary: The theorem is restricted to its explicit positive small-deficit range. It assumes no relation between R and delta_R and constructs no collapse family.

### PGN-A04: The completed cap is multiplied by the future event on the same sample

Scope: PGN11-PGN12. Verdict: **PASS within stated mathematical scope**.

- CGN gives the pathwise selected loss cap sum h<=1_A min(xi,Lambda). On every counted pre-answer index R<=Lambda and L<=R; later L decrements telescope even if the last R overshoots. The cap is a statement about actual answered losses.
- The original record is a measurable function of the generating full-current sample. Pulling this cap back first permits multiplication by Bad_L, although that event need not be terminal-record measurable.
- The rooted queried genealogy lies inside the same complete K. Therefore failure of Far_k,L implies this same-sample Bad_L. The whole lost sum is bounded by Lambda times its indicator before expectation.

Boundary: No proper-Q completed density or original Lv compensator is applied after conditioning on the future Bad event.

### PGN-A05: The polynomial neighbourhood error has the displayed positive power

Scope: PGN11-PGN13. Verdict: **PASS within stated mathematical scope**.

- GN supplies q_*<=8 delta with the full Gaussian and the actual target marginal. Its arbitrary integer-L union bound gives b(L)<=min(1,16(2L+3)^3 delta). No additional IP-H or neighbourhood-law change is needed.
- The actual lost mean is bounded both by M_R and by Lambda b(L), giving the minimum in PGN12. All means involved are finite and nonnegative, so their difference is legitimate.
- For L=floor(delta^(-eta_*)), 2L+3<=5 delta^(-eta_*). The coefficient is 16 times 125=2000 and the exponent 1-theta-3 eta_* is at least (1-theta)/2>0. Since delta<1, this gives the final inequality in PGN13.

Boundary: This pays the larger-radius neighbourhood loss, without claiming its error is better than the logarithmic error. No IP-H is needed for this upper bound alone.

### PGN-A06: The entire incident layers survive, including the prospective query

Scope: PGN7 and section4 geometry. Verdict: **PASS within stated mathematical scope**.

- Induction on the nominal source rule puts every old query and the prospective edge at a vertex of the queried genealogy. This remains true for a query driven by the second colour.
- If such an edge touched a target ball, its genealogical endpoint would be at infinity-distance at most L+1 from the target, contradicting Far. Thus no queried or prospective edge touches either ball.
- The distance>4L and L>=1 give disjoint complete lattice balls with no nearest-neighbour edge between them. Their full incident layers survive in both H and D=H-e. Both original sources lie outside, while the test first source has exactly one target in each ball.

Boundary: Deleted genealogical edges are not surviving connecting paths. Repeated targets and target/genealogy incidences retain their original probability mass and the stated test/near treatment.

### PGN-A07: The disjoint target arms follow from complete-component source parity

Scope: PGN14. Verdict: **PASS within stated mathematical scope**.

- On the test disconnection event, K_x and K_y are different complete support components. The fixed finite-source critical construction makes these components finite almost surely, so their source parity is even.
- Each component contains one physical target and not the other. Consequently each has odd S-parity and at least one S vertex. All S vertices lie outside the corresponding ball.
- Support connectivity supplies a path from each target out of its ball to an external S vertex, and the paths cannot meet because their complete components differ.

Boundary: This is a property in the stated auxiliary test law. It is not a small-probability arm estimate, a source reset or independence of two IICs.

### PGN-A08: Four finite current factors retain all boundary sources and normalizers

Scope: PGN15-PGN17. Verdict: **PASS within stated mathematical scope**.

- Every crossing edge is placed in E_out. Given both entire exterior integer currents, the source equation inside each ball is A_i,j=(B_i intersect Q_j) triangle T_i,j. The handshake parity forces T_1,j odd and T_2,j even on supported exteriors.
- The intact finite ball is connected, so every resulting even source set is feasible. T_1,j can contain many vertices and T_2,j can be nonempty.
- Factoring the finite factorial-current weight over the four disjoint interior edge sets gives four separately normalized factors. Their partition factors remain in the exterior marginal, together with its exterior source constraints and global Z_H^(S triangle X) Z_H^empty.

Boundary: The actual proper N1 remaining pair has second source S2. Sharing a finite interior specification cannot identify its exterior law with this vacuum-second test.

### PGN-A09: The critical exterior kernel is justified before the global connectivity test

Scope: PGN16-PGN18 and critical paragraph. Verdict: **PASS within stated mathematical scope**.

- At fixed R and prefix the chosen ball radius and crossing cut are finite. The interior conditional kernel depends only on finitely many exterior parity bits.
- The source-independent factorial decorations turn local parity convergence into total-variation convergence of finite integer vectors. Bounded interior/exterior cylinder identities therefore pass; a monotone-class argument gives the conditional kernel for almost every whole exterior.
- Only then does disintegration insert the measurable global disconnection indicator and yield chi=integral Theta dPi_out. Pi_out is an actual critical pushforward probability, not a ratio of infinite partition sums.

Boundary: No global connection event is inferred from cylinder convergence, no whole exterior atom is assumed positive, and no estimate uniform in the growing radius or boundary-source cardinality is used.

### PGN-A10: The localized original coefficient preserves the late shifted source

Scope: PGN19. Verdict: **PASS within stated mathematical scope**.

- The new Far mask is predictable and can be included in the entire OC11 score. Original generating and target weights give the same four-mark coefficient as CE17/GN18.
- The parity-prefix mass is taken after integrating the common integer magnitude kernels. Using zeta_F=d zeta_(F+e), the exact TV t|det|/(NN-prime), and s=N/d, s-prime=N-prime/d yields W4 G0 t^(n+1) zeta_(F+e)^2 L(s2/s-prime)|det|.
- Replacing chi by its actual exterior disintegration changes none of these factors. Nonseparating bridges have zero disagreement; no fictitious determinant is evaluated at an unanswered separating query.

Boundary: The radius and source parity do not cancel s2/s-prime or give a vanishing upper bound for this long-arm mean.

### PGN-A11: Only the neighbourhood term changes in the old conditional lower comparison

Scope: PGN20-PGN21. Verdict: **PASS within stated mathematical scope**.

- The unlocalized actual chi mean dominates the old bounded response because 0<=f<=chi. PQ19 contributes its exact psi term, actual discarded mass and the common-survival error containing n_A/Lambda, ell/(1-rho), and d_A.
- Subtracting PGN13 changes only the neighbourhood error. n_A remains the proper N1 crossing mass, d_A remains the original P separation-sector mass, and ell is the ordinary original covariance loss.
- Under precisely PQ23 H/IP-H family conditions and the eventual old n_A>=n0, the original discard/survival terms and the new polynomial error vanish. Monotonicity and continuity of psi give the claimed positive liminf.

Boundary: The new upper is no-IP-H; the whole positive lower theorem still has its original assumptions. No n_A positivity for every event or scale is asserted.

### PGN-A12: The new no-through probability defines only a subcost

Scope: PGN22-PGN23. Verdict: **PASS within stated mathematical scope**.

- The new-radius exterior no-through probability is a fixed-prefix scalar in the genuine H-test exterior marginal. It is predictable and is set to zero off the selected supported region.
- Any support path between the two balls has an exterior segment touching both. Absence of such an exterior component therefore prevents every interior completion from connecting the targets.
- Thus 0<=r0_poly<=chi and 0<=J0_poly<=I_poly. The latter ordering supplies no positive lower bound for J0_poly and no ordering between old and new radius values.

Boundary: The H-test scalar is not a sampled event in the separate D-current mixtures used in the query-root identity.

### PGN-A13: Every radius-dependent QP hypothesis is re-established

Scope: PGN24-PGN25 and section7 table. Verdict: **PASS within stated mathematical scope**.

- The two target balls are separated and intact; Far excludes both actual query endpoints from target coincidences. The supported nonbridge source feasibility and allocation argument therefore retain four distinct counted physical endpoints.
- The new scalar c_poly is the same original masks times G0 L r0_poly/s-prime. Since L<=R=s-prime/(G0 s), it is bounded by 1/s at a fixed prefix.
- QP14 applies to the same bounded total-current function of complete query-root components and their exterior correlation. Its two cross-pair laws have coefficient one each. Reindexing the second Gaussian target sum yields both ordered c_poly(X1,X2) and c_poly(X2,X1).
- The no-hit ordinary-loss argument needs only the predictable score (L/R) Far r0 in [0,1], so its ell payment remains valid. The actual s2 and all other displayed source factors remain in the positive source-hit term.

Boundary: No frozen QP wording is edited. This is a proved new-radius application of the old QP argument, not an extension of SHR to this radius.

### PGN-A14: The positive resummation and fixed-scale limit order do not pay the remainder

Scope: PGN25 and section8. Verdict: **PASS within stated mathematical scope**.

- At one prefix s>0 and the full Gaussian is summable, so c_poly<=1/s makes the complete two-target sum finite before reindexing. Each rooted single-current mixture has its actual F_D,w normalizer and adds no vacuum.
- The complete-root TV passage is used only at fixed finite deletions and fixed sources. Full marks are restored with fixed-R test and source parameters; the outer positive prefix sum is defined directly in the critical law by Tonelli.
- The outer X_poly sum may be infinite. The delta-family limit is subsequent and introduces no equality with unproved infinite-horizon finite-volume expectations or relation between delta and R.

Boundary: PGN19 remains unpaid, and PGN25 supplies neither a finite/vanishing X_poly bound nor independent-IIC transport.

## 4. SHR: independent analytical checks

### SHR-A01: The objective is the original J0 with its actual answered loss

Scope: SHR1-SHR4. Verdict: **PASS within stated mathematical scope**.

- The generating and independent joint target priors remain the original full Gaussian law. Common L and the observation nu<=T retain their CR/FD definitions and the original continuation.
- The score Far*r0 is the same bounded predictable QP scalar, with the original radius. It is not a future event in the SG auxiliary currents. Hence OC11 applies to this whole score.
- The pathwise loss sum is bounded by 1_A xi, whose original mean is at most three. Therefore the unchanged J0 is finite before any auxiliary signed decomposition.

Boundary: The polynomial-radius manuscript is not a premise for SHR, and a future combined application is not included in this review.

### SHR-A02: All supported source factors and the original prefix coefficient remain

Scope: SHR3-SHR4. Verdict: **PASS within stated mathematical scope**.

- A nonbridge deletion preserves deterministic graph components, and T keeps x and y connected before the query. Both original and shifted post-answer first sources are feasible, so N=ds and N-prime=d s-prime are positive. The auxiliary E triangle X source is also feasible.
- The second-colour source factor s2 is generally nontrivial. It is the original before-answer factor; integrating the unchanged second-colour answer does not reset that source.
- The original parity-prefix mass, zeta_F=d zeta_(F+e), target G0 weight and exact TV yield the stated W_lambda times |det|. The formula describes the parity prefix after common magnitude integration, not a full integer-cylinder probability.

Boundary: Zero masks are applied before division, zero-disagreement bridges are assigned zero, and an unanswered separating edge is not treated by a nonbridge kernel.

### SHR-A03: The determinant sign selects exactly the original-heavy first answer

Scope: SHR5-SHR6. Verdict: **PASS within stated mathematical scope**.

- Subtracting ta1/N from tb1/N-prime gives t(a0 b1-a1 b0)/(NN-prime). If this is positive, the original excess is on the even first answer; if negative, it is on the odd answer.
- The common second-colour kernel multiplies both first-colour laws and leaves this orientation unchanged. Thus eta_*=1_{det<0} is the genuine heavy first answer at a mismatch.
- The first residual source after that answer is S_hat=S triangle eta_* E on D. At det=0 the analytic even convention does not request a residual law or create a mismatch contribution.

Boundary: This orientation needs no assumption that the selected query vertex belongs to the first source; second-colour-driven queries are included.

### SHR-A04: The heavy post-source changes the root sign, not the auxiliary law

Scope: SHR7. Verdict: **PASS within stated mathematical scope**.

- Under the actual fixed-prefix auxiliary (E triangle X,empty) law, on u not connected v the two physical query roots lie in different complete components, E is contained in U, and exactly one endpoint is in K_u.
- Consequently S_hat outside U equals S outside U, while its K_u parity is multiplied by (-1)^eta_*. The signed SG11 allocation identity therefore gives the displayed |det| identity with unchanged H_aux and g_out squared.
- The finite allocation cancellation occurs on connected roots; on disconnected roots the even/odd feasibility difference leaves exactly the exterior feasibility factor. The full positive H_aux normalizer is retained.

Boundary: The post-answer source enters the signed test only. No original or proper remaining-current law is replaced by the auxiliary source law.

### SHR-A05: The post-source no-hit term is nonnegative and the hit is signed

Scope: SHR8-SHR9. Verdict: **PASS within stated mathematical scope**.

- On S_hat intersect U empty the root sign is +1, so A0 is nonnegative. The complementary hit expectation retains its sign and satisfies Y=|det|-A0 exactly.
- A nonzero exterior correlation requires an even feasible exterior source. Since S_hat is even, a nonempty S_hat intersect U then contains at least two points; its equality to a two-or-more indicator is legitimate under that weight.
- At one supported prefix these kernels are bounded expectations with H_aux<=1. Neither Y itself nor the expanded hit integrand is assumed nonnegative.

Boundary: No exchange of positive part or absolute value with the auxiliary expectation is made.

### SHR-A06: The GKS bound uses the actual post-answer source on D

Scope: SHR10. Verdict: **PASS within stated mathematical scope**.

- On the no-hit event, S_hat is outside U. Vertex-deletion monotonicity gives g_out<=g_D(S_hat)=a_eta, hence A0<=a_eta squared times C_EX.
- For the even branch, a0<=s by deleting e. For the odd branch, a1<=g_H(S triangle E), while GKS gives g_H(S triangle E) G_H(E)<=s.
- The actual edge e is present in H, so G_H(E)>=t>0. Thus a1<=s/t. This estimate holds regardless of source size or which colour selected u.

Boundary: There is no lower bound for an arbitrary deleted-graph long-distance correlation and no restoration of e in the auxiliary D law.

### SHR-A07: Every original factor cancels in the claimed no-hit payment

Scope: SHR10-SHR11. Verdict: **PASS within stated mathematical scope**.

- The exact ordinary covariance decrement is Delta=t C_EX/d. Multiplying its ordinary target weight by the original prefix mass gives dL_R=W4 t^(n+1) d zeta_(F+e)^2 s s2 C_EX.
- The no-hit W_lambda A0 bound divided against that positive measure has factor c a_eta squared/(d s)=(z/d)(a_eta squared/s squared), with z=c s=(L/R) masks r0 in [0,1].
- Using d>=1 and a_eta<=s/t gives the bound t^(-2). Zero C_EX entails zero terms and requires no division. Summing the nonnegative ordinary loss over the original full Gaussian gives N0<=t^(-2) ell<=t^(-2) delta.

Boundary: No lifetime, initial Lp or late inverse-source moment enters. The surviving factors are retained until the displayed equalities, not silently dropped.

### SHR-A08: Clipping is a predictable analytic fraction with a correct zero case

Scope: SHR12. Verdict: **PASS within stated mathematical scope**.

- At a fixed original pre-answer prefix, D,S,X, the two first-answer probabilities and their heavy orientation are determined. The auxiliary no-hit expectation is a number determined by these same fixed data.
- Therefore alpha_pay=min(1,A0/|det|) on nonzero determinant is measurable in that pre-answer sigma-field and lies in [0,1]. It uses no future original answer or sampled auxiliary current.
- The zero-determinant convention alpha_pay=0 is harmless: there is no actual disagreement mass. Off the supported selected mask it is also zero. This alpha is distinct from the old FD exponent.

Boundary: The clipping is a weight on the unchanged original completed measure, not a new experiment or a new stop.

### SHR-A09: The finite residual is an actual original-completion submeasure

Scope: SHR13. Verdict: **PASS within stated mathematical scope**.

- Apply OC11 separately to the two entire predictable scores Far*r0*alpha_pay and Far*r0*(1-alpha_pay). Both retain the genuine heavy original answer and original continuation.
- The paid contribution is W min(|det|,A0). Its complement is W(|det|-A0)_+=W[Y]_+, including the zero-determinant case where Y=-A0<=0.
- Consequently J0=P_paid+R_post, 0<=P_paid<=t^(-2) ell, and 0<=R_post<=J0<=3. The difference J0-R_post is controlled by the same ordinary budget.

Boundary: The positive part is after the fixed-prefix auxiliary expectation. This does not bound the positive part or absolute value inside the current expectation.

### SHR-A10: The optional cap applies only to the same actual loss sum

Scope: Unnumbered cap after SHR13. Verdict: **PASS within stated mathematical scope**.

- Under the actual CR priority, xi>Lambda triggers a time-zero crossing and contributes no counted loss. If xi<=Lambda, the decreasing common L loses at most 1_A xi.
- Thus the original answered sum, and hence J0 with its bounded scores, is at most 1_A min(xi,Lambda). Taking the original expectation gives the optional min(3,Lambda) upper.
- This is consistent with the credited CD completed pathwise cap and does not require a post-answer likelihood cap or a new proper-Q terminal argument.

Boundary: The cap says nothing about an auxiliary occupation sum without the mismatch decrement.

### SHR-A11: The signed resummation retains the actual ordered scalar coefficients

Scope: SHR14-SHR15. Verdict: **PASS within stated mathematical scope**.

- The coefficient c_tilde=c(1-alpha_pay)epsilon obeys |c_tilde|<=c<=1/s at fixed prefix. The root sign is left in the total-current function; all target-dependent orientation, clipping and observation data stay in the ordered scalar.
- QP14 applies to the bounded signed total-current function by applying its positive identity to the positive and negative parts separately. On counted Far terms u,v,x,y are distinct, and one of the two cross pairings is feasible on separated roots.
- The original Far mask makes omitted repeated sectors have zero counted coefficients. The two feasible cross-pair terms keep coefficient one each; reindexing the second gives both c_tilde(X1,X2) and c_tilde(X2,X1), rather than twice one value.

Boundary: The mixture consists of two independent single sourced currents on the actual D. There is no added vacuum, IIC replacement or source-normalizer cancellation beyond the stated identity.

### SHR-A12: Only the proved inner and outer summation order is used

Scope: SHR15 and its summation proof. Verdict: **PASS within stated mathematical scope**.

- For a fixed generating prefix, s>0, |c_tilde|<=1/s, |g_out|<=1 and F_D,w(q)<=sum w<infinity. The full two-target sum is absolutely finite before reindexing.
- Each whole resummed conditional expectation, with its positive outside prefix factor, equals the target sum of W[Y]_+, hence is nonnegative after the auxiliary average.
- These already averaged prefix contributions sum finitely by SHR13. No total absolute-integrability statement over the expanded prefix/current product space is inferred from this fact.

Boundary: Inserting absolute values before the auxiliary average or applying Fubini across the expanded signed space is not justified by the manuscript and is not endorsed.

### SHR-A13: The critical construction precedes sign selection and clipping

Scope: Section7 critical passage; SHR7-SHR15. Verdict: **PASS within stated mathematical scope**.

- For fixed sources and finite deleted edges, SG supplies the genuine critical auxiliary law with finite complete query-root components. Their finite incident integer records form a countable space with cylinder atom convergence and total limiting mass one, giving TV convergence.
- At fixed finite U the exterior source is unchanged and the corresponding finite-deletion correlation converges, bounded by one. Finite truncation of complete root data passes the bounded signs and no-hit/hit indicators. QP supplies the same passage for both feasible cross pairings.
- The heavy sign, the zero-determinant convention and alpha_pay are defined from the resulting critical fixed-prefix expectations. One may use the two fixed-source identities there before selecting the actual sign; no discontinuous sign or ratio is passed through weak convergence.

Boundary: The entire Gaussian is restored at fixed real R and original thresholds. No uniform source-distance, inverse-normalizer or lifetime estimate is assumed.

### SHR-A14: The signed hit numbers have finite averaged variation

Scope: SHR16. Verdict: **PASS within stated mathematical scope**.

- Pointwise Y=|det|-A0 implies |Y|<=|det|+A0 and [Y]_-<=(A0). Multiply by nonnegative W and sum the two already proved finite budgets.
- This yields sum W|Y|<=J0+N0<=3+t^(-2) ell and sum W[Y]_-<=t^(-2) ell.
- The absolute values here apply to fixed-prefix averaged numbers. This is compatible with an infinite sum of expectations of the absolute underlying current integrand.

Boundary: The statement does not supply total variation of the expanded auxiliary signed measure.

### SHR-A15: The unpaid opposing-parity sector is stated as an extended positive equality

Scope: SHR17 and pre-source comparison. Verdict: **PASS within stated mathematical scope**.

- Partition the post-source hit into its even-root and odd-root sectors Aplus and Aminus, both nonnegative. Then |det|=A0+Aplus-Aminus and A0+Aplus+Aminus=|det|+2 Aminus pointwise.
- Summing the latter equality uses only nonnegative extended sums. Since J0 and N0 are finite, unsigned hit finiteness is equivalent to opposing-sector finiteness, without subtracting two infinite terms.
- The pre-source signed split has positive side Apre0+Apreplus and negative side Apreminus. Its absolute majorant excess is twice their minimum, consistent with the limited comparison to QP13.

Boundary: Neither opposing post-source sector nor the pre-source excess is paid by the original completed cap alone.

### SHR-A16: Root incidence and the surviving goal are delimited correctly

Scope: Section6 root cases and final scope. Verdict: **PASS within stated mathematical scope**.

- If u is in S, an even heavy answer leaves that hit. An odd answer with v not in S moves the charge to v and still gives a hit; an odd answer with v in S removes both root charges and is the only listed case that can create a no-post-hit contribution.
- With exactly one query endpoint in S_hat, nonzero exterior correlation forces at least one additional source in U outside E by even total source parity. It forces no distance. With both endpoints present, they already account for two hits.
- Second-colour-driven queries require no first-source root-membership assumption. The finite R_post remains within t^(-2) ell of the same J0, but has no proved o(1) upper, and J0 has no positive lower or reverse comparison to I_ball here.

Boundary: No rare distant-hit interpretation, odd terminal capture or original TV/KL payment is proved.

## 5. Common scope and independence checks

### COMMON-A01: Four complete new targets are reviewed by a nonauthor

Scope: Both manuscripts and complete ledgers. Verdict: **PASS within stated mathematical scope**.

- Every raw line of the four exact frozen subjects was personally newly read in the recorded untruncated ranges; both ledgers were strictly parsed and their target bindings checked.
- Root, A and B remain author-side participants. I supplied no candidate or mathematical repair and reuse no earlier review verdict. Complete P47 personal source reading remains a source scope, not a P48 independent vote.
- Author pending text, source histories and historical remote declarations remain frozen. Bookkeeping identities, tag inventories and navigation are separate from these analytical checks.

Boundary: The P48 preparation record had zero targets and no verdict; it has not been retroactively changed.

### COMMON-A02: The two new manuscripts have no circular premise or unwritten combined adoption

Scope: Dependency and claim scope. Verdict: **PASS within stated mathematical scope**.

- PGN uses the already frozen CGN/QP interfaces and the classical full-space lower bound. SHR uses SG/OC/QP and the optional credited CD cap. Neither new manuscript requires the other.
- PGN explicitly reconstructs its QP application at the new polynomial radius. SHR expressly retains the old QP radius and does not claim the composition of its split with the new PGN geometry.
- SG late FW lower claims, additional primary theorems, peer navigation-only work, NT, SSW, UI/IT and later author investigations are not new premises or extra targets in this vote.

Boundary: The adoption process must keep the actual P47 acceptance/publication evidence separate from historically pending wording in these frozen ledgers.

### COMMON-A03: The advance and all remaining original obligations are separated

Scope: Final scopes of both manuscripts. Verdict: **PASS within stated mathematical scope**.

- PGN pays a larger-radius neighbourhood error in the original h mean and retains the full source-sensitive exterior kernel and conditional lower comparison.
- SHR gives an O(ell) paid fraction and an exact finite positive original submean close to J0. It controls averaged signed variation, while the opposing current-parity sector and vanishing residual bound remain unpaid.
- Neither result proves a collapse family impossible, a positive J0 lower, a vanishing upper for I_ball, original information payment/capture, or any of the full field/conformal conclusions O1-O5.

Boundary: All O1-O5 remain OPEN. Mathematical PASS is restricted to these frozen claims; P48-META-01 is a resolved bibliographic history item.

## 6. Actual personal source reading and unchanged identities

The companion JSON binds 15 unique local source identities, the two author-ledger/manuscript bindings and two correction metadata checks. It records authors' declared reading separately. These are my own actual source scopes:

| Source | Fresh personal P48 reading | Reused personal scope |
|---|---|---|
| CGN | None | Complete P47 personal manuscript LF1-97,98-193; no fresh P48 semantic reread. |
| CGN-ledger | None | Complete P47 personal ledger LF1-210,211-419; no fresh P48 semantic reread. |
| QP | None | Complete P47 personal manuscript LF1-151,152-301; no fresh P48 semantic reread. |
| QP-ledger | None | Complete P47 personal ledger LF1-218,219-436; no fresh P48 semantic reread. |
| GN | 50–183, 270–432 | Personal complete P46 LF1-468, including all proofs; P47 selected200-432. P48 selected ranges supplement that history. |
| SG | 1–170, 171–326 | Earlier personal complete P43/P46/P47 reads; independently freshly complete in P48 as shown. |
| OC | 49–140 | Personal complete P42 LF1-245 and P47 selected49-140; current selected range supplements the full prior read. |
| KS | None | Personal complete P47-preparation LF1-146, with earlier P42/P46 complete reads. No fresh P48 reread. |
| CRE | None | Personal complete P46 LF1-94,95-188. No fresh P48 reread. |
| CE | None | Personal complete P45 LF1-180,181-350 and P46 LF1-175,176-350. No fresh P48 reread. |
| PQ | 195–310 | Personal complete P44 LF1-344 and P46 LF1-172,173-344; current selected range supplements the full prior read. |
| FD | 115–216 | Personal P42 LF1-127 plus P43 LF128-333 form the whole body; P45 selected125-280. Current selected range supplements that history. |
| CR | 60–159 | Personal complete P43 LF1-323 and P47 selected1-155; current selected range supplements the full prior read. |
| CD | None | Personal complete P47 LF1-209 from the reviewer own exact copy of a direct immutable GitHub retrieval; no fresh P48 semantic reread. |
| CD-review | None | Personal complete P47 LF1-87 from the reviewer own exact copy of a direct immutable GitHub retrieval; old vote not inherited. |

The exact DCP preparation is preserved in `/workspace/scratch/f437ce306642/p48-review-preparation-read-record.md` (2469 B / 29 LF) and its JSON (6754 B / 226 LF). I directly read official rendered lines 0–158 before the P48 target freeze. This includes the complete printed Theorem 1.3 proof, but only the stated classical (1.7), model/norm and attribution are used in PGN. No original Simon/Lieb whole proof or complete DCP paper was newly read. The preparation issued no P48 vote and has not been retroactively edited.

My CD and CD-review full reads occurred in P47 at immutable commit `bc175f5bff3d515466877fba44e8a886c1953bf3`; the exact personal source copies were checked unchanged here. Their earlier peer vote is not a P48 vote. All P47 three final review files, four author subjects and two preparation records remain unchanged. No SG late-FW lower theorem or author-only peer navigation proof is imported.

## 7. Remote, authorship and adoption boundary

I performed no fresh P48 remote main or whole-tree audit. PGN's limited peer/entry navigation at `adb560e9319e3dd451c24187cd8e14757efb0d3d` is that author's declaration, not my personal peer reading. Root's P46 publication and P47 adoption reports remain attributed. At P48 delivery, root reported having fully read the P47 frozen review and preparing adoption, with no P47 remote commit yet at that historical point. This review does not retroactively change the pending language of either P48 ledger. Subsequently root reported P47 content `f4ec1176fae1398eedd914542f88a5c7207ce22e` at 12:46:49Z and receipt `83877126f8de8b283520e3e2e9f27d7e87497406` at 12:48:21Z on 2026-10-09, including its complete 14/4-file immutable body/blob and tree-scope audit. Those later publication facts remain root-reported; the four frozen QP/CGN source bytes were personally checked unchanged locally.

The two new manuscripts are independent applications of previously identified interfaces. PGN proves a polynomial-radius QP application; SHR retains its specified old-radius objective. Their unwritten composition, and NT/SSW/UI/IT or later author explorations, are not additional adopted targets.

## 8. Remaining mathematical obligations

| Item | Status |
|---|---|
| PGN actual polynomial-ball mean | No vanishing source-normalized long-arm upper bound. |
| Positive QP-derived X_poly | May be infinite as a full prefix sum. |
| SHR actual R_post | Finite and within t^(-2) ell of the same J0; no o(1) bound. |
| Opposing post-source parity sector | Unpaid; no expanded absolute-current integrability. |
| J0 versus I_ball | No positive J0 lower bound or reverse comparison. |
| O1 | OPEN: fixed pure exponent and amplitude. |
| O2 | OPEN: all-real-mesh unique field and full Schwartz mixed moments. |
| O3 | OPEN: non-Gaussian final field. |
| O4 | OPEN: full OS, Euclidean invariance and clustering conjunction. |
| O5 | OPEN: smooth separated hierarchy and full allowed conformal covariance. |

Only new reviewer scratch records are written. No canonical, peer, author target, old review or remote file is changed. No numerical Ising experiment, enumeration, symbolic checker or proof assistant is used. Python serves only parsing, identity bookkeeping, tag inventory and writing these records.

Required mathematical changes: none. Open mathematical blockers within the four frozen targets' scope: none. The nonmathematical attribution erratum P48-META-01 is resolved in the separately frozen v2 target; its history remains recorded. The complete reviewer manuscript and ledger were personally read back in untruncated ranges, and all saved final-state fields were read. The separate final receipt binds the exact final review identities and the four unchanged current author targets.
