# Bayesian pinning and disagreement geometry

Date: 2026-10-06. This note retains the actual posterior law in the native slab-screening problem. It gives an exact disagreement representation, two obstructions to simpler replica or overlap replacement laws, and a separate failure of the actual shape law's FKG lattice condition in the native infinite critical state. The latter uses a finite coordinate-conditioning event. It does not prove or disprove a macroscopic screening estimate.

The finite identities and the native strictness argument passed an [independent mathematical review](posterior-disagreement-review.md).

The agreement/disagreement rotation and the free Ising/FK law at doubled couplings are inherited from [the adaptive overlap calculation](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/adaptive-overlap-defect-certificates.md) and [its critical-state buffer argument](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/overlap-buffer-saturation.md). The additional content here is the posterior normalization, its preservation under actual Bayesian averaging, and the native two-pin and shape obstructions below. The channel reduction itself is already in [the slab channel comparison](slab-channel-comparison.md).

## Exact posterior geometry

Let \(\mu\) be the zero-field Ising measure on a finite graph \(\Lambda\), with finite nonnegative pair couplings \(J_{uv}\). Write \(Z_H(J,h)\) for the partition function on the induced graph \(H\), with free boundary and fields \(h\). An empty induced graph has partition function one. For two independent replicas of the same posterior, put

\[
D=\{x:\sigma_x\ne\tau_x\},\qquad
\zeta_x=\frac{\sigma_x-\tau_x}{2},\qquad
\eta_x=\frac{\sigma_x+\tau_x}{2}.
\tag{1}
\]

The nonzero coordinates of \(\zeta\) are on \(D\), and those of \(\eta\) are on \(D^c\). The sum of the two Hamiltonians has no edge term between \(D\) and \(D^c\). At any fixed signed field \(h\), its restriction to \(D\) has couplings \(2J\) and zero field; its restriction to \(D^c\) has couplings \(2J\) and field \(2h\). Consequently

\[
\rho_h(D)
=\frac{Z_D(2J,0)Z_{D^c}(2J,2h)}{Z_\Lambda(J,h)^2},
\qquad
\mathcal L(\zeta_D\mid D,h)=\mu^f_{D,2J,0}.
\tag{2}
\]

There is no omitted multiplicity: specifying \(D,\zeta_D,\eta_{D^c}\) specifies the ordered replica pair bijectively. The two induced spin systems are conditionally independent.

For exact reveals of a fixed set \(A\), let \(b\in\{-1,1\}^A\) be the revealed values and let \(Z_H^b(J)\) sum the full induced-graph Ising weight with the spins in \(A\subset H\) fixed to \(b\). This convention includes every edge with both endpoints pinned. Then

\[
\rho_{A,b}(D)
=\mathbf 1_{\{D\cap A=\varnothing\}}
\frac{Z_D(2J,0)Z_{D^c}^{b}(2J)}{Z_\Lambda^{b}(J)^2}.
\tag{3}
\]

The conditional disagreement-spin law in (2) still holds. In particular, all fields induced by the actual signed pin values are retained in the second partition function of (3).

If \(U=\sum_xw_x\sigma_x\) and \(V=\sum_yv_y\sigma_y\), the replica identity gives, at either fixed type of observation,

\[
\operatorname{Cov}(U,V\mid\text{record})
=2\,\mathbb E\left[
\sum_{x,y\in D}w_xv_yG^f_{D,2J}(x,y)
\,\middle|\,\text{record}\right].
\tag{4}
\]

Repeated sites remain in the sum, with \(G^f_{D,2J}(x,x)=1\). For nonnegative weights every summand is nonnegative. Equivalently, sample the free \(q=2\) FK model on \(D\), with edge probability \(1-e^{-4J_{uv}}\). The averaged covariance equals twice the weighted sum of connectivity probabilities in this disagreement FK graph, with the original coefficients \(w_xv_y\). Its graph shape must be sampled from (2) or (3).

## Bayesian averaging

Under an actual reveal record, \(b\) has its original marginal law \(\mu_A\). The averaged replica pair therefore has probability

\[
\mathsf B_A(\sigma,\tau)
=\frac{\mu(\sigma)\mu(\tau)
\mathbf 1_{\{\sigma_A=\tau_A\}}}
{\mu_A(\sigma_A)}.
\tag{5}
\]

Both of its individual replica marginals are exactly \(\mu\). Its total mass is one because the mass for a fixed shared value \(b\) is \(\mu_A(b)^2/\mu_A(b)=\mu_A(b)\). Averaging (3) gives the shape law

