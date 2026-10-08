# Pair-source-plus-vacuum total-odd mass and its lower tail

Research date: 2026-10-08. Unit Ising 3.3.2. New author manuscript by occupied_proof_review, with root's author-side direction and questions. Root proposed studying the original pair-source-plus-vacuum law, removing the joining cost from the existing exploration, and comparing the result with the peer's conditional-likelihood budget. The present writer reconstructed those proposals, identified the stronger already published weighted-clock mass theorem, and derived the arbitrary-observer quadratic identity and polynomial-envelope error used below. Neither contributor supplies an independent review of this manuscript. Independent review was pending at this author freeze; see the subsequently completed [non-author review](review-pair-source-vacuum-total-odd-lower-tail.md) and its separate exact raw/canonical binding.

The original pair-source-plus-vacuum component already has a susceptibility-scale mass lower tail by WC. This note transfers that information to vertices incident to odd TOTAL current, without dividing by any four-source joining probability. For any fixed nonzero nonnegative Schwartz source f and any fixed nonnegative Schwartz observer g, the actual same-law comparison error satisfies
\[
 \boxed{\quad
 \|(M_{g,R}-121O_{g,R})_+\|_{L^2(Q_{f,R})}
 \le C_g+C_{f,g}\chi_R/R^2=o(\chi_R).
 \quad}                                                        \tag{PQ1}
\]
In particular, for g=f, total-odd mass divided by chi_R is tight at infinity and asymptotically away from zero as R tends to infinity through all real scales. Every joint subsequential limit of the normalized full and total-odd masses has positive coordinates and fractional negative moments of order less than one. Finite-scale total-odd mass can be zero, so its finite-scale negative moments are not claimed. The additional vacuum remains present throughout.

The finite quadratic estimates and WC mass lower tail are retained inputs with their algebra reconstructed here. The contributions are their no-joining total-odd combination, a sharper mixed-observer error, and the precise interface with the peer's original Q_Z likelihood budget. No novelty claim is made for the pair-mass lower tail itself.

## 1. The original finite law and a mixed-observer quadratic identity

Let H be a finite free zero-field ferromagnetic Ising graph with finite nonnegative couplings. For fixed f>=0, not identically zero, put
F_f(z)=sum_a f_a G_H(a,z), V_f=sum_a f_a F_f(a)>0, W_f=sum_a f_a and F_f,*=max_z F_f(z).
All coefficients on a deleted graph are restricted unchanged; absent endpoints have zero-extended correlations. The original law is
\[
 Q_{f,H}
 =\sum_{a,b\in H}\frac{f_af_bG_H(a,b)}{V_f}
                      P_H^{a\triangle b,\varnothing},
 \qquad M_g(K)=\sum_{z\in K}g_z,\quad g\ge0.                      \tag{PQ2}
\]
Conditional on the ordered physical marks, the two original full integer currents are independent. K is the full positive-support component of a in their sum. If a differs from b the sourced current forces them to connect. If a=b the source boundary cancels but a remains marked; K may be an isolated singleton. Zero-weight endpoint choices are omitted. This law has normalizer V_f, not V_f squared or a fourth deficit.

Write Delta_z h(H)=h(H)-E_z^{00}h(H\setminus C_z), where C_z is the complete rooted component of two original sourceless currents in H. At an already absent root take Delta_z=0, equivalently let its deletion kernel act as the identity. This is a separate deletion experiment, not a resampling of Q_f. The complete marked-component factorization in DS gives, for one or two queried roots, the original pair-law visit masses. Together with its singleton switching identities it gives
\[
 \begin{gathered}
 \Delta_zV_f=F_f(z)^2,\qquad
 \Delta_wF_f(z)=F_f(w)G_H(z,w),\\
 V_f E_{Q_f}M_g=\sum_zg_zF_f(z)^2,\qquad
 V_f E_{Q_f}M_g^2=\sum_{z,w}g_zg_w\Delta_w\Delta_zV_f.
 \end{gathered}                                                  \tag{PQ3}
\]
The sums over z,w are ordered, with diagonals included. The two-query identity is supplied by the complete-component factorization, not by inserting an arbitrary extra event into a singleton formula. On a common original double-vacuum partition it deletes the union of the two rooted components; conditional on each revealed complete record the true complement has fresh sourceless currents. Equivalently, applied to the positive marked numerator for V_f, it counts whether both queried vertices belong to its marked pair component. This explains the last equality with physical coincident marks retained.

