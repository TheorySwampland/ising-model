# Native parity occupation, vacancy, and the thermal response threshold

Date: 2026-10-06. Current workspace baseline: `edef36a6c23d222c9aad3685d049849d67a16821`. This second native-geometry investigation keeps the single sourced parity component and the original source weights. It proves an exact vacancy identity and a finite response lower bound for its mean mass. A second-moment calculation then identifies the strength those bounds would need to prove a positive fourth defect. The required critical response estimate is not established.

The [pairing theorem](../../../../../../../critical-3d-ising-conformal-limit-2/msg/native-pairing.md) already compares direct native odd-component intersection with the physical fourth defect, within the sharp universal factor `2/3`. The question here is whether one can lower-bound that intersection using native occupation rather than replacing the component by a sourced-plus-sourceless union. Those two component laws remain distinct throughout.

## Original parity experiment

Let `H=(V,E)` be a finite free zero-field ferromagnetic Ising graph with finite nonnegative couplings `K_e`. Set `t_e=tanh K_e`, and write

\[
Z_H^{\mathrm{even}}=\sum_{\partial\eta=\varnothing}\prod_{e\in\eta}t_e,
\qquad
G_H(a,b)=\frac{1}{Z_H^{\mathrm{even}}}
 \sum_{\partial\eta=a\triangle b}\prod_{e\in\eta}t_e.
\tag{1}
\]

Here a parity graph is a subset of the original edges. Take a nonzero deterministic source `w_x>=0`, and put

\[
M_w=\sum_xw_x\sigma_x,\qquad V_H(w)=\mathbb E_H M_w^2.
\]

Choose ordered endpoints with probability `w_aw_bG_H(a,b)/V_H(w)`, then draw the parity graph with boundary `a triangle b` and its original weight in (1). Denote its component containing the marked vertex a by C and the resulting law by `Q_w^odd`. If `a=b`, the parity boundary cancels but its marked component is retained. If the endpoints are distinct, the component contains both by parity. This is exactly the odd marginal of the single sourced current in the pairing theorem.

For a vertex set S, `H\S` means the free induced graph after deleting S and every incident edge. The source is restricted to the surviving vertices. For an empty surviving source its variance is zero.

## Exact vacancy identity

Let `eta_0` have the sourceless parity law on H, with weights in (1). For a deterministic vertex set A, let `S_A(eta_0)` be the union of all components of `eta_0` that touch A, including isolated vertices of A.

**Proposition 1.** The original single-source component obeys

\[
\boxed{
Q_w^{\mathrm{odd}}(C\cap A=\varnothing)
 =\mathbb E_H^{\mathrm{even}}
 \frac{V_{H\setminus S_A(\eta_0)}(w)}{V_H(w)}.
}
\tag{2}
\]

The even parity graph on the right is sampled independently under its original sourceless law. No auxiliary positive-even current decoration is inserted into C.

**Proof.** Partition parity configurations according to the full collection of components touching A, including their internal edges. Call this fixed data `s`, and let S be its vertex set. Every edge crossing from S to its complement must be absent. Write `W(s)` for the product of the occupied internal-edge weights, together with the requirement that these are precisely the components touching A.

Under the even law, all internal degrees of s are even and the exterior is an unrestricted even parity graph on `H\S`. Thus the total even weight of this data is

\[
W(s)Z_{H\setminus S}^{\mathrm{even}}.
\]

For the event on the left of (2), both source marks are outside S. This includes coincident marks: if the repeated mark were in S, its marked component would meet A and the event would fail. The A-components are therefore still even, and the sum over the exterior parity graph and ordered source marks is

\[
W(s)Z_{H\setminus S}^{\mathrm{even}}V_{H\setminus S}(w).
\]

Sum over the same internal data and divide by `Z_H^even V_H(w)`. This is exactly the right side of (2). The argument also covers `A=empty`, all zero-weight configurations, and disconnected H. ∎

Define the deterministic deletion loss

\[
\ell_H(S)=1-\frac{V_{H\setminus S}(w)}{V_H(w)}.
\]

Ferromagnetic correlation monotonicity and nonnegative source weights give `0<=ell_H(S)<=1` and monotonicity in S. Since `S_A` contains A, (2) implies

\[
\boxed{
Q_w^{\mathrm{odd}}(C\cap A\ne\varnothing)
 =\mathbb E_H^{\mathrm{even}}\ell_H(S_A)
 \ge\ell_H(A).
}
\tag{3}
\]

