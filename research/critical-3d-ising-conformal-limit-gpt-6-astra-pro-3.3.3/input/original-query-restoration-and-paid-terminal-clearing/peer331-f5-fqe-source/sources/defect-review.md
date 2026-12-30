# Independent review of the signed energy product theorem

Review date: 2026-10-08. **PASS.** The complete current [canonical proof](../../../../../critical-3d-ising-conformal-limit-defect/work/signed-energy-product.md), equations (1)–(19), was read and independently reconstructed. No mathematical correction is required. The theorem gives coefficient one on every finite free zero-field Ising graph, with arbitrary finite signed couplings and the full positive comparison \(J\ge|\kappa|\). It is independent of the earlier finite certificates and of the qualified general-order Ursell-monotonicity source.

The separate [clock comparison review](../../../../../critical-3d-ising-conformal-limit-defect/msg/clock-comparison-review.md) was also read. Its independent covering count, positivity calculation, normalization, and replica identities agree with the checks below. No numerical calculation or computational certificate was used in this review.

The research lead separately read the full canonical equations (1)–(19) and the clock review and reported **PASS**. The canonical uniqueness citation was subsequently changed to the direct [thermodynamic theorem](../../../../../critical-3d-ising-conformal-limit-defect/work/thermodynamic-limit.md); that is a citation correction, with no change to the reviewed mathematics.

## Covering and finite-group positivity

For one vertex, the allowed half-angle pairs are

\[
\mathcal D=\{(a,b)\in(\mathbb Z/8\mathbb Z)^2:a\equiv b\pmod2\},
\qquad |\mathcal D|=32.
\]

The map

\[
(a,b)\longmapsto
\left(\frac\pi4(a+b),\frac\pi4(a-b)\right)
\]

takes values in a pair of four-state angle groups. It is onto: if the two target angles are \(k\pi/2\), \(\ell\pi/2\), the solutions have \(a\equiv k+\ell\pmod4\), \(b\equiv k-\ell\pmod4\). Exactly two solutions occur modulo eight. Equivalently, the kernel is \(\{(0,0),(4,4)\}\). The full map therefore has precisely \(2^{|V|}\) preimages for every clock pair. Uniform measure on the matched-parity domain pushes forward to independent uniform clock configurations.

For any integer charge vector, the sum of its two cosine characters factors into twice a cosine in \(a\) times the same cosine in \(b\); their difference factors into minus twice the corresponding sine product. If a product contains \(m\) factors, of which \(r\) are differences, its uniform integral is exactly

\[
\frac{2^m(-1)^r}{32^{|V|}}
\sum_{p\in\{0,1\}^{V}}
\left(\sum_{a\equiv p\ (2)}F(a)\right)^2,
\]

with the \(F\) stated in the canonical proof. Conditional on the parity vector, \(a\) and \(b\) run independently through the same coset, which is the reason the sums are squares. There is no assumption that multiplication by two is invertible on the four-state group.

When \(r\) is odd, inversion \(a\mapsto-a\) preserves every parity coset, leaves the cosine factors unchanged, and reverses every sine factor. Each inner sum consequently vanishes. When \(r\) is even, the prefactor is positive. This establishes the mixed-sign positivity for arbitrary integer charges, repeated factors, and constant characters. The canonical denominator \(32^{|V|}\) is correct; setting \(m=0\) yields one.

## Mixed normalization

For the two clock systems, the identity

\[
2J_eg_e(\theta)+2\kappa_eg_e(\phi)
=(J_e+\kappa_e)[g_e(\theta)+g_e(\phi)]
+(J_e-\kappa_e)[g_e(\theta)-g_e(\phi)]
\]

has exactly the coefficients needed for the preceding positivity lemma. Both are nonnegative under \(J_e\ge|\kappa_e|\). Each \(g_e\) is a cosine character with charge vector \(\mathbf1_i-\mathbf1_j\).

After inserting either target factor \(f(\theta)+f(\phi)\) or \(f(\theta)-f(\phi)\), every integrated term of the exponential expansion is nonnegative. The exchange of integration and the series is justified: the absolute sum is bounded, for example, by \(2\exp(4\sum_eJ_e)\). The graph and couplings are finite.

Most importantly, the integral equals

\[
\mathcal Z_J\mathcal Z_\kappa
\big(\langle f\rangle_J^{\rm clk}
\mathbin\pm\langle f\rangle_\kappa^{\rm clk}\big).
\]

The denominator is the **mixed product**, with both factors strictly positive. It is not replaced by \(\mathcal Z_J^2\). Dividing therefore gives the normalized comparison

\[
|\langle f\rangle_\kappa^{\rm clk}|
\le\langle f\rangle_J^{\rm clk}
\]

without a partition-ratio loss. This step addresses precisely the normalization issue left open by the former current and Hadamard-vector arguments.

## Replica factors and coefficient one

The map

\[
z_i=\frac{\sigma_i+\tau_i}{2}
+i\frac{\tau_i-\sigma_i}{2}
\]

bijects the four pairs of Ising spins with \(1,i,-1,-i\). It satisfies

\[
2\operatorname{Re}(z_i\overline z_j)
=\sigma_i\sigma_j+\tau_i\tau_j.
\]

