# Independent complete review: vacuum-seed expansion bounds (VSE)

Reviewer: capacity_boundary_research. Unit: Ising 3.3.2. Research and review date: 2026-10-08 UTC.

This is the sole complete independent nonauthor review of the exact VSE author raw identified below. The manuscript authors are hpc_author_sanity and root. I did not contribute to this manuscript's new proof before its freeze. My earlier reviews of HPC/NKO and the other stated predecessor results, and the author's separate role in another manuscript, neither make the present authors independent reviewers nor supply an additional vote. The later adaptive/bulk-bridge author work is outside this review and is not a premise of VSE.

## 1. Exact object, scope and decision

The reviewed object is the actual Git blob 9c2ead41bdd0d3ff13909c6160040df6219b906e in TheorySwampland/ising-model: 21,563 UTF-8 bytes, 233 literal LF, zero CR, terminal LF, SHA-256 3d25f0e9ff1b66486907229f4a57314826c9f286c4ced19402ebe9b72f77fb6f. The intended author path is research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/vacuum-seed-expansion-bounds.md. An immutable raw identity is being reviewed; this does not assert that any new path/tree/ref has been published.

The actual whole body was fetched and its full identity verified at 22:40:06 UTC. All 233 LF, all seventeen complete VSE1–VSE17 display blocks and all unnumbered paragraphs were read semantically by 22:40:10 UTC, in ranges 1–125 and 126–233. The main analytic and probabilistic arguments were subsequently reopened in full during the source comparison. These are personal read scopes, not inferred from the author's ledger. Hash verification and complete mathematical reading are separately recorded.

The author's freeze is 22:36:32 UTC, both stated in raw LF233 and reported by root; the actual author save and complete readback were reported at 22:39:41 UTC. This review did not witness that create call and does not reclassify an author-reported clock as its own tool observation. Raw statements about pending review/no save describe that author-freeze state. I independently obtained the existing actual body, not a merely computed candidate, before reviewing it.

**Decision: PASS. Required mathematical corrections: 0. Required author-source text corrections: 0.** This is a complete review of the stated restricted-vacuum theorem and its interfaces. It is not a proof of a full-component thin-section estimate, a defect floor, or the original non-Gaussian conformal scaling-limit objective. No canonical body or adoption map has yet been supplied for a final-binding check at this review freeze.

The principal result is valid with the original full-domain vacuum, seeds selected independently of that vacuum, the original Gaussian normalization and fixed positive source prior. The separate no-log bound is for the entire clipped random-layer average of the same vacuum union. The two different seed-count thresholds are correctly stated. The SPC9 comparison is credited as a different conditional-completion result and is not an unproved shortcut in the singleton-vacuum argument.

## 2. Complete display-by-display decision register

| Display | Decision and checked content |
|---|---|
| VSE1 | PASS. The Gaussian source, fixed plane, tangential Gaussian, actual plane operator norm and rate retain their distinct normalizations. The norm is positive and finite at fixed R. |
| VSE2 | PASS. This is the retained same-prescribed-SQ calibration, not an all-real-R lower estimate. NKO2 and NKO8's actual predecessor statements pay the two comparisons and the lower power used for rates. |
| VSE3 | PASS. A finite random set selects complete single-vacuum components in one common vacuum; empty sets, isolated roots and cluster overlaps have their stipulated meanings. |
| VSE4 | PASS. The conditional expectation and upper-tail bounds follow from original-vacuum independence, singleton switching domination and the uniform two-dimensional sum. The minimum with one is justified. |
| VSE5 | PASS. Multiplication by an event measurable for the first-current information and integration preserve the same law. Extended expectations cause no cancellation issue. |
| VSE6 | PASS. The critical Fourier measure has the stated dominated density; the Gaussian Fourier transform is the exact positive Poisson sum with normalized Haar measure. Absolute source summability justifies its covariance integral. |
| VSE7 | PASS. The central Poisson image is O(r²), the remaining images are O(r³ exp(-cr²)), and the real-space Gaussian lower bound on the cube pays the susceptibility estimate. |
| VSE8 | PASS. Actual MMS comparisons and the cube of radius floor(n/3) convert the averaged estimate into the axial bound and then the pointwise bound. The origin and small n are covered separately. |
| VSE9 | PASS. The near two-dimensional shells produce log(2+R); the distant part keeps the original centered Gaussian, whose total mass is O(R²). Both bounds are uniform in the seed. |
| VSE10 | PASS. The preceding estimates include off-plane and arbitrarily translated seeds, and include the diagonal for plane seeds. |
| VSE11 | PASS. The containment uses only an auxiliary independent vacuum for comparison. The double-vacuum connection identity is exact finite switching, including coincident roots, and passes through the completed-rooted-record construction. |
| VSE12 | PASS. This is a union bound in the same vacuum conditional on the original first-current sigma algebra. It assumes no independence among the root clusters and no fresh vacuum at each seed. |
| VSE13 | PASS. The normal Gaussian is in the independent layer prior; the rate inside each physical section contains only the tangential Gaussian divided by the same plane norm. The clipped average lies in [0,1]. |
| VSE14 | PASS. This is a deterministic nonnegative sum inequality for any vertex set, paid by 1-exp(-t)≤t and the exact factorization of the bulk Gaussian. |
| VSE15 | PASS. Three-dimensional shells give O(R), uniformly in arbitrary bulk seeds; the far Gaussian mass is O(R³) multiplied by O(R^-2). |
| VSE16 | PASS. The bulk convolution factor R cancels the layer normalization W_{1,R}≈R. Conditional mean, tail, and first-information event versions all use the unchanged vacuum law. |
| VSE17 | PASS. A first-current crossing seed is measurable without reading the vacuum. The crossing probability factor is retained; only the final SQ rate uses the lower calibration. |

