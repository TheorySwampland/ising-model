# A local lower component of the actual obstacle response measure

Unit **Ising 3.3.10**. Formation author: `/root/batch25_integration`, 2026-10-12 UTC. **One complete independent noncontributor review has returned scoped PASS; the author has personally read and accepted the entire report, with no mathematical R1.** The reviewed mathematical freeze is 30,767 UTF-8 bytes / 351 LF, Git blob b2c71d27ab26cc269eb4cf847e782b8d3cbc6485, SHA256 8a1872b9f9b7c90ea3232a1d4bd1eaf666f75073580e54ec1639b302172dc2ba. The sole [LOR report](../msg/batch31-local-obstacle-response-review.md), by `/root/native_response_continuation`, is 28,601 bytes / 235 LF, Git blob c5bf7f1798f28f8fdf5f7f46a957ab9ea9186eec, SHA256 a8a4ab711a12d9c906c764cfe34e86a17ba5179de9f29027a8c0b780fc263e21. Root posed the research question and received statements and an outline but supplied no proof or candidate edit. The reviewer received an outline without providing a formation contribution; this is an explicitly non-blind review. Author reception and documentation integration add no independent votes. The original non-Gaussian conformal scaling-limit problem remains **OPEN**.

## 1. The model, probe and proved local statement

Ising means the original zero-field, unit-coupling nearest-neighbor model on \(\mathbb Z^3\) at its fixed finite critical inverse temperature \(\beta=\beta_c>0\). Every intermediate finite graph below uses a subset of the actual nearest-neighbor edges, all present edges at this same \(\beta\), and its own normalized free Ising and free \(q=2\) FK laws. Put
\[
 t=\tanh\beta\in(0,1),\qquad p_{\rm FK}=1-e^{-2\beta},\qquad
 c_\beta=\frac{2t^2e^{-12\beta}}{1+t^2}>0.
 \tag{LOR1}
\]
For a finite edge graph \(H\), write \(G_H\) for its free two-point function and \(V_H(z)=\sum_{x,y}z_xz_yG_H(x,y)\). For an induced vertex domain \(D\), write \(V_w(D)\) with the original source restricted to \(D\), as in [ORM27][ORM]. Infinite free quantities are defined by increasing finite free boxes.

Fix a nonnegative nonzero \(w\in\ell^1(\mathbb Z^3)\). Set \(V_w=V_w(\mathbb Z^3)>0\). Let \(k\) satisfy the exact ORM probe assumptions: it is symmetric, nonnegative and translation invariant, all its finite restrictions are strictly positive definite, \(\gamma=k(0)\in(0,\infty)\), and for every \(u\ge0\) an independent obstacle marginal exists with
\[
 P(\mathcal O^u\cap E=\varnothing)=e^{-u\operatorname{cap}_k(E)}
 \quad\text{for every finite }E.
 \tag{LOR2}
\]
Capacity is the reciprocal minimum energy of a **nonnegative probability charge**; the empty capacity is zero. Existence in LOR2 is a separate premise, not a consequence asserted here for every positive definite kernel. A common infinite trajectory process over all levels is unnecessary.

Fix \(e=e_1\) and define
\[
 \begin{split}
 c_2&=\operatorname{cap}_k(\{-e,e\}),\qquad
 c_3=\operatorname{cap}_k(\{-e,0,e\}),\qquad
 \kappa_k=c_3-c_2\ge0,\\
 \mathcal L_e(w)&=\sum_{b\in\mathbb Z^3}w_{b-e}w_{b+e},\qquad
 0\le\mathcal L_e(w)\le\|w\|_2^2\le V_w.
 \end{split}
 \tag{LOR3}
\]
The capacity inequality follows by including charges supported on the pair among the charges on the triple. Both capacities are finite and strictly positive by finite positive definiteness. Cauchy--Schwarz proves the source bound, and the diagonal terms of \(V_w\) prove its last inequality.

