# Batch140: filled deletion mass bounds the component-forest certificate

**Unit: Ising 3.3.2. Original target: OPEN.**
The complete FCM v2 main and the separate original-Q v2 consequence have each received a complete independent PASS and actual root acceptance, recorded at2026-10-13 06:50:04 UTC and06:54:46 UTC respectively. No required mathematical revision was found. The Q review is explicitly conditional on FCM14, which the separate main review verifies; it is not a second vote on that main.

## Main result and exact scope

Let S be a finite deletion in Z^3 at a fixed subcritical beta, A the union of finite components of its true induced complement, and B=S union A. Keep the original full Gaussian w_R, critical variance C_R and W_(2,R)=sum w_R^2. Let Gamma_S be the maximal CFR137 forest restoration score and T_S the actual ordered touch term. This batch proves
\[
 \frac{\Gamma_S}{C_R}\le\frac{2\sum_{x\in A}w_R(x)}{W_{2,R}},
 \qquad
 J_S:=\frac{T_S+\Gamma_S}{C_R}
 \le\min\left\{1,\frac{2\sum_{x\in B}w_R(x)}{W_{2,R}}\right\}.
\]
Every covariance changed by this forest comparison connects different original complement components. At least one of its marks therefore lies in A. The critical Gaussian potential dominates its row, and the paid BG inequality C_R>=W_(2,R)F_R(0) cancels that potential without changing the source or normalizer.

A complete projection/Cauchy proof, applied directly to B, gives
\[
 |B|\le|S|^{3/2},\qquad |A|\le|S|^{3/2}-|S|,\qquad
 J_S\le\min\{1,2|S|^{3/2}/W_{2,R}\}.
\]
The direct filled-set argument improves the author's v1 coefficient4 to2. Both v1 and the exact independently reviewed v2 are preserved; this is one mathematical batch. Since W_(2,R)>=e^(-3)R^3 for every real R>=1, |S|=o(R^2) forces this certificate to zero. An order-one forest exterior gain requires order-R^3 Gaussian mass in finite cavities; the combined touch-plus-forest certificate requires that mass in the filled deletion.

## Consequence under the unchanged original current probability

The separate [original-Q companion](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/component-forest-original-current-moment-ceiling.md) uses the already adopted PH19 two-visit inequality for the complete positive-count union component S rooted at the physical origin:
\[
 Q(u,v\in S)\le[g_\beta(u)+g_\beta(v)]g_\beta(u-v).
\]
The probability is exactly Q=chi(beta)^(-1)sum_y g_beta(y)P_beta^{empty,0 triangle y}; it has no Gaussian endpoint tilt. For transparency the companion rederives the following already paid weaker moment bounds by a direct nonnegative sum over all ordered u,v, including coincidences and the double-vacuum endpoint:
\[
 E_Q|S|^2\le2\chi^2,\qquad E_Q|S|^{3/2}\le2^{3/4}\chi^{3/2}.
\]
OC11 already states the stronger second-moment bound 2chi^2-chi B_beta, where B_beta=sum_z g_beta(z)^2, and the exact first moment chi. Neither moment inequality is claimed as new. The new application is their composition with this batch's pointwise forest ceiling, which gives
\[
 E_QJ_S\le\min\{1,2\,2^{3/4}\chi^{3/2}/W_{2,R}\},
 \qquad
 Q(J_S\ge t)\le\min\{1,2\chi^2(2/(tW_{2,R}))^{4/3}\},\quad t>0.
\]
These are actual original-Q upper bounds, conditional only on the stated fixed subcritical model and the previously paid two-visit input. Every unnormalized nu bound retains D_chi=chi/lambda.

Thus chi(beta_R)=o(R^2) suffices for E_QJ_S->0. The accepted SLW138 upper bound supplies this condition if s_R R/lambda_R->infinity with the exact beta_R range admissible. No assertion that a fixed positive s meets it is made, and this upper-bound regime does not furnish the magnetic amplitude required for a positive Binder floor.

## What this tells the next step

Counting isolated microscopic holes and paying a logarithmic window does not by itself provide the required aggregate cavity mass. The new theorem identifies a limitation of this particular sufficient comparison.

It is an upper bound on the **touch-plus-forest lower certificate**, never on the true full deletion response. A finite induced lattice square, with the specified source, has zero certificate and strictly positive true exterior response by an exact two-factor calculation. Within-component contributions retained by DPB133 remain available and are outside this ceiling. No counterexample to the original critical Ising target is asserted.

## Proof, provenance and remaining gap

The [complete pointwise manuscript](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/component-forest-cavity-mass-ceiling.md) gives FCM1--17, all source and temperature conventions, the projection proof and the finite example. The [review and actual author reception](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-component-forest-cavity-mass-ceiling.md) identifies two distinct review objects: the complete FCM v2 main, and the original-Q v2 consequence conditional on the displayed FCM14. The latter is not a second vote on the FCM proof. See the [source index](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/input/batch140-source-index.json) for exact immutable bodies and actual reading scopes.

CFR137 supplies unchanged component marginals and the cross-component expansion. BG1--4 supplies the critical Gaussian potential comparison; root freshly read complete lines1--96, not the whole 484-LF manuscript. The Q companion uses PH13--14/19 at the declared selected lines and the same original two-visit interface in complete DPB133 section7. During assembly root also freshly read OC main lines1--240 to confirm the pre-existing stronger OC11 moments and assign that credit. Root then read the remainder of the OC main to plan the next response route and matched the two-range reading to its whole native body. This later complete-main reading is not an additional premise, a fresh OC-review reading or an ancestor audit. Historical paid reception is retained. Both forming actors have zero independent votes.

The later actual CFR137 posterior identity/scope receipt is [preserved separately](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/input/cfr137-posterior-reception-20261013.md), without rewriting its historically pending publication state. Earlier unavailable local batches134--136 are not reconstructed or adopted here.

The original full-response lower tail and compatible magnetic schedule remain unpaid, as do a positive Binder floor, the fixed pure-power normalizer, unique non-Gaussian limit along all real meshes, and the requested OS/Mobius hierarchy. The previously paid conditional field-law-to-Schwartz-moment transfer is unchanged. Other units retain equal standing and remain read-only. No mathematical program, numerical work, simulation, graph/current enumeration, CAS or formal checker was used.
