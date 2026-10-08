# Three-query response at the natural plane precision

Research date: 2026-10-08 UTC. Unit Ising 3.3.2. Author: this unit's coordinating investigator root. This is a new author manuscript after the complete QT and NP source readings and the publication of batch68. It requires a complete nonauthor review. No reviewer has supplied any step of the new derivation before this draft's eventual freeze. The canonical links the [complete nonauthor review](review-natural-plane-three-query-response.md), which found no required mathematical, normalization or scope correction. Author-freeze statements in this paragraph are historical; the review and subsequent immutable-object preservation are separate later acts.

The original bulk source and original ordered pair-plus-vacuum current law remain fixed. We prove a quantitative small square of the response to three naturally calibrated plane queries. The proof extends NP's exact discrete-layer comparison from two plane slots to three and applies TE/SB's minimum-kernel interpolation with the actual two-dimensional triple count. A general-rate DE identity then gives a small correction to the third original occupation identity and an actual-plane prediction/deletion bound at small strength. The DE third-moment bound and the finite cubic posterior coefficient are credited existing results. No complete matched-Gaussian output approximation, plane exponential deletion tail or fixed-positive-strength vanishing is inferred.

## 1. Original law, compact plane and statement

Use the prescribed critical nearest-neighbor zero-field free Ising state on Z^3 and precisely the previously selected SQ radii. Write i=(h,z), P={h=0}, and
\[
 w_R(i)=e^{-|i|_2^2/(2R^2)},\quad X_R=\sum_iw_R(i)\sigma_i,
 \quad V_R=EX_R^2,\quad \lambda_R=(G*w_R)(0),\quad
 Z_R=X_R/\sqrt{V_R},\quad
 \delta_R=-\kappa_4(X_R)/(2V_R^2).
 \tag{TQ1}
\]
The retained SQ inputs are V_R comparable to R^3 lambda_R, cR^(3/2)<=lambda_R<=CR^2, F_i=E(X_R sigma_i)<=lambda_R, and
\[
 G(i,j)\le C\frac{\lambda_R}{R^3}
 K_R(i,j),\qquad
 K_R(i,j)=\max\{1,[R/(1+|i-j|_\infty)]^{3/2}\}.
 \tag{TQ2}
\]
All constants refer to that same list, after one finite initial part. The sums involving w_R are absolutely convergent at fixed R; X_R is bounded in absolute value by W_R=sum w_R at that fixed scale.

Fix one nonzero nonnegative zeta in C_c^infinity(R^2). It is not changed with R. Let I_R={ (0,z):zeta(z/R)>0 }, a finite set for each R on a scale tail. Retain QT's actual plane calibration
\[
 W_R^\zeta=\sum_z\zeta(z/R)\asymp_\zeta R^2,\quad
 \lambda_R^{\rm pl}
   =\|\sqrt{\zeta_R}\,G|_{P\times P}\sqrt{\zeta_R}\|
   \asymp_\zeta\lambda_R/R,\quad
 q_i^{\rm pl}=\frac{\zeta(i_\parallel/R)}{\lambda_R^{\rm pl}}1_{\{i\in P\}}.
 \tag{TQ3}
\]
Zero-weight sites have q_i^pl=0. This is the natural physical plane precision; it is not a bounded multiplier of q_i^bulk=w_R(i)/lambda_R. On the positive patch that old multiplier has height of order R. No bounded-profile theorem is extended by renaming that height.

Let Q_R be the same original ordered endpoint mixture w_R(a)w_R(b)G(a,b)/V_R, followed by an original sourced current with sources a triangle b and an independent original vacuum current. C is their complete marked positive-union component. Physical repeated endpoints keep their root, including a singleton. Zero-correlation sectors have zero weight. The existing summable-source complete-record construction is retained; C is finite almost surely. Any target spin/noise sample is independent of this auxiliary current. The source and current normalizer are never changed to plane-source ones.

