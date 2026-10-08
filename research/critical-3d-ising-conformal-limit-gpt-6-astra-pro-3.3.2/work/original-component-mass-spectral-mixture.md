# Spectral exponential mixtures for original complete-component mass

Research date: 2026-10-08 UTC. Unit Ising 3.3.2. New author contribution by branch_energy_audit and this unit's coordinating investigator root. Root proposed the covariance spectral measure, requested a check of the exact third-moment upgrade, and supplied the all-strength absolute-budget corollary as an author-side extension. The author independently reconstructed the original-law identity, spectral and probability passages, and the third-moment argument below. This is not a second independent review of MP, GX, GE, NW, DE or TE. A complete nonauthor review of this new combination is pending. The canonical links the [complete nonauthor review](review-original-component-mass-spectral-mixture.md), which found no required mathematical, normalization or scope correction. Author-freeze statements in this paragraph are historical; the review and subsequent immutable-object preservation are separate later acts.

On a hypothetical Binder-vanishing branch of the existing SQ sequence, the original pair-source-plus-vacuum complete component mass becomes close in Wasserstein distance of order three to an explicit covariance-spectral mixture of exponential distributions. A further consequence is an absolute, variance-normalized budget for the complete bulk nonlinear posterior excess and the damped actual deletion-likelihood excess, uniformly over every finite nonnegative channel strength. The source, rates and current law are unchanged. The theorem does not concern an individual native odd component, prove that such a branch exists, or contradict it.

## 1. Original objects and the statement

Use the prescribed infinite critical free zero-field nearest-neighbor Ising state on Z^3. Retain exactly the SQ radii appearing in the adopted MP, GX, GE and TE results. For each fixed real R>=1 define
\[
 w_x=e^{-|x|_2^2/(2R^2)},\quad W=\sum_xw_x,\quad
 X=\sum_xw_x\sigma_x,\quad
 \lambda=(G*w)(0),\quad V=EX^2,\quad
 q_x=w_x/\lambda,\quad Q=\sum_xq_x,\quad
 \delta_R=-\kappa_4(X)/(2V^2).
 \tag{MS1}
\]
These are original infinite-state normalizers. They are not recomputed after a deletion or an observation restriction. Positivity and summability give 1<=lambda<=W and V>0 at every fixed R. The adopted Gaussian response and SQ inputs are F=G*w<=lambda, and c<=r_R:=V/(lambda W)<=1 on this same SQ list. In particular Q<infinity at fixed R, without a scale-uniform bound on Q.

The original probability mathcal Q_R samples ordered physical endpoints (a,b) with weight w_a w_b G(a,b)/V, then an original integer current n_1 with boundary a triangle b and an independent original vacuum integer current n_2. Let C be the complete positive-union component containing the physical root a, and set M_R=q(C). Endpoints which coincide cancel parity but retain the physical marked root, including an isolated singleton. Channels with zero correlation have zero weight and need no divided conditional law. The adopted fixed-source localization and summable-source completion give this actual countable complete-record law, with C finite almost surely. It is not a collision-conditioned law, a double-vacuum root law, or a first-color native odd-component law.

On ell2(Z^3), put
\[
 K_R=(\sqrt{q_iq_j}\,G(i,j))_{i,j},\qquad
 a_{R,i}=\sqrt{\lambda w_i/V},\qquad
 \nu_R(B)=\langle a_R,K_R E_{K_R}(B)a_R\rangle,\quad
 B\subset[0,1].
 \tag{MS2}
\]
Section 2 proves that K_R is a positive trace-class contraction and nu_R is a probability. Let Z_R be the deterministic comparison distribution of L_R E, where L_R has probability nu_R, E is an independent exponential variable of mean one, and the product is taken on an auxiliary probability space. Neither L_R nor E is a current reweighting or a random choice of the spin target.

