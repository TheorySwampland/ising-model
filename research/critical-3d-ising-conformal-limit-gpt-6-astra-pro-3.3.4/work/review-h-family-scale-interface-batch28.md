# Independent review of the H-family scale interface, final v2

2026-10-09 UTC. Ising 3.3.4. Reviewer: `audit_response`. **PASS for the exact v2 manuscript, HS1–HS14 and its stated attribution and quantifier boundaries.** No further mathematical correction is requested. This is a complete nonauthor, nonblind review of the new manuscript, not an additional independent review vote for its previously published inputs.

The valid new deductions are the explicit fixed-ratio thickening of the common H envelope and the extension of the reviewed DC calibration from a prescribed record list to the entire family satisfying one fixed envelope constant. The conditional bounded-history interface uses the existing RC alternative and DS's stronger already established all-real branch. The paper does not prove that the actual model is in that branch, does not prove that an arbitrary vanishing-deficit sequence reaches one fixed H family within the sufficient transfer windows, and does not pay the native retained occupation. Its calibration is not an Ising covariance/fourth-cumulant pair.

## 1. Reviewed identities, versions and role

The following exact scratch objects were read. All counts are literal bytes and LF, with zero CR.

| Object | Bytes / LF | Git blob | SHA256 |
| --- | ---: | --- | --- |
| `next-batch-h-family-scale-interface.md`, retained v1 | 19334 / 211 | `b6221812ff0b9687c38898c974116d1c4018c1b9` | `58674179bfc8f6fbd8de759eb4c16e05412b316571971dc0a6faa74582c6afb3` |
| `next-batch-h-family-scale-interface-sources.json`, retained v1 ledger | 11142 / 200 | `c4387428355b305142b1f325cbef05416199e5ec` | `510682bb723581a6f2cedace6c92e51c2a23cf5a1b37d3fa38134a35fa112a13` |
| **`next-batch-h-family-scale-interface-v2.md`, final adoption object** | **20819 / 214** | **`74b1f8100a2167ac1cc0be1221b9be807fdcdbde`** | **`fe3f2698a6149ac4bd58f8a3b5443745ca4990ef395304322340737e7363a476`** |
| `next-batch-h-family-scale-interface-v2-sources.json` | 12566 / 224 | `9f1021a03754f2cc212933283f58814b5d3ae2b9` | `db5a42ef610debe31de39686c6f46f808c5975d3f3a8ba9abd81095c83c49c2d` |
| `next-batch-h-family-scale-interface-v1-to-v2.diff` | 5673 / 22 | `926cc5ac9d0de31608adff9546464424a7c08411` | `f475b53ba8c4f6592b78b7af32c95cb125987089df8f9e0ba0d363ae3c4032dd` |
| `next-batch-h-family-scale-interface-v2-freeze.json` | 2079 / 53 | `7b5f8b7afce3df69a77ac46e440b56215996f323` | `62e73a568db73c79fac1ef2a7cd56feb8646588a28d76b004114c79eacf839cd` |

I read the full v1 and full v2, both ledgers, the complete diff, and the v2 freeze record. A fresh metadata-only comparison reconstructed the actual unified diff from the two retained bodies and matched it exactly to the supplied diff. All original sixteen source rows remain byte-value identical inside the new eighteen-row ledger; the new rows are DS and its review. The three textual changes are the explicit DS priority/equivalent boundedness paragraph, its read-scope paragraph, and the corresponding narrowing of the contribution sentence. No numbered formula HS1–HS14, scale-gap proof or scalar-mask construction changed. The original frozen bytes remain intact.

The author is `audit_native`. Root selected the research question and subsequently identified the missing explicit DS attribution; the manuscript does not attribute the new proofs to root. I did not propose or derive HS4 or HS11–HS14, contribute the DS amendment, write either author version, or edit either frozen manuscript. Earlier roles in this unit, including authorship of the separate forest allocation theorem and reviews of other NS interfaces, do not make me an author of this scale argument. They also do not turn my reading of an earlier source review into a new independent certification of that source.