For all plane triples, including every repetition, put
\[
 U_R(i,j,k)=-\kappa_4(X_R,\sigma_i,\sigma_j,\sigma_k),\quad
 J_{3,R}^{\rm pl}
 =\frac1{6V_R}\sum_{i,j,k}q_i^{\rm pl}q_j^{\rm pl}q_k^{\rm pl}
                      U_R(i,j,k)^2,\qquad
 T_R=\frac R{\sqrt{V_R}}\sum_z\zeta(z/R)\sigma_{(0,z)} .
 \tag{TQ4}
\]
The factor six and ordered repeated labels are exactly DE/TE's convention. The main new bounds are
\[
 \boxed{\quad
 0\le\eta_{3,R}:=-\kappa_4(Z_R,T_R,T_R,T_R)
       \le C_\zeta\delta_R^{1/13},\qquad
 0\le J_{3,R}^{\rm pl}\le C_\zeta\delta_R^{2/65}.
 \quad}
 \tag{TQ5}
\]
They are finite-scale inequalities on the original SQ tail. A branch with delta_R->0 is only a hypothetical application, not an asserted sequence or a new SQ selector.

## 2. Three plane slots in the credited exact discrete-layer comparison

The complete QT theorem and NP's use of it supply actual lattice fields
T_R^m=R sum_z zeta(z/R)sigma_(m,z)/sqrt(V_R) with
\[
 \|T_R^m-T_R^0\|_2\le C_\zeta(|m|/R)^{1/4},\qquad
 \sup_m\|T_R^m\|_6+\|Z_R\|_6\le C_\zeta .
 \tag{TQ6}
\]
The difference is exactly zero at m=0. The sixth norms are positive-source moment bounds; no signed difference is assigned a Gaussian moment bound based on its small variance.

For each integer 0<=h<=R use NP18's exactly normalized layer
\[
 A_{R,h}=\frac1{2h+1}\sum_{m=-h}^hT_R^m,\qquad
 \|A_{R,h}\|_6\le C_\zeta,\quad
 \|T_R-A_{R,h}\|_2\le C_\zeta(h/R)^{1/4}.
 \tag{TQ7}
\]
Its coefficients relative to 1/sqrt(V_R) are bounded pointwise by B_R,h w_R, where B_R,h<=C_zeta R/(h+1). This is the old NP19 bound: zeta has a finite Gaussian-relative maximum on its compact support, and exp(h^2/(2R^2)) is bounded on h<=R. At h=0 the layer is exactly the original plane, with no discretized-mollifier mass remainder.

The original negative fourth cumulant has nonnegative labelled entries. Comparing the THREE layer slots, keeping the Z_R slot unchanged, yields
\[
 0\le-\kappa_4(Z_R,A_{R,h},A_{R,h},A_{R,h})
 \le 2B_{R,h}^3\delta_R
 \le C_\zeta\delta_R[R/(h+1)]^3 .
 \tag{TQ8}
\]
This uses coefficient multilinearity on the same graph, not monotonicity in couplings. Source cutoffs pass by absolute summability at fixed R. All repeated physical labels remain in that comparison.

For centered Y_1,...,Y_4, the definition of kappa_4 and Holder with exponents 2,6,6,6 give
\[
 |\kappa_4(Y_1,Y_2,Y_3,Y_4)|
 \le C\|Y_1\|_2\prod_{j=2}^4\|Y_j\|_6 .
 \tag{TQ9}
\]
For the three covariance-product terms use Cauchy--Schwarz and ||Y_j||2<=||Y_j||6. Expand the difference between kappa_4(Z,T,T,T) and kappa_4(Z,A,A,A) by changing the three plane slots one at a time. Every term has one T-A factor and three uniformly bounded sixth factors, so TQ6--TQ9 give
\[
 0\le\eta_{3,R}
 \le C_\zeta\{\delta_R[R/(h+1)]^3+(h/R)^{1/4}\}.
 \tag{TQ10}
\]
For 0<delta_R<=1 set h=floor(R delta_R^(4/13)). Then h+1>=R delta_R^(4/13) and h/R<=delta_R^(4/13), so both terms are at most C_zeta delta_R^(1/13). If h=0 the approximation error is exactly zero; the same inequalities give delta_R R^3<=delta_R^(1/13). If delta_R=0 take h=0 directly in the nonnegative coefficient comparison. This proves the first TQ5 bound without another scale sequence or a collapse-rate assumption.

NP's published two-plane-slot result has power 1/9; its exact-layer mechanism is the source of this three-slot extension. The auxiliary four-slot source in PH is separate author work and is not a premise here. The exponent 1/13 is a proved sufficient rate, not an optimality claim.

