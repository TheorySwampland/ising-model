# No-loss retained-edge interpolation: an absolutely continuous sum rule

Unit **Ising 3.3.8**, batch **53**, 2026-10-13.
Author: **Lacia**. Status: author-checked proof; no independent nonauthor review has been performed for this batch. The accompanying exact finite computation is a regression check, not an infinite-volume proof or an independent review.

## 1. Result and the new input relative to SI52

The original graph is the nearest-neighbor edge set E of Z^3. Fix a finite K subset E, put H=E minus K, and fix a nonzero nonnegative summable source w. Write W=sum_x w_x, D=sum_x w_x^2 and V=mu_beta_c^f(M_w^2), where M_w=sum_x w_x sigma_x. The full FK law phi_{K,j}, for 0<=j<=beta_c, is the increasing free-box limit with couplings beta_c on K and j on H. Connections in S_H use only H edges, even when the sample is drawn from this full law. Define

\[
 S_H(\omega)=\sum_{x,y}w_xw_y1_{\{x\leftrightarrow_H y\}},
 \qquad F_K(j)=\varphi_{K,j}S_H.
 \tag{NL1}
\]

SI52 proved an interval inequality for the sum of three nonnegative response channels. The extra input used here is the established sharpness theorem: for each b<beta_c, the homogeneous zero-field Ising susceptibility chi_b=sum_z G_b(0,z) is finite. A finite-defect comparison and an explicitly justified finite FK coupling give a summable, volume-independent derivative majorant on every compact subinterval of (0,beta_c). This removes the Fatou loss. Separate endpoint arguments then remove any singular part of the increasing function F_K.

For 0<j<beta_c, put p_j=1-exp(-2j) and

\[
 g_{K,e}(j)=\frac1{p_j}\operatorname{Cov}_{\varphi_{K,j}}(S_H,\omega_e),
 \qquad g_K(j)=\sum_{e\in H}g_{K,e}(j).
 \tag{NL2}
\]

The conclusions are

\[
 \boxed{F_K\in AC[0,\beta_c],\qquad
 F_K(b)-F_K(a)=2\int_a^b g_K(j)\,dj
 \quad(0\le a\le b\le\beta_c).}
 \tag{NL3}
\]

In particular F'_K=2g_K almost everywhere, not merely F'_K>=2g_K. The integrand is the full SI52 sum A_{K,e}/tanh(j)+B_{K,e}, as verified below. This proves neither a finite derivative at beta_c nor a positive bypass contribution. The theorem concerns one fixed physical source at a time, not convergence of the physical scale orbit.

## 2. Finite FK influence localized to an actual upper cluster

Consider a finite free FK graph with cluster weight 2, arbitrary positive finite edge parameters, a fixed retained subgraph H, and an edge e={u,v}. Let mu be its law, r=mu(omega_e=1), and mu^+,mu^- its laws with e respectively fixed open and closed. They admit an ordered coupling whose two configurations coincide outside the full upper cluster C containing u and v. The cluster uses all graph edges, not just H.

Here is a finite construction and a marginal check. Initially reveal e in both configurations, and mark u,v as discovered. Repeatedly choose, by a fixed ordering, an unrevealed edge incident to the discovered upper vertex set. Sample its two answers using one uniform random variable and the respective finite FK conditional probabilities for each configuration's already assigned edges. FK conditional comparison gives the lower probability at most the upper probability: the open upper assignments give a coarser wiring, and any lower open assignment is upper open. Add the other endpoint whenever the upper answer is open. Query internal edges as well. Stop when no unrevealed incident edge remains.

This is not an assumption that a random upper transcript has an unconditioned lower law. For any function T of a complete configuration, at each stage form the *algebraic* finite conditional mean mu^s(T | currently assigned s-edges), s in {+,-}. Given the full joint past, the next edge is fixed and its s-answer is sampled with precisely that conditional probability. The tower identity therefore makes this conditional mean a martingale in the joint revealing filtration. This remains true though the edge label was selected using upper answers. At the stopping stage, the discovered set C has every incident edge assigned; its boundary is closed in the upper configuration and therefore in the lower one. On the unrevealed complement, both algebraic conditional laws are the same free FK law, by direct factorization of the cluster weight across the closed boundary. Sample that complement identically. Terminal martingale expectations prove that the completed marginals are exactly mu^+ and mu^-. Order is preserved, and every edge not internal to C agrees.

Write G_mu(x,z)=mu(x connected to z in the full graph). For f_{xy}=1_{x connected to y using H}, the two values agree if both source vertices are outside C. Indeed every upper path from an outside vertex stays outside C; the exterior configurations agree. They also agree when only one vertex is in C, but that strengthening is unnecessary. Thus

