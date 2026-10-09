# P33: high original target covariance pays whole guarded histories

Ising 3.3.1, 2026-10-09 UTC. Complete author-stage manuscript by root and native, for independent nonauthor review. The primary application uses the **unchanged original NS record and actual CR observation**. All initial Gaussian coefficients, ordered physical labels, source weights and the crossing answer remain. This is a quantitative payment of a portion of the actual cumulative KL, conditional only where expressly stated on the existing same H family; it is not a non-Gaussian amplitude theorem or an original O1–O5 closure.

The argument has three parts. A Wick bound gives an exact domination of the target marginal of the full first-shift measure. The existing H envelope makes original high-covariance target pairs rare in that measure. GI then pays the *entire guarded history* on those initial marks. The already available magnetic-saturation inequality relates the Gaussian amplitude to the deficit, turning this payment into o(1) on a hypothetical collapse family. GKS localizes actual source-annihilation and more general short-boundary queries in that paid initial region.

## 1. Original law, full Gaussian normalization and exact hypotheses

Use the critical zero-field free nearest-neighbor Ising state on the cubic lattice, with original unit couplings and \(t=\tanh\beta_c\in(0,1)\). At every fixed real \(R\ge1\), let
\[
 \begin{gathered}
 G(z)=\langle\sigma_0\sigma_z\rangle,\qquad
 w_R(x)=e^{-|x|_2^2/(2R^2)},\qquad M_R=\sum_xw_R(x)\sigma_x,\\
 W_R=\sum_xw_R(x),\quad F_R(x)=\sum_yw_R(y)G(x-y),\quad
 \Theta_R=F_R(0),\\
 V_R=\langle M_R^2\rangle=\sum_xw_R(x)F_R(x),\quad
 a_R=\Theta_R/R^3,\quad
 \delta_R=\frac{3V_R^2-\langle M_R^4\rangle}{2V_R^2}.
 \end{gathered}                                                    \tag{HC1}
\]
Here \(a_R\) is a Gaussian amplitude, not the first generating mark. No equality with a fixed-power field normalization is asserted. At each fixed R all sums converge absolutely and \(V_R>0\). All physical labels, including coincident ones, stay ordered; source boundaries use symmetric difference only.

The original ordered-pair probability and its endpoint marginal are
\[
 \pi_R(x,y)=\frac{w_R(x)w_R(y)G(x-y)}{V_R},\qquad
 \varrho_R(x)=\frac{w_R(x)F_R(x)}{V_R}.                              \tag{HC2}
\]
P is the unchanged NS sourced-plus-vacuum generating experiment, with original generating pair \(ab\) and independent original target pair \(xy\), each of law \(\pi_R\). Its proper first-shift finite measure \(N_1\), stopped before a target-separating query at T, has initial four-mark measure
\[
 \Gamma_R(a,b,x,y)=\frac{w_aw_bw_xw_y}{V_R^2}
             \langle\sigma_a\sigma_b\sigma_x\sigma_y\rangle,
 \qquad \Gamma_R(1)=c_R=3-2\delta_R.                                \tag{HC3}
\]
This is GI9 and the original IH/KS construction. It is not a probability of mass one; \(N_1/c_R\) is its proper normalized law. With nominal first source \(S_{1,k}\) on the actual graph \(H_k\), the density at a retained prefix is
\[
 Z_k=R_{1,k}
 =\frac{g_{H_k}(S_{1,k}\triangle xy)}
        {g_{H_k}(S_{1,k})G(x-y)},\qquad
 \xi=Z_0,\quad d\Gamma_R=\xi\,d(\pi_R\otimes\pi_R).                  \tag{HC4}
\]
At fixed initial tuple the conditional density is \(Z_k/\xi\). GKS gives \(\xi\ge1\).

