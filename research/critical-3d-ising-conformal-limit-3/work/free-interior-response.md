# Free bulk response to a thin boundary change

Date: 2026-10-12, from batch baseline 464bf526. Two actual finite-strength stability statements are proved at the prescribed critical coupling. First, any critically dominated graph squeezed between free half-spaces whose boundaries differ by \(2k=o(N)\) has the same smooth classical bulk source normalizers as the flat free half-space, with error \(O(k/N)\). Its complete spin magnetic experiment can be compared in both directions with error \(O(\sqrt{k/N})\).

Second, an arbitrary matching of boundary edges can be strengthened by a fixed amount through disjoint paths in one extra layer. The resulting source-normalizer error is \(O(N^{-1})\), uniformly in the matching and all its strengths. On a tangential reflection seam, deleting and then restoring the seam bonds stays in a thin geometric sandwich. This pays the entire interval from zero coupling through the original coupling and the allowed enhancement for a nonnegative response, including its fourth-cumulant term and its nonlinear magnetic version. In particular the original free law has an \(O(N^{-1})\) seam magnetization-square budget. The seam has codimension two. The two-dimensional interface remainder in [the signed image comparison](boundary-bulk-response.md) is not bounded by this result.

No positive-Coulomb-amplitude assumption is needed. The proof uses the native infrared bound, ordinary GKS, the adopted [ordered Wick-increment comparison](../../critical-3d-ising-conformal-limit-defect/work/wick-increment-comparison.md), and the arbitrary-field covariance maximum from Ding–Song–Sun in the scope used in [the signed image comparison](boundary-bulk-response.md#actual-reflected-interface).

## A uniformly thin geometric change

Put
\[
H_a=\{x\in\mathbb Z^3:x_1\ge a\},\qquad H=H_1.
\tag{1}
\]
Let \(k\ge1\), and consider any nearest-neighbor zero-field coupling field \(J\) satisfying
\[
\begin{cases}
J_{xy}=\beta_c,&x,y\in H_{1+k},\quad |x-y|_1=1,\\
0\le J_{xy}\le\beta_c,&x,y\in H_{1-k},\quad |x-y|_1=1,\\
J_{xy}=0,&\text{otherwise}.
\end{cases}
\tag{2}
\]
The first line fixes the couplings in the smaller half-space; the second bounds all the remaining couplings in the larger one. Its canonical free law is denoted by \(\mu_J\). Sites not used by its graph can equivalently be supplied with independent fair spins. This augmentation has no effect on the magnetic experiment below because every source is supported in the common interior.

For a fixed finite collection \(f_i\in C_c^\infty(\{x_1>0\})\), set
\[
U_{N,i}=N^{-5/2}\sum_x f_i(x/N)\sigma_x,\qquad
Z_{J,N}(z)=E_J e^{z\cdot U_N},\qquad
Z_{H,N}(z)=E_H^{\mathrm f} e^{z\cdot U_N}.
\tag{3}
\]
All sufficiently large \(N\) with \(k=o(N)\) put these sources inside \(H_{1+k}\). For every compact \(K\subset\mathbb C^d\),
\[
\boxed{
\sup_{J\text{ satisfying }(2)}\ \sup_{z\in K}
|Z_{J,N}(z)-Z_{H,N}(z)|
\le C_K\,\frac{k}{N}.
}
\tag{4}
\]
The constants depend on the fixed tests and the compact set, but not on the boundary geometry, the number of changed edges, or their individual strengths. The same order holds for each fixed mixed moment and cumulant, and for real magnetic free energies and their fixed derivatives on compact parameter sets.

Here is the variance estimate that pays (4). Choose a nonnegative smooth compact envelope \(f\) for all \(|f_i|\), still separated from the boundary, and write \(V_N=N^{-5/2}\sum_x f(x/N)\sigma_x\). GKS gives
\[
0\le
\Delta_N:=
E_{H_{1-k}}^{\mathrm f}V_N^2-E_{H_{1+k}}^{\mathrm f}V_N^2.
\tag{5}
\]
Translating either half-space to \(H\) changes the envelope to \(f(\,\cdot\,\mp(k/N)e_1)\). The infrared bound \(G_H^{\mathrm f}(x,y)\le C/(1+|x-y|)\) gives uniformly bounded variances for the translated sources. The difference of the two smooth envelopes has size \(O(k/N)\), with support in a fixed compact set, so its source variance is \(O((k/N)^2)\). Covariance Cauchy–Schwarz therefore proves
\[
0\le\Delta_N\le C_f\,\frac{k}{N}.
\tag{6}
\]
This calculation differentiates the prescribed smooth test, not the unknown free covariance. It is uniform, for example, while \(k/N\) is below a fixed fraction of the test's distance from the boundary.

Embed the three coupling fields on a common finite graph and then exhaust. For every even labeled spin list in the common interior, both the \(J\)-law and the \(H\)-law lie between the laws on \(H_{1+k}\) and \(H_{1-k}\) in GKS order. Their moment difference in absolute value is consequently at most the difference between these two extremal moments. Applying the coefficient-one ordered Wick-increment comparison, then summing the exponential series against the positive envelope, gives
\[
|Z_{J,N}(z)-Z_{H,N}(z)|
\le
\exp\!\left(\frac{b_K^2}{2}E_{H_{1-k}}V_N^2\right)
-
\exp\!\left(\frac{b_K^2}{2}E_{H_{1+k}}V_N^2\right)
\le C_K\Delta_N.
\tag{7}
\]
Here \(b_K\) bounds the absolute source coefficients needed for the common envelope. This proof permits signed tests and complex parameters. Uniform Ising moment bounds justify the entire series. Cauchy's formula supplies its fixed derivatives. Near zero the normalizers stay uniformly away from zero, giving the cumulant assertion; for real parameters \(Z\ge1\), so logarithms are controlled directly.

This is stability under arbitrary microscopic changes in a thin boundary region, subject to the explicit coupling sandwich (2). It does not permit removing edges a positive macroscopic distance inside the common free domain.

## Complete magnetic experiment

Use the inherited [ordered FK envelope coupling](../../critical-3d-ising-conformal-limit/work/near-critical-normalization.md#a-coupling-controlled-by-a-variance-deficit) first between the lower half-space law and \(\mu_J\), and then between that same lower law and \(\mu_H^{\mathrm f}\). Glue the two couplings over their common lower marginal. This gives a baseline coupling \(\Pi_{JH}\) with
\[
E_{\Pi_{JH}}\sum_{i=1}^d
|U_{N,i}(\sigma_J)-U_{N,i}(\sigma_H)|^2
\le C\,\Delta_N\le C\,\frac{k}{N}.
\tag{8}
\]
The factor in this estimate absorbs the elementary squared triangle inequality. The common positive envelope controls every signed probe.

Retain the actual normalized likelihoods
\[
L_{J,t}=\frac{e^{t\cdot U_N}}{Z_{J,N}(t)},\qquad
L_{H,t}=\frac{e^{t\cdot U_N}}{Z_{H,N}(t)}.
\tag{9}
\]
Uniform exponential moments, (8), and \(|e^a-e^b|\le |a-b|(e^a+e^b)\) imply
\[
\sup_{t\in K\subset\mathbb R^d}
E_{\Pi_{JH}}|L_{J,t}-L_{H,t}|
\le C_K\sqrt{k/N}.
\tag{10}
\]
Let \(K_{JH}\) and \(K_{HJ}\) be the two conditional kernels of this fixed zero-source coupling. They are independent of \(t\). Marginalization gives
\[
\boxed{
\begin{aligned}
\sup_{t\in K}\|\mu_{J,t}K_{JH}-\mu_{H,t}\|_{\mathrm{TV}}
&\le C_K\sqrt{k/N},\\
\sup_{t\in K}\|\mu_{H,t}K_{HJ}-\mu_{J,t}\|_{\mathrm{TV}}
&\le C_K\sqrt{k/N}.
\end{aligned}}
\tag{11}
\]
All finite couplings and estimates are passed to the canonical laws at fixed \(N,k,J\), using compactness on the countable product spin spaces and regular conditional kernels. No coloring of an infinite FK cluster is assumed. Absent independent spins can be added or discarded by parameter-independent kernels, so (11) applies to each original complete domain record. It does not claim closeness of the two unweighted spin laws in total variation.

## A fixed boundary enhancement

Let \(M\) be any finite matching of nearest-neighbor edges in the boundary plane \(\{x_1=1\}\). For \(e=uv\in M\), choose
\[
0\le r_e\le J_*,
\qquad
J_*=\operatorname{arctanh}(\tanh^3\beta_c)>0.
\tag{12}
\]
The actual enhanced law and its source normalizer are
\[
d\mu_r=
\frac{\exp\{\sum_{e\in M}r_e\sigma_u\sigma_v\}}
{E_H^{\mathrm f}\exp\{\sum_{e\in M}r_e\sigma_u\sigma_v\}}\,
d\mu_H^{\mathrm f},
\qquad
Z_{r,N}(z)=
\frac{E_H^{\mathrm f}e^{\sum_e r_e\sigma_u\sigma_v+z\cdot U_N}}
{E_H^{\mathrm f}e^{\sum_e r_e\sigma_u\sigma_v}}.
\tag{13}
\]
Thus the old matching edge has coupling \(\beta_c+r_e\). Its realization by a critically dominated lifted graph is what permits the comparison.

For every \(e=uv\), add the path
\[
u\longleftrightarrow u-e_1
\longleftrightarrow v-e_1
\longleftrightarrow v.
\tag{14}
\]
Give its two vertical edges coupling \(\beta_c\), and its horizontal edge coupling
\[
h_e=\operatorname{arctanh}
\left(\frac{\tanh r_e}{\tanh^2\beta_c}\right)\in[0,\beta_c].
\tag{15}
\]
The paths have disjoint added vertices because \(M\) is a matching. Summing over the two added spins gives
\[
4\cosh^2\beta_c\cosh h_e
\left[1+\tanh^2\beta_c\tanh h_e\,\sigma_u\sigma_v\right]
=\frac{4\cosh^2\beta_c\cosh h_e}{\cosh r_e}
e^{r_e\sigma_u\sigma_v}.
\tag{16}
\]
The spin-independent factor cancels in both ratios in (13). Consequently the old-spin marginal is exactly \(\mu_r\).

The lifted graph contains the unchanged \(H\) and is contained in \(H_0\), with every lifted coupling at most \(\beta_c\). Equations (6)–(7), with one layer, therefore prove
\[
\boxed{
\sup_{M,\ 0\le r_e\le J_*}\ \sup_{z\in K}
|Z_{r,N}(z)-Z_{H,N}(z)|
\le \frac{C_K}{N}.
}
\tag{17}
\]
Every fixed mixed moment and cumulant has the same uniform error. The same lifted comparison and baseline FK coupling yield the two-way complete magnetic reconstruction bound \(C_KN^{-1/2}\). Uniformity permits any infinite matching to be approached through finite matchings; equivalently its canonical law is defined through the lifted subgraph of \(H_0\).

For a nonnegative scalar source \(U_N\), a monotone differentiable strength path \(r(s)\) in the box (12), and \(K_s(t)=\log E_{r(s)}e^{tU_N}\), the exact normalized derivative is
\[
\frac d{ds}K_s(t)
=\sum_{e\in M}\dot r_e(s)
\left[E_{r(s),t}(\sigma_u\sigma_v)-E_{r(s),0}(\sigma_u\sigma_v)\right].
\tag{18}
\]
GKS in a nonnegative field, and spin flip for negative \(t\), makes it nonnegative. The exponential-series argument starts at degree two, so (17) improves to a \(C_Tt^2/N\) bound for \(|t|\le T\). Thus
\[
0\le K_1(t)-K_0(t)
=\int_0^1\sum_e\dot r_e(s)
\left[E_{r(s),t}(\sigma_u\sigma_v)-E_{r(s),0}(\sigma_u\sigma_v)\right]ds
\le C_T\,\frac{t^2}{N}.
\tag{19}
\]
For paths not starting at zero, monotonicity sandwiches their increment between zero and the maximal matching enhancement. Equation (19) controls a complete fixed-strength magnetic energy response. Its second-order insertion is \(2E[U_N\sigma_u]E[U_N\sigma_v]-d(U_N,U_N,u,v)\), so this assertion alone does not bound either of those two terms separately.

## Nonlinear reflected response

The following finite identity applies both to the original reflected interface and to the seam used below. Take a reflection-invariant zero-field ferromagnetic graph, a set \(P\) of edges \(b\vartheta b\), and a common variable coupling \(q\) on those edges. All other couplings remain fixed and reflection invariant. Write the actual normalized law as
\[
d\mu_q=
\frac{e^{(q-q_0)\sum_{b\in P}\sigma_b\sigma_{\vartheta b}}}
{E_{q_0}e^{(q-q_0)\sum_{b\in P}\sigma_b\sigma_{\vartheta b}}}
\,d\mu_{q_0}.
\tag{20}
\]
Here and below each pair is represented once by its endpoint \(b\) on a chosen side. For real coefficients \(h_x\) on that side, put
\[
A_h=\sum_{x+}h_x(\sigma_x-\sigma_{\vartheta x}),
\qquad
\Psi_q(h)=\log E_qe^{A_h},
\qquad
m_{q,h}(x)=E_{q,h}\sigma_x.
\tag{21}
\]
Reflection followed by spin flip preserves the tilted law, so \(m_{q,h}(\vartheta b)=-m_{q,h}(b)\). Differentiating the exact source normalizer gives
\[
\boxed{
-\partial_q\Psi_q(h)
=\sum_{b\in P}
\left[G_q(b,\vartheta b)
-\operatorname{Cov}_{q,h}(\sigma_b,\sigma_{\vartheta b})
+m_{q,h}(b)^2\right]
\ge\sum_{b\in P}m_{q,h}(b)^2.
}
\tag{22}
\]
The inequality is precisely the DSS maximum of each marked covariance at zero external-field vector, including signed fields. All terms on the right before the inequality are nonnegative.

For completeness, \(\partial_{h_b}\Psi_q=2m_{q,h}(b)\), so (22) also gives a finite nonlinear infimum bound. For \(q_1>q_0\) and any vector \(v\) supported on the representatives of \(P\), follow the field path \(h(q)=h+(q_1-q)v/(q_1-q_0)\). Completing the square yields
\[
\frac d{dq}\Psi_q(h(q))
\le-\frac14\|\nabla_{h_P}\Psi_q\|_2^2
-\frac{\nabla_{h_P}\Psi_q\cdot v}{q_1-q_0}
\le\frac{\|v\|_2^2}{(q_1-q_0)^2}.
\]
After integration and minimization,
\[
\boxed{
\Psi_{q_1}(h)
\le\inf_{\operatorname{supp}v\subset P}
\left\{\Psi_{q_0}(h+v)+\frac{\|v\|_2^2}{q_1-q_0}\right\}.
}
\tag{23}
\]
This holds throughout any interval of nonnegative couplings. It is an upper bound on the later normalizer, hence a lower bound on its decrease. It does not provide the upper bound on the original interface remainder that is still needed.

There is also an endpoint consequence that will strengthen the seam estimate. Using (23) at \(h+v\) with the trial correction \(-v\), and convexity of \(\Psi_{q_1}\), gives
\[
\Psi_{q_1}(h)+2m_{q_1,h}|_P\cdot v
\le\Psi_{q_1}(h+v)
\le\Psi_{q_0}(h)+\frac{\|v\|_2^2}{q_1-q_0}.
\]
Optimize at \(v=(q_1-q_0)m_{q_1,h}|_P\). Then
\[
\boxed{
(q_1-q_0)\sum_{b\in P}m_{q_1,h}(b)^2
\le\Psi_{q_0}(h)-\Psi_{q_1}(h).
}
\tag{23a}
\]
For a pure boundary antisymmetric field and \(q_0=0\), choosing the correction \(-h\) in (23) instead gives \(\Psi_q(h)\le\|h\|_2^2/q\). These are dimension-independent bounds with the actual magnetic normalizer. Splitting an interval or an edge set does not itself improve them: completing the same squares for nonuniform increments gives the cost \(\sum_b v_b^2/(q_b^1-q_b^0)\), and successive quadratic infima add their coupling increments.

## A paid positive response on the boundary seam

Use the tangential bond reflection
\[
\vartheta(x_1,x_2,x_3)=(x_1,1-x_2,x_3)
\tag{24}
\]
of \(H\). Its crossing edges lying in the boundary face are
\[
e_z=\{(1,0,z),(1,1,z)\},\qquad z\in\mathbb Z.
\tag{25}
\]
They form a matching. Let \(M\) be any finite subset and give every edge of \(M\) the actual coupling \(q\), with
\[
0\le q\le Q_*:=\beta_c+J_*,
\qquad
d\mu_q=
\frac{e^{(q-\beta_c)\sum_{e=uv\in M}\sigma_u\sigma_v}}
{E_H^{\mathrm f}e^{(q-\beta_c)\sum_{e=uv\in M}\sigma_u\sigma_v}}
\,d\mu_H^{\mathrm f}.
\tag{25a}
\]
All other edges, including every other edge crossing this tangential reflection plane, retain coupling \(\beta_c\). Thus \(\mu_{\beta_c}=\mu_H^{\mathrm f}\) exactly.

For \(0\le q\le\beta_c\), this graph contains the full \(H_2\) and is contained in \(H_1\): only edges in the boundary layer were weakened. The source-normalizer comparison (4) is therefore \(O(N^{-1})\) all the way down to the deleted-seam endpoint \(q=0\). For \(\beta_c\le q\le Q_*\), the disjoint-path construction applies with \(r_e=q-\beta_c\). These graphs are contained in \(H_0\), after the exact marginalization already paid in (16). Equivalently one may keep the vertical leaf edges of (14) at every \(q\), set its horizontal edge to zero below \(\beta_c\), and increase it according to (15) above \(\beta_c\). The entire old-spin family is then realized between \(H_2\) and \(H_0\) by critically dominated lifted graphs. All its smooth source normalizers differ from the original ones by \(O(N^{-1})\).

For a smooth classical bulk source \(U_N\), of either sign, put
\[
A_N=U_N-U_N\circ\vartheta,\qquad
K_{q,N}(t)=\log E_q e^{tA_N}.
\tag{26}
\]
The reflected source is another uniformly smooth compact bulk family; the lattice displacement in (24) is only one spacing.

Equation (22) and the thin-graph normalizer estimate prove, for every \(0\le q_*\le Q_*\),
\[
\boxed{
\begin{aligned}
0&\le K_{0,N}(t)-K_{q_*,N}(t)\\
&=\int_0^{q_*}\sum_{e=b\vartheta b\in M}
\left[G_q(b,\vartheta b)
-\operatorname{Cov}_{q,tA_N}(\sigma_b,\sigma_{\vartheta b})
+m_{q,tA_N}(b)^2\right]\,dq\\
&\le C_T\,\frac{t^2}{N},\qquad |t|\le T.
\end{aligned}}
\tag{27}
\]
In particular the full integral of the squared tilted boundary magnetization, including the whole physical restoration interval \([0,\beta_c]\), is at most \(C_Tt^2/N\). This assertion retains both the coupling normalizer in (25a) and the magnetic normalizer in (26).

Applying (23a) between actual coupling zero and \(q\) yields the pointwise-strength estimate
\[
\boxed{
\sum_{e=b\vartheta b\in M}m_{q,tA_N}(b)^2
\le \frac{C_Tt^2}{qN},
\qquad 0<q\le Q_*,\quad |t|\le T.
}
\tag{27a}
\]
In particular the original, unenhanced free law at \(q=\beta_c\) satisfies
\[
\boxed{
\sum_{e=b\vartheta b\in M}
\left(E_{H,tA_N}^{\mathrm f}\sigma_b\right)^2
\le \frac{C_Tt^2}{\beta_c N}.
}
\tag{27b}
\]
Every constant is uniform in the finite seam subset \(M\). The deleted endpoint is an auxiliary comparison law; the estimate in (27b) is evaluated in the original free law with its own normalized magnetic tilt.

The quadratic statement can also be read directly, without interchanging a limit with a differentiated inequality. Define
\[
F_{q,N}(b)=E_q[A_N\sigma_b],
\qquad
d_q=-\kappa_{4,q},
\qquad
S_{q,N}=\tfrac12E_qA_N^2.
\tag{28}
\]
Reflection gives \(E_q[A_N\sigma_{\vartheta b}]=-F_{q,N}(b)\). Exact differentiation and the fixed marked-pair DSS matrix positivity give
\[
-\frac d{dq}S_{q,N}
=\sum_{e=b\vartheta b\in M}F_{q,N}(b)^2
+\frac12\sum_{e=b\vartheta b\in M}d_q(A_N,A_N,b,\vartheta b)
\ge0.
\tag{29}
\]
The signed second-moment comparison bounds the endpoint change, proving
\[
\boxed{
\int_0^{Q_*}
\left[
\sum_{e=b\vartheta b\in M}F_{q,N}(b)^2
+\frac12\sum_{e=b\vartheta b\in M}
d_q(A_N,A_N,b,\vartheta b)
\right]\,dq
\le\frac{C}{N}.
}
\tag{30}
\]
Expanding (27b) at \(t=0\), or applying the quadratic version of (23a), also gives the original-state estimate
\[
\boxed{
\sum_{e=b\vartheta b\in M}
\left(E_H^{\mathrm f}[A_N\sigma_b]\right)^2
\le \frac{C}{\beta_c N}.
}
\tag{30a}
\]
An exhaustion of the whole seam has the same integral bound, with the limit of the finite normalized integrals retained. At \(q=\beta_c\), the endpoint law is the same original \(H\)-law for every finite \(M\), so ordinary monotone convergence of the nonnegative finite sums proves (27b) and (30a) for the whole infinite seam. No exchange of a thermodynamic limit with an infinite sum or a coupling derivative is necessary. One can first exhaust finite reflection-symmetric boxes for each fixed \(M,N\); all inserted moments are then finite sums and converge to (25a).

## Tangential magnetic gradient

The original-state seam estimate can be translated to any tangential bond reflection plane. Its linear response then becomes the difference of two neighboring boundary potentials. A stronger compact-patch gradient estimate, including finite magnetic fields, follows directly by translating the smooth source.

For \(f\in C_c^\infty(\{x_1>0\})\), of either sign, write
\[
U_N(f)=N^{-5/2}\sum_x f(x/N)\sigma_x,\qquad
m_{N,t}(z)=
\frac{E_H^{\mathrm f}[\sigma_{(1,z)}e^{tU_N(f)}]}
{E_H^{\mathrm f}e^{tU_N(f)}}.
\tag{31}
\]
Let \(e\) be either unit tangent direction. Tangential translation invariance expresses \(m_{N,t}(z+e)\) as the expectation of \(\sigma_{(1,z)}\) with the shifted source \(U_N^{(e)}\). A fixed nonnegative smooth function \(g\), still supported a positive distance from the boundary, can be chosen so that the absolute coefficient of every spin in \(U_N^{(e)}-U_N(f)\) is at most \(N^{-1}\) times its coefficient in \(U_N(g)\). This is the elementary smooth finite-difference estimate.

Interpolate the two source fields, keeping the free graph and its exact source normalizer. The derivative of the spin mean is \(t\operatorname{Cov}(\sigma_{(1,z)},U_N^{(e)}-U_N(f))\). For each spin in this covariance, FKG makes its covariance nonnegative under the possibly signed field, and DSS bounds it by its zero-field value. Therefore
\[
\boxed{
|m_{N,t}(z+e)-m_{N,t}(z)|
\le\frac{|t|}{N}
E_H^{\mathrm f}[U_N(g)\sigma_{(1,z)}].
}
\tag{32}
\]
Use the actual free potential-square budget from [deletion response, equation (31)](deletion-weighted-response.md#passage-to-the-free-half-space-and-potential-square):
\[
\mathcal B_{N,L}(g):=
\sum_{|z|\le LN}
\left(E_H^{\mathrm f}[U_N(g)\sigma_{(1,z)}]\right)^2=o(N).
\tag{33}
\]
Equations (32)–(33) give, uniformly for \(t\) in any fixed compact interval,
\[
\boxed{
\sum_{|z|\le LN}|m_{N,t}(z+e)-m_{N,t}(z)|^2
\le\frac{t^2}{N^2}\mathcal B_{N,L}(g)
=o(t^2/N).
}
\tag{34}
\]
The displayed little-oh has a coefficient independent of \(t\); at \(t=0\) both sides vanish. Linearization gives the same bound without \(t^2\) for the boundary potential \(E_H^{\mathrm f}[U_N(f)\sigma_{(1,z)}]\). This avoids summing separate translated seam estimates, which would give only \(O(1)\) over a patch of width \(O(N)\). It also applies when the source has no reflection symmetry.

A small decaying weight permits a full-plane version. Fix any weight exponent \(\eta>0\), independent of the magnetic parameter \(t\), and set \(w_\eta(y)=(1+|y|)^{-\eta}\). If \(g\) is a fixed compact envelope, the infrared bound gives
\[
F_{N,g}(z):=E_H^{\mathrm f}[U_N(g)\sigma_{(1,z)}]
\le C_g\frac{\sqrt N}{|z|}
\quad\text{for }|z|\ge LN
\]
once \(L\) exceeds a fixed source radius. Therefore
\[
\frac1N\sum_{|z|>LN}w_\eta(z/N)F_{N,g}(z)^2
\le C_{g,\eta}L^{-\eta}.
\]
First use (33) on a fixed patch, then send \(L\) to infinity. This proves
\[
\boxed{
\sum_{z\in\mathbb Z^2}w_\eta(z/N)F_{N,g}(z)^2=o(N).
}
\tag{35}
\]
Interpolating between zero field and \(tU_N(f)\) also gives \(|m_{N,t}(z)|\le |t|F_{N,g_0}(z)\), where \(g_0\ge|f|\) is a positive smooth envelope. Combining this with (32) and (35) yields
\[
\boxed{
\begin{aligned}
\sum_z w_\eta(z/N)|m_{N,t}(z)|^2&=o(t^2N),\\
\sum_z w_\eta(z/N)|m_{N,t}(z+e)-m_{N,t}(z)|^2
&=o(t^2/N).
\end{aligned}}
\tag{36}
\]
Both errors are uniform in any compact magnetic interval.

One interpretation uses the piecewise bilinear interpolation \(v_{N,t}\) on the grid \(N^{-1}\mathbb Z^2\), with vertex values \(v_{N,t}(z/N)=\sqrt N\,m_{N,t}(z)\). Neighboring-cell weights are uniformly comparable. Its weighted squared \(L^2\) norm is at most \(C/N\) times the first sum in (36), and its weighted squared gradient norm is at most \(CN\) times the sum of the two tangential difference budgets. Consequently
\[
\boxed{
\sup_{|t|\le T}
\int_{\mathbb R^2}w_\eta(y)
\left(|v_{N,t}(y)|^2+|\nabla v_{N,t}(y)|^2\right)\,dy
\longrightarrow0.
}
\tag{37}
\]
This is strong weighted \(H^1\) convergence of the actual tilted mean profile. It is not a statement about the regularity of the random boundary spin field.

There is a direct strengthened form for the original-state nonlinear seam means themselves. For each integer \(a\), let \(\vartheta_a(x_1,x_2,x_3)=(x_1,2a+1-x_2,x_3)\), put \(A_{N,a}=U_N(f)-U_N(f)\circ\vartheta_a\), and write
\[
\widetilde m_{N,a,t}(z_3)
=E_{H,tA_{N,a}}^{\mathrm f}\sigma_{(1,a+1,z_3)}
\]
Reflection and spin flip make the mean at \((1,a,z_3)\) its negative. Apply the source-translation proof of (32) to \(A_{N,a}\). A single derivative envelope \(g\) for \(f\), together with its reflection, gives
\[
2|\widetilde m_{N,a,t}(z_3)|
\le\frac{|t|}{N}
\left[F_{N,g}(a+1,z_3)+F_{N,g}(a,z_3)\right].
\]
The reflected envelope at one endpoint is exactly the original envelope at the other. This holds uniformly in every seam position \(a\) and for every real \(t\), since DSS is uniform in the external field. Set
\(\epsilon_N(\eta)=N^{-1}\sum_z w_\eta(z/N)F_{N,g}(z)^2\to0\).
Summing over both tangent coordinates and using (35) proves
\[
\boxed{
\sum_{a,z_3\in\mathbb Z}
w_\eta((a+1,z_3)/N)
|\widetilde m_{N,a,t}(z_3)|^2
\le C_\eta\frac{t^2}{N}\epsilon_N(\eta),
}
\tag{38}
\]
for all \(t\in\mathbb R\). In particular the left side tends to zero uniformly even for \(|t|\le\sqrt N\). Each seam here has its own reflected source, and every expectation is in the original free law with that source's own normalizer. The growing-window statement concerns these means; it makes no claim of magnetic-experiment equivalence or a Gaussian normalizer on that window. Tangential translation is no longer a symmetry along the weakened-seam interpolation, so (38) does not replace or improve the complete fourth-response integral in (30). No unweighted full-plane or normal-direction gradient estimate is asserted.

## Remaining interface

The crucial geometric restriction on the seam result is explicit: (25) is a one-dimensional seam in the two-dimensional boundary of a three-dimensional half-space. Deleting its edges leaves \(H_2\) intact, and enhancing them admits the disjoint one-layer realization; all stages share a reflection that preserves the domain. The two-dimensional normal interface in [the bulk correction](boundary-bulk-response.md#actual-reflected-interface) joins two whole half-spaces. Removing that interface does not leave the original connected domain outside a single thin boundary region. Equations (27)–(38) consequently do not make that interface remainder vanish and do not prove that the free Gaussian correction is harmonic or zero.

The added-layer construction, its finite-strength matching and seam consequences, and the nonlinear tangential gradient and weighted estimates were developed with the free-boundary investigator. The surface-gluing investigator supplied the nonlinear reflected identity and its field-path bound. The research lead identified that the seam can first be deleted within the same thin-domain sandwich, thereby paying the original-state endpoint as well. The source-normalizer and complete-experiment passages use the cited inherited comparisons. No independent review was organized. The proved progress is uniform stability under thin geometric boundary changes, a complete nonnegative finite-strength response budget on the reflected boundary seam, its nonlinear magnetization budget in the original free law, and the weighted tangential estimates (36)–(38); the free Dirichlet upper bound and the original scaling-limit target remain unresolved.
