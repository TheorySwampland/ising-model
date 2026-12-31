# Reconstruction review of the finite deletion semigroup

Date: 2026-10-08 UTC. Reviewer: occupied_proof_review. This review is of the new DS contribution by branch_energy_audit, following the semigroup direction proposed by root. I did not write the DS manuscript. I did previously suggest the commuting/idempotent kernel observation to its author; that limited input is disclosed and is not counted as independently supplied by this review. I also authored TS/FS and earlier completed the SM/SB non-author reviews. None of those roles makes this a new independent review of my own earlier contribution.

## 1. Verdict and reviewed object

Mathematical verdict: PASS for the complete finite-volume DS1–DS17 argument, with the precise marked-component locality condition in DS6. No mathematical correction to the frozen author text is required. I recommend that the canonical opening record root's suggested semigroup direction and the earlier limited kernel hint, rather than suggesting that the author received no such input. This is a provenance clarification, not a formula change.

The complete author manuscript read and reconstructed here is Git blob 209bf1578c823a0e84f25ac033cae95dd10375bd in TheorySwampland/ising-model: 16,187 UTF-8 bytes / 224 LF, SHA-256 064e5ba2aefcc79711bfca8bec4ac0701acd6068347be08e2fb0db0b84a80e8f. I independently recomputed the SHA-256 and Git-blob identity. The text contains 25 displayed blocks and 17 numbered formulas, DS1 through DS17. Reading and proof reconstruction covered the whole manuscript, including the unnumbered moment bounds and final source/limit qualifications.

The result is an exact Markov and Laplace representation for the stated finite current laws. It is not a proof of a critical second-moment bound, excessivity of the variance-loss observable, a Binder lower bound, a native odd-component event, or the full conformal limit. The explicit separation of these claims is mathematically necessary.

## 2. Actual input scope and binding

The following are complete-file identities. Where a row states a selected reading range, its full-file hash does not claim a new full-file mathematical review.

| Input | Git blob | Bytes / LF | SHA-256 | Fresh reading for this review |
| --- | --- | --- | --- | --- |
| DS author text | 209bf1578c823a0e84f25ac033cae95dd10375bd | 16187 / 224 | 064e5ba2aefcc79711bfca8bec4ac0701acd6068347be08e2fb0db0b84a80e8f | Complete manuscript |
| SM canonical | c979d46cbec1fa60fd524d72a55d55d31984e2a8 | 22621 / 349 | 38c157fcd538edac84f5ffe906a6ee1e164426a96bb7244f1793af0f892f3f07 | Lines 1–214: original law, clearing, exact remainder, common vacuum partition |
| SB canonical | 858e202d49151814556553d45359d31920710184 | 19282 / 258 | a5c07848a409b68c72ddd7ee82c1ba417df84c640c688fe0e987f818b2d65a09 | Lines 1–181: original law, clock comparison, domain restriction, remaining budget |
| Finite clock source | 4b31d0e121b4678328a042b8ca4518afc62bb4b0 | 11241 / 303 | 2a3c6eef0db2f492692cfa6b7361482433ebbaad7b013b422488c223f8add4f5 | Lines 1–271: finite group positivity, normalized comparison, replica identity, fourth comparison |
| HP | 3c3876178ed92e47961d7ee0aaa6c2ab057ca9da | 23256 / 474 | d75ee9d401c23bdbf7189a3642e9bbc9fa2bf7f4db8860dbfbf0a10be8ab94cc | Finite convention, lines 9–80; complete clearing, lines 245–284; singleton special case, lines 326–360 |

SM and SB are the actually published batch32 canonical inputs at commit 511bb633b9fea4a6377ec56cbca23174b99c7188, under this unit's work/collision-mass-signed-remainder.md and work/collision-mass-vacuum-square-remainder.md. The adopted clock text is research/critical-3d-ising-conformal-limit-defect/work/signed-energy-product.md, previously bound at commit 29b0c25b8764898bb24a2923ecec48dee1841edc. HP was freshly fetched by its exact path research/critical-3d-ising-conformal-limit/work/current-hit-prediction.md at commit 96a3713d1d218cd7ff91208f6275fdaed3a4d859; the returned blob and full bytes match the table.