\[
 0\le\operatorname{Cov}_{\mu}(f_{xy},\omega_e)
 =r(1-r)(\mu^+f_{xy}-\mu^-f_{xy})
 \le G_\mu(x,u)+G_\mu(y,u).
 \tag{NL4}
\]

For the upper estimate, bound the coupled difference by 1_{x in C}+1_{y in C}, and use
r mu^+(x in C)=mu(omega_e=1,x connected to u)<=G_mu(x,u). The same estimate holds with v instead of u. Averaging these two valid upper estimates, multiplying by w_xw_y and summing ordered source pairs gives

\[
 0\le\operatorname{Cov}_{\mu}(S_H,\omega_e)
 \le W\,[F_\mu(u)+F_\mu(v)],
 \qquad F_\mu(z)=\sum_xw_xG_\mu(x,z).
 \tag{NL5}
\]

The source square ignores non-H edges throughout. Its nonlocal dependence does not invalidate the exterior agreement argument. Repeated source indices give zero covariance and obey the bound. Zero source weights, disconnected graphs and isolated vertices cause no exception. The coupling is proved only on a finite graph; no infinite adaptive coupling is presumed later.

## 3. A fixed finite defect and a subcritical summable majorant

Fix 0<a<b<beta_c, set t_a=tanh(a), and take a finite free box Lambda containing K. Denote the homogeneous FK law at j by phi_j^Lambda. For j in [a,b], the full finite-defect law is stochastically dominated by phi_j^Lambda conditioned on every K edge being open. In fact, after conditioning on K, the outside FK law depends on its open wiring and not on the numerical K parameters; setting all K edges open gives maximal wiring. The conditioned homogeneous law has exactly that outside law and fixes all K bits to one.

The homogeneous probability that all K edges are open is at least (tanh j)^|K|: reveal them successively, using the lower bound tanh j on every partial single-edge open probability. For every full connectivity event this proves

\[
 G_{K,j}^{\Lambda}(x,z)
 \le t_a^{-|K|}\,G_b(x,z),\qquad j\in[a,b].
 \tag{NL6}
\]

The last comparison is from the homogeneous free box at j to the infinite homogeneous state at b. This estimate is valid for the finite *given* K. Its exponential factor is not averaged over histories.

Let F_b=G_b*w. Translation invariance, Tonelli and sharpness give

\[
 \sum_zF_b(z)=W\chi_b<\infty.
 \tag{NL7}
\]

Use the truncated source w_Lambda, but bound it by w in NL5. For e={u,v} in H_Lambda, define g_{K,e}^Lambda as in NL2 with the finite-box law and target. Extend it by zero for other edges. Then

\[
 0\le g_{K,e}^{\Lambda}(j)
 \le h_e:=\frac{W t_a^{-|K|}}{p_a}
                  [F_b(u)+F_b(v)],
 \quad
 \sum_{e\in H}h_e\le
 \frac{6W^2 t_a^{-|K|}\chi_b}{p_a}<\infty.
 \tag{NL8}
\]

The degree-six bound is used on the original graph, not on a contracted graph. This is the missing majorant in SI52: summability is over the actual infinite retained edge set and is uniform in the free box and in j in [a,b]. No critical susceptibility bound is asserted. The constant may diverge as a tends to zero, b tends to beta_c, or |K| grows.

## 4. Exact derivative passage on a compact subcritical interval

For a finite FK graph, differentiation of its product edge weights gives

\[
 \partial_{j_e}(\varphi S_H)
 =\frac{2}{p_j}\operatorname{Cov}_{\varphi}(S_H,\omega_e).
 \tag{NL9}
\]

Indeed p'_j=2(1-p_j), and differentiation with respect to p_e has factor 1/[p_e(1-p_e)]. Varying all H_Lambda edges together is a finite sum. Hence
F_K^Lambda(b)-F_K^Lambda(a)=2 int_a^b sum_e g_{K,e}^Lambda(j) dj.

For each fixed e and j>0, use the monotone free-box coupling with the fixed inhomogeneous coupling assignment. The retained connection between each fixed pair converges: a connection in the limiting configuration has a finite open path, eventually present in a box. The coordinate omega_e converges too. First truncate the source to a fixed finite set and then remove that truncation using S_H<=W^2 and the deterministic source tail. Consequently each of E S_H, E omega_e, E(S_H omega_e), and therefore g_{K,e}^Lambda(j), converges to its infinite-law value. The same argument gives F_K^Lambda(s)->F_K(s) at both endpoints s=a,b.