Let \(\sigma\le T\) be any legitimate common observation of this original record whose actual terminal covariance satisfies
\[
                 G_{H_\sigma}(x,y)\ge\rho G(x-y),
                 \qquad 0<\rho<1.                                \tag{HC5}
\]
For an initial four-mark event A, denote its unchanged whole first-colour history cost by
\[
 \mathcal C_A^\sigma
 =E_P\mathbf1_A\sum_{k<\sigma}
          Z_k\,d_{\rm Ber}(\widehat p_{1,k}\Vert p_{1,k}).            \tag{HC6}
\]
The second-colour kernel is unchanged; deterministic flags cost zero. GI6–11 proves, under the proper law and including the actual terminal prefix,
\[
 0\le\mathcal C_A^\sigma
 \le\int_A\log\frac{1}{\rho G(x-y)^2\xi}\,d\Gamma_R
 \le\int_A\log\frac{1}{\rho G(x-y)^2}\,d\Gamma_R<\infty.              \tag{HC7}
\]
This fixed-R finiteness precedes every subtraction below. In particular HC7 retains the crossing answer: it is not an assumption that the post-answer density is capped by \(\Lambda\).

The all-real Gaussian facts IM4 and IM7 give
\[
 \begin{gathered}
 w_R(x)\Theta_R\le F_R(x)\le\Theta_R,\quad
 cR^3\Theta_R\le V_R\le CR^3\Theta_R,\quad W_R\asymp R^3,\\
 \varrho_R(x)\le CR^{-3}w_R(x),\qquad \sum_x\varrho_R(x)=1.
 \end{gathered}                                                    \tag{HC8}
\]
For the H-dependent assertions take exactly a family \(\mathcal H\subset[1,\infty)\) satisfying the existing IM-H envelope with a single constant \(A_H<\infty\):
\[
 G(z)\le
 \begin{cases}
 A_H\Theta_R R^{-3/2}(1+|z|_\infty)^{-3/2},&|z|_\infty\le R,\\
 A_H\Theta_R R^{-3},&|z|_\infty>R.
 \end{cases}\quad R\in\mathcal H.                                  \tag{HC-H}
\]
This is the same envelope used by IM, GI and the adopted original IP-H/CR application. No new intersection of scale sequences, arbitrary-real H assertion, source-conditioned H theorem or H bound on a deleted graph is made.

## 2. The generic magnetic-saturation interface on this full source

The existing own magnetic-saturation manuscript, equation (6), proves for a finite nonnegative spin weight w, \(W=\sum w\), \(V=EM_w^2>0\), and \(D=3V^2-EM_w^4\),
\[
             D\ge\frac{3V^3}{2W^2},
             \qquad \delta_w=\frac{D}{2V^2}\ge\frac{3V}{4W^2}.
                                                                    \tag{HC9}
\]
Only that bounded weighted Lee–Yang interface is used. Its later compact-shape, separation, susceptibility and mesoscopic-defect conclusions are not premises.

For clarity, the exact analytic step used in HC9 can be reconstructed. A symmetric bounded Lee–Yang variable X, with \(|X|\le W\), has paired product
\[
 L(z)=Ee^{zX}=\prod_j(1+r_jz^2),\qquad
 r_j>0,\quad \sum_jr_j=V/2,\quad \sum_jr_j^2=D/12.                  \tag{HC10}
\]
The standard Lee–Yang product may first contain a nonnegative quadratic Gaussian exponential. Bounded exponential type excludes that factor: on the real axis its presence would contradict \(L(h)\le e^{W|h|}\). Evenness cancels a linear exponential and \(L(0)=1\) fixes the constant. The nondegenerate bounded variable has at least one zero, so \(D>0\). Equivalently these conclusions follow from the exponential-type paired Hadamard factorization in the cited own proof.

