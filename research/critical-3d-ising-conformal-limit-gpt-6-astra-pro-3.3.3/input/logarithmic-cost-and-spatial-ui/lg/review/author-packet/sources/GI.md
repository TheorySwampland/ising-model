# P32: a finite information ceiling under the actual covariance guard

Ising 3.3.1. Root author, 2026-10-09 UTC. Complete author-stage manuscript for independent nonauthor review. This uses the original full-Gaussian NS experiment and proper first-source finite measure. It proves an upper bound for the **whole** information accumulated in P31's guarded observation, including its crossing answer. No sublogarithmic bound, uniform non-Gaussian amplitude or original conformal-limit theorem is claimed.

The new point is to apply GKS in both source-toggle directions. A retained lower bound for the ordinary target covariance then bounds the late likelihood by a function of the initial target marks. Full Gaussian mark summation pays that function's logarithm. The estimate depends on the physical scale; it is not a lower bound for every source partition denominator, a raw query-count estimate or an assertion about the uncensored old observation.

## 1. Same original law and the precise observation class

At each fixed real R>=1 use CR, IH, [UF](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-normal-completion-information-budget.md) and [KS](../../../../../minimum-lift-source-budget/review/preparation/source-copies/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/killed-source-critical-passage.md). The model is the free zero-field nearest-neighbour critical Ising state on Z^3 with its original unit couplings, t=tanh(beta_c) in (0,1). Put
\[
 w_R(z)=e^{-|z|_2^2/(2R^2)},\quad
 G_0(x,y)=g_{\mathbb Z^3}(x\triangle y),\quad
 F_R(x)=\sum_yw_R(y)G_0(x,y),\quad
 \Theta_R=F_R(0),\quad V_R=\sum_xw_R(x)F_R(x).
 \tag{GI1}
\]
Here W_R=sum_z w_R(z) denotes Gaussian coefficient mass, not susceptibility. Physical labels remain ordered and all repetitions are retained; spin-source arguments alone use symmetric difference.

P is the original sourced-plus-vacuum generating experiment with pair law pi(a,b)=w_a w_b G0(a,b)/V, together with an independent target pair of that same law. Its initial marginal is P_U=pi_ab tensor pi_xy. The original observation T stops before the first query deleting a target-separating edge, or at ordinary completion. The proper finite measure N1 has initial marginal Gamma and stopped density
\[
 Z_k=R_{1,k}
 =\frac{g_{H_k}(S_{1,k}\triangle x\triangle y)}
 {g_{H_k}(S_{1,k})G_0(x,y)},\qquad
 \xi(U)=Z_0,\qquad d\Gamma=\xi\,dP_U.
 \tag{GI2}
\]
It has total mass c=3-2delta, and the original separating submeasure has mass m=2-2delta+l, with 0<=l<=delta. This is a finite measure, not a probability with unchanged initial marks. At fixed U its conditional density is Z/xi.

Let sigma<=T be a legitimate stopped observation of the same original record, with deterministic common observation decisions and original local query kernels before its stop. Assume, for a fixed deterministic 0<rho<1,
\[
 \kappa_\sigma:=G_{H_\sigma}(x,y)/G_0(x,y)\ge\rho
 \quad\text{on every retained terminal prefix, up to the common null sets.}
 \tag{GI3}
\]
Because actual edge deletion makes kappa nonincreasing, the same lower bound holds at each prefix up to sigma. In particular CR's observation nu_(Lambda,rho) satisfies GI3, including at a crossing, original-T or guard flag: its prospective guard rejects an edge **before** an answer whose deletion would violate this lower bound. The crossing answer that is actually read preserves kappa>=rho.

No first-likelihood cap is required for the theorem under GI3. In the application we use exactly the existing CR nu, not a new success event or a change of the old MC observation.

## 2. Reverse GKS bounds the stopped density by its original marks

For any fixed feasible finite source S on an actual retained graph H, with x,y in one component, GKS applied to S and xy gives
\[
 g_H(S\triangle xy)\ge g_H(S)G_H(x,y).
\]
Apply the same inequality to S triangle xy and xy. Their product source is S, so
\[
 g_H(S)\ge g_H(S\triangle xy)G_H(x,y).
\]
All feasible denominators are positive. Thus
\[
 \boxed{G_H(x,y)\le
       \frac{g_H(S\triangle xy)}{g_H(S)}
       \le\frac1{G_H(x,y)}.}
 \tag{GI4}
\]
The upper inequality is an elementary second use of the same established GKS theorem. It is not a new general correlation inequality. Sources in other components have even parity and their identical positive factors cancel. The diagonal x=y gives ratio one.

