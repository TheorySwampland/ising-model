# Uniform protected-pattern composition for obstacle-adaptive windows

Unit **Ising 3.3.10**, batch **36**, 2026-10-12 UTC. **Adopted after one complete noncontributor independent review: scoped PASS; zero mathematical R1. Publication pending.** Mathematical formation contributors: **/root** and **/root/protected_patterns_continuation**; the latter wrote the completed text. The exact B35 proof dependency is now published at commit **9ddfb129d5ff93f3c217e2757c9c1e8d7ab7ea83**, with root’s exact main readback at **21:34:24 UTC**. Both B36 authors have actually received and accepted the complete B36 review and handoff. The original non-Gaussian conformal scaling-limit problem remains **OPEN**.

## 1. Actual law, admissible windows and the main theorem

Use the ordinary Green kernel \(g=(-\Delta)^{-1}\) on \(\mathbb Z^3\), with jump rate one along each directed nearest-neighbor bond, and the actual obstacle marginal
\[
 P(\mathcal O^u\cap F=\varnothing)=e^{-u\operatorname{cap}_g(F)}
 \qquad(F\subset\mathbb Z^3\text{ finite}).
 \tag{APW1}
\]
Capacity is the reciprocal minimum \(g\)-energy of a nonnegative probability charge, with empty capacity zero. This is the finite out-flux limiting marginal used in [POP35](protected-obstacle-patterns.md), not iid deletion. At each fixed level the same realized obstacle set supplies every window below. No coupling between different levels or scales is assumed.

Fix \(\alpha>0\), \(0<\delta<T<\infty\), and a nonempty finite pattern \(B\subset\mathbb Z^3\setminus\{0\}\) such that
\[
 \gamma=g(0),\quad a=\gamma^{-1},\quad b=\operatorname{cap}_g(B),\quad
 f=\operatorname{cap}_g(B\cup\{0\}),\quad
 \kappa_B=f-b>0,\quad d_B=\gamma\kappa_B\in(0,1].
 \tag{APW2}
\]
Strictness is required; a pattern containing all six nearest neighbors of zero has \(\kappa_B=0\), as POP32 explains. Set \(u=\alpha/R\) for real \(R\to\infty\), and suppress this scale dependence in
\[
 \begin{split}
 Y_x&=\mathbf1_{\{x\in\mathcal O^u\}},\\
 X_x^B&=\mathbf1_{\{x\in\mathcal O^u,\ (x+B)\cap\mathcal O^u=\varnothing\}},\\
 d(u)&=\frac{f e^{-uf}-b e^{-ub}}{a e^{-ua}},\qquad
 D_x=X_x^B-d(u)Y_x,\\
 Y_J&=\sum_{x\in J}Y_x,\qquad
 X_J^B=\sum_{x\in J}X_x^B,\qquad
 D_J=\sum_{x\in J}D_x=X_J^B-d(u)Y_J.
 \end{split}
 \tag{APW3}
\]
Here \(J\) is any finite lattice set. Vacancy in the definition of \(X_x^B\) is always global, including pattern vertices outside \(J\). A displayed ratio with denominator \(Y_J=0\) is defined as zero; on each relevant conditioning event every denominator in that theorem is positive.

Write \(Q_t=\{x:|x|_\infty\le t\}\) and \(B_t=\{x:|x|_2\le t\}\). The fixed local pattern \(B\) is distinct from the Euclidean-ball notation \(B_t\). Define the deterministic finite family of rectangles
\[
 \mathcal J_R=\left\{J=\prod_{i=1}^3([p_i,q_i]\cap\mathbb Z):
 p_i,q_i\in\mathbb Z,\ p_i\le q_i,\quad
 Q_{\delta R}\subseteq J\subseteq Q_{TR}\right\},
 \quad H_R^Q=\{Y_{Q_{\delta R}}>0\}.
 \tag{APW4}
\]
The family is nonempty and finite; it permits asymmetric rectangles and independently varying faces, while requiring containment of the same inner cube before the obstacle is observed.

The main conclusion is
\[
 \boxed{\quad
 \lim_{R\to\infty,\ R\ {\rm real}}
 P\left(\max_{J\in\mathcal J_R}
 \left|\frac{X_J^B}{Y_J}-d_B\right|>h\ \middle|\ H_R^Q\right)=0
 \qquad(h>0).\quad}
 \tag{APW5}
\]
All denominators are positive on \(H_R^Q\). The maximum is inside the probability: with conditional probability tending to one, every admitted rectangle in a realized obstacle record satisfies the same ratio estimate. In particular every measurable choice of an admitted rectangle made after seeing that obstacle obeys the conclusion. The stronger common event, its measurability and the selection corollary are proved below.

