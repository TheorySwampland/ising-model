# Current source transport and the conformal balance

Written 2026-10-02. Moving one Ising insertion across an edge has an exact current representation: size bias the occupation of that edge and delete one current quantum. For the fourth-current connection probability, the resulting change is a centered occupation response minus a nonnegative pivotal loss. The loss events on distinct edges incident to the moved source are disjoint.

Multiplication by the paired covariance removes the transport denominator before taking a lattice difference. This gives an exact fourth-order Ward formula without a discrete product remainder. At every even order, a separate formula compares the edge occupation of a current carrying all sources with that of a covariance-weighted mixture of pair currents. A spectral interpolation argument also upgrades separated lattice values to first-derivative convergence on compact sets without coordinate projection ties.

Under the retained full scaling-limit and Riesz-covariance hypotheses, the proved two-point derivative theorem removes the covariance contribution. Special-conformal invariance is then equivalent to an explicit weighted occupation balance in the original currents. The balance is not proved here. The finite identities and pivotal budget give a more local target for cancellation, not an entropy upper bound, a non-Gaussian lower bound, or construction of the limit.

The later [bond-defect calculation](source-bond-defect.md) replaces the active-pair occupation balance by a dipole of genuine coupling derivatives of the moment-to-Wick ratio. Its spectator error after division by the mesh is \(O(a^{2\Delta-1})\), which vanishes under the retained \(\Delta>1/2\) hypothesis. It also proves a one-bond displacement law for that ratio and a bounded-budget remote perturbation estimate; the signed conformal cancellation remains open.

## Finite current identity

Let a finite connected graph carry zero-field ferromagnetic Ising couplings \(J_e>0\). For an even vertex set \(A\), use

\[
w(n)=\prod_e\frac{J_e^{n_e}}{n_e!},\qquad
Z_A=\sum_{\partial n=A}w(n),\qquad
g_A=\left\langle\prod_{x\in A}\sigma_x\right\rangle
=\frac{Z_A}{Z_\varnothing}.
\tag{1}
\]

The current law with sources \(A\) is denoted by \(\mathbb P^A\). Connectedness and positive couplings make \(Z_A>0\). For an edge \(e=\{x,y\}\), write \(\partial e=\{x,y\}\) and let \(\mathbf1_e\) be one quantum on that edge. The factorial weight gives

\[
n_e w(n)=J_e w(n-\mathbf1_e)\qquad(n_e\ge1).
\]

Consequently, for every bounded current observable \(F\),

\[
\boxed{
\mathbb E^A\!\left[n_eF(n-\mathbf1_e)\right]
=J_e\frac{Z_{A\triangle\partial e}}{Z_A}
\mathbb E^{A\triangle\partial e}F.
}
\tag{2}
\]

The summand on the left is defined as zero when \(n_e=0\). An additional independent current can be retained inside \(F\); its law is unchanged. In particular,

\[
\boxed{
\mathbb E^A n_e
=J_e\frac{g_{A\triangle\partial e}}{g_A}.
}
\tag{3}
\]

When \(x\in A\) and \(y\notin A\), this moves the source \(x\) to \(y\). The symmetric-difference statement also covers a source collision, although the continuum application below keeps all moved labels distinct.

There is a volume-independent bound on this first occupation moment. Remove \(e\), and put \(u=Z_A^{\setminus e}\), \(v=Z_{A\triangle\partial e}^{\setminus e}\). Separating even and odd edge counts gives

\[
\frac{Z_{A\triangle\partial e}}{Z_A}
=\frac{\sinh J_e\,u+\cosh J_e\,v}
{\cosh J_e\,u+\sinh J_e\,v}
\in[\tanh J_e,\coth J_e].
\tag{4}
\]

Here \(u,v\ge0\) and they are not both zero. Thus every occupation expectation in (3) is finite and bounded by \(J_e\coth J_e\), independently of the other source locations and the graph size.

## Connection response

Take four distinct vertices \(x_1,x_2,x_3,x_4\), independent currents