Use ORM's actual retained-endpoint loss measure, with its unchanged normalization:
\[
 V_w-E V_w(\mathbb Z^3\setminus\mathcal O^u)
 =\int_0^u\mathcal H_w(v)\,dv+\mathcal I_w(u),\qquad
 A_w(u)=\frac{E V_w(\mathbb Z^3\setminus\mathcal O^u)}{V_w}.
 \tag{LOR4}
\]
Here \(\mathcal I_w\) is the continuous nondecreasing function defined by ORM19--20, with \(\mathcal I_w(0)=0\); no limiting pointwise response density is presumed. The new conclusion is an inequality of nonnegative Borel measures on \([0,\infty)\):
\[
 \boxed{\quad d\mathcal I_w(u)\ \ge
 c_\beta\kappa_k\mathcal L_e(w)e^{-u c_3}\,du.\quad}
 \tag{LOR5}
\]
In particular, for every \(u\ge0\),
\[
 \mathcal I_w(u)\ge
 \frac{c_\beta\kappa_k}{c_3}(1-e^{-u c_3})\mathcal L_e(w),
 \qquad
 1-A_w(u)\ge
 \frac{c_\beta\kappa_k}{c_3}(1-e^{-u c_3})
       \frac{\mathcal L_e(w)}{V_w}.
 \tag{LOR6}
\]
If \(\kappa_k\mathcal L_e(w)>0\), every intensity interval of positive length has strictly positive retained-response mass. The assumptions of LOR2 alone will be used with the possibly zero value \(\kappa_k\); Section 6 proves strict positivity for the ordinary and each fixed fractional walk probe. A source concentrated at one site has \(\mathcal L_e(w)=0\), as is compatible with its zero retained diagonal response. Neither LOR5 nor LOR6 asserts absolute continuity of the whole measure or a fixed macroscopic normalized response.

## 2. The existing normalized one-edge direct-merge term

We first state and reconstruct the single-edge ingredient already present in peer unit 3.3.8's **PM18--20** [PM36][PM]. It is source credit, not a new finite single-edge theorem. Let \(H\) be any finite subgraph of the original lattice, let \(f=\{a,b\}\) be a missing nonloop original edge whose endpoints are in its vertex set, and use a fixed nonnegative source \(z\) on that vertex set. Under the actual free FK law \(\varphi_H\), put
\[
 S_z^H=\sum_{C\text{ a cluster}}M_z(C)^2,\quad
 M_z(C)=\sum_{x\in C}z_x,\quad
 g_f=\varphi_H(a\leftrightarrow b),\quad
 \alpha_f=\varphi_H[M_z(C_a)M_z(C_b);a\not\leftrightarrow b].
 \tag{LOR7}
\]
The Edwards--Sokal identity gives \(\varphi_H S_z^H=V_H(z)\), including the source diagonal. Integrating the bit of \(f\) out of the actual \(H+f\) FK weight shows that its marginal on the old edges has density
\[
 \frac{1+t\mathbf1_{\{a\leftrightarrow b\}}}{1+t g_f}
 \quad\text{with respect to }\varphi_H.
 \tag{LOR8}
\]
Indeed, the relative factors before removal of a common constant are one when the endpoints are connected and \(1-p_{\rm FK}+p_{\rm FK}/2\) when they are disconnected. Their ratio is \(1+t\). Given a disconnected old configuration, the new edge opens with probability \(p_{\rm FK}/[p_{\rm FK}+2(1-p_{\rm FK})]=t\), and merges exactly those two clusters. Consequently the exact variance increment is
\[
 \begin{split}
 V_{H+f}(z)-V_H(z)&=F_f^H(z)+R_f^H(z),\\
 F_f^H(z)&=\frac{2t\alpha_f}{1+t g_f},\\
 R_f^H(z)&=\frac{t}{1+t g_f}
  \operatorname{Cov}_{\varphi_H}
       (S_z^H,\mathbf1_{\{a\leftrightarrow b\}})\ge0.
 \end{split}
 \tag{LOR9}
\]
The last inequality is finite FK association: both observables are increasing, since merging clusters of nonnegative masses adds twice their product. All laws and normalizers in LOR8--9 refer to this particular current graph. In particular
\(0\le F_f^H(z)\le V_{H+f}(z)-V_H(z)\).
We need only this part of PM18--20; its stronger comparison for \(R_f^H\) is not needed. No bound in the opposite direction, or negligibility of \(R_f^H\), is inferred. No vacuum or marked-current sample is substituted for \(\varphi_H\).

## 3. Restore actual edges in an order that preserves a local contribution