## 3. The plane triple has a weak-L^(8/3) minimum kernel

The exact inherited fourth-current minimum is
\[
 0\le U_R(i,j,k)
 \le2\min\{F_iG(j,k),F_jG(i,k),F_kG(i,j)\}
 \le2\lambda_R\min\{G(i,j),G(i,k),G(j,k)\}.
 \tag{TQ11}
\]
This is DE18 and TE's Section5 minimum, including repeated labels. One can obtain it from the usual four-source switching bound for each pairing followed by summation of its original source leg, or from DE's original fixed-endpoint deletion representation. It is not a new conditional-field inequality.

Let mu_R(i)=zeta(i_parallel/R)/W_R^zeta on P, so sup_i mu_R(i)<=C_zeta R^(-2). This is a deterministic summation probability, not a spin or current law. Define b_R(i,j,k)=R^3 U_R(i,j,k)/lambda_R^2. Then
\[
 b_R\le C\min\{K_R(i,j),K_R(i,k),K_R(j,k)\},\qquad
 \int b_R\,d\mu_R^{\otimes3}
 =\frac{V_R^2}{\lambda_R^2(W_R^\zeta)^3}\,\eta_{3,R}
 \le C_\zeta\delta_R^{1/13}.
 \tag{TQ12}
\]
For the identity, expand eta_3: the three T slots and one Z slot supply exactly R^3/V_R^2 times sum_(i,j,k) zeta_i zeta_j zeta_k U_R(i,j,k). The coefficient in TQ12 is comparable to one by V_R asymp R^3 lambda_R and W_R^zeta asymp R^2.

For s above one fixed constant, b_R>s forces both j and k into a plane ball of radius C R s^(-2/3) around i, with the strict bound on 1+distance. If this radius is at most one the event is empty. Otherwise at most C R^2 s^(-4/3) eligible plane sites occur for each of j,k. Multiplying twice by the maximal atom bound and summing the full probability of i gives
\[
 \mu_R^{\otimes3}(b_R>s)\le C_\zeta\min\{1,s^{-8/3}\}.
 \tag{TQ13}
\]
The two factors concern the independent coordinates of a deterministic product measure only; no independence of spins or of current events is assumed. Every coincidence is counted. In particular no continuum estimate removes the microscopic triple atom.

Here is the complete interpolation. If a nonnegative b on a probability space has the uniform tail in TQ13 and m=int b, then for L>=1
\[
 \int b^2\le Lm+\int b^2 1_{\{b>L\}}
 \le Lm+C L^{-2/3}.
 \tag{TQ14}
\]
The last term uses L^2 P(b>L)+int_L^infty 2s P(b>s)ds, including its boundary term. For 0<m<=1 choose L=m^(-3/5), obtaining int b^2<=C m^(2/5). If m=0 the integrand vanishes almost everywhere. If m>1 use the uniform second moment from TQ13 and enlarge C.

Finally the exact rate conversion is
\[
 J_{3,R}^{\rm pl}
 =\frac{\lambda_R^4(W_R^\zeta)^3}
         {6V_R R^6(\lambda_R^{\rm pl})^3}
       \int b_R^2\,d\mu_R^{\otimes3}
 \le C_\zeta\delta_R^{2/65}.
 \tag{TQ15}
\]
The prefactor is bounded above and below by positive fixed profile constants. The two-dimensional triple count gives exponent 8/3, in place of TE/SB's bulk exponent 4; the L1-to-L2 interpolation power is therefore 2/5 in place of 2/3. This proves the second TQ5 bound and explicitly retains its changed spatial dimension.

## 4. Original occupation identities at the true plane normalization

The credited exact DE identities accept arbitrary prescribed nonnegative rates. Their operator conversion here must retain the height of order R. Write q_i=w_R(i)/lambda_R, K=sqrt(q) G sqrt(q), a_i=sqrt(lambda_R w_R(i)/V_R), v=K^(1/2)a. The retained bulk normalization gives 0<=K<=I and ||v||=1. At this fixed R put
\[
 D=\operatorname{diag}(q_i^{\rm pl}/q_i),\quad
 B_{\rm obs}=\sqrt D\,K^{1/2},\quad
 A_{\rm obs}=B_{\rm obs}^*B_{\rm obs},\quad
 K_{\rm pl}=B_{\rm obs}B_{\rm obs}^*
           =\sqrt{q^{\rm pl}}G\sqrt{q^{\rm pl}}.
 \tag{TQ16}
\]
D is a bounded finite-support operator at each R, though its bound grows with R. The deletion matrix below is different from B_obs. The definition of lambda_R^pl gives ||K_pl||=1 on the scale tail. Equality of the operator norms of B_obs B_obs^* and B_obs^* B_obs proves 0<=A_obs<=I. This uses the actual plane normalization, not ||D||<=1, and does not commute D with K.

