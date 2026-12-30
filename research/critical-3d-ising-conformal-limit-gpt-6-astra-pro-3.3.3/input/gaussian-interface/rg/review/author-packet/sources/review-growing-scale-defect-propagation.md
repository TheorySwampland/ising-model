# Complete nonauthor review of growing physical-scale defect and cubic-response windows

Ising 3.3.5, batch 22. Review date: 2026-10-08 UTC. Reviewer: **capacity_frontier22**. Authors: **response_frontier22 and root**.

**Disposition: PASS, with no required mathematical correction.** This review is bound to the complete frozen author version 2 of [growing-scale-defect-propagation.md](growing-scale-defect-propagation.md), with the following exact identity:

| Field | Reviewed object |
|---|---|
| UTF-8 bytes / literal LF | 40,715 / 1,018 |
| SHA256 | `45f1206c384a526d29ca36b25b23be9799b6f3da8bc97fb89f28d0ce3fdb8814` |
| Git blob SHA1 | `4e50b2a2418e11e5469f9fcc0b0396da0227aafa` |
| Exact final read | LF1–350, LF351–700, LF701–1018; complete mathematical body and source record |
| Independent final snapshot | `batch22-capacity-gw-v2-final-read.md`, byte-identical to the author freeze |

The complete exact final body was read after checking equality to `batch22-response-growing-scale-v2.freeze.md`. An earlier full reading of author version 1 covered 21,674 bytes / 606 LF, SHA256 `b863c098c1c60d2226630e775c7b30221cee4960795d5e8a83dd5373939dd8ea`, Git blob `ed8477209e1033766b2e69136e59c7f8cb43f3d5`; that retired version was not accepted as the final subject. I then read the complete working version 2, preserved as `batch22-capacity-gw-v2-read1.md`, 36,868 bytes / 972 LF, SHA256 `f121f3cac676a41f6b0a8e6354dfe300ad205e6ada8e8f7083d6644360ed84aa`, Git blob `b137294584876f36298b45cd8bf23cea519bdd87`. Its mathematical body agrees with the final version. The final changes were the initial “spin expectations” clarification and the completed Section 8 contribution/source record, all read in the final complete pass.

The accepted mathematical content is the original-state forward Binder comparison with constant 64, the critical backward power seven, the analogous positive five-position comparison for the existing cubic energy with backward power eight, and the resulting uniform upper collapse of actual nonlinear prediction on the stated growing real-scale neighborhoods. The simultaneous artificial example disproves only the specified scalar record-gap inference. A positive Binder amplitude, arbitrary-mesh SQ coverage, and the full conformal-limit target remain open.

## 1. Role, complete coverage and direct-source reading

This is a **nonauthor, nonblind** review. I received summaries of the forward window, the critical backward refinement, and the later J3/FD consequence. I did not propose or write these deductions, revise the author proof, or contribute its constructed example. Root supplied substantive critical-growth and response-interface contributions and is a coauthor. Neither coauthor's checking is counted as this independent review.

My separate capacity investigation ended with a Harnack limitation on a deterministic energy proxy. That calculation is not a premise of this manuscript. Its exploratory finite-current programs are separately recorded and supply no evidence for this review.

The final review covers GW1–GW30, the additional GW4a–GW4c formulas, GWJ1–GWJ10, and all unnumbered estimates, source/limit qualifications, degeneracies and attribution paragraphs. In particular I independently reconstructed the constants and normalization powers, rather than treating the accepted ancestor reviews as substitutes for the new proof.

The following complete source bodies were actually read. All previously published rows are at main `a6b635ee3226ae73f2ccac7c27933a2dcabcc96a`; the two FD rows are the new frozen accepted batch-22 objects. The exact SHA256 values and local copies are additionally preserved in `batch22-capacity-gw-review-source-ledger.json`.