Fix a finite induced domain \(D\) and a deletion set \(T\). Put \(B=D\cap T\), \(C=D\setminus T\), and keep the source \(z=w\mathbf1_C\) fixed in every graph in this section. Start with \(H_0\) on the vertex set \(D\), containing exactly the edges internal to \(C\); every vertex of \(B\) is isolated and has zero source. Thus \(V_{H_0}(z)=V_w(C)\). Restoring every edge of the original induced graph on \(D\) that is incident to \(B\), each once at coupling \(\beta\), ends at that original graph. If these edges are ordered as \(f_1,\ldots,f_m\), and \(H_j=H_{j-1}+f_j\), LOR9 gives the finite certificate
\[
 \Psi(D,T;w):=\sum_{j=1}^m F_{f_j}^{H_{j-1}}(z)
 \le\sum_{x,y\in C}w_xw_y[G_D(x,y)-G_C(x,y)].
 \tag{LOR10}
\]
The sum is zero if there are no missing edges. The final variance on the left side of the telescoping argument uses \(z\), not the unmasked source on \(D\); this is exactly the retained-endpoint response on the right. Initially removing also the edges internal to \(B\) is legitimate because their zero-source components would factor out. They are restored in the eventual finite list. LOR10 is a sum of separately normalized expectations, not an assertion that all intermediate configurations are one common FK sample.

Here is a deterministic order with a useful lower bound. Define the eligible centers
\[
 \mathcal B_e(D,T)=
 \{b\in B:b-e\in C,\ b+e\in C\}.
 \tag{LOR11}
\]
Enumerate them deterministically, for example lexicographically. For each center \(b\), put \(a=b-e\), \(c=b+e\), restore \(\{a,b\}\), and immediately then restore \(\{b,c\}\). Only after processing all eligible centers restore the remaining missing edges, in any fixed order. Each chosen edge joins its center in \(B\) to a site in \(C\), so no such edge touches another center as its \(B\)-endpoint. The chosen edges are distinct. Thus every center is still isolated just before its own first restoration, even when distinct centers have a common retained neighbor or are adjacent through a deferred edge.

Let \(H\) be the current graph before processing one center, and set \(g_0=G_H(a,c)\). The first edge is pendant because \(b\) is isolated. In the actual FK law of \(H+\{a,b\}\), its bit is independent of the old \(H\) configuration and is Bernoulli \(t\): the component-count factor for opening the pendant edge is always \(1/2\). Therefore, before the second restoration,
\[
 g_{\{b,c\}}=t g_0,\qquad
 \alpha_{\{b,c\}}
 \ge t\,w_aw_c(1-g_0).
 \tag{LOR12}
\]
For the second inequality, on the event that the pendant edge is open and \(a\) and \(c\) are disconnected in \(H\), the two relevant distinct clusters contain \(a\) and \(c\). Their retained source masses are at least \(w_a\) and \(w_c\). The mass at \(b\) itself is zero. Combining LOR9 and LOR12 gives
\[
 F_{\{b,c\}}^{H+\{a,b\}}(z)
 \ge\frac{2t^2w_aw_c(1-g_0)}{1+t^2g_0}.
 \tag{LOR13}
\]

We need a uniform lower bound on \(1-g_0\), not a critical two-point estimate. In every present graph a vertex has at most six incident edges. Conditional on all other edges, the free FK open probability of one edge is either \(p_{\rm FK}\) or \(t\), and is therefore at most \(p_{\rm FK}\). Revealing all present edges incident to \(a\) as closed gives, by successive conditional expectations, a probability at least \((1-p_{\rm FK})^6=e^{-12\beta}\). On this event \(a\) is isolated and cannot connect to the distinct site \(c\). If there are fewer than six incident edges this conservative bound remains valid. Hence
\[
 1-g_0\ge e^{-12\beta},\qquad
 F_{\{b,c\}}^{H+\{a,b\}}(z)\ge c_\beta w_aw_c.
 \tag{LOR14}
\]
All other direct-merge terms are nonnegative. Summing the selected second edges in this one valid restoration order proves
\[
 \boxed{\quad
 \sum_{x,y\in C}w_xw_y[G_D(x,y)-G_C(x,y)]
 \ge\Psi(D,T;w)
 \ge c_\beta\sum_{b\in\mathcal B_e(D,T)}w_{b-e}w_{b+e}.
 \quad}
 \tag{LOR15}
\]
Empty \(B\), empty \(C\), zero masked source, or no eligible center give a zero lower bound without any division. The schedule need not optimize \(\Psi\). Its purpose is to keep each counted two-edge contribution while paying the actual law at every step.

## 4. Average the actual correlated trace rates and integrate first