I reconstructed the needed source passages rather than relying on another review's PASS label. I did not freshly audit the entire primary switching literature, the CJN general-order proof, PA's complete program/output, infinite-volume source passages, or other units' latest claims. The connected-activity factorization needed here is proved directly below. The retained earlier complete SM/SB reviews are historical inputs with their original disclosed scope, not repeated review counts.

## 3. DS1–DS3: exact partition weights and kernel algebra

Fix a finite loopless graph with finite nonnegative couplings, zero field and free boundary. The current partition function is the normalized-spin, sourceless current partition Z_0, not the unnormalized spin sum with an extra factor 2 to the number of vertices. Its square Xi is the normalizer for exactly two independent original sourceless currents.

A complete positive-union component C has zero current in both colors on every crossing edge. Each color has empty boundary within C. Its intrinsic connected activity is therefore c(C), while all complementary currents sum to Xi(A minus C). Decomposing by every component gives the product over c(C) in DS1 with no factorial for ordering components. Singleton components have activity one because the graph is loopless. Zero-coupling and disconnected cases cause no change: some activities vanish, while Xi remains strictly positive because the zero-current configuration is present.

The same decomposition proves more than the partition marginal. Given a removed component's vertex set and either its complete integer record or that record summed out, the two currents on the induced complement have their original independent sourceless law. There is no boundary field and no conditioning on a positive crossing edge; all crossings have count zero.

Consequently, applying K_z and then K_w means revealing the original z-component, followed, only if w remains, by its original w-component. Conditional complement factorization justifies the second reveal. The resulting deleted set is C_z union C_w from one pre-sampled original partition. This proves commutation on every function of the domain. If w is already deleted, K_w is the identity at that state. In particular K_z squared equals K_z; replacing the absent-root convention by a new component query would be wrong.

This reconstruction confirms DS3 directly, including the finite hint I had earlier supplied. That hint alone did not establish the later full-history Markov or general marked-law statements.

## 4. DS4–DS5: conditioning on the whole deletion history

Conditional on the original partition, the component clocks are independent because they use disjoint vertex clock families. Their rates are g(C), the sum of the vertex rates. A rate-zero component remains forever. For a candidate remainder A at time t, every original component is either contained in A and survives, or contained in its complement and has already been deleted. A crossing component is incompatible with this event.

The weight of the surviving internal partition is its original product of c(C) times the product of exp(-t g(C)). The latter product is exactly exp(-t g(A)), independent of how A is partitioned. The deleted side contributes the partition sum of products c(C)(1-exp(-t g(C))). Summing both sides yields DS4, including the normalizer Xi(H) and the factor Xi(A).

The stronger history statement also holds. Condition on the ordered deleted sets, their deletion times, and, if observed, their internal current records. Each deleted component contributes a factor depending only on that component and its own deletion time. Summing the triggering vertex if it was not observed gives the density g(C) exp(-s g(C)); if it was observed, the corresponding g_z factor is still outside the surviving domain. Components of the remainder contribute only exp(-t g(A)). Thus no information in this deletion history weights one current configuration inside A differently from another, beyond its original current weight.

For vertices still present, survival means that all their vertex clocks exceed t. Conditional on this, their residual clocks are independent exponentials at their original rates and remain independent of the surviving current record. This establishes the Markov property for the deletion process with its observed past, not just a one-time marginal assertion.

One may check the resulting transition rates directly: the jump from A to A minus C has rate g(C)c(C)Xi(A minus C)/Xi(A), summed only over nonempty C contained in A. The total rate is g(A), by averaging the sum of g(C) over the original partition. Equivalently, a vertex clock at z rings at rate g_z and invokes exactly K_z. These are the generator rates in DS2. There are at most |H| nontrivial deletion jumps, so no explosion or simultaneous positive-rate clock issue is hidden.

