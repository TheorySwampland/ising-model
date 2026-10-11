# Susceptibility mass beyond the square-root thermal scale

Date: 2026-10-12. Batch baseline: `36dd5e1c`. The [entry](../ENTRY.md) was reread in full. This note combines the proved [plane-to-bulk bound](native-momentum-response.md#nearcritical-plane-to-bulk-bound) with the [homogeneous thermal-window theorem](homogeneous-thermal-window.md). The conclusion concerns the original homogeneous subcritical Ising family and controls its susceptibility-normalized spectral mass and spatial endpoint law.

Put

\[
\delta_\beta=\beta_c-\beta,\qquad
\chi_\beta=\sum_{x\in\mathbb Z^3}G_\beta(x),\qquad
P_\beta=\sum_{z\in\mathbb Z^2}G_\beta(0,z).
\tag{1}
\]

The common estimate is

\[
\boxed{
K_\beta:=\frac{P_\beta}{\chi_\beta\sqrt{\delta_\beta}}
\longrightarrow0
\qquad(\beta\uparrow\beta_c).
}
\tag{2}
\]

It has two consequences, neither requiring a choice of the sign of \(A_c\).

* The entire susceptibility-weighted spectral probability in (8) concentrates on \(t=o(\delta_\beta)\).
* Under the actual endpoint probability \(G_\beta(x)/\chi_\beta\), every coordinate satisfies \(\sqrt{\delta_\beta}|x_j|\to\infty\) in probability. Consequently every fixed positive moment correlation length and every fixed positive susceptibility quantile exceed the square-root thermal scale by a factor tending to infinity.

The previously proved physical mass bound is retained as completed work. The present statements control the spectral weight and the endpoint probability themselves. They supply no rate of escape, no anomalous critical exponent, and no unique critical covariance normalization.

## Plane normalization

The inherited thermal response [native scale comparison, (29)](native-scale-comparison.md#translation-invariant-inverse-flow) gives \(0\le\chi_\beta'\le6\chi_\beta^2\). Integrating the reciprocal up to \(\beta_c\), where \(\chi_\beta\to\infty\), gives

\[
\boxed{\delta_\beta\chi_\beta\ge\frac16.}
\tag{3}
\]

The degree six is for the original unit nearest-neighbor interaction. This uses the ordinary finite-volume GKS/Lebowitz derivative and its already paid subcritical passage; no new thermal exponent is assumed.

The proved plane-to-bulk estimate is

\[
\limsup_{\beta\uparrow\beta_c}\frac{P_\beta^2}{\chi_\beta}
\le\pi A_c=\frac{L_c}{4}<\infty.
\tag{4}
\]

If \(A_c=0\), its left side vanishes. Equation (3) then gives

\[
K_\beta^2
=\frac{P_\beta^2/\chi_\beta}{\delta_\beta\chi_\beta}
\le6\frac{P_\beta^2}{\chi_\beta}
\longrightarrow0.
\tag{5}
\]

If \(A_c>0\), the homogeneous thermal-window theorem proves \(\delta_\beta\chi_\beta\to\infty\). The numerator in (5) is bounded by (4), so the same conclusion follows. These two exhaustive branches prove (2). The branch split introduces no additional hypothesis into its conclusion.

## Whole spectral-weight concentration

Use the actual subcritical axis measure from [native momentum response](native-momentum-response.md#critical-axis-measure):

\[
S_\beta(\lambda)=a_\beta+
\int_{(0,\infty)}\frac{\nu_\beta(dt)}{t+\lambda},
\qquad
\chi_\beta=a_\beta+\int\frac{\nu_\beta(dt)}t,
\qquad
P_\beta=a_\beta+\int\frac{\nu_\beta(dt)}{\sqrt{t(t+4)}}.
\tag{6}
\]

For \(0<\lambda\le2\), the exact kernel comparison is

\[
\frac{\sqrt{t(t+4)}}{t+\lambda}
\le\frac2{\sqrt{\lambda(4-\lambda)}}
\qquad(t>0).
\tag{7}
\]

Squaring and clearing denominators reduces it to \([(2-\lambda)t-2\lambda]^2\ge0\). The constant on the right is at least one, so it also handles the constant term \(a_\beta\).

Define a probability measure on \((0,\infty]\) by

\[
\pi_\beta(dt)
=\frac{\nu_\beta(dt)}{t\chi_\beta}
+\frac{a_\beta}{\chi_\beta}\delta_\infty(dt).
\tag{8}
\]

It is the actual spectral measure weighted by its contribution to susceptibility. With \(t/(t+\lambda)=1\) at infinity, (6) gives

\[
\frac{S_\beta(\lambda)}{\chi_\beta}
=\int\frac{t}{t+\lambda}\,\pi_\beta(dt)
\le\frac{2P_\beta}
{\chi_\beta\sqrt{\lambda(4-\lambda)}}.
\tag{9}
\]

Fix \(c>0\) and take \(\lambda=c\delta_\beta\), eventually at most two. Equations (2) and (9) yield the quantitative bound and its limit

\[
\boxed{
\frac{S_\beta(c\delta_\beta)}{\chi_\beta}
\le\frac{2K_\beta}{\sqrt{c(4-c\delta_\beta)}}
\longrightarrow0.
}
\tag{10}
\]

On \([c\delta_\beta,\infty]\), the integrand in (9) with \(\lambda=c\delta_\beta\) is at least \(1/2\). Therefore

\[
\boxed{
\pi_\beta([c\delta_\beta,\infty])
\le\frac{4K_\beta}{\sqrt{c(4-c\delta_\beta)}}
\longrightarrow0
\qquad(c>0).
}
\tag{11}
\]

Equivalently, \(t/\delta_\beta\to0\) in \(\pi_\beta\)-probability. This statement includes the possible constant term at infinity. It makes no assertion that the lowest pole captures a fixed fraction of \(\pi_\beta\), or that the unweighted measure \(\nu_\beta\) has vanishing mass at these shrinking thresholds.

The input making (11) unconditional is the original Ising thermal-window result on the positive-amplitude branch, combined with the actual plane-to-bulk estimate on the zero-amplitude branch. A general Stieltjes function without that thermal family does not furnish (2).

## Spatial endpoint escape

Let \(X_\beta\) be a lattice-valued random variable with the original susceptibility endpoint law

\[
\mathbb P(X_\beta=x)=\frac{G_\beta(x)}{\chi_\beta}.
\tag{12}
\]

For a coordinate plane, positive transfer gives

\[
c_{\beta,n}:=\sum_{z\in\mathbb Z^2}G_\beta(n,z)
=\int_{[0,1]}r^{|n|}\,\mu_\beta(dr)
\le c_{\beta,0}=P_\beta.
\tag{13}
\]

All sums are finite below criticality. Cubic symmetry gives the same estimate in each coordinate. Thus, for every \(R>0\) and \(j\in\{1,2,3\}\),

\[
\begin{aligned}
\mathbb P\!\left(\sqrt{\delta_\beta}|(X_\beta)_j|\le R\right)
&\le\left(2\left\lfloor\frac R{\sqrt{\delta_\beta}}\right\rfloor+1\right)
\frac{P_\beta}{\chi_\beta}\\
&\le(2R+\sqrt{\delta_\beta})K_\beta
\longrightarrow0.
\end{aligned}
\tag{14}
\]

A union bound permits all three coordinates simultaneously. No independence between coordinates is used. In particular the susceptibility fraction inside every ball of radius \(R/\sqrt{\delta_\beta}\) tends to zero.

For \(p>0\), define

\[
\xi_p(\beta)
:=\left(\frac1{\chi_\beta}\sum_x|x|_2^pG_\beta(x)\right)^{1/p}.
\tag{15}
\]

Subcritical exponential decay makes this finite. For every fixed \(R\), (14) implies

\[
\liminf_{\beta\uparrow\beta_c}
\delta_\beta^{p/2}\xi_p(\beta)^p
\ge R^p.
\tag{16}
\]

Since \(R\) is arbitrary,

\[
\boxed{\sqrt{\delta_\beta}\,\xi_p(\beta)\longrightarrow\infty
\qquad\text{for every }p>0.}
\tag{17}
\]

The convention dividing the second spatial moment by six only changes \(\xi_2\) by a fixed factor. Likewise, for any fixed \(q\in(0,1)\), let

\[
\ell_q(\beta):=\inf\left\{R\ge0:
\sum_{|x|_2\le R}G_\beta(x)\ge q\chi_\beta\right\}.
\tag{18}
\]

Equation (14) proves \(\sqrt{\delta_\beta}\ell_q(\beta)\to\infty\). Thus the conclusion controls every fixed positive susceptibility quantile as well as every positive spatial moment.

## Scope

The preceding [pole-weight theorem](native-spectral-scaling.md) concerns the bottom of the transfer spectrum and its temperature derivative. Equations (11), (14), and (17) now control the entire susceptibility probability at the square-root thermal scale. This deduction was not recorded in the predecessor spectral or normalization notes inspected for overlap. The plane identities, critical residue, and positive-branch homogeneous cooling theorem remain inherited inputs; their proofs are not repeated here.

No positive anomalous exponent, fixed critical amplitude, or covariance uniqueness is established. The concentration in (11) provides no quantitative speed, no estimate on the proportion carried by the lowest pole, and no signed control of the centered local DLR remainder. Those missing estimates still prevent a determination of the critical low-energy profile.
