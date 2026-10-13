# UHT: uncapped high-load mass and original-probability costs

**Ising 3.3.3; sole new-proof author /root. UHT-v1 author candidate.** This manuscript composes the already closed ULB, SPL and peer336 OHT1 contracts. It has zero independent-review votes at formation. Its conclusions are upper costs and necessary consequences of a hypothetical positive score. No positive score or solution of the original conformal-limit problem is claimed.

## 1. Original experiment and statement

At every real R>=1 use the critical free zero-field nearest-neighbor Ising model on Z3, its full Gaussian w_R(z)=exp(-|z|²/(2R²)), original covariance G, and original units
\[
 F_a=\sum_z w_zG_{az},\quad \lambda=F_0,\quad
 V=\sum_aw_aF_a,\quad \kappa^2=\lambda^2/V,\quad
 \pi_R(a,b)=w_aw_bG_{ab}/V .
 \tag{UHT1}
\]
Keep the two independent ordered priors pi_R(a,b)pi_R(x,y), the actual sourced first current with source a triangle b and vacuum second current, and the original physical-kernel extension. Denote the two laws by P_R and bar P_R. The original likelihood is
\[
 \xi_R=\frac{g(a\triangle b\triangle x\triangle y)}{G_{ab}G_{xy}},
 \qquad 1\le\xi_R,\qquad E_{P_R}\xi_R\le3 .
 \tag{UHT2}
\]
All repeated labels, positive even counts and Gaussian tails remain. No selected measure below is normalized.

Use ULB's finite complete raw generating-root K and its complete record mathscr K, including the four marks, both internal integer arrays and the two zero cut arrays. The ordinary completed pool E includes queried-zero endpoints, and X=W_E/lambda is measurable in mathscr K. It is not W_K/lambda. The nominal policy and the generating root are blind to the independent target pair (x,y).

Weights in this paper obey
\[
 j_R\ge0,\quad j_R\text{ is }\mathscr K\text{-measurable},
 \quad j_R\le\xi_R .
 \tag{UHT3}
\]
No fixed bound j<=B is assumed. A weight may depend on all four marks but not on the unrevealed exterior or physical colors. This analytic class does not expand the genuine RPF selector class or establish its whole-J comparison for new selectors.

For a mathscr K-measurable event A, define the original finite masses and nonnegative scores
\[
 \begin{split}
 \nu_R(A)&=E_{P_R}[j_R1_A],&
 \mu_R(A)&=E_{P_R}[j_RX_R1_A],\\
 C_R(A)&=\frac2V E_{\bar P_R}[j_RX_R\mathfrak M_K1_A],&
 S_R(A)&=E_{P_R}[j_RX_R\Psi_R(K)1_A].
 \end{split}
 \tag{UHT4}
\]
Here mathfrak M_K is the unordered mass of pairs of distinct actual exterior augmented components joined through the actual root. Psi_R is ULB/OCP's hole spread score, with its original factor 1/V. Neither C_R nor S_R is the full J_R.

Set the original static pair cost and its logarithmic unit to
\[
 L_R=E_{\pi_R}d_{ab}^2,\qquad
 d_{ab}=\frac{F_aF_b}{VG_{ab}},\qquad
 \tau_R=1+\log L_R .
 \tag{UHT5}
\]
SPL proves 1<=L_R<=C_L R, so tau_R>=1 and tau_R<=C(1+log R). There are fixed positive model constants A_1,A_2, independent of R, j and A, such that
\[
 \boxed{C_R(A)^2\le A_1\tau_R^4\mu_R(A),\qquad
 C_R(A)^2\le A_2\tau_R^6\nu_R(A).}
 \tag{UHT6}
\]
If A is additionally target-blind, meaning it is a function of the generating pair, original currents and their nominal record without using the independent (x,y), then
\[
 \boxed{C_R(A)^4\le
       9A_2^2 L_R\tau_R^{12} P_R(A).}
 \tag{UHT7}
\]
Target-blindness is required only for this last statement. It is not imposed on j itself, and no exact target summation of j is performed.