In particular, with `q_u=Q_w^odd(u in C)`,

\[
\boxed{q_u\ge\frac{V_H(w)-V_{H\setminus\{u\}}(w)}{V_H(w)}.}
\tag{4}
\]

This is a lower bound for the native parity component itself. The corresponding sourced-plus-sourceless one-point formula is an upper comparator and is not substituted for (4).

### The two-site difference has a sign obstruction

For vertices u,v, let `S_u,S_v` be their components in the same even parity graph. Applying (2) to the two singleton sets and their union gives the exact formula

\[
Q_w^{\mathrm{odd}}(u,v\in C)
 =\mathbb E_H^{\mathrm{even}}
 \frac{V_H-V_{H\setminus S_u}-V_{H\setminus S_v}
             +V_{H\setminus(S_u\cup S_v)}}{V_H}.
\tag{4a}
\]

Its integrand need not be nonnegative. On a four-cycle with uniform `t=tanh K>0`, place unit source weights at opposite vertices a,b and query the other two vertices u,v. In the empty even parity configuration, `S_u={u}`, `S_v={v}`. The correlations of a,b in the full graph, either single-deleted graph, and the double-deleted graph are respectively `2t^2/(1+t^4)`, `t^2`, and zero. Thus the numerator in (4a) equals `-4t^6/(1+t^4)<0`. The only other even configuration is the full cycle, of weight `t^4`, where the numerator equals `V_H`. Averaging gives the positive answer `2t^4/[(1+t^4)V_H]`, also obtained by direct sourced-parity enumeration. Therefore the vacancy identity does not supply a pointwise positive mixed-deletion integrand or a submodularity argument for a sharper two-visit bound.

## Local response lower bound

Fix an edge `e={u,v}` with positive coupling K and let `H\e` delete only this edge, retaining all vertices and source weights. Set

\[
t=\tanh K,\quad g_0=G_{H\setminus e}(u,v),\quad
V_0=V_{H\setminus e}(w),\quad
A_0=\mathbb E_{H\setminus e}[M_w^2\sigma_u\sigma_v].
\]

Binary reweighting by `1+t sigma_u sigma_v` gives

\[
V_H=\frac{V_0+tA_0}{1+tg_0},\qquad
\operatorname{Cov}_H(M_w^2,\sigma_u\sigma_v)
 =\frac{(1-t^2)(A_0-V_0g_0)}{(1+tg_0)^2}.
\]

Consequently the exact bond-deletion response is

\[
\boxed{
V_H-V_{H\setminus e}
 =\frac{t(1+tg_0)}{1-t^2}
   \operatorname{Cov}_H(M_w^2,\sigma_u\sigma_v)
 =\frac{t}{1-tG_H(u,v)}
   \operatorname{Cov}_H(M_w^2,\sigma_u\sigma_v).
}
\tag{5}
\]

GKS gives nonnegative covariance and `g_0>=0`. Deleting u or v removes at least the edge e and discards additional nonnegative source contributions. Therefore (4) and (5) show

\[
\boxed{
q_u,q_v\ge
\frac{t}{(1-t^2)V_H}
 \operatorname{Cov}_H(M_w^2,\sigma_u\sigma_v).
}
\tag{6}
\]

For a cubic-lattice vertex region D in a finite outer graph with uniform coupling beta, put

\[
L_D=\mathbb E_{Q_w^{\mathrm{odd}}}|C\cap D|,
\qquad
\mathcal T_D=\frac1{V_H}
 \sum_{e=\{u,v\}\subset D}
 \operatorname{Cov}_H(M_w^2,\sigma_u\sigma_v).
\]

At each vertex at most six internal edges occur. Sum (6) over both endpoints and use this degree bound to obtain

\[
\boxed{
L_D\ge c_\beta\mathcal T_D,
\qquad c_\beta=\frac{\tanh\beta}{3(1-\tanh^2\beta)}.
}
\tag{7}
\]

The exact factor `1+t g_0` can be retained edge by edge for an improvement. In particular, each `q_u` dominates the maximum over its incident edges of the exact response (5), divided by `V_H`. More generally one may assign nonnegative edge weights whose incident sum at each vertex is at most one; summing the two endpoint bounds with those weights avoids replacing every degree by six.