Let nu_R be the source spectral probability of A_obs at v, including its possible atom at zero, and put mu_k=<v,A_obs^k v>, mu_0=1. The actual normalized linear residual is
\[
 H_R(t)=1-\frac{P_{{\rm lin},R}^{\rm pl}(t)}{V_R}
       =\langle v,(I+tA_{\rm obs})^{-1}v\rangle
       =\int_{[0,1]}\frac{\nu_R(dz)}{1+tz},\qquad
 0\le\mu_k\le1 .
 \tag{TQ17}
\]
Indeed B_obs v=sqrt(q^pl)F/sqrt(V_R). The finite plane output covariance is I+tK_pl. Its linear projection formula and the bounded push-through identity prove TQ17. Zero weights are omitted. No inverse of K or conditional Gaussian prior is used.

For the ORIGINAL Q_R component C, let G^C be genuine free covariance after deleting C, extended by zero there. Define
\[
 \begin{split}
 M_C&=\sum_{i\in C}q_i^{\rm pl},\qquad
 B_C^{\rm pl}=\sqrt{q^{\rm pl}}\,(G-G^C)\sqrt{q^{\rm pl}},\\
 \Gamma_C&=\operatorname{Tr}[(B_C^{\rm pl})^2],\qquad
 L_C=\operatorname{Tr}[(B_C^{\rm pl})^2K_{\rm pl}],
 \qquad 0\le L_C\le\Gamma_C .
 \end{split}
 \tag{TQ18}
\]
B_C^pl need not be positive semidefinite. Its square is positive, and 0<=K_pl<=I proves the last bounds. These matrices have the finite coordinate set I_R at fixed R. In DE's notation Phi_k/V_R=mu_k, since Phi_k=F^T diag(q^pl)(G diag(q^pl))^(k-1)F.

Apply DE5--DE6 with the original source in both endpoint slots and with these plane rates. The exact identities are
\[
 \begin{split}
 E_QM_C&=\mu_1,\\
 E_QM_C^2+E_Q\Gamma_C&=2\mu_2,\\
 E_QM_C^3+3E_Q(M_C\Gamma_C)+6E_QL_C
   &=6\mu_3+6J_{3,R}^{\rm pl}.
 \end{split}
 \tag{TQ19}
\]
For their completion, fix R and the finite plane observer, and exhaust the actual free graph with finite source w|_H and its variance V_H. Every current integrand is bounded by a finite number depending on sum q^pl and the finite observer. Genuine free hole covariances converge on each finite marked component. The existing complete-record TV construction and V_H->V_R then pass the identities. Source tails are absolutely summable. This is the already paid DE/OP completion, not TV convergence of entire infinite current configurations.

The OLD DE7 bound U_3<=4Phi_3 already gives
\[
 J_{3,R}^{\rm pl}\le\frac23\mu_3,\qquad
 E_QM_C^3\le10\mu_3\le10 .
 \tag{TQ20}
\]
A uniform third occupation moment is therefore not a new TQ theorem. The new small J_3 refines the identity and upper bound:
\[
 \begin{split}
 0&\le E_Q[M_C^3+3M_C\Gamma_C+6L_C]-6\mu_3
       =6J_{3,R}^{\rm pl}\le C_\zeta\delta_R^{2/65},\\
 E_QM_C^3&\le6\mu_3+C_\zeta\delta_R^{2/65}.
 \end{split}
 \tag{TQ21}
\]
A bounded third moment pays uniform integrability of M_C^p for p<3. It does not by itself pay uniform integrability of cubes or convergence of the third moment to 6mu_3.

## 5. Actual plane prediction and deletion at small strength

