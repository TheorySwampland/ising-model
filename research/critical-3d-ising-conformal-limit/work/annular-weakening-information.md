# Annular information under bond weakening

Written 2026-10-02. The [variance-deficit FK coupling](near-critical-normalization.md#a-coupling-controlled-by-a-variance-deficit) extends to a finite signed vector with its Euclidean coefficient envelope. Gaussian smoothing converts this vector estimate into a bound for both relative-entropy directions. The bound is linear in a spatially weighted coupling decrease and has no exponential dependence on the total change.

For outward annular probes, the estimate is uniform in the observation count and allows a growing number of complete bond deletions. Under the covariance power upper bound, the entropy is at most \(CL_a a^{2\Delta}\). With the actual baseline variance normalization, it is unconditionally at most \(C L_a\omega(a)^2a^{1/3}\), where \(\omega(a)\to0\) is supplied by the proved strict susceptibility growth. The same estimates hold for a suitably weighted countable family of angular probes. A separate small positive-part covariance potential extends the comparison to signed coupling changes.

These conclusions strengthen the fixed-budget [annular information theorem](annular-bond-information.md). They do not compare the original model with a Kelvin-transformed graph or prove conformal covariance.

## Finite vector estimate

Let \(H=(V,E)\) be a finite graph with zero field and free boundary conditions. Take finite nonnegative edge couplings \(J^-\le J^+\), and write

\[
d_e=J_e^+-J_e^-\ge0,
\qquad G_\pm(x,y)=\mathbb E_\pm\sigma_x\sigma_y.
\tag{1}
\]

For arbitrary coefficient vectors \(b_x\in\mathbb R^m\) and a positive-definite noise covariance \(\Sigma\), define

\[
X=\sum_x b_x\sigma_x,
\qquad P_\pm=\operatorname{Law}_\pm(X+\xi),
\quad \xi\sim N(0,\Sigma),
\tag{2}
\]

with independent noise. Set

\[
W_x=\|\Sigma^{-1/2}b_x\|_2,
\quad M_W=\sum_xW_x\sigma_x,
\quad F_{W,+}(u)=\sum_xW_xG_+(x,u).
\tag{3}
\]

Then

\[
\boxed{
D(P_+\Vert P_-),\quad D(P_-\Vert P_+)
\le\frac12\left[\operatorname{Var}_+(M_W)-\operatorname{Var}_-(M_W)\right]
\le\sum_{e=\{u,v\}}d_eF_{W,+}(u)F_{W,+}(v).
}
\tag{4}
\]

There is no restriction on the total weakening, observation dimension, or signs of the coefficient vectors. The noise enters through \(W\); for \(\Sigma=\sigma^2I\), it supplies the factor \(\sigma^{-2}\) on the last bound. Finite couplings may be weakened all the way to zero.

## Vector refinement of the FK coupling

Couple the FK-Ising configurations so that the weak configuration is a subset of the strong one. The finite-graph construction used in [near-critical normalization](near-critical-normalization.md#proof) applies to arbitrary ordered nonnegative edge couplings. For completeness, the FK parameter is \(p_e=1-e^{-2J_e}\). Conditional on the other edges, its open probability is \(p_e\) when its endpoints are already connected and \(p_e/(2-p_e)\) otherwise. Both probabilities increase with the edge parameter and with the other open edges. Common-uniform heat-bath updates preserve the order, and a stationary coupling gives the nested configurations, including zero-coupling edges. Edwards–Sokal coloring assigns independent fair signs to their components.

Whiten the coefficient vectors by putting \(c_x=\Sigma^{-1/2}b_x\). Inside a strong, coarse component \(C\), let its weak, fine components be \(C_1,\ldots,C_k\), and put

\[
a_i=\sum_{x\in C_i}W_x,
\qquad \beta_i=\sum_{x\in C_i}c_x,
\qquad A=\sum_i a_i,
\qquad \|\beta_i\|_2\le a_i.
\tag{5}
\]

Conditional on both bond configurations, give all fine components independent fair signs \(s_i\). If \(A>0\), choose an index \(I\), independently of those signs, with probabilities \(p_i=a_i/A\), and give the coarse component the sign \(S=s_I\). Make these choices independently in different coarse components. The coarse signs are independent and fair conditional on both geometries, because they use disjoint pools of fine signs. Thus both spin marginals are the required Ising laws. If \(A=0\), all \(\beta_i\) vanish; use a fresh independent fair coarse sign and incur zero signal cost.

For \(A>0\), the matrix of the sign differences has entries

\[
K_{ii}=\mathbb E(s_i-S)^2=2(1-p_i),
\qquad
K_{ik}=\mathbb E[(s_i-S)(s_k-S)]=1-p_i-p_k\ge0
\quad(i\ne k).
\tag{6}
\]

Its entrywise nonnegativity is what permits signed vector coefficients. The conditional squared discrepancy in this coarse component satisfies

\[
\begin{aligned}
\mathbb E\left\|\sum_i\beta_i(s_i-S)\right\|_2^2
&=\sum_{i,k}K_{ik}\,\beta_i\!\cdot\!\beta_k\\
&\le\sum_{i,k}K_{ik}a_i a_k
=A^2-\sum_i a_i^2.
\end{aligned}
\tag{7}
\]

The last identity also follows by computing the scalar discrepancy \(\sum_i a_i s_i-AS\). Errors from different coarse components have zero cross expectation. Averaging (7) and using the FK formula for the variance of a nonnegative spin smear yields a coupling with

\[
\mathbb E\|\Sigma^{-1/2}(X^+-X^-)\|_2^2
\le\operatorname{Var}_+(M_W)-\operatorname{Var}_-(M_W).
\tag{8}
\]

The scalar anchor coupling already appears in the earlier note. The refinement here uses the square-sum envelope (3) once for the whole vector, avoiding a separate variance bound for each coordinate.

For any coupling of \(X^+,X^-\), put its common law on the latent pair and attach, respectively, Gaussian output densities with means \(X^+\) and \(X^-\) and covariance \(\Sigma\). Their joint relative entropy is \(\tfrac12\mathbb E\|\Sigma^{-1/2}(X^+-X^-)\|_2^2\) in either direction. Forgetting the latent pair cannot increase relative entropy. This proves the first inequality of (4).

To prove the second, interpolate monotonically between the two couplings. The four-spin Lebowitz inequality gives, including repeated labels,

\[
0\le\partial_{J_e}\operatorname{Var}(M_W)
=\operatorname{Cov}(M_W^2,\sigma_u\sigma_v)
\le2F_W(u)F_W(v).
\tag{9}
\]

Indeed, expand \(M_W^2\) and use
\(\operatorname{Cov}(\sigma_x\sigma_y,\sigma_u\sigma_v)\le G(x,u)G(y,v)+G(x,v)G(y,u)\).
GKS gives \(F_W\le F_{W,+}\) along the interpolation. Integrating (9) proves (4). No spin-density oscillation bound is used.

## Annular observation and spatial weight

Return to the prescribed critical free state on \(\mathbb Z^3\), with coupling \(\beta_c\). Let a finite set of existing nearest-neighbor bonds be weakened by amounts

\[
0\le d_{a,e}\le\beta_c,
\qquad L_a=\sum_e d_{a,e}.
\tag{10}
\]

The set, its locations, and \(L_a\) may vary with \(a\). Fix \(R>1\), a real \(f\in C_c^\infty(\mathbb R^3\setminus\{0\})\), and \(\sigma>0\). Choose \(0<r_*<r^*<\infty\) containing its support in \(r_*\le|z|_\infty\le r^*\). Put

\[
q_j=a/R^j,
\qquad U_{a,j}=b(q_j)\sum_x\sigma_x f(q_jx),
\qquad Z_{a,j}=U_{a,j}+\xi_j,
\quad \xi_j\sim N(0,\sigma^2),
\tag{11}
\]

with independent noises. The normalization \(b\) will be specified below and is kept identical in both spin states. Let \(P_{a,n}\) and \(\widetilde P_{a,n}\) denote the original and weakened laws of the first \(n\) observations. Their whitened envelope is

\[
W_{a,n}(x)=\sigma^{-1}
\left[\sum_{j=0}^{n-1}b(q_j)^2 f(q_jx)^2\right]^{1/2}.
\tag{12}
\]

Each site belongs to at most a fixed number of the dilated supports, depending only on \(r^*/r_*\) and \(R\). All supports lie outside radius \(T=r_*/a\). The following elementary convolution bound will retain the defect location:

\[
\sum_{|x|_\infty\ge T}|x|_\infty^{-p}
(1+|x-u|_\infty)^{-q}
\le C(T+|u|_\infty)^{3-p-q},
\quad 0<p,q<3,\quad p+q>3,\quad T\ge1.
\tag{13}
\]

For \(|u|_\infty\le T/2\), compare \(|x-u|_\infty\) with \(|x|_\infty\) and sum the tail. Otherwise put \(U=|u|_\infty>T/2\). On \(|x-u|_\infty\le U/2\), bound the first factor by \(CU^{-p}\) and sum the second over a ball. On the remainder with \(|x|_\infty\le2U\), bound the second factor by \(CU^{-q}\) and sum the first. On \(|x|_\infty>2U\), sum the product tail. Each contribution is at most \(CU^{3-p-q}\), which proves (13).

### Power normalization

Assume only the lattice upper bound

\[
G(x)=\langle\sigma_0\sigma_x\rangle_{\beta_c}^{\mathrm f}
\le C_G(1+|x|_\infty)^{-2\Delta},
\qquad \frac12<\Delta<1,
\tag{14}
\]

and take \(b(q)=cq^{3-\Delta}\), \(c>0\). The full pure-power scaling hypothesis used in [source transport](current-source-transport.md#weak-conformal-limit) supplies (14), but the argument needs no field-law limit once (14) is assumed.

Finite overlap in (12) gives \(W_{a,n}(x)\le C|x|_\infty^{\Delta-3}\mathbf1_{\{|x|_\infty\ge T\}}\), uniformly in \(n\). Applying (13) with \(p=3-\Delta\), \(q=2\Delta\), gives

\[
F_{W_{a,n},0}(u)
\le C(T+|u|_\infty)^{-\Delta}.
\tag{15}
\]

Consequently, in either relative-entropy direction,

\[
\boxed{
D(\widetilde P_{a,n}\Vert P_{a,n}),\quad
D(P_{a,n}\Vert\widetilde P_{a,n})
\le C\sum_{e=\{u,v\}}d_{a,e}
(T+|u|_\infty)^{-\Delta}(T+|v|_\infty)^{-\Delta}
\le C L_a a^{2\Delta}.
}
\tag{16}
\]

The constants depend on the fixed probe, noise, and covariance bound, but not on \(a,n,L_a\), the number of changed bonds, or their locations. This holds for every fixed \(\sigma>0\); there is no large-noise hypothesis. In particular, any \(O(a^{-1})\) bonds may be completely deleted, in any geometry, and the entropy still tends to zero because \(2\Delta>1\).

### Actual variance normalization

Fix the nonnegative compact smooth normalizer \(\psi\) from [normalization flow](normalization-flow.md#setup), equal to one on a ball containing \([0,1]^3\), and use its baseline normalization

\[
b(q)=\left\{\operatorname{Var}_0\!\left(\sum_x\sigma_x\psi(qx)\right)\right\}^{-1/2}.
\tag{17}
\]

The same baseline \(b\) is used for both models in (11); the punctured test \(f\) is independent of \(\psi\). The [strict susceptibility refinement](susceptibility-growth-refinement.md#normalization-consequence) proves \(b(q)=o(q^{13/6})\). Thus

\[
\omega(a)=\sup_{0<q\le a}b(q)q^{-13/6}\longrightarrow0.
\tag{18}
\]

All outward meshes satisfy \(q_j\le a\). Hence (12) gives
\(W_{a,n}(x)\le C\omega(a)|x|_\infty^{-13/6}\mathbf1_{\{|x|_\infty\ge T\}}\).
The unconditional infrared bound \(G(x)\le C(1+|x|_\infty)^{-1}\), recorded with its [primary-source scope](susceptibility-bound.md#imported-inequality), and (13) with \(p=13/6\), \(q=1\), imply

\[
F_{W_{a,n},0}(u)
\le C\omega(a)(T+|u|_\infty)^{-1/6}.
\tag{19}
\]

Therefore, without a scaling-limit or critical-exponent assumption,

\[
\boxed{
D(\widetilde P_{a,n}\Vert P_{a,n}),\quad
D(P_{a,n}\Vert\widetilde P_{a,n})
\le C\omega(a)^2\sum_{e=\{u,v\}}d_{a,e}
(T+|u|_\infty)^{-1/6}(T+|v|_\infty)^{-1/6}
\le C L_a\omega(a)^2a^{1/3}.
}
\tag{20}
\]

In particular \(L_a=O(a^{-1/3})\) still makes both entropies vanish. This includes that many complete bond deletions. The rate of \(\omega(a)\to0\) is not known; (20) retains it explicitly. The weaker bound \(CL_a a^{1/3}\) follows from the earlier constant susceptibility lower bound.

## Signed change under a positive-part condition

There is also a finite-graph extension to \(J^1=J^0+\delta\ge0\), allowing either sign of \(\delta_e\). Set

\[
J^\vee=J^0+\delta^+,
\qquad L_\pm=\sum_e\delta_e^\pm,
\qquad F_\vee(u)=\sum_xW_xG_\vee(x,u),
\qquad S_\pm=\sum_{e=\{u,v\}}\delta_e^\pm F_\vee(u)F_\vee(v).
\tag{21}
\]

Use (8)–(9) to couple each endpoint to the common stronger model. Glue the two couplings along that common spin marginal. The \(L^2\) triangle inequality and the Gaussian argument then prove

\[
\boxed{D(P_1\Vert P_0),\quad D(P_0\Vert P_1)
\le(\sqrt{S_+}+\sqrt{S_-})^2.}
\tag{22}
\]

The coefficient envelope \(W\) is still whitened as in (3), so no additional noise factor is missing in (21)–(22).

The stronger-model potentials can be bounded from the baseline when

\[
\eta=\sup_x\sum_{e=\{u,v\}}\delta_e^+
\{G_0(x,u)+G_0(x,v)\}<1.
\tag{23}
\]

Let \(A\) be the symmetric matrix with \(A_{uv}=\delta_e^+\) on an edge and zero otherwise. Along \(J^0+t\delta^+\), the Lebowitz inequality gives the entrywise differential bound
\(\dot G_t\le G_t A G_t\).
The map \(X\mapsto XAX\) preserves entrywise order on nonnegative matrices. Finite-dimensional differential comparison with its Riccati solution gives

\[
G_t\le H_t=(I-tG_0A)^{-1}G_0,
\qquad0\le t\le1.
\tag{24}
\]

The inverse is its nonnegative Neumann series, since \(\|G_0A\|_{\infty\to\infty}=\eta<1\). Thus

\[
\|F_\vee\|_\infty
\le\frac{\|G_0W\|_\infty}{1-\eta},
\qquad
\boxed{
D(P_1\Vert P_0),\quad D(P_0\Vert P_1)
\le\frac{(\sqrt{L_+}+\sqrt{L_-})^2}{(1-\eta)^2}
\|G_0W\|_\infty^2.
}
\tag{25}
\]

This condition imposes no bound on \(L_-\). For annular observations, the uniform rates (16) and (20) extend with \(L_a\) replaced by \((\sqrt{L_+}+\sqrt{L_-})^2/(1-\eta)^2\). Condition (23) alone gives a supremum bound; the location-dependent weights in (16) and (20) are asserted directly for weakening, not for arbitrary signed changes.

For one concrete signed application under (14), suppose \(|\delta_e|\le Ca\), the changed bonds lie in a ball of radius \(C/a\), and every lattice ball of radius \(r\ge1\) contains at most \(Cr^2\) of their endpoints, counted with bond incidence. Then \(L_++L_-=O(a^{-1})\). Summing the covariance power bound over dyadic shells gives \(\eta=O(a^{2\Delta-1})\to0\), uniformly over the center in (23). Hence both annular observation entropies are \(O(a^{2\Delta-1})\to0\). This covers small coupling changes on such a discrete sheet; it supplies no identity between that perturbation and a conformal change of lattice geometry.

## Exhaustion and countable observation

For the critical-lattice conclusions, keep \(a\), the finite perturbation set, and a finite observation vector fixed, and exhaust by free boxes containing their supports. Baseline finite-box correlations are bounded by the prescribed infinite critical correlations. Finite spin reweighting identifies the limiting perturbed state. Convergence of the relevant finite spin marginals and lower semicontinuity of relative entropy pass every displayed bound to that state. In the signed case, compute (23) with the infinite baseline correlation, which uniformly bounds its finite-box counterpart. No quantitative exhaustion rate is needed.

Now keep the same perturbation at that mesh and let \(n\to\infty\). Relative entropy on a countable product is the supremum of the entropies of its finite coordinate projections. Thus (16), (20), and their signed extensions hold for the entire outward sequence. Whenever the stated right side tends to zero, the full observation laws approach each other in total variation. The vector coupling and variance deficit were used only for finite vectors; the infinite coefficient envelope can have infinite variance.

The observation can include a countable angular family as well. Fix one bounded open annulus \(\mathcal A\) with closure disjoint from zero, choose real \(f_k\in C_c^\infty(\mathcal A)\), and positive constants \(c_k\) satisfying

\[
\sum_{k\ge1}c_k^2\|f_k\|_\infty^2<\infty.
\tag{26}
\]

Observe all rows \((j,k)\) with signal
\(c_k b(q_j)\sum_x\sigma_x f_k(q_jx)\)
and independent \(N(0,\sigma^2)\) noise. For every finite row subset, (26) and the same radial support overlap give exactly the envelopes used in (15) and (19), with one constant independent of the subset. Taking the entropy supremum proves the same bounds for the whole countable scales-by-probes experiment.

Every \(c_k\) is nonzero, and the finite-dimensional Gaussian characteristic factor never vanishes. Equality of these observation laws therefore implies equality of every finite joint law of the chosen signal probes. If the family is dense in \(C_c^\infty(\mathcal A)\) in its usual test-function topology, continuity of distributional pairings extends this identification to all tests there at the chosen outward scales. The square-summable weighting (26) is part of the information estimate; no assertion is made for an unweighted infinity of angular modes.

The inner annular radius stays fixed while the mesh tends to zero. Arbitrarily small annuli at one fixed mesh and arbitrary macroscopic graph deformations are outside these estimates. Neither normalization convergence nor the Kelvin entropy comparison has been established.

## Review

Three independent complete written reviews and a research-lead read passed all 26 equations and the full scope statement without a required correction. Checks covered both FK spin marginals, zero envelope mass, the nonnegative sign-difference matrix, vector whitening, the variance and Gaussian entropy constants, repeated-label Lebowitz bounds, every convolution region, the strict real-mesh normalization modulus, common-upper gluing, the entrywise Riccati comparison, the positive-part condition, and the signed-sheet example. The reviewers also checked the fixed-mesh free-box exhaustion, the fixed perturbation before taking a countable entropy supremum, and the weighted angular-family envelope and identification. The strict susceptibility proof and the earlier scalar FK coupling were read directly. The finite-vector scope, weakening-only spatial weights, and distinction from a Kelvin graph comparison remain explicit.
