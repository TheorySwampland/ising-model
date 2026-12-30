# Independent bounded audit of the same-SQ native Binder floor

2026-10-08 UTC, Ising 3.3.4 batch 13. Reviewer: posterior13. **Pass for the new floor and the explicitly stated error absorptions.** The reviewer did not author the native floor. This is a bounded nonauthor review of native13's PC20–PC30, with PC1–PC2 for the statement and normalization. It is not a review of that manuscript's separate gate construction, capacity counterexample, induced cubic family, or exact checker.

The source under review is [native-capacity-progress.md](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/native-capacity-progress.md), frozen at **29,024 bytes**, SHA256 `306072772d18f76b849ea638c6fec377a5c3643139054d2ddc7d38d9afdb86bd`, Git blob `84a716901fed75343f73772d5a6297ea49f769b0`. The counted reading is its opening and §1, lines 1–56, and §§6–9, lines 287–472. The complete new proof is in §§6–8. Section 9 was read for scope, rather than as adoption of the peer results it surveys. Incidental text returned outside these ranges is not counted as a proof audit.

The conclusion is, on exactly the retained SB/SQ integer scales and for the unchanged full positive Gaussian source,

\[
\boxed{
\delta_R\ge
c\frac{\chi_R}{R^2\min\{\log(2+R),\,1+\chi_R^{2/3}/R\}}
\ge c'\frac{\chi_R^{1/3}}R
\ge c''R^{-1/2}.
}
\tag{NF1}
\]

All constants and the selected-scale threshold can be fixed independently of R. The bound is not asserted on every large scale or on an arbitrary separately chosen subsequence. It tends to zero in its guaranteed form and does not establish a positive non-Gaussian amplitude.

## 1. Fixed sources and the actual depth of this audit

Repository sources below are pinned at commit `3e02da8521761cc4eb9cde1e75f6026c16565fb2`, complete tree `45fb2888826361d9261de65d627c3f58cff23fbf`. The two path files were located in native13's source ledger and read from its shared GitHub-plugin caches; this reviewer independently recomputed their bytes and Git blobs against that fixed tree. The two NA files were freshly obtained by this reviewer through the GitHub plugin at the same commit, cached separately, and checked against the same tree. No moving branch was used as a proof source.

