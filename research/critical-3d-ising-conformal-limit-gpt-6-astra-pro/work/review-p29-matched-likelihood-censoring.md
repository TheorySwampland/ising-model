# P29 independent review of matched-likelihood observation censoring

Reviewer: `/root/p26_review`, independent nonauthor. Research date: 2026-10-09 UTC. **Verdict: PASS for the complete MC1–MC33 manuscript at the exact freeze below, with its unchanged original laws, actual critical stopping construction, precise H-family scope and remaining unmatched/long-detour obligation.** This is a new review of P29. The P28 verdict is not used as a verdict on MC.

## Exact reviewed object and independence

The complete `p29-native-matched-likelihood-censoring.md` manuscript was read in ranges 1–130, 131–260 and 261–370. Every tagged formula, untagged proof, degeneration, critical-limit qualification, source record and authorship paragraph was included. The identity is:

| Bytes / LF | SHA-256 | Git blob |
|---|---|---|
| 27,875 / 370 | `015e96e78abbf92bd5353ea0dddd598ae423640c2e2e4b468c81e33332d66616` | `ec9d2945b16f0222249154932cbc2414c1e1e676` |

No mathematical or editorial correction is requested. The contributor's first-high-matched construction and root's stopped-measure/entropy/cutoff contributions are mathematical authorship, as disclosed in the manuscript. Their checks were not counted as independent review. The reviewer supplied no new proof step, extension, source family or candidate theorem.

No numerical, symbolic, enumeration or existing checker program was run. Only scratch review, exact freeze copies and identity metadata were written. No canonical, peer or remote file was changed. The frozen P28 review remains unchanged.

## 1. Original laws and the observation stop

MC retains the original full Gaussian source, original variance V, ordered generating and independent target pairs with probability pi⊗pi, actual simultaneous NS rule, and physical labels. The first finite measure N_1 has mark marginal Gamma and mass c = 3−2delta; the second changed law P_2 has the unchanged mark marginal and mass one. Their densities with respect to the original marked T-prefix law are respectively R_(1,T) and L_(2,T). The initial normalization of the first fixed-tuple likelihood is r_(1,0), whereas that of the second is G_xy. MC3–MC4 preserve that distinction.

The original T observation ends before the first query that would separate the targets, or at ordinary completion. Its next edge and the separation test are functions of the current prefix. All retained source normalizers are positive by feasibility. The proper changed probabilities and finite terminal lifetimes used here are the already reviewed IH/HG/KS constructions. In particular, their terminal densities are integrable and their stopped marginal densities are conditional expectations; a formal nonnegative local martingale is not substituted for that result.

The matched predicate uses an actual query component or an actual one-vertex factorization with both targets on the query side. Projecting each source boundary by parity at the shared vertex is the correct AD/HG rule. Toggling both targets changes the projected query-side boundary and leaves the other-side projection unchanged, including when a target equals the shared vertex. Thus equality of the two projected boundaries makes the two local original laws, toggled laws and source ratios agree, without requiring agreement on the other side. The whole-component case is included by the trivial other side. A yes/no certificate counts each pair only once.

The predicate is measurable from the current finite prefix and initial marks. For a fixed removed vertex in a connected locally finite query component, each resulting component contains a neighbor of that vertex, so only finitely many components and their side partitions occur. Enumerating vertices and these partitions suffices. This construction changes neither the graph nor the future query rule.

The new sigma is the first retained matched prefix with the strict test L_2 > M, for fixed M > 1. The original T terminal test takes priority. Accordingly S = T∧sigma is a stopping time, and its terminal type says either censoring or the original T terminal type. The event B is measurable from that S observation. The retained success E-prime is false on the censored type and equals the original success flag only when T was actually reached. Therefore E-prime is observable without revealing whether an unobserved continuation after censoring would have succeeded.

The same deterministic observation map is applied to the original and both changed laws on their common feasible prefix space. It stops viewing the same sampled currents; it does not condition them on avoiding B or restart their nominal sources. Since S ≤ T, it is finite almost surely under all three proper laws.

## 2. Equality of the entire censoring submeasures