\[
\overline\rho_A(D)
=\mathbf 1_{\{D\cap A=\varnothing\}}
\frac{Z_D(2J,0)}{Z_\Lambda(J,0)}
\sum_b\frac{Z_{D^c}^{b}(2J)}{Z_\Lambda^{b}(J)}.
\tag{6}
\]

The conditional free disagreement-spin law survives this average, since its factor does not depend on \(b\). Formula (4) therefore survives too. An independent random reveal mask is handled by averaging these same identities over \(A\). The remaining inverse partition function in (6) cannot be dropped.

The same normalization issue occurs for Gaussian observations. For positive precisions \(s_i\) on an observed set, write the posterior field as \(h_i=s_i\sigma_i+\sqrt{s_i}Z_i\), and extend it by zero off that set. If \(\gamma_s\) is the centered product Gaussian law with variances \(s_i\), then its actual output law is

\[
\mathbb P(dh)
=e^{-\frac12\sum_i s_i}
\frac{Z_\Lambda(J,h)}{Z_\Lambda(J,0)}\,\gamma_s(dh).
\tag{7}
\]

Thus averaging the two-posterior-replica density leaves one inverse factor \(Z_\Lambda(J,h)^{-1}\). It does not produce the independent centered random-field ensemble. Zero-precision coordinates can simply be omitted.

## Native failure of the ferromagnetic replica comparison

Choose two distinct nonadjacent pins \(A=\{i,j\}\), and put \(g=G(i,j)\). Spin-flip symmetry gives

\[
\mu_A(b_i,b_j)=\frac14(1+g b_ib_j).
\tag{8}
\]

For a connected positive-coupling graph, \(0<g<1\). In (5), fix every spin of both replicas outside \(A\). The shared pin values \(b_i,b_j\) then have conditional log weight

\[
\text{constant}+L_i b_i+L_j b_j
-\operatorname{arctanh}(g)b_ib_j.
\tag{9}
\]

Nonadjacency ensures that the original two replica energies contribute only the displayed linear fields at these two sites. The last term comes exactly from the Bayesian denominator. If \(f\) is this positive conditional weight, then

\[
\frac{f(+,+)f(-,-)}{f(+,-)f(-,+)}
=e^{-4\operatorname{arctanh}(g)}<1.
\tag{10}
\]

This violates the conditional FKG lattice condition. In particular the actual Bayesian replica law cannot be represented by simply adding ferromagnetic agreement-locking interactions to the original doubled-spin graph. This obstruction occurs for nonadjacent sites in the native critical cubic model itself; no change of graph model or source normalization is required.

## Native failure of the forced-overlap upper comparison

One might instead start with independent original replicas and condition only on agreement at the pins. Denote this second law by

\[
\mathsf L_A=\mathcal L_{\mu\otimes\mu}
(\sigma,\tau\mid\sigma_A=\tau_A).
\tag{11}
\]

Its shared pin value has law proportional to \(\mu_A(b)^2\), whereas (5) uses \(\mu_A(b)\). This change already has the wrong direction for a pointwise upper bound on disagreement.

For a third site \(x\), write \(a=G(x,i)\) and \(b=G(x,j)\). The exact conditional mean is

\[
\mathbb E[\sigma_x\mid\sigma_i=u,\sigma_j=v]
=\frac{au+bv}{1+guv}.
\tag{12}
\]

Indeed, the joint three-spin marginal has only its constant and pair terms by zero-field spin-flip symmetry. Squaring (12) under the two respective pin-value laws yields

\[
\begin{aligned}
d_{\mathsf B}(x)&:=\mathsf B_A(x\in D)
=\frac12\left[1-\frac{a^2+b^2-2gab}{1-g^2}\right],\\
d_{\mathsf L}(x)&:=\mathsf L_A(x\in D)
=\frac12\left[1-\frac{a^2+b^2}{1+g^2}\right],\\
d_{\mathsf B}(x)-d_{\mathsf L}(x)
&=\frac{g(a-gb)(b-ga)}{(1-g^2)(1+g^2)}\ge0.
\end{aligned}
\tag{13}
\]

The last sign is native: GKS gives \(a\ge gb\) and \(b\ge ga\). Equivalently, \(a-gb=\operatorname{Cov}(\sigma_x,\sigma_i\mid\sigma_j=+)\), with the analogous formula for the other factor.

For an explicit native witness, take \(x=0\), \(i=-e_1\), and \(j=e_1\) in symmetric free cubic boxes. The pins are nonadjacent and symmetry gives \(a=b=h=G(0,e_1)\). Thus

