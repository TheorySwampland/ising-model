# The boundary weight in a replicated pair projection

Date: 2026-10-07. This finite-graph calculation concerns the actual \(L^2\) quantity proposed in [annulus-transfer.md](annulus-transfer.md). It proves a precise obstruction to computing that quantity by ordinary ferromagnetic graph gluing. It is not an obstruction to the target three-dimensional scaling limit.

## 1. Exact replica measure

Partition a finite zero-field Ising graph into interior \(D\), cutting boundary \(B\), and exterior \(O\), with no edge directly connecting \(D\) and \(O\). Write the positive unnormalized Boltzmann factors as

\[
 \psi_B(\tau)\psi_D(\sigma,\tau)\psi_O(\omega,\tau),
 \quad Z_D(\tau)=\sum_\sigma\psi_D(\sigma,\tau),
 \quad Z_O(\tau)=\sum_\omega\psi_O(\omega,\tau).
\]

The boundary marginal in the original model is

\[
 \nu(\tau)=\frac{\psi_B(\tau)Z_D(\tau)Z_O(\tau)}Z. \tag{1}
\]

For a centered interior observable \(A\), let
\(h(\tau)=\mathbb E[A\mid\tau]\), and \(Q=\mathbb E_\nu h^2\).
Sample \(\tau\) from (1), then two independent interior configurations given that same boundary. Keeping one original exterior configuration as well, their joint weight is

\[
 \frac{
 \psi_B(\tau)\psi_D(\sigma^{(1)},\tau)
 \psi_D(\sigma^{(2)},\tau)\psi_O(\omega,\tau)}
 {Z\,Z_D(\tau)}. \tag{2}
\]

It integrates to one, and under this measure
\(\mathbb E[A(\sigma^{(1)})A(\sigma^{(2)})]=Q\).
Ordinary gluing of the two interiors and one exterior omits the factor \(1/Z_D(\tau)\). Its boundary marginal is instead proportional to \(\nu(\tau)Z_D(\tau)\). Likewise, conditioning two independent complete samples to have the same boundary would give a marginal proportional to \(\nu(\tau)^2\), also different from (1).

The correction is not in general another ferromagnetic interaction. If \(D\) is one spin coupled with strength \(K>0\) to two boundary spins, then

\[
 Z_D(\tau)=2\cosh[K(\tau_1+\tau_2)]
 =2\sqrt{\cosh(2K)}\exp(J_{\rm eff}\tau_1\tau_2),
 \quad J_{\rm eff}=\tfrac12\log\cosh(2K)>0.
\]

Thus the reciprocal factor introduces the antiferromagnetic boundary term \(-J_{\rm eff}\tau_1\tau_2\). Ferromagnetic correlation inequalities for the uncorrected graph cannot simply be applied to (2).

## 2. A centered spin-pair example with exact values

Take the four-vertex path
\(\tau_1-a-b-\tau_2\), treating \(a,b\) as the interior and the two endpoint spins as the boundary. Let

\[
 u=\tanh J\in(0,1),\qquad s=\tanh K\in(0,1),
\]

where \(J\) is the interior bond coupling and both boundary bonds have coupling \(K\). Work with the high-temperature factors \(1+t\sigma_x\sigma_y\); the omitted coshes are constants. Direct summation over the two interior spins gives

\[
 Z_D(\tau)=4(1+v\tau_1\tau_2),\quad v=us^2,
 \qquad
 \mathbb E[\sigma_a\sigma_b\mid\tau]
 =\frac{u+s^2\tau_1\tau_2}{1+v\tau_1\tau_2}. \tag{3}
\]

In the original free path, \(G_{ab}=u\), and the boundary marginal is
\(\nu(\tau)=(1+v\tau_1\tau_2)/4\). For the actual centered even pair
\(A=\sigma_a\sigma_b-u\),

\[
 h(\tau)=\frac{s^2(1-u^2)\tau_1\tau_2}{1+v\tau_1\tau_2},
 \qquad \mathbb E_\nu h=0.
\]

Summing its square over the four boundary configurations proves

\[
 \boxed{Q_{\rm actual}
 =\|\mathbb E[A\mid\tau]\|_2^2
 =\frac{s^4(1-u^2)^2}{1-v^2}.} \tag{4}
\]

Ordinary gluing of two copies of the two-spin interior makes a six-cycle with all original positive couplings retained. Its boundary marginal is

\[
 \nu_{\rm glue}(\tau)=\frac{(1+v\tau_1\tau_2)^2}{4(1+v^2)}.
\]

Given the common boundary, the two interiors remain independent, so the observable centered by the **original** mean obeys

\[
 \boxed{
 \mathbb E_{\rm glue}[A^{(1)}A^{(2)}]
 =\frac{s^4(1-u^2)^2}{1+v^2}
 =\frac{1-v^2}{1+v^2}Q_{\rm actual}
 <Q_{\rm actual}.} \tag{5}
\]

This has the dangerous direction for a proposed upper bound on the pair projection norm: an uncorrected ferromagnetic replica computation can yield a smaller value than the quantity that must be controlled. Re-centering under the glued law would subtract the positive square of its shifted mean and would not repair the equality.

For the finite rational example \(u=s=1/2\),

\[
 Q_{\rm actual}=\frac1{28},\qquad
 \mathbb E_{\rm glue}[A^{(1)}A^{(2)}]=\frac9{260},\qquad
 \frac{Q_{\rm glue}}{Q_{\rm actual}}=\frac{63}{65}. \tag{6}
\]

The reciprocal factor in (2) can here be implemented exactly by an extra boundary edge with
\(\tanh K_{\rm correction}=-v=-us^2\), because
\((1+vx)^{-1}=(1-vx)/(1-v^2)\) for \(x=\pm1\). With that correction, the replica product returns (4).

## 3. Scope and continuation

Equations (1)--(6) are finite sums, valid without a critical exponent or a continuum description. The path and cycle can be embedded in the cubic lattice with other edges removed. They do not model the full critical cubic state.

They disprove the identity between the actual conditional second moment and an unweighted ferromagnetic gluing. They also show that the unweighted quantity is not automatically an upper bound. They do not rule out a comparison with controlled constants under additional assumptions on the boundary partition function.

For the original research direction, (2) supplies a precise object for future work: control the boundary marginal and its inverse interior partition factor, or estimate \(Q\) directly under the physical boundary law. A finite-domain calculation must retain this law and control its approximation uniformly with scale. The more economical alternative is to prove the two actual pair-projection bounds directly, as in [annulus-transfer.md](annulus-transfer.md), §5, with the amplitude-weighted tail budget kept explicit.

## Verification

[check/shared_boundary.py](../check/shared_boundary.py) enumerates the original four-spin law, the uncorrected six-cycle, and the corrected replica law with exact rational weights. It obtains the original conditional norm by grouping configurations according to their boundary, independently of formula (4), and computes the replica product by a separate full spin sum. The saved [result](../check/shared_boundary_result.json) includes the exact values in (6) and degenerate cases where the strict inequality becomes equality. This is an algebraic verification, not a scaling-limit test.