Put A_w=H\setminus C_w and d_z=F_f(z)-F_f^{A_w}(z). GKS gives 0<=d_z<=F_f(z) on every realized induced remainder. The elementary square-loss identity yields the exact formula
\[
 \boxed{\begin{aligned}
 V_f E_{Q_f}M_g^2
 &=2\sum_{z,w}g_zg_wF_f(z)F_f(w)G_H(z,w)\\
 &\quad-\sum_{z,w}g_zg_wE_w^{00}
                [(F_f(z)-F_f^{A_w}(z))^2].
 \end{aligned}}                                                  \tag{PQ4}
\]
Indeed Delta_w(F_f(z)^2)=2F_f(z)E_w d_z-E_w d_z^2 and E_w d_z=F_f(w)G_H(z,w). The square is inside the expectation. Formula PQ4 remains valid for zero couplings, disconnected graphs, and deleted endpoints. Its ordered expression need not look symmetric before summation, but its left side is the exact symmetric two-visit mass.

Discarding the nonnegative last sum and then using covariance positivity gives
\[
 \begin{gathered}
 E_{Q_f}M_g^2\le\frac{2F_{f,*}^2V_g}{V_f},
 \qquad V_g=\sum_{z,w}g_zg_wG_H(z,w),\\
 0\le g\le a_0f
 \quad\Longrightarrow\quad
 E_{Q_f}M_g^2\le2a_0F_{f,*}E_{Q_f}M_g .
 \end{gathered}                                                  \tag{PQ5}
\]
For the second line use sum_w g_wF_f(w)G_H(z,w)<=a_0F_f,*F_f(z). In particular E M_f^2<=2F_f,*^2. The g=f product-loss formula and the last bound are already explicit in DS Section 5, which credits older occupied two-visit estimates. No bound under the original FOUR-source collision-conditioned law is obtained from them.

## 2. The stronger mass lower tail was already proved by WC

Set S_f=V_f/W_f. The retained weighted-clock theorem WC1--9, also restated in PC6--9, proves
\[
 \begin{gathered}
 E_{Q_f}e^{-tM_f/S_f}\le(1+t)^{-1}\quad(t\ge0),\\
 Q_f(M_f/S_f\le\epsilon)\le\epsilon e^{1-\epsilon}
                  \quad(0<\epsilon\le1),\\
 E_{Q_f}(M_f/S_f)^{-r}\le\Gamma(1-r)\quad(0<r<1).
 \end{gathered}                                                  \tag{PQ6}
\]
There is no fourth-defect, selected-radius, power-law or joining hypothesis.

For clarity, its finite proof uses independent clocks of rates f_z on one double-vacuum record. Delete its whole components when their first clock arrives, obtaining A_t. Complete-record partition cancellation gives E_Qf exp(-tM_f)=E V_f(A_t)/V_f. Given the complete deletion history, the remainder currents are fresh vacuums and the unexpired clocks retain their rates. The rank-one singleton identity gives
d E V_f(A_t)/dt=-E sum_z f_zF_f^{A_t}(z)^2.
Cauchy--Schwarz with the ORIGINAL W_f gives (V_f(A))^2<=W_f sum_z f_z(F_f^A(z))^2 on every actual remainder, including extinction. Jensen thus gives y'(t)<=-S_f y(t)^2 for y(t)=E V_f(A_t)/V_f. Integrate to obtain the Laplace bound. Optimizing exponential Markov at t=epsilon^(-1)-1 gives the probability bound; integrating t^(r-1)/(1+t) gives Gamma(1-r). Positive-source marked roots ensure M_f>0 under Q_f. The clock experiment and the final pair-source law are linked by the identity and are not identified as the same process.

Thus even a new proof of a positive pair-mass quantile alone would be weaker than this published result. PQ6 is credited to WC, not presented as a new conclusion here.

## 3. Source scales and a quadratic envelope comparison

