# Independent review of the shared-boundary replica weight

Review date: 2026-10-07. Reviewer: the scale-transfer research thread. Reviewed artifact: [shared-boundary.md](shared-boundary.md), together with its [checker](../check/shared_boundary.py) and [saved result](../check/shared_boundary_result.json). No earlier batch file, index, or author's calculation was modified.

## Verdict

The general inverse-partition-function replica identity, the sign of the single-center boundary correction, and every displayed formula for the nonuniform three-edge chain pass the review. The ordinary ferromagnetic gluing is strictly smaller than the actual conditional second moment in the stated positive finite-coupling example. The negative boundary edge restores the complete intended replica law, not only the displayed observable. No mathematical correction is requested.

The examples concern finite retained-edge graphs and do not constitute a counterexample to the full critical cubic Ising scaling-limit problem. They invalidate an unweighted replica identity and an automatic upper-bound claim for that identity, while leaving comparison estimates with additional hypotheses open.

## 1. The original boundary marginal must occur once

Use the notation of Section 1 of the source note. For finite couplings all factors and all conditional partition functions are strictly positive. The original conditional distributions are

\[
\mu_D(\sigma\mid\tau)=\frac{\psi_D(\sigma,\tau)}{Z_D(\tau)},
\qquad
\mu_O(\omega\mid\tau)=\frac{\psi_O(\omega,\tau)}{Z_O(\tau)}.
\]

The absence of a direct \(D\)-to-\(O\) edge is exactly the condition needed for this conditional factorization. Keeping the original boundary law and sampling two conditionally independent interiors and one exterior therefore gives

\[
\begin{aligned}
&\nu(\tau)\mu_D(\sigma^{(1)}\mid\tau)
\mu_D(\sigma^{(2)}\mid\tau)\mu_O(\omega\mid\tau)\\
&\qquad=\frac{\psi_B(\tau)\psi_D(\sigma^{(1)},\tau)
\psi_D(\sigma^{(2)},\tau)\psi_O(\omega,\tau)}{Z Z_D(\tau)}.
\end{aligned}
\tag{1.1}
\]

Summing the two interiors and the exterior leaves \(\psi_B Z_D Z_O/Z=\nu\), so the right side is normalized exactly as claimed. Conditional independence gives

\[
\mathbb E[A(\sigma^{(1)})A(\sigma^{(2)})\mid\tau]=h(\tau)^2.
\]

The centering of \(A\) is with respect to the original model. It is neither changed to a glued-model mean nor recomputed inside the conditional distribution.

Ordinary gluing, with the boundary and exterior factors included once, gives instead

\[
\nu_{\mathrm{glue}}(\tau)
=\frac{\nu(\tau)Z_D(\tau)}{\mathbb E_\nu Z_D}.
\tag{1.2}
\]

Thus its replica product is

\[
Q_{\mathrm{glue}}
=\frac{\mathbb E_\nu[Z_Dh^2]}{\mathbb E_\nu Z_D}
=Q+\frac{\operatorname{Cov}_\nu(Z_D,h^2)}{\mathbb E_\nu Z_D}.
\tag{1.3}
\]

There is no sign supplied for the last covariance by the mere definition of gluing. The chain below makes it strictly negative. The statement about conditioning two independent complete samples to share their boundary is also correct: the common boundary is weighted by \(\nu(\tau)^2\), after normalization. These measures can agree in special cases, for example if the relevant weight is constant; the source note's conclusion is that they are not identical in general.

## 2. The one-center reciprocal factor has the stated negative sign

For one interior spin coupled by \(K>0\) to the two boundary spins, put \(x=\tau_1\tau_2\). Directly checking \(x=1\) and \(x=-1\) gives

\[
Z_D(\tau)=2\sqrt{\cosh(2K)}
\exp\!\left(\frac12\log\cosh(2K)\,x\right).
\]

Taking the reciprocal changes the sign of the pair coupling. In the Boltzmann convention \(\exp(J\tau_1\tau_2)\), the extra coupling is

\[
-\frac12\log\cosh(2K)<0.
\]

This verifies the antiferromagnetic correction. A different pre-existing boundary interaction could affect the net coefficient, but there is no universal assertion that the correction itself is ferromagnetic. The source note makes the appropriately limited claim: an argument for the uncorrected ferromagnetic graph cannot simply be applied to the corrected measure.

## 3. Independent derivation for the three-edge chain