| Input | UTF-8 bytes / LF | Git blob | Adopted interface |
|---|---:|---|---|
| Peer338 RF main, `work/retained-joint-flow-batch-04.md` | 18,580 / 507 | `b1cade798df838d37a89e3ab54a640f7ae02e3c1` | Positive four-point measure, whole-weight Hölder, source derivative tail argument |
| Peer338 RF complete review | 11,214 / 224 | `533a29d4108891917495279232a7905d4c0e1bcd` | Repeated positions, original reference normalization and fixed-ratio scope |
| Peer337 SD main, `work/scale-density.md` | 15,092 / 358 | `b0354a4e162e9373efef280f10a35c5fbd24708a` | Positive spectral Gaussian calculation, shifted sums, strict-record counting |
| Peer337 SD complete review | 8,518 / 65 | `95a45b2d19e1e59ba26402b8b6fd2397b54253e8` | Exact Gaussian factors and real-scale/record conventions |
| Peer333 CT main, `work/component-containment-and-reflected-hilbert-tails.md` | 20,968 / 243 | `2b6493be12992cd915ec327625fee959b443fab1` | CT2–CT4 all-real critical far-field and original Gaussian normalization |
| Peer333 CT complete review | 32,853 / 296 | `6e9002d5d4fcde6cc5ec0131b3ea6185c7448fc2` | Integer sliding input, real rounding, and separation from SQ |
| [RC main](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/original-component-riesz-capacity.md) | 16,021 / 251 | `f69e616b5f9132d285a33df8bd3cc67958c647dd` | Exact original H-based SQ list and Gaussian source |
| [RC complete review](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-original-component-riesz-capacity.md) | 9,339 / 168 | `0e5e9bbbb8181a5274ac16a090f65953da14a21d` | Same-list quantifiers and final published identity |
| [SPC main](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/single-positive-component-capacity.md) | 23,400 / 329 | `950e634ffc6b50741c7e857a4304aa2934ba6e39` | Previously proved same-SQ Binder floor |
| [SPC complete review](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-single-positive-component-capacity.md) | 18,696 / 206 | `2a82acb27ab4322071d092b1aa7a6a6d9e68afd0` | All-real versus SQ scopes and optimized floor |
| [PE main](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/posterior-cubic-energy.md) | 18,837 / 283 | `1839577089baefe3086f2005038ed7e530201b0d` | Existing ordered J3 definition and same-SQ upper estimate |
| [PE complete review](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/posterior-cubic-energy-review.md) | 21,604 / 264 | `5e69029cbc45b7341a44db0c937aa895d6038957` | Cubic normalization and stronger two-sided/estimator scope |
| [FD main](finite-strength-deletion-energy.md) | 16,779 / 273 | `8f3f6ab6b46b35a64af11e5e6fbd081345caed0f` | Actual complete-record all-real upper bound and finite four-point interface |
| [FD complete review](review-finite-strength-deletion-energy.md) | 17,647 / 197 | `834f036b6f95953ffa7b67fc8861ce03a9e1498e` | Exact one-sided result, accepted source and two-stage limit |

RF's later grid law and SD's heat-bath law are not transferred into a current or Gaussian posterior law here. CT's component and plane portions were read, but only CT2–CT4 are needed for the new growth estimate. The TE, DE, IB, ADC, MMS and current-construction ancestors retain their existing reviewed source chains; I do not claim to have freshly read every ancestor or primary paper. PE's full proof and review supply the already established TE upper bound in the exact normalization used here. No old checker was read or executed for this review. The author's other peer intake is recorded as the author's intake and is not inherited as mine.

## 2. Original full source and the two all-ratio growth estimates

At each fixed real radius the source is summable, the spin sum is bounded, and every fixed Gaussian coefficient derivative has a summable envelope. Fixed finite source moments pass through the prescribed free spin limit, after which the fixed summable source is restored. This is sufficient for the cumulants and all positive sums in GW3 and GWJ2. No nonlocal current event is passed using only cylinder convergence.

The four-point sign includes all repeated physical positions. The diagonal origin contributes two to K, while Cauchy–Schwarz gives `E X^4 >= V^2`. Consequently `0 < delta_R <= 1` at every finite radius. This is the original Binder convention, with denominator `2 V_R^2`.