## 2. Credited original-kernel comparisons

Let rho_R=V^{-1}sum_D W_D² for the complete augmented components of the unchanged full physical field. The OHT1 proof gives the pointwise bound
\[
 0\le 2\mathfrak M_K/V\le\rho_R .
 \tag{UHT8}
\]
Its justification precedes the source's use of j<=B. Conditional on a complete root record, the actual outside currents form the corresponding free-hole sample; restricting the original colors and coins gives its actual hole graph. All exterior components joined through K belong to one complete full augmented component. Their unordered pair mass is at most half that component's mass squared. Summing full component squares proves UHT8.

No density enters this statement. Thus its use here for j<=xi is not an extension of OHT's fixed-B moment estimate by fiat. The conditional law is still the complete-record law, not conditioning on the exposed pool alone. The source's comparisons do not turn rho into a mathscr K-measurable variable or into a hole-only field.

SPL2/23 directly pays the mixed first-power moments, for every separately fixed b,c>=0:
\[
 E_{\bar P_R}[\xi_R X_R^b\rho_R^c]
       \le C_{b,c}\tau_R^{\,2b+c}.
 \tag{UHT9}
\]
Only the fixed orders (1,2), (2,2), (1,1), (1,0) and (0,0) are needed here. It is not a second-power likelihood bound, nor a claim that all C_{b,c} are uniform in order. This statement applies in the actual joint law; no independence of pool and field is needed.

The exact target summation in SPL6 says, for every nonnegative target-blind H,
\[
 E_{\bar P_R}[\xi_R H]=E_{\bar P_R}[r_{ab}H],
 \quad r_{ab}=\frac{\langle\sigma_a\sigma_bM_w^2\rangle}{VG_{ab}}
       \le1+2d_{ab},\quad
 E_{\bar P_R}d_{ab}^2=L_R .
 \tag{UHT10}
\]
The expectation still retains the original sourced-current normalizer G_ab. In particular L_R is not E xi_R². Exact target summation for a target-dependent event or j would be invalid.

## 3. Proof of the two weighted mass costs

At fixed R, domination by xi and UHT9 shows that the nonnegative quantities required below are finite. UHT8 implies
\[
 C_R(A)\le E_{\bar P_R}[j_RX_R\rho_R1_A].
 \tag{UHT11}
\]
Apply Cauchy in the finite measure with density j_RX_R with respect to bar P_R:
\[
 \begin{split}
 C_R(A)^2
 &\le E[j_RX_R1_A]\,
             E[j_RX_R\rho_R^2 1_A]\\
 &\le\mu_R(A)\,
             E[\xi_RX_R\rho_R^2]
 \le C_{1,2}\tau_R^4\mu_R(A).
 \end{split}
 \tag{UHT12}
\]
The first factor is exactly the original P_R mass because the event and the weight are precolor and the extension has that base marginal. There is no conditional field-moment estimate.

Instead apply Cauchy in the finite measure with density j_R:
\[
 \begin{split}
 C_R(A)^2
 &\le E[j_R1_A]\,
             E[j_RX_R^2\rho_R^2 1_A]\\
 &\le\nu_R(A)\,
             E[\xi_RX_R^2\rho_R^2]
 \le C_{2,2}\tau_R^6\nu_R(A).
 \end{split}
 \tag{UHT13}
\]
Take A_1=C_{1,2} and A_2=C_{2,2}, increasing them if necessary to be strictly positive. Both inequalities hold also when the corresponding finite measure has zero mass, by the same nonnegative integral inequalities without division. This proves UHT6 for every mathscr K-measurable A, including target-dependent events.

## 4. Passing to ordinary probability with the actual fee

