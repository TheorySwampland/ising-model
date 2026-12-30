> Publication status — Ising 3.3.3 batch 128: adopted after one complete independent NI review, PASS with zero mandatory and unresolved findings, accepted after the author's full review readback. The frozen author text below preserves its historical pending-review and pending-SIE-attribution status; later SIE v2 and final review are recorded separately without changing this proof.

# Initial Gaussian likelihood moments on the existing positive-density scale sets

SUI-v1 author candidate. Unit Ising 3.3.3. Sole author of this new composition: coordinating /root. Pending a complete independent nonauthor review. The original non-Gaussian conformal-limit problem remains OPEN.

The existing SD selector can replace the H envelope for a weaker but still strictly superlinear range of original four-mark likelihood moments. The proof combines SD's actual relative susceptibility bound, SIE's annular covariance calibration, and the already published IM/PR axial propagation and Gaussian integration mechanisms. The new point is this no-H composition on SD's specified real-scale set, with its exact exponent range. None of these source mechanisms is claimed new.

## 1. Original definitions and theorem

Use the prescribed critical free zero-field nearest-neighbor Ising state on Z³. At every real R>=1 let
\[
 w_R(a)=e^{-|a|_2^2/(2R^2)},\quad
 X_R=\sum_a w_R(a)\sigma_a,\quad
 F_R(a)=\sum_b w_R(b)G(a-b),\quad
 \lambda_R=F_R(0),\quad V_R=EX_R^2.
 \tag{SUI1}
\]
Write q(n)=G(ne_1), chi_r=sum_{|z|_infinity<=r}G(z), and Xi(R)=sum_z exp(-|z|²/(4R²))G(z). All source weights and normalizers are the complete original ones.

Fix a selection parameter 0<eta<1, not an asserted anomalous dimension. Take exactly SD's existing set E_eta, the union of [2^j,2^(j+1)) over the strict records of log_2 Xi(2^j)-eta j. Its paid properties are
\[
 \underline d_{\log}(E_\eta)\ge\frac{1-\eta}{3-\eta},
 \qquad
 \frac{\Xi(s)}{\Xi(R)}\le4^\eta(s/R)^\eta
 \quad(R\in E_\eta,\ 1\le s\le R).
 \tag{SUI2}
\]
No new selector, intersection of selectors, or arbitrary sequence is introduced.

Define the original probabilities and positive densities
\[
 \begin{gathered}
 \pi_R(a,b)=w_aw_bG_{ab}/V_R,\quad
 \rho_R(a)=w_aF_R(a)/V_R,\quad \nu_R=\rho_R\otimes\rho_R,\\
 T_R(a,b)=\frac{F_R(a)F_R(b)}{V_RG_{ab}}=\frac{d\nu_R}{d\pi_R},
 \quad r_R=T_R^{-1},\quad
 Z_R(a,b)=\frac{E(\sigma_a\sigma_b X_R^2)}{G_{ab}V_R},\\
 P_{U,R}=\pi_R\otimes\pi_R,\quad
 \xi_R(a,b,x,y)=\frac{g_4(a,b,x,y)}{G_{ab}G_{xy}},\quad
 c_R=E_{P_{U,R}}\xi_R,\quad Q_{0,R}=(\xi_R/c_R)P_{U,R}.
 \end{gathered}
 \tag{SUI3}
\]
All four physical marks remain ordered, including every coincidence. The two-point path bound makes every denominator positive. The old GKS/Lebowitz identities give max(1,T_R)<=Z_R<=1+2T_R, xi_R>=1, and 1<=c_R<=3.

Put gamma=3-eta and p_eta=3/gamma. The claimed selected-scale bounds are
\[
 \sup_{R\in E_\eta} E_{\pi_R}T_R^p
 +\sup_{R\in E_\eta} E_{\pi_R}Z_R^p<\infty
 \quad\text{for each fixed }1\le p<\infty,
 \tag{SUI4}
\]
\[
 \sup_{R\in E_\eta}E_{\nu_R}r_R^p<\infty,\qquad
 \sup_{R\in E_\eta}E_{P_{U,R}}\xi_R^p<\infty
 \quad(1\le p<p_\eta).
 \tag{SUI5}
\]
At the endpoint the same proof gives only
\[
 E_{\nu_R}r_R^{p_\eta}\le C_\eta\log(2+R),\qquad
 E_{P_{U,R}}\xi_R^{p_\eta}\le C_\eta[\log(2+R)]^2.
 \tag{SUI6}
\]
These are upper estimates, with no claim of endpoint divergence or optimality. For eta=1/2 the existing set has lower logarithmic density at least 1/5 and SUI5 holds for p<6/5. For any one fixed 1<p<3/2 one may instead choose eta with 3-3/p<eta<1; SUI5 then holds on that corresponding positive-density set. This does not produce one fixed set carrying all p<3/2.