For real \(h>0\), logarithmic differentiation and full-sum Cauchy–Schwarz yield
\[
 \begin{split}
 m(h)&=(\log L)'(h)=2h\sum_j\frac{r_j}{1+r_jh^2}\\
 &\ge \frac{hV}{1+Dh^2/(6V)}.
 \end{split}                                                       \tag{HC11}
\]
The sums converge at every fixed real h; the inequality first holds for finite partial sums and passes using the displayed two sums. At \(h=\sqrt{6V/D}\), use \(m(h)\le W\) to obtain HC9 with precisely its factor \(3/4\). No magnetic-field convention inserts an extra \(\beta_c\): h is the coefficient of \(M_w\) in \(e^{hM_w}\).

For fixed finite-support w, finite-volume weighted Lee–Yang and compact-uniform moment-generating convergence give the same product property in the critical free state, as in the source manuscript. To reach the complete Gaussian at a **fixed R**, let \(w^{(M)}=w_R\mathbf1_{\{|x|_\infty\le M\}}\), with coefficient tail \(\varepsilon_M\to0\). In the same critical spin configuration,
\[
 |M_R-M_{w^{(M)}}|\le\varepsilon_M,\qquad
 |\langle M_R^p\rangle-\langle M_{w^{(M)}}^p\rangle|
 \le pW_R^{p-1}\varepsilon_M,\quad p=2,4.                            \tag{HC12}
\]
Thus \(W_M\to W_R\), \(V_M\to V_R>0\), and \(D_M\to D_R\). Pass in the undivided inequality \(D_M\ge3V_M^3/(2W_M^2)\). This is a fixed-source-tail limit after the fixed-support outer free limit, not a joint R/volume passage. HC8 then proves the all-real bound
\[
                    \boxed{\delta_R\ge c_0 a_R>0,\quad R\ge1.}      \tag{HC13}
\]
It is an amplitude-dependent finite-scale bound already supplied by magnetic saturation, not a positive uniform deficit floor. In particular \(a_R\le C_0\delta_R\); that is the only use of HC9 in the information payment.

The historical magnetic-saturation manuscript explicitly had self-review only. This manuscript does not manufacture a historical independent PASS. The current P33 source-intake review separately checks just the generic interface HC9–12, and the new HC argument still requires its own full nonauthor review.

## 3. High original covariance has a small exact initial mass

**Lemma HC-A (target marginal).** Summing the full four-mark measure HC3 over a,b gives the pointwise measure domination
\[
 \boxed{\quad \Gamma_{R,xy}(x,y)\le
             \pi_R(x,y)+2\varrho_R(x)\varrho_R(y).\quad}             \tag{HC14}
\]
Indeed the usual Ising four-point upper bound, valid with all coincident labels, is
\[
 \langle\sigma_a\sigma_b\sigma_x\sigma_y\rangle
 \le G(a-b)G(x-y)+G(a-x)G(b-y)+G(a-y)G(b-x).
\]
Multiply by \(w_aw_bw_xw_y/V_R^2\) and sum the nonnegative a,b terms. The first pairing sums to \(\pi_R(x,y)\); each of the other two sums to \(\varrho_R(x)\varrho_R(y)\). No independence of the actual measure \(\Gamma_R\) is asserted. The right side is a measure of mass three, whereas the left has mass \(3-2\delta_R\).

**Lemma HC-B (high-covariance mass).** Suppose \(R\in\mathcal H\), \(0<u\le1\), and \(u>A_Ha_R\). Define the initial mark event
\[
                         B_R(u)=\{G(x-y)\ge u\}.
\]
There is a constant \(C_H\), independent of R and u in this range, such that
\[
 \boxed{\quad \Gamma_R(B_R(u))
       \le C_H\left(\frac{a_R}{u}+
                         \left(\frac{a_R}{u}\right)^2\right).\quad} \tag{HC15}
\]

**Proof.** The outer bound in HC-H rules out \(|x-y|_\infty>R\) on \(B_R(u)\). The inner bound then implies
\[
 1+|x-y|_\infty\le s_R(u):=
                 R(A_Ha_R/u)^{2/3}<R.                              \tag{HC16}
\]
The threshold in \(B_R(u)\) is closed; equality remains allowed. The envelope at z=0 and \(u\le1\) gives \(s_R(u)\ge1\). Thus ordinary lattice ball estimates by \(Cs^3\), and shell sums by \(Cs^{3/2}\), do not omit an onsite contribution even if the event contains only coincident target coordinates.