Finite commuting idempotents exponentiate to DS5. The independent Bernoulli marking formulation gives the same union of deleted components as the exponential construction. This validates the entire semigroup, not a separate auxiliary resampling dynamics.

## 5. DS6–DS10: the allowable marked-current cone

The locality requirement on E is essential and is stated correctly: E must be the same function of the ordered physical marks and the complete records of their marked components in every ambient domain. It may not depend on unrelated exterior components, the ambient volume through an unstated normalization, or a newly chosen endpoint distribution. The coefficients a(x) are fixed nonnegative coefficients restricted unchanged to the current domain. All parity sources are among these physical marks.

Under those hypotheses, every component avoiding all physical marks has empty source boundary in both colors. For one queried vertex, multiply its original double-vacuum component weight, including Xi of the complement, by the marked observable h on that complement. The complement Xi cancels its denominator exactly. The surviving numerator is a full original marked-current configuration whose queried component is unmarked. Conversely, every marked configuration with the queried vertex outside U splits uniquely in this way. The event E is unchanged by removing that unmarked component because it reads only the untouched marked records.

This proves K_z h = h times the original normalized avoidance probability, when h is positive. Iterating with the true complement law gives DS7 for a set of queries, even when several queries lie in the same component. No arbitrary additional event has been inserted into a singleton switching identity; this is a separate complete-component factorization.

Expanding DS5 and conditioning on U now leaves precisely the probability that all Bernoulli query marks avoid U, equal to exp(-t g(U)). This proves DS8. Expanding the commuting product of I-K_z proves DS9 by ordinary inclusion-exclusion: it selects the event that every queried vertex belongs to U. Since Delta_z squared equals Delta_z, repeated queries match repeated identical indicators. Expanding powers of the finite sum -L_g then proves DS10 for every nonnegative integer k.

All source lists are finite at fixed H. All integer-current sums converge absolutely, since the finite factorial-weight expansions are dominated by the corresponding finite exponential sums. The marked mass is bounded by g(H), so all derivatives and moments are legitimate. If h(H)=0, positivity makes the undivided numerator vanish. Its descendants also vanish under this clearing identity; no artificial probability law with zero normalizer is introduced.

## 6. DS11–DS14: which physical law each transform uses

For V, the ordered endpoint density is f_a f_b G_ab/V. The current pair has boundaries a triangle b and empty. Its marked union is one complete component because distinct pair endpoints must connect; coincident endpoints still leave a physical root. Cancelling a parity source must not erase that root.

For D, the connected current numerator is twice the ordered four-source numerator with the same f in every slot. Before the joining condition, its normalization is V squared. The joining probability is D/(2V squared), with all repeated occurrences retained. Therefore the normalized measure in DS11 for D is exactly the actual original two-sourced-current four-mark collision-conditioned law. There is no switch to the pair-plus-vacuum law and no new Palm density.

For F_z, the physical source slots are f and delta_z. For q_z, they are f,f,f,delta_z with the connected event and the factor two. These rooted observables are zero if z is absent; a possible zero q_z normalizer is already covered by the undivided convention. Formula DS12 is valid with precisely those laws, not a common endpoint mixture for both factors.

For V squared, the two original currents carry the two original f-pairs without any joining condition. Their marked union can contain two components, including components of parity-cancelled physical roots. Thus DS13 must use g(U), not the mass of an arbitrarily selected one of those components. P_t acting on the pointwise square differs from the square of P_t V. Even a one-vertex graph distinguishes these: the former has one survival factor, the latter has its square.

The HP weighted avoidance identity and singleton formula give Delta_z V=F_z squared and Delta_w F_z=F_w G_zw, including diagonal labels and missing endpoints. The SM four-source clearing identity gives Delta_z D=2T_z. DS9 then gives Delta_w Delta_z D=2T_zw, retaining the same original joined four-source law. These verify the factors and physical-source conventions of DS14.

