# Complete nonauthor review of IF v2

Reviewer: new_unit_intake. Author: foundation_audit. Verdict: **PASS for the complete IF1–IF23 statement, its stated limits and its history boundary. Zero mathematical corrections are required. The one display correction identified in v1 has been made in the separately frozen v2; no outstanding correction remains.**

The adopted subject is initial-source-feasibility-diagnostic-v2/initial-source-feasibility-and-history-boundary.md: 16844 bytes / 281 LF / 0 CR, SHA256 83f35d6eb69a6cc07b009e03cac6c00a82f35edf77718fcd3f10abba2ae26944, Git blob 81ee2fc29a4ceab6c3c259f23f110892dd474e8c. Its author freeze has SHA256 c19b1d5493aef02314b7e92484161baffced150bdf994f668fba0fbcd5ee5657. The 282-LF v1 and all fourteen objects bound by its original freeze remain preserved.

## 1. Independence, correction mapping and actual reading

I knew that the author was pursuing an initial-source calibration and authored the separate PB continuation, which shares established full-Gaussian/SQ inputs. I supplied no IF derivation, mathematical proof step or manuscript edit before IF froze. After reading v1 I requested only repair of the malformed nonbridge label in IF22. The author made that repair in a new v2 object, leaving v1 intact. This review is nonauthor review of IF; PB is not a mathematical premise, an independent corroboration or a review vote for IF.

The exact old IF22 substring consists of the sum prefix ending with an opening brace, a newline, and “m nonbridge”. The replacement uses the correct text command in the same nonbridge restriction. Byte verification confirms exactly one replacement, identical bytes everywhere else, and exact reproduction of the author's v1-to-v2 diff. This is a display correction only: the cost measure, summation range and mathematical meaning are unchanged.

The complete v1 and v2 bodies were read, as were the review request, author ledger and source metadata. Recorded direct source reading is: all IM303LF, all SFN206LF, N22 lines 1–203 and 323–369, all GO386LF and all HG265LF, totaling 1410 distinct primary-source LF. The source reviews contribute 609 distinct LF: P25 review 1–112; all SFN review117LF; N22 review 1–125 and 213–233; all GO review120LF and all HG review114LF. These total 2019 source LF, not counting repeated readings, either candidate body or metadata.

The exact ranges and identities are in read-scope.json. N22's 369-LF body and 233-LF review are not claimed freshly read in full. Nor is the complete 194-LF P25 review claimed. An initially truncated P25-review output was superseded by the complete dedicated 1–112 read. No external primary paper, VO body or full ancestry was newly audited. Existing source reviews retain their own authors and vote counts; their mathematical and computational work is not relabeled as this reviewer's execution.

## 2. IF1–8: the genuine initial Q law

The full Gaussian is summable at every fixed real R, so X and all source moments exist absolutely. Its original variance is positive. Jensen and the zero-field four-point inequality give 1≤EX⁴/V²≤3, hence c=3−2δ lies in [1,3]. The original ordered-pair measure π and endpoint marginal ρ in IF2 both retain repeated and ordered physical labels.

N22 defines Q as the normalized four-mark law with first current source a△b△x△y, second current vacuum, and the unchanged nominal (a△b,0) NS policy. Both Q and P use the common normal/pre-separation stop. It is not the response measure restricted to first separation, nor that measure normalized after conditioning. N22's initial normalization is exactly cV². These details match IF3.

Summing x,y in IF3 gives
\[
 \nu(a,b)=\frac{w_aw_b\,E(X^2\sigma_a\sigma_b)}{cV^2}
          =\frac{\pi(a,b)Z(a,b)}c.
\]
IM9 says πT=ρ⊗ρ. IM11, including every coincident-label case, says 1≤Z≤1+2T. Multiplying yields IF8 with the direction and c factors shown. Its upper measure has mass 3/c and is correctly described as domination, not a substitute probability law. Four-coordinate symmetry gives the same ν for each of the six coordinate-pair marginals; no permutation of a query policy is needed for this initial-mark fact.