Every display has been checked as a whole, including its normalizers, quantifiers and qualifications in adjacent prose. No display was accepted merely because a source or an earlier review contains a matching tag. The following sections give the reasoning and the relevant limitations for the full text, rather than treating this register as a proof.

## 3. Original probability space and conditioning

For an ordered physical endpoint pair (a,b), the current kernel is the original sourced n1 with boundary a△b times a full-domain sourceless n2. The n2 factor is the same for every pair. Integrating against the unchanged nonnegative endpoint mixture therefore makes n2 independent of the pair together with the entire n1. An independent seed-selection random variable can be added without changing this statement. This proves the assertion about the sigma algebra F1 even though the distribution of n1 itself depends on the marks. Repeated marks remain physical roots and do not alter the vacuum factor.

This factorization does not require a Gaussian endpoint weight in its probabilistic step. For the explicitly fixed positive cross law it applies as soon as that law and its normalizer have been constructed. VSE does not retune either source or divide by a collision event. A zero-weight endpoint sector is omitted through its original undivided mixture, rather than assigned a conditional probability with zero denominator.

There are countably many finite subsets of the countable lattice. Conditional on F1, its measurable finite seed set is one of those deterministic sets. Thus the deterministic vacuum inequalities can be chosen on a common probability-one event and then used for the random choice. This is a direct product-law argument in the actual limiting experiment; it does not require approximating an arbitrary entire-first-current selection rule by selections in finite boxes. The manuscript correctly separates the finite-volume proof of the deterministic connection bound from this subsequent infinite-law conditional selection.

For a deterministic finite A and site i, the event that i is in the selected union is the union of events z↔i in n2 over z∈A. These events may coincide or be dependent. The elementary union bound is valid nevertheless, and is exactly the needed inequality. Using a different vacuum for each root would be a different experiment and is not part of this proof.

The mass in a fixed plane is nonnegative and bounded by the deterministic finite sum of q_R at fixed R. Hence conditional Tonelli is available without a moment assumption on N_R, and integration against an F1-event is legitimate. A possibly infinite EN_R only makes the right side an extended nonnegative upper bound. Empty A gives identically zero and all displayed inequalities agree with that case.

The theorem does not permit seed selection by a contact in the two-color union, by a rich-layer statistic depending on n2, or by an adaptive inspection of n2. The restrictions in LF29 and LF212 are necessary and sufficient for the stated conditioning argument. The manuscript expressly keeps them. Nothing in its proof supplies a general stochastic monotonicity theorem for currents or a rule to reset a conditioned vacuum to a free law.

## 4. Critical density, positive Gaussian average and real-space decay

The input used from HPC is the full critical spectral representation and its proof in HPC7–HPC8, together with the Gaussian identity HPC9–HPC10. The critical passage is important. For beta in a fixed interval [beta0,beta_c), the subcritical infrared densities have one common nonnegative integrable majorant C/e(k) on the three-dimensional torus. Finite-free GKS and continuity interchange two suprema to identify the limit of every coefficient with the actual critical free covariance. Trigonometric approximation then gives weak convergence of the measures, and domination passes against nonnegative continuous tests. The limit is bounded by an absolutely continuous measure, so it has no unaccounted singular component. No critical absolutely summable Fourier series or critical plus/free uniqueness is inserted into that argument.

At fixed r, the lattice Gaussian is in l1. Interchanging its Fourier sum with a finite spectral measure is consequently justified before any estimate. Its Poisson expression is nonnegative term by term. This positivity permits the infrared upper bound to be applied to the scalar integral for lambda_r. It does not order Fourier coefficients pointwise.

