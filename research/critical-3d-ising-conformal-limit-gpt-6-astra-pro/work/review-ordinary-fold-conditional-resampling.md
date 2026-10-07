# Independent review of the ordinary-fold conditional-resampling manuscript

Scratch review, Ising 3.3.1. Reviewer: survey_stress, not the author of the reviewed manuscript. This review reads and independently rederives CR1–CR20; it changes no author or repository file. It is a mathematical review, not machine verification or a claim to have proved the remaining critical-scale estimate.

**Result: pass within the stated finite and sufficient-criterion scope.** The same-record completion density, random-priority integral, rank counting, original normalization, outer-volume operations, source-restriction bound, signed reveal derivative, and nonmonotonicity example are correct. No mathematical correction is requested. In particular, the manuscript does not infer a positive amplitude or a fixed reveal-density window from these identities.

## 1. Frozen object and dependencies actually checked

The complete 337-line, 16,038-byte author file is [ordinary-fold-conditional-resampling.md](ordinary-fold-conditional-resampling.md), SHA256 `5ccf449b4d3428601fe96496fd896fc0e261e9531eb96ae7ead6873b97243366`, Git blob `e3a66423767b9224b7722d8217edfe37b1edb49e`. Both hashes were recomputed from the read bytes.

The frozen OF input is 17,588 bytes, SHA256 `99db438802019b51641c47ff12f7f8b2d810cad8fe8c3b7a13aa1833758d76da`, blob `cf5f3169f76b13178e109013523be707ff3a531b`. For this review I reopened its finite allocation, connector, coefficient and exhaustion sections, OF1–OF14. Its inherited finite connector theorem is the defect unit's `work/smooth-bulk-allocation.md` at commit `047b2744f581ba861fe41424c559588792a20d72`, blob `48198d0e86364ef8c23ef8ec5c84163752fdbd06`; that source was read in full in the preceding independent source audit. The present CR review does not recertify all unrelated results of that unit.

The frozen MS input is 13,754 bytes, SHA256 `8dfb8091e30cbc05bdde1a392386517c14d1dee7418305b2feeb40c2d5ba1414`, blob `7561d5417e1bf8fe1140139ada40ab6290694c3d`. Its full proof was previously independently reviewed. Here I reopened MS10–MS18, especially the uniform finite-order bound MS11 and the fixed-R, maximum-then-limsup convention. No fresh primary infrared or bubble-divergence proof is asserted by this review. CR's new calculations require only finite probability identities once these named inputs are retained.

## 2. Same-record completions, CR1–CR6

The law is the positive-rung ordinary spatial fold of one original finite free Ising model. The finite allocation measure has full support. The functions X_i and Y_i remove the pivot before evaluation and therefore do not depend on its bit. They are nonnegative; source ordering and neighbor ordering agree with OF. At fixed R their boundedness follows directly from a finite source sum and at most 15 unordered neighbor pairs, without any assertion of monotonicity.

For a fixed T and record omega, the proposed joint mass is

\[
 \pi_T(\omega)\,
 \frac{\pi(A^1)}{\pi_T(\omega)}\,
 \frac{\pi(A^2)}{\pi_T(\omega)}
 \mathbf1_{\{A^1|_T=A^2|_T=\omega\}}.
\]

Thus its density relative to pi tensor pi is precisely the indicator divided by one pi_T(omega), as in CR6. Summing in A^2 gives marginal pi(A^1); summing all records gives total mass one. Conditional independence given this **same** sampled record proves CR5. Omitting the denominator would size-bias the record by a second marginal factor and would not implement CR4. The manuscript correctly distinguishes this conditional-resampling experiment from two independent physical replicas, and from a change of current source law.

## 3. Prefix randomization and all rank factors, CR7–CR10

For independent uniform priorities and a tagged pivot i, conditional on U_i=t the other prefix priorities independently fall below it with probability t. Integrating this regular conditional description gives CR8 exactly. Equivalently, for every predecessor subset T of size k,