For GW4, the positive covariance spectral measure need not have a density or summable covariance. Gaussian summability justifies its termwise integration. With the stated Fourier convention,

\[
 \widehat w_R(k)=(\sqrt{2\pi}R)^3
 \sum_{m\in\mathbb Z^3}e^{-R^2|k+2\pi m|^2/2}>0.
\]

Removing the prefactor leaves a decreasing function of R term by term. Thus `hat w_(bR) <= b^3 hat w_R`. Integration gives the response bound with power three, while squaring before integration gives the variance bound with power six. The separate lower bounds use `G >= 0`. This establishes the exact constant-one inequalities for every R>0 and b>=1, in the homogeneous original state only.

Each fixed source derivative is bounded by a constant times `w_(sqrt2 R)`. Covariance Cauchy–Schwarz and GW4 therefore bound every fixed derivative of V by `C_j V`; differentiating the reciprocal recursively gives GW5. The constants depend on the fixed derivative order, not on the radius or an observer dimension.

The critical improvement in GW4b is a separate input-dependent step. CT3 applies at the original base r, outside its ball. The inner unweighted susceptibility is at most `e^(3/2) lambda_r`. On the shell of sup-norm n, the stated `24 n^2+2` count and the factor `1/(1+n)` leave at most `26(n+1)`. Both Gaussian shell sums are bounded exactly as stated by `6s^2`, s=br>=1. Hence

\[
 \lambda_{br}\le(e^{3/2}+156C_{\rm SL})b^2\lambda_r.
\]

In the convolution formula, the shifted Gaussian sum contributes between `e^(-3) r^3` and `(2+sqrt(pi))^3 r^3`. Its other Gaussian is `w_(sqrt2 r)`, so the upper response comparison costs `2^(3/2)`. Therefore GW4c and

\[
 C_5=2^{3/2}e^3(2+\sqrt\pi)^3 C_\lambda
\]

are correct. All constants are independent of b. The power five follows from CT's actual critical sliding theorem, with r>=R0; it is not inferred from a selected SQ near-field estimate or an assumed critical power law.

## 3. Forward interpolation and all fixed source derivatives

Solving the inverse-square interpolation equation with outer endpoint `kappa b R` gives exactly

\[
 \theta=\frac{\kappa^2-1}{\kappa^2b^2-1}.
\]

For b>1 it lies in (0,1). Hölder acts on the entire four-position Gaussian weight under one fixed positive measure. Both endpoint defects are measured against the target variance `V_(bR)`: the small endpoint costs `2 delta_R V_(bR)^2`, and the large endpoint costs `2 kappa^12 V_(bR)^2`. Dividing after interpolation yields GW6. At b=1, theta=1 and the sharp expression is equality. Taking kappa=sqrt2 gives the uniform constant 64 in GW7.

For b<=b_n with `b_n^2=o(L_n)`, the exponent `L_n/(2b^2-1)` tends uniformly to infinity. The explicit choice `b_n=sqrt(L_n/log L_n)` gives an exponent at least `(log L_n)/2`, hence the printed `64 L_n^(-1/2)` bound. These are genuinely growing ratios; no b-dependent constant has been hidden.

The auxiliary four-point probability has `E exp(T/2)=K_(sqrt2 R)/K_R <= 64/delta_R`. Markov followed by splitting the moment integral at `2 log(64/delta_R)` gives logarithmic moments of every fixed order. A logarithmic Gaussian derivative is a polynomial in T of that order times the same weight. Leibniz with GW5 proves GW9. Since `z[1+log(C/z)]^j -> 0` as z decreases to zero, each prescribed fixed derivative vanishes uniformly wherever the scalar defect does. This is a source-parameter assertion in a fixed spin law, not a thermal derivative or a comparison of posterior kernels.

## 4. Centering and the backward exponent seven

For four positions the exact square completion is

\[
 \sum_i|a+y_i|^2=4|a+\bar y|^2+Q(y),\qquad
 Q(y)\ge\tfrac14\sum_{i=2}^4|y_i|^2.
\]