For centered cubes and balls simultaneously, the corresponding result is
\[
 \boxed{\quad
 \lim_{R\to\infty,\ R\ {\rm real}}
 P\left(\max_{A\in\{Q,B\}}\sup_{\delta R\le t\le TR}
 \left|\frac{X_{A_t}^B}{Y_{A_t}}-d_B\right|>h
 \ \middle|\ H_R^B\right)=0,\qquad
 H_R^B=\{Y_{B_{\delta R}}>0\}.\quad}
 \tag{APW6}
\]
The inner ball is contained in both window families for every \(t\ge\delta R\). A hit of the inner cube alone need not hit this ball, so APW6 uses its separately stated conditioning event. For the cube family alone one may use \(H_R^Q\), and for the ball family alone \(H_R^B\).

For every \(0<r<2\), the same common events also imply \(X_J^B\ge R^r\) simultaneously for all admitted windows, with conditional probability tending to one. For \(B=\{e_1,e_1+e_2\}\), these protected counts give lower bounds on the actual mixed-plaquette counts of \(\mathcal O^u\cap J\). No macroscopic Ising response conclusion is part of this theorem.

Section 8 also proves the unconditioned comparison \(R^{-2}\max_J|X_J^B-d_BY_J|\to0\) in \(L^2\) over all rectangles inside \(Q_{TR}\), and over all centered radial windows up to \(TR\). This compares counts before division and requires no inner-hit event.

## 2. Exact POP inputs and a coefficient variance bound

POP16–19 give constants \(u_0>0\), \(C_B<\infty\), independent of sites and of \(u\in[0,u_0]\), such that
\[
 d(u)\longrightarrow d_B,\qquad
 \mu(u):=ED_x\ \text{is independent of }x,\qquad
 |\mu(u)|\le C_Bu^2,\qquad
 |\operatorname{Cov}(D_x,D_y)|\le\frac{C_Bu}{(1+|x-y|)^2}.
 \tag{APW7}
\]
The proof uses the exact cancellation of the capacity-weighted coefficient
\(b e^{-ub}-f e^{-uf}+d(u)a e^{-ua}=0\), actual ordinary Green equilibrium, finite-block inversion and the fixed Green difference estimate. In particular it is a covariance estimate for the actual correlated obstacle law. Its small-intensity mean bound is also retained; the centered variables below are \(Z_x=D_x-\mu(u)\).

The other POP inputs are its capacity comparison and positive-small-trace lemma. For \(A\in\{Q,B\}\), every \(t\ge1\) satisfies \(ct\le\operatorname{cap}_g(A_t)\le Ct\), and for every fixed \(0<s<2\),
\[
 P\bigl(0<Y_{A_{\delta R}}<(\delta R)^s\bigr)\longrightarrow0,
 \qquad
 P(H_R^A)\ge1-e^{-c\alpha\delta}>0
 \quad\text{for sufficiently large }R.
 \tag{APW8}
\]
The first assertion is POP20 at the single deterministic radius \(\delta R\); the second follows from APW1 and the capacity lower bound. POP's proof of the first assertion uses an actual high-probability ordinary-walk range and exact finite Poisson thinning before its fixed-window limit. It has no Ising variance-amplitude assumption. Only the two deterministic inner windows in APW8 are used here; no random-radius version of that lemma is assumed.

Fix \(R\) large enough that \(u=\alpha/R\le u_0\), and put \(I_R=Q_{TR}\), \(n_R=|I_R|\le C_TR^3\). A lattice shell of integer radius in \([k,k+1)\) contains at most \(C(k+1)^2\) sites. Since \(I_R\) has diameter at most \(C_TR\), APW7 gives
\[
 \sup_{x\in I_R}\sum_{y\in I_R}|E(Z_xZ_y)|
 \le C_Bu(1+TR)\le K_{\alpha,T,B}.
 \tag{APW9}
\]
Consequently, for arbitrary **deterministic real coefficients** \((c_x)_{x\in I_R}\), symmetry and \(2|c_xc_y|\le c_x^2+c_y^2\) give
\[
 \begin{split}
 E\left|\sum_{x\in I_R}c_xZ_x\right|^2
 &\le\sum_{x,y\in I_R}|c_xc_y|\,|E(Z_xZ_y)|\\
 &\le\sum_{x\in I_R}c_x^2\sum_{y\in I_R}|E(Z_xZ_y)|
 \le K_{\alpha,T,B}\sum_{x\in I_R}c_x^2.
 \end{split}
 \tag{APW10}
\]
Thus each deterministic subset \(S\subset I_R\) has
\(E|\sum_{x\in S}Z_x|^2\le K_{\alpha,T,B}|S|\).
No independence, nonnegative covariance or conditional variance inequality is used. In particular APW10 will not be applied by substituting coefficients chosen from the same obstacle; adaptive choices are handled only after the pathwise maximal bounds in the next sections.

For every subset \(S\subset I_R\), the deterministic mean contribution obeys the pointwise bound
\[
 \left|\sum_{x\in S}\mu(u)\right|
 \le C_Bu^2n_R\le C_{\alpha,T,B}R.
 \tag{APW11}
\]
The inequality holds simultaneously for all subsets because its right side is deterministic. An \(L^2\) bound on a maximum of centered sums still requires control of the window family, supplied next.