## 7. DS15–DS17: square loss and the remaining product

The jump identity for any scalar V is L(V squared)-2V LV=sum_z f_z E[(V after deletion minus V before deletion) squared]. This is exactly Psi, with the square inside each expectation. It is not the square of an expected loss. Summing the singleton relation gives L_f V=-R. Summing SM's identity 2T_z=4F_z q_z-6Gamma_z gives -L_f D=4Phi-6Psi. The definition of the averaged loss gives B_f=-L_f Psi. All terms at a remainder use that remainder's current law and surviving source coefficients.

Combining these formulas with DS10 yields D times the original conditional mass second moment equal to 4(-L_f)Phi-6B_f, as in SB. The semigroup interpretation changes none of the coefficients or normalizations and supplies no sign for B_f.

The finite clock input needed for q-domain monotonicity is independently reconstructed in the selected source passages. The same-parity-coset square proves the requisite finite group positivity; the normalized comparison retains the mixed product of partition functions; the exact two-replica all-plus character is minus one half of the fourth Ursell function. Cutting interactions outside A and then restricting the unchanged nonnegative source coefficients gives 0<=q_z(A)<=q_z(H). GKS gives the analogous F comparison. Their product and the weighted sum Phi are consequently domain monotone. No current positive association or disputed restricted CJN induction is used.

These comparisons do not prove domain monotonicity of Gamma or Psi. Nor can the separate Laplace formulas for F_z and q_z be multiplied to compute P_t(F_z q_z). Each two-current representation has a remaining-domain denominator Xi(A); their product has Xi(A) squared, while a single deletion kernel cancels only one Xi(A). Writing F_z as its one-current ratio first cancels its redundant vacuum factor, but still leaves an inverse Z_0(A) after this deletion cancellation. The proof correctly identifies a residual normalizer. This rules out that proposed multiplication step; it does not assert that no different positive representation of a particular product could ever exist.

For the actual same deleted domain A_t, elementary product subtraction gives DS17. The cross loss is nonnegative because both realized factors decrease under deletion. Differentiating at zero recovers the same SB cross-loss quantity. Separate current draws or a discarded remaining normalizer would produce a different expression and are not justified.

## 8. The pair-law bound and non-order-preserving generator

Let T=sum_{z,w} f_z f_w F_z F_w G_zw in a fixed current domain. The exact product-square calculation gives (-L_f)R=2T-E_loss, where E_loss is the sum of f_z f_w times the expected squared F_z loss upon deleting C_w. HP gives its first loss exactly F_w G_zw. Since each loss lies in [0,F_z], one has 0<=E_loss<=T. Hence T<=(-L_f)R<=2T and, in particular, 0<=(-L_f)^2 V<=2F_* squared V. This uses sum f_z f_w G_zw=V. It is a pair-plus-vacuum mass bound through DS11 for V, not an estimate for D's collision law.

The distinction between positive kernels and their complements is also correct. For an explicit finite-domain check, take a one-vertex graph and a nonnegative domain function u with u(empty)=1 and u({z})=0. Then Delta_z u({z})=-1. Idempotence implies Delta_z cubed has the same negative value. Thus neither -L_g nor its third power is order-preserving on arbitrary nonnegative functions, despite K_z and P_t being positive. This elementary operator check is not an Ising counterexample to any Gamma comparison.

The special marked-current functions do have all the alternating derivatives in DS10 because they belong to the identified positive cone. This does not permit applying -L_f to an inequality between arbitrary functions or multiplying independent Laplace measures for two observables acted on by the same deletion process.

For D_t=P_tD, log-convexity is exactly the variance of M under the explicitly tilted original collision law. It is a lower-curvature statement. It cannot upper-bound the second derivative at zero. The known first-moment inequality holds in every induced domain, with F_* there bounded by its value in H by GKS. Positivity of P_t therefore gives D_t' >= -4F_*(H)D_t, and Gronwall gives only the stated lower Laplace bound D_t>=exp(-4F_*t)D. The manuscript does not differentiate an inequality in an invalid order-preserving manner.