Let \(J_N=[-N,N]^3\cap\mathbb Z^3\). The obstacle law restricted to this window has ORM's finite union semigroup. Its nonempty-set rates \(\nu_N(T)\ge0\), \(T\subseteq J_N\), obey
\[
 \sum_{T\ne\varnothing}\nu_N(T)=\operatorname{cap}_k(J_N),\qquad
 \sum_{T:T\cap E\ne\varnothing}\nu_N(T)=\operatorname{cap}_k(E)
 \quad(E\subseteq J_N).
 \tag{LOR16}
\]
These are rates with their actual intensity normalization, not a probability distribution on nonempty traces. At level \(u\), the current induced domain is \(D=J_N\setminus\mathcal O^u\). ORM10 defines its expected retained response by
\[
 \mathcal R_{w,J_N}(u)=
 E\sum_{T\ne\varnothing}\nu_N(T)
 \sum_{x,y\in D\setminus T}w_xw_y
     [G_D(x,y)-G_{D\setminus T}(x,y)].
 \tag{LOR17}
\]
For a triple \(a=b-e,b,c=b+e\) inside \(J_N\), the rate of a jump containing \(b\) and avoiding both endpoints is exactly
\[
 \sum_{T:b\in T,\ a,c\notin T}\nu_N(T)
 =\operatorname{cap}_k(\{a,b,c\})-
   \operatorname{cap}_k(\{a,c\})=\kappa_k.
 \tag{LOR18}
\]
Subtract the rates of hitting the pair from those of hitting the triple in LOR16; this leaves precisely the displayed jump event. No pointwise independence or independent site-deletion surrogate is involved. The probability that the current domain contains the whole triple is \(e^{-u c_3}\), directly from LOR2. This current-state expectation and the state-independent trace rates are the ones in the finite generator. LOR15--18, with finite nonnegative sums, now give
\[
 \mathcal R_{w,J_N}(u)\ge
 c_\beta\kappa_k e^{-u c_3}\mathcal L_{e,N}(w),\qquad
 \mathcal L_{e,N}(w)=
 \sum_{b:\{b-e,b,b+e\}\subseteq J_N}w_{b-e}w_{b+e}.
 \tag{LOR19}
\]

The infinite-volume step uses the existing **integrated**, fixed-source approximation from ORM15 and ORM19--20. To record its actual error, let \(m_N^+(x)\) be the plus magnetization in the full original box at \(\beta_c\), and put
\[
 E_N(w)=2\|w\|_1\sum_{x\notin J_N}w_x+
        4\|w\|_1\sum_{x\in J_N}w_xm_N^+(x)\longrightarrow0.
 \tag{LOR20}
\]
ORM proves this convergence for fixed summable \(w\), using its uniform induced-domain comparison and the established critical zero-magnetization theorem, with no rate in \(N\). Its consequence adopted here is
\[
 \mathcal I_{w,J_N}(u)=\int_0^u\mathcal R_{w,J_N}(v)\,dv,\qquad
 \sup_{0\le u\le U}|\mathcal I_{w,J_N}(u)-\mathcal I_w(u)|
       \le(2+2U/\gamma)E_N(w)
 \quad(U<\infty).
 \tag{LOR21}
\]
For fixed \(0\le u_0<u_1<\infty\), integrate LOR19 on \([u_0,u_1]\), then pass to the limit using LOR21 and \(\mathcal L_{e,N}(w)\uparrow\mathcal L_e(w)\). This gives
\[
 \mathcal I_w(u_1)-\mathcal I_w(u_0)
 \ge c_\beta\kappa_k\mathcal L_e(w)
                   \int_{u_0}^{u_1}e^{-v c_3}\,dv.
 \tag{LOR22}
\]
For example, the total error in the difference of the two distribution functions is at most \((4+2(u_0+u_1)/\gamma)E_N(w)\), by applying the individual form of LOR21 at each endpoint. No convergence, monotonicity, or uniform integrability of the pointwise response densities is asserted or needed.

Subtract the continuous primitive \(c_\beta\kappa_k\mathcal L_e(w)(1-e^{-u c_3})/c_3\) from \(\mathcal I_w(u)\). By LOR22 the result is continuous, nondecreasing, and zero at zero. Its Lebesgue--Stieltjes measure is nonnegative. This proves the full Borel-measure inequality LOR5, rather than just an assertion at one endpoint. LOR6 follows by integration and by the nonnegative endpoint term in LOR4. There is no additional endpoint subtraction in this lower bound. The remainder measure may still contain a singular continuous part; an explicit absolutely continuous lower component does not make all of \(d\mathcal I_w\) absolutely continuous. The order of limits is fixed source and finite intensity interval, finite response integrated, and only then \(N\to\infty\).

## 5. The exact three-point capacity increment