## 3. A dyadic prefix lemma and the radial maximum

We first prove a finite deterministic-order lemma. Let \(n\ge1\) and let \(W_0,\ldots,W_{n-1}\) be mean-zero real random variables satisfying
\(E|\sum_i c_iW_i|^2\le K\sum_i c_i^2\) for all deterministic real coefficients. Put \(m=\lceil\log_2 n\rceil\), pad the list by zeros to length \(M=2^m\), and index its entries by \(0,\ldots,M-1\). For \(j=0,\ldots,m\), its canonical dyadic intervals of length \(2^j\) are
\[
 I_{j,k}=\{k2^j,\ldots,(k+1)2^j-1\},\qquad
 0\le k<2^{m-j}.
\]
Let \(S_I\) be the sum of the padded entries in \(I\). At every level \(j\), these intervals partition the list, so
\[
 \sum_k E|S_{I_{j,k}}|^2
 \le K\sum_k|I_{j,k}\cap\{0,\ldots,n-1\}|=Kn.
 \tag{APW12}
\]
Zero padding contributes neither variance nor active entries to this sum.

For \(0\le q\le M\), the prefix \(\{0,\ldots,q-1\}\) is a disjoint union of at most \(m+1\) canonical dyadic intervals. To see this, write the integer \(q\) in binary and place its nonzero powers of two successively from left to right, in decreasing order. Each starting index is a sum of larger powers and is therefore divisible by the current block length. There is at most one selected block per length; \(q=0\) uses none. Hence, pathwise, Cauchy–Schwarz gives
\[
 \max_{0\le q\le M}\left|\sum_{i=0}^{q-1}W_i\right|^2
 \le(m+1)\sum_{j=0}^m\sum_k|S_{I_{j,k}}|^2,
\]
where \(W_i=0\) on padding. Summing APW12 proves the complete maximal lemma
\[
 E\max_{0\le q\le n}\left|\sum_{i=0}^{q-1}W_i\right|^2
 \le Kn(m+1)^2.
 \tag{APW13}
\]

Apply this to \(Z_x\), \(x\in I_R\), with APW10. For the cube family, order the sites first by \(|x|_\infty\), then by a fixed lexicographic tie breaker. Every \(Q_t\), \(0\le t\le TR\), is a prefix ending after all ties at its boundary. For the ball family, use the separate deterministic order first by \(|x|_2^2\), then the same tie breaker. Every \(B_t\) in that radius range is a prefix in this second order; sites of \(I_R\) lying outside \(B_{TR}\) only extend the unused tail of that order. Each order uses exactly the same variables and bound APW10; no independence between the two maxima is needed.

Taking the sum of the two APW13 bounds, and then adding the uniform mean estimate APW11 with \((v+w)^2\le2v^2+2w^2\), gives
\[
 \boxed{\quad
 E\left[\left(\max_{A\in\{Q,B\}}\sup_{0\le t\le TR}|D_{A_t}|\right)^2\right]
 \le C_{\alpha,T,B}\bigl[R^3\log^2(2+R)+R^2\bigr].\quad}
 \tag{APW14}
\]
Here \(m+1\le C_T\log(2+R)\), because \(n_R\le C_TR^3\). The square in APW14 is inside the expectation: it is the second moment of the displayed samplewise maximum. Although the radius parameter is real, it produces finitely many distinct lattice subsets of \(I_R\), so this supremum is an ordinary measurable finite maximum.

## 4. All axis-aligned rectangles: a three-coordinate dyadic maximum

Put \(q_R=\lfloor TR\rfloor\), \(L_R=2q_R+1\), and \(m_R=\lceil\log_2 L_R\rceil\). Translate each coordinate of \(I_R\) by \(q_R\), so its active coordinate cube is \(\{0,\ldots,L_R-1\}^3\). Enlarge this to \(\{0,\ldots,2^{m_R}-1\}^3\), assigning the value zero to every additional site. Denote these padded **centered** variables by \(\widetilde Z\); their values on active sites are the original \(Z_x\). The padding has mean zero and is not assigned the original nonzero mean \(\mu(u)\).

We need the interval decomposition for general endpoints. In \(\{0,\ldots,2^{m_R}-1\}\), any nonempty integer interval \(I\) is the disjoint union of its maximal contained canonical dyadic intervals. They cover \(I\) because each singleton may be enlarged until maximal; they are disjoint because two canonical dyadic intervals are either disjoint or one contains the other. There are at most two maximal intervals at each length. Indeed, except for the whole coordinate interval, the parent of a maximal contained interval is not contained in \(I\), and must cross its left or right endpoint. At a fixed parent length at most one parent can cross each endpoint. Each such parent has at most one child contained in \(I\), since two contained children would make the parent contained. Thus \(I\) uses at most \(2(m_R+1)\) blocks.