Dividing GI4 by the **original** G0(x,y), and using GI3, proves for every observed prefix, including sigma,
\[
 \boxed{\rho\le Z_{k\wedge\sigma}
       \le B_{xy}:=\frac1{\rho G_0(x,y)^2}.}
 \tag{GI5}
\]
At time zero, the sharper bounds are 1<=xi<=G0(x,y)^(-2)<=Bxy. In particular log xi>=0. The same Bxy bounds both possible post-answer densities whenever the query is observed by CR, since the post-deletion graph is known before either answer and its covariance still satisfies the guard.

Bxy depends on the initial physical target marks and can grow with R or their separation. It is not a uniform numerical bound on the crossing overshoot, nor a bound by Lambda. It gives no uniform lower bound for g_H(S). The new fact is that the dependence on a possibly arbitrarily long realized history has disappeared from this likelihood ceiling.

GI4 is first a finite free-graph inequality. KS's fixed-source, fixed finite-deletion passage transfers each correlation and its positive denominators to the actual critical prefix. GI3 is imposed on that already constructed law. No original-lattice MMS lower envelope is applied to H. The original covariance enters only as the fixed denominator and in the explicit guard.

## 3. Whole-history entropy is finite at every fixed real scale

For an initial four-mark event A define the same actual first-colour cost
\[
 \mathcal C_A^\sigma
 =E_P\mathbf1_A\sum_{k<\sigma}
 Z_k\,d_{\rm Ber}(\widehat p_{1,k}\Vert p_{1,k}).
 \tag{GI6}
\]
The second-colour kernel is unchanged, so IH's original finite-cylinder entropy chain, followed by its proper stopped-law passage, identifies this nonnegative sum with
\[
 \mathcal C_A^\sigma
 =\int_A D(\widehat K_1^{u,\sigma}\Vert K^{u,\sigma})\,d\Gamma(u).
 \tag{GI7}
\]
Flags add no local KL. At fixed u, the stopped density in GI7 is Z_sigma/xi, not Z_sigma or Z_sigma/c. GI5 gives
\[
 D(\widehat K_1^{u,\sigma}\Vert K^{u,\sigma})
 \le\log(B_{xy}/\xi).
 \tag{GI8}
\]
This follows by integrating log(Z_sigma/xi)<=log(Bxy/xi) under the proper conditional probability. The right side is nonnegative because xi<=Bxy.

To justify the complete Gaussian integration before making any bounded-entropy assertion, use the exact initial measure
\[
 \Gamma(a,b,x,y)=
 \frac{w_aw_bw_xw_y}{V^2}\,
 g_{\mathbb Z^3}(a\triangle b\triangle x\triangle y).
 \tag{GI9}
\]
Its correlation is in [0,1]. The original-lattice path GKS bound, already IM IM6, is
G0(x,y)>=t^{|x-y|_1}. With M_(1,R)=sum_z w_R(z)|z|_1 and b_t=log(1/t),
\[
 \begin{split}
 \int\log B_{xy}\,d\Gamma
 &\le c\log(1/\rho)
       +\frac{2b_t}{V^2}
       \sum_{a,b,x,y}w_aw_bw_xw_y|x-y|_1\\
 &\le c\log(1/\rho)+\frac{4b_t W_R^3 M_{1,R}}{V^2}
 <\infty .
 \end{split}
 \tag{GI10}
\]
This uses the whole Gaussian source. It is valid for every fixed real R, without H, a mean lifetime, an upper bound on the realized detour, or a moment assumption for a late source denominator.

Consequently the entire original nonnegative query sum is finite and
\[
 \boxed{0\le\mathcal C_A^\sigma
 \le\int_A\log(B_{xy}/\xi)\,d\Gamma
 \le\int_A\log B_{xy}\,d\Gamma<\infty.}
 \tag{GI11}
\]
In particular every nonnegative summand allocation of CR32, including its routed core and undivided coefficient tail, is finite for every fixed R.

