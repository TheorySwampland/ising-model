# Signed energy product bound

Research date: 2026-10-08. The normalized comparison below holds on every finite graph. Its proof uses an exact two-replica representation by a four-state clock model and a finite-group positivity argument, supplied in full. No computational certificate, planar embedding, or Ursell-monotonicity premise is needed. No historical novelty is claimed.

## Theorem

Let \(G=(V,E)\) be a finite graph with free boundary and zero external field. Give its Ising model finite real couplings \(\kappa_e\), and let \(J_e\ge|\kappa_e|\) be finite nonnegative comparison couplings. Write

\[
\mu_\kappa(\sigma)=Z_\kappa^{-1}
\exp\!\left(\sum_{e=ij}\kappa_e\sigma_i\sigma_j\right),
\qquad
G_J(i,j)=\mathbb E_J[\sigma_i\sigma_j].
\]

For any vertices \(x,y,u,v\), including repeated vertices,

\[
\boxed{\quad
\left|\operatorname{Cov}_\kappa
(\sigma_x\sigma_y,\sigma_u\sigma_v)\right|
\le
G_J(x,u)G_J(y,v)+G_J(x,v)G_J(y,u).
\quad}
\tag{1}
\]

The pairs \(xy\) and \(uv\) need not be interaction edges. Zero couplings are allowed. The reference is the full positive graph with couplings \(J\).

The coefficient one is sharp: take only the two positive interactions \(xu\) and \(yv\), with four distinct vertices. Then the two probes have mean zero, their covariance is \(G_J(x,u)G_J(y,v)\), and the other crossing product vanishes. The probe pairs can also be included as edges with zero coupling.

## Positivity on the four-state group

Identify the angle group with

\[
\Gamma=(\mathbb Z/4\mathbb Z)^V,
\qquad \theta_i\in\{0,\pi/2,\pi,3\pi/2\},
\]

with uniform probability measure. For any integer charge vector \(q\in\mathbb Z^V\), define the real character function

\[
f_q(\theta)=\cos\!\left(\sum_iq_i\theta_i\right).
\]

**Lemma.** For any finite collection \(q_1,\ldots,q_m\) and signs \(\varepsilon_j\in\{\pm1\}\),

\[
\mathbb E_{\theta,\phi}
\prod_{j=1}^m\bigl[f_{q_j}(\theta)+\varepsilon_jf_{q_j}(\phi)\bigr]
\ge0,
\tag{2}
\]

where \(\theta,\phi\) are independent and uniform on \(\Gamma\).

**Proof.** Let \(n=|V|\), and sample \(a,b\in(\mathbb Z/8\mathbb Z)^V\) uniformly subject to \(a_i\equiv b_i\pmod2\) at every vertex. Set

\[
\theta_i=\frac\pi4(a_i+b_i),
\qquad
\phi_i=\frac\pi4(a_i-b_i)
\pmod{2\pi}.
\tag{3}
\]

The matched-parity domain has \(32\) points per vertex. The map to the two four-state angles has exactly two preimages per vertex, hence \(2^n\) preimages globally. It therefore produces independent uniform \(\theta,\phi\).

For each charge \(q\), the sum and difference identities give

\[
\begin{aligned}
f_q(\theta)+f_q(\phi)
&=2\cos(\pi q\!\cdot\!a/4)\cos(\pi q\!\cdot\!b/4),\\
f_q(\theta)-f_q(\phi)
&=-2\sin(\pi q\!\cdot\!a/4)\sin(\pi q\!\cdot\!b/4).
\end{aligned}
\tag{4}
\]

Let \(r\) be the number of minus signs in (2), and define

\[
F(a)=
\prod_{j:\varepsilon_j=+1}\cos(\pi q_j\!\cdot\!a/4)
\prod_{j:\varepsilon_j=-1}\sin(\pi q_j\!\cdot\!a/4).
\]

Grouping the matched pairs \(a,b\) by their common parity vector \(p\in\{0,1\}^V\), the left side of (2) equals

\[
\frac{2^m(-1)^r}{32^n}
\sum_{p\in\{0,1\}^V}
\left(\sum_{a:\,a\equiv p\ (2)}F(a)\right)^2.
\tag{5}
\]

If \(r\) is even, this is nonnegative. If \(r\) is odd, inversion \(a\mapsto-a\) preserves each parity class and changes the sign of \(F\), so every inner sum is zero. This proves (2). \(\square\)

This is the required Ginibre-type positivity property for the particular finite group used here. The proof does not invoke a positivity property of arbitrary coordinate monomials in a Hadamard-transformed vector measure.

## Normalized clock comparison

For a real edge-coupling field \(L\), let