A lattice rectangle \(J\subset I_R\), after the translation, is a product of three such integer intervals. Taking products of their disjoint decompositions represents \(J\) as a disjoint union of at most
\(8(m_R+1)^3\) canonical dyadic rectangles. Let \(S_D=\sum_{z\in D}\widetilde Z_z\) for a canonical dyadic rectangle \(D\) in the padded cube. At each triple of coordinate levels \((j_1,j_2,j_3)\), these rectangles partition the padded cube. APW10 therefore yields
\[
 \sum_{D\text{ at levels }(j_1,j_2,j_3)}E|S_D|^2
 \le K_{\alpha,T,B}\sum_D|D\cap\text{active cube}|
 =K_{\alpha,T,B}n_R.
 \tag{APW15}
\]
This uses deterministic indicator coefficients on the original active sites, and remains valid when a padded block meets the active boundary.

For every rectangle \(J\subset I_R\), its disjoint decomposition and Cauchy–Schwarz give, pathwise,
\[
 \left|\sum_{x\in J}Z_x\right|^2
 \le8(m_R+1)^3\sum_{D\text{ in its decomposition}}|S_D|^2
 \le8(m_R+1)^3\sum_{D\text{ canonical}}|S_D|^2.
\]
The right side is common to all rectangles. There are \((m_R+1)^3\) triples of levels; take the maximum on the left, then expectations and APW15, to obtain
\[
 E\max_{J\subset I_R\,\text{rectangle}}
 \left|\sum_{x\in J}Z_x\right|^2
 \le8K_{\alpha,T,B}n_R(m_R+1)^6.
 \tag{APW16}
\]
The empty rectangle may be included with sum zero. Degenerate nonempty intervals of length one are covered by the same construction, including \(m_R=0\).

Using \(n_R\le C_TR^3\), \(m_R+1\le C_T\log(2+R)\), and the deterministic mean bound APW11 proves
\[
 \boxed{\quad
 E\left[\left(\max_{J\subset I_R\,\text{rectangle}}|D_J|\right)^2\right]
 \le C_{\alpha,T,B}\bigl[R^3\log^6(2+R)+R^2\bigr].\quad}
 \tag{APW17}
\]
Again this is the second moment of the samplewise maximum, with the square inside the expectation. The maximum in particular controls the restricted family \(\mathcal J_R\). The coefficient bound for each subset in Section 2 has been converted into a maximal estimate only for the geometrically specified rectangle family, not for all subsets of \(I_R\).

## 5. Division by one already-hit deterministic inner window

The same argument treats the following four precise choices. In the table, \(\mathcal W_R\) is the family whose ratios are maximized, \(K_R\) is its deterministic inner window, \(H_R(K)=\{Y_{K_R}>0\}\), and \(\lambda\) is the logarithmic power in the applicable maximal estimate.

| Window family \(\mathcal W_R\) | Inner window \(K_R\) | Conditioning event | \(\lambda\) |
|---|---|---|---|
| All \(J\in\mathcal J_R\) | \(Q_{\delta R}\) | \(H_R^Q\) | 6 |
| \(Q_t\), \(\delta R\le t\le TR\) | \(Q_{\delta R}\) | \(H_R^Q\) | 2 |
| \(B_t\), \(\delta R\le t\le TR\) | \(B_{\delta R}\) | \(H_R^B\) | 2 |
| Both \(Q_t\) and \(B_t\), \(\delta R\le t\le TR\) | \(B_{\delta R}\) | \(H_R^B\) | 2 |

Every member of the stated family contains its listed \(K_R\). Fix \(3/2<s<2\), put \(v_R=(\delta R)^s\), and abbreviate
\[
 \beta_R(K,s)=P(0<Y_{K_R}<v_R)\longrightarrow0,
 \qquad
 M_R(\mathcal W)=\max_{J\in\mathcal W_R}|D_J|.
\]
The maximum notation also includes the finite set of distinct real-radius windows in the table. On \(H_R(K)\setminus\{0<Y_{K_R}<v_R\}\), every admitted window has
\(Y_J\ge Y_{K_R}\ge v_R\).
For a fixed \(h>0\), take \(R\) large enough that \(|d(\alpha/R)-d_B|\le h/2\). If in addition \(M_R(\mathcal W)\le hv_R/2\), then simultaneously for every \(J\in\mathcal W_R\),
\[
 \left|\frac{X_J^B}{Y_J}-d_B\right|
 \le |d(\alpha/R)-d_B|+\frac{|D_J|}{Y_J}\le h.
\]
Thus the second-moment Markov inequality and APW14 or APW17 give
\[
 \begin{split}
 &P\left(H_R(K),\max_{J\in\mathcal W_R}
       \left|X_J^B/Y_J-d_B\right|>h\right)\\
 &\quad\le\beta_R(K,s)+P(M_R(\mathcal W)>hv_R/2)\\
 &\quad\le\beta_R(K,s)
   +C_{\alpha,\delta,T,B,h,s}\left[
       R^{3-2s}\log^\lambda(2+R)+R^{2-2s}\right]
   \longrightarrow0.
 \end{split}
 \tag{APW18}
\]
The strict inequality \(s>3/2\) makes both powers vanish even after the displayed logarithms. No independence between the inner-hit event and the maximal error is used: the latter probability was bounded unconditionally.