Apply dominated convergence on H times [a,b], with counting measure times Lebesgue measure and the majorant NL8. This proves the equality in NL3 for 0<a<=b<beta_c. In particular F_K is locally absolutely continuous, and

\[
 0\le g_K(j)\le\frac{6W^2t_a^{-|K|}\chi_b}{p_a}
 \quad(j\in[a,b]),\qquad F'_K(j)=2g_K(j)\text{ a.e.}
 \tag{NL10}
\]

The scalar functions are measurable as pointwise limits of finite continuous expressions. There is no need for a random coupling jointly measurable in j. This argument establishes the derivative interchange that SI52 left unpaid, rather than invoking analyticity for a nonlocal observable without proof.

## 5. Both parameter endpoints and absence of singular mass

At j=0 all H edges are closed and F_K(0)=D. For x!=y, an H connection requires at least one open H edge incident to x. Each such edge has marginal open probability at most p_j, since its full conditional open probability is at most p_j. There are at most six choices. Thus, in finite boxes and their free limit,

\[
 0\le F_K(j)-D\le6p_j(W^2-D)\le6p_jW^2.
 \tag{NL11}
\]

This proves right continuity at zero, uniformly in the choice of finite K for this fixed source. It uses only retained connections; full K connections do not give an off-diagonal contribution to S_H when H is closed.

At the other endpoint, F_K^Lambda(j) is nondecreasing in j and in the box, because the source is nonnegative and all connections are increasing. For finite Lambda it is continuous in j. Therefore commuting two suprema, not exchanging a derivative or a signed limit, gives

\[
 \sup_{j<\beta_c}F_K(j)
 =\sup_{j<\beta_c}\sup_\Lambda F_K^\Lambda(j)
 =\sup_\Lambda\sup_{j<\beta_c}F_K^\Lambda(j)
 =\sup_\Lambda F_K^\Lambda(\beta_c)=F_K(\beta_c).
 \tag{NL12}
\]

This is left continuity of this particular retained connection observable in the canonical *free* state. It is not a general claim about arbitrary observables, wired endpoint states, or the infinite-cluster indicator. No critical exponent or absence-of-infinite-cluster theorem is used to justify NL12.

Now let a decrease to zero and b increase to beta_c in the compact-interval equality. Nonnegativity of g_K permits monotone convergence of the integral; NL11 and NL12 supply the two endpoint values. The resulting integral is finite, at most (V-D)/2, and for every s in the closed interval,

\[
 F_K(s)=D+2\int_0^s g_K(j)\,dj.
 \tag{NL13}
\]

This proves global absolute continuity, all endpoint-inclusive interval equalities, and NL3. There is neither a residual singular-continuous part nor an endpoint atom in the Stieltjes increment measure of F_K. It does not follow that g_K has a finite limit, or a specified value, at beta_c.

## 6. Identification of the three SI52 channels

This section rederives the local algebra; it does not relabel it as a new result. Fix e={u,v} in H and 0<j<beta_c. In the actual full off-e marginal, put t=tanh j, p=p_j,

\[
 \theta=1_{\{u\leftrightarrow_{E\setminus e}v\}},\quad
 \Delta=2M_{H\setminus e}(u)M_{H\setminus e}(v)
                  1_{\{u\not\leftrightarrow_{H\setminus e}v\}},
 \quad q=t+(p-t)\theta,
 \quad m=S_{H\setminus e}+q\Delta.
\]

The finite total-covariance identity is
Cov(S_H,omega_e)=E[q(1-q)Delta]+Cov(m,q).
Passing the bounded local and source-truncated expressions through boxes gives the same identity in this state. Equivalently, finite susceptibility and the finite-defect comparison exclude infinite clusters at subcritical j, so the ordinary full single-edge kernel q applies directly.

Splitting by theta, and using p-t=t(1-p), gives

\[
 g_{K,e}(j)=
 \underbrace{(1-p)E[\Delta\theta]}_{A_{K,e}(j)/t}
 +\underbrace{\frac{1-t^2}{2}E[\Delta(1-\theta)]
       +\frac{1-t}{2}\operatorname{Cov}(m,\theta)}_{B_{K,e}(j)}.
 \tag{NL14}
\]

These are precisely SI3 and SI7. All expectations use the actual full off-e marginal, never a fresh free edge-deleted law. Both m and theta are increasing; for m use a common uniform for the conditional e-bit and the increasing retained observable. Thus association gives nonnegative covariance. Delta itself is not claimed increasing. The bound S_H<=W^2 pays the fixed-source passage of these products. Equations NL3 and NL14 therefore upgrade SI8 from an inequality to an equality for its *entire* three-channel integrand.