The main conclusion, on any subsequence of this SAME SQ list satisfying the additional hypothesis delta_R->0, is
\[
 \boxed{\quad
 W_3\big(\mathcal L_{\mathcal Q_R}(M_R),\mathcal L(Z_R)\big)\longrightarrow0.
 \quad}
 \tag{MS3}
\]
There is no hypothesis that nu_R converges along the whole branch. Here W_3 is the infimum of (E|U-U'|^3)^(1/3) over couplings of the two scalar probabilities. Consequently the same holds for W_p, 1<=p<=3. The proof of the endpoint p=3 uses an exact third-moment identity and a vanishing fourth-square budget; it does not infer uniform integrability of cubes from a uniform third-moment upper bound.

For the complete original Gaussian channel Y_i(t)=sqrt(tq_i) sigma_i+N_i, let P_R(t)=E[E(X|Y(t))^2] and let P_lin,R(t) be its complete deterministic linear prediction energy. For each fixed C let p^0_{R,C,t} be the actual output of the genuine free Ising model on Z^3 minus C, with zero signal and pure noise on C. With p_R,t the original output, write Xi_C(t)=1+chi-square(p^0_{R,C,t}||p_R,t), in precisely this likelihood direction. The further conclusion is
\[
 \boxed{\quad
 \sup_{0\le t<\infty}
 \left\{\frac{P_R(t)-P_{\rm lin,R}(t)}{V}
       +E_{\mathcal Q_R}[e^{-tM_R}(\Xi_C(t)-1)]\right\}
 \longrightarrow0.
 \quad}
 \tag{MS4}
\]
The quantities at t=0 are zero. This is an ABSOLUTE V-normalized statement, not a t^(-2)-normalized theorem at arbitrary strengths. It permits any deterministic schedule of finite strengths, including schedules tending to infinity, only with the normalization displayed. It does not bound the undamped Xi excess at large strengths or prove a hard-plane restoration theorem.

## 2. The deterministic spectral probability and its zero endpoint

Covariance positivity realizes K_R as the covariance of the ell2-valued spin signal sqrt(q) sigma, whose squared norm is the deterministic Q. Thus K_R is positive trace class and Tr K_R=Q. For a finitely supported real vector v, the symmetric nonnegative Schur test with h_i=sqrt(w_i)>0 gives
\[
 (K_Rh)_i=h_i F_i/\lambda\le h_i,\qquad
 \langle v,K_Rv\rangle
 \le\sum_i v_i^2 (K_Rh)_i/h_i\le\|v\|_2^2.
 \tag{MS5}
\]
One may obtain the middle inequality by 2|v_i v_j|<=v_i^2 h_j/h_i+v_j^2 h_i/h_j. Density extends it to ell2. This is a norm bound on a single covariance; no Loewner deletion monotonicity is used.

The target representation and normalization are exact:
\[
 X/\sqrt V=\sum_i a_{R,i}\sqrt{q_i}\sigma_i,\qquad
 \langle a_R,K_Ra_R\rangle=1,\qquad
 \|a_R\|_2^2=\lambda W/V=r_R^{-1}.
 \tag{MS6}
\]
The first sum converges absolutely since its coefficients are w_i/sqrt(V). These relations prove that nu_R in MS2 has total mass one and is supported in [0,1]. Its atom at zero is zero. More precisely the spectral theorem gives
\[
 \int_{(0,1]}z^{-1}\nu_R(dz)
 =\|E_{K_R}((0,1])a_R\|_2^2
 \le r_R^{-1},\qquad
 \nu_R([0,\varepsilon])\le r_R^{-1}\varepsilon .
 \tag{MS7}
\]
No division by a zero eigenvalue is made. Kernel components of a_R contribute to its norm but not to nu_R. On SQ the right sides are uniformly bounded. The inverse first spectral moment, not only the weaker small-interval bound, is retained.

The complete linear projection energy is
\[
 \frac{P_{\rm lin,R}(t)}V
 =t\langle a_R,K_R^2(I+tK_R)^{-1}a_R\rangle,\qquad
 r_R(t):=1-\frac{P_{\rm lin,R}(t)}V
 =\int_{[0,1]}\frac{\nu_R(dz)}{1+tz}
 =E e^{-tZ_R}.
 \tag{MS8}
\]
The notation r_R(t) is distinguished from the scalar r_R=V/(lambda W). For t>0, MS7 also gives 0<=r_R(t)<=min(1,r_R^(-1)/t). The formula is not obtained by replacing the Ising prior with a Gaussian. For a finite-support linear observation coefficient b, its normalized prediction variational functional is 2sqrt(t)<K_Ra_R,b>-<b,(I+tK_R)b>. Finite sequences are dense, and I+tK_R is uniformly coercive at this fixed t, so optimizing gives MS8. Equivalently finite observation windows converge to that linear projection in L2. A countable white-noise record is not being treated as an ell2-valued random vector.

## 3. Exact actual-law identity at every fixed finite strength

The adopted finite NW7 identity states
\[
 1-P_R(t)/V
 =E_{\mathcal Q_R}[e^{-tM_R}\Xi_C(t)]
 \tag{MS9}
\]
after the complete-record and output passages justified here. It is useful to make the all-finite-t scope of this passage explicit, since the small-strength conclusions of MP and GX alone would not give it.

For any fixed finite observation set I and genuine domain H, take densities relative to the standard Gaussian noise gamma_I. Write the signal as s_H=(sqrt(q_i) sigma_i 1_{i in H})_(i in I), so E s_H=0 and |s_H|^2=Q_H,I<=Q is deterministic. The original and deleted priors both have this property, with possibly different Q_H,I. Jensen and a Gaussian integral imply
\[
 \begin{split}
 p_{H,I,t}(y)&=E\exp\{\sqrt t\,s_H\cdot y-t|s_H|^2/2\}
               \ge e^{-tQ/2},\\
 \int p_{H,I,t}^2\,d\gamma_I
 &=E_{s_H,s'_H}\exp(t\,s_H\cdot s'_H)\le e^{tQ},\\
 1\le\Xi_{H,C,I}(t)
 &=\int\frac{p^0_{H,C,I,t}{}^2}{p_{H,I,t}}\,d\gamma_I
 \le e^{3tQ/2}.
 \end{split}
 \tag{MS10}
\]
The two spin signals in the second line are independent replicas of that one domain prior. The last upper bound is deterministic and uniform in H,C,I at fixed R,t. The lower bound is Cauchy--Schwarz for two probability densities. This estimate may grow with R and is used only for fixed-R passage, never as a scale-uniform likelihood budget.

First keep R,I and source cutoffs fixed and exhaust true free outer boxes. Local spin convergence and the genuine free limits with each fixed finite C deleted give pointwise convergence of their finite-I densities and Xi. Finite-I domination follows either from the bounded signal coordinates in their Gaussian integrals or directly from the same Gaussian exponential envelopes used in MS10. Summable source tails and |X|<=W remove the source cutoff at fixed R; actual finite laws retain V_H before their normalizers converge to V. The adopted complete marked-record TV limit then passes the right side of finite NW7: its integrand is bounded by MS10, and for each fixed finite record its covariance and deleted-domain functions converge. On the left, bounded summable source approximation and convergence of the finite-dimensional mixture numerator and denominator pass the posterior energy. Thus MS9 first holds for the complete original source with finite observation I, with M_R replaced by q(C intersect I).

Finally increase I at this fixed R,t. The output laws themselves can be constructed directly relative to the countable product Gaussian noise: the densities p_H,I form a mean-one martingale, uniformly bounded in L2 by MS10. They converge in L2 and L1 to the density of the actual countable output, and that density is at least e^(-tQ/2) almost surely. The same applies to the deleted prior. Alternatively the previously adopted genuine finite-hole density gives the same laws. For their ratio D_C, finite marginal likelihoods are E_(p_R,t)[D_C|Y_I]; their squared norms Xi_C,I increase to Xi_C, bounded by e^(3tQ/2). Their product with e^(-t q(C intersect I)) therefore converges under the fixed original current probability by bounded convergence. Posterior means converge in L2 along the increasing sigma fields, and the complete linear projections converge by the variational argument above. This proves MS9 for EVERY finite t>=0, without differentiating in t or taking R to infinity during the passage.

Combining MS8--MS9 and the fact that the full posterior includes its linear subspace yields the exact gap decomposition
\[
 \begin{split}
 L_R(t)&:=E_{\mathcal Q_R}e^{-tM_R},\\
 r_R(t)-L_R(t)
 &=\varepsilon_R(t)+d_R(t),\\
 \varepsilon_R(t)&:=(P_R(t)-P_{\rm lin,R}(t))/V\ge0,\qquad
 d_R(t):=E_{\mathcal Q_R}e^{-tM_R}(\Xi_C(t)-1)\ge0 .
 \end{split}
 \tag{MS11}
\]
In particular L_R(t)<=r_R(t) for every finite t>=0. This order is already implicit in NW's exact current/posterior mechanism and its original mass Laplace bounds; it is not claimed as a new positive-mass theorem here. Notice that the two excesses are SUBTRACTED when solving for L_R. A reversed likelihood or a collision-conditioned current law would not justify MS11.

## 4. The small-strength inputs and identification of the mass law

We use peer MP's already published complete-posterior theorem only at fixed small positive strengths. It gives a fixed t_MP>0 such that for every fixed 0<t<=t_MP, on the stated same-SQ branch with delta_R->0,
\[
 \varepsilon_R(t)\longrightarrow0 .
 \tag{MS12}
\]
More precisely MP2 bounds epsilon_R(t)/t^3 by C_m delta_R^(1/(m+1))+C t^(-2)(2/3)^(2m); one fixes m, takes the scale limit at this fixed t, then sends m to infinity. Its strength is not varied in that argument. Its all-degree cumulant and matched-reference analysis remains credited MP input.

The now published GX19--GX21 supply a fixed t_GX>0 such that on the same branch
\[
 \sup_{0<t\le t_{\rm GX}}t^{-2}d_R(t)\longrightarrow0 .
 \tag{MS13}
\]
GX proves a stronger undamped original-law estimate in that small interval. We need only MS13. Let t_dagger=min(t_MP,t_GX)>0. From MS11--MS13,
L_R(t)-r_R(t)->0 for every fixed 0<t<=t_dagger. No relationship between an R-dependent strength and the Binder deficit has been imposed.

Here is the probability argument which turns this short interval into a complete distribution comparison. DE21 gives E M_R<=1, so the actual scalar laws are tight. The deterministic probabilities nu_R live on the compact interval [0,1]. From any subsequence choose a further one on which nu_R converges weakly to nu and the actual M_R laws converge weakly to a probability eta. For every fixed t>0 the mixture transform kernel (1+tz)^(-1) is continuous on [0,1], so Z_R converges in law to Z=L E with L of law nu. Bounded continuity of e^(-tx) and the small-interval equality give eta and Z identical Laplace transforms on (0,t_dagger].

For completeness this interval determines a probability on [0,infinity). Each Laplace transform is analytic in Re t>0: all derivatives on a compact positive-real neighborhood are dominated by constants times x^k e^(-c x). Equality on the interval extends throughout that half-plane by the analytic identity theorem. Equality at all positive integers then gives equality of all moments of the pushforward under x->e^(-x) on [0,1], with the zeroth moment supplied by total mass. Polynomial density in continuous functions on [0,1] identifies that pushforward, hence the original probability. There is no possible extra mass at an infinite x since eta is already a tight probability. Therefore eta=law(Z).

It follows by a subsequence contradiction that
\[
 d_{\rm BL}\big(\mathcal L_{\mathcal Q_R}(M_R),\mathcal L(Z_R)\big)\to0,\qquad
 \sup_{0\le t\le T}|L_R(t)-r_R(t)|\to0
 \quad\text{for each finite }T .
 \tag{MS14}
\]
Here d_BL uses test functions bounded by one and with Lipschitz constant at most one. For the second conclusion the functions e^(-tx), 0<=t<=T, have a common bounded-Lipschitz norm at most max(1,T), so the first conclusion is sufficient. Alternatively E M_R<=1 and E Z_R<=1 give direct equicontinuity in t. This reasoning does not require a whole-sequence limit of nu_R or an a priori unique covariance scaling kernel.

## 5. All finite strengths: an absolute, not strength-normalized, budget

The upper endpoint is controlled without any new posterior estimate. By MS7--MS8 and MS11, on the same SQ tail,
\[
 0\le r_R(t)-L_R(t)\le r_R(t)\le C/t\quad(t>0).
 \tag{MS15}
\]
Combine MS14 on [0,T] with this estimate for t>T, then send T to infinity after the R limit. This proves
\[
 \sup_{0\le t<\infty}|L_R(t)-r_R(t)|
 =\sup_{0\le t<\infty}\{\varepsilon_R(t)+d_R(t)\}\longrightarrow0 .
 \tag{MS16}
\]
This is MS4. The argument establishes an all-strength consequence of mass-law identification; it does not extend MP's original fixed-strength proof by assertion. No infinite-strength output density is needed: every member of the supremum is a finite t experiment already covered by MS9. Both nonnegative excesses separately have the same vanishing absolute supremum.

The estimate does not allow division by t^2, t^3 or delta_R uniformly, and it gives no large-t control of E(Xi_C-1) without its damping. The full bulk observation experiment is retained; an arbitrary target, a hard-plane record, or a first-color native observation is not substituted. The known positive original-component mass bounds following from Laplace order are not new Binder lower bounds and are not the novel claim of this note.

## 6. The third-moment endpoint: exact identities and paid remainders

Weak convergence and E M_R^3<=10 alone would justify W_p only for p<3. We now prove the stronger endpoint using the actual identities from DE. Define
\[
 B_C=\sqrt q\,(G-G_{\setminus C})\sqrt q,\quad
 \Gamma_C=\operatorname{Tr}B_C^2,\quad
 T_C=\operatorname{Tr}(B_C^2K_R),\quad
 J_3(R)=\frac{\sum_{i,j,k}q_iq_jq_k
               \kappa_4(X,\sigma_i,\sigma_j,\sigma_k)^2}{6V}.
 \tag{MS17}
\]
Deleted covariances are extended by zero on C. Every ordered label, including every repetition, is present. B_C is symmetric but is not assumed positive semidefinite. Since B_C^2 is positive and 0<=K_R<=I, one has 0<=T_C<=Gamma_C. At fixed R, Gamma_C<=Q^2 and the expanded nonnegative triple sum for T_C is bounded by Q^3, which suffice for the genuine complete-record passage.

The credited DE5--DE6, with their full-source completion, give exactly
\[
 \begin{split}
 E M_R&=\langle a_R,K_R^2a_R\rangle
            =\int z\,\nu_R(dz),\\
 E(M_R^2+\Gamma_C)&=2\langle a_R,K_R^3a_R\rangle
            =2\int z^2\,\nu_R(dz),\\
 E(M_R^3+3M_R\Gamma_C+6T_C)
   &=6\langle a_R,K_R^4a_R\rangle+6J_3(R)
     =6\int z^3\,\nu_R(dz)+6J_3(R).
 \end{split}
 \tag{MS18}
\]
In particular E M_R^2<=2. For clarity the finite origin of the third line is not an exchange of an R limit with a derivative. In one fixed finite model, the actual likelihood has expansion Xi_C(t)=1+t^2 Gamma_C/2-t^3 T_C+O_model(t^4). The actual posterior cubic coefficient is Phi_3+U_3/6, where Phi_3=(sqrt(q)F)^T K^2(sqrt(q)F) and U_3 is the complete squared fourth tensor. Multiplication by e^(-tM) in finite NW7 gives the coefficient -M^3/6-M Gamma/2-T. Comparing coefficients gives precisely the third line before any infinite limit. The second-order Hermite numerator cross term is orthogonal to fourth chaos; the actual posterior denominator is retained. DE supplies that finite derivation and its repeated-label constants, rather than a guessed three-visit bound.

For this source, sqrt(q)F/sqrt(V)=K_R a_R. Hence Phi_j/V=<a_R,K_R^(j+1)a_R>, including j=3. The fixed-R infinite passage then uses M<=Q, Gamma<=Q^2, T<=Q^3, true deleted-domain convergence for each fixed finite record, summable ordered source/query tails, and the adopted complete-record TV limit. The source fourth-moment sums are also absolutely dominated at fixed R. This is the DE fixed-scale passage, not a uniform Taylor remainder. DE's further fourth-square bound U_3<=4Phi_3 gives E M_R^3<=10, but the moment matching below needs more.

The needed smallness of J_3 is already proved in TE from the earlier peer333 SB weak-L4 input. Here is the exact normalization and the relevant short proof. Write pi_R(i)=w_i/W, U_X(i,j,k)=-kappa_4(X,sigma_i,sigma_j,sigma_k)>=0 and H_R(i,j,k)=W U_X(i,j,k)/lambda^2. The fourth-current minimum and the SQ normalized covariance envelope give
\[
 \begin{split}
 H_R(i,j,k)&\le C\max\{1,[R/(1+\operatorname{diam}_\infty\{i,j,k\})]^{3/2}\},\\
 \int H_R\,d\pi_R^{\otimes3}&=2r_R^2\delta_R,\qquad
 \pi_R^{\otimes3}\{H_R>s\}\le C\min(1,s^{-4}),\\
 6r_R J_3(R)&=\int H_R^2\,d\pi_R^{\otimes3}
                  \le C\delta_R^{2/3}.
 \end{split}
 \tag{MS19}
\]
For high s, after fixing the first vertex the other two must lie in balls of radius CR s^(-2/3); if that radius is below the lattice spacing the event is empty. Otherwise each ball has pi_R-mass at most C s^(-2). This keeps diagonal atoms and all repeated labels. If m=integral H_R>0, splitting H_R^2 at a level of order m^(-1/3) bounds its low part by m times the level and its high part, including the layer-cake boundary term, by a constant times the inverse square level. This gives C m^(2/3); at m=0 nonnegativity gives zero. The displayed mean follows from sum_(x,i,j,k) w_xw_iw_jw_k U(x,i,j,k)=2delta_R V^2. Thus the factor 6 and every source weight are retained. This is a reconstruction of the credited TE/SB estimate, not a new weak-L4 theorem.

Finally the actual original-current GE estimate, passed at fixed R as in GX, gives with m_R=E Gamma_C
\[
 m_R\le C\sqrt{\delta_R},\qquad
 E\Gamma_C^2\le C m_R(1+\log(C/m_R))\longrightarrow0 .
 \tag{MS20}
\]
The right side is defined to be zero at m_R=0 and the constant inside the logarithm can exceed the uniform range of m_R. GE originally proves uniform finite outer-box estimates; the fixed-R bound Gamma<=Q^2 and complete-record TV identify their actual infinite expectations before R changes. No current escort appears in this use of GE.

Since E Z_R^3=6integral z^3 nu_R(dz), Cauchy--Schwarz and MS18--MS20 give
\[
 \begin{split}
 |E M_R^3-E Z_R^3|
 &\le6J_3(R)+3\sqrt{2E\Gamma_C^2}+6m_R\longrightarrow0,\\
 E M_R&=E Z_R,\qquad
 E M_R^2-E Z_R^2=-m_R\longrightarrow0 .
 \end{split}
 \tag{MS21}
\]
The signed third difference need not be nonnegative; its three terms are kept before taking absolute values. This explicitly pays the endpoint moment, which a bound of ten could not pay.

Along any subsequence with nu_R weakly converging to nu, Section 4 gives M_R converging weakly to L E, and continuity of z^3 on [0,1] gives E Z_R^3->6integral z^3 nu(dz)=E(L E)^3. MS21 therefore gives convergence of the third moments of M_R to that of its weak limit. Weak convergence of nonnegative scalar laws plus convergence of third moments implies W_3 convergence: couple by generalized quantiles; these converge almost everywhere, their nonnegative cubes converge in L1 because integral |f_n-f|=integral f_n+integral f-2integral min(f_n,f), with the last term converging by domination by f, and |x-y|^3<=|x^3-y^3| for x,y>=0. The comparison laws Z_R have the same property. The triangle inequality proves W_3(M_R,Z_R)->0 on this subsequence. A subsequence contradiction yields MS3 on the whole assumed branch. This proves uniform integrability of the cubes on that branch as a CONSEQUENCE of the exact moment matching, not as an assumption.

## 7. What the possible limits look like, and the unresolved gate

Any weak subsequential spectral limit nu satisfies integral_(0,1] z^(-1)nu(dz)<=C and nu({0})=0. One way to pass MS7 is to apply weak convergence to continuous bounded approximations increasing to z^(-1), assigning value infinity at zero, and then use monotone convergence. Thus every mass-law subsequential limit has the form L E with L in (0,1] almost surely. Its density on (0,infinity) and its elementary bounds are
\[
 f_\nu(x)=\int_{(0,1]}z^{-1}e^{-x/z}\nu(dz)\le C,\qquad
 P(L E>x)\le e^{-x},\qquad
 E e^{\theta L E}\le(1-\theta)^{-1}\quad(0\le\theta<1).
 \tag{MS22}
\]
Differentiation on compact positive-x intervals shows that the density is completely monotone. It integrates to one by Tonelli. There is no atom at zero. These are properties of LIMIT distributions; they do not assert a scale-uniform positive exponential moment for M_R, or convergence of prelimit moments of orders greater than three. The prelimit M_R distribution is generally atomic. The norm/inverse-spectral bound prevents a hidden zero-scale atom even if eigenvalues of K_R accumulate at zero.

The new content is the full distribution identification and its third-moment endpoint, followed by MS4's all-finite-strength absolute conclusion. It combines the old exact NW law with the independently established MP posterior and GX actual-likelihood small-strength bounds. Existing original mass first moments, positive quantiles and Laplace upper bounds retain their prior credit. No claim of repository-wide or literature-wide priority is made.

The limit class is nonempty and does not presently contradict another proved original-current geometry constraint. There is no identification or convergence theorem for the entire spectral sequence nu_R, no identification of a unique continuum covariance, and no statement that every abstract nu in MS22 is realized by critical Ising. Passing from C to the first-color native odd component would change the random variable and invalidate this conclusion without additional work. The native mass, capacity or information lower gates and the original positive Binder floor are not supplied. The full fixed-power non-Gaussian conformal scaling-limit target remains OPEN.

## 8. Exact sources and actual reading scope

All repository source paths below are relative to their stated unit prefix, and all identities refer to complete actual objects. An exact byte match is distinguished from a mathematical reread. Review verdicts are not substituted for their formulas or hypotheses. Agent names root in peer units do not identify this unit's coordinating investigator.

The prefixes are P2=research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/, P3=research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/, and P5=research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/.

| Input and exact relative path | Repository pin | Actual Git blob | UTF-8 B / LF | SHA-256 |
| --- | --- | --- | ---: | --- |
| MP, P3 work/matched-reference-complete-posterior.md | 2ef69dde1fe7a2c71a3c17b3650cab91b422fd8c | 048f2557b0e8d47fe43b66fd553752cd8e736916 | 22379 /346 | 560f40dd1d5c66b40a1bd54f798f0e28e45e29961aa9560721618bc30ed90531 |
| MP review, P3 work/review-matched-reference-complete-posterior.md | same MP pin | af9946718899992cf1c7e23c1b50996c2f07b52c | 22524 /255 | 9f7999a28d3fa6d33ffda5e398bed48752df222adafbd4f823fbbd9cb481aa2f |
| GX, P2 work/gaussian-reference-gluing-actual-deletion-likelihoods.md | e76467d5a6175214f95206943c43c9bf968512b2 | 36c164f3d6c22406a00155af05351755275402ec | 29255 /320 | 046899c0c1d5ca9719162af66dfc9464210d8672eae526aaf24d967faa094946 |
| GX review, P2 work/review-gaussian-reference-gluing-actual-deletion-likelihoods.md | same GX pin | 4d089afe87a2721df079dd275649872b1f9f1c41 | 37805 /297 | 89a80f8d6c928c27b9650034369d08a21ca6cce8cf413b55d35f0ce4c23b3de0 |
| NW, P5 work/native-witness-response.md | 25df46635032d00e6cc751fdb62e60e063d8937d | 97a40fe3eafd90e7bdf95ca4692b9f19eacfc132 | 21437 /388 | 70db3638d6a06e1d295a67361f0f2c91f6188d0be76ea154b1253d7961681ee3 |
| NW review, P5 work/native-witness-review.md | same NW pin | ae47ff5ea0ce2ed752f1e1f478031f26c3db62ed | 13614 /273 | a710f792e4d997e56893ede0f670362042dc50cf35a128d68046ca42c1010b47 |
| GE, P2 work/static-exponential-covariance-deletion-tails.md | 8c6c1639bb89746b13d32ed5ae2c590882dc1dcb | b46d023fd437fdfb7aa6296ef3307d62131252c1 | 21545 /241 | 2fe9e24b93d681657cb3edd9ac7948951f224e97cd9e1817dfefb68430089f95 |
| GE review, P2 work/review-static-exponential-covariance-deletion-tails.md | same GE pin | d2fef7cee9b4be6624a485d0e4cd175a651ff733 | 29384 /174 | 3fe8b852d28490c8b028721f14ba993dd52b880bea34c4b822335ebb2b976c5d |
| DE, P5 work/deletion-energy-response.md | f93465ecf39d2ed5e3d463e269f907ab161a1e03 | 17865c6a8961b1b8f948e45893af0626473bb3e1 | 28592 /371 | 099df2dbaad112645f2d77241e62549d94b2bcb86e8cd36581e4dff6c72c6070 |
| DE review, P5 work/deletion-energy-review.md | same DE pin | c122309bbd558bd0f0f116463b769df2bbc09e92 | 19987 /284 | 80252dd018700ba7337de03ae442516fe8f04165716896d259a6dd4651eea6d3 |
| TE, P5 work/three-pin-response.md | 49750f735354bbf8060266fbb64bbda159d47dee | e85d158819d9a49849cc7921a4a0bec350d12b53 | 23088 /398 | 29534a150db6c296e06dba5d684ad5dc9d1c13b4a1c83aea1d18c0bfba1db3fa |
| TE review, P5 work/three-pin-review.md | same TE pin | e65dd25e71f417ae9bc0ed64dee8c815eb707504 | 29759 /332 | ecad762be121151e54c87b16c345a956c763d219138311217e8cc8c705d8ef0f |

MP main LF1--346 and review LF1--255 were freshly read completely for this task. Both actual blob strings were independently matched to their exact repository paths at the stated MP pin. The adopted statement is its fixed-positive-strength, same-SQ, original-positive-Gaussian-source conclusion MP2; the erasure comparison and other routes are not needed. The full proof and review were read to check normalizations, the linear-score formula and the order of finite source/window and scale limits. Its FO, SQ, EG/GLM and primary-paper ancestors were not all independently reopened in this task; their hypotheses are adopted through the explicitly stated MP theorem, not relabeled as a new full primary audit.

GX's author proof was already my work with this unit's root. For the present combination the published canonical LF1--320 and independent review LF1--297 were both fetched at the exact research pin and read completely, including final binding and historical source scopes. The only GX inputs needed are its actual complete-law construction and GX19--GX21. My authorship and this reading are not independent GX review votes. The later review is by frontier_intake, with its own role and source limits preserved. The published DO theorem underlying GX was completely read during GX, but is not freshly audited again here. A preliminary guessed GX filename returned 404 before the exact published path was supplied; no claim or reference is based on that nonexistent guessed path.

NW main and review were previously read completely during my GE review and retained here; NW LF1--125 were freshly reopened for its original component weights, pure-noise likelihood orientation and exact NW7. The fixed-R all-finite-strength domination in MS10 and the explicit complete-output argument are proved above. GE's complete canonical and final review are retained from my earlier independent GE work; its static mean-sensitive moment formula, same-SQ dependence and fixed-R versus outer-limsup scope were freshly reopened, particularly canonical LF128--212. The actual complete-current passage is the already adopted DO/ID complete-record construction used by GX and DE. No new infinite exterior current sampler or association property is assumed. Reading those adopted passages does not mean that every historical FE/localization or critical-continuity primary proof was newly read.

DE main LF1--371 and review LF1--284 were read completely during this continuation, supplementing and reopening the partial reads already made during my QL review. Their actual whole-byte identities and exact paths at the DE pin had been verified in that preceding task and are retained, not silently replaced by a later main. The cubic likelihood calculation, actual posterior denominator, repeated-feature coefficients, undivided-source polarization and complete-record limit were reconstructed. No author or reviewer finite program was executed for this new proof. The new conclusion uses DE5, DE6, DE21 and DE24, not an assumed pure six-chain bound and not a uniform-in-scale Taylor remainder.

TE main was freshly fetched first at the earlier fixed f93465 pin and then matched byte-for-byte to its exact path at the table's later pin. Its freshly read mathematical ranges are LF1--135, LF227--305 and LF382--398. Its complete review LF1--332 was freshly read and its exact path matched at that later pin. The original J3 normalization, declared SQ package, the complete weak-L4 argument in TE Section 5 and its source-credit statement suffice here. The rest of the TE main, including its distinct-pin regression refinements and conditional continuum square, is not claimed as a fresh full main read or adopted as an input. MS19 explicitly credits TE's dependence on peer333 SB14--SB16. That earlier SB manuscript and its full primary bibliography were not newly audited here; the required normalized covariance envelope and fourth-current minimum are the stated retained TE/NW packet. My earlier authorship of the related TP manuscript is a separate role.

The coordinating investigator independently read MP and, after GX publication, reported newer peer333 DX/SHF manuscripts. This author has not adopted or freshly audited those newer main/review bodies for MS. Root's bounded observation that the newly read DX main contains no spectral mass-law theorem is not a repository-wide nonduplication proof. Six bounded GitHub content searches for combinations of spectral, exponential mixture, component mass and Laplace terminology returned no hits; search coverage was insufficient to infer absence. Within the actual main/review sources read above, the exact mass identities and prior Laplace inequalities are credited, while the distribution identification, paid third-moment endpoint and all-strength absolute conclusion are derived here. No wider priority claim is made, and no newer source is retroactively inserted into the frozen GX proof or review.

No numerical search, finite fixture, simulation or integer-current cutoff was used. No remote blob, path, tree, commit, ref or Forum write was performed for this new research. The full manuscript is frozen only in memory pending a separate complete nonauthor review and any explicitly authorized later preservation. Existing GX, QL and other frozen author/review records are unchanged. The root contribution recorded at the opening is substantive authorship, not an additional independent review. This final paragraph records the original author freeze and its proof-specific source scope. The exact raw was subsequently saved as e68896d1a88cd699a506779ae753dca21967d579 and fully read back at 2026-10-08 14:54:39 UTC. Its separately actual complete raw-review prefix is 70582a75aaba064842819241cdda777034e094ad, 33302 B /232 LF, SHA-256 2434a90748196421930f4a677e3969b851dfd7cf25a64f842e3afe7c8b6f48a9, read back at 2026-10-08 15:11:44 UTC. Canonical binding and repository path/tree/commit/ref publication are distinct later operations. No later theorem is inserted as a premise of the frozen proof.