\[
n^{(1)}\sim\mathbb P^{\{x_1,x_2\}},\qquad
n^{(2)}\sim\mathbb P^{\{x_3,x_4\}},
\]

and let \(\mathcal U\) be the graph of edges on which \(n^{(1)}+n^{(2)}>0\). Each current connects its own two sources. Hence every cross-pair connection event agrees almost surely with

\[
E=\{x_2\longleftrightarrow x_3\text{ in }\mathcal U\},
\qquad p=\mathbb P(E).
\tag{5}
\]

Fix a source \(x_i\), let \(x_{\bar i}\) be its partner, and let \(\alpha(i)\in\{1,2\}\) be its current. Choose a vertex \(x_j\) from the other pair. For a move of \(x_i\), use the anchors \(x_{\bar i},x_j\), both of which remain unmoved. Before deletion their connection indicator is \(\mathbf1_E\). After deletion it must still refer to these anchors. In particular, the literally fixed pair \(x_2,x_3\) cannot be used after every possible source move.

Let \(e=\{x_i,y\}\), with \(y\) distinct from the other three sources, and let \(p_i^y\) be the connection probability after replacing \(x_i\) by \(y\). Define

\[
\begin{aligned}
\Pi_{i,e}=\{&
n^{(\alpha(i))}_e=1,\quad n^{(3-\alpha(i))}_e=0,\\
&x_{\bar i}\longleftrightarrow x_j\text{ in }\mathcal U,\quad
x_{\bar i}\not\longleftrightarrow x_j\text{ in }\mathcal U\setminus\{e\}\}.
\end{aligned}
\tag{6}
\]

Deleting one quantum cannot create a connection. It destroys this connection precisely on (6): the edge must disappear from the union support, and it must be pivotal for the two anchors. The multiplying occupation equals one on that event. Applying (2) to the post-deletion connection indicator therefore gives

\[
\begin{aligned}
m_{i,e}&=\mathbb E n^{(\alpha(i))}_e
=J_e\frac{g_{\{y,x_{\bar i}\}}}{g_{\{x_i,x_{\bar i}\}}},\\
m_{i,e}p_i^y
&=\mathbb E[n^{(\alpha(i))}_e\mathbf1_E]
-\mathbb P(\Pi_{i,e}),
\end{aligned}
\]

or equivalently

\[
\boxed{
p_i^y-p=
\frac{\operatorname{Cov}(n^{(\alpha(i))}_e,\mathbf1_E)
-\mathbb P(\Pi_{i,e})}{m_{i,e}}.
}
\tag{7}
\]

The two other-pair sources are connected by their unchanged current, which uses no copy of \(e\) on \(\Pi_{i,e}\). Thus (6) does not depend on which of those two sources was chosen as \(x_j\).

## Pivotal budget

Let \(\mathcal E_i\) be the edges incident to \(x_i\) whose other endpoint is not another labelled source. All incident-edge sums in this section are over \(\mathcal E_i\); thus every source move used in (7) is admissible.

On \(\Pi_{i,e}\), the edge \(e\) is a bridge of the connected union component containing the four sources. Removing it separates \(x_i\) from its partner \(x_{\bar i}\). To check this last statement directly, consider the component of \(\mathcal U\setminus\{e\}\) containing \(x_i\). The original \(\alpha(i)\)-current has one quantum crossing its cut, so it contains an odd number of that current's sources. It contains \(x_i\), and therefore does not contain \(x_{\bar i}\). The other pair lies together on the \(x_i\) side because its sources were separated from the anchor \(x_{\bar i}\) by deletion.

Fix any simple path in \(\mathcal U\) from \(x_i\) to \(x_{\bar i}\). Every edge whose removal separates these two vertices belongs to that path. A simple path uses only one edge incident to its initial vertex. Hence at most one of the events \(\Pi_{i,e}\), \(e\in\mathcal E_i\), can occur in a single current configuration. Writing \(V_i=\bigcup_{e\in\mathcal E_i}\Pi_{i,e}\), this proves