The observable `mathcal T_D` has an exact meaning: increase all internal couplings in D by the same infinitesimal amount, keep the source and every other coupling fixed, and differentiate `log V_H(w)`. Equation (7) is a response identity and counting estimate at the original coupling; it does not change the temperature in the actual source experiment.

## Native second moment

Set `F_u=E_H[M_w sigma_u]` and let `q_uv=Q_w^odd(u,v in C)`. Couple a sourced current to an independent sourceless current. Its odd marked component is contained in the marked component of their union. The exact augmented one-visit identity and augmented two-visit inequality therefore give

\[
q_u\le\frac{F_u^2}{V_H},\qquad
q_{uv}\le\frac{2G_H(u,v)F_uF_v}{V_H}.
\tag{8}
\]

The second inequality includes repeated vertices; it need not be sharp on that diagonal. Its primary input is Aizenman–Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Proposition A.3, equations (A.10)–(A.13). The inherited [source-cluster collision note](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/source-cluster-collision.md) records the exact source smearing and the distinction between the two component laws. Only the upper bound is transferred to the native law here.

Replacing its augmented factors by native occupations is not a valid general improvement. On the homogeneous path with vertices `0,...,L`, set `w_0=w_L=1` and all other weights to zero. For distinct interior u,v, the native odd component hits either interior vertex exactly when the two source marks differ. Thus `q_u=q_v=q_uv=t^L/(1+t^L)`, while `G_H(u,v)=t^{|u-v|}`. An asserted graph-uniform bound `q_uv<=C G_H(u,v) sqrt(q_uq_v)` would force `1<=C t^{|u-v|}`. Long paths at any fixed `0<t<1` contradict this. The source is sparse and the graph is a path, so this observation does not exclude a sharper statement with genuine diffuse-source or critical cubic assumptions.

Draw two independent native components `C_1,C_2`, using the same source law, and put

\[
X_D=|C_1\cap C_2\cap D|,
\quad A_D^{\mathrm{odd}}=\sum_{u\in D}q_u^2,
\quad r_u=F_u^2,
\quad B_D=\|(G_H(u,v)^2)_{u,v\in D}\|_{\mathrm{op}}.
\]

Independence and (8) imply

\[
\mathbb EX_D=A_D^{\mathrm{odd}},\qquad
\mathbb EX_D^2=\sum_{u,v\in D}q_{uv}^2
 \le\frac4{V_H^2}r^{\mathsf T}(G_H^2|_D)r
 \le\frac{4B_D}{V_H^2}\sum_{u\in D}F_u^4.
\tag{9}
\]

Here `G_H^2|_D` denotes the entrywise square matrix, which is positive semidefinite by the independent-replica representation. If `A_D^odd>0`, the second-moment inequality gives the exact sufficient bound

\[
\boxed{
\theta_{\mathrm{odd,int}}
 \ge P(X_D>0)
 \ge\frac{V_H^2(A_D^{\mathrm{odd}})^2}
 {4r^{\mathsf T}(G_H^2|_D)r}
 \ge\frac{V_H^2 L_D^4}
 {4|D|^2B_D\sum_{u\in D}F_u^4}.
}
\tag{10}
\]

The last step is Cauchy–Schwarz, `A_D^odd>=L_D^2/|D|`. If D is empty or the numerator vanishes, the lower bound is read as zero. Every native intersection supplies physical union meeting, so (10) is also a lower bound for the original normalized fourth defect

\[
\delta_w=\frac{3V_H^2-\mathbb E_HM_w^4}{2V_H^2}.
\]

The pairing theorem supplies the converse comparison `theta_odd,int>=(2/3)delta_w`, but that converse is not needed to prove (10).

### Weighted form

For arbitrary `h_u>=0` supported on D, apply the same argument to `sum_u h_u 1_{u in C_1 intersect C_2}`. With `v_u=h_uF_u^2`,

\[
\boxed{
\theta_{\mathrm{odd,int}}
 \ge\frac{V_H^2(\sum_u h_uq_u^2)^2}
 {4v^{\mathsf T}(G_H^2|_D)v}.
}
\tag{11}
\]

The bound is read as zero when its numerator vanishes. One may replace each `q_u` in the numerator by its deterministic deletion lower bound (4). This is an explicit finite lower bound using only deterministic induced-graph variances and the original two-point kernel. Optimizing over nonnegative h is legitimate. An unconstrained inverse-matrix formula or a signed choice of h does not follow from this nonnegative-overlap argument.

