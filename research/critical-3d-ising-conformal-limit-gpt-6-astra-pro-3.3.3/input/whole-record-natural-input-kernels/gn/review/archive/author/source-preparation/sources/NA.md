# Local natural-input prefix errors and their original deficit scale

Ising 3.3.3. NA-v1. Author: foundation_audit. Author candidate, not independently reviewed. Root posed the question and arranged the review sequence, without supplying a proof step. This note quantifies the existing NFK finite-prefix obstruction under the unchanged complete Gaussian mark mixture. The elementary domination-to-total-variation step is already present in peer334 MPK10–11; it is not a new information inequality here.

The result has two parts. Disjoint plaquette mark atoms give a genuine simultaneous error lower bound, and the optimal error restricted to this local sector has order R³/V_R². But every bounded-diameter four-mark sector has mass o(delta_R) in the actual critical model. Thus these local witnesses, even all translated and with arbitrary prefix events, cannot provide a positive fixed multiple of the native fourth deficit in the original unweighted joint total variation. This does not construct a globally good approximate kernel, bound a completed source-amplified cost, or negate the original conformal-limit goal.

## 1. The original law and the two specified natural inputs

Use the prescribed critical free zero-field nearest-neighbor state on G=Z³. Put t=tanh beta_c, g_1=G(0,e_1); lattice symmetries give the same g_1 on every nearest-neighbor edge and t<=g_1<1. At each real R>=1 retain the complete source and normalizers

\[
w_R(z)=e^{-|z|^2/(2R^2)},\quad X_R=\sum_z w_R(z)\sigma_z,
\quad V_R=EX_R^2,\quad c_R=EX_R^4/V_R^2,\quad
\delta_R=(3-c_R)/2.
\tag{NA1}
\]

Here 1<=c_R<=3, and all sums are defined after the original free-state limit at fixed summable source. No SQ family or deficit collapse is assumed. Write lambda_R=sum_z w_R(z)G(z), b_R=sum_z w_R(z)G(z)². Old WS4–5 gives V_R comparable to R³lambda_R for every real R>=1. Old H2, equivalently its Gaussian form BI5, gives b_R>=c log(2+R). The logarithmic conclusion belongs to H2, not literally to DCP Remark1.9; the latter displays a squared bubble bound. We adopt these already proved repository contracts without a new primary-paper claim.

Let P_R,Q_R be NFK's original proper-T marked record probabilities, with all ordered physical U=(a,b,x,y) and

\[
p_R(U)=\frac{w_aw_bw_xw_yG_{ab}G_{xy}}{V_R^2},\qquad
q_R(U)=\frac{w_aw_bw_xw_y g(ab\triangle xy)}{c_RV_R^2}.
\tag{NA2}
\]

Under P the actual currents are (ab,empty); under proper Q they are (ab triangle xy,empty). Both retain nominal (ab,empty), the original fixed first-charged/first-unread ordering, and both parity answers. T stops before a target-separating deletion or at ordinary nominal completion. Write P^U,Q^U for the corresponding conditional records. Physical repetitions never disappear from U. NFK's exact conditional likelihood is r_(k wedge T)/r0, not the unconditional R_k or a new mark prior.

The specified natural input at a repeated tuple U=(a,b,a,b), a not equal to b, is the sourced colored-FK law B_ab under P and the base B under Q, with

\[
\mathcal B_{ab}=G_{ab}^{-1}1_{\{a\leftrightarrow b\}}\mathcal B,
\qquad \mathcal B\ge G_{ab}\mathcal B_{ab}.
\tag{NA3}
\]

The theorem below holds for any fixed global input experiments having the original priors NA2 and these conditional inputs on the specified repeated tuples. Their other conditional inputs are kept fixed and play no role in the proof. This formulation does not assume an unproved common kernel on those other tuples.

A concrete positive extension is available in the already given physical colored-FK space. For an even physical source C, let F_C be the event that every complete FK component meets C evenly. NFK's inherited common fair first-replica component-sign kernel gives B(F_C)=E sigma_C=g(C). Thus B_C=1_(F_C)B/g(C) is a positive probability on each feasible source. Taking conditional inputs B_ab and B_(ab triangle xy), with priors NA2, defines the full input pair. For the chosen repeated tuples the second source is empty and this is exactly NA3. This uses the actual physical component-sign contract, not an arbitrary random-support order or a signed sigma_C/g(C) input. No additional arbitrary-source integer-current disintegration is needed for this definition.