The following finite computation makes the possibly degenerate coefficient in LOR5 explicit. Write
\[
 r=k(e),\quad q=k(2e),\quad a_k=\gamma+q,\quad
 d_k=a_k-2r,\quad b_k=\gamma a_k-2r^2,\quad
 h_k=a_k+2\gamma-4r.
 \tag{LOR23}
\]
Strict positive definiteness of the three-point matrix gives \(b_k>0\), \(h_k>0\), and \(r<\gamma\). For \(b_k\), restrict its positive quadratic form to vectors with equal endpoint coordinates; the resulting two-dimensional determinant is \(2\gamma a_k-4r^2>0\). For \(h_k\), use the nonzero vector \((-1/2,1,-1/2)\), whose energy is \(h_k/2\). The pair capacity is \(c_2=2/a_k\).

The triple's matrix and simplex are invariant under exchanging its endpoints, so strict convexity makes its unique minimizing probability charge of the form \(((1-y)/2,y,(1-y)/2)\), with \(0\le y\le1\). Its energy is
\[
 E(y)=\frac{a_k}{2}(1-y)^2+\gamma y^2+2r y(1-y)
     =\frac{a_k}{2}-d_k y+\frac{h_k}{2}y^2.
 \tag{LOR24}
\]
If \(d_k\le0\), the minimum is at \(y=0\), so \(c_3=c_2\). If \(d_k>0\), the minimizer is \(y=d_k/h_k\in(0,1)\), since \(h_k-d_k=2(\gamma-r)>0\). Its energy is \(b_k/h_k\), so \(c_3=h_k/b_k\). In both cases,
\[
 \boxed{\quad
 \kappa_k=\frac{[a_k-2r]_+^2}{a_k(\gamma a_k-2r^2)}.
 \quad}
 \tag{LOR25}
\]
This computation retains the nonnegative-charge constraint. Using the unrestricted inverse matrix when the middle charge would be negative would give the wrong capacity. For a general kernel satisfying LOR2, LOR5 is stated with the actual value in LOR25, including zero; a positive diagonal and positive definite finite matrices are not used as an automatic strictness argument.

## 6. Strict positivity for ordinary and fixed fractional walk probes

The ordinary probe is \(k=(-\Delta)^{-1}\) with jump rate one per directed nearest-neighbor edge, as in [NCO22][NCO]. For the fractional probe use exactly [FOC25][FOC]'s parameters and construction:
\[
 1<p<\tfrac32,\qquad \nu=3-p,\qquad
 s=\frac{\nu}{2}=\frac{3-p}{2}\in(\tfrac34,1),\qquad
 k=g_s=(-\Delta)^{-s}.
 \tag{LOR26}
\]
The full-space walk with generator \(-(-\Delta)^s\) is constructed before any killing. The Ising edges throughout this manuscript are still the original nearest-neighbor ones at \(\beta_c\). No pointwise Ising power law, walk-to-Ising comparison, or uniformity as \(p\) approaches an endpoint is used.

Here are all kernel facts needed for the strictness argument, with their justifications. Set \(a(\xi)=2\sum_{j=1}^3(1-\cos\xi_j)\) on \([-\pi,\pi]^3\). For both ordinary \(s=1\) and fractional \(s\) in LOR26,
\[
 k(x)=(2\pi)^{-3}\int_{[-\pi,\pi]^3}
               a(\xi)^{-s}e^{i\xi\cdot x}\,d\xi,
 \qquad k(x)\longrightarrow0\quad(|x|\to\infty).
 \tag{LOR27}
\]
The Fourier multiplier is integrable because \(a(\xi)\) is comparable to \(|\xi|^2\) near its only zero and \(2s<3\). Its Fourier coefficients therefore tend to zero: approximate the integrable multiplier in \(L^1\) by a trigonometric polynomial, whose coefficients vanish outside a finite set, and bound the remaining coefficients by the \(L^1\) error. Nonnegativity of \(k\) also follows from the heat-kernel Gamma representation in FOC11, or the ordinary Green integral. No unproved heat-kernel asymptotic is needed for this decay step.

