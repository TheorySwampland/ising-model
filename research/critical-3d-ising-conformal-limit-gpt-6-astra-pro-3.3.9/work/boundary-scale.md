# A boundary scale from variance and a finite FK coloring

Ising 3.3.9, batch 3. Date: 2026-10-09, Asia/Shanghai. Read-only remote intake: dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef. The [complete problem](../input/problem.md) remains the target. This note proves a scale-controlled approximation of each original positive smooth probe by a finite free box. It does not establish a positive fourth amplitude for the finite probes or solve the full scaling-limit problem.

The route is different from the maximal plus-boundary budget in [wired-response.md](wired-response.md). It controls the actual lost variance and uses a coupling of the zero-field free source laws. No bound on the squared plus-boundary magnetization is assumed or concluded.

## 1. Main result

Fix a nonzero nonnegative \(f\in C_c^\infty(\mathbb R^3)\). Choose \(s\ge1\) with \(\operatorname{supp}f\subset[-s,s]^3\). For every sufficiently large real \(N\), put
\[
w_N(x)=f(x/N),\qquad
M_N=\sum_xw_N(x)\sigma_x,\qquad
V_N=E_{\mu_c}M_N^2,
\tag{BS1}
\]
where \(\mu_c=\mu_{\beta_c}^{\mathrm f}\) is precisely the infinite free state prescribed in the problem. Let \(R\) be an integer large enough that \(\Lambda_R\) contains the entire source, and let
\[
M_{N,R}^{\mathrm f}\ \text{have its finite free law on }\Lambda_R,\qquad
v_{N,R}=E(M_{N,R}^{\mathrm f})^2.
\]
There are constants \(C_f,L_f,N_f<\infty\) such that, for every real \(N\ge N_f\) and every integer \(R\ge L_fN\),
\[
\boxed{
0\le\delta_{N,R}:=\frac{V_N-v_{N,R}}{V_N}
\le C_f\frac NR.
}
\tag{BS2}
\]
All constants refer to the unchanged nearest-neighbor critical model and the fixed probe. Their numerical values are not computed here. No critical exponent is assumed.

There exists a coupling of
\[
X_N=M_N/\sqrt{V_N},\qquad
Y_{N,R}=M_{N,R}^{\mathrm f}/\sqrt{v_{N,R}}
\]
such that
\[
\boxed{
E(X_N-Y_{N,R})^2
\le 2\left(1-\sqrt{\frac{v_{N,R}}{V_N}}\right)
\le2\delta_{N,R}.
}
\tag{BS3}
\]
Consequently, their quadratic Wasserstein distance is \(O_f((N/R)^{1/2})\). Their fourth deficits satisfy
\[
\boxed{
\left|
3-EX_N^4-\left(3-EY_{N,R}^4\right)
\right|
\le4\sqrt{30\,\delta_{N,R}}.
}
\tag{BS4}
\]
For every complex \(z\),
\[
\boxed{
\left|E e^{zX_N}-E e^{zY_{N,R}}\right|
\le |z|\sqrt{2\delta_{N,R}}\,
e^{(\operatorname{Re}z)^2}.
}
\tag{BS5}
\]
In particular, the imaginary-field comparison is
\[
\left|E e^{itX_N}-E e^{itY_{N,R}}\right|
\le |t|\sqrt{2C_fN/R}.
\tag{BS6}
\]
This is a quantitative comparison of the original and finite free source laws at a physical radius ratio. It improves the scale interface; it does not provide the missing finite free nonlinear response.

The scalar martingale refinement in Section 5 improves the imaginary-field error to \(t^2\delta_{N,R}\), and the fourth-deficit error to
\[
|K_N-K_{N,R}^{\mathrm f}|
\le\min\{2,\Psi(\delta_{N,R})\},\qquad
\Psi(\delta)=12\delta[1+\log(2/\delta)],\quad\Psi(0)=0.
\tag{BS6a}
\]
Thus at \(R=\lceil LN\rceil\) the fourth error is \(O_f((1+\log L)/L)\). This refinement uses the same zero-field model and does not invoke cumulant monotonicity.

The proof has three inputs: a finite FK coloring construction proved below, the reflected-image covariance estimate of Camia--Jiang--Newman, and the all-scale susceptibility comparison of Aizenman--Duminil-Copin. The covariance and coloring steps are zero-field statements.

## 2. A finite coloring coupling controlled by a variance difference

Consider a finite vertex set \(H\), two sets of pair couplings \(0\le J^-_e\le J^+_e<\infty\), and zero magnetic field in both systems. Fix nonnegative weights \(w_x\), not all zero. Write \(M_-\), \(M_+\) for the two source magnetizations and \(v_-=EM_-^2\), \(v_+=EM_+^2\).

**Finite coupling lemma.** There is a coupling of the two Ising source laws such that
\[
E(M_+-M_-)^2\le v_+-v_-,
\qquad
E(M_+M_-)\ge v_-.
\tag{BS7}
\]
The right side is nonnegative. The coupling is chosen for the specified source; no single coupling is asserted to optimize every probe simultaneously.

### FK graph coupling

