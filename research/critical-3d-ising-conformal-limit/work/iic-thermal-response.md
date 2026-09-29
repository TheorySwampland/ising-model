# Original current avoidance and thermal response

Written 2026-09-29 for the [specified critical nearest-neighbor free Ising state](../input/problem.md). The response involves nonconnection in the union of two original sourced currents. The local current-IIC theorem supplies an upper bound on this avoidance probability. It does not supply the lower bound needed for a positive macroscopic thermal response. This note identifies the exact local edge factor and the volume sum that prevents the available avoidance-localization proof from closing in the candidate exponent range. No Ursell-function coupling monotonicity is used.

## Original-current identity

Put \(G(a,b)=\mathbb E[\sigma_a\sigma_b]\). For adjacent roots \(u,v\) and external sites \(x,y\), define
\[
a=G(u,x)G(v,y),\qquad b=G(u,y)G(v,x),\qquad
\mathcal A=\{u\not\leftrightarrow v\text{ in }n_1+n_2\}.
\]
Switching in a finite free graph gives
\[
-U_4(u,v,x,y)
=2a\,\mathbf P^{ux,vy}(\mathcal A^c)
=2b\,\mathbf P^{uy,vx}(\mathcal A^c).
\]
Consequently
\[
\boxed{\quad
\operatorname{Cov}(\sigma_x\sigma_y,\sigma_u\sigma_v)
=a\,\mathbf P^{ux,vy}(\mathcal A)
+b\,\mathbf P^{uy,vx}(\mathcal A).
\quad}
\tag{1}
\]
Sources are interpreted by symmetric difference, so repeated labels are included. In particular \(x=y\) makes both sides zero. These are two original sourced currents, with no independent sourceless current added. The event concerns their entire union. Disjointness of their individual root components is weaker: alternating finite components can also join the two roots.