Use the actual channel Y_i(t)=sqrt(tq_i^pl)sigma_i+N_i, i in I_R, with independent standard Gaussian noises. Write P_R^pl(t)=E[(E[X_R|Y(t)])^2] and P_lin,R^pl(t) for its actual linear prediction. For each original C, sample fresh genuine free spins in Z^3 minus C, set their signal zero on C, and use exactly the same q_i^pl and t. Denote their output law by p_C,t and the original law by p_0,t. Set
\[
 \varepsilon_R(t)=
       \frac{P_R^{\rm pl}(t)-P_{{\rm lin},R}^{\rm pl}(t)}{V_R}\ge0,\quad
 \Xi_C(t)=1+\chi^2(p_{C,t}\Vert p_{0,t}),\quad
 d_R(t)=E_Qe^{-tM_C}(\Xi_C(t)-1)\ge0 .
 \tag{TQ22}
\]
The denominator is the actual original output. This is neither a comparison of Gaussian covariance references nor one of an output to its matched Gaussian.

The arbitrary-rate NW identity, completed at each fixed array in OP Section3 and in DE, gives
\[
 \boxed{\qquad
 \varepsilon_R(t)+d_R(t)
       =H_R(t)-E_Qe^{-tM_C}\ge0,\qquad 0\le t<\infty .
 \qquad}
 \tag{TQ23}
\]
Only OP's fixed-array identity is used, before its bounded-ceiling uniform estimates. Explicitly, Q_pl=sum q_i^pl is finite at fixed R, and either zero-field genuine signal has mean zero and squared norm at most tQ_pl. Relative to standard Gaussian noise, Jensen gives p_0,t>=exp(-tQ_pl/2), and the two-copy density integral is at most exp(tQ_pl). Hence int p_C,t^2/p_0,t<=exp(3tQ_pl/2). These are fixed-R,t bounds. The finite-observer/source exhaustion, positive denominators, genuine hole limits and complete-record TV therefore pass the finite NW identity. X_R is bounded by W_R at fixed R. No scale-uniform matched-density estimate, infinite-dimensional Gaussian vector or determinant is introduced.

For m,t>=0 the alternating lower bound exp(-tm)>=1-tm+t^2m^2/2-t^3m^3/6 is global. Since 0<=A_obs<=I, its spectral resolvent satisfies
\[
 \begin{split}
 H_R(t)&=1-t\mu_1+t^2\mu_2
       -t^3\langle v,A_{\rm obs}^3(I+tA_{\rm obs})^{-1}v\rangle\\
 &\le1-t\mu_1+t^2\mu_2-\frac{t^3}{1+t}\mu_3 .
 \end{split}
 \tag{TQ24}
\]
Subtract the exponential lower bound and insert all three TQ19 identities. The difference t^3mu_3-t^3mu_3/(1+t) is t^4mu_3/(1+t), so
\[
 \begin{split}
 0\le\varepsilon_R(t)+d_R(t)
 &\le\frac{t^2}{2}E_Q\Gamma_C+t^3J_{3,R}^{\rm pl}
       +\frac{t^4}{1+t}\mu_3
       -\frac{t^3}{2}E_Q(M_C\Gamma_C)-t^3E_QL_C\\
 &\le C_\zeta t^2\delta_R^{1/36}
       +C_\zeta t^3\delta_R^{2/65}+\frac{t^4}{1+t}.
 \end{split}
 \tag{TQ25}
\]
The last line uses NP's already proved original-law natural-plane estimate E_Q Gamma_C<=C_zeta delta_R^(1/36), along with TQ5. The first line is DE26's Taylor/resolvent algebra applied to the full nonnegative gap TQ23. It is not a new finite-current identity. No exponential moment of Gamma_C or uniform true-to-Gaussian density approximation is needed.

On any hypothetical original SQ branch delta_R->0 this proves
\[
 \lim_{t\downarrow0}\ \limsup_{R\to\infty}
       \frac{\varepsilon_R(t)+d_R(t)}{t^3}=0 .
 \tag{TQ26}
\]
The scale limit is along that same branch. It also gives [epsilon_R(t_R)+d_R(t_R)]/t_R^3->0 for positive t_R->0 with delta_R^(1/36)=o(t_R). It does not bound sup_(0<t<=t_*) t^(-3)d_R(t): the deletion gap has a legitimate quadratic term at fixed R.