Use the free FK representation with \(q=2\) and \(p_e^\pm=1-e^{-2J_e^\pm}\). Its edge configurations can be coupled with \(\omega_-\le\omega_+\) coordinatewise. For completeness, the single-edge conditional open probability is \(p_e\) if the endpoints are already connected without that edge, and \(p_e/[p_e+2(1-p_e)]\) otherwise. Both are increasing in \(p_e\), and the first is at least the second. A coupled random-scan heat bath with shared uniform variables therefore preserves the edge order. On this finite state space, stationary limits give the required monotone coupling; edges with \(p_e=0\) remain deterministically closed.

Every small cluster of \(\omega_-\) lies in one large cluster of \(\omega_+\). Conditional on both graph configurations, color the small clusters by independent fair signs. For each large cluster \(C\), let its contained small clusters have source masses
\[
a_1,\ldots,a_k\ge0,\qquad A_C=\sum_{i=1}^k a_i.
\]
Choose an index \(i_*(C)\) of maximal \(a_i\), resolving a tie by a fixed ordering of vertices, and give \(C\) the sign of that small cluster.

Small-cluster colors are independent fair signs conditional on the small graph. Conditional on both graphs, the signs selected for distinct large clusters come from distinct small clusters, hence are independent and fair. They therefore also have the correct law conditional on the large graph. These are exactly the two Edwards--Sokal Ising marginals. Zero-mass small clusters and large clusters cause no difficulty; the tie rule still selects a cluster, and the zero-mass contribution to the magnetization vanishes.

The contribution of \(C\) to the conditional cross moment is
\[
E\left[
\left(A_C\tau_{i_*(C)}\right)
\left(\sum_i a_i\tau_i\right)\ \bigg|\ \omega_-,\omega_+
\right]
=A_C\max_i a_i.
\]
Equivalently, if \(M_{+,C}=A_C\tau_{i_*(C)}\) and \(M_{-,C}=\sum_i a_i\tau_i\), then
\[
E[M_{+,C}M_{-,C}\mid\omega_-,\omega_+]
=A_C\max_i a_i\ge\sum_i a_i^2.
\tag{BS8}
\]
The last inequality uses \(a_i\ge0\). Cross terms from distinct large clusters vanish. Moreover,
\[
\begin{aligned}
E[(M_{+,C}-M_{-,C})^2\mid\omega_-,\omega_+]
&=A_C^2+\sum_i a_i^2-2A_C\max_i a_i\\
&\le A_C^2-\sum_i a_i^2.
\end{aligned}
\tag{BS9}
\]
After summing over large clusters and averaging the FK coupling, the conditional sums \( \sum_C A_C^2\) and \(\sum_{C,i}a_i^2\) have expectations \(v_+\) and \(v_-\), respectively. This proves BS7.

An alternative way to see the correct Ising marginals is to expand each finite edge Boltzmann factor as
\[
e^{J_e\sigma_x\sigma_y}
=e^{-J_e}\left[1+(e^{2J_e}-1)\mathbf1_{\{\sigma_x=\sigma_y\}}\right].
\]
Summing compatible spin assignments gives one factor \(2\) per free cluster, and conditional cluster colors are independent fair signs. Thus the construction does not use a magnetic boundary condition or an independent sign after a source tilt.

### Normalization and the infinite free state

For \(0<v_-\le v_+\), the same coupling gives
\[
\begin{aligned}
E\left(\frac{M_+}{\sqrt{v_+}}
       -\frac{M_-}{\sqrt{v_-}}\right)^2
&=2-\frac{2E(M_+M_-)}{\sqrt{v_+v_-}}\\
&\le2\left(1-\sqrt{\frac{v_-}{v_+}}\right).
\end{aligned}
\tag{BS10}
\]

To compare a finite source-enclosing \(A\) with the prescribed original state, first put both models on a finite outer free box \(H\). In the smaller model retain only the original edges internal to \(A\); the other vertices are isolated, with source weight zero. In the larger model restore the actual edges of \(H\). Apply BS7--BS10. Then keep \(A,w\) fixed and let \(H\) increase to the lattice.

The source takes values in a fixed finite set, so the finite joint source laws have a convergent subsequence. Its marginals are the finite free law on \(A\) and the prescribed infinite free source law. Every moment in BS7 and BS10 passes to this limit. No infinite FK coupling, uniform-volume convergence rate, or interchange with the varying source scale is required. This proves BS3 once BS2 is established.

The assumption \(w\ge0\) is essential to this proof: signed cluster masses can cancel in \(A_C\), and BS8 can fail. The result is sufficient for the non-Gaussian positive-probe route, but is not a claim about all signed Schwartz probes.

## 3. The reflected-image covariance estimate