All eighteen ledger objects were independently hashed and checked, path by path, against the cached complete tree at commit `7f26c865cd76dcfa5f9adc560e96e0fbec01cb76`, tree `a5e44068f41b67e1f93009a86840e5e68999ba7c`. Each body size and blob matches. This is a check against the supplied immutable intake, not a fresh remote fetch. The metadata receipt is `review-h-family-scale-interface-identities.json`: 6752 bytes / 222 LF, blob `780a207fcc8953055e36f5be8f555281a6a0a73f`, SHA256 `83ba4a3ea8e3e27b9970cf16862e9508ce952e7b1daa10d28564a85377458afe`. The author ledger's reading descriptions remain the author's; my actual reading is specified separately below.

## 2. Original quantities and the fixed-envelope quantifier

HS1 uses one infinite critical free, zero-field, nearest-neighbor Ising state, with the original uncut Gaussian source. At each fixed real \(R\ge1\), the source is summable, so moments of its finite truncations converge by bounded spins and absolute summability. The prescribed fixed-source free exhaustion precedes changing \(R\). No current occupation limit is taken simultaneously with the scale limit.

The deficit convention is exactly 
\[
\delta_R=-\kappa_4(X_R)/(2V_R^2).
\]
Lebowitz supplies nonnegative summands in the numerator; the diagonal quadruple at the origin already contributes \(2w_R(0)^4=2\). Thus it is strictly positive at every fixed width. Cauchy–Schwarz gives \(EX_R^4\ge V_R^2\), so \(\delta_R\le1\). The logarithms in HS7 are used only along a sequence with deficit tending to zero; no zero-deficit division is hidden.

I compared HS2 directly with SL-H, IM-H and PR-H. They agree in the two distance regions, the Gaussian normalization, the maximum norm and the diagonal regularizer \(1+|z|_\infty\). Replacing an admitted subfamily by the maximal set satisfying the same one constant \(A\) is legitimate: the quoted proofs require this uniform numerical envelope, not a privileged name for a selected list. It does not follow that \(A\) can be chosen separately at each radius while keeping the same initial-moment, affinity or flag constants.

The manuscript's table preserves the laws correctly. SL and PR control initial mark densities and their common-kernel lifts. N5 converts those initial moments into a bounded initial relative entropy; it does not assert a terminal martingale moment. AF9 uses the same moment to produce a fixed positive initial-overlap margin only on that fixed H family and for \(0<\delta\le1/2\). RA18–21 subsequently choose fixed flags from that margin and obtain a lower retained occupation on a small-deficit branch. None of these is a paid upper occupation or an all-real positive amplitude theorem.

The original-lattice relative covariance lower bound used by IM/SL is not a bound on an arbitrary deleted domain. The exact finite-scale likelihood identities have a wider domain of validity than the fixed positive constants used in the H corollaries. HS keeps these two scopes separate.

## 3. HS3–HS5 and the already established bounded branch

For HS3, the positive covariance spectral measure may be integrated against the strictly nonnegative torus Fourier transform of the lattice Gaussian. Dividing that transform by \(R^3\) leaves the positive Poisson sum whose terms decrease with \(R\). This proves \(\lambda_{bR}\le b^3\lambda_R\) for every \(b\ge1\). Positivity of \(G\) and the increasing real-space Gaussian give the other direction. This is the credited GW4 mechanism and remains a statement about the original translation-invariant state.

I independently checked every region in HS4. If \(S=bR\), then the old inner region costs at most \(b^{3/2}\), the new annulus costs
\[
(S/R)^3\big((1+|z|_\infty)/S\big)^{3/2}
\le2^{3/2}b^3,
\]
and the common outer region costs at most \(b^3\). The factor two includes \(S\ge1\), real widths, and the lattice boundary. If \(S=R/b\), use \(\lambda_R\le b^3\lambda_S\). The common inner region costs at most \(b^{3/2}\); on the old inner/new outer annulus the cost is at most \(b^{3/2}[S/(1+|z|_\infty)]^{3/2}\le b^{3/2}\); beyond \(R\) it is at most one. These cases prove precisely \(2^{3/2}AB^3\), with no hidden scale-dependent factor.

The integrated history \(J_n=\sum_{k\le n}(k+2)G(ke_1)\) is not the envelope constant and not an axial record value. PL's integrated lower estimate and RC6 provide the endpoint alternative: if \(J_n/\sqrt n\) is unbounded, strict record indices give comparison constant one; if its supremum is finite, the lower estimate gives the same square-root ratio at every sufficiently large integer with one finite constant. The endpoint alternative and its earlier contributor are explicitly recorded in RC and its review; this paper does not reclaim it.