For a fixed tuple, restriction of each proper terminal density to the stopped sigma-field gives the density at S. Multiplying the first conditional density r_(1,S)/r_(1,0) by Gamma/P_U = r_(1,0)/G_xy gives the joint density R_(1,S). The second has joint density L_(2,S), since its mark marginal is unchanged. This proves MC11. Equivalently each finite S-terminal atom satisfies the existing cylinder cancellation, and their countable sum yields the same restriction. Both justifications use actual integrable terminal densities and require no extra optional-stopping hypothesis.

On B the defining predicate gives r_(1,S) = r_(2,S), hence equality of the two joint densities there. Therefore the entire first-color finite measure N_1^S(B), not only its eventual successful part, equals P_2^S(B). Also L_(2,S) > M, so, writing q = P_2^S(B), the original probability is at most q/M. Data processing of total variation through the same observation map gives q−P^S(B) ≤ l. Combining these inequalities yields (1−1/M)q ≤ l, exactly the factor a_M = M/(M−1) in MC13, and P^S(B) ≤ l/(M−1).

This argument does not try to transfer a small original probability through an uncontrolled first-source density. It first obtains equality with the second probability at the matched stopping prefix and then uses the already paid second-color total variation. The finite first-source total mass c is never replaced by one in the argument.

Only the successful part of B is lost from the original response. Thus m-prime = N_1(E∩B-complement) lies between m−a_M l and m. Substituting m = 2−2delta+l gives m-prime ≥ 2−2delta−l/(M−1), hence MC15. For M = 2 this is 2−3delta. On a small-deficit branch m-prime tends to two; the manuscript does not normalize it when it is zero. The bound on Q(B) uses division by m only where m > 0.

For an initial mark event A, the original successful mass is m eta_A. Removing at most the full first-source censoring mass gives m-prime_A ≥ m eta_A−a_M l. No uniform conditional mass bound on individual tuples is assumed. A sector of original response mass at least eta_0 therefore retains positive uniformly nonvanishing mass for sufficiently small delta at fixed M.

## 3. Retained initial density and a newly proved history lower bound

The retained successful finite measure is a positive submeasure of the original successful measure before normalization. Its mark projection therefore satisfies g-prime_A ≤ (m/m-prime_A)g relative to the unchanged original P_U. This is an inequality for the actual four physical marks after discarding histories; it is not a bound on a new target prior or a changed pair kernel.

The reviewer freshly read all 490 LF of IP for this step, including IP7, IP13–IP17, the exact H envelope and the small-deficit restriction 0 < delta ≤ 1/2. IP's bound is indeed an L^p(P_U) bound for g = dQ_U/dP_U with 1 < p < 2. It is not merely a bound relative to independent one-point marginals, and the endpoint p = 2 is not imported. MC's use is on this same H small-deficit family, which a stipulated collapse branch eventually satisfies. No additional H list or all-real lower-information claim is made.

Jensen under the probability with density g-prime_A gives its entropy bounded by (p−1)^(-1) log ∫(g-prime_A)^p dP_U. Applying the domination yields exactly C_p+[p/(p−1)]log(m/m-prime_A), with C_p = [p/(p−1)]log A_p when A_p denotes the L^p norm bound. The negative logarithm contribution is integrable under the original probability reference, and the p-th moment controls the positive part. For the full initial space m/m-prime = 1+O_M(delta). For eta_A ≥ eta_0, the retained-mass estimate gives m/m-prime_A ≤ 2/eta_0 for sufficiently small delta. Thus the initial entropy subtraction in MC19 is uniformly finite on its stated branch.

The retained response on the S observation is supported on the observable event E-prime∩{U∈A}. Its original probability is at most P(E) ≤ l ≤ delta. Positive retained mass implies positive probability of that event by absolute continuity. The elementary supported-event entropy inequality then gives joint entropy at least log(1/delta). Splitting this joint entropy into its initial mark entropy and its conditional history entropy against the original K^(u,S) proves MC19. The initial entropy is finite, so this remains meaningful when the joint and conditional entropies are infinite.

This rederives the necessary information on the censored observation from its retained mass and its own observable support event. It does not pass a lower bound backwards through data processing or assume that the original KL on the discarded event was small. The conditional retained-success kernel differs from the unconditioned changed transition kernel, and the manuscript keeps them separate.