\[
d_{\mathsf B}(0)-d_{\mathsf L}(0)
=\frac{g h^2(1-g)}{(1+g)(1+g^2)}>0.
\tag{14}
\]

Here \(h\ge\tanh\beta_c>0\), \(g\ge h^2\), and finite energy gives \(g\le\tanh(6\beta_c)<1\), uniformly in the outer box. The strict lower bound therefore survives passage to the specified infinite critical free state. This same pair of pins also supplies the obstruction in (9).

Thus the Bayesian disagreement subset is not stochastically dominated by the original overlap subset conditioned to avoid the pins. A one-site increasing event already violates that proposed comparison. This does not rule out every possible comparison for macroscopic cross sources; it rules out this particular replacement of the shape law.

## Failure of the shape lattice condition

The joint-spin failure in (9) does not itself imply failure of FKG for the shape marginal. That separate question also has a negative answer, including in the native critical cubic state after conditioning finitely many shape coordinates.

Write \(S=D^c\) for the agreement set and let \(\rho_0(S)\) be its law under two independent original replicas. For the two pins \(A=\{i,j\}\), define \(c_S\) below when \(A\subset S\), and set it to zero otherwise. Then

\[
c_S=G^f_{S,2J}(i,j),\qquad
\overline\rho_A(S)
=\frac{4}{1-g^2}\,\rho_0(S)
\mathbf 1_{\{A\subset S\}}(1-gc_S).
\tag{15}
\]

To derive this exact normalization, condition the independent replicas on their shape. Their common pin values then have the two-spin law \((1+c_Sb_ib_j)/4\) in the free agreement-spin system. Averaging the inverse marginal \(\mu_A(b)^{-1}=4/(1+gb_ib_j)\) from (5) gives \(4(1-gc_S)/(1-g^2)\). In particular, the factor is an actual consequence of Bayesian averaging, not a freely chosen interaction.

### Finite witness

On a five-vertex path \(0-1-2-3-4\) with strictly positive finite edge couplings, reveal the endpoints and put

\[
R=\{0,2,4\},\quad R_1=R\cup\{1\},\quad
R_3=R\cup\{3\},\quad R_{13}=\{0,1,2,3,4\}.
\]

Every induced subgraph is a forest. Its free zero-field partition function is the product of one factor \(2\) per vertex and \(\cosh(2J_e)\) per retained edge. It follows directly that

\[
\rho_0(R)\rho_0(R_{13})
=\rho_0(R_1)\rho_0(R_3).
\tag{16}
\]

The pin correlation vanishes in the first three agreement graphs. In the fourth it is \(c_* =\prod_{e=1}^4\tanh(2J_e)>0\), while \(g=\prod_{e=1}^4\tanh J_e>0\). Hence

\[
\frac{\overline\rho_A(R)\overline\rho_A(R_{13})}
{\overline\rho_A(R_1)\overline\rho_A(R_3)}
=1-gc_*<1.
\tag{17}
\]

This violates log-supermodularity of the actual averaged shape law. It also gives strictly negative covariance between the two remaining agreement indicators after the middle vertex is conditioned to be in agreement. It does not by itself disprove positive association without that conditioning.

### Native cubic witness

There is an exact cubic-lattice construction that preserves the equality in (16); merely embedding the path and ignoring the surrounding graph would not suffice. In a finite free cubic box containing the following sites, take

\[
i=-2e_1,\quad j=2e_1,\quad x=-e_1,\quad y=e_1.
\tag{18}
\]

Let the base agreement set be the full plane section \(\{z:z_1=0\}\) together with the two pins. Toggle only \(x,y\). In the disagreement graph these vertices belong to opposite half-boxes, so their partition-function changes factor. In the agreement graph, inserting either toggle attaches its isolated pin to the plane vertex \(0\) by a pendant two-edge chain. Its partition-function multiplier is \(2\cosh^2(2\beta_c)\), independent of the other attachment and the plane spins. Thus the prior shape minor is exactly one. The induced pin correlation is zero unless both toggles are in agreement, when it equals

\[
c_*=\tanh^4(2\beta_c).
\tag{19}
\]

Equation (17), with the native \(g=G_\Lambda(i,j)\), now holds exactly in every sufficiently large such free box. In particular, the obstruction is not confined to tree graphs.

To obtain a finite conditioning event that survives the infinite-volume limit, replace the plane by a closed shell. All coordinates below are lattice coordinates. Set

\[
W=\bigl([-4,0]\times[-2,2]\times[-2,2]\bigr)\cap\mathbb Z^3,
\qquad B=\partial_{\mathrm v}W,
\tag{20}
\]

