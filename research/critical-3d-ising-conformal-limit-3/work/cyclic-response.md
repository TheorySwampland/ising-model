# Positive cyclic response by bond conditioning

Date: 2026-10-12. Continuation baseline: \(\texttt{b17d894d}\). The [entry](../ENTRY.md) was reread in full. The [cyclic variance allocation](collective-response.md) supplies variance-carrying cyclic restoration steps but leaves their connected fourth response uncontrolled. This note proves a positive finite cyclic response inequality by conditioning on the endpoint spin product. Its exact remainder is nonnegative and, at criticality, carries asymptotically the entire fourth deficit.

The normalized signed fourth-cumulant comparison is inherited from the defect unit's [clock response theorem, equation (2)](../../critical-3d-ising-conformal-limit-defect/work/clock-response-comparison.md#setup). No mixed sixth-cumulant sign is used. The quantitative source-scale lower bound remains open.

## Finite conditioning theorem

Let \(J\ge0\) be finite zero-field Ising couplings on a finite graph, and let \(M=\sum_xw_x\sigma_x\) with \(w_x\ge0\). For distinct vertices \(u,v\), an absent edge is allowed and has \(J_{uv}=0\). Put

\[
 E=\sigma_u\sigma_v,\qquad g=\mathbb E_JE,\qquad
 p_\pm=\frac{1\pm g}{2},\qquad s=\frac{1-g^2}{2}.
 \tag{1}
\]

All finite couplings give \(0\le g<1\), so both conditional laws are defined. Their source variance and fourth deficit are

\[
 V_\pm=\mathbb E_J(M^2\mid E=\pm1),\qquad
 K_\pm=3V_\pm^2-\mathbb E_J(M^4\mid E=\pm1).
 \tag{2}
\]

The conditioned laws remain invariant under global spin flip, although the antialigned law need not be ferromagnetic after identification of the endpoints. Define

\[
 A=\operatorname{Cov}_J(M^2,E),\qquad
 C=\partial_{J_{uv}}[-\kappa_{4,J}(M)],\qquad
 \Delta V=V_+-V_-,\quad \Delta K=K_+-K_-.
 \tag{3}
\]

Then

\[
 \boxed{\begin{aligned}
 K_+&\ge |K_-|,\\
 A&=s\,\Delta V,\\
 C&=\frac{6g}{1-g^2}A^2+s\,\Delta K
       \ge\frac{6g}{1-g^2}A^2.
 \end{aligned}}
 \tag{4}
\]

Every \(K_\pm\) in (4) is computed with its own actual normalized conditional law. It is not a cumulant of an unnormalized restricted weight.

To prove the first line, replace \(\sigma_v=\eta\sigma_u\), where \(\eta\in\{+1,-1\}\), and retain \(u\) as the representative endpoint. On the graph with \(v\) removed, the resulting couplings and source coefficients are

\[
 J^\eta_{ux}=J_{ux}+\eta J_{vx}\quad(x\ne u,v),\qquad
 w^\eta_u=w_u+\eta w_v,
 \tag{5}
\]

with all other couplings and coefficients unchanged; missing interactions are zero. If \(\widehat Z_\eta\) is the partition function of this fused graph, the exact restricted partition function and probability are

\[
 Z(E=\eta)=e^{\eta J_{uv}}\widehat Z_\eta,\qquad
 p_\eta=\frac{e^{\eta J_{uv}}\widehat Z_\eta}
 {e^{J_{uv}}\widehat Z_++e^{-J_{uv}}\widehat Z_-}.
 \tag{6}
\]

Thus the normalized fused law is exactly the original conditional law. The factor involving \(J_{uv}\) is constant under the condition and cancels only within that conditional expectation.

The two fused systems satisfy

\[
 J^+\ge |J^-|,\qquad w^+\ge |w^-|.
 \tag{7}
\]

Write \(Q_L(x_1,x_2,x_3,x_4)=-\kappa_{4,L}(\sigma_{x_1},\sigma_{x_2},\sigma_{x_3},\sigma_{x_4})\). The inherited normalized clock comparison gives
\(|Q_{J^-}(x_1,\ldots,x_4)|\le Q_{J^+}(x_1,\ldots,x_4)\), including repeated labels. Expanding the signed source by multilinearity, taking absolute coefficients, and then using (7) proves