The fixed-scale delta = 0 discussion is also correct: l = 0 would make P(E) = 0, while the exact response identity would give N_1(E) = 2, contradicting proper absolute continuity. It proves only strict positivity at a fixed scale. It supplies no uniform amplitude floor.

## 4. The new entropy chain retains its failure measure

Before S the local reference and first-color-changed kernels remain the original ones from IH. The absorption decision is deterministic from the prefix, even though its criterion uses the second-color likelihood, and contributes no separate local entropy. The original second-color conditional transition is identical under this first-color likelihood comparison. Therefore the finite-horizon chain rule leaves precisely the first-color Bernoulli divergence.

The increasing absorbed prefix sigma-fields generate the countable S-terminal observation. Relative entropy increases to the full stopped entropy through its finite-partition characterization, and the nonnegative predictable sums increase by monotone convergence. Multiplication by Gamma cancels the initial r_(1,0) denominator and gives exactly the late original-law coefficient R_(1,k) in MC20–MC21. There is no finite mean stopping-time or uniform source-ratio moment assumption. C-prime_A is a subcost of the original C_R(A), but no closeness of those two costs follows merely from the small censoring mass.

For each tuple in A of positive retained mark mass, the conditional successful history is the unconditioned first changed law conditioned on E-prime. The complementary conditional law includes both original unsuccessful completion and censoring at active prefixes. These two success/failure laws have disjoint observable supports. The exact binary mixture therefore gives D(hat K^S||K^S)+h_2(k-prime) = k-prime D(success||K^S)+(1−k-prime)D(failure||K^S). Arbitrary versions on zero-response tuples do not affect the integrated identity; the zero-weight conventions handle k-prime = 0 and 1.

Integration over A with Gamma gives the successful term m-prime_A I-prime_A. The failure contribution is nonnegative, so dropping it in the correct direction yields C-prime_A+H-prime_A ≥ m-prime_A I-prime_A, with H-prime_A ≤ Gamma(A)log 2. This proves MC23 and hence MC24. The binary entropy allowance is finite even if either main entropy is infinite. All mixture equations have nonnegative extended terms; no infinite difference is used.

The censored failure law is not UF's normally completed measure. At a censored active prefix its source ratio need not be an ordinary two-point correlation and its density need not be at most one. Accordingly neither UF's delta-paid failure remainder nor IH's two-sided additive equivalence is asserted for this new failure kernel. The proof needs only its nonnegativity to obtain the lower bound, which is valid.

## 5. Actual matched and vacuum payments after censoring

For every retained matched query k < S, the strict first-hit test guarantees L_(2,k) ≤ M, including equality at the threshold. This is true without a detour restriction on the censoring test itself. On the subsequent short-detour sector, equality of the source ratios and local kernels plus HG's KL/Hellinger comparison yields the coefficient (4+K_D)L_2. The cutoff converts it to sqrt(M)(4+K_D)sqrt(L_2). Inserting the predictable mask k < S and the initial A indicator into the full original HG chain can only decrease its nonnegative sum. Thus MC26 has exactly the factor 2sqrt(M)(4+K_D)l.

The vacuum-side contribution before S is a nonnegative subset of the full VQ cost with the same initial A and actual detour cutoff. Dropping the additional S mask first allows application of that completed full-target estimate. This is crucial: S depends on the targets and cannot simply be extracted from a purported full-target covariance equality as a graph-only factor. MC27 uses the valid subset argument and preserves the original source prior.

Counting the union once gives an upper bound by the sum of the two separate payments. Algebra yields [8sqrt(M)+(2sqrt(M)+1)K_D]delta. No disjointness is required, and the two uses of l are upper bounds on different subcosts rather than independent lower-amplitude certificates.

For M = 2 and D_R = ceil(1/delta_R), the bound K_D ≤ log 2+(D+1)log(1/t) and delta(D+1) ≤ 1+2delta give exactly MC30. Its leading constant is (2sqrt(2)+1)log(1/t), and its remaining displayed coefficient is proportional to delta. The more general ceil(J^alpha/delta) choice gives O_t(J^alpha)=o(J) for fixed alpha < 1. These choices are legitimate deterministic NS detour cutoffs after constructing the fixed-R law and computing its actual deficit. They do not change the challenger's plane parameter or require an outer-volume estimate uniform in that cutoff. MC25–MC30 do not use the H hypothesis.

