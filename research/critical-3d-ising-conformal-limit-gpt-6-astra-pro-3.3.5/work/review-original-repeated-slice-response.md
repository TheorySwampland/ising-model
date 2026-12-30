# Complete independent review of the original Gaussian repeated-slice response

**Unit:** Ising 3.3.5. **Reviewer:** /root/complex_strip_review. **Date:** 2026-10-09 UTC. **Reviewed main:** [Gaussian summation of a repeated-index slice and an original response bound](original-repeated-slice-response.md), development manuscript 33. Natural publication numbering is assigned separately; this is not a new unit.

## 1. Decision, exact body and independence

**PASS — complete independent mathematical review of SL1–SL33 and all unnumbered claims and proofs in the exact frozen manuscript. No mathematical revision is required.** The principal lower bound and the original-model response consequences SL1–SL26 are unconditional within their stated model and strength ranges. The finite even-Taylor inequalities SL27–SL29 are separately valid. SL32–SL33 have the explicitly stated conditional status concerning the additional complete-observation budget passage.

The reviewer did not contribute to the construction, candidate inequalities or author manuscript of SL. Root and complex_strip_author are substantive authors. This record adds **one complete nonauthor SL review vote**. The same reviewer previously completed a separate full review of CS32; that prior review is an input check, not this SL review and not an additional CS vote. The partial slice audit is a conditional local check and does not count as a complete SL review.

| Frozen item | Bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| SL main | 25591 / 407 | 05b673c1646d7d1944af694dbfd9c28226a16154d9c955c9fc3aeec668115064 | b64592d41deb06ef33932fd578b8cf0b0493f7bd |
| Author source | 20330 / 343 | 341f8828603235d006faeeb5e5d51cb7cc5b595f60828e639d0a4849dc4294fc | 8cfc1c9459ed92eebca5e23712cd5284042dc7a0 |
| Author freeze | 3569 / 65 | fafa26b564c8b88ff33788d9549ac48799899e882aed385039edde44d51592be | 50f81962ac600184323aaa8d258a4d190df947a1 |

The main was completely read in LF 1–220 and 221–407; the author source and freeze were also completely read. None of those displays was truncated. The complete main is the stated 407-LF version. No proposed later CM cutoff corollary outside this frozen body is included in this vote.

The original problem remains **OPEN**. The present manuscript proves a scale-dependent lower bound for an existing lattice fourth-square energy and an explicit sufficient shrinking-strength regime for its existing response approximation. It does not prove a positive limiting non-Gaussian amplitude or the original conformal scaling-limit conjunction.

## 2. Exact adopted inputs and actual reading