The nonnegative operator \(Q_s=(-\Delta)^s\) has the finite-rate form
\[
 (Q_s f)(x)=\sum_{z\ne0}q_s(z)[f(x)-f(x+z)],
 \qquad \rho_s=\sum_{z\ne0}q_s(z)\in(0,\infty).
 \tag{LOR28}
\]
For \(s=1\), the six nearest-neighbor rates are one and all other rates zero. For \(0<s<1\), FOC8--10 give
\[
 q_s(z)=\frac{s}{\Gamma(1-s)}
       \int_0^\infty p_\tau(z)\tau^{-1-s}\,d\tau>0
       \quad(z\ne0),
 \tag{LOR29}
\]
where \(p_\tau\) is the ordinary continuous-time heat kernel. Its positivity follows, for example, from the positive probability of a finite prescribed nearest-neighbor path in positive time. Summing the rates and using \(1-p_\tau(0)\le\min(1,6\tau)\) proves finiteness of \(\rho_s\). The Gamma identity gives the symbol \(a(\xi)^s\). Since the Fourier density in LOR27 is integrable and the total jump rate is finite, summing under that Fourier integral is legitimate and proves
\[
 Q_s k=\delta_0.
 \tag{LOR30}
\]
In particular \(q_s(e_2)>0\) and \(q_s(-e_2)>0\) in both cases. These actual generator and decay properties, beyond positive definiteness, will supply strictness.

Consider the bounded nonnegative pair potential
\[
 h(x)=\frac{k(x+e)+k(x-e)}{\gamma+k(2e)}.
 \tag{LOR31}
\]
It equals one at \(\{-e,e\}\), tends to zero at infinity by LOR27, and is \(Q_s\)-harmonic off that pair by LOR30. At a point outside the pair it therefore satisfies the genuine convex-average relation
\(h(x)=\rho_s^{-1}\sum_{z\ne0}q_s(z)h(x+z)\).
If its maximum were greater than one, decay would make that maximum attained at a site outside the pair. The averaging relation forces every neighbor with a positive jump rate to have the same maximum. From any site outside the pair there is a ray in either the \(+e_2\) or the \(-e_2\) direction that avoids the pair: choose the direction away from the second-coordinate plane, or \(+e_2\) when that coordinate is zero. Strictly positive rates in these directions propagate the maximum along that entire ray, contradicting decay. Thus \(h\le1\).

If \(h(0)=1\), the same propagation from zero along \(+e_2\), entirely outside the pair, again contradicts decay. Hence
\[
 \frac{2k(e)}{\gamma+k(2e)}=h(0)<1,
 \qquad d_k>0,\qquad \kappa_k>0.
 \tag{LOR32}
\]
This proves strict positivity at the actual normalization for the ordinary probe and for every individually fixed fractional parameter in LOR26. Their obstacle marginals are the ones constructed in NCO and FOC and used in ORM; neither a new trajectory process nor a new external-paper proof audit is asserted here.

## 7. An actual-lattice separation from the raw matching certificate

The local construction also makes explicit why its paid term can survive the particular matching extinction established in [MCD30][MCD]. This comparison is an additional illustration and is not a premise of LOR5. Fix a summable \(w\ge0\) with \(w_{-e}w_e>0\). For each integer \(n\ge2\), take the finite deletion set
\[
 O_n=J_n\setminus\{-e,e\},\qquad
 z_n=w\mathbf1_{O_n^c},\qquad
 H_n=E\setminus K(O_n),
 \tag{LOR33}
\]
where \(E\) is the full actual lattice edge set and \(K(O_n)\) contains its edges incident to the deleted sites. The deleted vertices are represented as isolated vertices with zero source. In \(H_n\), both \(-e\) and \(e\) are also isolated, since all their neighbors lie in \(O_n\).

Restore first \(\{-e,0\}\) and then \(\{0,e\}\). This creates a separate length-two path with endpoint masses \(w_{-e},w_e\) and zero source at its middle. The first direct-merge term is zero. The second is exactly \(2t^2w_{-e}w_e\), since before the second edge its endpoints are always disconnected and the first edge is an independent Bernoulli \(t\). Equivalently, the isolated Ising path has endpoint correlation \(t^2\). The claim is exact in every sufficiently large finite free box, with the remainder graph independent of this finite component. Restoring all remaining missing edges has nonnegative source-variance increments. Taking the free-box limit at each fixed \(n,w\), with \(G\le1\) and summable source, gives
\[
 V_E(z_n)-V_{H_n}(z_n)\ge2t^2w_{-e}w_e>0
 \quad(n\ge2).
 \tag{LOR34}
\]
No existence of a limit of the whole sequential certificate is needed for this fixed two-step contribution or for LOR34.

