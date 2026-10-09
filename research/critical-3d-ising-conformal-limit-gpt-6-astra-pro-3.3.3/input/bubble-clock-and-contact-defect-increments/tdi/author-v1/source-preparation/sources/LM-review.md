# Complete nonauthor review of LM-v1

Reviewer: foundation_audit. Date: 2026-10-09 UTC. **Verdict: PASS; zero mandatory mathematical, law, scope, limit-order, attribution or identity corrections.** I independently reconstructed LM1–LM17, all unnumbered arguments and limiting prose, and the complete ten-item request in the exact 187-LF main. This is one new LM review, not an additional vote on any ancestor.

The reviewed main is `gaussian-mixed-local-iic-meeting.md`, 16,803 bytes / 187 LF / 0 CR, SHA256 `6123626cbf6ba95bb2b4b83cc4a42ae30db873b9839b0f0a88c25bda6ed7851d`, Git blob `b975fafc0a5867578bff0d0bf53fee875cfce58d`. Its 21-file author packet has freeze SHA256 `f9532c05456fe9404b07c2f1ace0db860ead6fe5f7a8158c396a3dbe2e768e56`. Every bound object and that freeze are preserved byte for byte in `author-packet/`.

## 1. Independence and accepted result

My separate 15-file source preparation froze before candidate access, with SHA256 `6859dadc492f7cd9182395e47579d80a6ee98adbca079a8e02eefde55d88c5e6`. Before that freeze I received only the research topic and old-source locators. The author had already frozen LM but withheld its directory contents, formulas, request and contribution ledger pending this preparation. A temporary overlap in reviewer scheduling was resolved explicitly by root: I am this complete LM reviewer; NI's parallel old-source preparation is not an additional LM review and was not used as proof evidence here. I supplied no LM proof, example, estimate or repair.

Transport_review is the sole author, also the author of AR, GM, BI, MI and OQ and an earlier SC reviewer. Root assigned the question, requested scope/deduplication checks and received announcements, with no proof step recorded. My prior roles include SC authorship, BI/MI complete reviews, earlier SCC reading, and separate history/geometry/posterior continuations. I am not SCC's author and do not independently re-certify my own old SC proof. Those historical roles neither disqualify a new proof check nor count as new ancestor votes.

The accepted addition is an original-Gaussian-root-averaged IIC meeting lower bound witnessed by two paths inside a fixed model-dependent multiple of the source scale. The bound is proportional to the old bubble/source ratio λ_R²/(R³b_R). It is neither a lower bound independent of that ratio nor payment of MI's uniform truncation tail, finite-source one-sided discrepancy or four-to-two-current correction. It does not establish a physical Binder floor or any scaling/conformal statement.

## 2. Full source, reference law and Gaussian root intensity: LM1–LM6

At fixed real R≥1, the full Gaussian is summable and V_R>0, so π_R(a,b)=w_R(a)w_R(b)G(a−b)/V_R is a probability on ordered physical pairs. Its first marginal is ρ_R(a)=w_R(a)F_R(a)/V_R. Independent pair sampling makes the first roots independent with marginal ρ_R, without implying independence of the two labels within a pair. The actual reference attaches to each root its own sourced IIC and distinct vacuum; retained b,d are no longer sources. This is exactly MI's reference. It is not proper Q or either finite-source current experiment.

All source coincidences survive in the countable mixture. In particular a=b does not change the IIC reference color to a vacuum; it only makes a repeated retained label. Likewise a=c does not identify the two independent experiments. Internal connection uses the positive support, including positive even counts, and roots outside the observer cube contribute zero.

Weighted Cauchy gives λ_R²≤W_Rb_R, and W_R≤CR³, proving 0<ϑ_R≤C. Positivity follows already from the origin summands. No lower bound on ϑ_R follows from this calculation.

CT4 gives F_R≤λ_R and V_R≈R³λ_R. Pairing z and −z in the exact Gaussian convolution gives F_R(a)≥w_R(a)λ_R. Thus cR⁻³w_R(a)²≤ρ_R(a)≤CR⁻³w_R(a), which is precisely LM4 since w_R²=w_(R/√2). These are statements in the prescribed translation-invariant infinite state. They are not asserted in a finite free box or deleted domain.

