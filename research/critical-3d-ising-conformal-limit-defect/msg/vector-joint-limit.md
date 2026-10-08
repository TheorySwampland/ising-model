# Joint contact-limit interface

Date: 2026-10-08. This historical record concerns the infinite-slice Markov/Kipnis–Varadhan route. Its unconditional result was [the scalar distribution-space limit and joint tightness](../work/line-distribution-limit.md), and its Markov identification gap remains unresolved. The subsequent [joint contact theorem](../work/vector-joint-contact.md) now identifies the actual independent two-component Gaussian law through the finite energy-bundle theorem, without that premise. The missing Markov hypothesis below must still not be hidden inside the spectral notation.

## Actual gap

Let \(S_k=(\sigma_{x,y,k})_{(x,y)\in\mathbb Z^2}\) be the entire transverse slice in the canonical straight-twist state. This is a stationary process on a compact standard Borel space. Longitudinal reflection makes its two-slice law symmetric.

Consequently the kernel

\[
Kf(s)=\mathbb E[f(S_1)\mid S_0=s]
\]

exists, preserves constants, is a contraction on \(L^2(\pi)\), and is self-adjoint, where \(\pi\) is the slice marginal. Longitudinal bond reflection positivity gives \(\langle f,Kf\rangle_\pi\ge0\), first for bounded cylinder functions and then by \(L^2\) density. Thus \(0\le K\le I\).

These facts construct a reversible Markov chain with transition \(K\), but do not prove that this chain has the actual Ising process's multipoint law. In particular,

\[
\mathbb E[f(S_0)f(S_n)]=\langle f,K^nf\rangle_\pi
\]

is established only for \(n=0,1\) by this construction. The positive transfer measure already proved in the unit cannot silently be declared the spectral measure of \(K\).

One useful diagnostic follows from site reflection positivity. Apply it to \(f(S_1)-Kf(S_0)\), obtaining

\[
C_f(2)-\|Kf\|_{L^2(\pi)}^2\ge0.
\]

Vanishing of this conditional residual is not supplied by the existing covariance bounds.

A sufficient missing statement is uniqueness of the signed halfspace Gibbs law with the entire slice \(S_0=s\) pinned, for \(\pi\)-almost every \(s\). Conditioning on that slice creates arbitrary-sign external fields on the first free layer. The existing Newman comparison is expressly a zero-external-field theorem; the [original source](https://math.nyu.edu/faculty/newman/disordered_ising_systems.pdf) states that scope. The [Ding–Song–Sun field comparison](https://arxiv.org/pdf/2107.09243), equation (1.1) and Theorem 1.1, requires nonnegative internal couplings, absent in this signed halfspace. Neither result directly closes the conditional uniqueness gap.

The separate [slice audit](slice-markov-review.md) records the source check on global Markov properties and the failure of deriving the needed assertion from extremality or finite-strip convergence alone. An Edwards–Sokal route through finite occupied clusters was considered but has not been completed: independent root spins before pinning the plane do not by themselves prove conditional independence of the two bond laws afterwards.

## Verified KV source

The directly read primary discrete-time source is Kipnis and Varadhan, [“Central limit theorems for additive functionals of reversible Markov chains and applications”](https://www.numdam.org/article/AST_1985__132__65_0.pdf), Astérisque 132 (1985), Theorem 3.1, printed p. 67. It assumes a stationary ergodic reversible Markov chain and a centered square-integrable observable satisfying a Dirichlet-form dual bound. It produces a stationary martingale approximation with a maximal \(o_{\mathbb P}(\sqrt N)\) remainder and a functional CLT. Its proof is announced there and developed in the subsequent paper.

In operator notation its hypothesis is satisfied by

\[
H_{-1}(F):=\int_{[0,1]}\frac{d\rho_F(\lambda)}{1-\lambda}<\infty,
\]

because

\[
|\langle F,\psi\rangle|
\le H_{-1}(F)^{1/2}
\langle\psi,(I-P)\psi\rangle^{1/2}
=\sqrt{\frac{H_{-1}(F)}2}
\left(\mathbb E|\psi(S_1)-\psi(S_0)|^2\right)^{1/2}.
\]

If the actual slice process were proved Markov, its longitudinal mixing would give ergodicity, and its kernel would be nonnegative by the preceding reflection argument. For \(F=\alpha V_x+\gamma V_y\), the exact transverse symmetry would then identify

\[
\rho_F=(\alpha^2+\gamma^2)\rho_V,
\qquad
H_{-1}(F)
=(\alpha^2+\gamma^2)\sum_{n\ge0}C(n)<\infty.
\]

The covariance sum is already finite by spatial folding. The unresolved part is the identification with the actual Markov process, not this integral estimate. No conditional KV conclusion is adopted as an actual-model result in the working theorem.

For a future vector upgrade, the component martingale approximations must be handled jointly, with their common filtration and cross brackets, or an equivalent multivariate theorem must be applied. Separate scalar CLTs and zero cross covariance alone do not prove a joint Gaussian law.

## Unconditional progress

The distribution-space note proves the following without the Markov premise:

* Each fixed component converges along the full mesh family in a separable Hermite Hilbert space continuously embedded in \(\mathcal S'(\mathbb R)\), to scalar white noise of intensity \(\chi\).
* The pair is jointly tight in the product Hilbert space.
* Scalar moment bounds give all-order Hilbert norm control and uniform integrability of every finite mixed-component Schwartz product.
* If a future argument identifies the joint Gaussian law, those existing bounds immediately pass all mixed moments; no further exponential estimate is required.

Thus the unresolved joint-law interface is isolated, while the actual scalar contact limit is strengthened. None of these statements concerns the original three-dimensional bulk field or repairs the non-tight elementary displacement normalization.

## Independent review

The complete distribution-space note was independently read by the reactivated covariance skeptic. The review passed the constants \(3\chi\zeta(3)\), the compact \(\mathcal H_{-2}\to\mathcal H_{-3}\) embedding, identification through the countable Gaussian coordinate laws, continuity into the strong Schwartz dual, and the all-order Hilbert constants \(3\) and \(6\). It also checked mixed-product uniform integrability and the non-Gaussian \((\mathsf W,\varepsilon\mathsf W)\) example. No additional numerical computation was performed.