It is now legitimate to use the exact density-entropy identity
\[
 \mathcal C_A^\sigma
 =E_P\mathbf1_A Z_\sigma\log Z_\sigma
   -E_{P_U}\mathbf1_A\xi\log\xi .
 \tag{GI12}
\]
For clarity, its negative entropy parts are bounded by 1/e under P. Its positive parts are bounded by the integrable marked quantity in GI10, after using the proper density to transfer functions of U to Gamma. Also int Gamma log xi is finite because 1<=xi<=Bxy. Thus GI12 is not a subtraction of infinite quantities. Alternatively it follows directly by expanding log(Z_sigma/xi) inside the finite conditional KL in GI7.

## 4. Normal-completion domination improves the leading coefficient

This step uses **the old full-T separating event E**, solely as a decomposition of an already constructed finite measure. It does not reveal future E at sigma or change the observation's query kernels.

On the full original T observation, UF gives
\[
 \mathfrak F=N_1|_{E^c}=zP,\qquad
 z=\mathbf1_{E^c}G_{H_\tau}(x,y)/G_0(x,y),\quad
 0\le z\le1,\quad \mathfrak F(1)=1-l.
 \tag{GI13}
\]
Push this measure to sigma. Its density is
f_sigma=E_P[z | F_sigma], so 0<=f_sigma<=1. Let
\[
 h_\sigma=Z_\sigma-f_\sigma\ge0,\qquad
 \Gamma_E=(N_1|_E)_U,\qquad
 \Gamma_E(1)=m,\quad \Gamma_E\le\Gamma.
 \tag{GI14}
\]
The density h_sigma is the pushforward of the positive old successful submeasure. Its initial marginal is Gamma_E. When m>0, Gamma_E=m Q_U for exactly the old Q of IP. No density of CR's newly defined failure is bounded in GI13-14.

For any r>0 and 0<=f<=1,
\[
 f\log r\le r/e.
 \tag{GI15}
\]
When r<=1 the left side is nonpositive. When r>1 use f<=1 and log r<=r/e; the latter follows by maximizing log r/r at r=e. Since Z_sigma<=Bxy, GI12-15 give
\[
 \boxed{\mathcal C_A^\sigma
 \le\int_A\log B_{xy}\,d\Gamma_E
       +\frac{\Gamma(A)}e
       -\int_A\log\xi\,d\Gamma
 \le\int_A\log B_{xy}\,d\Gamma_E+\frac{\Gamma(A)}e.}
 \tag{GI16}
\]
Both inequalities are finite. The last drops a nonnegative initial entropy integrand; it does not use an incorrectly constant initial density.

Writing m_A=Gamma_E(A), this becomes
\[
 \boxed{\mathcal C_A^\sigma
 \le m_A\log(1/\rho)
       +2\int_A\log(1/G_0(x,y))\,d\Gamma_E
       +\Gamma(A)/e.}
 \tag{GI17}
\]
For m>0 the middle term is 2m int_A log(1/G0) dQ_U. The coefficient of the scale-dependent logarithm is thus the **old successful mass m**, at most two on 0<delta<=1/2, rather than the full mass c, at most three. The common normal-completion part costs a scale-independent constant in this estimate even after a general guarded observation; no UF entropy upper bound is incorrectly applied to CR's new noncrossing branch.

## 5. Original Gaussian mark tails and the H-scale ceiling

We give the mark estimates explicitly. The established pointwise four-spin Lebowitz upper bound, with every repeated label included, gives
\[
 g(a\triangle b\triangle x\triangle y)
 \le G_0(a,b)G_0(x,y)+G_0(a,x)G_0(b,y)
                         +G_0(a,y)G_0(b,x).
 \tag{GI18}
\]
After weighting by the common four Gaussian coefficients and summing the other three physical labels, each Wick pairing has the same marginal
\[
 \varrho_R(z)=w_R(z)F_R(z)/V_R.
\]
Hence every one-coordinate marginal of Gamma satisfies
\[
 \Gamma\{x=z\}\le3\varrho_R(z),
 \quad\text{and the same for }a,b,y.
 \tag{GI19}
\]
For example the first pairing summed over a,b,y is V times w_x F_R(x), divided by V^2; the crossed pairings give the identical quantity. No independence under Gamma or Gamma_E has been asserted.