I read NB's full §5 and IM's definition section for the precise bridge from these histories to the bulk susceptibility and then to the H envelope. The bulk susceptibility on a selected integer radius is comparable to \(NJ_N\), the smaller-radius ratio has exponent \(3/2\), and MMS gives the spatial upper envelope. The full Gaussian dominates a fixed positive constant on the radius-\(N\) cube, so replacing the bulk susceptibility by \(\lambda_N\) is in the correct direction. The bound beyond \(N\) uses axial monotonicity. This does not produce a bounded-gap set in the unbounded alternative.

Under bounded history, every sufficiently large integer belongs to one fixed H family. Choosing \(N=\lfloor R\rfloor\) and using \(1\le R/N\le2\) for a large real \(R\) proves the stated real-tail membership with a recomputed constant. It closes this conditional membership issue, not the missing upper occupation.

The v2 DS attribution is mathematically substantive and correct. For \(n\ge1\), monotonicity yields
\[
J_n\ge g(n)\sum_{k=0}^n(k+2)
=\tfrac12(n+1)(n+4)g(n),
\]
so \((n+1)^{3/2}g(n)\le2J_n/\sqrt{n+1}\). Conversely a bound on \((k+1)^{3/2}g(k)\) bounds \(J_n\) by a constant times \(\sum_{k\le n}(k+1)^{-1/2}\le2\sqrt{n+1}\). The two boundedness conditions therefore describe the same branch, up to constants and a finite initial segment.

DS3 directly pays more in that branch: compressing the factor-four DCP denominator gives \(H_{\rm ax}(n)Q(n)\ge\kappa\), while \(Q(n)\le2\sup H_{\rm ax}\). Both MMS directions then supply a global two-sided \(3/2\)-power covariance bound, and the original Gaussian normalizers hold at all real widths. I reconstructed that short implication while reading DS; the primary DCP theorem is adopted through its published statement and the read DS review, not presented as newly audited by me. DS6/17 already gives a conditional \(c/\log^3(2+R)\) Binder floor on its inherited large-radius range. That floor may vanish. DS's other field, capacity and prediction conclusions retain their own hypotheses and laws; HS does not transfer them into NS occupation.

## 4. HS6–HS8: scalar transfer with exactly the paid windows

GW is adopted at its actual deficit normalization. Its forward bound uses the full four-position positive defect tensor and Hölder, with outer radius \(\sqrt2bR\); endpoint variance comparisons against the target variance give the constant 64 and exponent \(1/(2b^2-1)\). Its backward exponent seven extracts the three-dimensional center sum from the four positions, then combines \(K_r\le C(r/R)^3K_R\) with the critical variance ratio \(V_R/V_r\le C(R/r)^5\). This is the credited sliding-susceptibility input, not a presumed critical scaling exponent. The constant is independent of a growing ratio, within the stated lower cutoff \(r\ge R_0\).

Put \(L_n=\log(1/\delta_{R_n})\to\infty\). For a preceding \(s_n\), taking logarithms of the backward estimate gives vanishing whenever \(L_n-7\log(R_n/s_n)\to\infty\). For a succeeding \(s_n\), the exponent in the forward bound is comparable to \((R_n/s_n)^2\), giving the second condition in HS7. If sides alternate, the corresponding limits must hold on both infinite side-subsequences, just as stated. The independent requirement \(s_n\to\infty\) is needed for a scaling conclusion.

For HS8, the lower half of the interval satisfies \(7\log(R_n/s)\le L_n-\omega_n\); the upper half satisfies
\[
\frac{L_n}{2(s/R_n)^2-1}\ge\frac{\omega_n}{2}.
\]
Thus the corresponding bounds are \(C_7e^{-\omega_n}\) and \(64e^{-\omega_n/2}\), uniformly throughout the clipped interval. Conversely, a diverging selection satisfying HS7 allows a diverging smaller \(\omega_n<L_n\) on each side, so the text's equivalent sufficient-interface formulation is appropriate. No necessity claim about every conceivable scale argument follows.