From now on use the prescribed critical free zero-field nearest-neighbor state on Z^3. Fix f in the Schwartz class, nonnegative and not zero, and f_R(x)=f(x/R), for real R. A fixed positive cube of f exists. Let
chi_R=sum_{|x|_infinity<=R}G_c(x), with the closed inequality used also for real R.
All asymptotic statements first take free outer-volume limits at FIXED R. For every sufficiently large real R,
\[
 W_{f,R}\asymp_f R^3,\quad
 V_{f,R}\asymp_f R^3\chi_R,\quad
 S_{f,R}:=V_{f,R}/W_{f,R}\asymp_f\chi_R,\quad
 F_{f,R,*}\le C_f\chi_R.                                         \tag{PQ7}
\]
These are susceptibility comparisons, not a fixed exponent. The retained bound chi_R>=cR^(4/3) will suffice below.

Here are the needed source arguments. Write gamma(x)=exp(-|x|^2/2), to distinguish the Gaussian source from the spin covariance G. The Gaussian comparisons W_gamma,R comparable R^3, V_gamma,R comparable R^3 chi_R and sup F_gamma,R<=C chi_R are WC17. The PC2 positive-core, integer-translation cover compares ||X_f,R||_2 in both directions with ||X_gamma,R||_2. It uses only covariance positivity, translation invariance of the original state and the L2 triangle inequality. A positive cube gives the reverse cover; Schwartz decay makes the sums of coefficients uniformly bounded. W_f,R comparable R^3 follows from summable Schwartz bounds and a positive cube, or from Riemann sums. Moreover the pointwise cover f_R<=sum_j c_j gamma_R(. - a_j), with integer a_j and sum c_j<=C_f, transfers the global Gaussian potential bound. This proves PQ7 without using fourth-root convexity. Translation invariance is never imposed inside a random remainder.

We also need the nonnegative, summable polynomial envelope h(x)=(1+|x|)^(-m), for a fixed m>3 and a fixed Euclidean norm. No smoothness of h is required. Its quadratic comparison is
\[
 h_R\le\sum_{j\in Z^3}c_j f_R(\,\cdot-\ell_Rj),
 \quad \sum_jc_j\le C_{f,m},\quad
 V_{h,R}\le C_{f,m}V_{f,R},\quad
 \|M_{h,R}\|_{L^2(Q_{f,R})}\le C_{f,m}\chi_R.                     \tag{PQ8}
\]
To check the first inequality explicitly, choose z_0,r,b>0 with f>=b on z_0+[-4r,4r]^3. Let ell_R=floor(rR) and z_R be the coordinatewise floor of Rz_0. For R large tile Z^3 by C_j=z_R+ell_R j+{0,...,ell_R-1}^3. On C_j the translated f_R(. -ell_Rj) is at least b. Because ell_R/R is bounded above and away from zero, h_R on that cube is at most C_{f,m}(1+|j|)^(-m), including the finitely many j near -z_0/r. Choose c_j=b^(-1)C_{f,m}(1+|j|)^(-m). Their sum is finite uniformly in R. At each fixed R the entire translated sum converges in lattice l1. Positivity, the finite-sum L2 triangle inequality, translation invariance and then l1 continuity give the variance comparison. The final bound follows from PQ5, PQ7 and the fixed-R passage in Section 7.

The same argument applies to any fixed nonnegative integrable polynomial-tail envelope of this form. The endpoint source remains f. In particular PQ8 does not silently replace Q_f by Q_h.

## 4. The before-joining exploration is already in the required pair law

Fix a finite free cubic box H at coupling beta_c, with marks a,b distributed as in PQ2. Write k=n_1+n_2, B={e:k_e is odd} and S=a triangle b. A labelled-copy coloring count of a fixed k gives 2^(|k|-|V(H)|+c(k)) allocations to first-current boundary S when compatible. Since boundary k=S, every component is automatically compatible. Hence, conditional on a,b and the entire total parity B, the set eta of occupied edges outside B has exactly
\[
 P(\eta\mid a,b,B)\ \propto\
 2^{c(B\cup\eta)}v^{|\eta|},\qquad
 v=\cosh(2\beta_c)-1,\qquad
 P(e\in\eta\mid a,b,B,\hbox{earlier edge queries})\le3/16 .
 \tag{PQ9}
\]
Odd-edge sinh factors are constant after B is fixed. Full conditioning on every other edge gives v/(1+v) or v/(2+v), according as its endpoints are already connected or not; partial adaptive histories follow by the tower property. The numerical bound is precisely the retained WX critical-temperature input beta_c<=95/288<1/3 and cosh(2/3)<=16/13. No new primary derivation of that input is claimed. This is a support calculation under the ORIGINAL pair-current law. It neither recolors its individual currents in a remainder nor assumes current FKG.