The ten own-unit inputs were freshly fetched in full at immutable commit
[0e618aac9bc9d9567b46f627d9ea60d309b55c55](https://github.com/TheorySwampland/ising-model/tree/0e618aac9bc9d9567b46f627d9ea60d309b55c55/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5).
Every complete remote body equaled its corresponding complete local body. This exact-byte verification is distinct from the mathematical reading ranges below.

| Input | Fresh mathematical reading in this SL review | Adopted scope |
|---|---|---|
| [Original problem](../input/problem.md) | All LF 1–19 | Prescribed critical free state and the original full target. |
| [NL main](three-pin-native-link.md) | LF 1–132 | NL6's already explicit repeated-label identity and its sign convention. |
| [NL review](three-pin-native-link-review.md) | LF 72–112 | Prior repeated-label and zero-channel discussion, not a new full NL review. |
| [RC main](original-component-riesz-capacity.md) | LF 1–115 | RC5's adoption of the original-state Gaussian comparison; broader SQ/capacity conclusions are not used. |
| [RC review](review-original-component-riesz-capacity.md) | LF 40–92 | The scope of the Gaussian comparison after recovery of the original infinite state. |
| [CM](complete-moving-posterior-budget.md) | All LF 1–320, in two bounded segments | Original source, complete observation objects and passages, old CM22 lower bound and CM25 Gaussian source-sum bound. This is not a new full CM review vote. |
| [CV](cubic-variance-cancellation.md) | LF 253–447 | CV22–CV25, the complete-record cubic construction CV27, and the original-state passage. CV LF 1–120 were read in the earlier CS review, not newly in this range. |
| [FD](finite-strength-deletion-energy.md) | LF 210–273 | FD21 upper response and FD22–FD23 original all-real Gaussian calibration and passage. |
| [PM/PP](posterior-martingale-budget.md) | LF 664–806 | PP5–PP6 and their finite/original complete-observation conversion, used only in the conditional comparison. No new full review of its analytic primary sources is claimed. |
| [SW](posterior-weighted-star-budget.md) | LF 130–195 | Overlap only: SW15's repeated entries and SW16's finite-star collision counting. No star budget is a premise. |

The peer SR main was independently fetched at
[48a729d15f7fff5f7a7746963349c7dfac334e9e](https://github.com/TheorySwampland/ising-model/blob/48a729d15f7fff5f7a7746963349c7dfac334e9e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/shared-root-source-splitting-batch17.md).
It equaled the 29883-B / 420-LF local cache, SHA256 db9a07e1f6e3d3ab315bde2100a121cdaacab01d67bc2aca8e9fd01481ab246d, blob 4ea05ef25c6de8851f465e191bbe4da0d314fa91. The reviewer freshly read LF 1–18 and 225–313, including complete Section 6. The exact adopted labels are **SR20** for the cosh comparison and **SR21** for the positive-radius Gaussian comparison. SR states these comparisons for every positive real radius. Its later mass windows and earlier current-law results are not premises, and its complete main or review has not been newly reviewed here.

The separate CS input remains exactly its previously reviewed 22708-B / 376-LF frozen main, SHA256 af6be114f0b5f1fb2401c7fe914737f3223253f4d3378cf1e45062612b54424b, blob ff136a0a577de9481053fc67fe3b29cbef1c0608. For SL, the reviewer additionally reread CS LF 180–225 and 260–334, covering CS17 and the relevant source-minimum, effective-coordinate and norm arguments. Its main, source, freeze and prior complete review identities were rechecked unchanged. CS is not an input to SL1–SL26.

The 65-LF partial slice audit was read only after the reviewer had independently reconstructed the SL main calculation, the CV consequence and the even-Taylor comparison. Its supplied old-input premises and exclusion of the final appendix review remain explicit. No result is accepted because of a unit's number or status; the displayed proof, hypotheses and exact source determine the use.

## 3. Original state and Gaussian comparisons: SL1–SL2 and SL7–SL11

The specified state is the free-boundary limit in the original problem. Every finite zero-field free measure has spin-flip symmetry, which passes to its finite marginals. Hence the chosen state has zero odd spin moments, and the summable source \(X\) has zero mean. This requires no theorem asserting uniqueness of the critical Gibbs state or zero spontaneous magnetization in an extremal state. Replacing the specified free state by an arbitrary zero-external-field extremal state would not justify this step.

Translation invariance is retained from the canonical infinite free state. The free finite-volume ferromagnetic comparisons identify its local limits independently of the exhausting boxes; translated exhaustions give the same correlations. In particular \(G(z)=G(-z)\), \(0\le G\le1\), and \(G(0)=1\). Positive definiteness of \(G\) is a covariance property and does not require clustering or removal of a spectral atom.

The original problem supplies the prescribed state and full scaling-limit target. The specific Gaussian research source and rate calibration in SL1 are the unchanged ones of CM1, FD22 and CV26; no additional Gaussian-only restriction is being inferred from the original problem's quantifier over Schwartz tests.

At fixed \(R\), \(W<\infty\), so \(X\) is an absolutely and uniformly convergent spin series with \(|X|\le W\). This justifies exchanges with expectations and cumulants. The origin term and \(G\le1\) give \(1\le\lambda\le W\); nonnegativity gives \(V\ge\sum_iw_i^2>0\).

For the lower comparison, substitute \(z=i-x\) into \(F_i=\sum_xw_xG(i-x)\). The exact Gaussian product is
\[
 w_{i-z}=w_iw_z e^{i\cdot z/R^2}.
\]
The symbol \(i\) here is a lattice coordinate. Pairing \(z\) with \(-z\) in the complete absolutely convergent sum gives the cosh expression in SL7 and hence \(F_i\ge\lambda w_i\). For fixed \(i\), the additional real linear exponential is still summable against the Gaussian. This is the previously proved SR20/RC5 mechanism, not a new lower-potential theorem.

The upper comparison \(F_i\le\lambda\) is the all-real FD Gaussian interface. Its mechanism also verifies that no hidden infrared or atom assumption is used: write the positive-definite \(G\) using its finite positive spectral measure, and use the nonnegative lattice-Gaussian Fourier transform. The convolution at \(i\) is the real integral of \(\cos(i\cdot\theta)\widehat w_R(\theta)\), bounded above by its value at zero. Absolute summability of \(w_R\) justifies the interchange. A possible zero-frequency atom is allowed. Multiplying \(F_i\le\lambda\) by \(w_i\) and summing gives \(V\le\lambda W\).

The Poisson formula displayed in SL8 is correct in dimension three. For \(0<r\le R\), dividing the formula by \(r^3\) leaves a sum whose each exponential is at least the corresponding exponential at \(R\). Therefore \(W_1(r)\ge(r/R)^3W_1(R)\). Taking \(r=R/\sqrt p\) gives \(W_p\ge p^{-3/2}W\) for \(p\ge1\). This use of SR21 is legitimate even if \(R/\sqrt5<1\): the input and the directly displayed Gaussian formula have all-positive-radius scope.

The one-dimensional decreasing-integrand comparison gives
\[
 \sum_{n\in\mathbb Z}e^{-n^2/(2R^2)}
 \le1+\sqrt{2\pi}R.
\]
The three coordinate factors give SL10, and \(R\ge1\) gives its stated \(C_1R^3\) form. This is the previously recorded CM25 estimate. No power law for \(\lambda_R\) or \(G\) enters these arguments.

The original calibration also supplies the hypotheses needed later for CV. Since \(q_i=w_i/\lambda\), \(q_iF_i\le w_i\). On each observation restriction, the Schur test with vector \(\sqrt w\) uses
\[
 \sum_j\sqrt{q_iq_j}G(i-j)\sqrt{w_j}
 \le \sqrt{w_i}\,F_i/\lambda\le\sqrt{w_i}.
\]
Thus the covariance-operator norm is at most one. Genuine free spin boxes satisfy the corresponding upper comparison by their covariance domination by \(G\), with the same original \(\lambda\). The lower cosh comparison is used only after recovering the translation-invariant state.

## 4. Ordered repeated slice and full summation: SL3–SL6 and SL12–SL16

SL3 retains every ordered physical occurrence. The complete sum is finite already from the coarse estimate \(|\kappa_4(X,\sigma_i,\sigma_j,\sigma_k)|\le4W\) and \(\sum_iq_i=W/\lambda<\infty\). This finite bound suffices for the later ratios; the sharper old \(J\le2/3\) is not needed for the lower estimate.

Using zero means and \(\sigma_i^2=1\), the fourth moment-cumulant formula gives
\[
 \kappa_4(X,\sigma_i,\sigma_i,\sigma_k)
 =F_k-2F_iG(i-k)-F_k=-2F_iG(i-k).
\]
This includes \(k=i\) exactly. It agrees with the explicitly credited NL6 identity after its sign convention \(U_X=-\kappa_4\) is accounted for. SW15 also contains the corresponding specialized finite-star entries; none of those identities is new to SL.

The map \((i,k)\mapsto(i,i,k)\) is injective into the ordered tensor coordinates. Retaining it gives coefficient four after squaring the cumulant, with no factor three. The completely repeated coordinate is included once. SW16's factor three counts all three positions of the distinct occurrence in a different, complete collision decomposition; it must not be inserted into the one-slice argument here.

The weight calculation is
\[
 q_i^2q_k F_i^2
 =\lambda^{-3}w_i^2w_kF_i^2
 \ge\lambda^{-1}w_i^4w_k.
\]
This verifies SL13's powers and coefficient. Keeping just \(k=i\) gives \(4\lambda^{-1}\sum_{i\in I}w_i^5\), and division by the original \(6V\) proves SL6 for every finite \(I\).

For the complete slice, \(k=i+z\) is a bijective change of lattice variables, with no lattice shift by a noninteger center. Directly,
\[
 w_i^4w_{i+z}
 =w_z w_i^5 e^{-i\cdot z/R^2}.
\]
Reflecting \(i\) to \(-i\) in the entire sum gives SL14's cosh expression. Each fixed-\(z\) sum is absolutely convergent, and its lower bound is \(w_zW_5\). This symmetry belongs to the complete sum, not to an arbitrary restricted set of \(i,k\).

All the terms used in the change of variables and retained-slice comparison are nonnegative. Tonelli therefore gives
\[
 \mathcal T_0
 \ge\frac4\lambda\sum_zG(z)^2\sum_iw_i^4w_{i+z}
 \ge\frac{4W_5}{\lambda}\mathcal B_R.
\]
This proves SL4/SL15 with the same full-source variance as the original definition.

The \(z=0\) term gives \(\mathcal B_R\ge1\). Weighted Cauchy–Schwarz gives \(\lambda^2\le W\mathcal B_R\). Consequently
\[
 J\ge\frac{2W_5\mathcal B_R}{3\lambda V}
 \ge\frac{2W_5}{3W}\max(\lambda^{-2},W^{-1})
 =\frac{2W_5}{3W\,\min(\lambda^2,W)}.
\]
Using \(W_5/W\ge5^{-3/2}\) proves every part of SL5. In particular, the minimum in the denominator is in the correct direction. Since \(a_R=\min(\lambda^2,W)\le W\le C_1R^3\), SL11 follows. All denominators are strictly positive; no zero-correlation channel has been divided out.

The new combination is the full Gaussian summation of an old repeated-label slice, including the additional \(\mathcal B_R\) factor. The old single-origin lower bound and the complete diagonal are correctly distinguished. These microscopic coincidences give a scale-dependent lower bound for the existing \(J\); they do not themselves identify the separated continuum four-point witness required in the original problem.

## 5. Finite windows, tails and complete observation

For a nonempty finite \(I\), \(w_i>0\) gives \(W_{5,I}>0\) and hence \(J_I>0\). The source \(X\), \(F_i\), \(\lambda\) and \(V\) remain those of the complete original source. For the empty set, the tensor and unnormalized observation quantities are zero and no ratio by \(J_I\) is asserted.

SL17 splits each tail Gaussian into two factors with exponent \(5/(4R^2)\). Outside the cube, \(|i|>L\), so the first factor is at most \(e^{-5L^2/(4R^2)}\). Summing the other over the whole lattice gives \(W_{5/2}\le W\). This gives exactly the displayed tail bound without a missing polynomial factor or a coordinate union bound.

When \(L\ge2R\),
\[
 W_{5,I_L}/W\ge5^{-3/2}-e^{-5}=b_*>0.
\]
The proposed strict-positivity check is valid: \(e^5>1+5+25/2>5\sqrt5\). Combining this bound with SL6 and \(V\le\lambda W\) gives \(J_{I_L}\ge2b_*/(3\lambda^2)\). No version of the complete \(\mathcal B_R\) convolution has been inserted into this finite-window estimate, and no comparison of \(J_{I_L}\) with the full \(J\) is claimed.

The energy in SL3 is a monotone sum over fixed original-state tensor entries, so its coordinate exhaustion is unambiguous. If obtained from finite spin systems, the first limit fixes \(R\) and finitely many observation indices and uses the deterministic Gaussian source tail and local free-state convergence. The translation-invariant cosh argument is then valid in that recovered state. It is not imposed on arbitrary free boxes.

The response passage is separately paid in the read CV and CM inputs. At fixed \(R,t,I\), bounded-source Gaussian-mixture convergence passes both predictor energies and finite cubics from genuine free boxes. For countably many observations, the posterior conditional expectations and linear projections converge separately in \(L^2\). Their difference need not be monotone in norm for these limits to hold.

CV27 proves the cubic \(L^2\) limit with the actual covariance and original source tensor. Its tail estimate uses the specified symmetric zero-one masks and the previously paid contraction bound. It is stronger than merely citing tensor square summability, which by itself would not justify all cubic contractions. The limit is independent of the exhaustion. Each finite cubic is observation-measurable, so its \(L^2\) limit is also measurable in the complete record. CM identifies the complete linear predictor as an \(L^2\) series; it does not treat a white-noise sample as an \(\ell^2\) vector.

These exact interfaces support the complete objects used in SL20–SL21. No new infinite likelihood derivative, infinite current construction, or unjustified monotonicity of the nonlinear advantage is required.

## 6. Response and observable prediction: SL19–SL26

SL19–SL20 use the same \(d_{ijk}=-\kappa_4(X,s_i,s_j,s_k)\), actual observation covariance \(\mathrm{Id}+tA_I\), cubic coefficient \(1/6\), and original variance as CV. The notation \(\mathcal B_R\) for the weighted two-point square is kept distinct from \(B_{\rm cub}(t)\). Their signs and normalizations have not been interchanged.

The read CV22–CV25 and FD21 give precisely SL21. The lower response bound comes from the actual cubic's covariance with the residual and Cauchy–Schwarz. The upper bound is the separately proved FD bound. The predictor \(L-\alpha_t t^{3/2}H\) has the correct sign, and \(\alpha_t\ge0\) on the claimed strength range. Its squared-error bound is an actual observed-record statement. No identification of this cubic with a Gaussian-chaos projection of the non-Gaussian output is needed.

The scalar identity
\[
 1-c(t)=\frac{5t+2t^2+3t^3}{(1+t)^3+2t^3}
\]
gives \(0\le1-c(t)\le5t\) for \(0\le t\le1\), as checked in CV. With \(J>0\), dividing the old upper response by \(J\) gives the exact additive relative coefficient \(D_R=2/J\). SL4 and SL5 yield
\[
 D_R\le\frac{3\lambda V}{W_5\mathcal B_R}
 \le3\,5^{3/2}a_R.
\]
Both inversions and the direction of the inequality are correct. The middle expression is a valid sharper upper coefficient, not a different normalization of \(J\).

Substitution gives SL23. If \(R_m\ge1\), \(0<t_m<1\) and \(t_ma_{R_m}\to0\), then \(a_R\ge1\) also forces \(t_m\to0\). The lower response deviation is at most \(5t_m\), the upper deviation is at most \(3\,5^{3/2}t_ma_{R_m}\), and the normalized calibrated-predictor error is bounded by their displayed sum. This proves both limits in SL24 uniformly over the stated sequences, including those on which \(J(R_m)\to0\).

There is no exchange of a moving-scale limit with the original fixed-\(R,t\) construction. The already proved inequalities hold at each real \(R,t\) with the same constants, and are applied to the sequence afterwards. The conclusion concerns normalized response and squared prediction error; it does not identify one limiting random field for the varying model parameters.

Either \(t_m\lambda_{R_m}^2\to0\) or \(t_mW_{R_m}\to0\) is sufficient because \(a_R\) is their minimum. The all-real condition \(t_RR^3\to0\) as \(R\to\infty\) implies the latter by SL10. It inserts no susceptibility power law.

The comparison of older sufficient regimes is arithmetically correct. The full diagonal alone gives \(J\ge\text{constant}/\lambda^2\), which with \(\lambda\le W\le C_1R^3\) gives a sufficient \(t_RR^6\to0\). The old single-origin lower bound \(J\ge2/(3W^3)\) gives the sufficient \(t_RR^9\to0\). The new complete slice gives the stated \(t_RR^3\to0\). None is asserted to be a necessary threshold.

For a finite nonempty window, one must instead divide by \(J_I\). SL6 gives \(2/J_I\le3\lambda V/W_{5,I}\); SL18 gives the cube upper coefficient \(3\lambda^2/b_*\). This proves the finite-window consequence of SL26 with its own \(J_{I_L}\). It does not replace that energy by the complete \(J\), identify the finite and complete responses, or truncate the source.

## 7. The separate finite even-Taylor calculation: SL27–SL29

This calculation does not enter Sections 3–6 of this review or SL1–SL26. It uses the already reviewed finite CS input with its same nonnegative source convention.

For a fixed deterministic source \(a\), spin flip maps the finite law at \(h\) to the law at \(-h\). Four odd spin observables contribute total sign \(+1\), so the fourth cumulant is even in \(h\). Its first directional derivative at zero is therefore zero. The source coefficients are held fixed throughout this field interpolation.

CS17 with \(r=4\) gives coefficient
\[
 (64/49)\,8^4=262144/49<5350.
\]
The four auxiliary variables are independent even when their physical positions coincide. Source multilinearity and permutation of the five observed occurrences give the minimum of the five \(F\)'s in SL27. No sixth-cumulant sign or deletion of repeated labels is used.

For \(g(v)=\kappa_{4,vh}(X_a,\sigma_i,\sigma_j,\sigma_k)\), the exact formula is
\[
 g(1)-g(0)=\int_0^1(1-v)
  \sum_{\ell,m}h_\ell h_m
   \kappa_{6,vh}(X_a,\sigma_i,\sigma_j,\sigma_k,\sigma_\ell,\sigma_m)\,dv.
\]
The factor \(1/2\) is exactly \(\int_0^1(1-v)\,dv\). CS25 allows fields with \(F=0\) to be removed from the evaluated function without altering the probability law. Taking absolute values, then the weighted tensor norm, gives the pointwise bound \((5350/2)\sqrt S(\sum_{I_*}|h_\ell|)^2\). Its actual \(L^2\) norm is the right side of SL28 with the squared \(L^4\) norm. It is not an \(L^2\) field norm substituted in place of an \(L^4\) field norm.

The actual field fourth moment is
\[
 E(uq_i\sigma_i+\sqrt{uq_i}Z_i)^4
 =u^4q_i^4+6u^3q_i^3+3u^2q_i^2.
\]
The two odd Gaussian terms vanish and the even terms use only \(\sigma_i^2=\sigma_i^4=1\), independent centered Gaussian noise and its second/fourth moments. No independence between distinct field coordinates is assumed.

Consequently
\[
 \|h_i(u)\|_4
 =\sqrt{u q_i}\,(3+6u q_i+u^2q_i^2)^{1/4}.
\]
The \(L^4\) triangle inequality followed by squaring gives exactly the factor
\[
 u\left(\sum_{I_*}\sqrt{q_i}\right)^2
 \sqrt{3+6uq_{\max}+u^2q_{\max}^2}
\]
in SL29. If \(I_*\ne\varnothing\), the retained diagonal makes the initial tensor norm strictly positive and legitimizes its denominator. If \(I_*=\varnothing\), the difference is already zero and that ratio is not formed.

Under adaptation, \(q_{\max}\le1\) only on \(I_*\), \(S/\mathcal T_q(0;w)\le n^2/4\), and \(\sum_{I_*}\sqrt q\le n\). Their product gives the stated \((5350/4)n^3u\sqrt{3+6u+u^2}\), with no lost square root.

For the full original Gaussian coefficient sum, \(\sum_i\sqrt{q_i}=W_{1/2}/\sqrt\lambda\), so its square is \(W_{1/2}^2/\lambda\). For a finite observation restriction the corresponding equality uses the restricted \(W_{1/2,I}\), and is bounded above by the complete sum. The manuscript's complete coefficient below uses the full equality; this algebra does not itself apply the finite posterior Taylor theorem in infinite dimension. No additional factor \(1/\lambda\) can be inserted into the already rate-weighted expression.

## 8. Deterministic cost comparison and its conditional response meaning: SL30–SL33

The complete \(S_R\) is finite, for example from \(F_i\le\lambda\) and \(\sum_iq_i<\infty\). The source sums, \(\mathcal T_0>0\) and \(V>0\) make both \(E_R\) and \(D_R\) well-defined deterministic quantities. Their comparison does not presuppose the prospective infinite posterior Taylor passage.

Since \(0<w_i\le1\), \(\min(w_i,w_j,w_k)\ge w_iw_jw_k\). The lower potential bound then gives
\[
 q_iq_jq_k\min(F_i,F_j,F_k)^2
 \ge\lambda^{-1}w_i^3w_j^3w_k^3,
\]
so \(S_R\ge W_3^3/\lambda\). Combining it with SL4 yields
\[
 \sqrt{S_R\mathcal T_0}
 \ge\frac2\lambda W_3^{3/2}W_5^{1/2}\sqrt{\mathcal B_R}.
\]
This explicitly fixes the square roots and the first two powers of \(\lambda\) in the subsequent ratio.

Because \(\mathcal T_0=6VJ\), one has \(D_R=12V/\mathcal T_0\), and hence
\[
 \frac{E_R}{D_R}
 =\frac{5350}{24}\frac{W_{1/2}^2}{\lambda}
       \frac{\sqrt{S_R\mathcal T_0}}V.
\]
Insert the preceding lower bound, \(W_{1/2}\ge W\), \(W_3\ge3^{-3/2}W\), \(W_5\ge5^{-3/2}W\), and \(V\le\lambda W\). This gives
\[
 \frac{E_R}{D_R}
 \ge\frac{5350}{12\,3^{9/4}5^{3/4}}
       \frac{W^3\sqrt{\mathcal B_R}}{\lambda^3}.
\]
Using \(\mathcal B_R\ge\lambda^2/W\), then \(\lambda\le W\), gives the two remaining inequalities of SL31, ending at \(c_*\sqrt W\). Every substitution is in the correct direction. The stated elementary comparison also proves \(c_*>1\).

The coefficients multiply different objects, so SL31 alone would not justify an ordering of response estimates. SL32 adds exactly the needed conditional statement: if the specific scalar envelope has additionally been passed to the original complete-observation budget in the form displayed before SL32, then the existing PP6 lower-limit conversion gives \(U_{\rm even}(t)\) at that same \(0<t<1\). The full Gaussian maximum rate is \(1/\lambda\), attained at the origin, so the stated \(g_R(t)\) is correct. This is not a claim that the missing complete Taylor passage has been proved.

In a finite nonempty effective experiment, the SL29 norm estimate and Minkowski give its corresponding tensor budget for the unchanged source. PP5 then supplies the finite response conversion when \(0<t\rho<1\). The empty effective or zero-rate cases are handled before forming its initial-energy-normalized ratio. They do not require extension of a positive-\(J\) formula by division by zero.

The already proved CV upper certificate is \(U_{\rm CV}(t)=1+tD_R\). Since \(g_R(t)\ge\sqrt3\) and \((1-t)^{-3}\ge1\),
\[
 U_{\rm even}(t)-1
 \ge2tE_Rg_R(t)
 \ge2\sqrt3\,c_*\sqrt W\,[U_{\rm CV}(t)-1].
\]
Thus SL33 is a correct comparison of these particular sufficient upper certificates, conditional on supplying the prospective budget needed to call the first one a complete-response certificate. It does not lower-bound the actual error, compare actual errors of two experiments, or rule out a different even-Taylor argument retaining signs or spatial information.

## 9. Coverage, remaining boundaries and execution

| Scope | Verdict |
|---|---|
| SL1–SL3 and original free-state/source conventions | PASS; symmetric prescribed state, unchanged Gaussian calibration, finite complete tensor and positive original denominators. |
| SL4–SL16 | PASS; old ingredients credited, one ordered slice, exact Gaussian reflection, Tonelli, positive-radius Poisson comparison, weighted Cauchy and correct minimum. |
| SL17–SL18 and finite-window passage | PASS; explicit tail, \(b_*>0\), original source/variance and no unsupported full-slice window bound. |
| SL19–SL26 and all sequence statements | PASS; exact CV/FD interfaces, actual observable predictor, original complete-record passage, explicit relative errors and sufficient moving-scale regimes. |
| SL27–SL29 | PASS as finite-graph statements; evenness, CS coefficient 5350, actual \(L^4\) calculation, effective-set degeneracies and rate normalization. |
| SL30–SL31 | PASS as deterministic original-state coefficient comparisons; no posterior limit theorem is needed to define or compare them. |
| SL32–SL33 | PASS as the stated conditional complete-budget implication and same-strength comparison of displayed upper certificates. |
| Source and role statements | Exact inputs and old/new derivation boundaries checked; no new whole-ancestor, whole-peer or priority survey is claimed. |

At \(t=0\), unnormalized observation statements have their direct values; ratios with \(t^3\) remain restricted to positive strengths. For every original \(R\ge1\), \(\lambda,W,V,J\) are positive. For finite original nonempty windows \(J_I>0\). The separate finite CS appendix handles empty effective sets before its initial-norm ratio. No covariance entry, source response, or infinite-dimensional posterior density is divided by without the stated justification.

The proof uses coincidence contributions that are already in the lattice definition of \(J\). Its positive finite-scale lower bound can tend to zero. It supplies no fixed-strength scale-independent relative upper budget, no critical exponent or positive scaling amplitude, no unique full-mesh field law and mixed Schwartz moments, no non-Gaussian continuum witness, no completed OS/clustering or separated-kernel regularity, and no full Möbius or special conformal covariance.

Root AGENTS.md was fully read earlier in this same review thread and its identity was rechecked; AGENTS2.md was not read. All mathematical work here was analytic. No mathematical program, enumeration, simulation, symbolic engine, quadrature, grid test or legacy checker was run. Python was invoked only through uv for raw text identities, byte/LF/CR counts, hashes and JSON metadata.

Only the new scratch review and its companion source JSON were written. The frozen SL and CS inputs, prior reviews, repository, peer unit and remote refs were not modified. No communication was sent to an external person. The source JSON records the eleven fresh immutable/local equalities, all actual reading ranges, the separate earlier CS vote, and the exact bodies reviewed. This task makes no claim about the old Ising session's termination or the recovery of unpublished work.