IM4 and IM7, which hold for all real R>=1 without H, give
\[
 \varrho_R(z)\le C R^{-3}e^{-|z|_2^2/(2R^2)}.
\]
Thus for every fixed s>=0,
\[
 \int e^{s(|x|_1+|y|_1)/R}\,d\Gamma\le C_s,\qquad
 \int\frac{|x-y|_1}{R}\,d\Gamma_E
 \le\int\frac{|x|_1+|y|_1}{R}\,d\Gamma\le C.
 \tag{GI20}
\]
For the exponential bound use
exp(s(u+v))<=[exp(2su)+exp(2sv)]/2 and GI19, followed by Gaussian completion of squares. All constants are independent of the real scale. In particular GI17 and the path lower bound give the unconditional whole-phase estimate
\[
 \mathcal C_A^\sigma\le m_A\log(1/\rho)+C_t R+\Gamma(A)/e .
 \tag{GI21}
\]

For the sharper rate impose **exactly IM-H, equivalently the explicitly used IP-H envelope**, on a family of real scales with its one fixed constant. We neither create that family nor intersect it with a different selected list. Define
\[
 a_R=\Theta_R/R^3,\qquad
 \mathsf S_R=\log(2+R^3/\Theta_R).
 \tag{GI22}
\]
This a_R is a source-normalized ordinary covariance scale, not the four-mark initial density xi or a source partition denominator. IM13, whose complete proof is a fixed-annulus calibration plus axial positive-transfer log convexity on the original lattice, gives
\[
 G_0(x,y)\ge c_H a_R e^{-C_H |x-y|_1/R}.
 \tag{GI23}
\]
It is used only for the original G0 in GI17, never for the adaptive graph H_sigma. From GI23,
log(1/G0)<=mathsf S_R+C_H'+C_H |x-y|_1/R. Combine with GI20 and m<=2, c<=3 on 0<delta<=1/2:
\[
 \boxed{\mathcal C_A^\sigma
 \le 2m_A\mathsf S_R+m_A\log(1/\rho)+C_H.}
 \tag{GI24}
\]
The constant can be chosen uniformly over all initial events A and all observations satisfying GI3; the indicator is dropped only from nonnegative Gaussian moment bounds. For the whole mark space,
\[
 \boxed{\mathcal C^\sigma
 \le 2m\mathsf S_R+m\log(1/\rho)+C_H
 \le4\mathsf S_R+2\log(1/\rho)+C_H.}
 \tag{GI25}
\]
The mark-moment proof of this upper bound needs IM's stated H lower envelope and Gaussian marginals. It does **not** misread IM's two-mark, target-integrated initial response Z_L(a,b) as CR's four-mark density xi(U), and does not promote an initial moment bound to a late one.

## 6. Explicit late moments on the guarded observation

There is a further direct integrability consequence, with its scale loss kept. For every p>1, GI5 and the proper density give
\[
 E_P\mathbf1_A Z_\sigma^p
 =\int\mathbf1_A Z_\sigma^{p-1}\,dN_1^\sigma
 \le\int_A B_{xy}^{p-1}\,d\Gamma .
 \tag{GI26}
\]
At fixed R the last integral is finite by GI9, the path GKS lower bound and Gaussian summability, even without H. On exactly the H family, GI23 and the exponential moment in GI20 yield
\[
 \boxed{E_P Z_\sigma^p
 \le C_{H,p}\rho^{\,1-p}
             (R^3/\Theta_R)^{2(p-1)},\qquad p>1.}
 \tag{GI27}
\]
At p=1 the exact value is c. These are **late stopped** moments proved from the actual covariance guard, with an explicit scale-dependent factor; they do not assert a uniform all-scale Lp bound for the unscaled stopped likelihood. They include the crossing overshoot, and require neither a deterministic time cutoff nor a finite expected number of queries. The normalizing distinction between N1 and a fixed-mark conditional probability remains as in GI2 and GI7.

## 7. What this resolves in CR34, and what it does not

Apply GI24 to exactly CR's nu_(Lambda,rho), choosing its original Lambda_R=delta_R^(-theta), K_R=delta_R^(-(1-theta)), with fixed 0<theta,rho<1. The established CR32 four-part allocation is nonnegative, and GI11 makes all four parts finite. On precisely the same IP-H small-deficit family, for any initial region with old response mass eta_A>=eta_0>0, the lower obligation and the new upper ceiling give
\[
 \boxed{
 \theta n_A\log(1/\delta_R)-O(1)
 \le\mathcal C_{A,\rm core}^{\nu_R,\le K_R}
     +\mathcal C_{A,\rm tail}^{\nu_R,>K_R}
 \le2m_A\mathsf S_R+m_A\log(1/\rho)+C_H .}
 \tag{GI28}
\]
Here m_A=m eta_A is the **old** successful initial mass, while n_A is the **new** crossing mass proved in CR. Their exact definitions and the CR lower bound are unchanged. The routed core target matrix, actual source and query-deleted graph are not replaced by vacuum weights or by a deterministic core.