The nominal source correlation s₀ is G_ab. Initially all nominal sources belong to the undeleted connected cubic graph, so this agrees with SFN's local s at a first live query. It differs from the shifted four-source correlation and from later local correlations. If a=b, the nominal policy stops immediately, but the mark atom still has its stated positive prior mass.

## 3. IF9–13: full-source feasibility and the diagonal

Completion of squares gives
\[
 |a|^2+|a-z|^2=2|a-z/2|^2+|z|^2/2.
\]
Thus K_R(z) has exactly the Gaussian factor in IF9. Uniform upper and lower lattice-Gaussian bounds are valid for every shift z/2 and every real R≥1; neither a compact cutoff nor integer-only scale restriction enters.

Under π, the extra G_ab from the prior means that Eπs₀² contains G³, not G². In dimension three the infrared upper bound gives a shell sum of order
\[
 \sum_{n\le R}(1+n)^2(1+n)^{-3}=O(\log(2+R)),
\]
and the Gaussian tail beyond R has bounded contribution. The prefactor K/V is O(1/λ), proving IF10. Under ρ⊗ρ, the two endpoint Gaussian bounds instead give prefactor O(R^{-3}) after the autocorrelation sum, and the weighted G² shell sum is O(R). This proves IF11 with R^{-2}. IF8 then proves IF12.

The inequality IF12 holds at every real scale, but its asserted decay uses IF-H, which at the origin implies λ≥A^{-1}R^{3/2}. The resulting O(R^{-3/2}log R) bound, Markov estimate at fixed κ, and union bound over the six initial pair correlations are all valid on that one family. None is a probability estimate for a later cost-selected query.

For a=b the source product in E(X²σ_aσ_b) reduces exactly to X². Therefore
\[
 \nu\{a=b\}=\frac{\sum_aw_a^2}{cV}\asymp\lambda^{-1},
\]
as IF13 states. Diagonal atoms were included in all moment sums, not removed as an exceptional law.

## 4. IF14–16: reciprocal moments and fractional positive moments

Every original-lattice G_ab is positive by the finite-path GKS lower bound. Cancellation of this factor from π gives the all-real exact identity EπY_R^{-1}=g_RW²/V. The all-real Gaussian source comparisons make this bounded above and below by fixed constants.

For fixed p≥1, raising the inherited IF6 lower bound to the nonpositive power 1−p gives
\[
 \frac{g_R^p}{V}\sum_{a,b}w_aw_bG_{ab}^{1-p}
 \le C_p\frac{g_R}{V}\sum_{a,b}w_aw_b
       e^{C_p|a-b|_1/R}\le C_p.
\]
The last sum is O_p(R⁶), and g_R/V≈R^{-6}. For 0<p<1, concavity applied to Y_R^{-1} gives the upper bound. The independent-marginal upper bound follows directly from IF6 and ρ(a)≤CR^{-3}w_a; IF8 then supplies Q's bound. Constants depend on p and the one H constant, and there is no p→∞ uniformity.

For the reciprocal lower bounds, take two fixed source-scale boxes separated in the sup norm by more than R, within a fixed bounded macroscopic region. Gaussian weights are bounded below there, IF6 gives G≥cg_R, and the number of ordered pairs is of order R⁶. Their π mass is therefore bounded below, while IF-H gives Y_R≤A on the same event. This proves all fixed-p lower bounds, including 0<p<1. A fixed pair of sites covers bounded scale intervals with constants adjusted, as stated. The ν lower bound follows from ν≥π/c. This validates the two-sided normalized negative-moment statement and the explicit factor g_R^{-p} for unnormalized inverse correlations.