One fixed H constant for the entire selected sequence is essential. A bounded multiplicative-gap net would suffice, but is more than HS8 requests. Mere unboundedness, a density assertion about another selection rule, or a list of unrelated records does not provide the intersection. Only the scalar deficit is transported: at the selected width the source, prior and stopped NS record must be built anew from that width's original model. No changed-scale current law is identified with an old one.

IM24 has the stated limited obstruction. If separated boxes keep a positive independent marginal mass but their actual pair mass vanishes, Hölder forces every fixed \(p>1\) initial density moment to diverge; the same events obstruct uniform integrability. The all-real Gaussian marginal bounds do not alone prohibit this. The white-noise tangent is hypothetical and is not asserted to occur in the actual critical state.

## 5. HS9–HS12: maximal-family gaps in the revised covariance

The adopted calibration is exactly DC's revised massive-resolvent mixture with \(T_n=3^n\), \(M_n=e^{2T_n}\), \(a_n=e^{-T_n/2}\), not its rejected predecessor with smaller amplitudes. DC and its complete review specify which Fourier, axial, reflection, MMS, sliding and fixed-critical DCP-shape conditions are paid. Their selective adoption of old base lemmas does not certify every assertion in the historical base. I did not freshly read that base or all its primary ancestors and do not represent this review as doing so.

The covariance is fixed before choosing \(A\). Its actual Gaussian quantities obey \(\lambda_R\asymp\Lambda(R)\) and \(V_R\asymp R^3\Lambda(R)\). At \(m_n=\lfloor M_n\rfloor\), the \(n\)-th axial massive contribution gives the displayed lower amplitude \(c e^{T_n/2}\); integer rounding changes only fixed constants. For \(t=\log R\in[2T_n,4T_n]\), the saturated past is at most \(K e^{7T_n/2}\), the unsaturated future at most \(K e^{2t-3T_n/2}\), and the \(1+R\) background remains explicit.

If this \(R\) belongs to the maximal H family, its inner inequality applies to \(m_ne_1\). Dividing the resulting bound by \(e^{T_n/2}\) gives precisely the four terms in HS12:
\[
e^{-3(t-2T_n)/2},\quad e^{(t-4T_n)/2},\quad
e^{-(t+T_n)/2},\quad e^{-(3t+T_n)/2}.
\]
For each fixed finite positive \(A\), choose one \(B_A\) so the first two terms times \(KA\) are less than, say, half the lower constant, then take \(n\) large to absorb the last two. This proves HS11 for the entire maximal family. It does not merely rule out one sparse record list. Nonpositive envelope constants, if considered, give an empty family and no positive-family application.

The nonemptiness check is also required and correct. At \(R=M_n\), DC24 bounds every previous axial amplitude by \(K e^{T_n/2}\), while \(\lambda_{M_n}M_n^{-3/2}\asymp e^{T_n/2}\). MMS then supplies the full inner bound. Beyond \(M_n\), monotonicity bounds the covariance by its value at \(\lfloor M_n\rfloor e_1\), of order at most \(\lambda_{M_n}M_n^{-3}\). Thus one \(A_0\) works for all large \(M_n\), including the diagonal, and every \(A\ge A_0\) gives a genuinely unbounded maximal family with the excluded gaps.

## 6. HS13–HS14: a separate scalar transform and the quantifier order

Fix \(A\ge A_0\), then choose \(B_A\), then one fixed \(P>B_A+3\), and only then define the mask and the scalar transform. If a sufficiently large \(s\in\mathcal H_A\) had any point of \([\log s-1,\log s+1]\) inside a masked interval, then \(\log s\) itself would fall inside the larger interval excluded by HS11. Hence \(p=1\) on that entire neighborhood. The all-ratio bounds for the actual \(D=V^2/R^3\) give a fixed positive contribution there after substitution \(v=s^2z\), proving the scalar floor on the whole large H family.

The lower integration cutoff \(v=1\) is retained; it avoids extrapolating large-width normalizer bounds into the small-width lattice regime. The same sufficiently small \(c_*\) from DC works for any such \(0\le p\le1\). In particular \(0<d<1/2\), the positive transforms and their fixed-order derivative estimates remain valid. The mask is not differentiated. These statements are about the constructed scalar and its actual covariance normalizer, not a fabricated fourth-spin measure.