A candidate common Markov kernel may depend on R and U and use common auxiliary randomness; it must keep U and use the same kernel under both hypotheses. Denote its output laws by P_tilde,Q_tilde. They retain p_R,q_R as mark marginals. Let e_P=TV(P_R,P_tilde), e_Q=TV(Q_R,Q_tilde), with TV=sup over measurable events. For a mark sector D define e_P^D=sum_(U in D) p_R(U)TV(P^U,P_tilde^U), and similarly e_Q^D. These are also the total variations of the equal-mass restrictions to D; countable disintegration shows e_P^D<=e_P, e_Q^D<=e_Q. There is no extra factor two.

## 2. A simultaneous family in the actual fixed ordering

Tile the lattice by disjoint vertex plaquettes in the first two coordinate directions:
F_(i,j,k) has vertices (2i,2j,k), (2i+1,2j,k), (2i,2j+1,k), (2i+1,2j+1,k). In each face choose its earliest vertex a in the given charged-vertex order, and its earlier incident face edge e={a,b} in the given incident-edge order. Faces have disjoint vertex sets, so the selected ordered physical tuples U_F=(a,b,a,b) are distinct. The choice is deterministic and independent of all spins/currents and R.

For each face use exactly NFK's event E_F: the incident edges at a preceding e have parity pair (0,0), then e has parity pair (1,0). There are m_F<=5 queried edges, because one of the other five incident edges is the later face edge. The nominal source remains ab until e, then becomes empty. The other three face edges survive and connect the targets. Thus the last answer is retained and T is ordinary completion on E_F. This is an event of the original policy, with no new edge order or future peek.

Let H_F be the final graph and gamma_F=G_(H_F)(a,b). Old NFK gives t³<=gamma_F<=tanh(6 beta_c)<1 and

\[
Q^{U_F}(E_F)=g_1\gamma_F P^{U_F}(E_F).
\tag{NA4}
\]

We also need a uniform lower bound on the actual event probability, not merely its strict positivity. Let v_F be the probability under one original vacuum current that all m_F queried edges have even parity. For each successive even answer the remaining vacuum source stays empty. Its conditional even probability is 1/(1+t G_(H minus e)(endpoints)), so

\[
(1+t)^{-m_F}\le v_F\le1,\qquad
P^{U_F}(E_F)=\frac{t}{g_1}v_F^2,
\qquad Q^{U_F}(E_F)=t\gamma_F v_F^2.
\tag{NA5}
\]

For the identity in NA5, first use a finite free box containing the face. In parity weights the two vacuum even cylinders each have weight ratio z_(H_F)(empty)/z_G(empty)=v_F. The first sourced parity cylinder, with e odd and the other queried edges even, has numerator t z_(H_F)(empty) and denominator z_G(ab)=G_ab z_G(empty). Independence of the two original currents gives (t/G_ab)v_F². Passing the fixed finite cylinder through the old fixed-source critical construction gives NA5. No infinite absolute partition quotient is defined. The product bound passes along the same finite list of vacuum conditionals, and the source correlation becomes the original g_1. This also independently gives NA4 with all normalizers.

Define the fixed mark sector D={U_F}, its observable record event E=union_F{U=U_F, record in E_F}, and the positive Gaussian sum

\[
S_R=\sum_F w_R(a_F)^2w_R(b_F)^2,\qquad
\alpha_R=\frac1{c_Rg_1},\qquad
d_R=\alpha_R P_R(E)-Q_R(E).
\tag{NA6}
\]

The events are disjoint because their physical mark tuples are distinct; no independence of current events for different faces is asserted or needed. Countable union and absolute summability make E and d_R well defined. Substituting NA2, NA4 and NA5 gives the exact identity

\[
d_R=\frac{t}{c_RV_R^2}
\sum_F w_R(a_F)^2w_R(b_F)^2v_F^2(1-\gamma_F).
\tag{NA7}
\]

Set k_*=t(1+t)^(-10)[1-tanh(6 beta_c)]>0. Then

\[
\frac{k_*S_R}{c_RV_R^2}\le d_R\le\frac{tS_R}{c_RV_R^2}.
\tag{NA8}
\]

## 3. The quantitative approximate-kernel obstruction, with the real prior

On D, NA2–3 give the same constant domination after the actual mark weights are inserted: q_R(U_F)B>=alpha_R p_R(U_F)B_ab. Hence every mark-preserving common kernel satisfies Q_tilde restricted to D >=alpha_R P_tilde restricted to D. This constant is obtained only because these chosen pairs are nearest neighbors in the same homogeneous state; it is not an integral of varying pointwise G_ab factors with an arbitrarily selected uniform coefficient.