The Gaussian autocorrelation obeys
\(\sum_xw_R(x)w_R(x-z)\le W_R\le CR^3\). Using \(V_R\ge cR^3\Theta_R\), HC-H on the ball of radius s, and its shell count at most \(C(r+1)^2\), gives
\[
 \begin{split}
 \pi_R(B_R(u))
 &\le \frac{W_R}{V_R}
             \sum_{|z|_\infty\le s}G(z)\\
 &\le \frac{C}{\Theta_R}
       A_H\Theta_R R^{-3/2}
             \sum_{0\le r\le s}(r+1)^{1/2}\\
 &\le C_H R^{-3/2}s^{3/2}
  \le C_H a_R/u .
 \end{split}                                                       \tag{HC17}
\]
The ball is contained in \(|z|_\infty\le R\), and \(s\ge1\); rounding causes only fixed constants. HC8 also gives
\[
 \begin{split}
 (\varrho_R\otimes\varrho_R)(B_R(u))
 &\le\sum_x\varrho_R(x)\sum_{|y-x|_\infty\le s}\varrho_R(y)\\
 &\le CR^{-3}s^3\le C_H(a_R/u)^2 .
 \end{split}                                                       \tag{HC18}
\]
Combine HC14, HC17 and HC18. All integrations retain the full original Gaussian; the event restricts the original marked experiment rather than renormalizing it or substituting a cutoff model. \(\square\)

## 4. Whole actual histories on the paid initial region

**Theorem HC-C.** Under HC5 and the hypotheses of Lemma HC-B, any initial event A satisfies
\[
 \boxed{\quad
 \mathcal C_{A\cap B_R(u)}^\sigma
 \le \Gamma_R(A\cap B_R(u))\log\frac1{\rho u^2}
 \le C_H\left(\frac{a_R}{u}+
              \left(\frac{a_R}{u}\right)^2\right)
                   \log\frac1{\rho u^2}.\quad}                    \tag{HC19}
\]
Use HC7 and \(\xi\ge1\). On \(B_R(u)\), the actual stopped density ceiling \(1/(\rho G(x-y)^2)\) is at most \(1/(\rho u^2)\). Integrating the conditional proper-law KL proves HC19. There is no division by \(\Gamma_R(B_R(u))\), no need to control the number of queries and no replacement of \(\widehat p_{1,k}\) by an easier kernel.

For the original CR family, fix \(0<\theta<1\) and \(0<\rho<1\), and put
\[
 J_R=\log(1/\delta_R),\qquad
 \Lambda_R=\delta_R^{-\theta},\qquad
 \nu_R=\nu_{\Lambda_R,\rho}.                                      \tag{HC20}
\]
Assume, conditionally, \(\delta_R\to0\) along this **same** H/IP-H family. CR's observation satisfies HC5 including its crossing answer. For any fixed \(d>0\), \(0\le q<1\), set \(u_R=d\delta_R^q\), considering only sufficiently small deficits so that \(u_R\le1\) (if q=0 take \(d\le1\)). From HC13,
\(a_R/u_R\le C_0d^{-1}\delta_R^{1-q}\to0\), so \(u_R>A_Ha_R\) eventually. HC19 yields
\[
 \boxed{\quad
 \mathcal C_{B_R(d\delta_R^q)}^{\nu_R}
 \le C_{H,d}\delta_R^{1-q}
       \left(2qJ_R+\log\frac1{\rho d^2}\right)=o(1).
 \quad}                                                          \tag{HC21}
\]
The squared mass term has been absorbed only for sufficiently small deficit. Constants are uniform on the specified family at fixed d,q,\(\rho\). This is a vanishing *unnormalized whole-history cost*, not merely \(o(J_R)\). No existence of a collapsing family is asserted.

