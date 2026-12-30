# Annealing the deleted domain before applying source mixing

Written 2026-10-06. This note continues [the bounded domain response](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/bounded-domain-conformal-response.md). It obtains a genuine estimate after averaging over the reference cluster, without division by its small vacuum probability. Established critical three-dimensional two-point bounds, axial spectral positivity, and an additive gradient estimate then give uniform escape of the cluster from fixed observation windows when both reference sources recede. The resulting local source continuity and zeroth-order global one-edge occupation covariance limit are unconditional for the actual critical lattice model. They have no first-order rate and do not prove conformal covariance.

**Subsequent sharpening, 2026-10-06.** [Adaptive spectral regularity](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/adaptive-spectral-regularity.md), independently [reviewed](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-adaptive-spectral-regularity.md), replaces the convenient bridge exponent \(1/191\) below by any fixed \(0<\kappa<1/3\), with a constant depending on \(\kappa\). The exact annealed, erasure, outside-cluster exchange and occupation identities below are unchanged. Their deterministic hit-probability errors can use the sharper power; the separate Panis exterior mixing tolerance remains qualitative.

## 1. Finite notation and the useful annealed estimate

Let \(G=(V,E)\) be a finite connected zero-field ferromagnetic graph with positive couplings \(J_e\). Write

\[
Z_A(G)=\sum_{\partial n=A}\prod_{e\in E}\frac{J_e^{n_e}}{n_e!},
\qquad g_A(G)=Z_A(G)/Z_\varnothing(G),
\]

and let \(\mu_A=\mathbb P_G^A\) be the corresponding current law. Fix five distinct vertices \(u,v,r,s,t\), and set

\[
A=\{u,r\},\qquad A'=\{v,r\},\qquad B=\{s,t\},\qquad
Q=\mathbb P_G^{\varnothing,B}.
\]

For either current pair let \(C_s\) denote the union-current cluster of \(s\). Define

\[
p_A=\mathbb P_G^{A,B}(u\leftrightarrow s),\qquad
h_A(C)=\mathbf1_{\{C\cap A=\varnothing\}}
\frac{g_A(G\setminus C)}{g_A(G)}.
\tag{1}
\]

The value of the second expression is zero if an endpoint is deleted. The established finite factorization and GKS inequality give

\[
0\le h_A(C)\le1,\qquad
\mathbb E_Qh_A(C_s)=1-p_A.
\tag{2}
\]

For a vertex set \(W\) put