For positive p, the π density produces the power p+1 in the shell integral:
\[
 E_\pi Y_R^p
 \le CR^{-3}\sum_z e^{-|z|^2/(4R^2)}
                  [G(z)/g_R]^{p+1}.
\]
The inner H bound has exponent 3(p+1)/2. Its three-dimensional sum is O(R³) precisely when p<1; the origin is included. Outside the reference cube the ratio is bounded and the Gaussian sum is again O(R³). The ρ⊗ρ calculation has power p instead, and is valid up to p<2. Combining with IF8 proves IF16 in its stated p<1 range. At p=1 the π calculation only gives a logarithm; it does not prove a uniform endpoint moment. Consequently the lower-tail and fractional upper-tail statements at the end of Section 5 have exactly their advertised scope.

## 5. IF17–19: the first positive moment and GO/HG

GO7 provides fixed-factor doubling of the actual finite spatial bubble. The lower bound in IF17 comes from the radius-R ball. On the j-th dyadic outer shell, the Gaussian factor is at most exp(−4^j/4), while iterating bubble doubling costs at most C_B^{j+1}. Their product is summable. Thus Gaussian-weighted G² mass is comparable to B(R), uniformly over all real R≥1.

Using the full autocorrelation and V≈R³λ gives
\[
 E_\pi Y_R\asymp R^3B(R)/\lambda^2.
\]
For the independent marginal, the exact identity Σ_ab w_aw_bG_ab=V gives
\[
 E_{\rho\otimes\rho}Y_R
 \le C\,\frac{V}{R^6g_R}\le C.
\]
Cauchy–Schwarz and IF14 give EπY_R≥1/EπY_R^{-1}≥c, so the additive constant in IF8 is absorbable. The ν lower domination and c∈[1,3] then prove all comparisons in IF19. These are all-real statements; the H envelope is not needed here.

GO5 identifies the optimized diagonal coefficient over every finite observer set with λ²/[R³B(2R)]. GO7 compares B(2R) with B(R) and λ with χ(R). Therefore IF19's first positive moment is, within fixed constants, the reciprocal of precisely that coefficient. HG's equivalence concerns uniform positivity at all sufficiently large real scales, equivalently all scales after bounded radii are absorbed. Its relative-growth condition quantifies over every pair 1≤r≤R; it is stronger than a lower estimate at a sparse collection of final radii. IF retains those quantifiers.

In particular IF has not proved that the endpoint moment is uniformly bounded, that the HG condition actually holds, or that H/SQ-only boundedness implies HG. The separate mention of VO is a provenance/interface remark, not a premise for IF19 or for this review's derivation. No independent VO-body review is claimed here.

## 6. IF20–21: what the first query really pays

At a live initial query a≠b, the graph is still the original infinite cubic lattice. Removing any one edge leaves a three-edge plaquette detour between its endpoints. Path GKS gives γ≥t³. For any feasible even source A in the edge-deleted graph, two applications of GKS give
\[
 \gamma\le \frac{g(A\triangle uv)}{g(A)}\le\gamma^{-1}.
\]
This holds for both the nominal and target-shifted finite source sets on that graph. All correlations in the ratios are positive.

The parity odds are t times those ratios. Thus p,q are both at least ε=t⁴/(1+t⁴), and their complements are at least ε as well: the complementary bound t²/(1+t²) is even larger. The Bernoulli KL is at most log(1/ε), since its negative entropy part may be discarded and both reference probabilities are at least ε. The actual entropy secant C(p) is uniformly bounded on that compact interval.

There is no initial target-separating deletion of a nonbridge edge in this undeleted graph. Immediate nominal stop a=b is explicitly assigned D₀=0. The first-query cost is evaluated with the original four marks, unchanged policy and Q law. The second-color kernel is unchanged under the two laws, so the first-color Bernoulli KL is the one-step cost in question.