\[
\langle F\rangle^{\rm clk}_L
=\frac1{\mathcal Z_L}
\mathbb E_{\theta\ {
m uniform}}
\left[F(\theta)
\exp\!\left(2\sum_{e=ij}L_e\cos(\theta_i-\theta_j)\right)\right].
\tag{6}
\]

The normalizer \(\mathcal Z_L\) is strictly positive for every finite real \(L\).

**Lemma.** If \(J_e\ge|\kappa_e|\), then every real character satisfies

\[
\boxed{\qquad
\bigl|\langle f_q\rangle^{\rm clk}_\kappa\bigr|
\le\langle f_q\rangle^{\rm clk}_J.
\qquad}
\tag{7}
\]

**Proof.** Put \(g_e(\theta)=\cos(\theta_i-\theta_j)\), which is itself a real character. For either sign,

\[
\begin{aligned}
&\mathcal Z_J\mathcal Z_\kappa
\left(\langle f_q\rangle^{\rm clk}_J
\mathbin{\pm}\langle f_q\rangle^{\rm clk}_\kappa\right)\\
&=\mathbb E_{\theta,\phi}
\left[(f_q(\theta)\mathbin{\pm}f_q(\phi))
\exp\!\left(2\sum_eJ_eg_e(\theta)+2\sum_e\kappa_eg_e(\phi)\right)\right].
\end{aligned}
\tag{8}
\]

The exponent is exactly

\[
\sum_e(J_e+\kappa_e)[g_e(\theta)+g_e(\phi)]
+\sum_e(J_e-\kappa_e)[g_e(\theta)-g_e(\phi)].
\tag{9}
\]

All scalar coefficients in (9) are nonnegative. Expand the exponential in those sum and difference factors. Each integrated monomial, including its leading target factor from (8), is nonnegative by (2). Repeated factors are permitted in that lemma. The expansion is absolutely convergent on this finite space because all character functions are bounded and the couplings are finite.

Thus both quantities in parentheses in (8) are nonnegative. Dividing by \(\mathcal Z_J\mathcal Z_\kappa>0\) proves (7), and also shows that its right side is nonnegative. In particular, the proof keeps the mixed normalizer \(\mathcal Z_J\mathcal Z_\kappa\) throughout; it never replaces a signed normalizer by a positive one. \(\square\)

## Replica identity and proof of the theorem

Take independent Ising replicas \(\sigma,\tau\) with the same couplings \(L\), and set

\[
z_i=e^{i\theta_i}
=\frac{\sigma_i+\tau_i}{2}
+i\frac{\tau_i-\sigma_i}{2}
=\frac{e^{-i\pi/4}}{\sqrt2}(\sigma_i+i\tau_i).
\tag{10}
\]

This is a bijection from the four possible spin pairs to the four clock states. Moreover,

\[
\sigma_i\sigma_j+\tau_i\tau_j
=2\cos(\theta_i-\theta_j).
\tag{11}
\]

The product of the two Ising laws is therefore exactly the clock law (6). No approximation or trace over extra interactions is involved.

Put \(\alpha=\theta_x+\theta_y\) and \(\beta=\theta_u+\theta_v\). Direct multiplication in (10) gives

\[
\begin{aligned}
\cos\alpha
&=\frac{\sigma_x\tau_y+\tau_x\sigma_y}{2},\\
\sin\alpha
&=\frac{\tau_x\tau_y-\sigma_x\sigma_y}{2}.
\end{aligned}
\tag{12}
\]

The corresponding formulas hold for \(\beta\). Define

\[
F_{-,L}=\langle\cos(\alpha-\beta)\rangle^{\rm clk}_L,
\qquad
F_{+,L}=\langle\cos(\alpha+\beta)\rangle^{\rm clk}_L.
\]

By independence of the two replicas and the elementary trigonometric identities,

\[
\begin{aligned}
F_{-,L}-F_{+,L}
&=2\mathbb E_L[\sin\alpha\sin\beta]\\
&=\operatorname{Cov}_L(\sigma_x\sigma_y,\sigma_u\sigma_v),
\end{aligned}
\tag{13}
\]

and

\[
\begin{aligned}
F_{-,L}+F_{+,L}
&=2\mathbb E_L[\cos\alpha\cos\beta]\\
&=G_L(x,u)G_L(y,v)+G_L(x,v)G_L(y,u).
\end{aligned}
\tag{14}
\]

In (13), the four replica terms give twice the covariance before division by two. In (14), they give two copies of each crossing product. These identities hold even when labels coincide.

Both cosine observables are real characters of the clock group. Apply (7) separately to them and use (13)–(14):