Let \(G(x-y)=E_{\mu_c}\sigma_x\sigma_y\). For the integer cube \(A=\Lambda_R\), let \(y^{i,+}\) and \(y^{i,-}\) be the reflections of \(y\) across the planes \(x_i=R\) and \(x_i=-R\), respectively:
\[
(y^{i,\pm})_i=\pm2R-y_i,\qquad
(y^{i,\pm})_j=y_j\quad(j\ne i).
\]
Camia--Jiang--Newman, [arXiv:2011.02814v2](https://arxiv.org/pdf/2011.02814v2), equation (58), gives
\[
\boxed{
0\le G(x-y)-G_A^{\mathrm f}(x,y)
\le\sum_{i=1}^3\sum_{\epsilon\in\{+,-\}}
G(x-y^{i,\epsilon}),\qquad x,y\in A.
}
\tag{BS11}
\]
For \(x=y\), the left side is zero and the bound is automatic. If either endpoint is on a face of \(A\), that face's image term equals \(G(x-y)\): this is immediate if \(y\) is on the face, and follows by a coordinate reflection if \(x\) is on the face. The bound is again automatic. Thus the proof below treats distinct strictly interior endpoints, for which every reflected endpoint is outside \(A\). The statement on distinct sites is proved before that paper uses its high-dimensional power-law hypothesis in equation (59). Propositions 1 and 2 and the argument through (58) are dimension independent, and apply to the present nearest-neighbor model in \(d=3\). Neither its high-dimensional Theorem 1 conclusion nor a mean-field two-point lower bound is being imported.

The complete relevant proof was read. The next paragraphs give the argument with the event enlargements explicit, because literal equalities in the original displays (43) and (45) can overstate what is required.

### Current decomposition with a first boundary hit

In a finite outer free graph \(H\), restricted-current switching gives
\[
G_H(x,y)-G_A(x,y)
=G_H(x,y)\,
\mathbf P^{xy,\varnothing}_{H,A}
\bigl(x\not\leftrightarrow y\text{ in }A\bigr).
\tag{BS12}
\]
The first current has sources \(\{x,y\}\); the second is sourceless and restricted to \(A\). If the union has no \(x\)-to-\(y\) path in \(A\), the first current has no such path either. Consequently its deterministic odd-current backbone from \(x\) to \(y\) must hit the inner vertex boundary of \(A\). With \(\rho_H(\omega)\) denoting the unnormalized backbone weight, this proves
\[
G_H(x,y)-G_A(x,y)
\le\sum_{\substack{\omega:x\to y\\
                    \omega\text{ hits }\partial A}}\rho_H(\omega).
\tag{BS13}
\]
Hitting the boundary is the chosen upper event, rather than an asserted equivalence between current connectivity and one selected path leaving the box.

Split each path in BS13 at its first visit \(u\) to \(\partial A\). Its prefix \(\eta:x\to u\) has not met \(y\), is consistent in the fixed oriented-edge ordering, and cancels a finite set \(\widetilde\eta\) of edges contained in \(A\). The containment holds because every vertex of the prefix before \(u\) is strictly interior, and no edge is examined after the stopping point. The backbone factorization and an upper sum over all compatible suffixes give
\[
\sum_{\substack{\omega:x\to y\\
                    \omega\text{ hits }\partial A}}\rho_H(\omega)
\le\sum_{u\in\partial A}\sum_{\eta:x\to u}^{\prime}
\rho_H(\eta)\,G_{H\setminus\widetilde\eta}(u,y).
\tag{BS14}
\]
The prime retains the first-hit, consistency and no-prior-\(y\) restrictions. Dropping the no-prior-\(y\) restriction would only enlarge this upper bound. The backbone can be edge self-avoiding rather than vertex self-avoiding; its deterministic stopping and canceled-edge rules are kept.

There are finitely many admissible prefixes inside the fixed finite \(A\). Each prefix weight has an outer free-volume limit. One can see this directly from the backbone formula in CJN (26)--(27): the condition that finitely many canceled edges carry even current gives a product of \(\cosh J_e\) times the ratio of the sourceless partition functions with those edges deleted and retained. That ratio is the expectation of the bounded local function \(\exp[-\sum_{e\in\widetilde\eta}J_e\sigma_{e_-}\sigma_{e_+}]\) in the finite free spin model. Thus its limit follows from local free-state convergence. Correlations after deleting the same finite edge set have a cofinal free-volume limit by GKS. The limits in BS14 are therefore legitimate at fixed \(A,x,y\).

### One-sided deletion and reflection

Assign a boundary point lying on more than one face to one of them by a fixed ordering. For a prefix ending on that face, all canceled edges lie on the interior side of its reflection plane. The reflection comparison of CJN Proposition 2 gives
\[
G_{\mathbb Z^3\setminus\widetilde\eta}(u,y)
\le
G_{\mathbb Z^3\setminus\widetilde\eta}(u,y^{i,\epsilon}).
\tag{BS15}
\]

For clarity about its algebraic scope, this comparison has a direct finite proof. Take an outer rectangular box symmetric about the relevant plane, with one-sided deleted edges. Pair reflected spins and use \(s_x=(\sigma_x+\sigma_{\bar x})/2\), \(t_x=(\sigma_x-\sigma_{\bar x})/2\). Off the plane, the reference pair measure is uniform on \((s_x,t_x)=(\pm1,0),(0,\pm1)\); every monomial moment is nonnegative. On the plane \(s_x=\sigma_x,t_x=0\), with the same property. Distinct pairs have a product reference measure. The transformed Hamiltonian has only nonnegative coefficients of \(s_xs_y,t_xt_y,s_xt_y,t_xs_y\). Its absolutely convergent exponential expansion therefore gives \(E(s_u t_y)\ge0\) when the undeleted side is chosen as positive. Since \(u\) is on the plane, this is exactly the difference between the correlation from \(u\) toward the undeleted side and that toward its reflected point. Taking increasing symmetric boxes proves BS15. This uses positivity of the explicit finite expansion, not an unstated GKS theorem for constrained \((s,t)\) variables.

Replace the suffix correlation in BS14 using BS15. Its source \(y^{i,\epsilon}\) lies outside \(A\), so the retained prefix cannot have already visited it. Recombine the prefix with compatible suffixes in a finite outer free graph containing \(A\) and that reflected source. This gives a subset of all backbones from \(x\) to \(y^{i,\epsilon}\), bounded by the corresponding finite two-point function. Different first-hit prefixes correspond to distinct decompositions. Now take the outer free-volume limit: there are only finitely many retained prefixes, and their weights and residual correlations have the limits already established above. No assertion that an infinite path expansion retains all mass is required. Sum over faces and drop the first-hit restriction to bound this by
\(\sum_{i,\epsilon}G(x-y^{i,\epsilon})\). This proves BS11.

This version needs only upper inequalities at the event-enlargement steps. It repairs the potentially stronger equalities without changing the reflected-image bound.

## 4. From a reflected image to the physical radius ratio

Write \(\chi_n=\sum_{\|x\|_\infty\le n}G(x)\) for integer \(n\ge1\). The precise all-scale input is Aizenman--Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Proposition 5.1 and Theorem 5.6:
\[
G(u)\ge G(z)\quad\text{if }\|z\|_\infty\ge3\|u\|_\infty,
\qquad
\frac{\chi_m}{m^2}\le C_{\mathrm{IR}}\frac{\chi_n}{n^2}
\quad(m\ge n\ge1).
\tag{BS16}
\]
The fixed factor \(1/\beta_c\) in the original theorem is absorbed into \(C_{\mathrm{IR}}\). The theorem is explicitly valid for nearest-neighbor ferromagnets in every \(d>2\), including \(\beta=\beta_c\); its four-dimensional title does not restrict this statement to \(d=4\).

Let \(r=\|z\|_\infty\ge6n\), and \(m=\lfloor r/3\rfloor\ge n\). Summing the first inequality in BS16 over \(\Lambda_m\), then using its second inequality, gives
\[
\boxed{
G(z)\le\frac{\chi_m}{|\Lambda_m|}
\le C\frac{\chi_n}{n^2r}.
}
\tag{BS17}
\]
This argument uses the inner cube \(\Lambda_{\lfloor r/3\rfloor}\). It does not require annular regularity or a pointwise pure-power lower bound on \(G\).

The same already adopted inputs give, for all sufficiently large real \(N\) and \(n=\lceil N\rceil\),
\[
c_f N^3\chi_n\le V_N\le C_fN^3\chi_n,\qquad
c_fN^3\le W_N:=\sum_xw_N(x)\le C_fN^3.
\tag{BS18}
\]
Here is a direct check of the lower variance direction. A fixed positive plateau of \(f\) supplies a lattice cube of side proportional to \(N\) on which \(w_N\) is bounded below. For each displacement in a smaller cube of side proportional to \(N\), that plateau contains at least \(c_fN^3\) pairs with the given displacement. Summing gives \(V_N\ge c_fN^3\chi_{\lfloor a_fN\rfloor}\) for a fixed \(a_f>0\). If \(a_f<1\), BS16 gives \(\chi_{\lfloor a_fN\rfloor}\ge c_f\chi_{\lceil N\rceil}\) for all large \(N\). The upper variance direction follows by \(w_N\le\|f\|_\infty\), finite support, and the same fixed-ratio comparison. The plateau also proves the two bounds on \(W_N\). Integer rounding changes only fixed constants; there is no restriction to integer \(N\).

Choose \(L_f\) so large that, whenever \(R\ge L_fN\) and \(x,y\) lie in the source support, every reflected separation in BS11 is at least \(6n\). More explicitly,
\[
\|x-y^{i,\epsilon}\|_\infty\ge2(R-sN),
\]
so \(L_f\ge2s+12\) suffices after enlarging \(N_f\). Equations BS11 and BS17 give
\[
\begin{aligned}
0\le V_N-v_{N,R}
&\le\sum_{x,y}w_N(x)w_N(y)
       \sum_{i,\epsilon}G(x-y^{i,\epsilon})\\
&\le C\frac{W_N^2\chi_n}{n^2R}.
\end{aligned}
\tag{BS19}
\]
Divide by the lower variance in BS18 and use \(W_N\le C_fN^3\), \(n\ge N\). This proves BS2.

In particular, choose \(R=\lceil LN\rceil\) for a fixed \(L\ge L_f\). Then \(\delta_{N,R}\le C_f/L\), uniformly over all sufficiently large real \(N\). This step does not use a regular-scale subsequence, critical exponent existence, or a rate in the continuity of plus-boundary magnetization. The reflection estimate and the sliding infrared bound supply independent scale control of the actual covariance loss.

## 5. Moment and entire-function transfer

For every variance-normalized positive finite source, the Lee--Yang product gives
\[
E e^{tX}\le e^{t^2/2},\qquad
EX^{2k}\le(2k-1)!!,\qquad k\ge1.
\tag{BS20}
\]
For the moment bound, the coefficient of \(z^{2k}\) in the product \(\prod_j(1+r_jz^2)\), \(\sum_jr_j=1/2\), is at most \((1/2)^k/k!\). Thus the bound is not inferred merely by differentiating an inequality of real generating functions. Both the finite source and the original bounded source have the required product, with the infinite-volume passage and normalization already checked in [review-real-response.md](review-real-response.md).

Use the coupling in BS3, and abbreviate \(X=X_N,Y=Y_{N,R},\tau=E(X-Y)^2\le2\delta_{N,R}\). For an integer \(p\ge2\),
\[
X^p-Y^p=(X-Y)\sum_{j=0}^{p-1}X^{p-1-j}Y^j.
\]
Hölder and BS20 give
\[
\|X^{p-1-j}Y^j\|_2
\le\{(2p-3)!!\}^{1/2}.
\]
Minkowski followed by Cauchy--Schwarz therefore proves
\[
\boxed{
|EX^p-EY^p|
\le p\sqrt{(2p-3)!!\,\tau}
\le p\sqrt{2(2p-3)!!\,\delta_{N,R}}.
}
\tag{BS21}
\]
For \(p=4\), each of \(X^3,X^2Y,XY^2,Y^3\) has \(L^2\) norm at most \(\sqrt{15}\), so their sum has norm at most \(4\sqrt{15}\). This gives precisely BS4. The normalized second moments already agree exactly, and the odd moments vanish by symmetry.

To prove BS5 for any \(z\in\mathbb C\), put \(u=\operatorname{Re}z\) and use
\[
e^{zX}-e^{zY}
=z(X-Y)\int_0^1e^{z((1-t)Y+tX)}\,dt.
\]
For every \(t\in[0,1]\), Hölder and BS20 give
\[
E e^{2u((1-t)Y+tX)}
\le (Ee^{2uY})^{1-t}(Ee^{2uX})^t
\le e^{2u^2}.
\]
Cauchy--Schwarz, followed by integration in \(t\), gives
\[
|Ee^{zX}-Ee^{zY}|
\le |z|\sqrt{\tau}\,e^{u^2}.
\tag{BS22}
\]
This proves BS5. It is an estimate of entire functions obtained from an actual real coupling, not an analytic continuation of a log-response inequality.

The same coupling before normalizing separately also gives a useful finite-variance form. If \(v=v_{N,R}\), \(q=V_N/v\), then
\[
\left|
E e^{zM_N/\sqrt v}
-E e^{zM_{N,R}^{\mathrm f}/\sqrt v}
\right|
\le |z|\sqrt{q-1}\,e^{q(\operatorname{Re}z)^2}.
\tag{BS23}
\]
Indeed BS7 gives the \(L^2\) difference \(q-1\), and the two exponential proxies are \(q\) and \(1\). Equation BS23 can be used when the finite variance is the chosen comparison scale. No numerical critical-coupling enclosure or finite partition computation is claimed here.

### A size-biased coloring sharpens the imaginary-field error

For one nonnegative scalar source, a second coloring produces a martingale coupling. It is separate from the maximal-mass coloring used above and from a common coloring for multiple signed probes.

Conditional on the two FK graphs, color every small cluster independently by fair signs. In a large cluster with masses \(a_i\ge0\) and total \(A>0\), choose \(I\) with probability \(a_i/A\), independently of these colors, and assign the large cluster the sign \(\tau_I\). Choose indices independently for different large clusters. Zero-source-mass large clusters may receive any independent fair color. Conditional on both graphs, the large-cluster colors are again independent fair signs, so both Ising marginals are correct. Moreover,
\[
E[A\tau_I\mid\omega_-,\omega_+,(\tau_i)_i]
=\sum_i a_i\tau_i.
\]
Summing over large clusters proves
\[
\boxed{
E[M_+\mid M_-]=M_-,
\qquad
E(M_+-M_-)^2=v_+-v_-.
}
\tag{BS23a}
\]
The fixed-source outer free-volume limit preserves this relation: the source has finite support, so test the martingale identity against the finitely many indicators of possible values of \(M_-\), and take a convergent joint subsequence.

For the actual and finite source, use a common scale first:
\[
U=M_N/\sqrt{V_N},\qquad
Z=M_{N,R}^{\mathrm f}/\sqrt{V_N},\qquad
q=v_{N,R}/V_N=1-\delta_{N,R},\qquad
Y=Z/\sqrt q.
\]
Thus \(E[U\mid Z]=Z\), \(E(U-Z)^2=\delta_{N,R}\), and \(U,Y\) are each variance one. For every real \(t\), the elementary second-order remainder
\(|e^{ia}-1-ia|\le a^2/2\) gives
\[
\begin{aligned}
|Ee^{itU}-Ee^{itZ}|
&=\left|E e^{itZ}
  \{e^{it(U-Z)}-1-it(U-Z)\}\right|\\
&\le \tfrac12t^2\delta_{N,R}.
\end{aligned}
\tag{BS23b}
\]
The linear term vanishes by the martingale property. To standardize the smaller source, symmetry and \(EY^2=1\) give
\[
\left|\frac{d}{da}Ee^{iaY}\right|
=|E[Y\sin(aY)]|\le |a|.
\]
Integration from \(|t|\sqrt q\) to \(|t|\) then proves
\[
|Ee^{itZ}-Ee^{itY}|
\le \tfrac12t^2(1-q).
\]
Combining these inequalities yields the stronger imaginary-field comparison
\[
\boxed{
|Ee^{itX_N}-Ee^{itY_{N,R}}|
\le t^2\delta_{N,R}
\le C_f t^2N/R.
}
\tag{BS23c}
\]
Only a second moment and the martingale coloring are needed for this bound. The complex estimate BS5 remains available for off-axis contours.

In particular, writing \(\varphi_{N,R}(t)=Ee^{itY_{N,R}}\), the strict finite-source condition
\[
\boxed{
\varphi_{N,R}(t)+t^2\delta_{N,R}<0,\qquad t>0,
}
\tag{BS23d}
\]
implies that the actual characteristic function is negative at \(t\). Since it equals one at zero, it has a positive imaginary zero below \(t\). The Lee--Yang sum rule therefore gives
\[
\boxed{K_N\ge12/t^4.}
\tag{BS23e}
\]
For a fixed \(t\) and a strictly negative finite margin
\(\varphi_{N,R}(t)\le-a<0\), BS2 makes the condition sufficient whenever \(R/N>C_ft^2/a\), in addition to the source-enclosing cutoff. The margin and the radius must refer to the same finite free box. The proof does not guarantee such a negative value; even-multiplicity zeros may require the contour method instead.

### A stop-loss estimate improves the fourth-deficit rate

Retain the martingale coupling \(E[U\mid Z]=Z\), with \(EU^2=1\), \(EZ^2=q=1-\delta\), and \(Y=Z/\sqrt q\). Here \(0\le\delta<1\), since the finite source variance is positive. Define
\[
c(x)=E(U-x)_+-E(Z-x)_+.
\tag{BS23f}
\]
Conditional Jensen proves \(c(x)\ge0\). The two zero-field marginals are symmetric, so \(c(-x)=c(x)\). The second- and fourth-moment stop-loss identities are
\[
\int_{\mathbb R}c(x)\,dx=\frac{\delta}{2},\qquad
EU^4-EZ^4=12\int_{\mathbb R}x^2c(x)\,dx.
\tag{BS23g}
\]
These identities can be checked without a representation theorem: for a symmetric bounded random variable \(T\),
\[
ET^2=4\int_0^\infty E(T-x)_+\,dx,\qquad
ET^4=24\int_0^\infty x^2E(T-x)_+\,dx.
\]
For each positive value \(u\), the two inner integrals equal \(u^2/2\) and \(u^4/12\), respectively; symmetry then gives the displayed constants. Subtract the two source formulas and use evenness of \(c\). Fixed-source boundedness justifies every integral directly.

The positive-source Gaussian exponential bound for \(U\) gives, for \(x>0\),
\[
0\le c(x)\le E(U-x)_+
=\int_x^\infty P(U>u)\,du
\le\int_x^\infty e^{-u^2/2}\,du
\le x^{-1}e^{-x^2/2}.
\tag{BS23h}
\]
Split the fourth integral at \(A>0\). The inner part uses its total mass; the outer part uses BS23h and evenness:
\[
0\le EU^4-EZ^4
\le6A^2\delta+24e^{-A^2/2}.
\tag{BS23i}
\]
For \(0<\delta<1\), choose \(A^2=2\log(2/\delta)\). This gives
\[
0\le EU^4-EZ^4
\le\Psi(\delta):=12\delta[1+\log(2/\delta)].
\tag{BS23j}
\]
When \(\delta=0\), the martingale has \(U=Z\) almost surely, so the bound holds with \(\Psi(0)=0\).

The normalization of the smaller source must still be accounted for. Put \(\Delta_4=EU^4-EZ^4\). Then
\[
K_U-K_Y
=EZ^4(q^{-2}-1)-\Delta_4.
\]
The first term is nonnegative and at most \(3(1-q^2)\le6\delta\), since \(EZ^4\le3q^2\). Therefore
\[
\boxed{
-\Psi(\delta)\le K_U-K_Y\le3(1-q^2)\le6\delta,
\qquad
|K_U-K_Y|\le\min\{2,\Psi(\delta)\}.
}
\tag{BS23k}
\]
The last inequality uses \(K_U,K_Y\in[0,2]\) and \(\Psi(\delta)\ge6\delta\) on this range. In particular,
\[
K_N\ge [K_{N,R}^{\mathrm f}-\Psi(\delta_{N,R})]_+.
\tag{BS23l}
\]
The function \(\Psi\) is increasing on \(0<\delta\le1\), because \(\Psi'(\delta)=12\log(2/\delta)>0\). Thus BS2 yields the stated \(O_f((1+\log L)/L)\) error whenever \(R=\lceil LN\rceil\) and \(L\) is sufficiently large. A finite free positive amplitude exceeding this error is still an independent required input.

## 6. A finite zero radius supplies a contour margin

This analytic lemma removes a separate zero-separation assumption from a sufficient finite first-zero certificate. It is not an estimate of that first zero in the critical model.

Let \(F(z)=Ee^{zY}\) be any variance-one bounded symmetric positive-source Ising law. Its positive imaginary zeros, with multiplicity, are \(iy_j\), and
\[
F(z)=\prod_{j\ge1}\left(1+\frac{z^2}{y_j^2}\right),
\qquad
\sum_{j\ge1}y_j^{-2}=\frac12.
\tag{BS24}
\]
Boundedness makes \(F\) entire of order at most one and finite exponential type; the numerical type can exceed one. More explicitly, evenness gives \(F(z)=H(z^2)\), where \(H\) has order at most \(1/2\). Its Hadamard product has genus zero and no nonconstant exponential factor. The normalization at zero fixes the constant to one. This is the same finite-source factorization used in [complex-boundary-transfer.md](complex-boundary-transfer.md).

Suppose some positive zero satisfies \(y_1\le T\). Necessarily \(T\ge\sqrt2\). Define
\[
H=T+2,\qquad
J=\lceil2H^2\rceil,\qquad
\gamma=\frac{1}{3(J+1)},\qquad
d(T)=
\left[\frac{1}{6H(J+1)}\right]^J
e^{-2H^2/3}.
\tag{BS25}
\]
Among the \(J+1\) radii
\[
S_k=T+1+\frac{k}{J+1},\qquad 0\le k\le J,
\tag{BS26}
\]
there is at least one, denoted \(S\), such that
\[
\boxed{
T+1\le S<H,\qquad
\min_{|z|=S}|F(z)|=|F(iS)|\ge d(T)>0.
}
\tag{BS27}
\]
The disk \(|z|<S\) contains at least one positive zero and its negative partner.

To prove this, there are at most \(2H^2\le J\) zeros \(y_j\le2H\), counted with multiplicity, since each contributes at least \(1/(4H^2)\) to the sum in BS24. Any one of these zeros lies at distance strictly less than \(\gamma\) from at most one radius in BS26, because adjacent radii are separated by \(1/(J+1)>2\gamma\). Thus one of the \(J+1\) radii is at distance at least \(\gamma\) from all of these at most \(J\) zeros.

For a near zero \(y_j\le2H\), this implies
\[
\left|1-\frac{S^2}{y_j^2}\right|
=\frac{|y_j-S|(y_j+S)}{y_j^2}
\ge\frac{\gamma}{2H}.
\]
For a far zero \(y_j>2H\), one has \(0\le S^2/y_j^2<1/4\), so
\[
\sum_{y_j>2H}\log\left(1-\frac{S^2}{y_j^2}\right)
\ge-\frac43S^2\sum_{y_j>2H}y_j^{-2}
\ge-\frac23H^2.
\]
Multiplying the near and far estimates proves the lower bound in BS27. There are at most \(J\) near factors, and \(\gamma/(2H)<1\), so using the exponent \(J\) only weakens it.

Finally, on any circle \(|z|=S\),
\[
\left|1+\frac{z^2}{y_j^2}\right|
\ge\left|1-\frac{S^2}{y_j^2}\right|
\]
for each factor. Every factor attains its minimum at the same points \(z=\pm iS\). Absolute local convergence of the product and the positive tail bound justify multiplication, giving the equality of the circle minimum with \(|F(iS)|\). Multiple zeros are fully allowed.

### Transfer to the original critical source

Apply the lemma to \(F(z)=Ee^{zY_{N,R}}\), and suppose its first positive normalized zero is at most \(T\). Let \(F_\infty(z)=Ee^{zX_N}\). By BS5, on the chosen circle,
\[
|F_\infty-F|\le H\sqrt{2\delta_{N,R}}\,e^{H^2}.
\]
It is sufficient to have
\[
\boxed{
\delta_{N,R}
\le \frac{d(T)^2}{8H^2e^{2H^2}},
}
\tag{BS28}
\]
because the error is then at most \(d(T)/2<\min|F|\). Rouché's theorem implies that \(F_\infty\) has the same positive number of zeros, counted with multiplicity, inside the circle. Spin symmetry and Lee--Yang put them in opposite imaginary pairs. At least one positive normalized zero is smaller than \(H\), so the product sum rule gives
\[
\boxed{
K_N=3-EX_N^4\ge\frac{12}{H^4}
=\frac{12}{(T+2)^4}.
}
\tag{BS29}
\]
All normalizations in this paragraph are by each law's own variance.

By BS2, BS28 follows from a sufficiently large fixed physical radius ratio, for example
\[
\frac RN
\ge
\max\left\{L_f,\,
\frac{8C_fH^2e^{2H^2}}{d(T)^2}\right\}.
\tag{BS30}
\]
This is an existence theorem with explicit dependence on the zero radius \(T\) and the proved constant \(C_f\); no efficient numerical value is claimed. The constants are intentionally coarse. The finite zero bound must hold for the same source and the same enclosing free box selected in BS30.

A bounded normalized zero radius is still a substantive non-Gaussian input. For \(n\) independent equal-weight spins,
\[
F_n(z)=\cosh(z/\sqrt n)^n,\qquad
y_{1,n}=\frac{\pi\sqrt n}{2},\qquad K_n=\frac2n\longrightarrow0.
\]
These laws satisfy the same positivity, variance normalization and Lee--Yang geometry. Their first zeros escape every fixed disk. They are not the critical three-dimensional model; they show exactly why the analytic lemma cannot manufacture the required uniform \(T\).

## 7. What became controlled and what remains open

At \(R=\lceil LN\rceil\), the finite free approximation error is now \(O_f(L^{-1/2})\) for normalized moments and compact complex generating functions, uniformly in large real \(N\). In the following sufficient bounds take \(L\ge\max\{L_f,C_f\}\), so \(C_f/L\le1\). In particular:

- Any choice \(L_N\to\infty\) makes the two variance-normalized scalar laws asymptotically agree in quadratic Wasserstein distance and in every fixed moment.
- A uniform finite free deficit \(K_{N,R}^{\mathrm f}\) greater than \(\Psi(C_f/L)\), or the earlier \(4\sqrt{30C_f/L}\) bound, by a positive margin transfers to the actual original probe.
- A finite normalized first-zero bound \(T\), combined with a sufficiently large fixed \(L\) for those same boxes, transfers by BS28--BS30 without a separately assumed contour margin.

No such uniform finite free deficit or first-zero bound is proved here. A finite-volume law being non-Gaussian for each individual \(N\) is insufficient.

The previous plus-boundary budget
\[
B_A=E_A^+M_N
\]
has not been estimated from above at this ratio. Indeed domain comparison also gives, if \(A=\Lambda_R\),
\[
W_N b_{\lceil R+sN\rceil}\le B_A
\le W_N b_{\lfloor R-sN\rfloor},
\tag{BS31}
\]
whenever the latter depth is nonnegative. Together with \(v_A\le V_N\le C_fN^3\chi_{\lceil N\rceil}\), the lower bound shows that an all-scale bounded \(B_{\Lambda_{\lceil LN\rceil}}^2/v_A\) would itself imply a boundary-to-bulk upper amplitude
\[
b_{\lceil(L+s+1)N\rceil}^2
\le C_f(L)\frac{\chi_{\lceil N\rceil}}{N^3}.
\tag{BS32}
\]
That input remains unproved. BS2--BS5 avoid needing it by keeping only the actual zero-field variance loss and coupling the two free laws.

There is a precise conditional failure check for the initial shell idea. Suppose an unrestricted translation-covariant zero-field exit estimate supplies a nonnegative finite-range kernel \(p(z)\), supported in \(\Lambda_D\), such that
\[
G(x-y)\le\sum_zp(z)G(x+z-y)
\quad\text{whenever }\|x-y\|_\infty>D.
\]
If its row mass \(q=\sum_zp(z)\) were smaller than one, then iteration for \(k<\|x-y\|_\infty/D-1\), ending with \(G\le1\), would give \(G(x-y)\le q^k\). This would force exponential decay and contradict the already established divergence of \(\chi_n\) at criticality. Thus any verified kernel of exactly this unrestricted form has \(q\ge1\); multiplying these row-mass bounds cannot supply a critical contraction. This is a conditional kernel calculation, not an adoption here of an unchecked choice of the edge coefficient in a particular Simon--Lieb formula. The reflected-image argument controls a returning backbone by a far correlation instead and does not demand such a row-mass contraction.

The full field target still requires a fixed pure-power normalization, convergence for the whole real mesh in \(\mathcal S'\), all real-Schwartz mixed moments, a positive non-Gaussian amplitude, OS/clustering, separated smooth kernels, and full Möbius covariance. The present theorem supplies a scalar finite-volume comparison with the correct model and mesh quantifiers; it does not identify a field limit or establish its uniqueness.

## 8. Source and review

The source hierarchy used here is:

1. Camia--Jiang--Newman, [The effect of free boundary conditions on the Ising model in high dimensions, arXiv:2011.02814v2](https://arxiv.org/pdf/2011.02814v2), Propositions 1--2 and equations (38)--(59), read in full for the reflected-image proof. The source's high-dimensional assumption is used only after (58). The event enlargement correction is recorded explicitly above. The reflected-image comparison is attributed to that paper.
2. Aizenman--Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Proposition 5.1, equations (5.3)--(5.4), and Theorem 5.6, equation (5.24). The actual theorem scope and its critical extension were rechecked. These inputs had already been adopted in [magnetic-scale.md](magnetic-scale.md); the new use is the relative boundary variance estimate.
3. Ordinary finite free FK representation, derived in Section 2. The needed monotone graph coupling is justified there directly by finite edge heat baths. The source-dependent coloring and the variance estimate are proved in full rather than imported from a scalar coupling statement.
4. The bounded positive-source Lee--Yang product, with its exact normalization and original-state passage checked in [review-real-response.md](review-real-response.md). Rouché's theorem is used with strict whole-circle nonvanishing and multiplicity, as in [NIST DLMF 1.10(iv)](https://dlmf.nist.gov/1.10#iv).

The root independently read the CJN reflected-image proof and derived the finite coloring, normalized coupling, complex estimate and fourth-moment constant before the final manuscript was completed. A further written review can refer to [the branch handoff](../msg/boundary-scale.md). No numerical calibration of a critical amplitude is reported. The elementary cluster calculation and the explicit analytic constants are proved above; the scope of any additional exact finite check is recorded separately.
