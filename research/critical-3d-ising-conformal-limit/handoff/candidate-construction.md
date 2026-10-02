# Candidate Construction Reference

旧候选构造的排除审计；来源与参考性质统一见 [README.md](README.md)。相关正式记录见 [formulation-audit.md](../work/formulation-audit.md)。

## Scope

以下论证分别使用条件中心性、有限四阶矩、齐次性或有限 chaos 等假设，不能合并为排除所有非高斯构造的结论，也不证明一般场的旋转不变性。无限 chaos 构造未被排除；Gaussian zero mode 对维数计数的影响在最后一节说明。

## Fourth-Moment Construction Audit

Source: [Fourth-Moment Audit](README.md#fourth-moment-audit).

### Shared Bound

The fourth-order arguments below use the positive-test Ising pairing bound:
\[
\mathbb E\Phi(f)^4\le 3\bigl(\mathbb E\Phi(f)^2\bigr)^2,
\qquad f\ge0.
\]

### Centered Gaussian Covariance Mixture

Suppose, conditional on a latent variable \(H\), \(\Phi\) is a centered Gaussian random distribution with covariance \(C_H\). Then
\[
\mathbb E\Phi(f)^4
=3\mathbb E[C_H(f,f)^2]
\ge3\bigl(\mathbb E C_H(f,f)\bigr)^2.
\]
The pairing upper bound forces equality, hence
\[
\operatorname{Var}(C_H(f,f))=0.
\]
Apply this to a countable dense family of nonnegative tests and their sums. Polarization fixes \(C_H(f,g)\) on the positive cone; differences of nonnegative tests span the test space. Continuity therefore gives \(C_H=C\) almost surely, and the unconditional field is Gaussian.

This excludes random amplitudes, random anisotropic Gaussian covariances, and Gaussian orientation mixtures. It assumes **conditional centering**; arbitrary Gaussian location mixtures are outside the claim.

### Infinitely Divisible Field

Suppose every finite vector of smeared fields is infinitely divisible and has finite fourth moments. For a nonnegative test \(f\), its Lévy measure satisfies
\[
\kappa_4(\Phi(f))=\int_{\mathbb R}u^4\,\nu_f(du)\ge0.
\]
Pairing gives \(\kappa_4(\Phi(f))\le0\), so \(\nu_f=0\). For a finite vector of nonnegative tests, every coordinate projection of its Lévy measure vanishes; consequently the vector Lévy measure vanishes. These vectors are Gaussian, and taking differences extends the conclusion to arbitrary tests.

This excludes non-Gaussian independently scattered noise, Poisson shot noise, and their linear images. Neither reflection positivity nor radial covariance is needed for this exclusion.

### Finite Local Wick Polynomial

Here the precise assumptions are:

* \(G_1,\ldots,G_m\) are independent centered homogeneous Gaussian random distributions, with positive dimensions \(\delta_j>0\).
* \(\Phi\) is a finite local differential Wick polynomial in them. Each homogeneous component exists in \(L^2\) after smearing and obeys its canonical scaling law.
* The covariance of \(\Phi\) is homogeneous **as a distribution**, with dimension \(0<\Delta<1\).
* The positive-test fourth pairing bound holds.

Reflection positivity of the Gaussian bases is unnecessary for the following argument.

Decompose the polynomial by physical scaling weight,
\[
\Phi=\sum_\alpha\Phi_\alpha,\qquad
\alpha=\sum_j q_j\delta_j+\text{total derivative order}.
\]
For \(f_t(x)=t^{-3}f(x/t)\),
\[
\left\|\sum_\alpha t^{-\alpha}\Phi_\alpha(f)\right\|_2^2
=t^{-2\Delta}\|\Phi(f)\|_2^2.
\]
The largest and smallest surviving powers, examined as \(t\downarrow0\) and \(t\uparrow\infty\), force every nonzero component to have weight \(\Delta\). Because \(\Delta<1\) and every \(\delta_j>0\), no derivative occurs.

Let \(L=\sum_j\delta_jL_j\) be the weighted Gaussian Ornstein–Uhlenbeck generator. For \(F=\Phi(f)\),
\[
LF=-\Delta F.
\]
Wick multiplication places \(F^2\) in spectral weights \(\kappa\le2\Delta\). Writing \(J_\kappa\) for the corresponding orthogonal projection, the diffusion identity gives
\[
\sum_\kappa\kappa\|J_\kappa(F^2)\|_2^2
=\frac{4\Delta}{3}\mathbb EF^4,
\]
and therefore
\[
\boxed{
\kappa_4(F)=
\frac{3}{2\Delta}
\sum_{\kappa>0}(2\Delta-\kappa)
\|J_\kappa(F^2)\|_2^2\ge0.
}
\]
Pairing forces equality for \(f\ge0\). Equality implies
\[
\Gamma(F)=\Delta\,\mathbb EF^2
\quad\text{almost surely}.
\]

The historical equality argument also treats smeared Wick fields that need not depend on finitely many Gaussian coordinates. Choose finite-dimensional Gaussian projections respecting the independent sectors and put \(F_N=\mathbb E[F\mid P_N]\). Conditional Jensen gives
\[
\Gamma(F_N)\le\mathbb E[\Gamma(F)\mid P_N]
=\Delta\,\mathbb EF^2.
\]
Each \(F_N\) is an ordinary polynomial with globally bounded weighted gradient, hence is affine. Centering makes it linear. Taking the \(L^2\) limit puts \(F\) in the first Wiener chaos. Differences of nonnegative tests then show that the complete field is Gaussian.

Thus even choosing a **non-reflection-positive low-dimension Gaussian base** and taking a Wick power cannot evade the Ising fourth-moment obstruction.

反射正径向 Gaussian 基底另有维数计数障碍，统一见下文 [Gaussian Composite Scaling](#gaussian-composite-scaling)。

## Finite-Chaos Construction Audit

Source: [Finite-Chaos Audit](README.md#finite-chaos-audit).

### Finite Wiener Chaos

Let \(X=\Phi(f)\), with \(f\ge0\). The pairing bound gives
\[
\mathbb E X^{2m}\le(2m-1)!!\,v^m,\qquad v=\mathbb EX^2.
\]
Consequently,
\[
\mathbb E e^{tX^2}
\le(1-2tv)^{-1/2}<\infty
\qquad(0<t<(2v)^{-1}).
\]
Suppose
\[
X=\sum_{q=0}^{Q}I_q(u_q),\qquad u_Q\ne0,\quad Q\ge2.
\]
Symmetric-tensor polarization provides a unit Gaussian direction \(h\) with
\(\langle u_Q,h^{\otimes Q}\rangle\ne0\). For \(G=W(h)\),
\[
\mathbb E[X\mid G]
=\sum_{q=0}^{Q}\langle u_q,h^{\otimes q}\rangle H_q(G)
=:P(G),
\]
a polynomial of degree \(Q\). Conditional Jensen gives
\[
\mathbb E e^{tX^2}\ge\mathbb E e^{tP(G)^2}=\infty,
\]
since \(P(g)^2\) grows like \(g^{2Q}\). This is a contradiction. The conditional-projection identity is explicitly recorded in [Malicet–Nourdin–Peccati–Poly, §3.5](https://arxiv.org/pdf/1503.02154).

If a field has a nonzero higher-chaos component, some nonnegative compactly supported smooth test detects it: otherwise decomposition of signed tests into differences of nonnegative tests would annihilate that component. Therefore the bound forces the entire finite-chaos field into first chaos, after centering. This argument requires neither scaling nor reflection positivity.

### Gaussian Composite Scaling

There is also an independent scaling obstruction. For jointly isotropic, reflection-positive scalar Gaussian power fields with nonconstant, decaying covariances, their dimensions satisfy
\[
\delta_j\ge\frac12.
\]
One elementary proof uses the established Stieltjes fiber representation. Writing \(s=3/2-\delta\), the fiber is \((q^2+\kappa^2)^{-s}\). A nonzero Stieltjes representation has
\[
q^2f(q)\longrightarrow \rho((0,\infty))>0
\]
or infinity, whereas \(s>1\) would give zero. Thus \(\delta\ge1/2\); the radial power-kernel restriction is also stated in [Neeb–Ólafsson, Proposition 6.1](https://arxiv.org/pdf/1206.2039). Positive resolvent mixtures for the admissible fractional Gaussian fields are given in [Gubinelli–Hofmanová, Theorem 7.1](https://link.springer.com/article/10.1007/s00220-021-04022-0).

A scale-homogeneous local Wick monomial with \(q\) factors and \(N\) derivatives has dimension
\[
\Delta=\sum_{j=1}^{q}\delta_j+N.
\]
Hence:

* With \(\Delta\le3/4\), only derivative-free first chaos survives, so the field is isotropic Gaussian.
* A derivative-free polynomial of jointly isotropic scalar fields is automatically rotation invariant. Any anisotropic homogeneous composite therefore needs derivatives and has \(\Delta\ge3/2\); if nonlinear and all factors are nonconstant, \(\Delta\ge2\).
* A continuous homogeneous spectral density then has degree \(2\Delta-3\ge0\), so it cannot decay in every ultraviolet direction.

For the usual direct inheritance construction, where every Gaussian label is a geometric scalar and the differential polynomial itself commutes with the cubic mirrors, there is a sharper bound: anisotropy needs \(N\ge4\). Odd ranks vanish under inversion, and invariant rank-two tensors are multiples of \(\delta_{ij}\). Thus anisotropic linear composites have \(\Delta\ge9/2\), and nonlinear ones have \(\Delta\ge5\). This sharper statement should not be extended without proof to constructions that combine spatial reflections with permutations of Gaussian species.

The historical example illustrates the excluded high-dimension case. Take independent three-dimensional massless GFFs \(\phi,\psi\), and define
\[
P=\phi\psi,\qquad
D=\sum_i\partial_i^4-\frac35\left(\sum_i\partial_i^2\right)^2,
\qquad \Phi=DP.
\]
The product exists by an \(L^2\) mollifier limit because its covariance is proportional to \(|x|^{-2}\), which is locally integrable. Its polynomial moments converge by finite-chaos hypercontractivity. Since \(D\) preserves support and commutes with every coordinate and diagonal mirror, \(\Phi\) inherits full polynomial reflection positivity for those mirrors. Flipping \(\phi\) gives spin-flip symmetry.

However,
\[
\Delta_\Phi=5,\qquad
F_\Phi(k)=c\,\frac{H_4(k)^2}{|k|},\qquad
H_4(k)=\sum_i k_i^4-\frac35|k|^4.
\]
This density is nonradial and grows with homogeneous degree seven. Furthermore, every nonzero smear lies in second chaos and satisfies
\[
\kappa_4(X)=48\sum_j\lambda_j^4>0,
\]
already contradicting the fourth-order Ising bound.

Global Gaussian zero modes can lower nonlinear scaling dimensions, so the dimension-counting statements above require the stated nonconstant, decaying bases. The [finite-chaos argument](#finite-wiener-chaos) still applies to finite-chaos constructions containing such zero modes.