MCD's raw minimum-matching certificate \(\mathcal C(O_n;w)\) samples the **original full-graph free vacuum** and an independent **fresh deleted-graph free FK** configuration, with source masses from this same \(z_n\), and includes every odd cluster in the matching. Its proved MCD4 bound is
\[
 0\le\mathcal C(O_n;w)\le
 \frac{C_\beta\|w\|_1^2}{1+|O_n|^{2/3}}\longrightarrow0.
 \tag{LOR35}
\]
Consequently the ratio of that particular raw certificate to the actual retained loss in LOR34 tends to zero. This is an example in the original cubic Ising model, with actual laws and fixed finite deletions at every \(n\). It disproves a uniform positive proportional lower comparison of that raw certificate with all such losses. It is not a counterexample to the original scaling-limit goal or to every justified finite-window or matching choice. In particular the local response contribution is paid without minimizing a matching over unrelated additional defects. No vacuum distribution is altered in applying MCD, and no global odd-cluster partition is needed to prove LOR15--22.

## 8. What the local bound pays at Gaussian scale

For the unmodified full Gaussian \(w_R(x)=e^{-|x|^2/(2R^2)}\), for every real \(R\ge1\),
\[
 \mathcal L_e(w_R)=e^{-1/R^2}
              \sum_{b\in\mathbb Z^3}e^{-|b|^2/R^2}
             \asymp R^3>0.
 \tag{LOR36}
\]
The identity is the exact product of the two shifted Gaussian factors. For the estimate, the three one-dimensional sums factor; each is at most \(1+2\int_0^\infty e^{-x^2/R^2}dx\le CR\) and at least the sum over \(|n|\le\lfloor R\rfloor\), which is at least \(cR\). The factor \(e^{-1/R^2}\) stays between \(e^{-1}\) and one. There is no integer-scale or source-truncation restriction.

Nevertheless the explicit normalized expression just proved is small at the required intensities. If \(V_R=V_{w_R}\), then
\[
 \ell_R(u):=\frac{c_\beta\kappa_k}{c_3}(1-e^{-u c_3})
              \frac{\mathcal L_e(w_R)}{V_R}
 \le c_\beta\kappa_k u.
 \tag{LOR37}
\]
This follows from \(1-e^{-x}\le x\) and LOR3, without any critical variance exponent. Thus the **explicit lower-bound expression** \(\ell_R(u_R)\) itself tends to zero for \(u_R=\alpha/R\), or \(u_R=\alpha/R^p\) for fixed \(\alpha,p\) and its fixed probe. LOR37 is not an upper bound on the actual response, on its total retained mass, or on the full sum of direct-merge terms. It explains exactly why LOR5 does not pay ORM5's required fixed positive normalized mass.

The new results are the simultaneous actual-edge schedule and uniform local term, the exact correlated-trace average, the resulting positive lower measure component, the correctly constrained three-point coefficient and its strictness for the stated probes, and the explicit actual-lattice separation in Section 7. Long-distance source-cluster mass products and a fixed macroscopic \(\delta\) remain uncontrolled. No homogeneous-temperature Gram form on random induced graphs, replacement of the original source/current/vacuum law, native weighted-capacity amplitude, pure-power Ising exponent, non-Gaussian field limit, full-mesh convergence, OS stress budget or Möbius/SCT covariance has been proved by these statements.

## 9. Direct sources, actual reading and review boundary

The source boundaries below distinguish this author's actual reads from someone else's authorship or review. Exact source text, assumptions and proof were used; no unit is given higher status by its number, author or publication label. Prior audits are not recursively extended to their ancestors.