\[
\boxed{
\sum_{e\in\mathcal E_i}\mathbf1_{\Pi_{i,e}}=\mathbf1_{V_i},
\qquad
\sum_{e\in\mathcal E_i}\mathbb P(\Pi_{i,e})
=\mathbb P(V_i)\le p.
}
\tag{8}
\]

The exact row sum of (7) consequently becomes

\[
\boxed{
\sum_{\{x_i,y\}\in\mathcal E_i}J_{\{x_i,y\}}g_{\{y,x_{\bar i}\}}
(p_i^y-p)
=g_{\{x_i,x_{\bar i}\}}
\left[
\operatorname{Cov}\!\left(
\sum_{e\in\mathcal E_i}n^{(\alpha(i))}_e,\mathbf1_E
\right)-\mathbb P(V_i)
\right].
}
\tag{9}
\]

In the later separated lattice application all incident nearest-neighbor edges are admissible.

Multiplying (9) by \(g_{\{x_i,x_{\bar i}\}}\) gives a positive-conductance expression on its left, with

\[
c_{xy}=J_{\{x,y\}}g_{\{x,x_{\bar i}\}}g_{\{y,x_{\bar i}\}}.
\]

For a fixed partner this conductance is symmetric in \(x,y\). This is a finite-graph identity. No harmonicity follows: the centered occupation response on the right is not known to equal the pivotal probability.

The budget (8) is for each source separately. It does not identify pivotal events belonging to different moved sources, or give a sign to their directionally weighted differences.

## Exact fourth-order difference

Now work in a free nearest-neighbor box at coupling \(\beta_c\), with the source region and all its nearest neighbors inside the box. Write \(z_i=ax_i\), and fix \(c>0\), \(\Delta\in(1/2,1)\). Define the normalized covariance, paired factor, and fourth-cumulant density by

\[
C_a(z_i,z_j)=c^2a^{-2\Delta}g_{\{x_i,x_j\}},
\qquad
H_a=C_a(z_1,z_2)C_a(z_3,z_4),
\qquad
U_{4,a}=-2H_ap.
\tag{10}
\]

