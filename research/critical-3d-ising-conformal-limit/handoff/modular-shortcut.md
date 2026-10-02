# Modular Shortcut Reference

旧 modular 捷径审计，记录谱条件与 parallel-wedge 关系不能直接补足的几何步骤；来源与参考性质统一见 [README.md](README.md)。正式谱锥结果见 [polynomial-round-cone.md](../work/polynomial-round-cone.md)。

Source: [Modular Audit](README.md#modular-audit); the massive derivative-field calculation comes from [Modular Counterexample](README.md#modular-counterexample).

## Scope

下列 derivative-field 例子不满足项目额外的欧氏 cubic symmetry 与低维假设。它们仅审计一般 Borchers 推理，不能作为原研究命题的反例。

## Borchers Inference Gap

Borchers’ theorem applies to a standard pair \((\mathcal M,\Omega)\) and a positive-generator unitary group fixing \(\Omega\), with half-sided inclusion \(U(a)\mathcal M U(a)^*\subseteq\mathcal M\). For a wedge net, it yields
\[
\Delta_W^{it}U(a)\Delta_W^{-it}=U(\Lambda_W(-2\pi t)a).
\]
Consequently, the modular group acts geometrically on **translates of that same wedge**. It does not establish its action on bounded regions or the relations among modular groups belonging to differently oriented wedges. See [Borchers’ original theorem](https://link.springer.com/article/10.1007/BF02099011) and [Mund, §1, equations (5)–(6)](https://arxiv.org/pdf/0806.1940).

## Massive Derivative-Field Example

The old reply reports the following derivative-field candidate: \(\Phi=\partial_0\phi_m\), with \(\phi_m\) the massive free scalar in \(d\ge3\) spacetime dimensions:
\[
\widetilde W_2(p)=p_0^2\Theta(p_0)\delta(p^2-m^2).
\]
It has positive metric, translation covariance, unique vacuum, forward-cone spectrum and locality. Nevertheless, its wedge modular group can send bounded-region observables into observables having no bounded localization, including spreading along the wedge edge. [Gaier–Yngvason, §2, Theorem 3.1 and §4](https://arxiv.org/html/math-ph/9910032).

Their equation (35) simultaneously retains Borchers’ conclusion:
\[
\Delta_W^{it}\mathcal M(W+a)\Delta_W^{-it}
=\mathcal M(W+\Lambda_W(t)a).
\]
Theorem 3.1 exhibits the obstruction as a momentum-dependent factor multiplying the boost. For this example the old reply gives the factorization
\[
F(p_+,\widehat p)=\frac{(p_++i\sqrt{|\widehat p|^2+m^2})^2}{2ip_+},
\qquad
(\delta_W^{it}\psi)(p)
=\frac{F(e^{2\pi t}p_+,\widehat p)}{F(p_+,\widehat p)}
\psi(e^{2\pi t}p_+,\widehat p).
\]
The old reply flags a possible erroneous exponent on the denominator in the printed §4 example and recommends checking the factorization against the general theorem.

## Additional Modular Covariance Assumption

A precise sufficient addition is available: [Guido, Corollary 1.5](https://arxiv.org/pdf/hep-th/9507029) assumes wedge essential duality, a common cyclic vacuum for the double-cone intersection algebras, and
\[
\Delta_W^{it}\mathcal A(O)\Delta_W^{-it}
=\mathcal A(\Lambda_W(2\pi t)O),\qquad O\subset W.
\]
This *weak modular covariance* reconstructs a covariant positive-energy Poincaré representation. The displayed geometric action on local subalgebras is an **additional assumption**, not a consequence of the spectrum condition.

## Original Field Identification

Even geometric wedge covariance need not identify the original field as a scalar: Gaier–Yngvason exhibit massless \(d=3\) directional derivatives having geometric modular conjugations and wedge duality, while scalar-field covariance fails; their maximal wedge-intersection net differs from the original field net. [Gaier–Yngvason, introduction and §5](https://arxiv.org/pdf/math-ph/9910032).