\[
\begin{aligned}
|\operatorname{Cov}_\kappa(\sigma_x\sigma_y,\sigma_u\sigma_v)|
&=|F_{-,\kappa}-F_{+,\kappa}|\\
&\le |F_{-,\kappa}|+|F_{+,\kappa}|\\
&\le F_{-,J}+F_{+,J}\\
&=G_J(x,u)G_J(y,v)+G_J(x,v)G_J(y,u).
\end{aligned}
\tag{15}
\]

This proves (1). \(\square\)

## Fourth cumulant and current phase

Write the zero-field fourth Ursell function as

\[
U_L(x,y,u,v)=\mathbb E_L[\sigma_x\sigma_y\sigma_u\sigma_v]
-G_L(x,y)G_L(u,v)
-G_L(x,u)G_L(y,v)
-G_L(x,v)G_L(y,u).
\]

Subtracting (13) from (14) shows

\[
F_{+,L}=-\frac12U_L.
\]

Thus the same character comparison proves, for every \(J\ge|\kappa|\),

\[
\boxed{\qquad |U_\kappa(x,y,u,v)|\le-U_J(x,y,u,v).\qquad}
\tag{16}
\]

In particular, the fourth ferromagnetic deficit is nonnegative and increases when positive couplings increase. This conclusion is proved here directly for the fourth cumulant; it does not rely on the qualified general-order monotonicity proof discussed in the [source audit](../../../../../../critical-3d-ising-conformal-limit-defect/msg/cjn-source-qualification.md).

For \(J=|\kappa|\), the exact current identity in the [four-replica interface](../../../../../../critical-3d-ising-conformal-limit-defect/msg/energy-four-replica-interface.md) now gives the previously missing normalized phase estimate. Choose \(\eta_e\in\{\pm1\}\) with \(\kappa_e=\eta_eJ_e\). If \(\nu_J^{\rm conn}\) is the positive double-current law with sources \((\{x,y,u,v\},\varnothing)\), conditioned that the four distinct terminals are connected, then

\[
\left|\mathbb E_{\nu_J^{\rm conn}}
\prod_e\eta_e^{n_{1,e}+n_{2,e}}\right|
\le\left(\frac{Z_\kappa}{Z_J}\right)^2.
\tag{17}
\]

The sign on a zero-coupling edge is immaterial. If the positive connected-current sum is zero, both corresponding Ursell numerators are zero and no conditioned current law is needed. Equation (17) follows from (16) and the algebraic current identity; it does not require transferring current connectivity to an increasing event of augmented FK graphs.

## Infinite-volume passage

Apply (1) in finite free domains. All observables involved are bounded cylinder functions, so their expectations and covariances pass through local weak convergence. Therefore the same comparison holds for any signed free-volume subsequential limit, with the corresponding infinite-volume positive free propagators on the right. No assertion about arbitrary low-temperature signed Gibbs states is needed for this passage.

In the cubic setting of this unit, take \(|\kappa_e|\le\beta_c\) and the homogeneous positive reference \(J_e=\beta_c\). Ferromagnetic domain monotonicity bounds each finite reference factor by the full critical propagator \(G_c\). Consequently the canonical signed state satisfies

\[
\boxed{\quad
|\operatorname{Cov}_\kappa(\sigma_x\sigma_y,\sigma_u\sigma_v)|
\le G_c(x,u)G_c(y,v)+G_c(x,v)G_c(y,u).
\quad}
\tag{18}
\]

Here the previously established critical signed-state uniqueness identifies the free-volume limit with the canonical state. The estimate is uniform in the volume, the sign pattern, and the softened coupling magnitudes.

For duplicated layers, label matching-site spins by \(\sigma_a,\tau_a\). The immediate rung version is

\[
|\operatorname{Cov}_\kappa(\sigma_a\tau_a,\sigma_b\tau_b)|
\le G_+(\sigma_a,\sigma_b)G_+(\tau_a,\tau_b)
+G_+(\sigma_a,\tau_b)G_+(\tau_a,\sigma_b),
\tag{19}
\]

where \(G_+\) belongs to the full positive coupled graph. This does not replace that graph by a decoupled halfgraph or by signed-model propagators.

## Verification and attribution

The proof was independently reconstructed by the root agent and audited separately by `finite_audit/covariance_skeptic` and `finite_audit/contact_skeptic`. The review checks the finite-group covering multiplicity, parity-class squares, mixed partition normalization, replica factors, repeated labels, and the local-limit passage. See the [written review](../../../../../../critical-3d-ising-conformal-limit-defect/msg/signed-energy-product-review.md).

The positivity lemma is of Ginibre type. The original 1970 article's complete text was not directly inspected in this derivation, so no claim about a precise earlier formulation or novelty is made. Equations (2)–(15) constitute the self-contained proof used here. No numerical test or symbolic certificate is required for the general result.