By APW8, \(P(H_R(K))\ge1-e^{-c\alpha\delta}>0\), uniformly for all sufficiently large real \(R\). Dividing APW18 by this lower bound proves APW5, APW6 and the two single-family variants in the table. Only the positive-small-trace event of the preselected deterministic inner window is estimated; no random choice of its radius is inserted into POP20. The proof works for every sufficiently large real \(R\), so the conclusions are not restricted to integer scales or to a subsequence.

## 6. Measurable choices, finite pattern families and simultaneous growth

For each fixed \(R\), every \(D_J\) used above is a function of the finite obstacle record on
\(I_R\cup(I_R+B)\), where \(I_R+B=\{x+y:x\in I_R,y\in B\}\).
The rectangle family is finite. A radial family produces a new lattice subset only when a radius crosses the norm of one of the finitely many sites in \(I_R\). Consequently all maxima in APW5–18 are measurable functions of this finite record. No measurable-selection theorem for an uncountable geometric family is needed.

Let \(\mathsf J_R\) be any obstacle-measurable choice taking values in one of the families \(\mathcal W_R\) in Section 5, on its corresponding event \(H_R(K)\). A choice specified only on that event may be completed by any fixed admitted window outside it. The rule may depend on the whole obstacle set; it need not use only the finite record determining the common maximum. Pointwise on \(H_R(K)\),
\[
 \left\{\left|X_{\mathsf J_R}^B/Y_{\mathsf J_R}-d_B\right|>h\right\}
 \subset
 \left\{\max_{J\in\mathcal W_R}|X_J^B/Y_J-d_B|>h\right\}.
\]
In particular the conclusion is uniform over all such measurable rules:
\[
 \sup_{\mathsf J_R}
 P\left(\left|X_{\mathsf J_R}^B/Y_{\mathsf J_R}-d_B\right|>h
       \ \middle|\ H_R(K)\right)\longrightarrow0.
 \tag{APW19}
\]
For the joint radial family, the rule may choose both the window type and its real radius from the obstacle, but it retains the common inner-ball conditioning. Admissibility is required on the conditioned event; it is not replaced by an unstated high-probability containment assumption. There is no independence condition or optional-stopping argument, and no common coupling of the rules at different scales is required.

A fixed nonempty finite collection \(\mathcal F\) of patterns satisfying APW2 may be handled simultaneously. Apply APW18 to each \(B\in\mathcal F\) and take the finite union bound, using the same \(Y\), inner window and conditioning event. This gives
\[
 P\left(\max_{B\in\mathcal F}\max_{J\in\mathcal W_R}
       |X_J^B/Y_J-d_B|>h\ \middle|\ H_R(K)\right)\longrightarrow0.
 \tag{APW20}
\]
The constants may depend on the entire fixed family. It also permits choosing a pattern and an admitted window jointly from the obstacle, with target coefficient \(d_{B_R}\) for the chosen pattern. This is not a uniform assertion for a growing pattern or growing family.

For growth, fix \(0<r<2\) and a constant \(c_0>0\), and choose
\(\max\{r,3/2\}<s<2\).
Outside the small inner-trace event in APW8 and the common ratio-error event with \(h=d_B/2\), all admitted windows obey
\[
 X_J^B\ge\tfrac12d_B Y_J
 \ge\tfrac12d_B(\delta R)^s\ge c_0R^r
\]
for sufficiently large \(R\). Therefore
\[
 P\left(\min_{J\in\mathcal W_R}X_J^B<c_0R^r
        \ \middle|\ H_R(K)\right)\longrightarrow0.
 \tag{APW21}
\]
For a fixed finite pattern family, replace \(d_B\) by its positive minimum over the family and use APW20 to obtain the same bound simultaneously for all its patterns. For radial windows, choosing \(c_0\ge T^r\) also gives \(X_{A_t}^B\ge t^r\) simultaneously throughout \([\delta R,TR]\), with conditional probability tending to one.

## 7. Actual mixed plaquettes for the adaptive deletion set