## 9. Limits, verification and remaining gap

The entire reviewed construction is for fixed finite H, source f and rates g. It does not build an infinite current-clock process, condition an infinite zero-probability event, or interchange outer-volume and macroscopic limits. A fixed-source outer-volume passage may be possible with additional complete-record convergence, but is correctly left as a separate step.

The proof identifies the exact spectral mass for all moments of the actual finite collision component. It leaves the necessary uniform estimate E_hat M_f squared <= C F_* squared, equivalently the corresponding negative-part B budget from SB, unproved. The separately proved finite-source TS/FS positivity does not extend by this semigroup argument to growing critical source supports. Positive Binder amplitude, native odd-component lower mass, and the full three-dimensional critical conformal-limit target remain open.

No numerical search or new mathematical test was needed for this review. The direct one-vertex operator and normalization examples above check explicit logical distinctions, not a numerical generalization. Source hashes verify identity only; the factorization, generator and current-law reconstructions establish the mathematical verdict.

No author manuscript, repository path, remote object, commit, reference, other unit or Forum entry was changed in this review. A later canonical version requires its own complete-text and exact-diff binding before this review is attached to that version. The author's later spectral-basis supplement, shared separately by message after the DS raw freeze, is outside this review and is not a premise of its verdict.

## 10. Final canonical binding and final verdict

After freezing the complete raw review above, I fetched and read the complete 224-line canonical DS manuscript and the complete 35-line editorial binding. The final proof is work/deletion-semigroup-marked-laplace.md, canonical Git blob 03b4ffb22d40dee49adbe1887dd4b42f6bd1462d, 16,882 UTF-8 bytes / 224 LF, SHA-256 b6c5cf10a7515a1ff9e4123d78072e1807ff7f881ecddd81510896fd65acd9d9. The binding is Git blob f3d02dfb655b49846e5615de7e63881ca109ff33, 3,593 bytes / 35 LF, SHA-256 6c0d5b17b3ea19c86794b86bae88a9b6659c9ebc5392968ca0b769b7e47274ef. These identities were independently recomputed from the actual fetched text.

The map contains exactly two replacements. The first changes the opening provenance/navigation paragraph, explicitly crediting root's proposed direction and my earlier finite commuting/idempotent observation. The second changes only the final preservation-history/navigation paragraph, distinguishing the author's initial no-write freeze from the later authorized exact raw-object preservation and from review/canonical handling. Neither replacement changes an assumption, formula, proof step, probability law, denominator or limit claim.

I checked that each old passage occurs exactly once in the raw and each replacement exactly once in the canonical. Applying both complete replacements to the raw produces every canonical byte. Reversing them produces every raw byte and its original hash. All 25 complete mathematical display blocks match byte for byte in order; the entire list of 17 DS tags is unchanged. The complete final reread, including text outside displays, confirms that the mathematical reconstruction in Sections 3–9 applies without alteration.

The frozen raw review prefix is retained verbatim: 19,831 bytes / 109 LF, SHA-256 48f7fbcb5a74972407ddaa3f75eaa29210ec74ddf24d22f8a888efc89c497182, expected Git blob c1005aa99506ec785d39e834901e9b34b35395e1. This supplement does not retrospectively relabel its source reading or historical no-write statements.

Final verdict: PASS for this exact canonical DS1–DS17 finite manuscript, with the declared input overlap. The requested provenance clarification is resolved, and no mathematical correction remains. Batch38 is the canonical manuscript's assigned research-batch label; this review does not assert that a research commit or complete publication readback has already occurred. No remote write was performed to prepare either the raw review or this final supplement. The separately shared spectral-basis addendum remains outside the reviewed manuscript and this verdict.