\[
 \begin{aligned}
 |K_-|
 &\le\sum_{x_1,\ldots,x_4}
       \prod_{i=1}^4|w^-_{x_i}|\,
       Q_{J^+}(x_1,\ldots,x_4)\\
 &\le\sum_{x_1,\ldots,x_4}
       \prod_{i=1}^4w^+_{x_i}\,
       Q_{J^+}(x_1,\ldots,x_4)=K_+.
 \end{aligned}
 \tag{8}
\]

No equality or cancellation between \(\widehat Z_+\) and \(\widehat Z_-\) is assumed.

For the remaining identities, let \(V=\mathbb E_JM^2\) and \(K=-\kappa_{4,J}(M)\). The two-component mixture gives

\[
 V=p_+V_++p_-V_-,\qquad
 K=p_+K_++p_-K_--3p_+p_-(\Delta V)^2.
 \tag{9}
\]

Changing only \(J_{uv}\) leaves both conditional laws fixed and gives
\(\partial_{J_{uv}}p_+=2p_+p_-=s\). Differentiating (9) therefore yields

\[
 A=s\Delta V,\qquad
 C=s\bigl[\Delta K+3g(\Delta V)^2\bigr].
 \tag{10}
\]

Substitution of the first identity proves (4). GKS gives \(A\ge0\), and (8) gives \(\Delta K\ge0\). If \(A=0\), equation (4) still holds without division.

For a path of \(\ell\) already present edges, each of coupling \(\beta_c\), joining \(u\) to \(v\), GKS comparison gives \(g\ge t^\ell\), where \(t=\tanh\beta_c\). In particular an absent edge closing an existing plaquette satisfies

\[
 C\ge 6t^3A^2.
 \tag{11}
\]

This is a strictly positive cyclic certificate when \(A>0\). Its size is quadratic in the local variance derivative.

## Critical contrast allocation

Use the source, cube, and native restoration path of [the collective allocation](collective-boundary.md):

\[
 M_N=\sum_xw_{N,x}\sigma_x,\qquad
 0\le w_{N,x}\le a_0,\quad
 \operatorname{supp}w_N\subseteq\Lambda_N,\quad
 \sum_xw_{N,x}\ge\kappa N^3,
 \qquad K_N=2\delta_NV_N^2.
 \tag{12}
\]

Delete every edge incident to a containing cube \(Q_N\), then restore them in any deterministic order. Each changed edge is absent immediately before its one restoration. All quantities below are evaluated in that current background, retaining the original source \(M_N\). Set

\[
 \varepsilon_e=\frac{t}{1+tg_e},\qquad
 L_e=\varepsilon_e A_e,\qquad
 \mathcal Q_e=\frac{6g_e}{1-g_e^2}A_e^2,\qquad
 \mathcal R_e=\frac{1-g_e^2}{2}(K_{e,+}-K_{e,-}).
 \tag{13}
\]

Equation (4) gives \(C_e=\mathcal Q_e+\mathcal R_e\), with both terms nonnegative. The exact finite restoration identity becomes

\[
 \boxed{\displaystyle
 K_N=2\sum_xw_{N,x}^4+
       \sum_e\varepsilon_e\mathcal R_e+
       \sum_e\varepsilon_e\mathcal Q_e+
       3\sum_eL_e^2.}
 \tag{14}
\]

The local cyclic term cannot exceed the established quadratic allocation ceiling. Indeed, when the native edge \(uv\) is absent, \(u\) has at most five incident couplings, all at most \(\beta_c\). Conditioning on all other spins gives

\[
 g_e\le g_*:=\tanh(5\beta_c)<1,\qquad
 \frac{t}{1+t}\le\varepsilon_e\le t.
 \tag{15}
\]

Consequently

\[
 0\le\sum_e\varepsilon_e\mathcal Q_e
 \le C\sum_eL_e^2
 \le C V_N^2\,\frac{\chi_N}{N^3}.
 \tag{16}
\]