\[
 \int_0^1 t^k(1-t)^{m-1-k}\,dt
 =\frac{k!(m-1-k)!}{m!}
 =\frac1{m\binom{m-1}{k}}.
\]

This confirms every factor in CR10, including m=1. The prefix contains all m tagged-pivot terms, each averaged over all m possible ranks. The heading about avoiding a pivot-count loss means that this complete identity is retained; it does **not** promise a uniform approximation to the optimized order, as the text later explicitly recognizes.

The random order is chosen independently of allocation bits. For every priority realization its prefix extends to an admissible deterministic full order; all omitted terms are nonnegative. Taking the average then proves CR9. Positivity also permits restriction to any deterministic measurable J, with no connector monotonicity or conditional FKG invoked.

## 4. Original variance and every limit, CR11–CR15

At each fixed physical R, the deterministic pivot set P_R is finite and independent of outer volume. Its source support and pivots are contained for all sufficiently large n. CR9 is a finite inequality for each such n. Dividing throughout by the original infinite-state V_R squared and taking limsups gives Gamma_R>=mathfrak A_R. The already established OF bound then gives exactly CR12, with coefficient 4b_beta, not 8b_beta. Finite normalized certificates are bounded above by the convergent original finite-volume fourth-deficit sequence divided by 8b_beta V_R squared.

No connector, conditional-completion law, or t-integral is individually passed to an infinite allocation law. The statement about a prefix permutation independent of n is also sound: there are only m! prefix orders at fixed R, and limsup of their finite average is at most the average of their limsups and hence at most their maximum. An appended order outside the prefix need not stabilize. None of this interchanges a maximum with a conditional-law limit.

CR13 is genuinely a sufficient premise: a positive liminf of the lower certificate forces a positive liminf of the original delta, while a selected subsequence supplies only that subsequential conclusion. It is not proved by CR8. A positive optimized Gamma does not conversely force the random-prefix average to be positive. Nor does the finite total bound provide a fixed-width t-window, an endpoint bound or a density bound as R increases.

For CR14–CR15, expand into the original four ordered source sums and remove only the near-source summands. These are nonnegative. For each full priority realization, the near-source sum restricted to its prefix and to tagged times U_i in J is bounded above by the near-source sum for that realization's complete deterministic order. MS11 bounds the latter by C V_R squared chi_r/chi_R uniformly in n and in the order. Averaging over priorities proves CR15 without multiplying by m, by the number of ranks, or by an integral length factor greater than one. This argument also proves the exact separated version of CR8 and hence CR14.

The same uniform additive inequality passes to the respective outer limsups. At the inherited mesoscopic radius r_R it tends to zero, so the sufficient criterion can be restricted to four pairwise diverging lattice-separated marks. This is an additive assertion. It does not give a relative retained fraction, a fixed macroscopic cutoff on all scales, or a positive separated certificate. The text preserves these distinctions.

## 5. Signed reveal variation and the loss budget, CR16–CR19

Given a past record, put x_1=E(X_i|record,j=1), x_0=E(X_i|record,j=0), and similarly y_1,y_0. The elementary identity

\[
 p x_1y_1+(1-p)x_0y_0
 -(p x_1+(1-p)x_0)(p y_1+(1-p)y_0)
 =p(1-p)(x_1-x_0)(y_1-y_0)
\]

proves CR16 after averaging the record. Differentiating the finite product-Bernoulli polynomial yields one difference for each potential revealed coordinate j. This proves CR17 with the ordered i,j sum and no factor one-half. The functions X_i,Y_i need not be monotone, and no sign is available for those products.

Integration of the finite polynomial gives exactly

\[
 \mathcal A([0,1])=\mathcal S+
       \int_0^1(1-t)\Psi'(t)\,dt.
\]

Splitting each signed product into its positive and negative parts writes the right side as S+P-N with P,N>=0 and N exactly CR18. Combining A>=S-N with A>=0 proves CR19. The negative part is taken **inside** the expectations, as required for the displayed budget. The proposed bounds S>=s_0 V_R squared and N<=(1-epsilon)S are additional unproved estimates, not outputs of FKG. The combined positive part must remain before the outer limsup; separate limsups of S and N would not justify a subtraction. The manuscript says so explicitly.