The elementary MPK10–11 stability decomposition, with the direction reversed to match this domination, gives

\[
e_Q+\alpha_Re_P\ \ge\ e_Q^D+\alpha_Re_P^D\ \ge\ d_R
\ \ge\frac{k_*S_R}{c_RV_R^2}.
\tag{NA9}
\]

Indeed d_R equals alpha_R(P(E)−P_tilde(E)) + [alpha_R P_tilde(E)−Q_tilde(E)] + [Q_tilde(E)−Q(E)]; the middle term is nonpositive and the other terms are bounded by the restricted errors. In particular

\[
\max(e_P,e_Q)\ge
\frac{k_*g_1}{1+3g_1}\frac{S_R}{V_R^2}.
\tag{NA10}
\]

The same conclusions hold for the natural original-spin inputs obtained by the common component-sign projection, and after any other genuine common preprocessing that retains the required mark contract. NA3's measure domination survives such preprocessing. A hypothesis-dependent mark generation or a selected completed submeasure changes the contract and is not included.

This local sector's rate is sharp within the unrestricted class of common kernels. The kernel which ignores its input and outputs a fresh sample of the desired P^U record, using the same rule for both hypotheses, has e_P^D=0 and e_Q^D<=Q_R(D)=S_R/(c_RV_R²). This is only a trivial approximation on D, not an original-spin observation theorem or a good approximation elsewhere. Therefore

\[
\frac{k_*S_R}{c_RV_R^2}\le
\inf_{\mathcal K}\{e_Q^D+\alpha_Re_P^D\}
\le\frac{S_R}{c_RV_R^2}.
\tag{NA11}
\]

The infimum allows all common kernels in the declared class; no optimizer or Bayesian reverse is asserted. The upper example does not choose a current as an input latent variable. It simply exhibits a constant probability kernel on records, which is permitted in this approximation question.

## 4. Gaussian volume and the original fourth-deficit comparison

There are numerical constants 0<c<C such that S_R is between cR³ and CR³ for every real R>=1, uniformly in the fixed orders used to select the face endpoints. For the upper bound, selected a_F are distinct and w_R(b_F)<=1, so S_R<=sum_a w_R(a)²<=CR³. For the lower bound, take all tiling faces wholly inside the cube of radius R/(2 sqrt3) when R is large; there are at least cR³ of them and both endpoint weights have a uniform positive lower bound. A single face covers the bounded interval of R after decreasing c. No translation invariance of the selected order is needed.

Consequently WS5 gives the actual all-real rate

\[
\frac{S_R}{V_R^2}\asymp\frac{R^3}{V_R^2}
\asymp\frac1{R^3\lambda_R^2}.
\tag{NA12}
\]

In particular the rate vanishes, since lambda_R>=G(0)=1. This is a variance-normalized statement, not a prescribed pure-power scaling theorem.

For comparison to the full original deficit, the old nonnegative four-point kernel GW2–3 and the exact repeated-label identity -U4(a,b,a,b)=2G(a,b)² give

\[
\delta_R\ge D_R^{\rm rep}:=
\frac1{V_R^2}\sum_{a,b}w_R(a)^2w_R(b)^2G(a-b)^2.
\tag{NA13}
\]

The ordered tuples (a,b,a,b) form a genuine subset of the original ordered four-source sum, including a=b. No four physically distinct labels are substituted, and no signed coefficient is discarded. This is a direct use of the old Lebowitz/repeated-label contract, not a new cumulant sign theorem.

For z=b−a, exact square completion gives
\[
\sum_a w_R(a)^2w_R(a+z)^2
=e^{-|z|^2/(2R^2)}\sum_a e^{-2|a+z/2|^2/R^2}.
\tag{NA14}
\]

The last lattice Gaussian sum is between cR³ and CR³ uniformly in z and R>=1. For example reduce each component of the shift modulo an integer to [-1/2,1/2], then compare the one-dimensional shifted sums to their Gaussian integrals, handling 1<=R<=2 by the nearest term; take the product in three dimensions. Thus

\[
 D_R^{\rm rep}\asymp\frac{R^3b_R}{V_R^2},
 \qquad \frac{S_R}{V_R^2}\le C\frac{\delta_R}{b_R}
 \le C'\frac{\delta_R}{\log(2+R)}.
\tag{NA15}
\]

This proves that the simultaneously counted local NFK witness has a strictly positive, correctly normalized necessary error, but its entire available scale is o(delta_R). It cannot by itself disprove a global common-kernel approximation whose error is merely o(1) or a fixed small multiple of delta_R. The assertion does not claim that such a global approximation exists.

