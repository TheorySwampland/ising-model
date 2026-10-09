# Relative pinned-remainder geometry on the original SQ scale neighborhoods

Ising 3.3.3; transport_review; author candidate, 2026-10-09 UTC. Root assigned the whole-defect question and supplied no proof. The old-source preparation and subsequent SMC supplement froze separately before this manuscript. A complete nonauthor review is required. The original non-Gaussian conformal-limit problem remains OPEN.

The result below pays a relative comparison left outside RF's unconditional additive estimate. On the original SMC SQ list, and on its neighborhoods of any fixed multiplicative width, the full four-defect label law and the full pinned-third-cumulant remainder label law are close in exponentially weighted total variation. Their original-variance logarithmic source fluxes differ by an absolutely integrable error on that same union of neighborhoods. This does not bound their common drift from below, fill gaps between selected scales, or produce a positive defect amplitude. These label laws are deterministic cumulant-weighted probabilities, not original P/proper-Q current priors or conditional physical-spin records.

## 1. Actual objects, old inputs and the positive mixture

Use the prescribed zero-field critical free nearest-neighbor Ising state on Z³. At every real R≥1 keep the complete source w_R(x)=exp(−|x|²/(2R²)), X_R=sum_x w_R(x)σ_x, V_R=EX_R², F_R(a)=E(X_Rσ_a), lambda_R=F_R(0), K_R=−κ₄(X_R) and delta_R=K_R/(2V_R²). Let D=R∂_R. For an ordered physical tuple u=(a,b,c,d), including all collisions, set
\[
 W(u)=-\kappa_4(\sigma_a,\sigma_b,\sigma_c,\sigma_d),\quad
 A(u)=G_{ab}G_{ac}G_{ad},\quad H(u)=W(u)-2A(u)\ge0.
 \tag{PRF1}
\]
Here H(u) is minus the third cumulant of b,c,d after conditioning the deterministic spin σ_a to be +1. The equality and sign are the old LCN/pinned-GHS identity, also justified by SPT's pure-spin repeated-port theorem in RF2. We do not use a coincident-source version of SPT's distinct-port current remainder.

Retain the old sums and normalization:
\[
 T_R=\sum_u w_R^{\otimes4}(u)A(u)=\sum_a w_R(a)F_R(a)^3,\quad
 P_R=\sum_u w_R^{\otimes4}(u)H(u),\quad
 K_R=2T_R+P_R,
 \quad\eta_R=T_R/V_R^2,\quad\zeta_R=P_R/(2V_R^2).
 \tag{PRF2}
\]
Thus delta_R=eta_R+zeta_R. P_R denotes this deterministic pin-cumulant sum only. The first slot is the designated pin; A and H need not be symmetric under exchanging that slot with another one, even though W is symmetric.

All three sums are strictly positive at every fixed R. T_R>0 is immediate. To see P_R>0 without assuming a macroscopic bound, take two nearest neighbors a,b and write g=G_ab. Ferromagnetic comparison and finite energy give tanh(beta_c)≤g≤tanh(6beta_c)<1: for the upper bound condition σ_a on all other spins and use its six neighbors. Under the deterministic pin at a, the repeated third cumulant of σ_b is −2g(1−g²), so H(a,b,b,b)=2g(1−g²)>0. Its four Gaussian weights are positive. This is only a finite strictness certificate and is already contained in the old LCN diagonal mechanism.

Define probabilities on the same countable ordered quadruple space:
\[
 \Pi_R^4(u)=\frac{w_R^{\otimes4}(u)W(u)}{K_R},\quad
 \Pi_R^{\rm star}(u)=\frac{w_R^{\otimes4}(u)A(u)}{T_R},\quad
 \Pi_R^{\rm pin}(u)=\frac{w_R^{\otimes4}(u)H(u)}{P_R},\quad
 r_R=\frac{2T_R}{K_R}=\frac{\eta_R}{\delta_R}\in(0,1).
 \tag{PRF3}
\]
Coefficientwise PRF1 gives the exact positive mixture
\[
 \Pi_R^4=r_R\Pi_R^{\rm star}+(1-r_R)\Pi_R^{\rm pin}.
 \tag{PRF4}
\]
No original current law is replaced by any of these probabilities. All physical labels and the designated pin remain visible; no quotient by permutations is taken.