## 6. Nonnegative complement and the remaining obligation

All retained nonseparating bridge transitions have zero first-color information; a separating query would already have ended T and is not observed. Thus the sum of the once-counted paid union and the direct complementary sum MC31 equals C-prime_A as an extended nonnegative sum. The paid part is bounded by a finite number for every deterministic positive delta and finite cutoff. Subtracting that finite allowance from the lower bound is legitimate; if C-prime_A is infinite, the complementary cost is infinite as well.

Combining MC24 and MC28 gives MC32 with the stated signs. For fixed M = 2, a sector eta_A ≥ eta_0, and D_R as in MC29, the initial entropy factor is uniformly bounded, Gamma(A) ≤ c ≤ 3, and the paid upper bound is O_t(1). Hence MC33 follows. Replacing m-prime_A by m eta_A in the leading term loses at most 2lJ ≤ 2delta J, which tends to zero. The original fixed macroscopic sector therefore retains its original leading response coefficient in this necessary lower obligation.

The remaining sum contains only pre-S query/target pairs without either certificate or with a longer actual detour. There is no retained high-matched-likelihood answer, because observation ends before the first such answer. This removes that class from the newly observed experiment by a paid first-source mass estimate; it does not upper-bound or discard the old uncensored KL tail on B. That tail can still be large or infinite. The manuscript separately reproves logarithmic information for the almost-full retained response, which is the correct logical conclusion.

No upper bound for MC31 follows. Neither a collapse branch nor a positive amplitude is established or contradicted. The original unmatched/nonfactorizing and long-detour geometry still needs a genuine original-law payment, and all O1–O5 remain open.

## 7. Actual critical thresholds, full source and endpoint cases

IH/HG/KS first construct the proper original and changed critical prefix probabilities at fixed physical tuple, using genuine free outer-box passage, eventual source feasibility and finite terminal lifetime. MC then defines sigma directly on these actual critical probabilities and correlations. It does not require a finite-box likelihood test to stabilize when its limit equals M. The strict > M rule itself defines the actual stop, and equality leaves the query retained. The same direct construction avoids an unproved finite-box convergence of an existential articulation certificate or a KL expectation.

The terminal density restriction at S occurs within each actual proper law, not as a limit of optional-stopping identities across changing models. The full Gaussian mark mixture is formed at fixed real R, where P has mass one and N_1 has finite mass c. Nonnegative sums and integrable conditional expectations justify the restrictions and cost mixtures. No source-uniform tilt constant, finite mean lifetime, prescribed relation between outer-box and Gaussian scales, or finite-volume entropy continuity is inserted.

Initially repeated generating marks complete at zero. Repeated target marks give L_2 = 1 and zero local source change, so M > 1 precludes censoring. All other repeated labels are handled by symmetric-difference boundaries and feasible positive denominators. If l = 0 the censoring event has zero mass under both changed measures by MC13; the proof never divides by l. The normalized response and logarithmic formulas are stated only for positive retained mass and positive delta. No endpoint case supplies a uniform deficit floor.

## 8. Exact source identities and actual reading scopes

The substantive inputs below were all completely read at the stages stated. Their current own-unit canonical identities were rechecked during this P29 review. Fresh source reading in P29 consists of the complete IP body; the other complete prior readings are reused explicitly rather than represented as newly repeated whole-file reviews.