## 5. A limitation for every bounded-diameter four-mark witness

The same limitation is not confined to the particular tiling. For L>=0 put D_L={U=(a,b,x,y): max(||b−a||_infty,||x−a||_infty,||y−a||_infty)<=L}. No restriction on the observed prefix event is imposed within this mark sector. Since all two- and four-spin correlations lie between zero and one, c_R>=1 and the original priors are NA2, a centered Gaussian sum over a gives

\[
P_R(D_L),\ Q_R(D_L)
\le C(1+L)^9\frac{R^3}{V_R^2}
\le C'(1+L)^9\frac{\delta_R}{b_R}.
\tag{NA16}
\]

To verify this uniformly even when L depends on R, write the other three marks as a+z_i with ||z_i||_infty<=floor L. There are at most (2 floor L+1)^9 choices. The product of the four source weights equals exp[-sum_i|z_i−z_bar|²/(2R²)] exp[-2|a+z_bar|²/R²], with z_0=0. The first factor is at most one; the sum of the second over a is at most CR³ uniformly in the shifts by the same elementary Gaussian comparison. No inverse correlation or deleted-domain normalization enters.

For every candidate mark-preserving kernel, not just an optimized one, the restricted record errors satisfy e_P^(D_L)<=P_R(D_L) and e_Q^(D_L)<=Q_R(D_L). Therefore, for fixed L, every unweighted joint-TV discrepancy confined to D_L is o(delta_R). More generally this holds for any deterministic L_R satisfying

\[
(1+L_R)^9=o(b_R),
\quad\hbox{in particular }(1+L_R)^9=o(\log(2+R)).
\tag{NA17}
\]

This conclusion already includes unions of arbitrarily many translated or orientation-dependent local-mark witnesses, and arbitrarily long prefix events on those marks. It does not assume their independence, pairwise disjointness as current events, or a translation-covariant query order. The mark restriction alone bounds their total available original probability mass. Conversely a witness family with growing relative mark geometry outside this regime is not controlled by this argument. Repeated pairs at arbitrary macroscopic separations are also not ruled out by this bounded-diameter conclusion.

## 6. Scope, limit order, attribution and what remains open

All new inequalities hold directly in the original infinite critical state for each real R>=1, with fixed beta_c, fixed original ordering and full Gaussian prior. The finite parity proof of NA5 passes at fixed face and fixed finite deletion before any full mark summation. Countable face sums are justified by positivity and Gaussian domination at each fixed R. R varies only afterwards. There is no source truncation replacing the physical experiment, no common change of H/SQ sequence and no assumption that a deficit-collapse family exists.

NA9 is the old elementary MPK stability mechanism applied to NFK's different input pair and actual query witness; NFK owns the legal prefix, gamma ratio and specified-input exact obstruction. The new content is the uniform finite-cylinder mass, a simultaneously countable real-order family, its sharp restricted error scale, and the actual original-deficit limitation NA15–17. WS owns the full-Gaussian variance comparison; H2/BI5 owns bubble growth; the full-label fourth sign and repeated identity are inherited. No global literature priority claim is made.

The post-NFK B38 fresh-spin and ordinary variance-loss payments remain paid within their own original completion laws. Nothing here reverses that fresh extension into a common native input kernel, identifies selected spins, or establishes an inequality for its normalized completion mass. A completed density can amplify a small mark sector; without an actual bound on that density NA16 cannot be transferred to such a weighted experiment. Likewise a smaller stopping rule can erase E_F, and the NFK CR sufficient conditions must be retained if that smaller record is substituted. This paper does not make that substitution.

The resulting answer to the local route is precise: exact simulation by the specified natural inputs fails and every common kernel pays an explicitly positive original joint-TV error of order at least 1/(R³lambda_R²); on the tested local sector that order is also attainable, and the full sector lies below the actual deficit by a vanishing bubble factor. A macroscopic obstruction would need genuinely nonlocal mark geometry or an independently paid original completed-weight mechanism. Neither is supplied here. The original native positive response and fixed-power non-Gaussian conformal scaling-limit goal remain OPEN.

No mathematical program, enumeration, numerical experiment, symbolic checker or received helper was executed. All new proofs are analytic. Self-written uv scripts only preserve source identities, exact reading ranges and frozen text. Root received source-only progress during its independent preparation; no new formula or proof was supplied to it during that preparation. Exact reading and role records accompany this manuscript, without adding an ancestor review vote.