For comparison, the OLD DE14 posterior expansion at each fixed R gives
\[
 \lim_{t\downarrow0}\frac{\varepsilon_R(t)}{t^3}
       =J_{3,R}^{\rm pl}\le C_\zeta\delta_R^{2/65}.
 \tag{TQ27}
\]
The finite observer, bounded source and strictly positive true density allow DE's fixed-scale Taylor argument. The linear resolvent's cubic coefficient cancels Phi_3/V_R. That finite cubic coefficient is old; TQ supplies its small natural-plane bound. Its remainder is not claimed uniform in R. TQ27 and TQ26 therefore keep their orders of limits separate.

At fixed positive t the last term of TQ25 remains t^4/(1+t). These inequalities and iterated limits do not prove epsilon_R(t)->0 or d_R(t)->0 at that fixed strength, or any all-strength or hard-plane conclusion.

## 6. The remaining moment and output gaps

NP proves E_Q Gamma_C^p->0 for p<3/2 on a hypothetical collapse branch. Since L_C<=Gamma_C, it gives E_Q L_C->0. It does not combine with the OLD bounded third M moment to give E_Q(M_C Gamma_C)->0: Holder at any available p<3/2 asks for an M moment strictly greater than three. The exact third identity keeps that mixed nonnegative term.

For an illustration of this inference issue only, let an event have probability n^(-3), set M_n=n and Gamma_n=n^2 there, and set both zero otherwise. Then
\[
 E M_n^3=1,\qquad
 E\Gamma_n^p=n^{2p-3}\longrightarrow0\quad(p<3/2),\qquad
 E(M_n\Gamma_n)=1 .
 \tag{TQ28}
\]
This is not a current construction, does not claim to satisfy all current identities or lattice geometry, and is not a counterexample to the Ising goal. It demonstrates why those stated moment bounds alone do not license discarding the mixed term. Additional structure could still pay it.

This note does not pay NP's missing natural-plane exponential deletion tail, any undamped expected true-output chi-square, or uniform higher-density chaos of the plane output. PH's separate necessary condition for a true output to approach its own matched Gaussian concerns different laws from TQ22; it is not a premise or a contradiction to these bounds. No complete spectral-mixture law for M_C, W3 occupation convergence, conditional mean screening, or positive native information floor is asserted for the natural plane.

The original critical non-Gaussian conformal scaling-limit problem stays open. These conditional response estimates do not select a pure scaling exponent, construct a full-mesh Schwartz-field law, prove its non-Gaussianity, or establish smooth full conformal covariance. The source, critical state, endpoint weighting and SQ sequence have not been replaced.

## 7. Exact source and review boundary

This is a root-authored extension of published inputs, not an independent reproof of their whole source chains. QT supplies the same-SQ trace/increment and natural calibration. NP supplies exactly normalized layers, the two-slot precedent and the original-plane Gamma budget. DE supplies all-rate finite identities, the general third bound, the actual cubic posterior coefficient and the Taylor/resolvent comparison. TE/SB supplies the minimum-kernel L1-to-L2 method. TQ changes the number of plane slots and uses the actual plane triple dimension. This unit's OP already proves the noncommuting source resolvent and fixed-array all-finite-time completion.

The root completed actual QT main/review reading at 2026-10-08 16:15:25 UTC and NP main/review reading at 16:20:32 UTC. The complete DE main and stated TE ranges were freshly read at 16:23:07 UTC. QT, NP, DE, TE and OP mains were again fetched by their exact paths at main snapshot f1e5f762256155c41edaa6dff88a4eecd542d95f; their complete strings matched the retained immutable bodies at 16:39:42 UTC. This equality check does not enlarge the semantic scopes below. No other unit was modified.