## 5. Source-annihilation queries in the original CR law

Write \(U_k=S_{1,k}\triangle xy\) for the actual first shifted source. The following source response inequality uses GKS in one additional source pairing:
\[
 g_H(U)\,g_H(U\triangle xy)\le G_H(x,y),\qquad
 \frac{g_H(U)}{g_H(U\triangle xy)}
                  \ge\frac{g_H(U)^2}{G_H(x,y)}.                   \tag{HC22}
\]
It holds for every feasible finite U on the actual graph with xy connected, including empty or repeated source boundaries. The first inequality is GKS applied to U and \(U\triangle xy\), whose product spin source is xy. Denominators are positive on the common support.

For every answered query in the original CR phase, its pre-answer density has \(Z_k\le\Lambda_R\). Ordinary deletion monotonicity gives \(G_{H_k}(x,y)\le G(x-y)\). Thus HC4 and HC22 imply the exact predictable implication
\[
 \boxed{\quad Z_k\le\Lambda_R
       \ \Longrightarrow\
       G(x-y)\ge g_{H_k}(U_k)/\sqrt{\Lambda_R}.\quad}                \tag{HC23}
\]
If the density is already above \(\Lambda_R\), CR stops before querying; its initial hits and all strict-crossing conventions are preserved. HC23 is applied to the density *before* the actually retained crossing answer, not to a falsely capped post-answer value.

For a source-annihilation query \(U_k\in\{\varnothing,\partial e_k\}\),
\(g_{H_k}(U_k)\ge t\): vacuum has correlation one, and the queried edge is still present with coupling \(\beta_c\), so its pair correlation is at least t by edge GKS. Hence every such actual query, whether or not incident to x or y, lies on initial marks in
\[
                    B_R(t/\sqrt{\Lambda_R})
                    =B_R(t\delta_R^{\theta/2}).                    \tag{HC24}
\]
Let \(\mathcal C^{\nu_R}_{\rm ann,all}\) be the original nonnegative KL sum restricted to these predictable queries. Since it is a subcost of the entire history on HC24, HC21 gives
\[
 \boxed{\quad
 \mathcal C^{\nu_R}_{\rm ann,all}
 \le \mathcal C^{\nu_R}_{B_R(t\delta_R^{\theta/2})}
 \le C_{H,t}\delta_R^{1-\theta/2}
       \left(\theta J_R+\log\frac1{\rho t^2}\right)=o(1).
 \quad}                                                          \tag{HC25}
\]
This pays the *whole* source-annihilation sector in the original CR record, without an incidence restriction or a change to the TIP policy. The independent SA all-real incidence bound remains useful in its broader no-H scope; it is not a premise here. Diagonal targets have zero KL. Nonseparating forced bridges have zero KL, and target-separating queries are not answered. The implication can include them harmlessly, but no forbidden answer is added.

## 6. General finite-boundary certificates and actual source correlations

A more general sector is paid by the same whole-history estimate. Fix
\(0\le\alpha<1-\theta/2\), and select predictable queries for which
\[
                      g_{H_k}(U_k)\ge\delta_R^\alpha.
\]
HC23 places every selected query in
\(B_R(\delta_R^{\alpha+\theta/2})\). Therefore
\[
 \boxed{\quad
 E_P\sum_{k<\nu_R}Z_k
    \mathbf1_{\{g_{H_k}(U_k)\ge\delta_R^\alpha\}}
        d_{\rm Ber}(\widehat p_{1,k}\Vert p_{1,k})
 \le C_H\delta_R^{1-\alpha-\theta/2}
       \left((2\alpha+\theta)J_R+\log(1/\rho)\right)
       =o(1).\quad}                                               \tag{HC26}
\]
This is a conditional payment of a specifically selected actual cost. It is not an assumption that the source correlation is typically bounded below, a bound on the original source denominator, or a total path-length estimate.