The last equality is the [exact switching identity](non-gaussian-route.md#exact-current-identity). A superscript \(i,\pm\mu\) denotes replacement of \(x_i\) by \(x_i\pm e_\mu\); all these sources remain distinct. Let

\[
\begin{aligned}
D_{i\mu,a}F&=\frac{F^{i,+\mu}-F^{i,-\mu}}{2a},\\
e_{i\mu}^{\pm}&=\{x_i,x_i\pm e_\mu\},\\
N_{i\mu}
&=n^{(\alpha(i))}_{e_{i\mu}^+}
-n^{(\alpha(i))}_{e_{i\mu}^-},\\
B_{i\mu}
&=\mathbf1_{\Pi_{i,e_{i\mu}^+}}
-\mathbf1_{\Pi_{i,e_{i\mu}^-}}.
\end{aligned}
\tag{11}
\]

All currents and covariances in (11) use the original, unshifted source configuration. From (3),

\[
\frac{H_a^{i,\pm\mu}}{H_a}
=\frac{\mathbb E n^{(\alpha(i))}_{e_{i\mu}^\pm}}{\beta_c}.
\]

Multiply (7) by this factor before subtracting the two directions. The result is the exact identity

\[
\boxed{
D_{i\mu,a}(H_ap)
=pD_{i\mu,a}H_a
+\frac{H_a}{2a\beta_c}
\left[
\operatorname{Cov}(N_{i\mu},\mathbf1_E)
-\mathbb E B_{i\mu}
\right].
}
\tag{12}
\]

There is no discrete product remainder in (12). The shifted covariance ratio cancels the source-transport denominator exactly.

For a smooth vector field \(v\), put

\[
L_v^a=\sum_{i=1}^4
\left[
v(z_i)\cdot D_{i,a}
+\frac{\Delta}{3}\operatorname{div}v(z_i)
\right],
\]

\[
Q_v^a=
\operatorname{Cov}\!\left(
\sum_{i,\mu}v_\mu(z_i)N_{i\mu},\mathbf1_E
\right)
-\mathbb E\sum_{i,\mu}v_\mu(z_i)B_{i\mu}.
\tag{13}
\]

Equation (12) and the identical zeroth-order primary term on both sides imply

\[
\boxed{
L_v^aU_{4,a}
=-2pL_v^aH_a-\frac{H_a}{a\beta_c}Q_v^a.
}
\tag{14}
\]

The pivotal vector \((B_{i1},B_{i2},B_{i3})\) is either zero or one signed coordinate vector, by (8). In particular its Euclidean norm is \(\mathbf1_{V_i}\). This bounds its size but does not cancel it against the centered occupation vector.

## Every even order

For an even number \(n\) of distinct sources, set \(A=\{x_1,\ldots,x_n\}\) and

\[
S_{n,a}=c^na^{-n\Delta}g_A,\qquad
W_{n,a}=\sum_{\pi\in\mathcal P_2(n)}
\prod_{\{i,j\}\in\pi}C_a(z_i,z_j),
\qquad r_{n,a}=\frac{S_{n,a}}{W_{n,a}}.
\tag{15}
\]

The GKS and pairing inequalities give \(0\le r_{n,a}\le1\); here both numerator and denominator are positive. Use two different current laws. Under \(\mathbb P^A\), one current carries all \(n\) sources. Under \(\mathbb P^{\mathrm W}\), choose a pairing \(\pi\) with probability

\[
\lambda_\pi=
\frac{\prod_{\{i,j\}\in\pi}g_{\{x_i,x_j\}}}
{\sum_{\pi'}\prod_{\{i,j\}\in\pi'}g_{\{x_i,x_j\}}},
\tag{16}
\]

and then take independent currents for its pairs.

For an edge incident to \(x_i\), its occupation under the second law means its count in the unique pair current carrying label \(i\). Define \(O_{i\mu}=n_{e_{i\mu}^+}-n_{e_{i\mu}^-}\) in that current, or in the single all-source current under the first law. The mixture weights in (16) always refer to the original source tuple.

Applying (3) first to the all-source current and then term by term to the pairing sum gives

\[
\frac{S_{n,a}^{i,\pm\mu}}{S_{n,a}}
=\frac{\mathbb E^A n_{e_{i\mu}^\pm}}{\beta_c},
\qquad
\frac{W_{n,a}^{i,\pm\mu}}{W_{n,a}}
=\frac{\mathbb E^{\mathrm W}n_{e_{i\mu}^\pm}}{\beta_c}.
\tag{17}
\]

In the second formula only the covariance factor containing \(i\) changes. No coupling between the all-source current and the pair-current mixture, or higher-order connectivity switching formula, is required.

Subtracting the two directions yields

\[
\boxed{
D_{i\mu,a}S_{n,a}-r_{n,a}D_{i\mu,a}W_{n,a}
=\frac{S_{n,a}}{2a\beta_c}
\left[
\mathbb E^A O_{i\mu}-\mathbb E^{\mathrm W}O_{i\mu}
\right].
}
\tag{18}
\]

Let \(L_v^a\) now sum over all \(n\) insertions, and define

\[
q_v^a=
\mathbb E^A\sum_{i,\mu}v_\mu(z_i)O_{i\mu}
-\mathbb E^{\mathrm W}\sum_{i,\mu}v_\mu(z_i)O_{i\mu}.
\tag{19}
\]

The primary multiplication term cancels exactly in the difference \(L_v^aS_{n,a}-r_{n,a}L_v^aW_{n,a}\). Thus

\[
\boxed{
L_v^aS_{n,a}
=r_{n,a}L_v^aW_{n,a}
+\frac{S_{n,a}}{2a\beta_c}q_v^a.
}
\tag{20}
\]

At order two the current laws coincide and \(q_v^a=0\) exactly. At order four, (14) gives a different representation that retains the nonnegative pivotal loss. No pivotal representation for the general mixture in (16) is asserted.

## Critical-state passage

For each fixed \(a\), source tuple, and finite family of probes, first exhaust the lattice by free boxes. The spin correlations in (1), (10), and (15) converge to the prescribed critical free state. Formula (3) consequently defines the limit of each occupation mean in (17), as a finite spin-correlation ratio. The mixture expectation is a finite sum of such ratios with weights (16), so it converges as well.

The fourth-order situation has an extra distinction. The finite-box probability \(p\) converges by the correlation identity in (10). The combination

\[
\operatorname{Cov}(n^{(\alpha(i))}_e,\mathbf1_E)
-\mathbb P(\Pi_{i,e})
=m_{i,e}(p_i^y-p)
\tag{21}
\]

also converges, because its right side is specified by finitely many spin correlations. Equations (12)–(14) use this combination. They do not require separate limits of the global connection-weighted occupation and pivotal probabilities. The symbol \(Q_v^a\) in the critical state denotes the limit of their displayed finite-box combination.

In particular, no local current convergence is being used to infer convergence of a whole connection event or a bridge event. The nonnegative budget (8) remains a finite-box statement, uniform in the box. All subsequent limits take this exhaustion before sending \(a\) to zero.

## Generic first derivative

This refinement needs no power exponent, homogeneity, or full-family convergence. Take any sequence from the [pointwise hierarchy theorem](lattice-higher-point-convergence.md): \(a_j\downarrow0\), \(b_j>0\), and fields \(X_j(f)=b_j\sum_x\sigma_xf(a_jx)\) converging in law and all mixed moments. Write

\[
K_j(y)=\left(\frac{b_j}{a_j^3}\right)^n
\mathbb E\prod_{i=1}^n\sigma_{y_i/a_j}
\longrightarrow s_n(y)
\quad\text{locally uniformly on }\operatorname{Conf}_n.
\tag{21a}
\]

Call a configuration coordinate-generic when, for each coordinate \(\mu\), the numbers \(y_{1\mu},\ldots,y_{n\mu}\) are distinct. For every compact set \(K\) of such configurations,

\[
\boxed{
\sup_{y\in K\cap(a_j\mathbb Z^3)^n}
\left|D_{i\mu,a_j}K_j(y)-\partial_{i\mu}s_n(y)\right|
\longrightarrow0.
}
\tag{21b}
\]

The forward and backward first differences have the same limit. These are lattice differences, not classical derivatives of a floor extension. No rate of convergence to \(\partial_{i\mu}s_n\), nor a derivative assertion at a coordinate tie, is claimed.

Here is the proof. Fix a strict coordinate cut, and let \(V\) translate all labels on its upper side by one unit in that coordinate. Keep the source tuple in a small neighborhood where both the cut gap and all pair distances have a fixed positive lower bound. The [one-cut construction](lattice-higher-point-convergence.md#one-lattice-cut), including both site and bond reflection positivity, supplies a positive \(2\times2\) matrix measure \(Q_j\) on \([0,1]\) and integers \(r_j\) such that

\[
H_{ab,j}(k)=\int_{[0,1]}\lambda^k\,dQ_{ab,j}(\lambda),
\qquad
K_j(y_j+m a_jV)=H_{12,j}(r_j+m),
\tag{21c}
\]

whenever \(r_j+m\ge0\). Moreover \(r_ja_j\ge\gamma_0>0\), and \(H_{11,j}(0),H_{22,j}(0)\le M\), uniformly for the moving lattice base point \(y_j\) in that neighborhood. The diagonal estimates follow from the same separated pairing bound as in that construction, even when the two clusters have unequal sizes.

The off-diagonal measure can be signed. Positivity of the matrix measure nevertheless bounds its total variation:

\[
\|Q_{12,j}\|_{\mathrm{TV}}
\le\sqrt{Q_{11,j}([0,1])Q_{22,j}([0,1])}
\le M.
\tag{21d}
\]

Indeed, for any measurable partition \(E_\ell\), positivity gives \(\lvert Q_{12,j}(E_\ell)\rvert\le\sqrt{Q_{11,j}(E_\ell)Q_{22,j}(E_\ell)}\). Summing and applying Cauchy–Schwarz proves (21d).

Choose \(0<4\rho<\gamma_0\), shrinking it further so that every real cut shift with \(|t|\le2\rho\) stays in a fixed separated compact neighborhood. The spectral interpolation

\[
F_j(t)=\int_{(0,1]}
\exp\!\left[\left(r_j+\frac{t}{a_j}\right)\log\lambda\right]
\,dQ_{12,j}(\lambda)
\tag{21e}
\]

is holomorphic and bounded in absolute value by \(M\) on \(|t|<2\rho\). The real part of the exponent of \(\lambda\) is positive there. The atom at \(\lambda=0\) contributes zero and is omitted. Dominated holomorphy follows on compact subdisks, or directly by differentiating with the strictly positive exponent margin. At real mesh values \(t=m a_j\) in this disk, (21c) identifies \(F_j(t)\) exactly with the translated lattice moment.

Consider any sequence of base points \(y_j\to y\) in the stable-cut neighborhood. For real \(|t|<\rho\), choose \(m_j a_j\to t\) within distance \(a_j\). Cauchy's bound on \(F_j'\) makes the difference between these two arguments \(O(a_j)\). The locally uniform value convergence (21a) therefore gives

\[
F_j(t)\longrightarrow s_n(y+tV).
\]

Every holomorphic subsequential limit of the uniformly bounded family has these values on a real interval. Uniqueness of analytic continuation identifies its germ, and Cauchy's formula yields
\(F_j'(0)\to\partial_Vs_n(y)\).
Uniform third-derivative bounds compare the centered mesh slope with \(F_j'(0)\), with error \(O(Ma_j^2\rho^{-3})\). The forward and backward errors are \(O(Ma_j\rho^{-2})\). These rates concern only the comparison with the interpolant; convergence of its derivative to the continuum derivative remains rate-free.

The argument applies to arbitrary moving base points. Compactness and a contradiction subsequence consequently make convergence of each cut slope uniform on compact subsets of the stable-cut neighborhood.

Finally, fix the ordering of the labels in one coordinate, with label \(i\) in position \(k\). Let \(V\) translate the upper set beginning at position \(k\), and \(W\) the upper set beginning at \(k+1\). Then the single-label direction \(E_{i\mu}\) is \(V-W\), and the exact forward-difference identity is

\[
D^+_{E_{i\mu},a_j}K_j(y)
=D^+_{V,a_j}K_j(y-a_jW)
-D^+_{W,a_j}K_j(y-a_jW).
\tag{21f}
\]

Both cuts keep their gaps at the shifted base. At either endpoint of the ordering, the full-cluster direction is an exact common translation and the empty-cluster direction is zero. Passing to the uniform cut-slope limits in (21f) proves the forward version of (21b). The backward version is the forward difference evaluated at \(y-a_jE_{i\mu}\), and the centered version is their average. A finite cover of \(K\) handles its coordinate orderings. This proves the lemma.

## Weak conformal limit

Assume the proposed pure-power fields

\[
\Phi_a(f)=c\,a^{3-\Delta}\sum_x\sigma_xf(ax)
\]

have a full field-law and all-moment limit with Euclidean invariance, exact full-law scale covariance, and full covariance

\[
C(x-y)=A_0|x-y|^{-2\Delta},\qquad A_0>0.
\tag{22}
\]

This retains the hypotheses of the [angular Ward analysis](angular-conformal-ward.md), without proving existence, normalization, or non-Gaussianity. The pointwise hierarchy theorem gives the corresponding separated moment densities \(S_n\); the Wick density is denoted by \(W_n\).

Let \(F(z)=\prod_{i=1}^nf_i(z_i)\), with smooth compact tests having pairwise separated supports. All shifts in the preceding formulas stay separated for sufficiently small \(a\). The derivative input is stronger than uniform covariance convergence: the [two-point derivative theorem](rotation-response-route.md#derivative-improvement), equation (3), gives

\[
C_a\longrightarrow C\quad\text{locally uniformly off the diagonal},
\qquad
D_{\mu,a}C_a\longrightarrow\partial_\mu C
\quad\text{in local mesh }L^1.
\tag{23}
\]

That theorem derives (23) from nearest-neighbor spectral convexity and the stipulated Riesz covariance convergence. It does not infer it from uniform values alone.

Each Wick product pairs disjoint coordinate variables. Differentiating with respect to one insertion changes only its own pair factor, so (23), uniform boundedness of the remaining factors on a separated compact set, and a finite sum over pairings imply

\[
L_v^aW_{n,a}\longrightarrow L_vW_n
\quad\text{in local mesh }L^1,
\qquad
L_v^aH_a\longrightarrow L_vH.
\tag{24}
\]

Here

\[
L_v=\sum_i\left[
v(z_i)\cdot\nabla_i+\frac{\Delta}{3}\operatorname{div}v(z_i)
\right],\qquad
H=C(z_1-z_2)C(z_3-z_4).
\]

For a special-conformal vector field

\[
v_b(z)=2(b\cdot z)z-|z|^2b,\qquad
\operatorname{div}v_b(z)=6b\cdot z,
\tag{25}
\]

each Riesz pair is conformally covariant, so \(L_{v_b}W_n=L_{v_b}H=0\). The bounds \(r_{n,a}\le1\), \(p\le1\) therefore remove the first terms on the right of (20) and (14), respectively, after weak testing.

The left side passes to the continuum by summation by parts. For any compactly supported test \(F\),

\[
a^{3n}\sum F\,v_\mu(z_i)D_{i\mu,a}S_{n,a}
=-a^{3n}\sum S_{n,a}D_{i\mu,a}(v_\mu(z_i)F).
\tag{26}
\]

The discrete adjoint test differs from its smooth counterpart by \(O(a^2)\) on a common compact set. Wick domination bounds the required normalized correlation sums there; alternatively the separated kernels are uniformly bounded. Moment convergence then identifies the limit with \(\langle L_vS_n,F\rangle\). The same reasoning applies to \(U_{4,a}\). No convergence of one-step derivatives of \(p\) or \(S_{n,a}\) is assumed.

Combining (14), (20), and (24)–(26) proves

\[
\boxed{
\langle L_{v_b}S_n,F\rangle
=\frac1{2\beta_c}
\lim_{a\downarrow0}a^{3n-1}
\sum F\,S_{n,a}\,q_{v_b}^a
\qquad(n\text{ even}),
}
\tag{27}
\]

and

\[
\boxed{
\langle L_{v_b}U_4,F\rangle
=-\frac1{\beta_c}
\lim_{a\downarrow0}a^{11}
\sum F\,H_a\,Q_{v_b}^a.
}
\tag{28}
\]

The limits in these formulas exist as weighted weak expressions because their other terms have just been identified. This weak argument alone would not justify dividing by a varying lattice correlation to obtain a limit of \(q_v^a/a\) or \(Q_v^a/a\). The generic first-derivative lemma supplies the extra control on a smaller domain, as follows.

Uniform convergence of the separated fourth density and covariance identifies \(p_a\to p\) locally uniformly. Thus \(p_i^{x_i\pm e_\mu}-p_a\to0\), and (4), (7) already make each unscaled occupation-minus-pivotal combination tend to zero. This has no specified rate. The condition below concerns the signed first-order response after division by \(a\); vanishing of its unscaled version is insufficient.

On every coordinate-generic compact set, (21b) applies to \(S_{n,a}\), the covariance factors, and hence the Wick density. The GKS lower bound \(S_{n,a}\ge\prod_{\{i,j\}\in\pi}C_a(z_i,z_j)\), for any fixed pairing, gives \(S_n>0\) there. Set \(\mathcal V_v=\sum_i v(z_i)\cdot\nabla_i\). Dividing the exact identity (20), now using uniform convergence of first derivatives and a uniform positive denominator, proves

\[
\boxed{
\frac{q_v^a}{a}
\longrightarrow
2\beta_c\,\mathcal V_v\log\frac{S_n}{W_n}
\quad\text{locally uniformly on coordinate-generic compacts}.
}
\tag{28a}
\]

The primary zeroth-order term cancels in this logarithmic difference. For \(v=v_b\), the right side is \(2\beta_c(L_{v_b}S_n)/S_n\). Likewise, \(U_4=-2Hp\), \(H>0\), and (14) give

\[
\boxed{
\frac{Q_v^a}{a}
\longrightarrow2\beta_c\,\mathcal V_vp
\quad\text{locally uniformly on coordinate-generic compacts}.
}
\tag{28b}
\]

The limits in (28a)–(28b) concern the combined source responses. They do not give convergence of either global pivotal or connection-weighted occupation term separately. The weak formulas (27)–(28) retain their broader scope across coordinate projection ties.

## Missing balance

Equation (27) gives a finite-current criterion for all even orders:

\[
\boxed{
a^{3n-1}\sum F\,S_{n,a}\,q_{v_b}^a
\longrightarrow0
\quad\text{for every even }n,\ b\in\mathbb R^3,
\text{ and separated product test }F.
}
\tag{29}
\]

This is equivalent, under the retained limit hypotheses, to the separated special-conformal Ward identities. Product tests supported in pairwise disjoint small neighborhoods determine the distribution on the configuration space of distinct points. Odd moments vanish. The [geometric contact-removal theorem](angular-conformal-ward.md#contact-removal-for-a-geometric-ward-operator) then extends the Ward identities through collisions, and the [finite Möbius lemma](conformal-bridge.md#finite-möbius-lemma) supplies the transformation domains in the original problem.

At order four, Wick covariance already has zero continuum conformal response, so (28) makes its part of (29) equivalent to

\[
\boxed{
a^{11}\sum F\,H_a
\left[
\operatorname{Cov}\!\left(
\sum_{i,\mu}v_{b,\mu}(z_i)N_{i\mu},\mathbf1_E
\right)
-\mathbb E\sum_{i,\mu}v_{b,\mu}(z_i)B_{i\mu}
\right]\longrightarrow0,
}
\tag{30}
\]

with the finite-box-first meaning explained in (21). Thus the missing fourth-order cancellation compares a centered directional occupation with an oriented loss from a single source-separating bridge. The positive budget (8) controls the total loss at a source. It supplies no equality between the two terms in (30).

Known translation, rotation, and scale covariance give the analogous weak cancellations for their constant or linear geometric vector fields. The special-conformal weights in (25) are quadratic; those earlier identities do not give (29) or (30). For a nondegenerate tetrahedron, (30) is precisely the finite-current form of the three additional vertex equations in the [angular analysis](angular-conformal-ward.md#current-probability-as-the-shape-target). Establishing that fourth-order balance would still leave the higher-order conditions in (29).

The finite identities use the exact model and require no continuum stress tensor, a sign for the centered occupation response, or an auxiliary comparison field. They do not establish the new balance, a Kelvin entropy upper bound, contact exclusion, non-Gaussianity, or any of the missing construction requirements.

## Review

Two independent readers and the coordinating researcher read and passed the complete integrated note. Checks covered the source-factorial identity, moving-source anchor convention, bridge parity and incident-edge disjointness, exact central-difference factors, covariance-weighted mixture at every even order, the proved mesh-\(L^1\) derivative input, weak summation by parts, and the finite-box-first scope. The generic derivative proof was checked against the complete one-cut construction, including signed matrix-measure variation, moving bases, normal-family identification, the exact two-cut decomposition, and the distinction between interpolation error and rate-free limiting convergence. The pointwise current-response conclusions retain coordinate-generic compact sets; only the weighted weak formulas are asserted across projection ties. No review identifies a proof of the missing conformal balance.

The [exact rational checker](current-source-transport-check.py) uses a four-cycle with two leaves at one vertex, with six vertices in total and \(\tanh J=3/5\). It passes 144 source-transport checks and 136,320 compressed current-configuration budget checks. Of these configurations, 20,736 have multiple admissible incident edges, and 288 of those have a candidate pivotal loss; either competing edge can occur as a pivot in suitable configurations. The transport calculation integrates the even and odd occupation multiplicities exactly. The budget check uses support-and-parity candidates containing every actual single-quantum loss. Two independent code reviews and executions passed these counts and the nonvacuous coverage. This finite certificate checks the algebra and representative geometry; the proofs above establish the general statements.