where \(B\) consists of vertices in \(W\) having a nearest neighbor outside \(W\). Keep (18). Condition the shape as follows: every vertex of \(B\) is in agreement; every vertex of \(W^\circ\setminus\{i,x\}\) is in disagreement; the pin \(i\) is in agreement. Outside \(W\), the pin \(j\) is in agreement, every vertex of \(N(j)\setminus\{y\}\) is in disagreement, and every vertex of \(N(y)\setminus\{0,j\}\) is in disagreement. Here \(N(z)\) is the nearest-neighbor set. Leave \(x,y\) and every other exterior shape coordinate unspecified. Call this finite cylinder event \(C\).

The restrictions are consistent and give the needed exact separation. The shell disconnects the disagreement graph inside \(W\) from its exterior. All interior shape coordinates other than \(x\) are fixed, so the disagreement partition-function factor changed by \(x\) is independent of the entire exterior shape. The all-neighbor restrictions ensure that each pin is isolated in the agreement graph until its toggle is inserted, and that each toggle then has exactly its pin and \(0\) as agreement neighbors. Thus the two pendant-chain factors above remain exact, regardless of all unspecified exterior coordinates.

Write \(u=\mathbf 1_{\{x\in S\}}\), \(v=\mathbf 1_{\{y\in S\}}\). After summing the unspecified exterior shape, the independent-replica conditional table factors as \(a_u b_v\), with all four factors positive. The pin correlation is exactly \(c_*uv\), independent of that exterior. Equation (15) therefore gives the actual Bayesian conditional table

\[
\mathsf B_A(u,v\mid C)
=\frac{a_u b_v(1-gc_*uv)}
{\sum_{r,t\in\{0,1\}}a_r b_t(1-gc_*rt)}.
\tag{21}
\]

Consequently its odds ratio is exactly \(1-gc_*<1\), and

\[
\operatorname{Cov}_{\mathsf B_A}(u,v\mid C)
=-\frac{g c_* a_0a_1b_0b_1}
{\left[\sum_{r,t}a_r b_t(1-gc_*rt)\right]^2}<0.
\tag{22}
\]

This event fixes only finitely many overlap coordinates. Each of its four toggle extensions has probability bounded below independently of the outer free box: choose one compatible assignment of the finitely many original spins in both replicas, apply the original finite-energy lower bound, and use (5). The two pin values agree in these assignments. Finite-spin marginal convergence therefore passes the four positive probabilities and their odds ratio to the specified infinite critical free state. Moreover \(g\ge\tanh^4\beta_c>0\), so the limiting odds ratio is still strictly below one. This proves a native failure of shape log-supermodularity, and of positive association after coordinate conditioning.

The same covariance sign holds for the two disagreement indicators, since both indicators are complemented. There is also a direct failure of a local monotonicity step: tilt the conditional law in (21) by \(e^{tu}\). Then

\[
\left.\frac{d}{dt}\mathbb E_t[v\mid C]\right|_{t=0}
=\operatorname{Cov}_{\mathsf B_A}(u,v\mid C)<0.
\tag{23}
\]

Thus a positive local overlap-field tilt can decrease another agreement probability under coordinate conditioning. Unconditional positive association of the complete averaged shape law is not settled here. The result does not establish or refute macroscopic slab screening, and does not exclude every separately proved boundary comparison.

## Consequence for the screening attempt

Formula (4) gives an exact posterior FK exploration with the actual source weights, but its shape distribution remains (6), or the average of (2) under (7). The inherited unobserved-overlap FKG and color-selective boundary tilts do not by themselves control this posterior shape law. Equations (9) and (13) identify two invalid replacement laws. Equations (17) and (22) additionally rule out importing the FKG lattice condition for the actual posterior shape itself, including its coordinate-conditioned native law.

Nor does the elementary statement that a crossing path traverses at least order \(\varepsilon/a\) sites supply the required slab estimate at reveal density \(p_a\asymp\alpha a^{3-p}\), \(1<p\le3/2\). Even for an independently sampled prescribed path, using only that length lower bound yields a hit exponent of order \(\alpha\varepsilon a^{2-p}\), which vanishes at fixed \(\alpha\). In the actual posterior exploration the shape also depends on the record, so an independence assertion would require its own proof.

No contraction per macroscopic layer, occupation estimate at the required pinning scale, or mesh-first slab screening bound is obtained here. The unresolved step is quantitative control of the actual Bayesian disagreement geometry, retaining its signed pin fields and normalization. The original exploration obligations remain open.