## 2. Paid inputs and the weaker relative pointwise envelope

The original MMS inequalities give q(|z|_1)<=G(z)<=q(|z|_infinity), with q nonincreasing. The elementary SIE source estimates give q(n)<=C chi_n/n³ for integer n>=1 and
\[
 \Xi(R)\asymp\chi_{\lfloor R\rfloor}\asymp\lambda_R,\qquad
 V_R\asymp R^3\lambda_R,\qquad
 \lambda_Rw_R(a)\le F_R(a)\le\lambda_R,\qquad
 \rho_R(a)\le C R^{-3}w_R(a).
 \tag{SUI7}
\]
These comparisons hold at all real R>=1; IM supplies the exact row inequalities. The critical lower bound lambda_R>=cR is sufficient below. No susceptibility exponent above one is assumed.

For 1<=d=|z|_infinity<=R, q(d)<=C chi_d/d³ and SUI2 give
G(z)<=C_eta lambda_R R^{-eta}d^{eta-3}. For d=0, G(0)=1 is bounded by C_eta lambda_R R^{-eta}, using lambda_R>=cR and R>=1. For d>R, use q(floor R)<=C lambda_R/R³, with floors absorbed as before. Thus
\[
 G(z)\le C_\eta\frac{\lambda_R}{R^3}
 \left[1+\left(\frac R{1+|z|_\infty}\right)^\gamma\right]
 \quad(z\in\mathbb Z^3,\ R\in E_\eta).
 \tag{SUI8}
\]
Equivalently the inner branch can omit the one after increasing the constant, and the outer branch can omit the singular factor. This is a weaker envelope than IM-H's exponent 3/2. It is derived on the actual SD family rather than assumed on all scales.

## 3. Annular calibration and original-lattice lower envelope

The following is the SIE annular calibration at general fixed eta, followed by IM's credited axial secant argument. Fix c_chi>0 with chi_R>=c_chi Xi(R). Choose 0<epsilon<=1/4 such that exp(3/4)4^eta epsilon^eta<=c_chi/2. For sufficiently large R in E_eta, put n=floor(epsilon R)>=epsilon R/2. Since chi_n<=exp(3/4)Xi(n), SUI2 implies
\[
 \chi_R-\chi_n\ge(c_\chi/2)\Xi(R).
 \tag{SUI9}
\]
Upper MMS bounds all points of Q_R outside Q_n by q(n). There are at most 27R³ such points; hence q(n)>=c_0 lambda_R/R³.

Take the even integer m=2 floor(epsilon R/4). Once R>=8/epsilon, epsilon R/4<=m<=epsilon R/2<=n and m/2>=epsilon R/8. Monotonicity gives q(m)>=q(n), while q(m/2)<=C chi_{m/2}/(m/2)^3<=C_epsilon lambda_R/R³. Therefore
\[
 q(m)\ge c_0\lambda_R/R^3,\qquad q(m/2)/q(m)\le K
 \tag{SUI10}
\]
for a fixed K>=1.

The primary axial representation, already used in IM and checked here against ADC v4 Appendix A.3, is q(j)=int_[0,1] t^j dmu(t) with mu>=0. Only the axial single-site transverse test is used. Holder gives log convexity for positive real exponents; the integer path bound supplies positivity. Consequently, for any integer k>=m,
\[
 \log q(k)\ge\log q(m)+\frac{2(k-m)}m
                  [\log q(m)-\log q(m/2)].
\]
For k<m use monotonicity. Lower MMS then proves
\[
 G(z)\ge c_\eta\frac{\lambda_R}{R^3}
             e^{-C_\eta|z|_1/R}
 \quad(z\in\mathbb Z^3,\ R\in E_\eta,\ R\ge R_\eta).
 \tag{SUI11}
\]
This is an estimate in the unchanged infinite lattice. It is not an estimate in an adaptively deleted graph.

Retaining b in Q_R in the positive sum defining F_R(a), exactly as in PR7, gives the stronger row lower bound
\[
 F_R(a)\ge c_\eta\lambda_R e^{-C_\eta|a|_1/R}.
 \tag{SUI12}
\]
Every retained b has w_R(b)>=e^{-3/2}, |a-b|_1<=|a|_1+3R and there are at least cR³ such b. Only this lower-bound sum is restricted; the source in SUI1–SUI3 remains full.

