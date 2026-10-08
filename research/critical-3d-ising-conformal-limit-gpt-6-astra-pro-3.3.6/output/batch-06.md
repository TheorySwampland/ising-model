# Batch 06

Unit: Ising 3.3.6. Date: 2026-10-09, Asia/Shanghai. This batch adds a stronger full-FK information bound and a precise budget for the extra information in FK edges. The original non-Gaussian conformal-limit proposition remains unresolved.

## The additional projection

The original [current–FK theorem](../work/current-fk-completion.md) and its independent review are unchanged. Its unforced complete allocation/FK output has exact density
\[
\rho=\frac1C\sum_DW_D^2
\]
under the actual two-replica colored-FK base law \(\mathcal B\).

The new [information proof](../work/fk-source-information-sharpening.md) uses both replicas. Conditional on the complete \((q,\Omega)\) record, their component coefficients differ only by the allocation sign. Each conditional squared-field expectation is therefore the same sum of cluster masses:
\[
\rho
=\mathbb E\left[\frac{X^2+Y^2}{2C}\,\middle|\,q,\Omega\right].
\]
The unconditional spin replicas are independent. Conditional Jensen consequently gives
\[
\mathbb E\rho^2\le2-\delta,\qquad
D(\rho\mathcal B\Vert\mathcal B)\le\log(2-\delta)\le\log2.
\]
The exact Wick-moment convolution also gives
\[
\mathbb E\rho^k\le k!,\qquad
\mathbb E e^{\lambda\rho}\le(1-\lambda)^{-1}
\quad(0\le\lambda<1).
\]
These are estimates for the complete allocation-and-FK-edge output after the original marks and integer currents are hidden. They are obtained from an additional conditional projection, not from assigning a coarser observation's moment bound to a finer one.

The same original source-averaged current escape comparison now has coefficient \(\sqrt{2-\delta}\le\sqrt2\). Its tail function is still the base critical colored-FK tail; no growing-scale decay rate is inferred.

## Information contributed by the edges

The marginal relation \(m=\mathbb E_{\mathcal B}(\rho\mid q)\) gives the exact chain rule
\[
D(\rho\mathcal B\Vert\mathcal B)
=D(m\mu\Vert\mu)
+\mathbb E_{m\mu}
D\bigl(\mathcal B^\rho(\cdot\mid q)
\Vert\mathcal B(\cdot\mid q)\bigr).
\]
Hence the conditional edge-information term lies between zero and
\[
\log(2-\delta)-D(m\mu\Vert\mu).
\]
In infinite volume these conditional laws are disintegrations of the actual joint measures. No unproved free-FK identification on a random infinite agreement domain is used. This information identity does not supply a new nonnegative physical-deficit telescope along FK-edge queries.

## Actual critical source and review

The extra projection is identified in the prescribed critical law by bounded local spin/coin tests and the already proved complete FK source-output convergence. Fixed nonnegative summable sources, including a full Gaussian at each fixed scale, follow from the explicit same-background mark-tail control and uniform convergence of the cluster numerators. The original normalization and order of limits are preserved.

The endpoint-bridge contributor developed the stronger projection after finishing the nonparticipant review of the earlier weaker theorem. The root contributor jointly developed the conditional edge-information statement. The [new nonparticipant review](../msg/fk-source-information-sharpening-review.md), by the query-bridge contributor, separately reconstructs FI1–FI12 and their fixed-source critical/summable passage. No original review vote is reused for the stronger content, and no numerical test is used for these analytic identities.

## Continuing obstruction

The bound \(\operatorname{Var}_{\mathcal B}\rho\le1-\delta\) is an absolute ceiling. It does not bound the common allocation variance by a constant times \(\delta\). The physical identity remains
\[
\delta=\mathbb E_\mu[m^2r^2]-\operatorname{Var}_\mu m.
\]
The completed interface now has the same original current law, actual critical components, original source weights, and uniformly controlled observed-output information. A lower response paying the common even fluctuation is still missing. The [continuation checkpoint](continuation.md) fixes the next task and the failed replacements that should not be repeated.