The lower bound follows from `|sum y_i|^2 <= 3 sum |y_i|^2`. It makes the relative-position transform finite; nonnegativity makes that transform nondecreasing. Translation invariance, including at repeated positions, permits the remaining center sum. The uniform shifted bounds with s=R/sqrt2 give GW12 with the displayed constants and ratio `H0=e^3(2+sqrt(pi))^3`.

Thus `K_r <= H0 (r/R)^3 K_R`. The relative coordinates have not been discarded; their positive transform was compared monotonically. The extracted translation volume is three-dimensional. Combining it with `V_R^2/V_r^2 <= C5^2 (R/r)^10` gives

\[
 \delta_r\le H_0 C_5^2 (R/r)^7\delta_R.
\]

R0>=2 covers the shifted-sum threshold. Without CT, replacing power ten by twelve gives the separately stated general power nine for r>=sqrt2. Both versions are consistent; the critical refinement is explicitly attributed.

## 5. Actual selected-set gaps and the transported existing floor

GW15 follows directly by taking logarithms of the backward bound and the forward power. If the proposed scale alternates sides, the conditions must hold on each infinite side-subsequence as written. The set is fixed before the branch is considered, and a selected-scale asymptotic still requires the selected radii to diverge.

The interval GW16 contains the anchor for all sufficiently large n. On its lower half, `7 log(R_n/s) <= L_n-omega_n`; on its upper half, `theta >= omega_n/(2L_n)`. These give exactly GW17. Clipping at R0 reduces the maximum allowed backward gap. The formula does not establish that any specified SQ point lies in the interval.

If selected radii have a fixed positive defect epsilon, rearranging the two upper comparisons gives GW18 and GW19 with the displayed signs and denominators. A bounded multiplicative-gap premise would suffice; positive lower logarithmic density alone does not supply that premise.

Finally, the old SPC floor at a preceding original SQ radius s gives `delta_s <= C7 (R/s)^7 delta_R` and hence GW20. This preserves the same fixed H/quasirecord list and its constants. It is an all-real bound expressed in an actual earlier selected scale, with the gap loss present. No capacity law, source prior or occupation field is transported by this scalar rearrangement.

## 6. Existing cubic energy, five positions and the true output consequence

GWJ1 agrees with PE2 and FD14 after substituting the original bulk rate `q=w/lambda`. Expanding the square produces five source-weight factors and the coefficient

\[
 W(a,i,j,k)W(b,i,j,k)\ge0.
\]

Both factors refer to the same original spin state. The positions a,b are summed deterministic labels, not a newly sampled replica. The product is translation invariant, and fixed-radius Gaussian summability pays every exchange and every coincidence. This verifies the single positive five-position measure in GWJ2.

The direct `J3<=2/3` reconstruction is valid. The all-label four-point minimum bounds `U_X` by twice each of `F_i G_jk`, `F_j G_ik`, `F_k G_ij`. The squared minimum is bounded by the average of the three pair products. Their full ordered sums are equal by relabeling and each is

\[
 \Phi_3=F^{\mathsf T}D_qGD_qGD_qF=w^{\mathsf T}(GD_q)^3F.
\]

Since F<=lambda, the positive operator `T=GD_q` satisfies TF<=F; iteration gives `Phi3<=w^T F=V`. Thus `P/lambda^3<=4V`, with the exact six in J3's definition, and `j=(3/2)J3<=1`. Strict positivity follows from `U_X(0,0,0)=2lambda`, so logarithms of j used in propagation are defined. This argument is all-real and needs no SQ choice.

The normalizer `mathcal D=lambda^3 V` grows by at most kappa^15 under the exact Fourier estimates. Repeating the target-normalizer argument for five positions therefore gives GWJ3 and the constant `2^(15/2)`. Using the Binder exponent twelve here would omit three powers from the normalizer growth; the manuscript uses the correct power fifteen.