Write S_R(u)=(|a|²+|b|²+|c|²+|d|²)/R² and ell_R=log(2+R). The old inputs used quantitatively are
\[
 \eta_R\asymp\lambda_R/R^3\le C/R,
 \quad 0\le\mathfrak t_R:=DT_R/V_R^2\le C\eta_R,
 \quad E_{\Pi_R^4}e^{S_R/4}\le81,
 \quad E_{\Pi_R^2}e^{S_{2,R}/4}\le9.
 \tag{PRF5}
\]
The first two are RF5–8 with the original variance and infrared bound. The last two are GHSC9: Pi_R²(a,b)=w_R(a)w_R(b)G_ab/V_R and S_(2,R)(a,b)=(|a|²+|b|²)/R². This is its original pair covariance-weighted spatial law, not a new selected-pair prior. RF's absolute integral of mathfrak t does not itself control mathfrak t/delta.

## 2. Same-SQ relative smallness on fixed-width neighborhoods

Let S be exactly the retained original record/quasirecord SQ list in SMC: R=floor(n/16), with its fixed positive selected amplitude and fixed past-envelope constant. The adopted theorem SMC5 gives
\[
 \delta_R\ge c R^{-2/5}\ell_R^{-7/5},\qquad R\in\mathcal S
 \text{ sufficiently large}.
 \tag{PRF6}
\]
This premise is not an all-real lower bound or a selector preserving another scale family. SMC's exact full-source variance and half-normalized deficit agree with PRF2.

The already proved GHSC26 source-derivative identity and Jensen applied to PRF5 give, at every real s≥1,
\[
 D\log\delta_s=E_{\Pi_s^4}S_s-2E_{\Pi_s^2}S_{2,s},\qquad
 |D\log\delta_s|\le L_0,
 \quad L_0=4\log81+8\log9.
 \tag{PRF7}
\]
The displayed L_0 is a convenient nonoptimal constant. In particular delta_s≥Lambda^(−L_0)delta_R whenever R/Lambda≤s≤Lambda R, with s,R≥1. This is a use of old amplitude-independent spatial moments, not a new derivative theorem or differentiation of an asymptotic bound.

Fix any finite Lambda>1 once and for all, and use the deterministic Borel set
\[
 \mathcal U_\Lambda
 =\bigcup_{R\in\mathcal S}[\max(1,R/\Lambda),\Lambda R].
 \tag{PRF8}
\]
For sufficiently large s in this set, choose any witnessing R. Since R and s are within a fixed factor, PRF6–7 imply
\[
 \delta_s\ge c_\Lambda s^{-2/5}\ell_s^{-7/5},\qquad
 r_s+\frac{\mathfrak t_s}{\delta_s}
 \le C_\Lambda s^{-3/5}\ell_s^{7/5}=:\varepsilon_\Lambda(s).
 \tag{PRF9}
\]
Constants may depend on Lambda and the fixed SQ constants, never on the witnessing radius. Overlapping neighborhoods incur no sum or multiplicity factor. This is not a claim outside their union. In particular r_s≤1/2 throughout its sufficiently large part. On S itself the same estimate follows directly from PRF5–6.

## 3. Full weighted label-law comparison and logarithmic flux

There is a fixed finite C_star such that
\[
 E_{\Pi_s^{\rm star}}e^{S_s/4}=T_{\sqrt2s}/T_s\le C_{\rm star},\qquad s\ge1.
 \tag{PRF10}
\]
Indeed RF5 gives T_s comparable to s³lambda_s³, and the old Gaussian spectral dilation gives lambda_(sqrt(2)s)≤2^(3/2)lambda_s. This proves the bound without differentiating the comparison. From PRF4, for s in the large part of U_Lambda,
\[
 \Pi_s^{\rm pin}\le(1-r_s)^{-1}\Pi_s^4,\qquad
 E_{\Pi_s^{\rm pin}}e^{S_s/4}\le162.
 \tag{PRF11}
\]
For a signed measure nu on ordered quadruples define its weighted absolute mass by sum_u exp(S_s(u)/4)|nu(u)|. The exact mixture now proves
\[
 \begin{split}
 \operatorname{TV}(\Pi_s^4,\Pi_s^{\rm pin})&\le r_s,\\
 \sum_u e^{S_s(u)/4}|\Pi_s^4(u)-\Pi_s^{\rm pin}(u)|
 &\le(C_{\rm star}+162)r_s\le C_\Lambda s^{-3/5}\ell_s^{7/5}.
 \end{split}
 \tag{PRF12}
\]
TV denotes the supremum over events, while the second line uses full absolute mass, so there is no hidden factor-two convention. This comparison concerns the entire original Gaussian quadruple space; it is not restricted to repeated tuples, a finite window or a bounded test. Every fixed polynomial in the scaled positions is controlled by its displayed exponential weight. It also gives uniform pinned spatial tails on these scales, by PRF11, but no lower amplitude for K or P.