An alternative derivation uses the three bond variables of the original free chain:

\[
X_1=\tau_1\sigma_a,\qquad
X_2=\sigma_a\sigma_b,\qquad
X_3=\sigma_b\tau_2.
\]

For a free zero-field chain these variables are independent, with means \(s,u,s\), and one overall spin is independent and uniform. The boundary product is \(x=\tau_1\tau_2=X_1X_2X_3\), with mean \(v=us^2\). Consequently

\[
\mathbb P(x=\pm1)=\frac{1\pm v}{2},
\qquad
\mathbb E[X_2\mid x]
=\frac{u+s^2x}{1+vx}.
\tag{3.1}
\]

This proves the conditional mean formula without assuming equality of the interior and exterior couplings. The two endpoint configurations for a fixed product \(x\) are equiprobable, giving \(\nu(\tau)=(1+vx)/4\). Summing the high-temperature factors gives \(Z_D(\tau)=4(1+vx)\), in agreement with the same calculation.

Let \(a_0=s^2(1-u^2)\). For the originally centered pair,

\[
h(x)=\frac{a_0x}{1+vx},\qquad
\mathbb E_\nu h=0.
\]

The actual second moment is therefore

\[
Q_{\mathrm{actual}}
=\frac{a_0^2}{2}
\left(\frac1{1+v}+\frac1{1-v}\right)
=\frac{a_0^2}{1-v^2}.
\tag{3.2}
\]

Ordinary gluing weights each of the four boundary configurations by \((1+vx)^2/[4(1+v^2)]\). Multiplication by \(h(x)^2\) cancels its numerator, leaving

\[
Q_{\mathrm{glue}}=\frac{a_0^2}{1+v^2}.
\tag{3.3}
\]

For \(0<u,s<1\), both \(a_0\) and \(v\) are positive, hence the inequality is strict. Equivalently, \(Z_D\) increases with \(x\), while \(h^2\) decreases with \(x\); (1.3) thus has a strictly negative correction.

The changed mean under gluing is also explicit:

\[
\mathbb E_{\mathrm{glue}}A
=\frac{a_0v}{1+v^2}>0.
\]

Re-centering under the glued law would give

\[
\operatorname{Cov}_{\mathrm{glue}}(A^{(1)},A^{(2)})
=\frac{a_0^2}{(1+v^2)^2},
\]

which is smaller still. Thus re-centering does not fix the proposed representation of the original conditional norm.

At \(u=s=1/2\), \(a_0=3/16\), \(v=1/8\), and (3.2)--(3.3) give \(1/28\) and \(9/260\), with ratio \(63/65\). The unequal-coupling examples in the saved result also agree algebraically: \((u,s)=(1/3,2/5)\) gives \(1024/50481\) and \(1024/50769\); \((2/3,3/4)\) gives \(5/44\) and \(25/292\).

The two zero-coupling cases are correctly separated from strictness. If \(u=0\), then \(v=0\) and both quantities equal \(s^4\); conditional information about the pair need not vanish. If \(s=0\), the pair has no boundary information and both quantities are zero. No formula with a vanishing denominator is invoked in the stated finite-coupling range.

## 4. The corrected law and the finite-graph scope

Multiplying the glued weight by \(1-vx\) gives its boundary factor

\[
(1+vx)^2(1-vx)=(1-v^2)(1+vx).
\tag{4.1}
\]

The factor \(1-v^2\) is constant and disappears upon normalization. The boundary law is exactly restored to \(\nu\); conditional on the boundary, neither interior distribution changes. Hence the correction restores the full intended replica measure. Its coupling obeys \(\tanh K_{\mathrm{correction}}=-v\), and \(1-vx>0\) because \(v<1\).

The three-edge path and the six-cycle are finite nearest-neighbor graphs that can be retained inside the cubic lattice by removing other edges. A corrected realization additionally contains a negative coupling. None of these laws is the full uniform-coupling critical cubic Ising state. The obstruction concerns the proposed replica replacement, not the existence, non-Gaussianity, or conformal covariance of that state's scaling limit.

The checker was inspected for its source law, original centering, boundary grouping, replica product, and correction sign. All match the reviewed formulas. Its saved values were checked by the independent bond-variable algebra above; no execution was necessary to resolve an outstanding doubt. There is no unrecorded finite-graph mathematical issue from this review, and no estimate uniform in a three-dimensional critical annulus has been established here.