## 4. Forward and reverse pair moments

From SUI7 and SUI11,
\[
 T_R(a,b)\le C_\eta e^{C_\eta|a-b|_1/R}.
 \tag{SUI13}
\]
Use the exact old change of measure E_pi T^p=E_nu T^{p-1} for p>1. The Gaussian upper bound for rho and |a-b|_1<=|a|_1+|b|_1 reduce this expectation to a product of two sums
R^-3 sum_a exp(-|a|²/(2R²)+C_{eta,p}|a|_1/R).
Young's inequality leaves exp(-|a|²/(4R²)) times a fixed constant. Each lattice sum is at most CR³ for every real R>=1. This proves the first SUI4 estimate on R>=R_eta; the exact GKS/Lebowitz bound for Z proves the second. The case p=1 uses normalization and c_R<=3. This is IM's integration mechanism with the newly verified scale family.

For the reverse density combine SUI7–SUI8 and SUI12:
\[
 r_R(a,b)\le C_\eta e^{C_\eta(|a|_1+|b|_1)/R}
 \left[1+\left(\frac R{1+|a-b|_\infty}\right)^\gamma\right].
 \tag{SUI14}
\]
Multiply its p-th power by the two Gaussian marginal upper bounds, absorb the linear exponents as above, and set d=a-b. Square completion gives
\[
 E_{\nu_R}r_R^p\le C_{\eta,p}R^{-3}
 \sum_{d\in\mathbb Z^3}e^{-|d|_2^2/(8R^2)}
 \left[1+\left(\frac R{1+|d|_\infty}\right)^{\gamma p}\right].
 \tag{SUI15}
\]
The shifted Gaussian sum over a is bounded by CR³ uniformly in the half-integer center; this is the same full-source double sum as PR11–13, now with exponent gamma p.

Outside |d|_infinity<=R, the singular factor is at most one. Inside it, including d=0, the remaining contribution is bounded by
C R^{gamma p-3} sum_{j=0}^{floor R}(1+j)^{2-gamma p}.
For gamma p<3 this is bounded uniformly. At gamma p=3 it is at most C log(2+R). Thus the first parts of SUI5–SUI6 follow. Constants may diverge when p approaches p_eta; no uniform endpoint passage is used.

## 5. The four-mark likelihood under its original two-pair prior

This step controls xi directly under P_U, including crossed coincidences. Lebowitz gives xi<=1+U+U', where
U=G_ax G_by/(G_ab G_xy) and U'=G_ay G_bx/(G_ab G_xy).
For p>1 it suffices to bound each p-th moment of these nonnegative ratios. Exact cancellation of the original two-pair weights gives
\[
 E_{P_U}U^p
 =V_R^{-2}\sum_{a,b,x,y}
 w_aw_bw_xw_y\,G_{ax}^pG_{by}^p
 (G_{ab}G_{xy})^{1-p}.
 \tag{SUI16}
\]
This is an identity of nonnegative sums, so it can be used before finiteness has been established. No pair of marks is assumed distinct.

Put A_R=lambda_R/R³. The lower bound SUI11 gives
(G_ab G_xy)^{1-p}<=C_{eta,p} A_R^{-2(p-1)}
exp[C_{eta,p}(|a-b|_1+|x-y|_1)/R].
Every endpoint occurs once in this linear exponent. The four Gaussian weights absorb it separately, leaving a constant times
exp[-(|a|²+|b|²+|x|²+|y|²)/(4R²)].
The remaining crossed sums factor into (a,x) and (b,y), so
\[
 E_{P_U}U^p
 \le \frac{C_{\eta,p}A_R^{-2(p-1)}}{V_R^2}\,J_{p,R}^2,\qquad
 J_{p,R}=\sum_{a,x}
       e^{-(|a|^2+|x|^2)/(4R^2)}G(a-x)^p.
 \tag{SUI17}
\]
Factorization is a manipulation of these deterministic positive sums, not an independence statement under Gamma or Q_0.