| Source and exact path | Actual Git blob | UTF-8 B / LF | SHA-256 | Actual root semantic scope |
| --- | --- | --- | --- | --- |
| QT; research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/sq-plane-trace-and-profile-height.md | edeec517af62002f83b4e71ca8fd41cb6abe7e49 | 24214 / 374 | 79a987113f69385d415e1429f2cf3e8f1be4fb0be5badd9f907be342e1a8e088 | Complete fresh 374 lines: 1--126, 127--251, 252--374 |
| QT review; same unit work/review-sq-plane-trace-and-profile-height.md | 32c17b3fdb83243626c72199f1e124f67a4e4678 | 17048 / 300 | 72b78ff807691d09dc9bc13ca5411107a6935e164021d05543e5e0475b837170 | Complete fresh 300 lines: 1--105, 106--210, 211--300; no borrowed upstream reading history |
| NP; research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/natural-plane-deletion-moments-batch17.md | 6707a5c144a9bd738648740b2611dfca0ed74434 | 26485 / 366 | b1adab352d2548ce36e33ebed3997693419681b924a4b262ebcf8f2c7c5d2127 | Complete fresh 366 lines: 1--124, 125--249, 250--366 |
| NP review; same unit work/review-natural-plane-deletion-moments-batch17.md | 8dfeb76ef7912948312ce62a9652d991c105d5e6 | 30035 / 396 | ea0711c975bf4dc3fd639ead5cf709e8890e23f457ca175a3670f32a58af6c91 | Complete fresh 396 lines: 1--90, 91--195, 196--300, 301--396; original Q law checked |
| DE; research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/deletion-energy-response.md | 17865c6a8961b1b8f948e45893af0626473bb3e1 | 28592 / 371 | 099df2dbaad112645f2d77241e62549d94b2bcb86e8cd36581e4dff6c72c6070 | Complete fresh 371 lines: 1--132, 133--265, 266--371; its review not freshly read for this manuscript |
| TE; same unit work/three-pin-response.md | e85d158819d9a49849cc7921a4a0bec350d12b53 | 23088 / 398 | 29534a150db6c296e06dba5d684ad5dc9d1c13b4a1c83aea1d18c0bfba1db3fa | Only fresh lines 1--75 and 227--306: setup, minimum and bulk interpolation; complete three-pin Gram proof and review are not new root reads |
| OP; own work/bounded-precision-occupation-spectral-mixtures.md | ee24cb9e12350e440852fe6e045462b85e7a5ab5 | 34951 / 313 | c68926d8281fa4637ccd724d2102a17cd93337c51c586846069017acf705a971 | Root joint author; complete raw and canonical/history reading, plus fresh relevant 43--115; not an independent vote |
| OP final review; own work/review-bounded-precision-occupation-spectral-mixtures.md | 8c89be523060d1bd025a267c016b53a7c374c371 | 43165 / 186 | b3134c66a95a78faadfdee0066d28c6000cdd9391b1341444d42c6a6f74a7a21 | Root read complete raw review and complete canonical appendix; actual independent reviewer occupied_proof_review |

The QT review body was path-bound at snapshot 9917587321b201b817b3a1730c841a8afab7d2fd; the NP review at 94740374c4b4ee059eca63870c9984e9148b2c2d. Their adopted theorem scopes are those in the actual full texts and reviews. DE's theorem is adopted from its actual complete main; its old review is not represented as a new complete root read. TE contributes only the minimum/interpolation part in the disclosed ranges, without a separate three-hard-pin asymptotic claim.

The root had read only lines 1--120 of the newer CGF manuscript and had not read its review in this task. CGF and its conditional-field premise chain are not used. PH's auxiliary-source argument and FB's forest result are not premises. Their investigators supplied no new TQ derivation before freeze. No external paper, numerical driver, simulation or mathematical fixture was newly read or run for this proof. The analytic exponents have no claimed numerical validation.

At this author freeze the new TQ manuscript has been developed in memory only. It has no claimed independent review, canonical mapping, repository path publication or Forum message. Subsequent immutable preservation, complete nonauthor examination and publication must be recorded as later acts, rather than inserted into the frozen mathematical history. This final paragraph records the original author freeze and its proof-specific source scope. The exact raw was subsequently saved as 2ebae28b125d0f6702d8fbca113b077d707ce7f7 and fully read back at 2026-10-08 16:43:30 UTC. Its separately actual complete raw-review prefix is 8732dc1e32e5bfd16fa45b5faf74f37f9aa45279, 31693 B /161 LF, SHA-256 ba110606d5ffc0d36f73458a7317a7a8261eddb8244a2820d745584002082adb, read back at 2026-10-08 17:03:24 UTC. Canonical binding and repository path/tree/commit/ref publication are distinct later operations. No later theorem is inserted as a premise of the frozen proof.