There is an explicit geometric sufficient certificate using only the current graph. If a finite edge set \(\tau\subset E(H_k)\) has boundary \(\partial\tau=U_k\) and \(|\tau|\le L\), repeated GKS applied to its edge spin monomials gives
\[
 g_{H_k}(U_k)
 =\left\langle\prod_{e=uv\in\tau}\sigma_u\sigma_v\right\rangle
 \ge\prod_{e=uv\in\tau}G_{H_k}(u,v)
 \ge t^{|\tau|}\ge t^L.                                          \tag{HC27}
\]
The empty edge set certifies the vacuum. Edges must be present in \(H_k\); a short connection only on the original lattice is not sufficient. Arbitrary even multi-source boundaries and disconnected current graphs are allowed if the displayed finite certificate exists. It is a usual finite T-join certificate, not a sampled current or an assertion about a future path.

Let \(b_t=\log(1/t)\) and
\[
             L_R=\left\lfloor\alpha J_R/b_t\right\rfloor.
\]
Then \(t^{L_R}\ge\delta_R^\alpha\). Thus HC26 pays every query whose actual shifted source has such a certificate with at most \(L_R\) edges, with the same o(1) bound. The existence event is measurable from the retained graph and its finite source set: for fixed integer L it is a countable union of finite-edge tests. No choice of an unobserved answer or success flag is used. This includes nonempty multi-source configurations that SA's incidence sector does not cover.

## 7. The remaining necessary information stays in a nonnegative complement

For any initial A for which original CR34 retains crossing mass \(n_A\), the original core and undivided long-and-extreme tail satisfy on the same family
\[
 \mathcal C_{A,\mathrm{core}}^{\nu_R}
 +\mathcal C_{A,\mathrm{tail}}^{\nu_R}
             \ge\theta n_AJ_R-O(1).                               \tag{HC28}
\]
Each is a nonnegative allocation of the actual KL, with precisely CR's source attachment factors, target-dependent masks and coefficients. Fix \(\alpha<1-\theta/2\) and put \(B_R=B_R(\delta_R^{\alpha+\theta/2})\). The portion of either allocation on A intersect B_R is bounded in sum by the whole \(\mathcal C_{B_R}^{\nu_R}=o(1)\). Define the complement by its own nonnegative sums. Then
\[
 \boxed{\quad
 \mathcal C_{A\cap B_R^c,\mathrm{core}}^{\nu_R}
 +\mathcal C_{A\cap B_R^c,\mathrm{tail}}^{\nu_R}
           \ge\theta n_AJ_R-O(1)-o(1).\quad}                       \tag{HC29}
\]
The \(n_A\) in this statement is the **original** crossing mass from HC28. It is not renamed as the crossing mass for \(A\cap B_R^c\), and no new capture theorem is asserted. The new statement follows by removing paid cost, not by presuming that the retained successful mass is unchanged. Fixed-R GI finiteness also rules out an infinity-minus-infinity interpretation.

At every answered query contributing on this complement,
\[
 G(x-y)<\delta_R^{\alpha+\theta/2},\qquad
 g_{H_k}(U_k)<\delta_R^\alpha,
\]
and no current-graph certificate of HC27 with at most \(L_R\) edges exists. This identifies a smaller actual residual; it does not pay that residual. HC25 separately removes all source-annihilation queries at an explicit o(1) rate. A finite union of these paid sectors is paid by the sum of their whole-history ceilings, using nonnegative complementary indicators rather than an independence assumption.

The unknown is still an upper bound on the original time-integrated source-routed core cost and the joint long-and-extreme cost that remains. Neither a log-size boundary certificate nor the present high-G mass bound estimates their occurrence on the complement. No fixed-L original-plane fine-count entropy challenger has been altered or solved. No scale-invariant deficit floor, fixed-power full-mesh scaling field, uniqueness, mixed-moment convergence, OS conjunction or conformal covariance follows. O1–O5 remain open.