On [-pi,pi]^3, e(k)≥c|k|². For the central image, the radial integral of |k|^-2 exp(-r²|k|²/2) in three dimensions is C/r. Multiplication by the Poisson prefactor r³ therefore gives Cr². For a nonzero image ell, choose a coordinate with |ell_j|=|ell|_infinity; throughout the torus |k_j+2pi ell_j|≥pi|ell|_infinity. Summing exp(-c r²|ell|_infinity²) over ell≠0 is O(exp(-c' r²)) for r≥1. The singular factor remains integrable on the compact torus. This proves the stated O(r³ exp(-cr²)) error with no omitted contribution from the identified boundary.

On the real-space cube of radius r, the Gaussian is at least exp(-3/2). Ferromagnetic nonnegativity then yields chi_r≤exp(3/2)lambda_r. The result chi_r≤Cr² holds for every real r≥1, without an SQ restriction. It is an averaged inequality in the original covariance.

For n≥3, the lattice cube of radius floor(n/3) has at least c n³ sites and lies within the l1-ball of radius n. Actual axial monotonicity and MMS give G(x)≥q(n) throughout it. Hence q(n)≤C chi_floor(n/3)/n³≤C/n. The other MMS direction gives G(x)≤q(|x|_infinity), and G≤1 covers zero and the finitely many small radii. This is a valid derivation of G(x)≤C/(1+|x|_infinity).

This verifies both the displayed pointwise estimate and the author's explicit rejection of an inverse-Fourier-order shortcut. The pointwise exponent one here is an upper bound with a model-dependent constant, not an asserted exact critical exponent, pure-power asymptotic, covariance limit, or conformal invariance statement. The older conditional pure-power conclusions in the base regularity note are not used.

## 5. Translated plane and bulk convolution estimates

Dropping the normal separation in |z-i|_infinity only enlarges the upper bound for G(z-i)². The remaining tangential denominator is (1+|z_parallel-i_parallel|_infinity)². For distances m≤R, a two-dimensional integer shell contains at most C(m+1) sites. Its sum against that denominator is C/(m+1), including the m=0 term. Thus the near contribution is bounded by C log(2+R).

For distances greater than R, the denominator is at least (1+R)²; the original plane Gaussian sum is at most CR² for R≥1. The resulting constant is independent of the center z_parallel. This step never moves the source Gaussian to the seed, nor assumes that the seed is within O(R) of the origin. Normal separation was discarded in the favorable direction, so the conclusion is uniform for every bulk seed as well.

In the bulk version, the corresponding shell cardinality is C(m+1)². Squaring the pointwise covariance estimate cancels this factor, leaving O(1) for each of O(R) shells. The exterior contribution is bounded by (1+R)^-2 times the original Gaussian sum CR³. Both parts are CR uniformly in z. The diagonal is included by the same 1+distance convention.

These arguments work for noninteger R because distances are integer-valued and the near sum ends at floor(R). For 1≤R in a bounded interval, enlarging the fixed constant covers the same estimates. They do not require a scale subsequence. They also show why the no-log bulk result is not obtained by averaging the weaker two-dimensional logarithmic estimate: it uses a genuinely different three-dimensional sum.

## 6. Finite switching, actual infinite vacuum and limit order

In a true finite free graph, switching between two currents both with source z△i and two vacuum currents gives the double-vacuum connectivity probability G_H(z,i)². If z=i, both sides equal one under the rooted convention. The event in a single vacuum is contained in the event in its sum with an auxiliary independent vacuum, so its probability is at most G_H(z,i)². This does not compare unequal-domain current laws and does not use a change of endpoint source law.

For the limiting connection event, local spin convergence alone is insufficient. The source dependency actually used is the fixed-source complete-count/complete-rooted-record theorem retained by ID from FE. For a fixed root z, the full colored double-vacuum rooted record determines both its union connectivity to i and the positive n2-only component of z. A single-current connection event can thus be tested on that two-color completed record and the auxiliary color integrated out. Total variation of the completed record passes each bounded event. This needs no finiteness assertion for a union of three or more currents.

GKS compares the finite free covariance with the actual infinite covariance. Keeping fixed roots and a finite observer before taking the outer-box limit therefore yields the bound by G(z-i)² in the prescribed vacuum law. Afterwards monotone convergence takes the finite observer to the plane. Nonnegative source tails cause no signed interchange, and the full plane mass is deterministically finite at fixed R.

The endpoint mixture can be restored at fixed R after the fixed-pair law is constructed. For the Gaussian it is a summable ordered source mixture with positive normalizer; the cross mixture is explicitly fixed and nonnegative. Since the vacuum marginal is independent of the pair, its bound is the same in every sector. There is no need to divide a small probability of a favorable endpoint event. Only after these fixed-R constructions is an asymptotic R-sequence considered.

The source support need not contain every seed. The vacuum estimate holds for every deterministic lattice root and observer. Seeds can consequently be off-plane, remote, isolated or outside a convenient finite source truncation without changing the argument. The finite-graph proof is not being applied to a fabricated induced graph with original critical correlations.

The adopted complete-record theorem is an explicit predecessor dependency, not a new claim proved by a byte check in this review. I reopened its actual ID statements and passage for this task, and distinguish this from a new whole-paper/whole-ancestry audit. The finite switching deduction, conditional product-law step and nonnegative convolution argument in VSE were independently checked here.

## 7. The clipped random-layer functional and both thresholds

The actual tangential Gaussian norm is the same on every translated plane after normalizing that plane's restricted source by its own norm: its normal scalar factor cancels. Accordingly m_{R,s} contains a_R/Λ_R, whereas the independent sampling probability contains exp(-s²/(2R²))/W_{1,R}. VSE13 agrees with the RLS definition. Placing the normal Gaussian inside m as well would give a different functional; the manuscript does not do that.

For every set U, each summand satisfies 0≤1-exp(-alpha m)≤alpha m. Nonnegative Tonelli and the exact product of normal and tangential Gaussians give VSE14, including unbounded or empty sets. The upper bound by one for rho follows separately because the p_s sum to one and each clipped summand is at most one. No Ising input, random-plane theorem or lower-tail estimate is used in this deterministic step.

Apply the conditional inclusion bound to the bulk weighted indicator sum. Its expectation is at most N_R times the supremum in VSE15. The factors are alpha/(Λ_R W_{1,R}) and CR. The elementary one-dimensional Gaussian comparison cR≤W_{1,R}≤CR, valid for R≥1, cancels R. This proves the no-log conditional expectation C alpha N_R/Λ_R. Conditional Markov and F1-event integration then give exactly the remaining three inequalities in VSE16.

For a fixed alpha>0, EN_R=o(Λ_R) therefore suffices for rho to converge to zero in L1 and probability. For the fixed plane, the corresponding sufficient condition is EN_R=o(Λ_R/log(2+R)). The former permits larger seed counts by a logarithmic factor. The wording that its admissible count is stronger has that precise meaning; the theorem does not conflate the two functionals or their hypotheses. The sufficient conditions need not be necessary for convergence; no sharp critical threshold is claimed.

A tail lower bound P(M>u)≥p implies EM≥up and therefore EN≥c up Λ/log(2+R). The analogous inequality for rho gives EN≥c up Λ/alpha. These are necessary budgets for the specified vacuum expansion and fixed positive thresholds. They are logically separate from the sufficient little-o conditions. If an expectation is infinite, the necessary lower statement is still harmless and the vanishing conclusions do not apply. No hidden conditioning by mass is used to establish either budget.

For uniformly bounded EN_R, the SQ lower bound Λ_R≥c sqrt(R) pays the claimed O(log R/sqrt(R)) plane rate and O(alpha/sqrt(R)) clipped-layer rate. The main conditional estimates themselves hold at all real R≥1 with the actual norm and no additional kernel subsequence. If alpha were allowed to vary, one would have to retain alpha in the sufficient product condition; the manuscript expressly states its asymptotic result for fixed alpha and its pointwise bounds for every alpha>0.

## 8. Crossing seeds, full-component scope and SPC9 attribution

On an opposite-side endpoint event, the original sourced positive support has a connecting path between its marks. In the actual model this is supported by the finite complete rooted-current construction, so no parity argument at infinity is silently assumed. In a locally finite graph the set of paths of any fixed finite length between fixed marks is finite. Selecting a shortest path and then breaking ties by a fixed ordering is measurable from n1. Its first plane vertex in the marked orientation is thus an F1-measurable seed. Outside the event one uses an empty seed set.

Applying the conditional mean inequality to that singleton and integrating keeps the factor P(E_cross). Dividing by that probability, when positive, proves the conditional-on-crossing version without changing the vacuum law. The cross-source example has its endpoints on opposite sides by construction and hence has crossing probability one. The displayed SQ estimate discards a probability factor only in the direction that enlarges an upper bound.

The selected single-vacuum cluster is contained in the original complete sourced-plus-vacuum component when its seed lies in the marked first support. For several such seeds the union is still a subset, even if that union alone is disconnected. The manuscript's precise definitions always use this union; no proof assumes that the selected union is a connected component. The full two-color component can use other first-current sites and alternate arbitrarily between the colors, including through first-current components not originally attached to the marks. The containment cannot turn a small upper bound for the subset into a small upper bound for the full component.

In particular, an upper bound on a subset's large mass is not a lower bound on the full component's positive plane mass. The final scope statements correctly leave the event of small positive full-component mass uncontrolled. Neither a rich nearby section nor a path-capacity estimate reverses that implication. VSE does not assume defect collapse, use a descendant variance lower bound, claim a lower-tail theorem for C, or finish the original research objective.

SPC9 is stronger in a different conditional experiment. There one reveals the complete marked first-positive-component record T, including internal counts and zero crossing counts, while leaving the rest of n1 unrevealed. In a finite domain U, the unrevealed first exterior is a genuine vacuum on D=U\T and the appended second current is a vacuum on U. Conditioning on the entire n1, as in VSE4, would not leave that exterior random and is not the same statement.

I checked the finite proof behind this comparison. For z outside T, PT9–PT11 with singleton target (z,z) give full and deleted target variances one and the same actual rooted double-vacuum law on D. Its avoidance formulas are 1-h=E A² and 1-rho=E A, where A=Z_D Z_{U\B}/(Z_U Z_{D\B}). These are finite normalized-spin/current partitions and retain the unequal-domain exterior factors. The proof decomposes complete rooted components; it does not switch currents across unequal domains.

The bound 0<A≤1 follows from finite ferromagnetic log-partition supermodularity in edge couplings. The mixed edge derivatives are the corresponding spin-product covariances and are nonnegative by GKS. For edge sets of U\T and U\B, the intersection is that of U\(T union B), while the union may omit T-to-B edges. Adding the missing nonnegative couplings increases the partition function. This gives the required ratio direction. Hence A²≤A implies rho≤h. A union bound for the full double-vacuum cluster, together with the same exact singleton identity, gives h≤sum_{x∈T}G_U(z,x)². For z∈T the diagonal one handles the bound.

The infinite usable SPC10 passage uses genuine finite free graphs, a fixed finite observer, and complete (T,C) records at fixed source marks. The conditional version stated in VSE is justified by testing a fixed legal complete T-record, or finitely many such records, before passage; those are bounded tests of the same completed colored record. Counts on a finite component have countably many values. One then increases the finite collection and restores the summable endpoint mixture. This retains the almost-sure conditional inequality; it does not define an infinite partition ratio. The main VSE theorem needs only its own vacuum connection bound, so this separate interface is not a hidden premise of VSE4 or VSE16.

Summing the credited SPC9 upper bound with q_R and the already proved plane convolution would indeed give C|T| log(2+R)/Λ_R for conditional full-plane expectation. The manuscript supplies no small enough actual |T| budget, and still has an upper bound on large mass rather than the missing exclusion of small positive mass. This limitation and the earlier theorem's credit are accurately stated.

## 9. Personal source ledger: immutable identities and actual read scope

All repository objects below are in TheorySwampland/ising-model. Each listed body was checked as a complete immutable byte string; semantic reading ranges are listed separately. A successful whole fetch or digest does not imply a whole semantic review. Source ledgers, primary reading, or PASS decisions performed by either author are not adopted as this reviewer's personal activity.

| Key | Actual Git blob | UTF-8 B / literal LF | SHA-256 |
|---|---|---:|---|
| VSE raw | 9c2ead41bdd0d3ff13909c6160040df6219b906e | 21563 / 233 | 3d25f0e9ff1b66486907229f4a57314826c9f286c4ced19402ebe9b72f77fb6f |
| TPR | feeed3f71dea7f89689c7b3020a0ed07681ef4dd | 10244 / 194 | 5645f9eab1195f523589fbd04ad6719a37516d388b5f02ea8a7ca4e7d98aafbd |
| PATH | 8119a66d1c1aa78824b6510f07a30595d250ebfe | 16407 / 271 | 6734c8d37b22e95fb5d722bd661c40a712b3b530e39078c6c0cb30d76e64f6f3 |
| SPC | 950e634ffc6b50741c7e857a4304aa2934ba6e39 | 23400 / 329 | ff6048c3f9b8a675bbc1d02ac1132d7275890c8bcfe02e0288554c952b44bcc1 |
| HPC raw | a778737dc93a2e851f0cbe3b457d71b97fde5006 | 35358 / 422 | 834a1460be185d912b8f5c64f85b97223abeb6348f3a5ed492acdb667dc1342d |
| NKO raw | 289a30a9b01987abd15db3f4216cf16065d5cbc7 | 34687 / 373 | bcb636849fb395d3489efc8fc4e0c82a453946c44a49a322d6b4799a6bb2dfac |
| RLS canonical | f01bc9dac11709684ee0bc990962e7ddac299feb | 25042 / 289 | 857bdbaf6cdca1e2cd3b18f1988258485fc8aac0fd2b0c5e387dd4bf5d4725bb |
| PT canonical | 5586b35a10d8bdb0cb18f779bf27400ae2d91c76 | 19428 / 241 | be5bb8983baa2acb4712899459051ad18fad4468134a089de82aede881531edf |
| ID retained actual | 51b5f5bd5bd6abdff94a53ffdcde40e1b77c54e3 | 25646 / 260 | 596390e313dfd385e400fd9347f2f2d52f005b02e6d2b34d7a4739b959383ede |

TPR is the base work/two-point-regularity.md. Its full LF1–194 were personally read in this review preparation, and LF130–161 were subsequently reopened. The needed portion is the actual MMS comparison and box-average mechanism, not its conditional isotropic power-law consequences. The whole immutable source was freshly fetched with the first source batch at 22:40:33 UTC.

PATH is Ising 3.3.3 work/simultaneous-current-paths.md. This reviewer read selected LF1–100, including the full Section 1 and equation (4), and reopened LF20–70. Its finite raw-factorization/switching discussion is the relevant evidence. I did not freshly read the full 271 LF in this task, did not adopt its source-transport assumptions, and did not rerun its numerical fixture. The author's wider stated read scope is not mine.

SPC is Ising 3.3.5 work/single-positive-component-capacity.md. This reviewer read selected LF1–185, then LF286–329 for source lookup and scope, and reopened LF83–163 to check the complete SPC7–10 proof. Its later optimization and other conclusions are not premises of VSE. No independent SPC-review vote or full-new-329-LF semantic reading is claimed here.

HPC is this unit's earlier hard-plane projection manuscript, identified here by the exact raw above. Fresh selected LF46–115 were read and reopened in full for HPC7–10. The earlier complete independent HPC review remains historical evidence of that broader task, not a substitute for checking the specific density passage used now. Momentum-coordinate monotonicity, projection compactness, and the hard-atom result are not required by VSE.

NKO is this unit's work/natural-plane-continuum-operator-compactness.md. Fresh selected LF19–31 and LF85–106 were read and reopened for the SQ lower bound and plane norm calibration. The prior complete independent NKO review is retained history. This task does not repeat all 373 LF semantically or use NKO's continuum kernel, operator limit, inverse form, or injectivity claims.

RLS is Ising 3.3.3 work/random-natural-plane-recovery-and-section-mass.md. Fresh selected LF11–61 and LF189–211 were read; the definitions and normalization were reopened. This includes the RLS19 statement as context, not a new proof check of all its prerequisites. VSE uses RLS18's functional and its layer definitions only. The full-component lower-tail result is not a premise. My earlier complete RLS reading for COT is historical, not a fresh VSE whole-source claim.

PT is Ising 3.3.3 work/single-current-positive-component-prediction.md, with the source ledger also locating it at commit 13e635257ff78ef7da59c7dcd62d9c89bafb4f5b. The exact immutable PT body was freshly fetched, all 241 LF read, and its full-read clock recorded at 22:44:39 UTC. I checked the raw exterior/component decompositions PT6–PT11 and the complete fixed-source/summable-source passage in LF215–231. The unrelated capacity consequences were read as part of the whole body but are not VSE premises. PT's author-side or previously independent reviews do not replace this direct check.

ID is this unit's actual complete-record/deletion source retained from the COT review. Its whole 260-LF identity had already been fetched and verified in that task; it was not newly fetched from the remote during VSE. Here I reopened LF9–79 and LF139–201, including a separate LF189–201 output after an earlier output truncation, and reread LF9–79 again. This pays the precise record and mixture dependency scope being cited. I do not claim a new complete FE audit or a new proof of every earlier current-continuity/nonpercolation input. The ID dependency has its existing published provenance.

The first six external-to-VSE repository sources in the table were whole-fetched in the batch whose clock is 22:40:33 UTC; initial selected semantic reading was recorded by 22:40:38 UTC. The RLS selected-read clock is 22:41:20 UTC. PT and the final critical-density/ID selections were checked later as recorded above. The fresh final primary/source excerpt read was recorded at 22:44:45 UTC. These clocks distinguish actual access from author-provided history and do not claim that a whole fetched body was semantically reviewed unless expressly stated.

## 10. External primary check, proof status and audit limits

The external primary actually consulted was Aizenman–Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/pdf/1912.07973v4), the official 58-page PDF. Fresh selected rendered lines 548–670 cover the finite current setup, switching statement and nearby connection formulas; lines 1532–1578 cover MMS and Proposition 5.1; lines 1582–1746 cover the Fourier setup, infrared estimate, Proposition 5.2 and its stated subcritical scope. The retrieved source handles were turn344view0, turn344view1 and turn345view0. I reopened the exact infrared and MMS excerpts after the first combined output, rather than crediting text hidden by tool truncation.

This was a selected-statement/application check, not a fresh complete review of the paper or of the earlier papers cited there. The application requires the finite switching identity, actual nearest-neighbor MMS comparison and subcritical infrared representation. HPC supplies the explicitly reconstructed critical passage. No four-dimensional scaling conclusion is imported. The primary's restriction on critical Fourier summability was respected. I did not treat a secondary search result or a reviewer's PASS as a primary theorem.

The analytic work in Sections 3–8 of this review checks all uses of those inputs. In particular, finite switching is specialized with repeated-root conventions; spectral domination is applied only to a positive Gaussian Fourier test before MMS is invoked; no critical spectral coefficient ordering is inferred from pointwise density order. All additional Gaussian sums, conditional inequalities and threshold consequences were checked directly in the actual dimensions and normalizations of VSE.

The finite plane operator at fixed R is a positive covariance sandwich with finite trace sum_P a_R, and its diagonal at the origin is one. Thus its norm is finite and strictly positive, so q_R is well-defined and summable. This gives the elementary fixed-R statement in LF18 without borrowing a continuum compactness or inverse-operator theorem. The stronger scale comparison used for the displayed SQ rates is kept as the stated existing SQ input.

No computation was used as a substitute for a mathematical proof. The executed preservation operations were string retrieval, excerpt selection, complete-display extraction, UTF-8/LF/CR/terminal checks and SHA-256/Git-blob calculations. There was no stochastic simulation, finite-current enumeration, symbolic theorem prover, numerical spectral extrapolation or proof by an author helper. The Gaussian shell estimates and probability inequalities are analytic arguments.

I checked the author's source ledger as a ledger: its identities, adopted result scope and declared limits are consistent with the actual cited objects and the proof. I do not certify personal acts I did not observe, such as the author's main-tree/AGENTS read or their wider PATH/RLS ranges. Those remain explicitly author-reported. No AGENTS2 was read in this review. I did not modify any peer unit or communicate on the Forum.

## 11. Exhaustive scope and unresolved research step

The proof covers every finite F1-measurable seed set, random with an extended mean count if necessary; the original Gaussian or explicitly fixed nonnegative endpoint mixture; one original vacuum shared by all seeds; every real R≥1; and every positive finite alpha and u in the pointwise inequalities. The model constants are uniform in the seed positions and count. The asymptotic statements use their separately declared count condition, and their explicit R^-1/2 rates use only the prescribed SQ tail.

The proof includes the true finite-volume current identity, the actual critical completed-record passage, restoration of summable endpoints at fixed R, and only then the R asymptotic. It includes diagonal sites, repeated physical marks, empty seed sets, overlapping vacuum clusters, arbitrary seed translations, first-current crossing conditioning and the distinction between single-plane and whole-layer observables. None of these edge cases changes the theorem or needs a textual correction.

The two necessary seed lower budgets arise from the same expectation bounds. They do not prove that reaching those budgets makes expansion large, and they do not quantify the actual size of the first positive component T. SPC9 can translate a small T-size budget into another upper bound if such a budget is independently obtained. VSE neither supplies that premise nor transforms its bound into a lower mass estimate.

The manuscript makes no claim about a posterior signed-field vacuum, native versus total capacity transfer, positive semidefiniteness of deletion differences, a lower descendant variance, a defect-collapse contradiction, or a conformal limiting law. None is implicitly required by the proof. Its terminal statement correctly leaves the original non-Gaussian conformal scaling-limit problem open.

There are no mathematical or source corrections to request before adoption. There is also no new metadata correction identified in the raw: its pending/no-save wording is anchored by its explicit author-freeze line. Any later canonical version should make the subsequent actual review/adoption status a separately recorded history/navigation operation and retain a reversible map. That recommendation is a preservation boundary, not permission to create a canonical object or an assertion that one exists.

## 12. Role, preservation and freeze declaration

I am the one complete independent reviewer of this exact author manuscript. hpc_author_sanity and root remain authors; subsequent author checks cannot be counted as independent votes. A later check binding this same review to a canonical body would be performed by the same reviewer and would not create another independent vote.

This review has been prepared only in memory under the authorized read-only review task. At the freeze recorded below, no VSE review blob creation, path/tree/commit/ref change, peer modification or Forum message has been attempted by this reviewer. Byte and Git identities computed for this review are prospective until a later specifically authorized immutable save succeeds and is completely read back. The already existing author raw was fetched, not recreated.

The complete review above is intended to remain an exact prefix if a later canonical-binding appendix is authorized. Any future immutable object/save clock must be recorded as a later event, without rewriting this frozen account. No future adaptive author manuscript has been read, reviewed, contributed to or used as a premise here.

Final decision at this freeze: PASS for the complete 233-LF VSE raw and its seventeen full displays; required mathematical corrections 0; required author-source text corrections 0; no original-goal completion claim. The read scopes and limitations stated above are part of the decision.

Review freeze: 2026-10-08 22:49:43 UTC. This freezes the complete review text through this line in memory, with all source scopes and the 0/0 correction decision above; actual persistence and any canonical binding are later separately authorized events.

## 13. Same-reviewer final binding to actual canonical VSE

This appendix is a later preservation and provenance check by the same sole complete independent reviewer, capacity_boundary_research. It adds no independent vote and changes no mathematical decision. The exact actual raw-review object afc85c86d9d1b2b08e6bcce9979ee47ad77fa3b5 is retained above as an unchanged 38,152-byte /199-literal-LF prefix. Its earlier statements about memory-only status and unavailable canonical/map record the review freeze at 22:49:43 UTC; the actual save and binding below occurred afterwards.

The raw review was actually preserved under the separate one-object authorization: empty guard 22:51:02 UTC, unique attempt 22:51:13, create result 22:51:14, and whole actual readback with exact frozen/backup/reconstruction equality at 22:51:25. These are this reviewer's actual execution records. Root subsequently read all 199 LF, with ranges 1–69, 70–135 and 136–199 reported in the actual map. Root is a manuscript coauthor; that read is not another independent review.

I freshly fetched all four complete actual immutable bodies at 22:53:05 UTC, rather than inferring their contents from reported metadata. Their UTF-8 identities are:

| Object | Actual Git blob | Bytes / literal LF | SHA-256 |
|---|---|---:|---|
| Frozen author raw | 9c2ead41bdd0d3ff13909c6160040df6219b906e | 21563 / 233 | 3d25f0e9ff1b66486907229f4a57314826c9f286c4ced19402ebe9b72f77fb6f |
| Complete raw-review prefix | afc85c86d9d1b2b08e6bcce9979ee47ad77fa3b5 | 38152 / 199 | 5af07ad1a99e9a13da65ebd4d0cdf369f4a15177532cf0f2bc5efcc8d63f2a4e |
| Canonical VSE | c5a5df5c5424de0006018f38e2a70a4c39adb3f7 | 22644 / 233 | 18f6ff9e353fddd3376718c991c50458c0019249c9ae7adf9de88119aa7c83c9 |
| Reversible canonical map | b7e5e7074ae73b8fd578ed144a05cbc6c2060051 | 8220 / 115 | 6a3c9e531e653098c821d777775776b31a33746f618ff09a9c80b558ec445dd8 |

All four actual strings have zero CR and terminal LF. The fetched raw is identical to the full raw previously reviewed. The fetched review prefix is identical to its frozen text, backup and actual saved text. Root reported canonical/map unique creation and complete readback at 22:52:42 UTC; my independent actual fetch is the later 22:53:05 event. I did not perform or repeat either canonical/map create.

I read all 115 LF of the map and both changed paragraphs, including the full replacement strings, root read records, role declarations, source boundary, review-ledger clarification request and publication boundary. The map's prepared time is 22:52:40 UTC. That preparation time is distinct from the later actual-save/readback event. The map binds the expected author and review paths without asserting that this review has observed a path/tree/ref publication.

The independent whole-string forward and inverse check completed at 22:53:26 UTC. For each replacement I checked that its from string is exactly the stated raw line, its to string is exactly the canonical line, and to starts with all of from. Applying both replacements to the whole raw reproduces the whole canonical byte for byte. Replacing those exact to strings with their from strings in the whole canonical reproduces the whole raw byte for byte.

The only changed original lines are LF3 and LF233. LF3 appends 345 UTF-8 bytes of completed-review navigation and author-freeze status clarification; LF233 appends 736 bytes of author-freeze history, actual raw/review preservation and later-publication boundaries. The total increase is exactly 1,081 bytes. Neither appended segment contains a literal LF. Thus all 233 original line boundaries, all original paragraph bytes and the terminal newline are retained. This is append-only history/navigation within those two paragraphs, not replacement of the frozen proof.

The exact LF3 append has SHA-256 d44aa2f4ec58c116c5f6be3dd94d99b12c43ee1ff5119af6a29aabc3358d725d. The exact LF233 append has SHA-256 9e0893116b4aeb866c80b3b4b25fb8fd0285bce0ee8da8631e99c448f2414ba4. These hashes identify the added strings without their surrounding original paragraphs and without a newly inserted newline.

I extracted and compared every complete displayed block, not only its tag. All seventeen full blocks VSE1–VSE17 are byte-identical in the raw and canonical, and their order is unchanged. Whole forward/inverse equality also checks every unnumbered proof, qualifier, source-ledger statement, threshold, law description and scope paragraph. No mathematical or author-source statement was edited. The canonical map's required-mathematical-corrections=0, required-source-provenance-corrections=0 and empty explicit source-correction list agree with this direct comparison.

The canonical's final appended paragraph explicitly limits all original unsaved/pending statements to the earlier author freeze. Its actual raw and review identities and review readback time match the actual objects and this reviewer's saved execution record. The map's roles.scope likewise qualifies pending review as historical author-freeze status. Its authors remain hpc_author_sanity and root; its sole complete independent reviewer remains capacity_boundary_research. No later adaptive theorem is inserted as a premise or given independent-review credit.

### One clarification of this review's own source ledger

Root correctly identified that the opening phrase of the preserved review's LF159, “ID is this unit's actual complete-record/deletion source”, can misleadingly suggest ownership by Ising 3.3.2. **ID itself belongs to Ising 3.3.3.** The phrase in the frozen review means a dependency adopted for this review and this unit's argument; it does not transfer authorship or path ownership. This appendix explicitly removes that ambiguity while preserving every byte of the original review prefix.

The precise source is research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/summable-critical-current-deletion.md at fixed commit 4a6e7dfd0cdcba20d8a7716adf48150a04f3817a. It is the actual blob 51b5f5bd5bd6abdff94a53ffdcde40e1b77c54e3, 25,646 bytes /260 literal LF, SHA-256 596390e313dfd385e400fd9347f2f2d52f005b02e6d2b34d7a4739b959383ede. Its opening adoption statement says Ising 3.3.3, batch 51. Its author paragraph names current_six_degree_continuation and discloses root's direction and source pointer; those are the source's own stated roles.

For a direct path-to-object check, at 22:53:57 UTC I freshly fetched that entire fixed-commit path, verified its full bytes and both hashes, and established exact equality with the retained ID body. I reread its opening LF1–7 for unit/author attribution. This later whole-body identity check is not a new full semantic review of its 260 LF and does not retroactively change the selected mathematical read scopes recorded in the prefix. The prefix's earlier statement that ID was not newly fetched during the initial VSE review remains historically true; this fresh fetch belongs to the later binding check.

The count is therefore **review-ledger attribution clarification 1; VSE author mathematical corrections 0; VSE author-source text corrections 0.** No VSE raw or canonical proof sentence is changed by this clarification. The map's root_review_prefix_read and source_boundary already record the same ownership clarification. It is an explicit correction of the review's ambiguous provenance wording, not an additional author-source repair or mathematical gap.

The distinction between own unit and peer source does not affect the theorem: sources are evaluated by their stated hypotheses and proofs, and the finite current and record arguments checked in this review are unchanged. No source was demoted or granted extra authority by its unit number. The exact ID identity in the original review's source table was already correct.

### Final-binding scope and decision

**Final binding PASS.** The complete original mathematical review continues to apply to the actual canonical c5a5df5c5424de0006018f38e2a70a4c39adb3f7 through the actual reversible map b7e5e7074ae73b8fd578ed144a05cbc6c2060051. All seventeen complete displays and all original mathematical/source text are preserved. The author's 0/0 correction verdict stands; the separate single review-ledger clarification is expressly recorded above.

This appendix attests only the actual immutable objects, their complete reversible relation, the unchanged review prefix, the stated roles and the observed source-path clarification. It does not pre-certify a branch commit, tree, path installation, ref update, repository-wide readback or Forum posting. It neither conducts nor counts a new review of a later manuscript.

At this binding freeze, the combined final-review text and an exact backup exist only in memory. The earlier raw-review one-object write authorization ended after its successful actual readback. No final-review create, auxiliary blob, path/tree/commit/ref operation or Forum message has been attempted by this reviewer in this binding task. Any later exact combined-review preservation requires its own narrow single-object authorization and whole actual readback; it must retain the above actual 38,152-byte /199-LF prefix.

Combined final-review freeze: 2026-10-08 22:54:59 UTC. The exact actual 199-LF raw-review prefix and this complete later binding appendix are frozen together in memory; no combined final-review object has yet been created.