| Direct source | Fixed identity and this formation author's actual read | Role adopted here |
|---|---|---|
| [PM36][PM], peer 3.3.8 | Commit ac74e3002f425b522a0f48041e188390f34f3bf0; 19,878 bytes / 524 LF; blob 4e3f9737daefded8f2596191bc3c884f931dbda1; SHA256 8ad5e422c3b26ab569fe1607146048402f78a76acc0cd3fd968a837329393389. This author previously read all 524 LF for OP29's independent review and matched the fixed GitHub bytes. In this formation LF265--320, including PM18--20, were freshly read and reconstructed. | The exact normalized single-edge direct-merge formula and nonnegative outside reweighting. No new credit is taken for PM18--20. PM's other current/history ancestors and global matching premises are not needed for LOR5. |
| [ORM27][ORM], this unit | Commit 6b7e5da0cef605f91d518621e50f480cf9ab9e24; canonical 22,312 bytes / 255 LF; blob 70a39d1e8d71c65b0d6f69ce7b51ae5dd2b0264c; SHA256 a8404386f5d1f804ff9109b7127d15e8171f5320bf6a4f4ee0e3e59228bd5137. This author was its prior sole independent reviewer and has freshly read the entire canonical LF1--255 in this continuation. | The actual finite trace rates, retained response and integrated fixed-source error, specifically ORM8--10 and ORM15--20. The critical zero-magnetization input remains ORM's established ADS statement/applicability adoption; no new full ADS paper proof review or convergence rate is claimed here. |
| [NCO22][NCO], this unit | Commit 70b71b85b207307ffb5df0e468de5aba52c4839e; 37,756 bytes / 462 LF; blob bf5f42cc22f1237ab6aac4946ca192d583b8768f; SHA256 ee094d5b955af7ef037787af04105dec6678c8c0a32b78ce7e283c4fd2cc677a. This author previously read all 462 LF during the ORM review; this formation freshly read LF53--67 and LF251--311. | Ordinary generator, capacity and obstacle normalization and its existing marginal. The native-current construction and VO/GO/record ancestry are not newly used or reviewed. |
| [FOC25][FOC], this unit | Commit c2698152aa6d648c332b891771cff280bd55b8e2; canonical 30,531 bytes / 433 LF; blob 842898852fc36826fc51f00d123ad95dc3e298a3; SHA256 81d9099761a5f334fc14b914aad65de70c199fb60bc9c013fc87c78fe6d0ad7b. This author previously integrated the complete main and review; the new bounded reads are LF1--110 and LF147--176, not a new complete FOC audit. | Fixed parameter, full-space finite-rate generator and Green Fourier formula, FOC1/8--11, plus its previously established ORM-admissible probe. Section 6 proves the needed decay directly from integrability and does not adopt un-rechecked sharp heat estimates or the walk benchmark. CRSTV/Sznitman primary reading is not increased. |
| [MCD30][MCD], this unit | The exact local canonical source read is 23,582 bytes / 288 LF; blob f85340acad4ebf91fbdb71777301c64b0db878b1; SHA256 a15ed28dc0364500e29409d061294ac953361a0c10da19230b8fb8f080f51e97. This formation freshly read all LF1--288. No publication event or new reading of its independent report is inferred from the local file. | Motivation and only the comparison in Section 7: its actual-law upper bound MCD4 and fixed-source consequence MCD25. It is not a premise of the local response or Stieltjes lower bound. |

All finite restoration, local FK conditioning, rate subtraction, passage through the actual ORM error, three-point minimization and maximum-value arguments are written above. The generic FK/Ising identities used in Section 2 have their direct source in PM, and are reconstructed here. There is no numerical experiment, symbolic-output proof, simulation, unreported external reading or unpublished future theorem as mathematical evidence.

This manuscript was formed by `/root/batch25_integration`. Root's question and reception of the developing claims supplied no proof steps or edits. `/root/native_response_continuation` received a proposed scope inquiry before root identified that agent as intended reviewer; the inquiry was withdrawn immediately, and the agent explicitly confirmed that no research, deduction, counterexample, suggestion or candidate edit was supplied. This is a disclosed non-blind outline intake, not formation assistance. That agent's earlier authorship of MCD is credited only as the direct source above. Previous ORM or OP reviews are not independent votes on this new manuscript. **The sole independent reviewer has completed the entire mathematical review with scoped PASS and no mathematical R1; this author has personally read every line of its 235-LF report in LF1–120 and LF121–235, all Sections 1–12, and accepts all stated boundaries.** Those include the actual model and retained source, every current-graph normalization, the correlated finite trace rates, fixed-source integrated limit and Borel lower measure, generic capacity degeneracy, walk-specific strictness, same-source actual-lattice illustration, and the vanishing explicit Gaussian floor. Only the two status paragraphs changed after review; reversing their exact stored old/new replacements restores the complete initial mathematical freeze. This reception and the assigned batch-31 documentation add no independent vote. The author has edited only these assigned new LOR materials and related scratch records; no other unit, mathematical review, or previously published mathematical main is changed. The original problem remains OPEN.

[PM]: https://github.com/TheorySwampland/ising-model/blob/ac74e3002f425b522a0f48041e188390f34f3bf0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/parity-cluster-matching-response-batch-36.md
[ORM]: https://github.com/TheorySwampland/ising-model/blob/6b7e5da0cef605f91d518621e50f480cf9ab9e24/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/obstacle-response-measure.md
[NCO]: https://github.com/TheorySwampland/ising-model/blob/70b71b85b207307ffb5df0e468de5aba52c4839e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/native-capacity-next.md
[FOC]: https://github.com/TheorySwampland/ising-model/blob/c2698152aa6d648c332b891771cff280bd55b8e2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/fractional-obstacle-calibration.md
[MCD]: matching-certificate-decay.md