At \(R_n=e^{5T_n/2}\), write \(h=\log(\sqrt v/R_n)\). The current mask removes
\[
-T_n/2+P<h<3T_n/2-P.
\]
Below it, DC7 bounds the normalizer ratio by \(C e^{3h}\), giving \(C_Ae^{-3T_n/2}\). Above it, the ratio is at most \(C e^{7h}\), and the Gaussian kernel produces a superexponentially small tail. The constant term contributes \(D(R_n)^{-1}\asymp e^{-29T_n/2}\). For the matching lower bound, the unit interval \([2T_n+1,2T_n+2]\) has \(p=1\) because \(P>3\); it is also separated from the preceding masked interval for large \(n\). DC26 supplies its ratio of order \(e^{-3T_n/2}\), and its Gaussian factor stays bounded below. This independently reconstructs HS14 with constants allowed to depend on the fixed \(A\).

The nearest possible preceding H radius is at logarithmic distance at least \(T_n/2-O_A(1)\), while every succeeding one is at distance at least \(3T_n/2-O_A(1)\). With \(L_n=3T_n/2+O_A(1)\), the preceding expression is at most \(-2T_n+O_A(1)\) and the succeeding one at most \(K_AT_ne^{-3T_n}\). Thus neither sufficient transfer condition works, even for this maximal family.

The quantifier is **for each fixed \(A\ge A_0\), there is a scalar mask**, for the already fixed covariance. It is not one scalar mask simultaneously adapted to all finite constants. Nor is it an actual critical Ising counterexample: the Gaussian field realizing the covariance has zero genuine fourth cumulant, whereas this separate scalar is positive; no joint repeated-index identities, lattice four-tensor representation, current law, finite-domain/near-critical family or DLR realization is supplied. Further actual Ising constraints, including further purely two-point constraints, could exclude the calibration. The result rules out only the inference from the specified tested package via the specified sufficient windows.

## 7. Actual source reading and adoption depth

The common source pin is `7f26c865cd76dcfa5f9adc560e96e0fbec01cb76`. Full repository paths, bytes and SHA256 values are in the independently checked v2 ledger and metadata receipt. The table identifies each exact blob and my actual scope; it does not copy the author's reading descriptions.