Take \(B_{\rm mix}=\{e_1,e_1+e_2\}\). Its strict increment is established in POP32–33: with \(k_1=g(e_1)\), \(k_d=g(e_1+e_2)\),
\[
 h_{B_{\rm mix}}(0)=\frac{k_1+k_d}{\gamma+k_1}<1,\qquad
 \kappa_{B_{\rm mix}}=
 \frac{(1-h_{B_{\rm mix}}(0))^2}
 {\gamma-v^{\mathsf T}g_{B_{\rm mix}}^{-1}v}>0,
 \quad v=(k_1,k_d)^{\mathsf T}.
 \tag{APW22}
\]
Here the denominator is the positive Schur complement of the actual Green matrix, and \(k_d<\gamma\) follows from its strict positive definiteness on \(\{0,e_1+e_2\}\). Put \(d_{\rm mix}=\gamma\kappa_{B_{\rm mix}}>0\).

For any finite \(J\), let \(O_J=\mathcal O^{\alpha/R}\cap J\), let \(K(O_J)\) be all original nearest-neighbor bonds incident to \(O_J\), and let \(H(O_J)\) be the remaining bonds. Following POP's all-orientation definition, \(M(O_J)\) counts all elementary plaquettes in \(\mathbb Z^3\) that contain at least one \(K(O_J)\)-edge and at least one \(H(O_J)\)-edge. This is a finite count, and plaquettes need not be wholly contained in \(J\).

For every realization and every \(x\in J\) with \(X_x^{B_{\rm mix}}=1\), consider
\(P_x=\{x,x+e_1,x+e_1+e_2,x+e_2\}\).
Its edge \(\{x,x+e_1\}\) belongs to \(K(O_J)\), while \(\{x+e_1,x+e_1+e_2\}\) belongs to \(H(O_J)\), because both its endpoints are globally vacant. Thus truncation to \(J\) cannot delete that prescribed retained edge. Different anchors give different plaquettes, since \(x\) is the unique plaquette vertex minimal in its first and second coordinates. It follows, simultaneously for every finite \(J\), that
\[
 X_J^{B_{\rm mix}}\le M(O_J).
 \tag{APW23}
\]
This pointwise comparison also holds when \(J\) is chosen from the same obstacle.

Use the appropriate family and conditioning event from Section 5. For every \(0<h<d_{\rm mix}\), \(0<r<2\) and \(c_0>0\), APW18, APW21 and APW23 imply
\[
 \begin{split}
 P\left(\min_{J\in\mathcal W_R}\frac{M(O_J)}{Y_J}<d_{\rm mix}-h
       \ \middle|\ H_R(K)\right)&\longrightarrow0,\\
 P\left(\min_{J\in\mathcal W_R}M(O_J)<c_0R^r
       \ \middle|\ H_R(K)\right)&\longrightarrow0.
 \end{split}
 \tag{APW24}
\]
Every measurable admitted-window rule inherits these bounds from the same simultaneous event. This proves only a lower bound for the ratio \(M(O_J)/Y_J\), not convergence of that ratio to \(d_{\rm mix}\), and uses no monotonicity of \(M(O_J)\) under changes of the deletion set.

## 8. Unconditioned discrepancy with the fixed coefficient

The maximal bounds also give a comparison at the \(R^2\) count normalization without conditioning on a hit. Replacing \(d(u)\) by its limit requires an actual second-moment bound for the total occupied count, which we prove first.

For \(z\ne0\), POP's actual Green equilibrium formula applied to
\(\begin{pmatrix}\gamma&g(z)\\g(z)&\gamma\end{pmatrix}\)
gives \(c_{\{0,z\}}=2/(\gamma+g(z))\). Occupied-singleton covariance equals vacant-singleton covariance. Consequently APW1 gives the exact expression
\[
 \begin{split}
 \operatorname{Cov}(Y_0,Y_z)
 &=e^{-u c_{\{0,z\}}}-e^{-2ua}\\
 &=e^{-2ua}\left[
       \exp\left(\frac{2u g(z)}{\gamma(\gamma+g(z))}\right)-1\right].
 \end{split}
 \tag{APW25}
\]
The exponent's coefficient is nonnegative, bounded and at most \(C g(z)\). POP8 gives \(g(z)\le C/(1+|z|)\); hence \(e^v-1\le ve^v\) proves \(0\le\operatorname{Cov}(Y_0,Y_z)\le Cu/(1+|z|)\) uniformly for \(u\le u_0\). At \(z=0\), the same bound follows from \(\operatorname{Var}(Y_0)\le EY_0=1-e^{-ua}\le ua\).

Shell counting now gives \(\sup_{x\in I_R}\sum_{y\in I_R}(1+|x-y|)^{-1}\le C_TR^2\). Also \(EY_{I_R}=n_R(1-e^{-ua})\le ua n_R\). Therefore
\[
 \begin{split}
 E Y_{I_R}^2
 &=(EY_{I_R})^2+\sum_{x,y\in I_R}\operatorname{Cov}(Y_x,Y_y)\\
 &\le C\bigl[u^2n_R^2+u n_R R^2\bigr]
 \le C_{\alpha,T}R^4,
 \qquad u=\alpha/R.
 \end{split}
 \tag{APW26}
\]
This calculation uses the actual pair-avoidance law and includes its correlations.