The upper estimate grows with the ordinary covariance scale; it is not o(log(1/delta_R)). No proved relation in this manuscript makes the right side smaller than the left along every hypothetical collapse branch. In particular the existence of a finite whole-history upper bound at each R is different from a uniform or sublogarithmic bound as R tends to infinity. The next missing estimate is a sufficiently sharp **rate**, not fixed-R integrability of this guarded phase.

GI5 also bounds the one-time crossing overshoot of the companion TP calculation. For any terminal crossing subset C_*,
\[
 \int_{C_*}\left[\log(Z_\nu/\Lambda)-1+\Lambda/Z_\nu\right]\,dN_1
 \le\int\mathbf1_{C_*}[\log(B_{xy}/\Lambda)]_+\,dN_1
 \le\int[\log(B_{xy}/\Lambda)]_+\,d\Gamma<\infty .
 \tag{GI29}
\]
The first inequality uses Z_nu>Lambda on the crossing, and the last step drops the event before projecting the nonnegative mark function. It does not pay this overshoot by a small event mass or prove the sharper tail rate needed in GI28. The companion manuscript supplies its separate exact tail decomposition and exponentially small common-answer term.

No estimate here applies to a past or future region where the actual target covariance falls below rho times G0. In particular the uncensored old T information, the old MC remainder beyond its own proven scope, and low-kappa parts of AC remain outside this theorem. P31's statement that a crossing density is not bounded by Lambda remains correct; the new ceiling is mark-dependent. Historical manuscripts are not rewritten to pretend that this estimate had already been established.

All original O1–O5 remain open: a positive amplitude for the prescribed field, fixed power and normalization, full all-real unique convergence and mixed moments, the OS/clustering conjunction and full conformal covariance have not been proved. The original fixed-L plane fine-count entropy challenger is not altered by this information bound.

## 8. Sources, limits and independent-review boundary

The original density, entropy chain and finite critical observation are own IH/KS; UF supplies only the original normal-completion dominated submeasure; CR supplies the prospective guard and exact application/lower obligation; TK/AC supply CR's already reviewed allocation. Their exact frozen identities remain those published through P31 receipt 59a19812091cadd7a1271cf4684dc5d2b54e2bd5. Root's complete earlier readings of IH/UF/IP/KS and P31 CR are reused, with fresh P32 reading of CR's full body and the displayed relevant local steps. No new interpretation of the old source/limit qualifications is introduced.

Root freshly read all of own IM, including its full IM13 proof, Gaussian bounds, and source scope. Its original-lattice GKS, four-spin upper bound, Fourier positivity, MMS and axial transfer inputs retain the stated P25 source ancestry and published review. The H-scale assertion uses the already written IM13 theorem. This is not a new whole-primary-paper audit; it does not import ADC's four-dimensional main theorem or optional field-dependent inequalities. The new proof itself explicitly supplies the reverse GKS application, stopped marked ceiling, complete integrability argument, normal-completion entropy refinement, Gaussian marginal summation, and late-moment consequence.

The order is fixed physical marks and finite revealed prefix in actual free-box critical construction; then the genuine critical stopped observation, full Gaussian integration at each fixed real R, and nonnegative query sums/finite entropy identities. Only afterwards impose the stated H family for the uniform scale comparison. GI10 proves the integrability needed before GI12 is used. No expected lifetime, unbounded finite-volume entropy convergence or growing-source uniform source denominator is assumed.

Root authors GI4–29's new composition. p26_native receives the reverse-GKS/guard calculation from root and checks its terminal-tail application as an author-side contribution to the companion TP revision. Neither author can count that check as independent review. The independent reviewer is asked to read this entire final manuscript and its precise reused inputs without contributing new theorem steps. Checker output, file hashes and previous review labels are separate from that mathematical judgment.

No numerical experiment, symbolic calculation, graph enumeration, simulation or proof-assistant program is used. The original research problem remains unsolved.