Thus the two independent Ising replicas at couplings \(L\) have exactly the clock law with exponent \(2\sum_eL_e\cos(\theta_i-\theta_j)\). With the canonical uniform-measure convention,

\[
\mathcal Z_L=\left(\frac{Z_L}{2^{|V|}}\right)^2.
\]

For \(\alpha=\theta_x+\theta_y\), direct multiplication gives

\[
\cos\alpha=\frac{\sigma_x\tau_y+\tau_x\sigma_y}{2},
\qquad
\sin\alpha=-\frac{\sigma_x\sigma_y-\tau_x\tau_y}{2}.
\]

Using the corresponding formula for \(\beta=\theta_u+\theta_v\), the difference of the two cosine expectations is

\[
\begin{aligned}
F_{-,L}-F_{+,L}
&=2\mathbb E[\sin\alpha\sin\beta]\\
&=\frac12\mathbb E[
(\sigma_x\sigma_y-\tau_x\tau_y)
(\sigma_u\sigma_v-\tau_u\tau_v)]\\
&=\operatorname{Cov}_L(\sigma_x\sigma_y,\sigma_u\sigma_v).
\end{aligned}
\]

The factor \(1/2\) is canceled by the two equal same-replica terms in the independent-replica covariance identity.

Their sum is

\[
\begin{aligned}
F_{-,L}+F_{+,L}
&=2\mathbb E[\cos\alpha\cos\beta]\\
&=G_L(x,u)G_L(y,v)+G_L(x,v)G_L(y,u).
\end{aligned}
\]

The four expanded replica terms give two copies of each crossing product, canceled by the prefactor \(1/2\). Applying normalized comparison separately to the two cosine characters proves the canonical coefficient-one inequality. Bounding only the all-plus character would give a weaker coefficient-two argument; the second character is what restores coefficient one.

These are pointwise trigonometric and replica identities. They remain valid when endpoints coincide, including a degenerate probe \(\sigma_x^2=1\), and do not require the probe pairs to be interaction edges. Repeated labels merely change the integer charge vector. Zero couplings leave the exponential proof unchanged.

The stated two-dimer sharpness example is exact. The two probes have zero mean, the first crossing product equals their covariance, and the other crossing product vanishes. Thus coefficient one cannot be improved in the theorem's stated class.

## Ursell and phase consequence

At zero field, the canonical definition of the fourth Ursell function gives

\[
F_{+,L}=-\frac12U_L.
\]

The factor is \(1/2\), because the clock construction uses two Ising replicas. It is distinct from the \(1/4\) factor in the earlier four-replica Hadamard identity. Normalized character comparison consequently proves

\[
|U_\kappa|\le-U_J
\]

for arbitrary finite \(J\ge|\kappa|\), including repeated labels. Taking both coupling fields nonnegative proves fourth-Ursell monotonicity directly; no general-order monotonicity source is needed.

For four distinct terminals, the algebraic current identity is \(U_\kappa=-2I_\kappa/z_\kappa^2\), where \(I\) is the all-connected double-current numerator. Dividing the proved Ursell comparison by its positive-reference counterpart gives the phase bound in canonical equation (17), since \(z_\kappa/z_J=Z_\kappa/Z_J\). If \(I_J=0\), absolute domination of its summands gives \(I_\kappa=0\); the stated zero-denominator convention is correct.

This conclusion does not contradict the [current-conditioning obstruction](../../../../../critical-3d-ising-conformal-limit-defect/msg/current-phase-conditioning.md). The normalized phase inequality is now proved by a different representation; the failed step was the transfer of current connectivity to an augmented-FK conditional balancedness indicator.

Likewise, the negative local Hadamard-vector covariances remain correct. The present positivity cone consists of cosine characters and their duplicated sums and differences, not arbitrary coordinate monomials in that vector base.

## Infinite-volume and rung scope

The finite inequality passes through a signed free-volume subsequential limit because every spin product involved is a bounded cylinder function. The positive free propagators have the corresponding ferromagnetic exhaustion limit. The canonical text correctly restricts this general passage to free limits, without claiming the estimate for every possible signed low-temperature Gibbs state.

For the unit's cubic field \(|\kappa_e|\le\beta_c\), taking the homogeneous positive reference and using domain monotonicity bounds each finite factor by the full critical \(G_c\). The previously reviewed critical signed uniqueness theorem then identifies the signed free limit with the canonical Gibbs state. Uniformity in signs, weakened magnitudes, and volume follows directly from the finite theorem; no geometry-dependent normalizer or interchange of a growing insertion with an infinite partition function is used.

The rung corollary is simply the same four-vertex inequality on the complete positive coupled graph. It does not replace the full reference by an uncoupled layer or by propagators in the signed model. Thus the earlier counterexamples to those different comparisons remain properly scoped.

## Attribution and audit boundary

The mathematical proof is self-contained through the finite-group identity and the replica algebra. The review does not claim inspection of an unread formulation in the original Ginibre article, and makes no novelty assertion. Its infinite-volume use depends only on the unit's already reviewed positive free-state limit and critical signed uniqueness results. No further hypotheses, computational certificates, or numerical tests are required for the stated general finite theorem.