The quotient defining \(d(u)\) in APW3 is continuously differentiable on a fixed interval \([0,u_0]\), with its denominator bounded away from zero. Its derivative is bounded there, and \(d(0)=d_B\), so \(|d(u)-d_B|\le C_Bu\). For every finite \(J\subset I_R\),
\[
 X_J^B-d_BY_J=D_J+[d(u)-d_B]Y_J,
 \qquad 0\le Y_J\le Y_{I_R}.
\]
Let \(\mathcal V_R^\square\) be all lattice rectangles inside \(I_R\), and let \(\mathcal V_R^\circ=\{Q_t,B_t:0\le t\le TR\}\) denote the finite set of distinct radial windows. Set \(\lambda_\square=6\), \(\lambda_\circ=2\). Taking the maximum in the preceding identity, squaring, and using APW14 or APW17 together with APW26 proves
\[
 \boxed{\quad
 E\left[\left(\max_{J\in\mathcal V_R^\star}
             |X_J^B-d_BY_J|\right)^2\right]
 \le C_{\alpha,T,B}\bigl[R^3\log^{\lambda_\star}(2+R)+R^2\bigr],
 \qquad\star\in\{\square,\circ\}.\quad}
 \tag{APW27}
\]
Indeed the correction's second moment is at most \(C_Bu^2 E Y_{I_R}^2\le C_{\alpha,T,B}R^2\). Dividing APW27 by \(R^4\) gives
\[
 \boxed{\quad
 R^{-2}\max_{J\in\mathcal V_R^\star}|X_J^B-d_BY_J|
 \longrightarrow0\quad\text{in }L^2,
 \qquad R\to\infty\text{ through all real values}.\quad}
 \tag{APW28}
\]
The squared \(L^2\) error is at most \(C[R^{-1}\log^{\lambda_\star}(2+R)+R^{-2}]\). Every measurable choice in these full geometric classes inherits this unconditioned bound, even when it does not contain a fixed inner window. A fixed finite pattern family is handled by summing the respective maximal second moments. Thus the normalized protected counting measure and \(d_B\) times the normalized occupied counting measure have vanishing discrepancy on the stated geometric classes. No limit law for either counting measure, or total-variation comparison over arbitrary subsets, is asserted.

## 9. What the adaptive statement does and does not establish

The new step beyond POP's deterministic-window probability statements is a single event controlling every admitted window in a sample. The dyadic decompositions pay for that samplewise maximum, and the already-hit deterministic inner window gives a lower bound on every denominator at once. The error probabilities in APW18 have an explicit polynomial-logarithmic maximal-error term plus the inner positive-small-trace term \(\beta_R(K,s)\); no polynomial decay rate for that latter term is asserted.

The geometric and conditioning restrictions remain part of the ratio and growth assertions. Their rectangles are axis-aligned, lie in \(Q_{TR}\), and contain the designated inner cube. Real-valued choices of their faces give the same lattice rectangles after taking integer endpoints. Their radial windows are centered at the fixed origin and use the listed deterministic inner hit. Section 8 removes the core requirement only for its normalized discrepancy before division. The coefficient estimate APW10 for each deterministic subset supplies no conclusion about a samplewise maximum over arbitrary subsets. Nor is the event \(H_R(K)\) in the ratio theorem replaced by the selected window's merely being nonempty. A first-hit radius selected from a family whose prescribed inner window was unhit is outside that conditioning.

All conclusions concern the ordinary obstacle marginal and its local geometry. No Ising source, current, original vacuum, fresh FK or deleted-domain law is changed. No retained covariance-loss upper bound, Gaussian-normalized response floor, macroscopic Ising response, native capacity amplitude or original scaling-limit claim follows from the adaptive local count. The original fixed-pure-power, all-real-mesh non-subsequence field and Schwartz-moment limit, non-Gaussianity, complete scalar OS including clustering, smooth separated correlators and full finite-image Möbius/SCT covariance remain **OPEN**.

## 10. Fixed source identities, actual reads and formation roles

The direct mathematical dependency is the exact POP35 proof snapshot specified below. Its proof, hypotheses and normalization are used. Its sole independent review and complete author reception are recorded separately from the mathematical formation and prospective independent review of this new manuscript.