## 6. Genuine finite ordinary-fold nonmonotonicity, CR20

I checked the six listed coordinates and all induced adjacencies. The half-graph has only the four square edges ir, rz, zs, si and two pendant edges rx, sy. Reflecting this boundary-plane graph adds matching positive rungs beta at all six vertices and uniform reflected intralayer edges; this is an allowed finite ordinary fold. In a full half-box the same B_0 and B_1 are also possible finite allocation domains because every finite allocation pattern has positive probability.

Removing i leaves two disjoint pendant edges in B_0 and the path x-r-z-s-y in B_1. Free q=2 FK on a tree has independent edge indicators with open probability c=tanh(2beta). In B_0 the retained event needs both pendant edges, giving c squared. In B_1 it needs those edges and at least one of the two bridge edges closed, giving c squared times (1-c squared). The alternative source-to-neighbor orientation on this path would connect x to y and is excluded. All four required labels are distinct. The same-source ordered sum for u=1_x+1_y has precisely two nonzero terms, so both factors of two stated after CR20 are correct.

Consequently increasing the color domain can decrease this retained connector. The complementary connector cannot be assigned the opposite monotonicity by its color label. This does not refute allocation FKG: the retained separated-pair event is not one of the increasing functions to which that inference would apply. The example is finite, valid at every beta>0, and has no implication that the prescribed critical smooth-source amplitude vanishes or stays positive.

## 7. Final boundary

CR1–CR20 retain the same original law, the same source weights, the same source-label multiplicities, and the same original variance as OF. Their new content is an exact conditional-completion representation, a finite prefix-priority integral, and an explicit signed conditional loss budget. They supply neither a lower estimate for that integral nor a universal inverse from optimized Gamma to its average. They introduce no full-block source-law identification, no one-hub packet domination, no hidden allocation-monotonicity premise, and no exchange of nonlocal conditional laws with an outer-volume limit. Original O1–O5 remain open as stated.

Only exact analytical derivations and byte-identity checks were used. No numerical checker, assembly script, or repository mutation was run for this review.


## 8. Publication-byte extension: six explicit TeX spacing replacements

The full original review above is retained byte-for-byte as the prefix of this publication review. Its frozen original author remains available separately. This addendum extends the mathematical pass to `ordinary-fold-conditional-resampling-publication.md`, 16,038 bytes / 337 lines, SHA256 `5befaeab65e2204dae86e0476a3885b8e48fe593151a25c5cb0cb25b8c942fe5`, Git blob `1bcfc80835908f099c188457707cec97a3f05764`.

The publication author is **not byte-identical** to the originally reviewed author (SHA256 `5ccf449b4d3428601fe96496fd896fc0e261e9531eb96ae7ead6873b97243366`, Git blob `e3a66423767b9224b7722d8217edfe37b1edb49e`). I independently compared the complete two byte strings and verified the exact transformation: replace the six occurrences of `\boxed{\ ` immediately before a line feed by `\boxed{\;` immediately before that same line feed. There are exactly six such original occurrences, and applying precisely those six replacements reproduces the entire publication file with no other difference.

The affected original line numbers are 77, 117, 128, 168, 282 and 317, respectively in CR5, CR8, CR9, CR12, CR19 and CR20. Both TeX commands supply spacing inside the box. The replacement changes that spacing command and removes trailing source whitespace; it changes no mathematical symbol, sign, coefficient, hypothesis, label, source identity, conditional experiment or limit operation. The expression content after each spacing command and every other author byte are unchanged. The publication retains the same byte count and line count because each replaced space is a single semicolon.

**Publication delta verdict: pass.** The original CR1–CR20 proof review applies to these explicitly transformed publication bytes. This is a byte-diff and mathematical-content check, not a new proof, rerun of a numerical checker, assembly or repository edit. The original author and original review files were not modified by the reviewer.