For the backward comparison, `Q5 >= (1/5) sum_(2..5)|y_l|^2`, and the center sum has parameter `R sqrt(2/5)`. Its upper/lower constant ratio is again H0. Consequently `P_r <= H0 (r/R)^3 P_R`. The critical normalizer ratio has power `3*2+5=11`; subtracting the three translation powers gives eight, exactly GWJ5. The stipulated R0>=2 covers sqrt(5/2). The stated power twelve without CT is likewise `15-3`.

The starting SQ hypothesis enters only through the already reviewed bound `J3(s_n)<=C_TE delta_(s_n)^(2/3)`. The same fixed quasirecord constant and H-based list are retained. Defining A>=1 pays its constant before interpolation. Backward propagation then requires `(2/3)L_n-8 log(s_n/r_n)->infinity`, equivalently `L_n-12 log(s_n/r_n)->infinity`; forward propagation has the stated inverse-square condition.

On GWJ7's entire lower half the exponent is at least `2 omega_n/3`. On the upper half theta is at least `omega_n/(2L_n)`, giving exponent at least `omega_n/3`, while `A^theta<=A`. Multiplication by `2/3` restores J3 from j and gives every coefficient in GWJ8. Clipping at R0 again improves the estimate.

The imported FD theorem applies to the actual full single-replica Gaussian output at each radius with that radius's original w, lambda and V. It supplies `0<=N/(t^3 V)<=J3+2t` for every t>0. Its accepted proof has already eliminated current and deletion likelihood quantities before the free-volume and full-observer limits. Taking the supremum over r in the interval and `0<t<=tau_n` costs at most `sup J3+2tau_n`, proving GWJ10. The supremum is over numerical energies of the correctly defined experiments and does not require coupling their outputs across radii.

The conclusion is an upper collapse for every vanishing strength schedule. It does not prove a matching lower approximation, construct an all-real cubic estimator, extend the erasure energy comparison, or cover arbitrary real meshes without a gap premise. These distinctions from PE and TE are necessary and are preserved.

## 7. The simultaneous scalar example

The piecewise function in GW21 is continuous at 2T_n and 3T_n=T_(n+1). Its slopes are 2 and 0 on the repeated blocks, and 1 on the initial half-line. It satisfies t<=u0(t)<=2t for t>=0. Convolution with the even compact smooth probability preserves the lower affine bound, the upper bound away from zero, and the derivative range [0,2]; near zero the function remains exactly t. Every higher derivative is bounded by a fixed derivative norm of the smoothing kernel times the bounded first derivative of u0. The printed exact plateau follows from its support radius 1/10.

Consequently the common functions Xi,V,D satisfy all of GW23, including every ratio for R>0 and the two-sided powers for R>=1. In particular `Xi(R)/R^2` is nonincreasing, so the scalar sliding comparison holds with constant one. The reciprocal normalization jets are bounded. The relation `V=R^3 Xi` uses this same Xi throughout.

For the strict records, h0=0 and `M_J>=(1-eta)J`. A record raises the running maximum by at most 2-eta. Counting complete half-open dyadic intervals therefore gives lower logarithmic density `(1-eta)/(2-eta)`. The subscale ratio follows using k=floor(log2 r), the past comparison at k+1, and the two interval rounding factors. When k=j, monotonicity suffices. This is the record set of the same normalizer, not an independently chosen dense set.

The fixed measure in GW25 is positive. Near zero its density is of order `v^(3/2) dv`; at infinity it is bounded by a fixed polynomial. Every positive inverse-scale Laplace integral and every fixed derivative is finite. Adding the mass-two atom gives F, while multiplying by `R^3=a^(-3/2)` preserves positive Laplace structure through convolution of positive measures. The exact centered factorization `K=R^3F` is retained.

The normalizer ratios give the powers `z^(3/2)` below one and `z^(7/2)` above one. Including `dv/v` gives the exponents 1/2 and 5/2 in GW26. The stated c_* and D(R)>=R^5 imply `0<d<=1` for R>=2. The exponential-moment ratio is at most `2^(7/2)/d`; the same tail integration and reciprocal-jet argument prove GW27. No derivative of the discontinuous mask p is taken. The one-sided bound `d'>=-7d` and both propagated-window estimates follow with the original scalar normalizers.