| Source | Git blob | My actual reading and use |
| --- | --- | --- |
| GW, peer335 `growing-scale-defect-propagation.md` | `4e50b2a2418e11e5469f9fcc0b0396da0227aafa` | Complete 1018 LF. Adopt GW4, GW7 and GW14–17; later tensor and calibration sections read as context, not a new adoption of their entire source chains. |
| GW review | `50f149191ad837b89111fa9426e215e42f3665d5` | Complete 189 LF by successive reads. Two aggregate output truncations were repaired, including a separate LF90–125 reread of centering. |
| DC, peer335 `spectral-dcp-scale-obstruction.md` | `84115967f9a00d9442fef6a3bd15119eb040ed82` | Complete 681 LF; LF455–655 reread for the guard and exact scalar bounds. Adopt the revised mixture and only the base interfaces accepted by its review. |
| DC review | `377fb0eca6352558a01b762ec7d27c77a1b8a322` | Complete 564 LF, including selective-base adoption and rejected historical scope. |
| IM, peer331 `initial-gaussian-source-response.md` | `dcce50b03e3d44554820b73cd6cbe53f2b8e82dd` | Complete 303 LF. H definition, actual covariance lower bound and IM24 limitation checked directly. |
| PR, peer333 `source-pair-reweighting-on-h-scales.md` | `b3467f8c0cd1e6358ab90ff813c07cbc6deb561c` | Complete 211 LF. Fixed-H moment ranges, full-source prior and common-kernel limitation retained. |
| NB, peer331 `native-mean-bubble-bridge.md` | `f0797b11651fb04ea370486565a62f087bd3ea19` | Full §5, LF205–265, only. Adopt its exact history-to-envelope interface; remaining sections not freshly read. |
| Own RC `regular-scale-cubic-source.md` | `0dce4059c5f0168ce4bc97db21681a151998e6f3` | Complete 259 LF. Use selection and bounded/unbounded alternatives; later cubic results read but not new premises for HS. |
| Own RC review | `419f341340c90aff9cd6888a0b5066bca842f836` | Complete 271 LF, including its disclosed contributor role and later close-pair addendum. No fresh review vote for RC. |
| Own PL `plane-susceptibility-lower-bound.md` | `63955e94e48893c58da008df87c7ceb999bde8c8` | Complete 263 LF. Reconstructed integrated lower-bound direction; other observation consequences not needed. RC review's historical PL hash is not substituted for this current directly checked object. |
| Own SL `source-prior-localization-batch21.md` | `db2694e4501e952f2ca0040b5a9801267053cbd4` | Fresh LF1–115 here; earlier complete reading and later-range RT reread available. HS uses SL-H and the initial moments only. |
| Own N v2 `stopped-nonbridge-information-batch22.md` | `9c0e770c037ee8761b78518038f82f69f725e84b` | Fresh LF105–210 here; RT audit had read LF1–115. N5–N10's same-H constants and explicit limit boundary checked. Not a fresh complete N review. |
| Own AF v2 `unmatched-source-affinity-batch26.md` | `54e3a1d2726f47e042ea330584c9ddbb4cfefb8c` | Reuse earlier complete main and root review reading; RT fresh LF54–155 and current LF74–122 directly cover AF7–AF9 and its restriction. |
| Own RA `retained-unmatched-affinity-batch26.md` | `9a6bbbd8666e76a667a86a728da1047ebe5282b5` | Complete 272 LF freshly read in immediately preceding RT audit; current LF192–263 reread for H constants, laws and limits. Its independent review was read earlier; no additional vote is claimed. |
| DSI discovery, peer332 `deterministic-scale-interface.md` | `50aaea5d98f0266a7b3c52adee8d99479c673a4e` | Identity checked only in this review; body not read or used. |
| DSI review discovery | `f0a5a3404e5e14919111b2c81a83050d3254a369` | Identity checked only; unread and not a premise. |
| DS, peer335 `bounded-axial-amplitude-branch.md` | `922055c537906d88d4d8e2a61a67a7c2863494d4` | Complete 360 LF freshly read after v2 was supplied. Adopt DS3–5 and the stated conditional DS6 floor as existing results and explicit priority. |
| DS review | `256ba4ab5b6d95d35a56d6cbb76586ac78b20d13` | Complete 332 LF by full read plus LF120–255 and LF250–282 repairs of an output truncation. Preserve primary, large-radius and conditional-source limitations. |

I did not freshly open the DCP primary, the sliding primary, the old SF base, or all the finite-domain, capacity, field-tightness and prediction ancestors mentioned in these papers. They remain previously established inputs at the exact scopes stated by the read main texts and their reviews. In particular a report that I read a review which cites a primary is not a claim that I personally read that primary. No global repository or literature priority search was performed here.

## 8. Final adoption boundary and execution record

The final v2 passes without further mathematical revision. Its incorporation should retain both original versions and the actual three-part provenance diff. The useful negative result is restricted to the explicit non-Ising necessary-condition calibration; it cannot be described as an actual failure of H-scale transfer for the critical model. The bounded branch's stronger all-real conclusion belongs to the earlier DS theorem, and the scalar transfer constants and windows belong to GW. HS4 and the maximal-family extension HS11–HS14 are the new deductions reviewed here.

There was no mathematical program, enumeration, simulation, fitted exponent or old checker execution. File reading, hashing, comparison to the cached immutable tree and construction of the exact version diff are provenance operations only; the one identity-verification script used `uv run --no-project python` and succeeded. A subsequent reviewer-only text-formatting operation restored inline math delimiters before freeze; it changed no author file or mathematical assertion. Output truncations were repaired by explicit rereads rather than counted as complete reading. I wrote only this new scratch review and its metadata receipt, leaving the repository, peer units and all frozen author files unchanged.

The unresolved actual-model questions remain the same: a sufficient intersection such as HS7/HS8 for arbitrary bad scales, an all-real replacement for the H-specific initial-prior role, or unconditional placement in the bounded-history branch; separately, an upper payment for the actual native retained occupation. None of the reviewed deductions proves a strictly positive scale-independent Binder amplitude, the original fixed pure-power all-mesh field limit, uniqueness, non-Gaussianity or full conformal covariance.