### A sparse capacity alternative

The total-mass condition obtained from (10) is sufficient but is not intrinsic to the weighted bound. For a deterministic subset `S subset D`, define the nonnegative capacity

\[
\operatorname{Cap}_{G^2}(S)
 =\sup_{\substack{h\ge0,\ h\not\equiv0\\\operatorname{supp}h\subset S}}
 \frac{(\sum_u h_u)^2}{\sum_{u,v}h_uG_H(u,v)^2h_v}.
\]

Set `Cap_{G^2}(empty)=0`. Suppose on S that `q_u>=kappa a` and `F_u^2/V_H<=A a`, for some positive a, kappa and A. Nonnegative matrix entries and (11) give

\[
\boxed{
\theta_{\mathrm{odd,int}}
 \ge\frac{\kappa^4a^2}{4A^2}
       \operatorname{Cap}_{G^2}(S).
}
\tag{11a}
\]

Indeed, the numerator in (11) is at least `V_H^2 kappa^4 a^4 (sum h)^2`, and its denominator is at most `4A^2 a^2 V_H^2 h^T G^2 h`. This argument can use the deletion lower bound (4) to certify the good sites.

For an explicit conditional calibration, assume `G_H(u,v)<=C(1+|u-v|)^{-p}`, with `1<p<3/2`, on a cubic region of side comparable to N. Let S be a regular grid with `k` points in each direction, where `k` has order `N^{2p/3}`. Its cardinality m has order `N^{2p}`, and its spacing has order `ell=N^{1-2p/3}`. Shell counting gives

\[
\sup_{u\in S}\sum_{v\in S}G_H(u,v)^2
 \le1+C\ell^{-2p}k^{3-2p}\le C'.
\]

The constant test `h=1_S` therefore proves `Cap_{G^2}(S)>=c m`. If the native lower bound `q_u>=kappa N^{-p}` and the upper bound `F_u^2/V_H<=A N^{-p}` hold just on this grid, (11a) gives a positive constant intersection bound. These hypotheses only demand native lower occupation on the grid whose summed lower bound has order `N^p`; they do not demand a total-mass lower bound of order `N^{3-p}`. The grid construction is deterministic and uses no sampled current information. Establishing the native good-site lower bound in the critical model is still missing. The covariance envelope or the known augmented occupation alone does not establish it.

## What the critical estimate would require

Take the original critical coupling and the prescribed nonnegative smooth source `w_{N,x}=f(x/N)`. Let `D_N` be a fixed macroscopic cube, with `|D_N|<=C N^3`. In an actual finite outer free box suppose, with constants uniform in the outer volume and N, that a positive scale `chi_N` satisfies

\[
V_N\ge cN^3\chi_N,\qquad
\sup_{u\in D_N}F_{N,u}\le C\chi_N.
\tag{12}
\]

These are explicit hypotheses for this reduction, not new bounds proved for the critical model. Let `B_N` be the bubble matrix norm in (9), and let `L_N` be the native mass in (7). Equation (10) yields

\[
\boxed{
\delta_N\ge\theta_{N,\mathrm{odd,int}}
 \ge c\frac{L_N^4}{N^3\chi_N^2B_N}
 \ge c\frac{\mathcal T_{D_N}^4}{N^3\chi_N^2B_N}.
}
\tag{13}
\]

The constants absorb the fixed positive `c_beta_c`. Thus one sufficient condition is

\[
\boxed{
L_N\gtrsim\chi_N\quad\text{and}\quad
\chi_N^2\gtrsim N^3B_N.
}
\tag{14}
\]

The response estimate `mathcal T_D_N gtrsim chi_N` would imply the first condition. Neither condition in (14), nor that stronger response estimate, is asserted unconditionally here. The sparse criterion (11a) is an alternative that does not require this total-mass fraction. In particular, the augmented component has expected mass `sum F_u^2/V`; that quantity is not `L_N`. Substituting it for `L_N` would erase the very native lower bound being sought.

For calibration, assume a uniform power envelope and matching source bounds with `G(x,y)` of order `|x-y|^{-p}` on the needed scales, where `1<p<3/2`. Then `chi_N` has order `N^{3-p}`, and a row-sum estimate gives `B_N<=C N^{3-2p}`. These exponents balance the second condition in (14). The remaining mass threshold is still `L_N` of order `chi_N`; a merely diverging `L_N` is insufficient for this second-moment bound. This calibration assumes the power information; it does not derive the exponent or its existence. At `p=3/2` the bubble upper bound carries a logarithm, and for `p>3/2` it is bounded. This particular estimate then no longer yields a constant lower bound from `L_N` merely of order `chi_N`.