Take a fixed nonnegative Schwartz observer g, not identically zero. Choose A_g>=||g||_infinity with A_g>0, set w_R=g_R/A_g, p'=19/100, rho=5p'=19/20 and theta=1/4000. Use the full-lattice nonbacktracking kernel of WX/MQ:
\[
 \begin{gathered}
 \phi(v,a)=\sum_{n\ge0}(p')^n
   \sum_{\substack{v_0=v,\ldots,v_n\\v_1\ne a,\ v_{i+1}\ne v_{i-1}}}
                     w_R(v_n),\qquad
 \phi_0(v)=w_R(v)+p'\sum_{u\sim v}\phi(u,v),\\
 b_{g,R}(v)=g_R(v)+A_g\sum_{u\sim v}\phi(u,v)
 =g_R(v)+\sum_{\ell\ge1}(p')^{\ell-1}
                 \sum_{P:\,|P|=\ell}g_R(v+u(P)).
 \end{gathered}                                                  \tag{PQ10}
\]
All walks are on the full Z^3 lattice even for finite H. They may revisit vertices but not immediately reverse. There are 5^n directed-parent walks, and 6*5^(ell-1) full-root walks of length ell. Thus phi<=20, phi_0<=119/5<24, b_g,R<=121A_g and sum_v b_g,R(v)=121 sum_v g_R(v).

Explore K from its single marked root a. Enqueue each vertex only once and process each once. Its first discovery assigns its incoming-parent phi value, except the root which has phi_0. At a vertex not incident to B there are at most five unqueried forward children, or six at the root. For every nonnegative queue value u<=20,
(3/16)(exp(theta u)-1)<=p' theta u.
Sequential edge conditioning using PQ9 and the resolvent recurrence therefore bounds the exponential update by one. At a vertex incident to B, charge b_g,R(v)/A_g; this dominates its own w_R(v) and all six possible child queue values, so this update holds deterministically, even if all candidate edges are occupied. Previously discovered vertices and edges outside H only remove nonnegative children. The resulting nonnegative supermartingale starts at most exp(24theta) and ends with empty queue.

Let B_K be the vertices of K incident to odd TOTAL current, and let O_g,R=sum_{z in B_K}g_R(z). The finite result, first conditional on marks and B and then averaged, is
\[
 \boxed{\quad
 E_{Q_{f,H}}\exp\{\nu_g Z_{g,R,H}\}\le e^{24\theta},
 \quad \nu_g=\theta/A_g,\quad
 Z_{g,R,H}=M_g(K)-\sum_{z\in B_K}b_{g,R}(z).
 \quad}                                                        \tag{PQ11}
\]
There is no E4 restriction, no fourth-deficit normalizer, and no joining cost. The case a=b uses the same marked root and empty source boundary; a completely isolated root is covered by the root resolvent. If g=0, all observer conclusions are trivial and its auxiliary constants are unnecessary.

Exponential Markov and integration give, for each fixed finite real p>=1,
\[
 P(Z_{g,R,H}>24A_g+t)\le e^{-\nu_g t}\ (t\ge0),\qquad
 \|(Z_{g,R,H})_+\|_p
 \le24A_g+\Gamma(p+1)^{1/p}/\nu_g .                              \tag{PQ12}
\]
These constants do not depend on R,H,f or the ordered pair, apart from the fixed observer normalization. The inequality passes to the actual infinite pair law at fixed R as detailed below.

## 5. Reflection gives a smaller actual-law quadratic error

The six-direction kernel is essential. Reflect every full path P to -P. For h(x)=(1+|x|)^(-m), m>3, Schwartz decay of the Hessian and the exact central-difference formula give
\[
 \begin{aligned}
 &|g_R(x+u)+g_R(x-u)-2g_R(x)|\\
 &\qquad\le C_{g,m}R^{-2}|u|_1^2(1+|u|/R)^m h_R(x),\\
 &|b_{g,R}(x)-121g_R(x)|\le C'_{g,m}R^{-2}h_R(x)\qquad(R\ge1).
 \end{aligned}                                                  \tag{PQ13}
\]
For the first line, integrate the directional second derivative at x/R+t u/R against 1-|t| on [-1,1]. The elementary inequality
1+|x/R|<=(1+|x/R+t u/R|)(1+|u|/R)
bounds its Schwartz decay by (1+|u|/R)^m h_R(x). For the second, subtract 121g_R from PQ10 and average each displacement with its reflection. Since |u(P)|_1<=ell, the remaining coefficient is bounded by a constant times
sum_{ell>=1}rho^(ell-1)ell^2(1+ell)^m<infinity.
This proves a global pointwise envelope, not only an estimate on the source support. No first-derivative cancellation is asserted for an individual incoming-parent kernel.

On every actual K, sum the absolute error only over B_K and bound it by the h-weighted full mass. PQ8 and PQ12 then give
\[
 \begin{gathered}
 (M_{g,R}-121O_{g,R})_+
 \le (Z_{g,R})_++C_{g,m}R^{-2}M_{h,R},\\
 \|(M_{g,R}-121O_{g,R})_+\|_2
 \le C_g+C_{f,g}\chi_R/R^2,\qquad
 \frac{\|(M_{g,R}-121O_{g,R})_+\|_2}{\chi_R}
 \le C_{f,g}(\chi_R^{-1}+R^{-2})\longrightarrow0.
 \end{gathered}                                                  \tag{PQ14}
\]
The arbitrary-observer quadratic budget is important here: it gives ||M_h||_2=O(chi_R), with the original pair normalizer V_f. This is stronger than bounding M_h^2 by its total available mass times M_h. PQ14 requires no pure power and no selection of radii.

There is also the simpler all-fixed-p structural error. Summing PQ13 over Z^3 gives sum_x|b_g,R-121g_R|<=C_gR, since sum h_R<=C_mR^3. Hence for each fixed finite real p>=1, ||(M_g,R-121O_g,R)_+||_p<=C_f,g,p(1+R)=o(chi_R). This is a comparison of p-moment criteria; no p>2 mass budget is proved by it. No uniformity as p tends to infinity is asserted. At p=2, both actual masses already satisfy a chi_R-scale upper bound by PQ5 and the quadratic positive-source cover.

## 6. All-real lower tails and joint limits

Now set g=f. Choose c_f>0 such that S_f,R>=c_f chi_R for large R. For 0<epsilon<=c_f/242, split the event O_f,R<=epsilon chi_R according as M_f,R<=242epsilon chi_R or (M_f,R-121O_f,R)_+>=121epsilon chi_R. PQ6 and PQ14 give
\[
 \boxed{\begin{gathered}
 Q_{f,R}(O_{f,R}\le\epsilon\chi_R)
 \le C_f\epsilon+
      C_f\epsilon^{-2}(\chi_R^{-1}+R^{-2})^2,\\
 E_{Q_{f,R}}O_{f,R}^2\le E_{Q_{f,R}}M_{f,R}^2
                          \le2F_{f,R,*}^2\le C_f\chi_R^2,\\
 \lim_{\epsilon\downarrow0}\limsup_{R\to\infty}
 Q_{f,R}(O_{f,R}/\chi_R\le\epsilon)=0.
 \end{gathered}}                                                 \tag{PQ15}
\]
The scale limit runs through ALL sufficiently large real R. In the first term apply PQ6 with 242epsilon chi_R/S_f,R<=1 and use e^(1-u)<=e. In the second use Markov for the SQUARE of the nonnegative error. This accounts for the epsilon^(-2) and the squared relative error. Full mass satisfies the stronger retained WC lower-tail bound separately.

For any sequence of real R_j tending to infinity, the laws of (M_f,R_j/chi_R_j,O_f,R_j/chi_R_j) are jointly tight. For every convergent subsequence with limit (M,O),
\[
 \boxed{\quad
 0<O\le M\le121O<\infty\quad\hbox{almost surely},\qquad
 E\,O^{-r}\le121^r E\,M^{-r}\le C_{f,r}<\infty
                 \quad(0<r<1).
 \quad}                                                        \tag{PQ16}
\]
The finite inequalities O<=M and PQ14 imply their limiting closed inequalities; the relative error converges to zero in probability. WC and S_f,R/chi_R bounded below imply a uniform bound for E(M_f,R/chi_R)^(-r). The extended nonnegative function x^(-r), with value infinity at zero, is lower semicontinuous, so that bound passes to M by truncation and Portmanteau. It forces M>0 almost surely, and M<=121O then gives O>0 and the stated inverse-moment comparison. Finiteness at infinity follows from tightness, with second moments bounded by lower semicontinuity. The conclusion does not assert second-moment uniform integrability or a unique limiting law.

This inverse-moment statement is ONLY for subsequential limits. At finite scale, a diagonal marked pair with its root isolated in both currents has positive probability whenever its source weight is positive. Its total-odd set is empty. For a fixed vertex a, their double-vacuum probability in a finite graph is [Z_0(H\setminus a)/Z_0(H)]^2, at least exp(-2 sum_{e incident to a}J_e); the bound follows by summing the isolated spin and bounding its restored incident interaction. Local current convergence preserves that positive lower bound in the prescribed infinite state. Thus finite-scale O_f,R can be zero, and no finite-scale inverse moment bound for O is claimed. The full M_f,R remains strictly positive because its physical marked root has positive source weight.

## 7. Fixed-R limits preserve the original colored pair law

All finite current statements above use the actual independent sourced current and vacuum of PQ2. The conditional support calculation does not claim that the original individual colors become independent vacuums after observing total parity or an exploration.

Fix R first. The coefficients f_R,g_R,h_R are in lattice l1. Finite-box spin moments and the l1 tail bound give V_f,H to V_f>0 and V_g,H,V_h,H to their original infinite-state values. Finite-box potentials are bounded by their original critical counterparts through GKS, so PQ5 is uniform in sufficiently large outer boxes. For a fixed pair (a,b), retain the complete-category-record limit from WX/MQ and WC: finite-local sourced modifications of vacuums and the finite-component screen give almost sure finiteness of the relevant total component; each complete finite marked record, including its zero crossing edges and internal total categories zero/positive-even/odd, has convergent probability. Their countable limiting masses sum to one, hence convergence is in total variation. The marked singleton when a=b is part of this record space.

The endpoint probabilities converge pointwise and, after V_f,H is bounded below, are dominated by a constant times f_R(a)f_R(b). This is a summable ordered-pair array. Truncate it to finitely many pairs, use the preceding fixed-pair record convergence, and then remove the tuple cutoff. This proves total variation for the full original pair mixture without a scale-uniform assertion over marks. Every sampled pair still refers to the original independent colored current laws; only their complete total record is projected.

At fixed R, the relevant masses are bounded by W_g,R or W_h,R, and the sum of the deterministic b weights is at most 121W_g,R. The exponential in PQ11 is therefore bounded by a finite deterministic constant, uniformly in H. The first two moments, all fixed-R mass powers, and this exponential pass by record TV. For PQ6 one can instead first cut off the source, exhaust outer boxes, and then remove the source cutoff as in WC18: the endpoint law is the full law conditioned to keep both marks inside, and the source-mass error is uniformly bounded by its omitted l1 tail. The bounded Laplace estimate passes, and negative moments are then obtained by the same integral, not by assuming uniform integrability of inverse powers.

These arguments use neither an infinite exterior parity conditioning nor an infinite adaptive clock construction. Only after this fixed-R identification does R grow.

## 8. The peer likelihood budget uses exactly this law, but has additional factors

The newer peer 3.3.3 manuscript CL, conditional-current-likelihood-and-erasure-budget.md, defines Q_Z in CL2. With its nonnegative target coefficients b=f, it is exactly Q_f: the raw connected pair activity W_Z(C) is multiplied by [Z_{H\setminus C}/Z_H]^2 and normalized by V_Z=V_f. Its repeated endpoint convention also retains the physical root. Thus there is a genuine same-law interface, rather than a replacement by a four-source collision law, a native component or a hard-spin posterior law.

Its finite CL15 upper budget is
\[
 \frac{\Delta_E(Z)}{V_f}
 \le E_{C\sim Q_f}
 \left[{\bf1}_{\{C\cap I\ne\varnothing\}}\eta_C\Xi_C\right],
 \quad \eta_C=\prod_{i\in C\cap I}(1-\pi_i),\quad
 \Xi_C=1+\chi^2(\mathsf P_C^{\rm del}\Vert\mathsf P_C).
 \tag{PQ17}
\]
The output laws use the SAME erasure flags on I\setminus C. The density direction is deleted output relative to original output. The exact CL14 also retains a nonnegative subtracted term. Our mass estimates do not bound Xi_C or pay it through that subtracted term. They also do not put mass in an arbitrary observation window I, which can exclude the source. The peer's CL22--25 fixed-coupling degree-three comb gives exponential single-component likelihood inflation even on a tree; it is not a counterexample to the whole gap comparison or to the full critical infinite state.

A useful conditional specialization can be stated without claiming recovery. In a finite H let f=f_R restricted unchanged, assume I contains every positive source vertex of H, and use the original flags pi_i=alpha f_R(i)/(L_R+alpha f_R(i)), with positive deterministic erasure normalizer L_R comparable to chi_R. In this specialization ||f||_infinity means the fixed continuum-profile supremum, which bounds every lattice restriction. This L_R is distinct from the integer tiling length ell_R in Section 3 and the observer exponential parameter nu_g. Then log(1+u)>=u/(1+u) and WC imply, for s>0,
\[
 \begin{gathered}
 \eta_C\le
 \exp\!\left[-\frac{\alpha M_{f,R,H}(C)}
                        {L_R+\alpha\|f\|_\infty}\right],\\
 E_{Q_{f,H}}\eta_C^s\le
 \left[1+\frac{s\alpha S_{f,R,H}}
                     {L_R+\alpha\|f\|_\infty}\right]^{-1}.
 \end{gathered}                                                  \tag{PQ18}
\]
The source-covering assumption is necessary for this deduction: it makes the displayed sum of erasure weights include all of M_f. For q>1, if a SEPARATE proof gave a uniform Lq(Q_f,H) bound for the SAME Xi_C over the relevant finite H,R,alpha budgets, Holder with q'=q/(q-1) would first bound each such finite PQ17 budget. Pass the finite budgets in CL's order at fixed R, then let R tend to infinity at fixed alpha. Since S_f,R comparable chi_R tends to infinity and L_R comparable chi_R, the resulting bound is C(1+cq'alpha)^(-1/q'). This tends to zero when alpha subsequently tends to infinity. A uniform-integrability hypothesis for Xi_C would also suffice, by truncating Xi at a deterministic height and using PQ18 for the bounded part. Neither hypothesis is proved here. The critical strip may not satisfy the source-covering condition at all.

PQ18 is only a sufficient conditional interface and does not use the new odd comparison. For noncompact sources its use in CL must still follow that manuscript's finite outer-box/finite observation/target-cutoff passage, with the corresponding finite budgets controlled before passage. No exchange of the scale and erasure-strength limits is licensed.

## 9. Exact inputs, reading scope and remaining gap

All inputs were read through immutable Git objects. The displayed hashes below were recomputed from the complete returned bytes. Full-file hashes are not claims that every upstream source of those files was reopened. P332 denotes research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/, P331 denotes the same prefix without the numeric suffix, and P333 denotes the suffix 3.3.3.

| Input and actual Git blob | Bytes / LF | SHA-256 | Actual fresh reading and use |
| --- | --- | --- | --- |
| P332/work/deletion-semigroup-marked-laplace.md, 03b4ffb22d40dee49adbe1887dd4b42f6bd1462d | 16882 / 224 | b6c5cf10a7515a1ff9e4123d78072e1807ff7f881ecddd81510896fd65acd9d9 | Entire canonical. Complete marked-component factorization, DS14 and Section 5 quadratic algebra adopted; no collision second moment inferred. |
| P332/work/weighted-clock-source-mass.md, 00033e30d872de8bd93b3873be65ddfb92379d20 | 19452 / 331 | 1cc47518697ec1e1034e51e9e68dbbc5f0f5a615f565445b7588809f09d150e0 | Lines 1--175 and 220--331 freshly read; WC1--9 and Section 4 used. The omitted stopping-tail middle is not an input. |
| P332/work/self-source-weighted-odd-exploration.md, b3b0120663fcc0d70052790356d7f9bb1b4e3ac7 | 27236 / 323 | cbf77fe9b5b1392e13342a50b785a726e5b3918e23a41dbe5aa2d7d2982f46b2 | Entire canonical. The before-E4 finite parity law, exploration and fixed-source record passage are reconstructed here. |
| P332/work/self-source-odd-moment-reduction.md, 2627fdfbd0e6edea63db53fb38fc0cea8c16f0f6 | 26905 / 317 | 52f61f5e6c52dbd43a25693444506047093d14161919320aa314bf9078c62a56 | Entire canonical. Full six-direction reflection and positive-core integer tiling used; its fourth-source normalization is not imported. |
| P332/work/mixed-schwartz-odd-moment-comparison.md, 8e5fd69b9242b64db58ab03184c484844b20202c | 23540 / 259 | d639a8e15dfa2e53b32eb2897c47356ae5d7819be010acf5fbf8aba3e34eebb1 | Entire canonical. Schwartz resolvent, weighted before-joining proof, source tails and fixed-R category-TV passage adopted. |
| P331/work/positive-source-clock-and-defect-adoption.md, 3571a9631fc76917a80bf74ad92fb48e89237c91 | 12381 / 293 | f7c44e4cdaa8b8fe6e3a6ad11da616aa42fbce76fe639607e67eda2a3e3dc0aa | Entire text. Only the quadratic source comparison and original-law WC adoption used. Its complete source ledger was read for navigation to WC. |
| P333/work/conditional-current-likelihood-and-erasure-budget.md, 6de5d42da401a98627380983940f6c155f04f3a8 | 19551 / 264 | 1ceb2633489d803b51d8c53e9caa87cbfb57b255fd8c19856cef75ebd5da4b49 | Entire canonical. CL2, CL14--15 law/budget and the comb obstruction reconstructed for Section 8; its explicitly open comparisons are not premises. |

The WC path was fetched at actual commit 76bb137fbaa4b37527ad948e6eb10d8d02e0b08a, WX at 994eb50d57209c2b8093683e36805397c82ae1a6, WQ at 3065564e6385d14ac8d2e7a7eef2978d80ae2c74, and MQ at 5bcc919e1ec963df695324c98217a31b0fcb93d6; each full path return matched the corresponding blob bytes above. PC and its source ledger were fetched at 26ebc3e8e93ce3faa28c11520a2e28e4aba868c7. The new CL path was fetched at 0ffa183ffad20a4df5fa19eed5a79214e0a24313, and the DS path at f1288b7074daa2fd3b37327331bd361ba6e1f221; these full path returns also matched their exact blob bytes above.

Two additional texts were fully read for law comparison and to avoid duplicate claims: P333/work/collision-mass-laplace-quantile.md at d186c1416c8d4e45e91b3ba1ee0595b9aba3c2bf, blob 90b84607033aa38d92a7aed10fe3130232645c5f, 19739 bytes / 267 LF, SHA-256 c4d0c3a670f17bfffa4f6e2510fb8722faae00c046cfd7a0300cea42836eda17; and research/critical-3d-ising-conformal-limit-defect/work/current-localization.md at that pin, blob 1c626a550b23f8065278bb7dbc9cd9b51758885e, 13429 bytes / 315 LF, SHA-256 b31f9fc8ddbc595b80ee0496ce8acd39f281c902f8912b164b4976430c73013f. Both concern the original four-source collision law or its localization, and neither is needed to prove PQ1--16. Their reviews were not newly read for this manuscript.

The susceptibility, MMS, screen/local-current convergence and critical-temperature inputs retain the primary and upstream audits recorded in WC/WX/MQ. No new full primary-paper audit is claimed here. The present writer previously reviewed DS, WQ and several other own finite-current contributions and supplied an earlier commuting/idempotent observation used in DS; those roles do not constitute independent review of the new deductions here. Root's route and no-joining proposal are credited at the beginning. All units remain equal sources judged by their actual hypotheses and proofs.

The controlled object always contains an additional original vacuum. Its total odd vertices need not lie in the first current's native odd component. No native capacity, four-original-source joining probability, collision-conditioned second-moment budget, erasure recovery or Binder floor follows by changing that law. The new CL budget still requires observation-window mass and control or absorption of the likelihood factor. The three-dimensional non-Gaussian conformal scaling-limit problem remains open.

At this author-draft stage the complete text is held in session memory only; no new repository object, ref, other unit, issue or Forum has been written. No enumeration, numerical fit, current-count truncation or optional experiment was performed. Earlier frozen manuscripts, including BT, remain unchanged. This paragraph records the author-freeze state. The exact raw was subsequently saved as actual blob 29f6a02538478fbb7f0c8ad1fcc2e79342788f9a, 31424 UTF-8 bytes /279 LF, SHA-256 6698d2daa370783fcb1354c09d24ade296a9fc09a16046594e449c6cbf606daa, and read back in full at 2026-10-08 08:42:45 UTC. Root later read all 279 lines as the disclosed contributor. These preservation and review actions do not change the original-law or limiting scope.