## 8. Critical passage, sources and complete-review boundary

HC14–18 involve only original critical correlations and absolutely convergent full-Gaussian sums. They are derived directly on that state; no threshold event is passed through weak convergence. HC7 and HC22–27 apply to the already constructed proper stopped law. The local GKS statements are first finite-graph identities, then pass at fixed physical source, fixed finite deleted prefix and, for HC27, a fixed finite certificate, by KS's established critical construction. The resulting actual predictable nonnegative costs are summed by Tonelli. No uniform source denominator, expected query lifetime, detour moment, entropy-continuity shortcut or H theorem on an adaptively deleted graph is inserted. The collapse hypothesis is invoked only after the fixed-R statements have been proved.

Own exact inputs, unchanged at the P32 receipt:

- IM, [initial-gaussian-source-response.md](initial-gaussian-source-response.md), blob dcce50b03e3d44554820b73cd6cbe53f2b8e82dd: full Gaussian IM4/7 and the exact IM-H envelope. Its stronger original lower envelope and all-order initial-response theorem are not new late-source premises.
- GI, [ns-covariance-guarded-information-bound.md](ns-covariance-guarded-information-bound.md), blob 64d5907b3ae86b2619c66254aa01853b12004d9c: proper conditional KL and guarded ceiling GI6–11, with its complete P32 nonauthor review.
- CR, [ns-likelihood-crossing-information.md](ns-likelihood-crossing-information.md), blob 1d0474096ce27079b33dad2f3cb36385c39ef168: the original crossing/guard law, pre-answer cap and nonnegative CR32–34 allocation; its exact IP-H and KS/IH inputs remain.
- Magnetic saturation, [magnetic-saturation-mesoscopic-defect.md](magnetic-saturation-mesoscopic-defect.md), blob b84f5e26273e79c259537f97cc5d2a623e756882, 15838 B /226 LF, with source JSON blob 82feb8c35ae06055e939cac298668308bbfa5e1d, 6723 B /92 LF: only its generic equation (6), as reconstructed in HC9–12. Root and allocation freshly read both complete files; allocation also matched both by immutable connector readback at 1234c931550c853691e306f335d25ef4360f3d4b. The independent reviewer's present full source intake does not change the manuscript's historical self-review status.

Root freshly reopened the official Newman–Wu [arXiv:1708.08820v3](https://arxiv.org/html/1708.08820v3), specifically the weighted-Ising Lee–Yang overview, Definition 6 and Theorem 7 statement, and the complete Proposition 13 product-form argument. The read scope is not a full-paper or full-Theorem-7-proof audit. HC9–12 uses the own generic proof and its declared Lee–Yang ancestry, not an uninspected later theorem. Root also freshly checked selected ADS v3 passages on the proper critical-current construction and ADC v4 passages on the four-point/component-deletion identities during the related TIP source intake; exact root-specific locations are recorded separately. No fresh primary reading by native is inferred from root's record. No DSS, infrared, four-dimensional main result or planar magnetic theorem is newly adopted.

Root authored the target marginal, high-original-covariance mass estimate, magnetic-amplitude composition, whole-history payment, source-annihilation application and residual localization. Native independently checked the proposed local cancellation algebra and target-mass rate as an author, and proposed the finite-boundary certificate extension with a parity-toggle proof. Root supplied HC22 and the equivalent iterated-edge GKS proof HC27 and composed them with the information ceiling; both are authors of this full manuscript. The nonauthor reviewer has not contributed to these derivations. The TIP peer intake prompted the query-sector question but its alternate-policy theorem is not a premise of HC. Source credit does not rank units.

No mathematical checker, enumeration or simulation was run. File identities and repository consistency checks cannot certify these proofs. A complete independent review of this frozen manuscript, its exact assumptions, limiting steps, rate and source interfaces is required before canonical adoption; earlier source-intake reviews alone are insufficient.