| Source | Exact complete identity | This author's actual reading and adopted scope |
|---|---|---|
| [POP35](protected-obstacle-patterns.md), initial review-candidate snapshot | 32,480 bytes / 417 LF; blob `5d15c7e849f7b81e7a7d6b2fb128aeb8924d2205`; SHA256 `0bd9c05e14e01092cbea1f048bf1af49cb86789527fca50774e92e39fc4635ac`. | This author actually read all LF1–417 of this exact final snapshot during its formation readback, completed by 2026-10-12 20:50:53 UTC. For B36, the identity was checked unchanged and all 417 LF were freshly read in untruncated ranges: LF1–53, LF127–392, LF402–417, followed by LF54–126 and LF393–401. Adopted: ordinary law and pattern definition; the exact centered covariance and mean bounds; Green estimates and actual inverse-capacity formula; fixed-inner-window positive-small-trace estimate and capacity lower bound; strict mixed pattern; global-vacancy injection into mixed plaquettes. This is an actual complete fresh reading of the fixed POP35 snapshot, not a new audit of its ancestral sources. |
| Root formation checkpoint `batch36-root-formation.md`, preserved in task scratch | 5,886 bytes / 59 LF; blob `5845a1720a026f5de1c89997978d7859707480c9`; SHA256 `7e7f3d6fe28926ac1b20909520183345bb9bb6b4dfd1c895b2bf475dae6cf161`. | All LF1–59 actually read on B36 intake. This is `/root`'s mathematical formation checkpoint, not a reviewed source. It supplied the coefficient variance route, dyadic maximal strategy, rectangle and radial logarithmic powers, fixed-inner-hit ratio mechanism and adaptive-window scope. Subsequent root formation messages checked the distinct inner-cube and common inner-ball events, pathwise admissibility and finite-family measurability, and supplied the unconditioned fixed-coefficient discrepancy route with the needed occupied-count second moment. |

The final [B35 sole independent review](../msg/batch35-protected-obstacle-patterns-review.md) is **30,504 bytes / 180 LF**, blob `6aebe175b4e3668bd0df921ac0ba1e7bedc398b4`, SHA256 `cbf7e9ad385447860760cded2fd6f432c615c4d1eb0a2395aade5b370d6c4d53`. Its scratch handoff `batch35-pop-review-handoff.json` is **11,013 bytes / 293 LF**, blob `056ab98643f7ea4a93d11dd95d5e2820c9fc3ac0`, SHA256 `46df1235c2dcfc610ed82a55750f89271f45d182ffebcba1f2b967d981e3d0c2`. This author freshly checked both complete identities and actually read **all review LF1–180, Sections 1–12, and all handoff LF1–293**, in complete untruncated displays. Reading and assessment were completed before the actual clock **2026-10-12 21:13:49 UTC**. The complete scoped PASS with zero mandatory mathematical R1 was accepted, including the actual-law, strict-increment, limit-order, deterministic-supremum and local-only boundaries. Root separately reported its complete reception at **21:11:33 UTC**. These receptions add zero independent votes, and they do not turn the B35 deterministic-window conclusion into the adaptive theorem proved here.

The underlying RWM32 ordinary range proof is reconstructed in POP35 and was previously fully read by this author during B35. The NCO ordinary construction and MCD geometric definition are used here through the exact POP35 snapshot, with no fresh B36 primary-paper or ancestral-proof audit claimed. This source chain adds no Ising amplitude assumption. No B35 mathematical or status text is modified by this continuation.

Both `/root` and `/root/protected_patterns_continuation` contributed to B36 formation. Root supplied the routes recorded above. The continuation author supplied the complete interval-cover and prefix proofs, explicit padding and partition accounting, rigorous placement of the maxima and squares, the four conditioning variants, measurable-rule and finite-pattern corollaries, simultaneous growth and mixed-plaquette integration, the exact singleton-pair covariance and full second-moment calculation for the unconditioned discrepancy, and this completed text. These are formation roles; neither is an independent reviewer. No formation or proof material was sent by this author to root's designated prospective noncontributor reviewer.

The sole complete noncontributor B36 independent review is by **/root/native_response_continuation**, with **scoped PASS and zero mathematical R1**. Root actually received all review LF1–201 and handoff LF1–251 by **21:35:55 UTC**; the active author **/root/protected_patterns_continuation** actually received those same complete artifacts by **21:36:00 UTC**. Both accepted the entire stated scope; their receptions add zero votes. The historical source table and initial freeze retain their actual checkpoint identities. POP35 is now pinned at **9ddfb129d5ff93f3c217e2757c9c1e8d7ab7ea83**: canonical main **33,141 bytes / 417 LF**, blob **1749623bf86b0bf5f66ba081333f0117eec577f5**, SHA256 **2a5c1399373ed7aada9fe7c810b407c413bd1893074d273bd15b3441d9209567**. Its only changes from the cited reviewed snapshot are status LF3/417, exactly reversible with zero mathematical edits. The actual publication receipt and complete source-status mapping were received by the active author; root performed the recorded remote publication verification. This paragraph and B36’s opening status are B36’s only post-review main changes; all reviewed mathematics remains byte-identical. Earlier source reviews, source authorship, formation cross-checks and author readbacks add zero B36 votes. No other-unit or shared repository file is modified. No numerical experiment, mathematical enumeration, symbolic checker or proof-assistant verification supplies evidence. Exact initial-freeze, review, source-publication and complete reception records remain in the source ledger. B36 publication/readback remains pending; the original target remains **OPEN**.