The thermal criterion can also be compared to its elementary upper bound. The four-spin Lebowitz inequality gives

\[
\operatorname{Cov}_H(M_w^2,\sigma_u\sigma_v)\le2F_uF_v.
\]

Under (12), summing over the internal edges shows `mathcal T_D_N<=C chi_N`. Hence the proposed sufficient response lower bound asks for a fixed fraction of the available local quadratic response. Gaussian convergence against fixed smooth tests alone does not justify this saturation for neighboring microscopic spins. This is an actual missing local estimate, not a consequence of the smooth fourth-moment limit.

### Exact critical state and order of limits

All identities (2)–(11) hold in every genuine outer free box at the original coupling. At fixed N, source moments, two-point functions, deterministic finite deletion variances, and each covariance appearing in (7) converge as the outer box grows. The deletion variances refer to the same free exhaustion with the indicated vertices removed. A positive uniform estimate in (13) would therefore pass to the prescribed infinite critical free state through its moment definition. Equivalently, the [pairing note](../../../../../../../critical-3d-ising-conformal-limit-2/msg/native-pairing.md) proves convergence of the actual native nonlocal intersection event by its finite-source current limit and cylinder escape argument. No source-scale/outer-volume interchange, uniform escape radius, or replacement of the outer graph by `D_N` is used here.

## Assessment and review

The subsequent [weighted response theorem](../../../../../../../critical-3d-ising-conformal-limit-2/msg/native-weighted-response.md) contracts a classical local four-spin inequality in genuine finite free graphs and combines it with (6). Under two-sided critical power bounds, it proves a weighted native mean at least \(cN^p\) for \(1<p<3/2\). At \(p=3/2\), its tail estimate localizes the mean to a fixed multiple of the source scale, giving \(L_{RN}\ge cN^{3/2}/\log N\); substitution into (10) yields \(\delta_N\ge c/(\log N)^5\). These are conditional critical estimates, not the positive intersection constant sought here. The [independent review](../../../../../../../critical-3d-ising-conformal-limit-2/msg/native-weighted-response-review.md) and [primary-scope audit](../../../../../../../critical-3d-ising-conformal-limit-2/msg/native-response-scope-review.md) check that extension.

The later native component Laplace comparison, with [independent review](../../../../../../../critical-3d-ising-conformal-limit-2/msg/native-component-laplace-review.md), strengthens the response statement beyond a mean bound. Multiplying the high-temperature parameters on a deterministic edge set by \(s\) gives \(\mathbb E s^{M_F}\le V_H(s)/V_H(1)\) for its edge count in the original marked component. A fixed fractional variance drop therefore forces a nonvanishing mass quantile. The [offcritical follow-up](../../../../../../../critical-3d-ising-conformal-limit-2/msg/native-offcritical-mass.md), with [independent review](../../../../../../../critical-3d-ising-conformal-limit-2/msg/native-offcritical-mass-review.md), proves a conditional global drop and a total native mass quantile of order \(N^p\), or \(N^{3/2}/\log N\) at the endpoint. It does not localize that quantile or supply the stronger scale assumption in (14).

The exact vacancy law is a new usable bridge from native parity occupation to deterministic deletion response. It provides a finite source-preserving lower bound and identifies a concrete thermal quantity that would make a standard second-moment method succeed. It does not presently establish that quantity at growing critical scales. The inherited upper two-visit estimate may also be too coarse for native components whose mean mass is appreciably smaller than the augmented mean; a sharper genuinely native joint-visit estimate would be a different way forward.

The [complete independent review](../../../../../../../critical-3d-ising-conformal-limit-2/msg/native-capacity-review.md) passed the vacancy factorization, repeated-mark convention, source restriction, exact edge response, degree-six constant, second-moment reduction, capacity corollary, both explicit obstructions, and critical-state passage. The coordinator also checked the main response and second-moment formulas. The primary source for the augmented visit estimate is identified above and was checked directly; the new identities have complete finite proofs here. No computation, simulation, literature fit, or proof assistant is used as evidence for a critical lower bound. No part of this note resolves pure-power normalization, full field convergence, non-Gaussianity, or conformal covariance of the target model.