Termwise source differentiation at fixed s gives Dlog P_s=E_(Pi_pin) S_s, just as the old identity gives Dlog K_s=E_(Pi4) S_s. Therefore the original-variance logarithmic fluxes obey
\[
 \left|D\log\zeta_s-D\log\delta_s\right|
 =\left|E_{\Pi_s^{\rm pin}}S_s-E_{\Pi_s^4}S_s\right|
 \le C r_s\le C_\Lambda s^{-3/5}\ell_s^{7/5},
 \qquad s\in\mathcal U_\Lambda\text{ sufficiently large}.
 \tag{PRF13}
\]
The two negative terms −2Dlog V_s cancel in the difference; neither is discarded from its own flux. No assumption that delta is bounded below by a fixed constant is used.

Consequently, for all sufficiently large real r,
\[
 \int_{\mathcal U_\Lambda\cap[r,\infty)}
 \left(\left|D\log\zeta_s-D\log\delta_s\right|
       +\frac{\mathfrak t_s}{\delta_s}\right)\frac{ds}{s}
 \le C_\Lambda r^{-3/5}\ell_r^{7/5}.
 \tag{PRF14}
\]
To check the tail, enlarge the integration set to [r,infinity), substitute s=ru, and use ell_(ru)≤ell_r+log u≤ell_r(1+log u) for r≥1. The remaining integral of u^(−8/5)(1+log u)^(7/5) is finite. There is no enumeration of intervals, assumption of disjointness or bounded gaps in S. At Lambda fixed, PRF14 is an absolute-integrability payment on the specified union only.

## 4. A strict boundary to transferring the old seminorm argument

One should not prove PRF11 by assigning GHSC's positive-cone seminorm directly to P^(1/4). This fails even for deterministic finite sources in the same actual critical spin state. Take distinct neighboring a,b, g=G_ab in (0,1), and source v=u e_a+z e_b with u,z≥0. Direct repeated-spin algebra and PRF2 give
\[
 \begin{split}
 K(v)&=2(u^4+z^4)+8g(u^3z+uz^3)+12g^2u^2z^2,\\
 2T(v)&=2(u^4+z^4)+(6g+2g^3)(u^3z+uz^3)+12g^2u^2z^2,\\
 P(v)&=2g(1-g^2)(u^3z+uz^3).
 \end{split}
 \tag{PRF15}
\]
Thus P(e_a)=P(e_b)=0 but P(e_a+e_b)>0. Positive-cone subadditivity of P^(1/4) is impossible. Equivalently, convolution of e_a with the probability (delta_0+delta_(b−a))/2 yields positive P although P(e_a)=0. This is an exact probe calculation in the original state, not a replacement graph or a statement that the full Gaussian R-family violates a particular monotonicity. The general pin decomposition is old; this calibration only prevents misuse of the K-seminorm mechanism. PRF10–12 instead retain the star term and use its measured small mixture mass.

## 5. Remaining gap, limits and attribution

PRF13–14 do not lower-bound either common logarithmic flux. Along any connected interval contained in U_Lambda their integrated difference is controlled, but no bound for the integral across its complement follows. The fixed SQ list is not known here to have bounded multiplicative gaps. Nor does a small difference rule out both fluxes having a negatively divergent primitive. On an original SQ collapse branch, zeta_s/delta_s=1−r_s tends to one; this is consistent with both normalized quantities tending to zero. No native current capture, current-loop compensation, physical-spin kernel or four-to-two-current transfer is paid.

All pin and repeated-spin formulas hold first with fixed marks in finite free zero-field models. The prescribed fixed-mark free limit precedes full Gaussian summation at fixed real R. The pin event always has probability one half. Nonnegative coefficients and bounded spin moments justify Tonelli and source truncation; Gaussian domination on compact R intervals justifies derivatives of P and the other sums. The infinite upper limit in PRF14 is taken only after a uniform bound on its stated deterministic integration set. The two-site calibration is a marginal of this same prescribed infinite spin state and changes no assertion about the original full Gaussian source.

RF owns the additive star-flux bound and exact endpoint bookkeeping. LCN/pinned-GHS and SPT own the decomposition/sign; TH owns the old static root floor. SMC5 owns the nontrivial same-SQ lower bound on the full deficit; GHSC owns the uniform label moments, bounded original logarithmic drift and K positive-source comparison. Their combination here pays the quantitative full pinned-law approximation and relative flux error on fixed-width original SQ neighborhoods. No global novelty claim is made. The initial weaker idea of using GW's Hölder scale comparison was superseded by the already available stronger GHSC bound; no new GW mechanism is claimed.

Root received progress formulas after their independent derivation but supplied no proof step. Source roles and actual retained/fresh reading are recorded separately. No mathematical program, enumeration, simulation, received helper or new remote/primary request was executed. Metadata copies and hashes are not mathematical verification. All old freezes remain unchanged; this candidate awaits a complete nonauthor review.