The last inequality is the order-uniform bound already proved in [the quadratic allocation estimate](collective-boundary.md#critical-ceiling-for-the-quadratic-allocation). Using also \(V_N\asymp N^3\chi_N\), the initial independent-spin deficit is bounded by the same right-hand side. Hence

\[
 \boxed{\displaystyle
 0\le1-\frac{\sum_e\varepsilon_e\mathcal R_e}{K_N}
 \le C\frac{\chi_N}{N^3\delta_N}\longrightarrow0.}
 \tag{17}
\]

The convergence follows from the already established [unconditional amplification](current-route.md#unconditional-amplification), \(\delta_NN^3/\chi_N\to\infty\), and is uniform over all restoration orders.

Thus the exact nonnegative conditional-defect contrasts in (13) carry \(1-o(1)\) of the entire raw fourth deficit. The result identifies which part survives the critical allocation ceiling; it does not lower-bound the total by a positive multiple of \(V_N^2\).

## A plaquette fill after a spanning tree

There is a deterministic restoration order for which every cyclic step satisfies \(g_e\ge t^3\), while the cyclic steps carry asymptotically all variance gain and fourth deficit. Translate the cube to \(Q_N=\{0,\ldots,m-1\}^3\), with \(m\asymp N\), and take this internal spanning tree:

* All edges in the first coordinate direction.
* The second-coordinate edges in the plane \(x=0\).
* The third-coordinate edges on the line \(x=y=0\).

Every vertex is connected to the origin by a unique path through these pieces, and their total number of edges is \(m^3-1\). Restore this tree first, followed by one chosen crossing edge from the cube to the exterior. All these steps are bridges, and the single crossing edge does not change the source marginal because the exterior has no source and is spin-flip symmetric.

Next fill the remaining second-coordinate edges, plane by plane in \(z\), in increasing order of \(x=1,\ldots,m-1\). Each new edge has a three-edge alternative path using the corresponding already present edge at \(x-1\) and two first-coordinate edges. All \(xy\)-planes are now full. For each adjacent pair of \(z\)-planes, the crossing third-coordinate edge at \((x,y)=(0,0)\) is already in the tree. Add all its parallel edges in any order that grows a connected set of locations in the \(xy\)-grid from \((0,0)\). An already added neighboring parallel edge and the two full-plane edges again supply a three-edge alternative path.

It remains to restore the other edges crossing the boundary of \(Q_N\). Within any one face, two crossing edges based at neighboring face vertices belong to a plaquette whose other two edges are respectively inside the cube and outside the cube. Both of those other edges are already present. Neighboring perpendicular faces can be joined at any shared cube edge: the two outward crossing edges based at the same vertex belong to a plaquette whose other two edges lie wholly outside the cube. Thus the graph of crossing edges, with adjacency given by either type of plaquette, is connected: each face grid is connected, and the six face grids are connected through their shared cube edges. Start from the initially chosen crossing edge and fill this graph along a rooted spanning tree. Each new crossing edge then closes an existing three-edge path.

This construction restores every deleted edge exactly once. The first phase is the same spanning-tree-first phase as in [the cyclic concentration theorem](collective-response.md#one-order-concentrating-both-allocations-on-cycles). Its source variance and fourth deficit are both \(O(N^3)\). Every subsequent edge is cyclic and closes a plaquette, so

\[
 \sum_{e\ {\rm cyclic}}L_e=[1-o(1)]V_N,\qquad
 \sum_{e\ {\rm cyclic}}\varepsilon_e\mathcal R_e=[1-o(1)]K_N,
 \qquad g_e\ge t^3\quad(e\ {\rm cyclic}).
 \tag{18}
\]

The second conclusion follows from (14), the \(O(N^3)\) initial tree deficit, and (16). It has the original source normalization throughout; short cycles do not overcome the quadratic ceiling.

## Remaining source-scale estimate

Whenever \(A_e>0\), the exact response quotient is

\[
 \boxed{\displaystyle
 \frac{C_e}{A_e}
 =\frac{6g_eA_e}{1-g_e^2}
   +\frac{K_{e,+}-K_{e,-}}{V_{e,+}-V_{e,-}}.}
 \tag{19}
\]

The first term is uniformly \(O(\chi_N^2)=o(V_N)\): the previous source-potential estimate gives \(A_e\le C\chi_N^2\), (15) bounds its prefactor, and \(\chi_N/N^3\to0\). Therefore the still missing lower bound \(C_e\ge cV_NA_e\) on a variance-carrying set requires a conditional contrast of source-scale size,

\[
 \frac{K_{e,+}-K_{e,-}}{V_{e,+}-V_{e,-}}\ge c'V_N,
 \tag{20}
\]

up to the negligible first term in (19). Conversely, (20) on a set with \(\sum_eL_e\ge\eta V_N\) would give \(\delta_N\ge c'\eta/2\) directly from (14).

The sign \(K_{e,+}-K_{e,-}\ge0\), its collective exhaustion (17), and the plaquette construction (18) are proved. No lower bound (20), general mixed sixth-cumulant sign, or positive diffuse Binder floor has been proved here.

## Conditional small-defect consequence

The same comparison shows why asymptotic Gaussian behavior under either single-bond condition would not settle (20). Uniformly over all restoration steps,

\[
 |V_{e,\pm}-V_{\rm before}|\le C\chi_N^2,\qquad
 |K_{e,-}|\le K_{e,+}\le t^{-2}K_N.
 \tag{21}
\]

The variance statement follows from
\(V_{e,+}-V_{\rm before}=A_e/(1+g_e)\) and
\(V_{e,-}-V_{\rm before}=-A_e/(1-g_e)\), together with (15). To prove the deficit bound, raise this one edge from \(\beta_c\) to \(+\infty\); its limiting source law is the aligned conditional law. The inherited [finite weakening estimate, equation (9)](../../critical-3d-ising-conformal-limit-defect/work/clock-response-comparison.md#finite-weakening-and-current-intensity) gives

\[
 K_{\rm after}\ge
 \left[\frac{t(1+g_e)}{1+tg_e}\right]^2K_{e,+}
 \ge t^2K_{e,+}.
 \tag{22}
\]

Raw fourth-deficit monotonicity gives \(K_{\rm after}\le K_N\), and (8) bounds the antialigned deficit.

For a fixed \(\theta>0\), consider only steps with \(V_{\rm before}\ge\theta V_N\), and write
\(X=M_N/\sqrt{V_N}\), \(v=V_{\rm before}/V_N\), and \(\rho_N=\chi_N/N^3\). Both conditional variances are then comparable to \(V_N\), and

\[
 \left|\mathbb E(e^{zX}\mid E_e=\pm1)-e^{vz^2/2}\right|
 \le C\bigl(\delta_N|z|^4+\rho_N|z|^2\bigr)e^{C|z|^2},
 \qquad z\in\mathbb C.
 \tag{23}
\]

Here the constants are independent of the step and the deterministic order. For the proof, the positive-source Lee–Yang estimate already used in [the source-response bound](spherical-response.md#all-order-positive-envelope-estimate) gives
\[
 \left|\mathbb Ee^{zY}-e^{\operatorname{Var}(Y)z^2/2}\right|
 \le\frac{-\kappa_4(Y)}{24}|z|^4
       e^{\operatorname{Var}(Y)|z|^2/2}
 \tag{24}
\]
for the unconditioned current law and the aligned fused law separately. Their normalized deficits are \(O(\delta_N)\) by monotonicity and (21), and their normalized variances differ by \(O(\rho_N)\). This proves (23) for the aligned law. For the antialigned law use the exact mixture
\(\mathbb Ee^{zX}=p_+\mathbb E(e^{zX}\mid E_e=+1)+p_-\mathbb E(e^{zX}\mid E_e=-1)\), with \(p_-\ge(1-g_*)/2\). No Lee–Yang assertion for the signed fused law is needed.

Along a hypothetical \(\delta_N\to0\) sequence, (23) gives a Gaussian approximation for this single source under either bond condition, with the same current variance \(v\). However, (21) only makes the two normalized contrasts small separately:
\(\Delta K/V_N^2=O(\delta_N)\) and \(\Delta V/V_N=O(\rho_N)\). It gives no lower control of their quotient in (20), and the known \(\delta_N/\rho_N\to\infty\) leaves that quotient unconstrained at source scale. This is a scalar conditional consequence, not a construction or convergence claim for the full field.

All statements first hold in a finite outer free box containing the cube and an exterior shell. Conditioning on \(E=\pm1\) is a bounded local operation with probabilities uniformly bounded away from zero by (15). The conditional source moments, finite local tilts, and undivided inequalities therefore pass to the prescribed infinite critical state by fixed-\(N\) exhaustion before \(N\to\infty\). No infinite partition function or conditioned infinite current law is introduced.