Assume now that A is target-blind. Dominate j by xi before summing the targets, and use UHT10:
\[
 \begin{split}
 \nu_R(A)
 &\le E[\xi_R1_A]
 =E[r_{ab}1_A]\\
 &\le P_R(A)+2E[d_{ab}1_A]
 \le P_R(A)+2\sqrt{L_R P_R(A)}
 \le3\sqrt{L_R P_R(A)} .
 \end{split}
 \tag{UHT14}
\]
The penultimate step is Cauchy in the original probability law. The last step uses L_R>=1 and 0<=P_R(A)<=1. This pays target-dependent selection by an upper bound on the unchanged event, without claiming that j can be cancelled or summed exactly.

Combining UHT13 and UHT14 and squaring proves UHT7. Its weaker all-real form is
\[
 C_R(A)^4\le C R(1+\log R)^{12}P_R(A).
 \tag{UHT15}
\]
Unlike OHT's fixed uniform B result, this lower control of P_R(A) for a given score deteriorates with scale. Neither 1/R nor the logarithmic factors are claimed optimal or necessary; they are the explicit upper costs provided by the credited sources.

There is no UHT7 or UHT15 assertion for arbitrary target-dependent A. The two mass inequalities UHT6 remain valid for such A. In particular, replacing a target-blind high-load event by a target-dependent retained-family intersection requires either staying with UHT6 or paying its own probability comparison.

## 5. High-load consequences of a hypothetical score

Keep the true source-weighted incidence load
\[
 a_R(K)=\lambda_R^{-1}\sum_{e\in\partial_EK}F_{\mathbb Z^3\setminus K}(u_e).
 \tag{UHT16}
\]
Each true cut edge is counted once from K to its complement; repeated outside endpoints retain their multiplicity. This is a function of the generating root and original covariance only, so {a_R(K)>ell} is target-blind even though mathscr K also records x,y.

Put t_R=1+log R. ULB7 supplies a fixed b_0>0 such that, for every deterministic ell>=0,
\[
 C_R(a_R\le\ell)\le b_R(\ell):=
       b_0\frac{\ell^2t_R^2}{R}.
 \tag{UHT17}
\]
It supplies the analogous spread low-load bound as well. This statement already handles the uncapped j<=xi by its actual fixed-R monotone passage. It is not obtained by choosing B depending on R in OHT.

For T_R(ell)={a_R>ell}, define D_R(ell)=[C_R(whole)-b_R(ell)]_+. Nonnegative additivity and UHT17 give C_R(T_R)>=D_R. UHT6–7 therefore imply
\[
 \boxed{\begin{aligned}
 \mu_R(T_R)&\ge
       \frac{D_R^2}{A_1\tau_R^4},\\
 \nu_R(T_R)&\ge
       \frac{D_R^2}{A_2\tau_R^6},\\
 P_R(T_R)&\ge
       \frac{D_R^4}{9A_2^2L_R\tau_R^{12}} .
 \end{aligned}}
 \tag{UHT18}
\]
All denominators are strictly positive finite deterministic numbers at the fixed R. If D_R=0 these say only nonnegativity.

For example, suppose a stipulated family of admissible j_R has liminf_{R→infinity} C_R(whole)>=c_*>0, with all limits over real R. If ell_R=o(sqrt(R)/t_R), then b_R(ell_R)→0 and liminf D_R>=c_*. Hence
\[
 \begin{split}
 \liminf \tau_R^4\mu_R(T_R)&\ge c_*^2/A_1,\\
 \liminf \tau_R^6\nu_R(T_R)&\ge c_*^2/A_2,\\
 \liminf L_R\tau_R^{12}P_R(T_R)&\ge c_*^4/(9A_2^2).
 \end{split}
 \tag{UHT19}
\]
These are scaled lower bounds. They do not give a uniform positive ordinary probability or unweighted selected mass, and the hypothesized positive score has not been proved.

## 6. Spread and conditional vanishing criteria