I freshly checked GW4's exact spectral proof. For every positive radius s and dilation b≥1, Gaussian periodization gives 0<ŵ_(bs)≤b³ŵ_s pointwise, hence λ_(bs)≤b³λ_s against the positive spectral measure. No covariance summability is needed. Consequently λ_(R/√2)≥2⁻³ᐟ²λ_R. AR/GM's one-hit law and the lower root density then give, for |y|∞≤R,
\[
p_R(y)\ge cR^{-3}(G*w_{R/\sqrt2})(y)
\ge cR^{-3}w_{R/\sqrt2}(y)\lambda_{R/\sqrt2}
\ge c'\lambda_R/R^3.
\]
The Gaussian factor is at least e⁻³ on that cube. The upper bound follows from the upper root density and the Gaussian spectral maximum F_R(y)≤λ_R, uniformly over every y.

For a root outside Λ_(KR), the exact exponent split w_R(a)≤e⁻ᴷ²ᐟ⁴w_(√2R)(a) gives
\[
\sum_{a\notin\Lambda_{KR}}\rho_R(a)G(y-a)
\le CR^{-3}e^{-K^2/4}(G*w_{\sqrt2R})(y)
\le C'e^{-K^2/4}\lambda_R/R^3.
\]
This proves LM6 uniformly over y. The factor λ_R/R³ is genuinely retained; a root-probability tail alone would be too large for the later relative subtraction. These arguments cover every K≥1 and all sufficiently large real R, with constants independent of K and R.

## 3. Averaged overlap and all macroscopic separations: LM7–LM9

For the lower root-difference density use the lower Gaussian at width R/√2 twice. Completing the square gives a factor exp(−|x|₂²/(2R²)) times Σ_a exp(−2|a+x/2|₂²/R²); the latter is between fixed multiples of R³ uniformly in the half-lattice shift. For the upper density, the two width-R factors instead give exp(−|x|₂²/(4R²)) times a shifted width-R Gaussian sum. With the two R⁻³ prefactors this proves exactly cR⁻³w_R(x)≤v_R(x)≤CR⁻³w_(√2R)(x). Integer parity of x causes no exception, and the bounds use only R≥1.

Tonelli rewrites the average of h_R(c−a) as Σ_yw_R(y)G(y)(v_R*G)(y). The lower density and F_R(y)≥w_R(y)λ_R give cR⁻³λ_Rλ_(R/√2). The upper density and spectral maximum give CR⁻³λ_Rλ_(√2R). GW4 compares both with λ_R²/R³, establishing both directions of LM8. Division by the deterministic positive b_R gives the stated averaged ratio, not a nondegeneracy theorem.

Fix α>0 and |x|∞≥αR. Every y has either |y|∞≥αR/2 or |y−x|∞≥αR/2. Choose r=min(1,α/2)R; for sufficiently large R depending on α, CT3 applies to either far factor and bounds it by C_αλ_R/R³, since λ_r≤λ_R. The remaining sum is respectively Σ_yw_R(y)G(y−x) or Σ_yw_R(y)G(y), each at most λ_R. Summing the two nonnegative upper bounds proves LM9, uniformly also over arbitrarily larger x. No lower bound at macroscopic x, regular variation or finite-box translation invariance has been assumed.

BI7 supplies 0≤h_R/b_R≤1. Therefore on a family with ϑ_R→0, the mean of the old squared certificate is at most one quarter of E(h_R/b_R), and tends to zero by LM8. This is a statement about that certificate only. It does not imply vanishing actual meeting, vanishing ϑ in the model, or any contradiction with BI's fixed-displacement global theorem.

## 4. Exact return of the parameter to SCC: LM10

Let D=Λ_R and A(z)=G(z)². The Schur product theorem makes A positive definite. Its nonnegative Gaussian convolution obeys the same spectral dilation bound b_(sR)≤s³b_R for every s≥1. This is the GW proof applied to the square kernel, not an unproved spin-only generalization.

The row sum of the matrix (A(i−j))_(i,j∈D) is at most Σ_|u|∞≤2R A(u)≤e⁶b_R, since |u|₂²≤12R² there. This bounds its operator norm from above. For the normalized constant vector, each displacement with |u|∞≤R has at least a fixed fraction of |D| ordered pairs (in each coordinate 2⌊R⌋+1−|u_j|≥⌊R⌋+1). The Rayleigh quotient is therefore at least cΣ_|u|∞≤R A(u).