The primary source is [Panis, arXiv:2406.15243v2, Section 4.1](https://arxiv.org/html/2406.15243v2#S4.SS1), together with the switching identity in Section 2.1. The [archived TeX](../input/arxiv/2406.15243v2/source/SusceptibilityV1.tex) records the current construction at lines 344–350, IIC Theorem 3.1 at line 387, and the response identity beginning at line 474.

The order of limit is important: first exhaust finite free boxes with \(u,v,x,y\) fixed, then send the external sites to infinity. Under the candidate upper bound \(G(z)\le C(1+|z|)^{-p}\), \(p>1\), the fixed-source passage for the global event can be seen directly. Choose finite paths \(F_1:u\to x\), \(F_2:v\to y\), including their endpoints in their vertex sets; a zero-edge path contains its single root vertex. Toggling their current parities maps two sourceless parity laws to the desired source laws with density at most \(t^{-2(|F_1|+|F_2|)}\), where \(t=\tanh\beta_c\): the insertion is at most \(t^{-|F_i|}\), and its normalizer \(G_V(\text{source pair})\) is at least \(t^{|F_i|}\). Conditional current counts can be coupled identically outside the toggled paths.

If a source component reaches a distant \(\partial\Lambda_R\), its path after its last modified edge gives a connection in the original double-sourceless configuration from a vertex of \(F_1\cup F_2\) to that boundary. Finite-volume switching and GKS therefore bound this probability by
\[
C_{x,y}\sum_{w\in V(F_1\cup F_2)}
\sum_{z\in\partial\Lambda_R}G_V(w,z)^2
\le C'_{x,y}R^{-2(p-1)}.
\tag{2}
\]
This is uniform in the containing free box once \(R\) exceeds the paths. It justifies approximating the global connection event by a fixed-box event before free-volume exhaustion. Its constants and initial radius depend on the external sites; it is not an IIC localization estimate.

## Exact edge factor

Let \(e=\{u,v\}\) have strength \(K>0\), and let subscript \(0\) mean deletion of this edge only. Write \(Z_K^S=\sum_{\partial n=S}w_K(n)\). Separating the count on \(e\) by parity gives
\[
Z_K^S=\cosh K\,Z_0^S+\sinh K\,Z_0^{S\triangle\{u,v\}}.
\tag{3}
\]
For \(S=\{x,u\}\), invert the two equations for \(S\) and \(S\triangle\{u,v\}\):
\[
p_x^u:=\mathbf P_K^{xu}(n_e=0)
=\frac{Z_0^{xu}}{Z_K^{xu}}
=\cosh K-\sinh K\,\frac{G_K(x,v)}{G_K(x,u)}.
\tag{4}
\]
The event \(\mathcal A\) forces both edge counts to vanish. Conditional on these two local events, the currents are still independent, with their deleted-edge laws. Hence
\[
\boxed{\quad
\mathbf P_K^{xu,yv}(\mathcal A)
=p_x^up_y^v\,\mathbf P_0^{xu,yv}(\mathcal A).
\quad}
\tag{5}
\]
If a deleted source partition vanishes on a general graph, the corresponding unnormalized contribution is zero; its normalized law need not be introduced. Single-edge deletion leaves \(\mathbb Z^3\) connected. Finite-volume conditioning passes to the infinite-volume measures on cylinder events and hence identifies the conditional laws on the full sigma-field. This establishes (5) for the global event without treating that event as local.

At the homogeneous critical model, the [fixed-shift ratio theorem](local-odd-projection.md#two-distant-insertions) gives \(G_K(x,v)/G_K(x,u)\to1\). Thus \(p_x^u\to e^{-K}\). More strongly, with \(r_x=G_K(x,v)/G_K(x,u)\),
\[
\mathbf P_K^{xu}(n_e=k)=\frac{K^k}{k!}
\begin{cases}
\cosh K-r_x\sinh K,&k\text{ even},\\
r_x\cosh K-\sinh K,&k\text{ odd}.
\end{cases}
\]
Passing to the local IIC limit proves the exact marginal
\[
\boxed{\quad n_e\text{ under }\mathbf P_K^{u\infty}
\text{ has law }\operatorname{Poisson}(K).\quad}
\tag{6}
\]
Different incident edges are not asserted to be independent.

Define the deleted-edge IIC by conditioning the original one on \(n_e=0\). This agrees on every cylinder event with the limit of the deleted-edge finite-source laws, since the conditioning probability tends to \(e^{-K}>0\). For two independent IIC currents, write
\[
\theta_K=\mathbf P_K^{u\infty,v\infty}(\mathcal A),
\qquad
\theta_0=\mathbf P_0^{u\infty,v\infty}(\mathcal A).
\]
Independence and the necessary zero counts give
\[
\boxed{\quad \theta_K=e^{-2K}\theta_0.\quad}
\tag{7}
\]
In particular, deletion preserves whether avoidance has positive probability.

There is an exact extension along the finite-defect family that changes only this edge to \(L\ge0\), leaving every other critical coupling fixed. Its deleted-source ratio \(G_0(x,v)/G_0(x,u)\) tends to one by (3)–(4). The parity expansion therefore gives a Poisson\((L)\) count; conditional on an even count the exterior law is the deleted \(u\)-IIC, and conditional on an odd count it is the deleted \(v\)-IIC. Zero-probability count values at \(L=0\) are omitted. Thus
\[
\theta_L=e^{-2L}\theta_0,\qquad
\frac{d}{dL}\theta_L=-2\theta_L.
\tag{8}
\]
This derivative is explicit but its amplitude may be zero. It does not create the required response lower bound.

For comparison with spin differentiation, put \(d=Z_K^\varnothing/Z_0^\varnothing=\cosh K+G_0(u,v)\sinh K\). Multiplying (5) by the corresponding correlation product cancels both source normalizers and yields the exact identity
\[
\operatorname{Cov}_K(\sigma_x\sigma_y,\sigma_u\sigma_v)
=d^{-2}\operatorname{Cov}_0(\sigma_x\sigma_y,\sigma_u\sigma_v).
\tag{9}
\]
Thus the same local obstruction appears in the elementary spin tilt and in the current representation.

## Local convergence and its direction

Translate the roots to \(0,e_1\), and put
\[
\mu_{xy}=\mathbf P^{0x,e_1y},\qquad
\mu_\infty=\mathbf P^{0\infty}\otimes\mathbf P^{e_1\infty}.
\]
For avoidance inside \(\Lambda_R\), define
\[
\mathcal A_R=\{0\not\leftrightarrow e_1
\text{ using edges wholly in }\Lambda_R\},\qquad
\theta_R=\mu_\infty(\mathcal A_R),\qquad
\theta=\mu_\infty(\mathcal A).
\]
These events decrease to \(\mathcal A\), and \(\theta_R\downarrow\theta\). Panis's local IIC theorem gives \(\mu_{xy}(\mathcal A_R)\to\theta_R\) for each fixed \(R\), uniformly once both external sources escape far enough. Since \(\mathcal A\subseteq\mathcal A_R\),
\[
\boxed{\quad
\limsup_{\min(|x|,|y|)\to\infty}\mu_{xy}(\mathcal A)\le\theta
\le e^{-2\beta_c}.
\quad}
\tag{10}
\]
If \(\theta=0\), this already proves avoidance tends to zero. Positive \(\theta\) gives no positive lower bound.

By the positive weighted identity (1), it also follows that
\[
\limsup_{\min(|x|,|y|)\to\infty}
\frac{\operatorname{Cov}(\sigma_x\sigma_y,\sigma_0\sigma_{e_1})}
{G(0,x)G(e_1,y)+G(0,y)G(e_1,x)}
\le\theta.
\]
This pointwise normalized upper bound uses the local IIC theorem alone; no comparison between the two denominator summands or two-point power law is needed.

Under the candidate two-sided power law with \(1<p\le3/2\), the [quantitative mixing theorem](quantitative-current-mixing.md) makes the local approximation explicit:
\[
\mu_{xy}(\mathcal A)\le\theta_R+
\frac{C_p}{\sqrt{\log(N/R)}},
\qquad R^{A_p}\le N,\quad x,y\notin\Lambda_N,\qquad
A_p=\frac{1728p^2}{(p-1)^7}.
\tag{11}
\]
All sufficiently large cutoffs are understood. This allows a small positive power of the partner scale for \(R\), but still has the upper-bound direction.

The missing lower passage concerns
\[
\mathcal B_R=\mathcal A_R\setminus\mathcal A,
\]
the event that the roots first become connected outside the observation box. On a fixed macroscopic shape range
\[
\mathcal S_L=\{(x,y):cL\le |x|,|y|,|x-y|\le CL\},
\]
a bound \(\lim_{R\to\infty}\limsup_{L\to\infty}
\sup_{\mathcal S_L}\mu_{xy}(\mathcal B_R)=0\) would identify the avoidance limit with \(\theta\). It is additional information.

## Remaining localization sum

[Panis, Lemma 4.10 and its proof, equations (4.60)–(4.65)](https://arxiv.org/html/2406.15243v2#S4.SS3) establish the needed localization in \(d>4\). The archived TeX has labels eq:unaveraged2 through eq:unaveraged7 at lines 891–923. Its first-connection and backbone decomposition uses dimension-independent switching estimates. We now redo the numerical bounds under
\[
c_0(1+|z|)^{-p}\le G(z)\le C_0(1+|z|)^{-p},
\qquad 1<p\le3/2,\qquad q=p-1.
\tag{12}
\]
For \(1\ll m\ll M\ll R\) and \(|x|,|y|\ge2R\), that decomposition gives
\[
\mu_{xy}(\mathcal B_R)
\le CT_m(x,y)+Cm^3[M^2R^{-2q}+m^2M^{-2q}],
\tag{13}
\]
where
\[
T_m(x,y)=\sum_{|z|>m}
\frac{G(z)^2G(z-x)G(z-y)}{G(x)G(y)}.
\tag{14}
\]
The first contribution in the source, before absorbing fixed root and neighbor shifts, is
\[
\sum_{z\notin\Lambda_m}\sum_{w\sim z}
\frac{G(e_1-w)G(w-y)}{G(e_1-y)}
\frac{G(z)G(z-x)}{G(x)}.
\]
Two-sided comparability bounds it by \(CT_m\). It records a first meeting with the first backbone outside the small box, and is a volume sum.

For a meeting near the root, one possible event is a backbone excursion to \(\partial\Lambda_R\) followed by return to \(\Lambda_M\). The chain rule bounds this by
\[
\sum_{a\in\partial\Lambda_R,\ b\in\partial\Lambda_M}
\frac{G(a)G(a-b)G(b-x)}{G(x)}
\le CM^2R^{2-2p}.
\]
The other possible event is a crossing of \(\operatorname{Ann}(m,M)\) using the residual currents outside both explored backbones. The source's Claim 4.8 bounds it by
\[
\sum_{s\in\partial\Lambda_M,\ t\in\partial\Lambda_m}G(s-t)^2
\le Cm^2M^{2-2p}.
\]
The union bound for the near-root meeting sites contributes \(Cm^3\). These are exactly the two remaining terms of (13).

Choose integer radii comparable to \(M=R^{q/2}\) and \(m=R^{q^2/20}\). Then
\[
m^3M^2R^{-2q}\asymp R^{-q+3q^2/20},
\qquad
m^5M^{-2q}\asymp R^{-3q^2/4}.
\]
For \(0<q\le1/2\), the first exponent is at most \(-3q^2/4\). Therefore
\[
\mu_{xy}(\mathcal B_R)
\le \min\{1,CT_{\asymp R^{q^2/20}}(x,y)+CR^{-3q^2/4}\}.
\tag{15}
\]
All terms except \(T_m\) decay throughout the candidate range.

For \((x,y)\in\mathcal S_L\) and \(m=o(L)\), direct convolution comparison gives
\[
\boxed{\quad
T_m(x,y)\asymp
\begin{cases}
L^{3-2p},&1<p<3/2,\\
1+\log(L/m),&p=3/2.
\end{cases}
\quad}
\tag{16}
\]
For the lower bound restrict \(z\) to \(m<|z|<cL/4\). Both ratios \(G(z-x)/G(x)\) and \(G(z-y)/G(y)\) are bounded above and below there, leaving the partial bubble \(\sum(1+|z|)^{-2p}\). For the upper bound split into neighborhoods of \(0,x,y\) of radius proportional to \(L\), their bounded complement, and \(|z|\gg L\). The root neighborhood gives the same partial bubble. Either partner neighborhood contributes at most \(CL^{-p}\sum_{|w|\lesssim L}(1+|w|)^{-p}\le CL^{3-2p}\). The bounded complement has \(O(L^3)\) sites with summand \(O(L^{-2p})\). Finally the far summand is \(O(L^{2p}|z|^{-4p})\), whose sum is \(O(L^{3-2p})\), since \(4p>3\).

The remaining majorant therefore does not localize the avoidance event. In the IIC limit its root contribution is the bubble tail \(\sum_{|z|>m}G(z)^2\), which diverges when \(2p\le3\). By contrast, the quantitative local mixing proof needed only decaying surface sums, available when \(p>1\). This distinction identifies the precise failed estimate. A divergent upper majorant does not prove that distant reconnections occur, that \(\theta=0\), or that a response lower bound is false.

The external-source separation also matters independently of this power count. If \(x=y\), both original source pairs connect through the common remote site, so \(\mu_{xx}(\mathcal A)=0\) identically; nevertheless their local limit is the same product of IIC laws. In \(d>4\), Panis proves \(\theta>0\), making this an actual Ising counterexample to an avoidance limit uniform over all escaping partner pairs. It does not refute a theorem with macroscopic separation in \(d=3\). Panis's Lemma 4.10 explicitly retains an error depending on \(|x-y|\).

## Macroscopic response implication

Assume the full all-direction asymptotic \(G(z)\sim A|z|^{-p}\) and its global power bound, with \(1<p\le3/2\). Let \(f,g,h\) be nonnegative compact smooth tests, and set
\[
w_x^f=c\,a^{3-p/2}f(ax),\qquad
q_z=c^2a^{3-p}h(az),\qquad
E_a(h)=\sum_zq_z[\sigma_z\sigma_{z+e_1}-G(e_1)].
\]
Let \(\mathcal R_a=\operatorname{Cov}(\Phi_a(f)\Phi_a(g),E_a(h))\), and denote its crossed-product majorant by
\[
W_a=\sum_{z,x,y}q_zw_x^fw_y^g
[G(x-z)G(y-z-e_1)+G(x-z-e_1)G(y-z)].
\]
Uniform Riemann summation using \(p<3\) gives
\[
W_a\longrightarrow
W:=2c^4A^2\int h(z)(I_pf)(z)(I_pg)(z)\,dz,
\qquad I_pf(z)=\int |z-x|^{-p}f(x)\,dx.
\tag{17}
\]
If \(f,g,h\) are all nonzero, their nonnegativity makes \(W>0\).
The original-current representation (1) expresses \(\mathcal R_a\) as these same positive weights times the two corresponding avoidance probabilities. Equations (10) and (17) imply the rigorous upper bound
\[
\boxed{\quad
0\le\limsup_{a\downarrow0}\mathcal R_a\le\theta W.
\quad}
\tag{18}
\]
Indeed, first exclude external spins within \(\varepsilon/a\) of an energy endpoint. The [contact bound](composite-response.md#vanishing-contact-contribution), applied with positive test envelopes if necessary, bounds their contribution by \(C\varepsilon^{3-p}\). On the remainder, local IIC convergence bounds each avoidance probability uniformly by \(\theta_R+o_a(1)\) for fixed \(R\). Send \(a\downarrow0\), then \(\varepsilon\downarrow0\), then \(R\to\infty\). Coincident external sites cause no difficulty: their covariance and their two original avoidance probabilities are zero. Under the target normalization \(c^2A=1\), \(W\) is precisely the Gaussian Wick-square mixed covariance.

If \(\theta=0\), the proposed thermal response vanishes without any Gaussian-bulk assumption. Positive \(\theta\) is necessary, but is not sufficient, for a positive limiting response.

There is also a precise consequence if the response vanishes while \(\theta>0\). Define \(\mathcal R_{a,R}^{\rm loc}\) by replacing each global avoidance probability in (1) by the corresponding avoidance inside the translated radius-\(R\) root box. The same contact exclusion and uniform local limit prove
\[
\mathcal R_{a,R}^{\rm loc}\longrightarrow\theta_RW.
\]
The difference
\[
\mathcal T_{a,R}:=\mathcal R_{a,R}^{\rm loc}-\mathcal R_a\ge0
\]
is exactly the crossed-product-weighted probability of a connection formed outside the local observation box. If \(\mathcal R_a\to0\), then
\[
\boxed{\quad
\lim_{R\to\infty}\lim_{a\downarrow0}\mathcal T_{a,R}=\theta W.
\quad}
\tag{19}
\]
Thus, when \(W>0\), a positive IIC avoidance probability together with zero thermal response forces a nonvanishing weighted failure of localization. In particular, below \(p=3/2\), a hypothetical Gaussian bulk moment limit has this consequence by the [repaired weighted thermal inequality](thermal-response-route.md#critical-energy-consequence), whose [current Hessian proof](current-hessian-bound.md) no longer uses fourth-cumulant monotonicity. At the endpoint that implication still needs the additional fourth-defect rate stated in the thermal note.

## Scope and review

The local deletion identity and its IIC factor preserve positivity rather than proving it. The quantitative current-mixing rate controls every fixed local avoidance event, but the available localization proof leaves exactly the nondecaying volume term (16). Establishing a positive response requires a new lower-bound mechanism or control of distant reconnections together with \(\theta>0\). No such conclusion is asserted here.

The edge-conditioning identities, Poisson marginal, varying-edge family, integrated upper bound, and weighted escaping-connection identity received a full independent written review. A second reviewer checked the written fixed-source parity coupling, order of limit, local-IIC direction, and Panis decomposition against the archived source; an additional convolution audit passed (16). The research lead independently read the entire note and checked the source localization proof. The zero-length-path endpoint convention and the qualification \(W>0\) were made explicit after review. All checks are independent of any CJN monotonicity assertion.