| Source | Git blob | Bytes / LF | Actual reading scope |
|---|---|---|---|
| `work/ns-conditional-prefix-information.md` (IP) | `4bfd30235d994c7bf39717ea43abd9be8f0f9048` | 19,400 / 490 | Complete P26 independent review, then fresh complete P29 rereading in ranges 1–240 and 241–490. Directly checked original P_U, p < 2 density, delta ≤ 1/2 and exact H family, rare event, entropy chain and initial-sector scope. |
| `work/ns-predictable-prefix-information.md` (IH) | `20a46f1520944cf769ff1b7f05be05c2660df841` | 26,198 / 420 | Complete P27 independent review reused; proper first-color terminal likelihood, Gamma normalization, local chain and countable observation construction. |
| `work/ns-normal-completion-information-budget.md` (UF) | `f55dd2cb2b9f5d8e692660f39f8c609b99ac1bce` | 8,590 / 170 | Complete P27 independent review reused; normal-completion density and its limited scope, explicitly not extended to censored failure. |
| `work/ns-articulation-detour-information.md` (AD) | `fa12bff38d243fd0cfede5c07e791f51caeae0c7` | 17,325 / 405 | Complete P27 independent review reused; actual one-vertex projected boundaries and actual-detour odds. |
| `work/ns-second-color-hellinger-budget.md` (HG) | `e7c8dd1d54f662859b484a0c81d77db00bc7a813` | 22,287 / 534 | Complete P28 independent review reused at its exact final freeze, including HG20a, proper second-color law, total variation, sqrt-likelihood chain and source-matching sector. |
| `work/ns-vacuum-side-query-information.md` (VQ) | `52a56d0823897c3df3f94172f816ff9debbd158a` | 22,372 / 338 | Complete final P28 independent review reused, including VQ18a–b, original target sum and source-free-side certificate. |
| `work/killed-source-critical-passage.md` (KS) | `4a6364627a0be2342d4c55373f211c8c0470926e` | 17,637 / 146 | Complete fresh P28 rereading reused, including both changed source laws KS4 and Lemma KS-A; earlier complete P27 reading remains historical. |
| `work/ns-two-color-source-extinction.md` (SE) | `856a4607086825f041d1aa055ded9d78caf8a3f5` | 25,476 / 475 | Complete P27 reading reused; feasible source and original response identities. |
| `work/ns-terminal-fragment-budget.md` (FB) | `da92054148c9065e5cd74b0fa9d2248794f2ebdc` | 24,635 / 310 | Complete P26 reading reused; original first-separation versus ordinary-loss distinction. |
| `work/ns-extinction-component-clock.md` (HR) | `5d28d74fb425c7f056fcde63767651c15899e00b` | 22,002 / 271 | Complete P26 reading reused within the inherited response/passage provenance. No new cumulative-information payment is attributed to its clock estimates. |
| `work/single-stop-prediction-budget.md` (SP) | `53f06f1a5b5438ac2f6aaa1c2048e9e0642ecbb5` | 19,713 / 278 | Complete fresh P28 reading reused for the original ordinary loss budget; MC itself invokes that input through the already proved IH/HG/VQ formulations. |

The accompanying JSON records all SHA-256 values and exact paths. No external primary paper or unrelated peer proof was newly read for P29. The critical current/ADS, source-localization and H-envelope ancestors retain their previously declared qualifications. Freshly reading IP does not constitute a new whole audit of its cited PR/SL/IM ancestry.

Root reported the actual P28 content commit `608d4b0c7548a225b38057faef6b4ed588ec7d8a` and its remote readback during this review. This is coordinator publication provenance, not an independent remote verification by this reviewer. The mathematical premise identities above were checked directly against the local adopted copies and match the exact reviewed author freezes. The review does not rewrite MC's truthful author-stage chronology or treat its unchanged opening paragraph as a new publication receipt.

## 9. Final verdict limits and artifact status

MC1–MC33 pass independent review at the exact original 27,875-byte freeze. There were no changes to that manuscript during this review and no proof corrections supplied by the reviewer. The exact hashes bind the proof object; they are not a substitute for the derivations and scope checks above.

The new result is an observation-level censoring reduction in the same original NS law: a small amount of first-source mass is lost at the first high matched likelihood, while the retained successful response still requires logarithmic conditional information on the exact H family. Fixed-M matched and vacuum-side sectors with the stated growing actual-detour cutoff have bounded paid cost. The remaining nonnegative unmatched/nonfactorizing or longer-detour cost remains unbounded. No assertion is made that the old uncensored KL tail is negligible.

P28's completed review and its four proof freezes were preserved. This P29 verdict excludes canonical assembly, navigation wording, consistency-check output, publication authorization, remote lease/merge/readback, and any later manuscript. It is not a review of all remote units or a new whole-primary audit. All original O1–O5 remain open.