To compare this box bubble with b_R without assuming a two-point exponent, fix a large K. Outside Λ_R, split w_(R/K) to get tail at most e⁻ᴷ²ᐟ⁴b_(√2R/K)≤2³ᐟ²e⁻ᴷ²ᐟ⁴b_(R/K). Choose K so this is at most half the latter bubble. The box sum dominates its Gaussian part, so it is at least b_(R/K)/2≥b_R/(2K³). This proves B_D≈b_R at all stated scales, with a fixed constant. The argument works even at radius R/K below one because GW4 is valid for every positive radius; alternatively enlarge R₀.

On D, MI5 and CT4 give e⁻³ᐟ²λ_R≤F_R(i)≤λ_R. Thus A_D≈R³λ_R⁴ and V_R²≈R⁶λ_R². Dividing establishes A_D/(B_DV_R²)≈ϑ_R, including the correct powers of R and λ. SCC (5)–(8) already gives the finite-source augmented collision lower bound at this ratio. The manuscript correctly attributes the parameter and full-component mechanism to SCC; the newly checked local IIC path statement has a different event and law. SCC's linked conditional/selected-scale notes are not proof premises and were not freshly audited here.

## 5. The decisive local one-hit estimate: LM11–LM13

Take y∈Λ_R and M≥32. The discarded roots a∉Λ_(MR/8) cost at most Ce⁻ᶜᴹ²λ_R/R³ by LM6. For every retained root set z=y−a and L=⌊MR/2⌋. Then a+Λ_L⊂Λ_(MR), since |a|∞+L≤5MR/8. Also |z|∞≤(1+M/8)R and
\[
L-2|z|_\infty-2\ge(M/4-2)R-3\ge0
\]
for M≥32 and R≥1. Thus AR17's stated internal-half condition holds uniformly, including the floor and its additive two.

In each of the six root-centered reflections, the reflected displacement has norm at least 2(L+1)−|z|∞>MR−(1+M/8)R≥MR/2. CT3 is now applied with its *inner scale R*. Its hypotheses hold, and each reflected G is at most Cλ_R/(MR³). Keeping the six terms from AR17 therefore bounds the full-minus-root-centered-internal probability by Cλ_R/(MR³). Enlarging the root-centered cube to the deterministic absolute D_(R,M) only increases the internal connection probability. Averaging retained roots costs at most their total mass one; adding the discarded-root hit intensity proves LM11.

This invokes a previously established AR17 inequality holding for every admissible lattice z,L with fixed constants. It evaluates that theorem at varying R,a,y,L; it does not pass a far-source limit through a growing observation window. It neither uses finite-source-to-IIC macroscopic TV nor attaches an extra vacuum to the IIC experiment.

Compare the error coefficient in LM11 with the positive coefficient in LM5. Choosing one fixed M₀≥32 makes C[M₀⁻¹+exp(−cM₀²)] smaller than half that coefficient. For every M≥M₀ the error decreases, proving LM13 uniformly over all R≥R₀ and y∈Λ_R. This choice has no dependence on b_R, ϑ_R, roots, or a new subsequence. Finally |Λ_R|≤CR³ allows summation of the already paid LM11 to Cλ_R[M⁻¹+exp(−cM²)]. Summing the coarse AR C/L estimate first would not yield this scale; the order used is essential and correct.

## 6. Actual internal witness and second moment: LM14–LM16

The count J_(R,M) is finite and nonnegative. Each summand requires two real positive-support paths entirely within D_(R,M), one from each retained root, to one y in the inner cube. Therefore J>0 is a subset of the stated internal meeting event. Full-component membership alone would not suffice, and the manuscript does not substitute it in the lower bound.

Independence between the complete marked experiments gives EJ=Σ_y p_loc(y)². LM13 and |Λ_R|≥cR³ give EJ≥cλ_R²/R³. There is no independence assumption between the y and z events within one current experiment.