\[
E(W)=\{\{x,y\}\in E:x,y\in W\},\qquad
\varepsilon_W(A,A')=
\left\|\mu_A|_{E\setminus E(W)}-
\mu_{A'}|_{E\setminus E(W)}\right\|_{\rm TV},
\tag{3}
\]

where total variation is \(\sup_F|\mu(F)-\nu(F)|\), with no factor two.

**Theorem 1.** Suppose \(u,v\in W\) and \(s,t\notin W\). The partner \(r\) may be outside \(W\). Then

\[
\boxed{
|p_A-p_{A'}|
\le \varepsilon_W(A,A')+
Q(C_s\cap W\ne\varnothing).
}
\tag{4}
\]

The reference probability in (4) is evaluated under \((\varnothing,B)\), not under either moved-source law.

### Proof

Let \(D_W=\{C_s\cap W=\varnothing\}\). Under \(\mathbb P_G^{A,B}\), the first current connects \(u\) to \(r\): every connected component of a finite current contains an even number of its sources. Consequently \(D_W\) implies \(C_s\cap A=\varnothing\), since \(u\in W\). The same observation applies to \(A'\). This is why it is unnecessary to include the far partner \(r\) in \(W\).

For each deterministic \(C\) avoiding \(A\), the cluster-removal factorization is

\[
\mathbb P_G^{A,B}(C_s=C)=Q(C_s=C)h_A(C).
\tag{5}
\]

All edges crossing \(C\) have zero counts. The internal current sums have sources \((\varnothing,B)\) on both sides. The exterior sums change from \(Z_\varnothing(G\setminus C)^2\) to \(Z_A(G\setminus C)Z_\varnothing(G\setminus C)\), and normalization gives (5). Summing over \(C\) avoiding \(W\), and using the preceding source-connectivity observation, yields

\[
\mathbb E_Q[h_A(C_s)\mathbf1_{D_W}]
=\mathbb P_G^{A,B}(D_W),
\qquad
\mathbb E_Q[h_{A'}(C_s)\mathbf1_{D_W}]
=\mathbb P_G^{A',B}(D_W).
\tag{6}
\]

If \(C\) avoids \(W\) but contains \(r\), its summand on the left is zero. Such a cluster is impossible on the right. Thus (6) does not silently assume that \(W\) contains both source endpoints.

For a fixed second current, the event \(D_W\) is measurable with respect to the first current on \(E\setminus E(W)\). A path from \(s\notin W\) to \(W\) can be stopped at its first vertex in \(W\); every preceding edge has at least one endpoint outside \(W\). Its existence is therefore unaffected by changing edges wholly inside \(W\). Integrating the common independent second-current law proves

\[
\left|\mathbb P_G^{A,B}(D_W)-
\mathbb P_G^{A',B}(D_W)\right|
\le\varepsilon_W(A,A').
\tag{7}
\]

Finally split \(\mathbb E_Q(h_A-h_{A'})\) over \(D_W,D_W^c\). Equation (6) and (7) bound the first contribution. Since \(|h_A-h_{A'}|\le1\), the second is bounded by \(Q(D_W^c)\). Equations (2) give (4). \(\square\)

In particular, the error is one reference hit probability, rather than the sum of two hit probabilities in different source ensembles. The cancellation takes place before applying absolute mixing. No factor \(\mathbb P^\varnothing(F_C)^{-1}\) appears.

## 2. Boundary and separator versions of the cluster error

The rooted switching identity is

\[
Q(z\in C_s)=\frac{G_{zs}G_{zt}}{G_{st}},
\qquad G_{xy}=g_{\{x,y\}}(G),\qquad G_{xx}=1.
\tag{8}
\]

For example, switching \(s,z\) between the currents turns the source constraints into \((\{s,z\},\{z,t\})\), under which all three vertices are automatically connected. The resulting partition-function ratio is (8). See the general finite switching statement in [Aizenman–Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Lemma 3.3, and the explicit rooted formula (A.10).

Let \(\partial_{\rm in}W=\{z\in W:\exists y\notin W,\{z,y\}\in E\}\). Since \(s\notin W\), a connection from \(s\) into \(W\) visits this boundary. Therefore

\[
\boxed{
Q(C_s\cap W\ne\varnothing)
\le \sum_{z\in\partial_{\rm in}W}
\frac{G_{zs}G_{zt}}{G_{st}}.
}
\tag{9}
\]

More generally the boundary can be replaced by any deterministic vertex separator between \(s\) and \(W\). One may minimize the right side over such separators. This is a direct first-entry improvement of the sum over all of \(W\); for a three-dimensional box it replaces a volume of order \(N^3\) by a boundary of order \(N^2\). It is not a potential-theoretic capacity estimate: no lower bound on conditional occupation after a first hit, Markov property for the cluster alone, or source-conditioned stochastic domination has been established here.

## 3. The critical infinite-volume statement

From this point the model is the homogeneous nearest-neighbor Ising model on \(\mathbb Z^3\) in its specified critical free state. Infinite-volume current laws are the weak limits of finite free-current laws. For fixed finite source sets, the two-current union has no infinite path at \(\beta\le\beta_c\); the infinite switching and four-point identities are recorded in [Aizenman–Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), §3.2, footnote 3 and equations (3.10)–(3.11), using continuity of the Ising transition. The statement applies to three-dimensional Ising; its use does not import that paper's four-dimensional Gaussianity conclusion.

Here is a precise passage of the cluster factorization. For each fixed finite \(C\), the event \(C_s=C\) is local: it specifies internal connectivity and zero current counts on the finitely many crossing edges. Its probabilities converge under free-box exhaustion. The ratio \(g_A(\Lambda\setminus C)/g_A(\Lambda)\) also converges for fixed \(A,C\). Indeed removing the incident edges is the bounded local spin reweighting

\[
R_C(\sigma)=\exp\left(-\sum_{e\text{ incident to }C}J_e\sigma_{e^-}\sigma_{e^+}\right),
\]

and the deleted correlation is \(\langle\sigma_A R_C\rangle/\langle R_C\rangle\). For fixed finite \(C\), the latter denominator has a strictly positive lower bound. Passing (5) to the limit for that one \(C\), then summing over all finite clusters, gives (5)–(6) in the infinite law, since those clusters have total probability one. This order uses no ratio associated with an infinite hole and no interchange involving a growing random hole.

The proof of Theorem 1 now applies directly to the infinite laws. In particular,

\[
|p_{ur;st}-p_{vr;st}|
\le\varepsilon_W(ur,vr)+
\sum_{z\in\partial_{\rm in}W}\frac{G(z-s)G(z-t)}{G(s-t)},
\tag{10}
\]

where

\[
p_{ur;st}=-\frac{U_4(u,r,s,t)}{2G(u-r)G(s-t)}.
\tag{11}
\]

The ratio (11) also identifies the result with the prescribed box-first definition of the four-point channel. Infinite-volume mixing is used only after this passage. We do not claim a finite-volume-uniform version of the mixing theorem.

### Exact fit to Panis's source and window hypotheses

[Panis, arXiv:2406.15243v1](https://arxiv.org/html/2406.15243v1), Theorem 2.4, equation (2.10), gives the following critical input. Given fixed \(n\) and \(\epsilon>0\), there is \(N=N(n,\epsilon)\ge n\) such that, for \(u,v\in\Lambda_n\) and \(r\notin\Lambda_N\), the laws of the current with sources \(ur\) and \(vr\), restricted to edges with both endpoints outside \(\Lambda_N\), have total variation at most \(\epsilon\). In dimension three the theorem supplies no quantitative choice of \(N\).

Choose \(W=\Lambda_{N+1}\). Every nearest-neighbor edge not wholly contained in \(W\) has both endpoints outside \(\Lambda_N\), so \(\varepsilon_W(ur,vr)\le\epsilon\). Take \(s,t\notin W\). The extra current with sources \(st\) need not have an endpoint near the origin: it is integrated as an independent randomization of the first-current exterior event, as in (7). It is not asserted to be one of Panis's allowed sourced currents. The partner \(r\) need not lie in \(W\).

The order of choices is therefore

\[
(n,\epsilon)\quad\longrightarrow\quad N(n,\epsilon),\ W=\Lambda_{N+1}
\quad\longrightarrow\quad r,s,t\text{ outside the required windows}.
\tag{12}
\]

This leaves the explicit rooted two-point ratio in (10), rather than a rare-event denominator.

## 4. An unconditional bound on the rooted ratio in comparable geometry

The crude combination \(G(x)\le C/|x|\), \(G(x)\ge c/|x|^2\) would only bound (8) by a constant at comparable separations. Axial spectral positivity gives a strictly vanishing bound when combined with those same estimates.

Put \(f(k)=G(ke_1)\). The following established inputs hold in the actual critical three-dimensional free state:

\[
f(\|x\|_1)\le G(x)\le f(\|x\|_\infty),\qquad
\frac{c}{k^2}\le f(k)\le\frac{C}{k}\quad(k\ge1),
\tag{13}
\]

and \(f\) is log convex. The first assertion is MMS, [Aizenman–Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Proposition 5.1, equation (5.3); the bounds are equations (5.37), (5.39), with \(\xi(\beta_c)=\infty\). Log convexity follows by Hölder from the axial positive spectral representation, Proposition 5.3 with a one-site transverse test. Its formula (5.17) holds at every integer separation; in Appendix A.3, Proposition A.6, the transfer operator's spectrum is positive by mid-edge reflection positivity, so there is no alternating-sign or odd-separation exception. One can first take \(\beta<\beta_c\) and then pass the resulting inequality to \(\beta_c\); this avoids any assumption about a limiting spectral density.

**Theorem 2.** Let \(K\ge2\) be an integer and \(R\ge2\) an even integer. If

\[
\min\{\|z-s\|_\infty,\|z-t\|_\infty\}\ge R,
\qquad \|s-t\|_1\le KR,
\tag{14}
\]

then

\[
\boxed{
\frac{G(z-s)G(z-t)}{G(s-t)}
\le C_K R^{-\kappa_K},\qquad
\kappa_K=\frac{2}{2K-1}>0.
}
\tag{15}
\]

The constant depends only on \(K\) and the fixed model. It is uniform over all triples satisfying (14). In particular no regular-scale selection, target exponent, pure-power asymptotic, or rotational invariance is assumed.

**Proof.** Let \(\theta=(2K-1)^{-1}\), so that

\[
R=(1-\theta)R/2+\theta KR.
\]

By (13), log convexity, and the fact that \(2\theta-1<0\),

\[
\begin{aligned}
\frac{G(z-s)G(z-t)}{G(s-t)}
&\le\frac{f(R)^2}{f(KR)}\\
&\le f(R/2)^{2(1-\theta)} f(KR)^{2\theta-1}\\
&\le (C/R)^{2(1-\theta)}(c_K/R^2)^{2\theta-1}\\
&\le C_K R^{-2\theta}.
\end{aligned}
\tag{16}
\]

The lower bound is used on the factor with the negative exponent; its direction is essential. \(\square\)

The exponent is deliberately conservative. Replacing \(R/2\) by a fixed rational multiple \(\lambda R\), with \(0<\lambda<1\), gives \(\theta=(1-\lambda)/(K-\lambda)\) and the exponent \(2\theta\), first on compatible integer separations and then with harmless integer rounding. Thus any fixed exponent smaller than \(2/K\) is available. The half-radius version is sufficient below. This argument does not by itself give a bound uniform over arbitrarily large ratios \(\|s-t\|_1/\min\{\|z-s\|_\infty,\|z-t\|_\infty\}\).

### Local source continuity in the actual critical model

Fix \(n\), and let \(u_L,v_L\in\Lambda_n\). Suppose \(r_L\) leaves every fixed box. Suppose there are constants \(c_0,C_0>0\) such that

\[
\min\{\|s_L\|_\infty,\|t_L\|_\infty\}\ge c_0L,
\qquad \|s_L-t_L\|_1\le C_0L.
\tag{17}
\]

All four-point source tuples are assumed distinct. Then

\[
\boxed{
|p_{u_Lr_L;s_Lt_L}-p_{v_Lr_L;s_Lt_L}|\longrightarrow0.
}
\tag{18}
\]

**Proof.** Given \(\epsilon>0\), choose \(N,W\) by (12). For sufficiently large \(L\), the source \(r_L\) is outside \(\Lambda_N\), the pair \(s_L,t_L\) avoids \(W\), and every \(z\in\partial_{\rm in}W\) satisfies (14) with an even \(R\) proportional to \(L\) and a fixed integer \(K\) depending only on \(c_0,C_0\). Equations (10) and (15) give

\[
|p_{u_Lr_L;s_Lt_L}-p_{v_Lr_L;s_Lt_L}|
\le\epsilon+C_{c_0,C_0}|\partial_{\rm in}\Lambda_{N+1}|L^{-\kappa_K}.
\tag{19}
\]

First send \(L\to\infty\), keeping \(N\) fixed, and then send \(\epsilon\downarrow0\). \(\square\)

Thus the infinite-volume normalized connection channel is insensitive to arbitrary changes of a source within a fixed lattice window when the remaining sources are distant in the geometry (17). Translation gives the same statement around any lattice site. This is an actual critical-lattice consequence of annealing and mixing, not a conditional consequence of the target scaling limit.

A diagonal version permits an unspecified function \(n(L)\to\infty\). For example choose the mixing window \(N_j\) for \(n=j,\epsilon=1/j\), and then choose \(L_j\) so large that \(N_j=o(L_j)\) and \(|\partial\Lambda_{N_j+1}|L_j^{-\kappa_K}\le1/j\). Also require \(r_L\notin\Lambda_{N_j}\) for every \(L\ge L_j\), which is possible for any prescribed sequence \(r_L\) leaving every fixed box. Use \(n(L)=j\) on \([L_j,L_{j+1})\), enlarging \(L_j\) to preserve the other geometric constraints. Thus the diagonal choice may depend on the escape rate of that partner sequence; it is not uniform over arbitrarily slow partner escapes. There is no claim that \(n(L)\) can be a prescribed power of \(L\).

This does not prove a Ward identity. A fixed macroscopic motion moves a source by order \(L\), while (18) covers only fixed or sufficiently slow growing lattice windows. Even for one lattice step, (19) has no error \(o(1/L)\), so a termwise estimate of order \(L\) errors or a pointwise derivative limit is unjustified. Such a pointwise rate is a sufficient route, not a necessary condition for a weak Ward identity: summation by parts could instead pass an exact signed identity to a distributional limit. No such conformal cancellation is supplied by (18).

### 4b. Uniform escape when both reference sources recede

A further use of the additive two-point gradient bound removes the comparability requirement (14).

**Theorem 3.** In the actual critical three-dimensional nearest-neighbor free state, for all distinct \(z,s,t\), with

\[
m=\min\{\|s-z\|_\infty,\|t-z\|_\infty\}\ge1,
\]

one has

\[
\boxed{
\frac{G(z-s)G(z-t)}{G(s-t)}\le C m^{-1/191}.
}
\tag{U1}
\]

This bound is uniform over the ratio of the two distances, the separation between \(s,t\), and all source directions. The exponent is only a convenient positive value.

We first record the additive regularity estimate used in its proof:

\[
|G(x\pm e_i)-G(x)|\le\frac{16}{n}f(\lfloor n/4\rfloor),
\qquad n=\|x\|_\infty\ge2.
\tag{U2}
\]

For completeness, its proof does not use the problematic relative ratio in ADC equation (5.45). By cubic symmetry put \(x=(n,x_\perp)\). Let \(v_j=G((j,x_\perp))\) and \(w_j=f(j)+v_j\). The spectral representation (5.17) with the finite two-site transverse test \((\delta_0+\delta_{x_\perp})/\sqrt2\) gives a positive measure for \(w_j\); if \(x_\perp=0\), simply use twice the one-site measure. MMS gives \(v_j\ge v_{j+1}\) and \(v_j\le f(j)\). For \(j\ge1\),

\[
\begin{aligned}
0\le v_j-v_{j+1}
&\le w_j-w_{j+1}\\
&\le\frac2j w_{\lfloor j/2\rfloor}
\le\frac4j f(\lfloor j/2\rfloor).
\end{aligned}
\tag{U3}
\]

Here \(e^{-ja}(1-e^{-a})\le(2/j)e^{-\lfloor j/2\rfloor a}\) is applied inside the positive spectral integral. For \(i\ne1\), the two allowed diagonal MMS reflections across the planes with equations \(y_1+y_i=n+x_i\) and \(y_1-y_i=n-x_i\) give

\[
G(x-e_1)\ge G(x+e_i)\ge G(x+e_1).
\]

Coordinate reflection gives the same bracket for \(x-e_i\). The offsets are nonnegative because \(|x_i|\le n\); a zero offset is handled by exact reflection symmetry. Thus ties among maximal coordinates cause no exception. The value \(G(x)\) lies in the same bracket. Apply (U3) at \(j=n-1,n\) and enlarge its prefactor to obtain (U2). This is the additive estimate independently recorded in the read-only unit's [two-point regularity note](../../critical-3d-ising-conformal-limit/work/two-point-regularity.md), equation (1); its complete argument has been reproduced here. Only finitely supported transverse tests are used, with their finite mass from ADC equation (5.16); no claimed bound for a generic infinite transverse test is needed.

**Proof of Theorem 3.** Translate \(z\) to zero and exchange \(s,t\) if needed, so \(\|s\|_\infty=m\le M=\|t\|_\infty\).

If \(M<2m\), choose the even integer \(R=2\lfloor m/2\rfloor\ge m/2\), for \(m\ge2\). Then \(\|s-t\|_1<9m\le18R\). Theorem 2 with \(K=18\) gives \(q\le C m^{-2/35}\), which is stronger than (U1). Bounded small values are absorbed into \(C\), using \(q\le1\) from switching.

Suppose now \(M\ge2m\), and assume \(M\ge32\), absorbing smaller \(M\) into the final constant using \(q\le1\). Move from \(t\) to \(t-s\) along a shortest coordinate path. It has at most \(3m\) edges, and every one of its vertices has norm at least \(M-m\ge M/2\): every partial displacement has each coordinate between zero and the corresponding coordinate of \(s\). Consequently (U2) implies

\[
|G(t)-G(t-s)|
\le96\frac{m}{M}f(\lfloor M/8\rfloor).
\tag{U4}
\]

Since \(G(s)\le C/m\), \(\|t-s\|_1\le6M\), and \(G(t-s)\ge f(6M)\), it follows that

\[
\begin{aligned}
q:=\frac{G(s)G(t)}{G(t-s)}
&\le G(s)\left(1+
\frac{|G(t)-G(t-s)|}{G(t-s)}\right)\\
&\le\frac C m+
\frac C M\frac{f(\lfloor M/8\rfloor)}{f(6M)}.
\end{aligned}
\tag{U5}
\]

Let \(\ell=\lfloor M/16\rfloor\). Then

\[
M/32\le\ell\le M/16,\qquad
\lfloor M/8\rfloor\ge2\ell,\qquad
6M\le192\ell.
\]

Thus the last ratio in (U5) is at most \(f(2\ell)/f(192\ell)\). With \(\theta=1/191\), log convexity and (13) give

\[
\begin{aligned}
\frac{f(2\ell)}{f(192\ell)}
&\le f(\ell)^{1-\theta}f(192\ell)^{\theta-1}\\
&\le C\ell^{1-\theta},
\end{aligned}
\tag{U6}
\]

because \(2\ell=(1-\theta)\ell+\theta(192\ell)\). Substitution into (U5) yields \(q\le C/m+CM^{-\theta}\le C'm^{-\theta}\). Once more small \(M\) is covered by \(q\le1\). \(\square\)

The product \(G(s)\le C/m\) cancels the length \(m\) of the telescoping path in (U4). Applying a relative gradient estimate before this multiplication would lose that cancellation. This is the mechanism permitting arbitrary distance ratios.

For example, with \(W=\Lambda_{N+1}\) and \(s,t\notin\Lambda_L\), \(L>N+1\), Theorem 3 and (9) imply

\[
Q(C_s\cap W\ne\varnothing)
\le C|\partial_{\rm in}\Lambda_{N+1}|
(L-N-1)^{-1/191}.
\tag{U7}
\]

Consequently (18) holds without (17): it suffices that each of \(r_L,s_L,t_L\) leaves every fixed box. To apply (U7), use the minimum of their distances from the fixed source window as the exterior scale. For each fixed \(n\), the conclusion is uniform over \(u,v\in\Lambda_n\) and all \(r,s,t\notin\Lambda_L\), subject to distinctness. The diagonal growing-window extension has the same order-of-choices qualification as above.

### 4c. The global one-edge occupation covariance vanishes at zeroth order

Suppose additionally that \(e=\{u,v\}\) is a nearest-neighbor edge. Write \(J=\beta_c\), \(\rho=G(v-r)/G(u-r)\), and, under \(\mathbb P^{ur,st}\),

\[
L_e=\frac{n_{1,e}}{J\rho},\qquad
E=\{r\leftrightarrow s\text{ in }n_1+n_2\}.
\tag{O1}
\]

The exact finite factorial identity from [the endpoint response note](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/current-endpoint-response.md) gives

\[
\operatorname{Cov}^{ur,st}(L_e,\mathbf1_E)
=p_{vr;st}-p_{ur;st}+R_e,
\tag{O2}
\]

where, under the target law \(\mathbb P^{vr,st}\),

\[
R_e=\mathbb P^{vr,st}(E^c,\ u\in C_s),
\qquad
0\le R_e\le Q(u\in C_s)
=\frac{G(u-s)G(u-t)}{G(s-t)}.
\tag{O3}
\]

On \(E^c\), the vertices \(v,r\) are already in the same first-current component. Adding the edge \(e\) creates \(E\) exactly when \(u\) belongs to the other sourced component. The bound in (O3) follows from (5) and \(h_{vr}\le1\).

Here is an explicit justification of the infinite-volume use of (O2). Conditional on all other edge counts, \(n_e\) has the Poisson weight \(J^k/k!\) restricted to one parity class. For \(a>0\), in every finite volume and for every source set,

\[
\mathbb E e^{a n_e}\le
\max\left\{
\frac{\cosh(Je^a)}{\cosh J},
\frac{\sinh(Je^a)}{\sinh J}
\right\}.
\tag{O4}
\]

Moreover GKS gives \(\tanh J\le\rho\le\coth J\). Thus the normalized edge occupation has exponential tails uniformly in volume and source positions. First pass the finite factorial identity

\[
\mathbb E^{ur,st}[L_e F(n_1,n_2)]
=\mathbb E^{vr,st}[F(n_1+\mathbf1_e,n_2)]
\tag{O5}
\]

to the infinite law for bounded cylinder functions, using (O4) for uniform integrability and the convergence of the pair ratio. Both sides define finite measures of mass one, so equality extends from cylinders to all bounded measurable functions. Taking \(F=\mathbf1_E\) is then legitimate. Source-pair connectivity, the infinite four-point identity, and the finite-cluster factorization are as justified in §3. This proves (O2)–(O3) for the prescribed infinite current laws.

Combining (4), (9), and (O2)–(O3) gives the measurable global-event bound

\[
\boxed{
|\operatorname{Cov}^{ur,st}(L_e,\mathbf1_E)|
\le\varepsilon_W(ur,vr)
+\sum_{z\in\partial_{\rm in}W}\frac{G(z-s)G(z-t)}{G(s-t)}
+\frac{G(u-s)G(u-t)}{G(s-t)}.
}
\tag{O6}
\]

With \(u,v\) in a fixed inner window, Panis's choice \(W=\Lambda_{N+1}\), and \(r,s,t\notin\Lambda_L\), Theorem 3 turns this into

\[
|\operatorname{Cov}^{ur,st}(L_e,\mathbf1_E)|
\le\epsilon+C\bigl(|\partial_{\rm in}\Lambda_{N+1}|+1\bigr)
(L-N-1)^{-1/191}.
\tag{O7}
\]

First \(L\to\infty\), then \(\epsilon\downarrow0\), proves that this actual global occupation covariance tends to zero. No generic bound for a boundary-port modulus is needed for this particular event at zeroth order. A pointwise signed \(o(1/L)\) estimate would suffice for a direct derivative or termwise order-\(L\) telescoping argument, but (O7) does not give it. That rate is not logically necessary for a distributional Ward proof: summation by parts may pass weak derivatives without pointwise derivative convergence. What remains missing is control of the signed conformal response, either through a suitable stronger estimate or through an exact weak identity with the needed conservation or cancellation.

## 5. What annealing does to the full current density

The preceding bounded observable should not be confused with a globally bounded likelihood. Return first to a finite graph \(G\). For a deterministic cluster set \(C\), let

\[
F_C=\{n_e=0\text{ for every edge incident to }C\},\qquad
\delta_C=\mu_\varnothing(F_C)=Z_\varnothing(G\setminus C)/Z_\varnothing(G).
\]

Define on a single sourceless current

\[
K_B(n)=\sum_C Q(C_s=C)\frac{\mathbf1_{F_C}(n)}{\delta_C}.
\tag{20}
\]

Every summand is nonnegative. Direct summation gives

\[
\mathbb E_{\mu_\varnothing}K_B=1,\qquad
\mathbb E_{\mu_A}K_B=1-p_A.
\tag{21}
\]

To see the cancellation in the cluster weights explicitly, let \(I_B(C)\) denote the internal two-current sum on \(C\), with sources \((\varnothing,B)\), restricted to union support connected on all of \(C\). Then

\[
Q(C_s=C)=\frac{I_B(C)Z_\varnothing(G\setminus C)^2}
{Z_\varnothing(G)Z_B(G)},
\quad
\frac{Q(C_s=C)}{\delta_C}
=\frac{I_B(C)Z_\varnothing(G\setminus C)}{Z_B(G)}.
\tag{22}
\]

One outside partition-function factor cancels. This is not a pointwise bound on \(K_B\).

### An exact erasure coupling and local projected control

Sample \((n_0,n_B)\sim Q\), find \(C_s\), and erase the first current on edges incident to \(C_s\). Write the resulting sourceless current as \(\widehat n_0\). The crossing edges were already zero, so this operation removes only a sourceless internal current. Conditional on \(C_s=C\), the first current outside \(C\) has law \(\mathbb P_{G\setminus C}^{\varnothing}\). Consequently

\[
\boxed{\mathcal L(\widehat n_0)=K_B\,\mu_\varnothing.}
\tag{23}
\]

For a deterministic finite edge set \(D\), let \(V(D)\) be its endpoint set. In this coupling the currents coincide on \(D\) whenever \(C_s\cap V(D)=\varnothing\). Therefore

\[
\boxed{
\left\|\mathcal L(\widehat n_0|_D)-\mathcal L(n_0|_D)\right\|_{\rm TV}
\le Q(C_s\cap V(D)\ne\varnothing).
}
\tag{24}
\]

Equivalently, for \(0\le F\le1\) depending on \(D\),

\[
|\mathbb E_{\mu_\varnothing}[(K_B-1)F]|
\le Q(C_s\cap V(D)\ne\varnothing).
\tag{25}
\]

A real bounded \(F\) has the corresponding bound \(2\|F\|_\infty Q(C_s\cap V(D)\ne\varnothing)\). In the critical infinite law, the same construction sums over its almost surely finite reference cluster. Each \(\delta_C\) is the probability of a fixed finite local event and is positive. Tonelli gives \(\mathbb E K_B=1\), so \(K_B\) is finite almost surely under the vacuum current law. The conditional erasure identity follows by the fixed-cluster and exterior-cylinder passage used in §3. Thus (23)–(25) also hold there. Theorem 3 makes (24)–(25) vanish at fixed \(D\) whenever both \(s,t\) leave every fixed box, even though the global density can be large. This is local total variation control of the projected erasure law; it is not a pointwise bound on the conditional density and is not uniform over all bounded functions of the full current.

### Direct coupling of the remote-source current to the vacuum

The same component decomposition gives control of the source current itself.

**Theorem 4.** Let \(B=\{s,t\}\), let \(D\) be a deterministic finite edge set, and put \(Q=\mu_\varnothing\otimes\mu_B\). On a finite connected zero-field ferromagnetic graph with positive couplings,

\[
\boxed{
\left\|\mu_B|_D-\mu_\varnothing|_D\right\|_{\rm TV}
\le Q(C_s\cap V(D)\ne\varnothing)
\le\sum_{z\in V(D)}\frac{G_{zs}G_{zt}}{G_{st}}.
}
\tag{S1}
\]

The same statement holds for the prescribed infinite critical free current laws on \(\mathbb Z^3\). For nonempty \(D\), with

\[
m=\min_{\substack{z\in V(D)\\b\in\{s,t\}}}\|z-b\|_\infty\ge1,
\]

Theorem 3 gives the uniform bound

\[
\boxed{
\left\|\mu_{\{s,t\}}|_D-\mu_\varnothing|_D\right\|_{\rm TV}
\le C|V(D)|\,m^{-1/191}.
}
\tag{S2}
\]

These are restrictions of the full integer-count laws. Both remote sources may escape at arbitrarily different rates and in arbitrary directions.

**Finite proof.** Sample \((n_0,n_B)\sim Q\), and let \(C=C_s(n_0+n_B)\). The source pair \(s,t\) belongs to the same component, and every crossing edge of \(C\) has zero count in both currents. Define \(S_C(n_0,n_B)=(n'_0,n'_B)\) by swapping the two counts on every edge with both endpoints outside \(C\), and keeping the counts on the other edges. The two exterior currents are sourceless, so this map preserves the individual source sets \(\varnothing,B\). It preserves the product current weight edge by edge. It also preserves the entire union support, hence \(C\), and applying it twice is the identity. Therefore it preserves \(Q\).

Consequently \((n_0,n'_B)\) is a coupling of \(\mu_\varnothing,\mu_B\). On every edge outside \(C\), the two counts agree by construction; on the crossing edges they are both zero. Thus disagreement on \(D\) can occur only if \(C\cap V(D)\ne\varnothing\). The coupling inequality and the rooted switching identity (8) prove (S1), with coefficient one.

Equivalently, conditional on \(C_s=C\), the two exterior currents are independent copies of the vacuum law on \(G\setminus C\), so their exchange preserves the conditional law. The underlying component factorization is the standard finite current calculation in [Aizenman–Duminil-Copin, Appendix A.1, Lemma A.1](https://arxiv.org/html/1912.07973v4#A1.SS1); no literature priority is claimed for this consequence.

**Infinite passage.** Almost sure finiteness of \(C_s\), and inclusion of both \(s,t\), are the established critical inputs from §3. For each fixed finite set \(C\) containing \(s,t\), and each bounded cylinder function \(F\) of a pair of currents, finite-volume invariance gives

\[
\mathbb E_Q[\mathbf1_{\{C_s=C\}}F\circ S_C]
=\mathbb E_Q[\mathbf1_{\{C_s=C\}}F].
\tag{S3}
\]

Before taking the infinite-volume limit, both integrands depend on only finitely many edges: the event \(C_s=C\) uses internal connectivity and zero crossing edges, and \(S_C\) exchanges only the cylinder coordinates inspected by \(F\). Thus (S3) passes through the free-box exhaustion. Sum the limiting identities over the countable collection of finite \(C\); boundedness of \(F\) and almost sure finiteness of \(C_s\) justify the sum. This proves preservation of the infinite joint law for cylinders, hence as an equality of probability measures. It requires no continuity assertion for the global random-cluster exchange map. The coupling argument now proves (S1), and (U1) proves (S2). No Panis mixing theorem is used in Theorem 4.

### Fixed local even spin insertions and finite bond defects

The bounded parity insertion needed to transfer (S1) to spin observables is already present in the read-only original unit's [local odd projection note, equations (5)–(6)](https://github.com/TheorySwampland/ising-model/blob/34b8d2798df2fc0e76a1961bcbd2bb21b590bdf3/research/critical-3d-ising-conformal-limit/work/local-odd-projection.md). The pinned blob is \(40cf3fb0a2a7ea00f7eb6ac4f6a7415c2bc98bdd\). Only its elementary insertion identity is used here, with the new even-sector local comparison (S1).

For a fixed finite even vertex set \(A\), choose a finite edge set \(F\) with \(\partial F=A\). Such an \(F\) exists by taking symmetric differences of paths pairing the vertices of \(A\). Set \(t_e=\tanh J_e\), \(\eta_e=n_e\bmod2\), and

\[
\Psi_F(\eta)=\prod_{e\in F}t_e^{\,1-2\eta_e},
\qquad
\prod_{e\in F}t_e\le\Psi_F\le\prod_{e\in F}t_e^{-1}.
\tag{S4}
\]

After summing the current counts of each parity, the parity weight is a common factor \(\prod_e\cosh J_e\) times \(\prod_e t_e^{\eta_e}\). Toggling the edge set \(F\) changes the source set by \(A\), and its weight ratio is precisely \(\Psi_F\). This finite bijection proves, writing \(g_S=\langle\sigma_S\rangle\),

\[
\mathbb E_{\mu_B}\Psi_F=\frac{g_{A\triangle B}}{g_B},
\qquad
\mathbb E_{\mu_\varnothing}\Psi_F=g_A.
\tag{S5}
\]

Since \(\Psi_F\) is a bounded cylinder function, free-box convergence proves (S5) in the infinite law for each fixed finite source set. There is no unbounded insertion or uniform-integrability step. For \(B=\{s,t\}\) disjoint from \(A\), the convention \(\|\cdot\|_{\rm TV}=\sup_E|\mu(E)-\nu(E)|\) gives

\[
\left|\frac{\langle\sigma_A\sigma_s\sigma_t\rangle}{G_{st}}
-\langle\sigma_A\rangle\right|
\le\operatorname{osc}(\Psi_F)
\,Q(C_s\cap V(F)\ne\varnothing).
\tag{S6}
\]

Here \(\operatorname{osc}(\Psi_F)=\sup\Psi_F-\inf\Psi_F\); the oscillation bound for expectations follows by subtracting the infimum and integrating level events. At criticality (S2) makes (S6) \(O_F(m^{-1/191})\), uniformly over the two remote endpoints, where \(m\) is their distance from \(V(F)\).

More generally, a fixed real local spin observable \(O\) that is even under global spin flip has a finite Walsh expansion \(O=\sum_{A\ {\rm even}}c_A\sigma_A\). Choose one \(F_A\) for each nonzero coefficient, put \(\Psi_O=\sum_Ac_A\Psi_{F_A}\), and let \(D_O=\bigcup_A F_A\). Linearity gives the exact identities

\[
\mathbb E_{\mu_B}\Psi_O
=\frac{\langle O\sigma_s\sigma_t\rangle}{G_{st}},
\qquad
\mathbb E_{\mu_\varnothing}\Psi_O=\langle O\rangle.
\]

Thus (S6) holds with \(\Psi_F,V(F)\) replaced by \(\Psi_O,V(D_O)\), and its critical error is \(O_O(m^{-1/191})\). A constant observable has zero error and needs no edge support.

In particular let \(E_0\) be a fixed finite set of bonds, let \(\delta J_e\) be fixed finite real changes, and define the positive local even weight

\[
W(\sigma)=
\exp\!\left(\sum_{e\in E_0}\delta J_e
\sigma_{e^-}\sigma_{e^+}\right),\qquad
\langle F\rangle^{\rm def}=\frac{\langle FW\rangle}{\langle W\rangle}.
\]

This is the free-state limit of the corresponding finite bond perturbation, by bounded local reweighting. One may restrict to nonnegative resulting couplings if a ferromagnetic defect is desired; the reweighting identity itself only uses that \(W\) is bounded and strictly positive.

For this particular weight one can choose \(D_W=E_0\) and the explicit insertion

\[
\Psi_W(\eta)=\prod_{e\in E_0}
\left[\cosh(\delta J_e)+t_e^{\,1-2\eta_e}\sinh(\delta J_e)\right].
\]

Indeed expansion over edge subsets gives their parity insertions (S4), with the same coefficients as the spin expansion of \(W\). A factor equals \(\cosh(J_e+\delta J_e)/\cosh J_e\) for even parity and \(\sinh(J_e+\delta J_e)/\sinh J_e\) for odd parity. It is nonnegative for nonnegative resulting couplings and remains real and bounded for every fixed finite change. Thus the support and strength dependence of its oscillation is explicit. The observable estimate gives

\[
\boxed{
\left|\frac{G^{\rm def}_{st}}{G_{st}}-1\right|
\le \frac{\operatorname{osc}(\Psi_W)}{\langle W\rangle}
\,Q(C_s\cap V(D_W)\ne\varnothing)
=O_W(m^{-1/191}).
}
\tag{S7}
\]

Here \(D_W=E_0\), and \(\langle W\rangle>0\) is independent of the remote pair. This proves invisibility of a fixed finite defect in the normalized distant two-point function. It gives no estimate uniform in a growing defect, its strength, or the number of deleted bonds; in particular it does not control the random growing holes in the conformal-response problem.

### Exact finite counterexample to a bounded global density

On a path graph of \(L\) edges with uniform coupling \(J>0\), place the two \(B\)-sources at the endpoints. The \(B\)-current has odd positive count on every edge, so \(C_s=V\) deterministically. A sourceless current has independent even counts, and its probability of being identically zero is \(\delta=(\operatorname{sech}J)^L\). Hence

\[
K_B(n)=(\cosh J)^L\mathbf1_{\{n\equiv0\}},
\qquad
\|K_B\mu_\varnothing-\mu_\varnothing\|_{\rm TV}
=1-(\operatorname{sech}J)^L.
\tag{26}
\]

Also \(\mathbb E K_B^2=(\cosh J)^L\) and \(\mathbb E K_B\log K_B=L\log\cosh J\). Thus averaging does not in general produce a uniformly bounded or globally close-to-one likelihood. This graph is only a finite countercheck to an overstrong algebraic proposal; it is not a counterexample to a critical cubic-lattice conclusion.

### The global density also has a large essential supremum in the actual model

There is a direct statement for the critical \(\mathbb Z^3\) erasure density itself. For every fixed finite \(C\), the finite-hole partition calculation in [the preceding note](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/bounded-domain-conformal-response.md), equations (13)–(15), passes to the critical free state and gives

\[
0<\delta_C\le
(\operatorname{sech}\beta_c)^{|E_{\rm inc}(C)|}.
\]

Every possible reference cluster contains a nearest-neighbor path from \(s\) to \(t\), so \(|E_{\rm inc}(C)|\ge\|s-t\|_1\). Put \(\lambda=\log\cosh\beta_c>0\). Almost sure finiteness of \(C_s\) permits a deterministic finite set \(D\) with \(Q(C_s\subset D)>1/2\). The vacuum event \(F_D\) has positive probability: its local deletion representation gives

\[
\mu_\varnothing(F_D)=\langle R_D\rangle
\ge e^{-\beta_c|E_{\rm inc}(D)|}>0.
\]

On \(F_D\), every \(F_C\) with \(C\subset D\) holds. Consequently (20) implies

\[
K_B\ge\sum_{C\subset D}\frac{Q(C_s=C)}{\delta_C}
\ge\frac12 e^{\lambda\|s-t\|_1}
\quad\text{on }F_D,
\]

and therefore

\[
\boxed{
\|K_B\|_{L^\infty(\mu_\varnothing)}
\ge\frac12\exp\bigl[(\log\cosh\beta_c)\|s-t\|_1\bigr].
}
\tag{27}
\]

This is an essential-supremum bound on the actual annealed critical density. The witnessing event may have a very small probability, so (27) gives no claimed growth of \(L^p\) norms at finite \(p\), no total-variation limit, and no obstruction to the local projected convergence (24) or to conformal covariance. It rules out only a uniform global \(L^\infty\) estimate for this density.

## 6. Two tempting upgrades that are not justified

**Boundary magnetization alone.** A general bound of the form \(G_{zs}G_{zt}/G_{st}\le m_R^+\), or its square, is false. On the path with \(z=0,s=-R,t=R\), put \(a=\tanh J\). The pair correlations give

\[
G_{zs}=G_{zt}=a^R,\qquad G_{st}=a^{2R},\qquad
G_{zs}G_{zt}/G_{st}=1.
\]

With the two boundary spins fixed plus, the magnetization at \(z\) is \(2a^R/(1+a^{2R})\to0\). Conditioning a remote source connection is therefore stronger than ordinary boundary wiring. Theorem 2 uses the additional homogeneous critical lattice estimates; it does not rely on a claimed domination of a double-current union by FK.

**Wired/free equality or an informal ratio-mixing remark.** The discussion following Theorem 6.4 in [Aizenman–Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4) suggests stronger mixing with an even number of inner sources, without a separate full statement there covering the present growing-source/window limit. [Hansen–Klausen, arXiv:2603.28520v2](https://arxiv.org/html/2603.28520v2), Appendix A, Proposition A.1, establishes equality of wired and free current laws under its transitivity, amenability and FK-equality assumptions. It does not give arbitrary-boundary-source mixing at criticality; its main mixing theorems assume \(\beta>\beta_c\). Neither observation is used as a missing quantitative estimate in this note.

The rigorous inputs used in (18) are exactly (10), Panis's one-near/one-far source-change theorem, and the proved interpolation inequality (15). In particular the apparent reciprocal ratio in ADC equation (5.45), already flagged in the read-only unit's [two-point regularity note](../../critical-3d-ising-conformal-limit/work/two-point-regularity.md), is not used.

## 7. Reproducible finite audit and remaining target

[check_annealed_domain_response.py](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/code/check_annealed_domain_response.py) enumerates current support/parity states exactly with rational weights, summing all integer counts without truncation. It checks (6) for windows that exclude \(r\), (4), the one-edge factorial response, the exact erasure density (23), and its local projection bound (24). It also checks the exterior-exchange involution, its source and weight preservation, the source-current coupling bound (S1), and the bounded insertion identities and inequality (S5)–(S6). It evaluates the finite path counterchecks as well. The output is retained in [annealed-domain-checks.json](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/output/annealed-domain-checks.json). These checks test the finite identities, not the critical infinite-volume theorem.

From this unit's directory, reproduce the retained output with

    uv run python code/check_annealed_domain_response.py --output output/annealed-domain-checks.json

The exchange check covers all \(12{,}600\) joint support/parity states and four local edge projections. The parity insertions include two paths with the same endpoints and a closed cycle. The projected full count-law total variation equals its support/parity counterpart because, conditional on a local support/parity state, the integer-count distribution is independent of the global source set. The enumerated coupling disagreement is explicitly the support/parity disagreement; the full-count coupling in the proof agrees exactly outside the reference cluster.

On its six-vertex graph with \(u=0,v=5,r=2,B=\{3,4\}\) and \(W=\{0,1,5\}\), the exact response is approximately \(0.0976810\), while the exterior total variation is only \(0.0559945\). The reference hit probability is approximately \(0.147370\), and (4) holds. Thus dropping the hit correction from the finite annealed estimate would give a false inequality even in this small example. The erasure identity is checked across all twelve possible reference cluster sets.

The main lattice conclusions are the uniform bridge escape bound (U1), local source continuity (18) without a comparability requirement, the global one-edge occupation covariance limit (O7), the full local two-remote-source comparison (S2), and fixed finite defect invisibility (S7). They do not settle the signed macroscopic response from the preceding note. A termwise estimate for a fixed conformal motion would accumulate order \(L\) source moves; a strong derivative argument would divide a one-step difference by \(1/L\). The present estimates do not justify either operation. A distributional Ward proof may instead use summation by parts and exact signed conservation, without a pointwise \(o(1/L)\) rate. No identity here establishes the needed conformal cancellation or identifies the resulting weak response as zero. That signed conservation or cancellation problem, with the original scaling-limit obligations unchanged, remains open.