## 7. Original history average without an exponential history moment

Let nu_w be the original critical source-pair/proper-history probability, with all zero queries, the unchanged source normalizer V and the genuine empty diagonal history. Its explicit source weight is w_xw_y G_beta_c(x,y)/V, followed by the original terminal kernel pi_{x->y}. It makes K_h finite almost surely. This completion contract is adopted through SI52; it is not reproved here.

Keep nu_w fixed while j varies. More generally the following conclusion holds for any probability on finite K. Define
Fbar_w(j)=E_nu F_{K_h}(j) and gbar_w(j)=E_nu g_{K_h}(j).
For every fixed history first apply NL13. Tonelli then proves

\[
 \boxed{\overline F_w\in AC[0,\beta_c],\qquad
 \overline F_w(s)=D+2\int_0^s\overline g_w(j)\,dj,\qquad
 \int_0^{\beta_c}\overline g_w(j)\,dj
 =\frac{\overline F_w(\beta_c)-D}{2}\le\frac{V-D}{2}.}
 \tag{NL15}
\]

The fixed-history majorant t_a^{-|K_h|} was never integrated over nu_w. Its only purpose was to prove the individual equality. The uniform endpoint bound then pays the original average. Neither E|K_h| nor E exp(c|K_h|) is required. Fbar'_w=2gbar_w almost everywhere follows from its integral representation, not from an unproved exchange of individual derivatives.

For each real N>0 take the original Gaussian g_N(x)=exp(-|x|^2/N^2), A_N^2=g_N^T G_beta_c g_N, and w_N=g_N/A_N. Then V_N=1 and NL15 holds separately at every such N. No power-law replacement of A_N is made. The exact integrated budget is [Fbar_{w_N}(beta_c)-D(w_N)]/2, bounded by 1/2; no limit in N is asserted.

## 8. What this result does and does not close

The specific infinite-volume loss and potential singular measure left open by SI52 are removed for the stated finite-defect synchronous path. The local sharpness input is used only below criticality. Continuity of the retained observable at beta_c, rather than any critical derivative bound, pays the final parameter endpoint.

The bypass channel A/t is only one nonnegative part of NL14. For K empty it is identically zero, while F_empty(beta_c)-D=V-D can be positive. The other two channels then account for the exact sum rule. Therefore exactness does not give a positive critical bypass density, a positive original outside response R_K, or a lower bound on the fourth cumulant deficit. Integral densities may concentrate near beta_c as N grows; no cross-N uniform integrability has been proved.

The auxiliary coupling parameter j is still not logarithmic physical scale. This theorem does not estimate the signed physical-scale curvature, fix a pure-power amplitude, identify a unique full real-mesh field law or its mixed moments, prove non-Gaussianity, or establish the required OS/clustering and full Mobius/SCT covariance. Those obligations remain open in this research record.

## 9. Source and review boundary

- Own SI52, `work/synchronous-retained-interpolation-budget-batch-52.md`, at baseline `1a30b057a79ef19e229e5cf5bdce4e74f2c0977a`, blob `fe32d77f9722bb864728ee33d5782c61c59e7c2c`: fully read in ranges 1-210 and 210-339. Its three-channel algebra and unchanged-history contract are credited inputs; its former lack of an equality is the present target. Old frozen files are unchanged.
- Duminil-Copin and Tassion, *A new proof of the sharpness of the phase transition for Bernoulli percolation and the Ising model*, arXiv:1502.03050v3, Theorem 2.1(2): homogeneous susceptibility is finite for b<beta_c. The displayed theorem bounds plus-state correlations; free-state correlations are no larger, so the required free susceptibility is finite. Only this conclusion, not an asserted uniform critical rate, is used. Primary text: https://arxiv.org/html/1502.03050v3 . The archive header identifies v3 as 21 January 2018; the regenerated HTML also displays an August 2026 date, which is not treated as the theorem's original publication date.
- Finite FK conditional comparison, association and the domain Markov property follow from the usual q=2 cluster weight. The response-specific coupling and its joint-filtration marginal check are supplied in Section 2 rather than presumed from a proposed infinite coupling.

No literature-wide novelty claim is made. Lacia formed and checked the present proof; no separate agent or external referee reviewed it. The exact finite checker tests NL5, NL9 and NL14 by rational FK enumeration, and separately verifies both marginals and exterior agreement of the finite revealing coupling. It cannot validate sharpness, the infinite-volume passage or the original conformal limit. Source intake and stopped exploration are recorded with the batch report.