The spacing argument correctly excludes record intervals from `[2T_n+1/10+2log2,3T_n-1/10)`. The unit-neighborhood of each masked interval is strictly inside that exclusion because `1/10+2log2<3`. Hence at every sufficiently large record radius, p is one on the fixed log-neighborhood used in the integral. The ratio lower bound on `z in [e^(-2),e^2]` gives the uniform positive constant in GW28.

At the bad points `log R_n=5T_n/2`, u=3T_n and `D(R_n)=exp(27T_n/2)`. The mask removes `-T_n/2+4<h<T_n/2-4`. The past integral is bounded by `c_*/3 exp[-3(T_n/2-4)]`; the future substitution z=exp(2h) leaves `exp(-z)z^(5/2)` and yields the printed superexponential upper tail. The atom contributes `exp(-27T_n/2)`. Conversely, on source log positions `[2T_n+1,2T_n+2]`, the mask is one, both positions are on the same plateau, and the D ratio is exactly exp(3h). This gives the matching lower bound of order `exp(-3T_n/2)`. Therefore GW30 is correct.

Every record radius is at log-distance at least `T_n/2-O(1)` from the bad point. The backward sufficient expression is consequently at most `-2T_n+O(1)`, while the forward sufficient expression tends to zero. The positive density and positive selected-set defect coexist with these gaps and with vanishing defects at the bad points.

This is a valid simultaneous nonimplication for the explicitly listed scalar constraints. It does not realize an Ising covariance, the original H-based SQ set, the five-position J3 tensor, or the FD observation experiment. In particular it is not a witness against every additional deterministic identity forced by an actual Gaussian Ising source. The final manuscript states these boundaries explicitly.

## 8. Disposition, attribution and execution

| Author range | Checked point | Disposition |
|---|---|---|
| GW1–GW5, GW4a–GW4c | Original source, exact Fourier powers, critical sliding constants and jets | PASS |
| GW6–GW9 | Whole-weight interpolation, uniform constant 64, growing ratio and derivative damping | PASS |
| GW10–GW14 | Relative-position coercivity, shifted center sum and critical backward power seven | PASS |
| GW15–GW20 | Fixed selected set, explicit gap costs, interval endpoints and inherited floor | PASS |
| GWJ1–GWJ5 | Exact existing cubic normalization, positive five-position measure, powers fifteen and eight | PASS |
| GWJ6–GWJ10 | Original SQ premise, uniform real-scale neighborhood and accepted FD upper consequence | PASS |
| GW21–GW30 | One common normalizer, sliding power two, record count/ratios, positive transform and matching bad-point tails | PASS within the specified non-Ising scalar scope |
| Limits and contribution record | Fixed-radius spin/source passage, no cross-scale record comparison, coauthors and prior results distinguished | PASS |

RF's positive-measure and derivative method, SD's Gaussian/counting arguments, CT's actual critical input, TE/PE's existing cubic energy estimate, SPC/IB's existing floor, and root's separately reviewed FD result retain their stated credit. The new review is for their composition and the new window/example arguments. It is not an additional review vote for every predecessor.

**Mathematical programs executed for this review: zero.** No current enumeration, old checker, simulation, Gaussian quadrature or fitted critical parameter was used. Python via uv was used only for exact snapshot, byte/LF/hash and source-identity work. The separately recorded capacity-screen runs are not GW verification. Only the assigned review path and scratch files were written; the author manuscript, navigation, peer units and remote repository were not changed.

**Final acceptance:** the exact frozen version identified above is accepted within every scope stated in this review, without a requested correction. The review remains attached to those bytes; substantive changes require their own review. The original fixed-power, full-real-mesh, non-Gaussian, OS and Möbius conjunction remains unresolved. In particular the manuscript supplies neither a positive native/cubic amplitude nor an actual SQ gap estimate. Its newly established conclusions are the quantitative original-state propagation and the conditional neighborhood response bound, together with the precisely delimited scalar failure of a density-only gap inference.