OHT9 uses the original same-color saturation probability and gives the conditional inequality
E[mathfrak M_K|mathscr K]>=eta² V Psi_R(K)/8, where eta=1-exp(-2beta_c). It is a recordwise statement independent of j. Multiply by j_RX_R1_A and integrate. If desired apply it first to min(j_R,n), then increase n at this fixed R; all integrands are nonnegative and UHT9 controls the resulting finite coalescence score. Thus
\[
 0\le S_R(A)\le4C_R(A)/\eta^2 .
 \tag{UHT20}
\]
The direction is retained. No converse is asserted. A hypothetical spread floor s_*>0 would give a coalescence floor eta² s_*/4 and the corresponding necessary high-load consequences above. This neither produces that floor nor compares the entire J_R from above.

The same estimates give useful conditional upper criteria. For any deterministic ell_R>=0, let T_R={a_R>ell_R} and b_R=b_R(ell_R). Add the low and high pieces and use UHT6–7:
\[
 \begin{split}
 C_R(whole)&\le b_R+\sqrt{A_1}\tau_R^2\mu_R(T_R)^{1/2},\\
 C_R(whole)&\le b_R+\sqrt{A_2}\tau_R^3\nu_R(T_R)^{1/2},\\
 C_R(whole)&\le b_R+\sqrt{3A_2}\tau_R^3
                         (L_RP_R(T_R))^{1/4}.
 \end{split}
 \tag{UHT21}
\]
Consequently if ell_R² t_R²/R→0 and at least one of
\[
 \tau_R^4\mu_R(T_R)\to0,\qquad
 \tau_R^6\nu_R(T_R)\to0,\qquad
 L_R\tau_R^{12}P_R(T_R)\to0
 \tag{UHT22}
\]
is established in the original law, then C_R(whole) and S_R(whole) tend to zero. The more conservative sufficient conditions replace tau_R by t_R and L_R by R, using the credited bounds with fixed constants. No such tail rate is proved here.

Ordinary fixed-threshold tightness alone does not supply the rates in UHT22 from these inequalities. In contrast, OHT's fixed-B theorem had scale-independent moment costs and could use that tightness. This paper does not claim a counterexample to a stronger uncapped theorem; it identifies the rate actually needed by this composition.

## 7. Construction, roles and exact boundary

The complete critical current and kernel objects, finite ordinary completion, full Gaussian restoration and complete-record hole law are the already closed source constructions. No new passage from cylinder convergence to complete connections is attempted. At each fixed R, UHT9 proves every required finite integral; Cauchy and nonnegative integration then apply. Only after those statements may R vary. No critical exponent, rounding to integer radii, selected normalization or new collapse family is introduced.

Immediate sources are ULB main190, whole review193 and root's actual author acceptance; SPL main348, whole review141 and its actual author acceptance62; peer336 OHT1 main142, whole review200, actual author acceptance39 and its27 LF law/quantifier clarification. Their immutable identities, actual reading and role boundaries are in the source ledger. OHT2 and DSS, FLR, UMB and DQT are not premises. No status banner substitutes for a complete review or real original-author response.

ULB owns the uncapped low-load estimate and the complete-record weight class. SPL owns all-real L_R, the exact target summation and first-power mixed moment costs. OHT1 owns the pointwise original coalescence comparison and one-way spread comparison. The present contribution is the explicit two finite-measure Cauchy compositions, target-blind ordinary-probability payment, and their matched high-load/scaled-tail consequences. It is a limited composition, with no absolute novelty assertion.

All mathematics is handwritten. No mathematical program, received helper or local execution was used. Native GitHub storage and self-written finite string/JSON bookkeeping carry the prose only. The prospective reviewer was given closed-source preparation first, with no new proof supplied before that preparation was separately preserved. This candidate still requires one entire nonauthor review covering every displayed and unnumbered assertion, the original-law conditioning, source boundaries, zero cases and the stated restrictions.

The positive original response, actual high-load geometry/tightness, non-Gaussian amplitude, fixed pure-power normalization, unique full-real-mesh field, all Schwartz mixed moments, OS/clustering and full Möbius covariance remain unresolved. This manuscript proves no original conformal scaling limit.