| Source | Bytes / Git blob | Reading and use here |
| --- | --- | --- |
| 3.3.2 [native-path-capacity-anchor.md](https://github.com/TheorySwampland/ising-model/blob/3e02da8521761cc4eb9cde1e75f6026c16565fb2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/native-path-capacity-anchor.md) | 27,929 / `8dc8f628fd6fa2c43707e0d29645d638d53ac6fd` | Complete §§1–4, lines 1–274: finite law, visit estimates, capacity, radial transversal and fixed-source outer-box passage. Later historical rate and geometric sections were not completely read or newly adopted. |
| 3.3.2 [review-native-path-capacity.md](https://github.com/TheorySwampland/ising-model/blob/3e02da8521761cc4eb9cde1e75f6026c16565fb2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-native-path-capacity.md) | 15,286 / `ee19883b4bcf95ac623a0651b2147f578c5a5061` | All 227 lines read. Its reviewed source SHA matches the preceding cached body. Its broader conclusions do not enlarge this audit's adoption. |
| Unit 2 [native-augmented-collision.md](https://github.com/TheorySwampland/ising-model/blob/3e02da8521761cc4eb9cde1e75f6026c16565fb2/research/critical-3d-ising-conformal-limit-2/msg/native-augmented-collision.md) | 17,077 / `2054dd3117b45bc616415c53e01df5fb7f92c416` | Lines 1–220 read. The finite equations (1), (3)–(11) were reconstructed. The infinite full-record passage and the later conditional power-law mass estimates are not premises here. |
| 3.3.2 [review-native-collision-and-occupation.md](https://github.com/TheorySwampland/ising-model/blob/3e02da8521761cc4eb9cde1e75f6026c16565fb2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-native-collision-and-occupation.md) | 14,944 / `5ce8d04f93f848a47d4d16d6fbbcab871b5ae357` | All 319 lines read. Its finite NA factorization and moment-only limit distinction were checked. Its occupation and localization theorems were read for boundaries and are not newly used. |

The already retained same-SQ inputs are PC20–PC21. This reviewer previously read the complete pinned 3.3.3 SQ manuscript and reconstructed SQ5–SQ14, the SB1–SB12 source and variance comparisons, and GHSC1–GHSC4. The exact bodies and ranges are recorded in the source ledger and the earlier bounded EG/GLM review. This audit does not purport to repeat the primary proofs of critical continuity, infrared bounds, MMS or the logarithmic bubble theorem. It checks that their already adopted consequences are used with their original sequence and directions.

The primary current identities behind the finite visit estimate retain their standard switching-lemma provenance. The path manuscript supplies a complete finite derivation, which is recomputed below; the cited primary paper itself was not freshly read in full. No localization theorem for an infinite nonlocal current record is used in the new floor.

## 2. The finite native/augmented comparison has the required law

On a genuine finite connected free graph H use the complete original restricted Gaussian source w, variance V, and potential F=G_Hw. The ordered marks have density

\[
p_w(a,b)=w_aw_bG_H(a,b)/V.
\]

The first current is sampled with this density and its original sourced law. S is its marked odd-edge component. A fresh component K is formed from an independently source-sampled current and an independent sourceless current, both on all of H. It is K, and only K, that receives the augmented occupation formulas. Repeated source marks remain marked vertices even when their parity boundary cancels.

For clarity, the finite NA comparison was recalculated rather than inferred from a review label. Given the complete first native record, let D=H\S, s=V_D/V=1−ell, and rho be the conditional original two-current meeting probability. For a complete fresh component record inside D, write

\[
a(K)=\frac{Z_{H\setminus K}/Z_H}{Z_{D\setminus K}/Z_D},
\qquad b(K)=\prod_{e:K\leftrightarrow S}\operatorname{sech}K_e.
\]

The exterior partition factors of the two currents give full-H inside-record density s a(K)^2 relative to the sourced-plus-vacuum law A_D. The mixed D/H inside-record density has just one factor a(K). Splitting the sourceless current partition function into its even-subgraph and hyperbolic factors gives a=b/R_ev with R_ev≥1. The last inequality follows from vertex insertion and GKS: each insertion ratio is a sum of nonnegative even-neighbor terms, and its old even-spin correlations increase when the old domain grows. Thus 0<a≤b≤1.

On original physical nonmeeting, the source switch is entirely in D. It preserves the endpoint coefficients and the independent even crossing counts of the first current. Their zero probabilities supply precisely b(K), not a second a(K). Hence, if h is the full-H augmented hitting probability conditional on the native record,

\[
1-\rho=sE_{A_D}[ab],\qquad 1-h=sE_{A_D}[a^2].
\tag{NF2}
\]

The inequalities a≤b≤1 and Cauchy–Schwarz give

\[
\rho\le h\le 1-\frac{(1-\rho)^2}{s}
\le2\rho-\rho^2.
\]

If s=0, all positive source sites belong to S, rho=h=1, and the deleted experiment has its cemetery output. The formula with a denominator is not applied on this branch. Averaging the finite inequalities under the unchanged native law, and using E rho=delta and E rho²≥delta², proves

\[
\mathbb P(S\cap K\ne\varnothing)\le2\delta-\delta^2\le2\delta.
\tag{NF3}
\]

This calculation confirms that the lower bound later obtained for the hitting probability belongs to the correct one-native/independent-full-augmented experiment. It does not replace the original defect with a collision of two augmented components. The exact NA total-variation identity was also checked in its finite scope, but is unnecessary for NF3 or the new floor.

## 3. The capacity normalization and adaptive query are correct

For fixed marks, source switching gives

\[
G_H(a,b)\mathbb P^{ab,\varnothing}(x\in K_a)
=G_H(a,x)G_H(x,b).
\]

For two queries it gives the same right side times
\(\mathbb P^{ax,xb}(x\leftrightarrow y)\).
Exploring the y-component under two sourceless currents, the exterior source-density ratios on the nonconnection event are alpha gamma, alpha, gamma, and 1. GKS puts alpha,gamma in [0,1], so alpha gamma≥alpha+gamma−1 gives the two-visit upper bound. Smearing by the original w_aw_b/V yields

\[
\mathbb P(x\in K)=F_x^2/V,\qquad
\mathbb P(x,y\in K)
\le[2G_H(x,y)F_xF_y-G_H(x,y)^2F_x^2]/V
\le 2G_H(x,y)F_xF_y/V.
\tag{NF4}
\]

For x=y the estimate is a permitted relaxation. If original a=b≠x, the two exterior ratios coincide but need not equal one; the product inequality still applies. If a switched pair cancels at x, its ratio is one on the relevant nonconnection event. Thus no false distinctness assumption or diagonal omission occurs.

Conditional on S, choose any nonzero v≥0 supported on S, before sampling K. Positivity of F follows from the finite connected graph and its positive source. For
\(Z=\sum_{x\in S}(v_x/F_x)\mathbf1_{\{x\in K\}}\), NF4 gives

\[
EZ=(F\cdot v)/V,\qquad EZ^2\le2v^{\mathsf T}G_Hv/V.
\]

The second-moment inequality and NF3 therefore give

\[
\delta_H\ge\frac1{4V_H}
E_{\rm native}\sup_{v\ge0,\,\operatorname{supp}v\subset S}
\frac{(F_H\cdot v)^2}{v^{\mathsf T}G_Hv}.
\tag{NF5}
\]

This checks the factor 1/4 and both variance denominators. On a finite graph the supremum is measurable by normalizing v on a compact simplex. For the new floor only an explicit indicator v is needed. Its choice may depend on the native marks and path because the fresh K is independent; there is no conditioning on whether K hits the chosen set.

## 4. The endpoint event has positive original probability

Set \(w_R(x)=\exp[-|x|_2^2/(2R^2)]\) and use the same full-source V_R and half-Binder convention \(\delta_R=-\kappa_4(M_{w_R})/(2V_R^2)\). The adopted same-SQ inputs include

\[
V_R\asymp R^3\chi_R,\qquad cR^{3/2}\le\chi_R\le CR^2,
\qquad
G(z)\le C\frac{\chi_R}{R^3}
\max\{1,(R/(1+|z|_\infty))^{3/2}\}.
\tag{NF6}
\]

Summing NF6 over shells through d≤R gives
\(\chi_d\le C\chi_R((d+1)/R)^{3/2}\).
The onsite term obeys the same estimate because \(\chi_R/R^{3/2}\ge c\). Choose a fixed sufficiently small epsilon∈(0,1/2); after a fixed selected-scale threshold, d_R=floor(epsilon R) satisfies chi_d≤chi_R/2.

The event

\[
\mathcal E_R=\{|a|_\infty\le R,\quad d_R<|b-a|_\infty\le R\}
\]

uses the original ordered source-pair law. On it a is in Lambda_R and b in Lambda_2R, so both original Gaussian factors have fixed positive lower bounds. Therefore

\[
\mathbb P_R(\mathcal E_R)
\ge cR^3(\chi_R-\chi_{d_R})/V_R\ge\eta>0.
\tag{NF7}
\]

No source is resampled on this event. Repeated endpoints are retained in the overall law and are simply absent from this lower-bound contribution. Likewise, for x in Lambda_2R, retaining y−x in Lambda_R in the original positive convolution gives F_R(x)≥c chi_R: all these y lie in Lambda_3R where w_R(y)≥exp(−27/2). This truncation estimates a sum from below; it does not replace the original source by a plateau.

Fix R and exhaust by genuine free outer boxes H, always using w_R restricted only to H. The event uses finitely many pairs, and the possible query set Lambda_2R is finite. Positive two-point convergence and Gaussian source summability give, for all sufficiently large H depending on this fixed R,

\[
\mathbb P_{R,H}(\mathcal E_R)\ge\eta/2,\qquad
F_{R,H}(x)\ge c\chi_R\quad(x\in\Lambda_{2R}),\qquad
V_{R,H}\le V_R.
\tag{NF8}
\]

There is no claimed uniform lower correlation estimate in boxes whose size is tied to R.

## 5. First-shell queries and the saturated row-energy bound

On the event in NF7, parity forces an odd-edge path in S from a to b. Select a path by a deterministic rule and retain its first vertex x_j at each radius j=0,…,d_R from a. A nearest-neighbor step changes the sup radius by at most one, and the reverse triangle inequality gives

\[
x_j\in S\cap\Lambda_{2R},\qquad
|x_i-x_j|_\infty\ge|i-j|.
\tag{NF9}
\]

These are distinct vertices. The path may go outside Lambda_2R after visiting the required shells; neither the proof nor the potential lower bound is applied to its entire trace.

Write A=chi_R/R^{3/2}≥c. For 1≤j≤d_R, the full-space envelope in NF6 and G≤1 imply

\[
\Gamma(j):=\sup_{|z|_\infty\ge j}G(z)
\le\min\{1,CA(1+j)^{-3/2}\}.
\tag{NF10}
\]

The constant outer branch chi_R/R³ of NF6 causes no failure of this supremum estimate: because j≤epsilon R, it is bounded by a fixed multiple of A(1+j)^−3/2 even for |z|>R. Splitting the sum at max{1,ceil((CA)^{2/3})} bounds it by C(1+A^{2/3}); beyond the split the tail integral is of the same order as the split length. Independently, the retained infrared bound gives the logarithmic estimate. Thus

\[
1+2\sum_{j=1}^{d_R}\Gamma(j)\le CD_R,
\qquad D_R=\min\{\log(2+R),1+\chi_R^{2/3}/R\}.
\tag{NF11}
\]

With v the indicator of the selected vertices, finite free-state domination and NF9–NF11 give

\[
v^{\mathsf T}G_Hv
\le(d_R+1)\left[1+2\sum_{j=1}^{d_R}\Gamma(j)\right]
\le C(d_R+1)D_R,
\]

whereas NF8 gives F_H·v≥c chi_R(d_R+1). Applying NF5 on the original event and using d_R+1≥epsilon R proves

\[
\delta_{R,H}\ge
c\frac{\chi_R^2R}{V_RD_R}
\ge c'\frac{\chi_R}{R^2D_R}.
\tag{NF12}
\]

For this fixed R, |M_{w_R}|≤sum_x w_R(x)<infinity uniformly in the outer boxes. Finite spin moment convergence and the absolutely summable degree-two and degree-four expansions imply convergence of V_{R,H} and the fourth moment, hence delta_{R,H}→delta_R. Passing this scalar inequality needs no infinite current-record law or localization input. Only after that passage does R vary along the fixed SQ sequence.

Finally A≥c implies D_R≤C A^{2/3}=C chi_R^{2/3}/R. Inserting this into NF12 proves NF1, including the final R^−1/2 floor. The powers, min direction, and dimension-three shell exponent are correct. This conclusion cannot be exported to a different dimension without replacing those spatial inputs.

## 6. Error absorption and the participation boundary

Native PC30 follows from NF1 and the already retained same-source BQ estimate: R^−1≤C delta_R²≤C delta_R^{2/3}, since 0<delta_R≤1. This algebra preserves BQ's entire original mask and its all-small-strength quantifier. This is an interface check against the previously retained BQ theorem, not a new complete BQ proof audit.

There is also a further correct combination with [posterior-strength-window.md](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/posterior-strength-window.md), frozen at **5,536 bytes**, SHA256 `ce37c22feb4795bd2419aa3658840edd1794ab76a3e2c1ceb71d3e03ec867961`, Git blob `278f3231b5b41bd3b34e7c5e42bc3bf0f35d62b7`. All 115 lines of that note were read. **This reviewer proposed its parameter optimization and authored the underlying PT tail theorem. Therefore this paragraph is not a nonauthor audit of SW or PT.** It checks only the additional use of independently audited NF1 in root's proposed absorption.

On the same source and SQ radii, put L_R=1+log R and
\(\alpha_R=R^{-1/3}L_R^{-1/2}\). This schedule eventually lies in SW2 because R^−1/3≤a/3. SW8 and its Gaussian counterpart give the adopted premise

\[
0\le\frac{P_G-q_G}{\alpha_R^3V_R}
\le C\{\delta_R^{2/3}+L_RR^{-2/3}\},\qquad
0\le\frac{P_E-Q_{1,E}}{\alpha_R^3V_R}
\le C\{\delta_R^{2/3}+L_RR^{-2/3}\}.
\tag{NF13}
\]

NF1 gives delta_R^{2/3}≥cR^−1/3, so

\[
\frac{L_RR^{-2/3}}{\delta_R^{2/3}}
\le C L_RR^{-1/3}\longrightarrow0.
\]

In particular the ratio is bounded on a fixed large-scale tail. Consequently the exact added conclusion is

\[
\boxed{
0\le\frac{P_G-q_G}{\alpha_R^3V_R}\le C\delta_R^{2/3},
\qquad
0\le\frac{P_E-Q_{1,E}}{\alpha_R^3V_R}\le C\delta_R^{2/3}.
}
\tag{NF14}
\]

Here the Gaussian experiment still has its original Ising prior; q_G is its complete linear benchmark, and Q_{1,E} is the original-mask complete adaptive linear benchmark. The source, half-Binder convention, selected sequence and schedule coincide. The native floor adds no observation or mask alteration. The extra remainder is in fact of smaller order than the displayed Binder term, with a deterministic comparison uniform on this SQ tail.

No mathematical repair to native PC20–PC30 is required. The additional absorption is correct, with the participation limit just stated. It improves the form of an upper estimate; neither NF1 nor NF14 supplies a positive complete nonlinear gain, positive limiting Binder defect, fixed-power field normalization, full-sequence convergence or conformal covariance. No commits, forum messages, changes to another unit, or numerical proof claims accompany this review.