SFN13 therefore gives E_Q[s₀²D₀]≤C_βδ/c. For θ=p/(p+2),
\[
 2\theta-p(1-\theta)=0,\qquad
 (s_0^2D_0)^\theta(s_0^{-p}D_0)^{1-\theta}=D_0.
\]
Hölder and the just-verified fixed-p inverse moment yield
\[
 E_QD_0\le C_p\,\delta^\theta
                  g_R^{-p(1-\theta)}
           =C_p(\delta/g_R^2)^\theta.
\]
The independent bounded-KL ceiling gives the minimum in IF21. The constants need not be uniform as p increases. The δ=0 case is consistent by positivity; there is no division by δ. This establishes exactly the claimed first-query payment, with its scale loss retained. It does not establish O(δ) uniformly in R or a sum over later queries.

## 7. IF22–23: the cost-biased history law stays unpaid

At every feasible nonbridge prefix, the local s_k is strictly positive and p_k∈(0,1), so f_k=s_k²/C(p_k) is a finite strictly positive number. The nonnegative cost measure J_n is defined using the actual Q prefixes and their actual conditional D_k. The identity does not assume a finite-total-mass bound for this measure, although its f-weighted mass is finite; no integrability assertion is silently added.

SFN13 gives B_n=J_n(f)≤δ/c. If B_n>0, Π_n=fJ_n/B_n is a probability and direct integration gives
\[
 B_n E_{\Pi_n}(1/f)=\int (1/f)f\,dJ_n=J_n(1).
\]
The equality is valid for extended nonnegative values. Since 1/f=C(p_k)/s_k², this is exactly IF23. If B_n=0, positivity of f implies J_n(1)=0, for example by increasing the sets {f≥1/j}; no undefined normalized measure is introduced. Monotone convergence permits increasing the deterministic horizon. This is an exact bookkeeping identity, not a new expectation bound under Π_n.

The failures of the proposed extension are accurately located. IF15 controls undeleted initial s₀ under ν; it gives neither moments of the later s_k under Q nor moments under the cost-biased Π_n. Also the first plaquette detour need not survive previous deletions, so IF20's bounded-KL constant cannot be imposed at every later query. IF6 is an original-lattice lower envelope and cannot repair either deleted-domain issue. No initial-law moment or tail statement is promoted to a response/cost-weighted history bound.

## 8. Limits, attribution and adoption decision

All initial identities involve absolutely convergent source sums of bounded spin products, or ordinary finite-label spin moments. Their original free-box and fixed summable-source passage is inherited from IM and N22. Gaussian tails are explicitly retained in the new summations. The H-only lower envelope is used only where stated; all-real identities and first-moment equivalences stay separate. SFN supplies its actual original-Q weighted payment at each fixed R, after which the finite-query Hölder argument applies. These steps do not interchange an unproved scale-uniform history limit.

The proof mechanisms, original priors, covariance bounds, common-stop likelihood, entropy secants, diagonal optimization and growth equivalence retain the exact IM/N22/SFN/GO/HG attributions. The new IF deductions are the normalized initial feasibility moments, the endpoint interpretation and the restricted first-query consequence. Equal unit status is respected. No previous review, author's independent check or metadata match is counted as an extra vote for this candidate.

| Requested review point | Finding |
|---|---|
| Q versus conditioned separation; π,ρ,ν and c | PASS; Section 2 |
| Full Gaussian sum, IR powers, diagonals and all-real/H distinction | PASS; Section 3 |
| Negative moments, fractional positive moments and endpoint | PASS; Sections 4–5 |
| Exact GO/HG interface and all-pairs growth quantifiers | PASS; Section 5 |
| Initial plaquette odds, original first query and δ/g_R² exponent | PASS; Section 6 |
| Cost-biased history probability, zero/extended cases and limits | PASS; Section 7 |

The final adopted v2 requires zero further corrections. One display-only v1 correction is retained as a separate exact mapping; there was no mathematical correction. Reviewer mathematical programs, symbolic checkers, graph/numerical scans and test replays all number zero. The old SFN fixture and its author's/reviewer's runs were not replayed or counted here. Metadata verification is recorded separately.

The verdict is limited to IF as written. It does not settle the later inverse-weight/odds account, positive critical deficit or the continuum/conformal requirements. All v1, v2 and source bytes remain unchanged by this reviewer; only the new review packet is written.