Using square completion and SUI8 gives
\[
 J_{p,R}\le C_{\eta,p}A_R^p R^3
 \sum_z e^{-|z|^2/(8R^2)}
 \left[1+\left(\frac R{1+|z|_\infty}\right)^{\gamma p}\right]
 \le
 \begin{cases}
 C_{\eta,p}A_R^pR^6,&p<p_\eta,\\
 C_\eta A_R^{p_\eta}R^6\log(2+R),&p=p_\eta .
 \end{cases}
 \tag{SUI18}
\]
This is exactly the shell sum from SUI15, with its onsite and exterior contributions retained. Since V_R is comparable to A_R R^6, substitution in SUI17 cancels every power of A_R and R. The result is a constant for p<p_eta and C log²(2+R) at p=p_eta. The same argument applies to U'. The inequality (1+U+U')^p<=3^{p-1}(1+U^p+(U')^p) proves the remaining SUI5–SUI6. For p=1 the original identity E_PU xi=c_R<=3 is sufficient.

The estimates concern the full xi, not only its bounded sector in SIE. In particular, for every fixed 1<p<p_eta,
\[
 E_{P_{U,R}}\big[\xi_R1_{\{\xi_R>L\}}\big]
 \le C_{\eta,p}L^{1-p}\quad(L\ge1,\ R\in E_\eta).
 \tag{SUI19}
\]
The tail exponent follows pointwise from xi<=L^(1-p)xi^p on xi>L. It is a uniform-integrability bound on that exact selected family, with no condition on delta_R.

## 6. Bounded real scales and source passage

The preceding arguments use R>=R_eta. The remainder 1<=R<=R_eta can be paid directly, uniformly over that whole real interval. Write t=tanh beta_c>0. The path comparison gives G(a-b)>=t^{|a-b|_1}, and retaining b=0 gives F_R(a)>=t^{|a|_1}. Meanwhile V_R>=1, F_R(a)<=W_{R_eta} and V_R<=W_{R_eta}², where W_s=sum_a w_s(a). Thus T, r and xi are bounded by fixed constants times exponentials linear in the endpoint distances, uniformly on the bounded R interval. Their relevant priors have at most a fixed constant times the product of w_{R_eta} at their endpoints. Gaussian summation makes every fixed finite moment finite uniformly there. Also Z<=1+2T. Increasing the constants proves the stated bounds for all R in E_eta.

All arguments take place at fixed real R in the already defined infinite critical spin state. Each source sum is bounded by its l1 norm. Correlation and positive summand rearrangements use Tonelli; finite source truncations pass by dominated convergence. The higher powers of density are controlled by the explicit complete sums above, rather than by an unjustified interchange of growing scale and source cutoff. There is no new global-current convergence theorem in SUI.

## 7. Exact common-kernel consequence and the remaining gap

For any probability kernel K_R(U;domega), use literally the same conditional kernel with the priors P_U and Q_0 in SUI3. On the marked whole records the density is xi_R/c_R. Its p-moment for 1<p<p_eta is bounded by SUI5. The reverse density c_R/xi_R is pointwise at most three, an all-real fact. Therefore for any common measurable 0<=H<=1,
\[
 E_{Q_0K}H\le C_{\eta,p}(E_{P_UK}H)^{1-1/p},
 \qquad E_{P_UK}H\le3E_{Q_0K}H .
 \tag{SUI20}
\]
Holder proves the first inequality using H^{p/(p-1)}<=H, and direct density domination proves the second. H may depend on a complete history generated by that common kernel. Hiding marks replaces the density by its conditional expectation under the correct reference law and contracts its p-th moment.

This is PR's established common-kernel lifting principle. It does not say that the original NS sourced-plus-vacuum kernel and the four-source proper-Q kernel are equal. A change of current sources, adaptive deletion law, terminal conditioning or completed response weight needs its own comparison. The all-finite initial Z bound does not control a later Z_k or its accumulated response; IM's original warning still applies.

The improvement over the cited H results is the actual positive-density family on which initial integrability is now paid, using a weaker p range for the reverse and four-mark densities. The new theorem supplies no all-real uniform bound, no prescribed subsequence intersection, no inverse remaining-source estimate, no late SSW chi estimate and no positive lower bound on the four-point deficit. It cannot turn a positive-density initial result into the original unique full-real fixed-power field limit.

## 8. Source and role boundary

SD supplies SUI2 with its exact real intervals and density. SIE supplies the annular core-calibration mechanism; SUI9–10 give its general fixed-eta application explicitly. IM supplies the positive axial propagation, exact initial density/Z identities and forward Gaussian moment mechanism. PR supplies the exponential row estimate, reverse shell integration and common-kernel lifting, with its original forward-lifting contributor retained. SL supplies the already existing four-mark normalization and conditional H comparison for context. FVR retains its prior separated-positive-probe/GKS credit through SIE; no FVR non-Gaussian anchor is used in SUI.

The proof of SUI16–18 is root's direct complete four-mark summation using the new selected envelope. Root supplied no part of SIE's prefreeze proof, and the present new consequence is not backdated into its independent review. No other agent received these new derivations before this author's new pair freeze. A later independent reviewer must assess this new composition rather than counting its authors' earlier roles as a review.

The eight published source bodies above were personally read in full, separately from the unpublished SIE pair, and bound to the actual source cutoff f5aa2cacc2449ef140ef65afbbece5e847924a1b, complete tree b7d366c134a8aa385bcbf6afb104110936c9581a. Their complete actual identities, read scopes and inherited boundaries are in the companion metadata.

- [SD](https://github.com/TheorySwampland/ising-model/blob/f5aa2cacc2449ef140ef65afbbece5e847924a1b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/scale-density.md), Git blob b0354a4e162e9373efef280f10a35c5fbd24708a.
- [SD-review](https://github.com/TheorySwampland/ising-model/blob/f5aa2cacc2449ef140ef65afbbece5e847924a1b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/msg/scale-density-review.md), Git blob 95a45b2d19e1e59ba26402b8b6fd2397b54253e8.
- [IM](https://github.com/TheorySwampland/ising-model/blob/f5aa2cacc2449ef140ef65afbbece5e847924a1b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/initial-gaussian-source-response.md), Git blob dcce50b03e3d44554820b73cd6cbe53f2b8e82dd.
- [IM-review](https://github.com/TheorySwampland/ising-model/blob/f5aa2cacc2449ef140ef65afbbece5e847924a1b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-p25-source-localization.md), Git blob d3f1919d789ad76d3a226295dcee45b41470dcda.
- [PR](https://github.com/TheorySwampland/ising-model/blob/f5aa2cacc2449ef140ef65afbbece5e847924a1b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/source-pair-reweighting-on-h-scales.md), Git blob b3467f8c0cd1e6358ab90ff813c07cbc6deb561c.
- [PR-review](https://github.com/TheorySwampland/ising-model/blob/f5aa2cacc2449ef140ef65afbbece5e847924a1b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-source-pair-reweighting-on-h-scales.md), Git blob bb58815e273133822d55ab751e7d8711dfa902ed.
- [SL](https://github.com/TheorySwampland/ising-model/blob/f5aa2cacc2449ef140ef65afbbece5e847924a1b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/source-prior-localization-batch21.md), Git blob db2694e4501e952f2ca0040b5a9801267053cbd4.
- [SL-review](https://github.com/TheorySwampland/ising-model/blob/f5aa2cacc2449ef140ef65afbbece5e847924a1b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-source-prior-localization-batch21.md), Git blob 7ca00e9444124ba0230a46c8c49071e2e08c01dd.

SIE's exact frozen v1 main is [Git blob 7f77374f741d9d3d3fefb09df776b5c28209d470](https://api.github.com/repos/TheorySwampland/ising-model/git/blobs/7f77374f741d9d3d3fefb09df776b5c28209d470), with companion a6d853951a02ac2991ab0a89e3cfcb7031f9309d. Both complete actual bodies were read after their author's freeze. At this SUI draft formation SIE has a required attribution-only amendment A1 pending; no future publication or final SIE review is assumed. The used covariance/calibration steps are explicitly reconstructed in SUI2 and SUI7–12, so no unproved SIE history or overlap consequence is a premise. SIE v1 and the actual amendment history must remain intact.

The axial primary input is [Aizenman–Duminil-Copin, arXiv:1912.07973v4, Appendix A.3, Proposition A.6](https://arxiv.org/html/1912.07973v4#A1.SS3). Root directly read the complete displayed statement and finite-tube proof, renderer lines 1487–1560, before freezing SUI. Only the delta transverse test giving a positive axial moment measure is used; no off-axis scalar spectral positivity or full-paper audit is asserted.

Root also personally read the complete FVR/NMS mains and reviews for SIE's predecessor comparison. FVR's unconditional tools receive their source credit; NMS's defect-normalized measure and separate selector are not SUI inputs. These extra readings are source-attribution checks, with zero new ancestor review votes.

No mathematical code, numerical experiment, simulation, symbolic checker, enumeration or received helper was executed. Self-written text, UTF-8/hash and actual Git tree/blob operations preserve identities only. The fixed pure-power normalization, full-grid S' law and Schwartz moments, non-Gaussianity, uniqueness, OS/Euclidean/clustering hierarchy and full Mobius/SCT target remain OPEN.