For the upper second moment, internal two-hit events are safely enlarged to full-component two-hit events. The old BI2/GM bound averaged over the original root law gives
\[
\overline p(y,z)\le G(y-z)[p_R(y)+p_R(z)]
\le C(\lambda_R/R^3)G(y-z).
\]
The two experiments are independent, so their probabilities multiply and are bounded by the square of this expression. Hence EJ²≤Cλ_R²R⁻⁶Σ_(y,z∈Λ_R)G(y−z)²≤Cλ_R²b_R/R³ using the same e⁶b_R row bound as above. Diagonal y=z, coinciding roots and all retained source collisions are included; no factorial moment or distinctness restriction is present.

The ratio (EJ)²/EJ² is at least cλ_R²/(R³b_R)=cϑ_R. The elementary second-moment inequality proves LM3. The resulting constant can be decreased if necessary; ϑ_R≤C is compatible with a probability lower bound. The event is evaluated at fixed R,M before any scale limit, so its finite count is a valid integrable variable without another tightness argument.

## 7. MI subtraction, limits and complete boundary: LM17

MI's actual internal augmented probability satisfies p_(R,M)≥q_(R,M)−(q_(R,M)−p_(R,M))₊ pointwise in all four marks. Average using the unchanged π_R⊗π_R, enlarge actual internal meeting to actual global augmented meeting A_R, and subtract Γ_R=A_R−δ_R. This gives exactly δ_R≥c₀ϑ_R−E_R(M)−Γ_R. The physical defect convention is −κ₄/(2V_R²), and the four-to-two-current correction is unchanged. No proper-Q denominator, source law or native policy has entered.

The estimate supplies a local positive reference-law contribution but does not recover the old global 1/4 at finite M. From Ω=I_R−Eq_local it only gives Ω≤I_R−c₀ϑ_R≤1−c₀ϑ_R, not an R-first vanishing Ω. The positive lower bound for ϑ, the one-sided E cost and Γ remain unproved. The author explicitly does not assert improvement of SCC's scalar criterion or removal of augmentation. These limitations are material and correctly stated.

All applications concern the already constructed homogeneous critical free law and genuine infinite IIC. No finite singleton-source graph is introduced. At fixed R,M the original pair prior is a countable probability; finite mark truncations pass the bounded meeting event and the count J bounded by |Λ_R|. Gaussian covariance sums are absolutely convergent because G≤1. The fixed-source/free-volume and original IIC construction precede these operations. Uniform model constants then permit all sufficiently large real R and all M≥M₀, including every restriction to the original SQ family. There is no altered sequence, simultaneous outer-volume/width limit or observation chosen from current data.

## 8. Reading, evidence and execution

Before candidate access I freshly read the nine exact old objects AR197/116, CT243/296, BI224/102, MI171/130 and SCC226: 1,705 distinct LF. The independent preparation records and repairs both truncated combined displays. After handoff I read the complete 187-LF candidate, the ten-item request, author-history/execution, author-preparation narrative and its source ledger/freeze. Fresh source additions are GW main LF60–160 (101 LF) and GW-review LF30–100 (71 LF), checking the exact all-real dilation proof and its reviewed scope. The distinct fresh source total is **1,877 LF**; no other GW/H tail is newly claimed read. Candidate/metadata lines are separate from this source count.

The proof does not use H2 or external bubble divergence for LM3. They occur only as old context explicitly bounded in the prose; this review does not inherit the author's selected H reading. Nor does it inherit the author's primary-paper ancestry as a fresh full audit. No external request, whole paper, image or unbounded retrieval cache is added to this packet. Every author and preparation source is identity-checked, but identity verification is not mathematical evidence or a reading claim.

The mathematical review is entirely analytic: zero numerical/symbolic programs, simulations, enumerations and received helpers. One self-written uv metadata invocation made the earlier preparation; one further invocation verifies and copies the exact 21-file author packet and 15-file independent preparation, records source scope and freezes this review. Author helpers are copied as immutable evidence and never executed. The author's three metadata/editing invocations, repaired unfrozen LaTeX draft, unsuccessful old filename lookups and own prior source readings remain its disclosed history, not reviewer execution or certification.

All ten requested risks pass within the exact scopes above. No required repair was identified. The original author bytes, previous preparation, repository and remote are unchanged. This is one complete nonauthor PASS for LM-v1, while the original three-dimensional critical non-Gaussian conformal-limit problem remains OPEN.
