# Local limit and information cost of a translated junction

Research date: 2026-10-08. Translating the actual sharp unit junction by \(h\) rows is a finite Hamiltonian change. Its complete likelihood depends only on the \(h\) selected bond energies. The Hellinger midpoint law has a zero-coupling seam on those rows and an exact reflection that centers their sum. A local central limit theorem in this actual nonstationary law determines the overlap probability relative to the exact affinity, including its lattice-parity factor.

The result also identifies the exponential discrimination rate with the strictly positive softened-line midpoint pressure cost. The affinity itself retains an \(O(\log h)\) boundary correction; no universal prefactor after subtracting only that pressure is asserted.

## Actual laws and likelihood

Use the straight unit-shift coordinates of [the junction response theorem](junction-ward-response.md). Put \(\beta=\beta_c\), and let
\[
e_j=\{(1,0,j),(1,1,j)\},\qquad X_j=\sigma_{(1,0,j)}\sigma_{(1,1,j)}.
\]
The two stationary transverse fields \(\kappa_-\) and \(\kappa_+\) have coupling \(-\beta\) and \(+\beta\), respectively, on \(e_j\), agree elsewhere, and have common positive vertical coupling \(\beta\). They are the actual straight twist and its unit translate. For \(\theta\in[0,1]\), let \(\mu_\theta\) be the stationary canonical softened state with selected coupling \(-\beta+2\beta\theta\).

Write \(P\) for the canonical sharp junction with \(\kappa_-\) on rows \(j\le0\) and \(\kappa_+\) on rows \(j\ge1\). For an integer \(h\ge1\), let \(Q_h\) be that junction translated to the cut after row \(h\), and set
\[
S_h=\sum_{j=1}^hX_j,\qquad
L_h=\log\frac{dQ_h}{dP}=-2\beta S_h.
\tag{1}
\]
The last equality is the accepted exact finite-relocation formula: its normalizing partition ratio is one. It holds on the complete physical configuration space. In particular the laws are mutually absolutely continuous for each finite \(h\).

Define
\[
Z_h(\alpha)=P(e^{\alpha L_h}),\qquad
A_h=Z_h(1/2),\qquad
\nu_h(d\sigma)=\frac{e^{L_h/2}}{A_h}P(d\sigma).
\tag{2}
\]
Thus \(A_h=\mathcal A(P,Q_h)\) is the exact Hellinger affinity. The law \(\nu_h\) is the actual canonical field with \(\kappa_-\) below the block, zero selected seam coupling on rows \(1,\ldots,h\), and \(\kappa_+\) above it. No geometric mean of unspecified infinite-volume densities is used.

The compensated transverse line-exchange involution, composed with \(j\mapsto h+1-j\), exchanges \(P,Q_h\), fixes \(\nu_h\), and sends \(S_h\) to \(-S_h\). Consequently
\[
Z_h(\alpha)=Z_h(1-\alpha),\qquad
\nu_h(S_h)=0,\qquad
S_h\in 2\mathbb Z+h.
\tag{3}
\]
The involution acts on the full specified coupling fields. The common canonical uniqueness gives these identities directly in full space.

Since the likelihood in (1) is measurable with respect to \(S_h\), every divergence, affinity, and total variation between \(P,Q_h\) considered below equals the same quantity between their scalar \(S_h\)-laws. The same equality holds upon observing the finite energy block or the complete selected energy column. This is sufficiency of a concrete statistic, not a claim about arbitrary spin marginals.

## Exact directed entropy

Retain the junction notation
\[
s=\sinh(2\beta),\qquad q=\mu_0(e^{2\beta X_0}),\qquad
a=\frac{\cosh(2\beta)-q}{s},
\]
\[
m_j=P(X_j),\qquad
K_j=\operatorname{Cov}_P(X_1,X_{1+j}).
\]
The proved profile identities give \(m_j\uparrow a\), \(a>\tanh\beta>0\),
\(a-m_n=s\sum_{j\ge n}K_j\) for \(n\ge1\), and
\(0\le K_j\le2K_{\rm IR}^2/j^2\) for \(j\ne0\).

Equation (1), translation, and \(m_j=-m_{1-j}\) give the exact equality of both entropy directions:
\[
\boxed{
D(P\Vert Q_h)=D(Q_h\Vert P)
=2\beta\sum_{n=1}^h m_n
=2\beta a h-2\beta s\sum_{j\ge1}\min\{j,h\}K_j.
}
\tag{4}
\]
Indeed \(Q_h(X_j)=m_{j-h}=-m_{h+1-j}\). Nonnegativity permits the change in sum order in the last expression. If \(H_h^{\rm harm}=\sum_{j=1}^h j^{-1}\), then
\[
0\le2\beta a h-D(P\Vert Q_h)
\le4\beta sK_{\rm IR}^2(H_h^{\rm harm}+1).
\tag{5}
\]
Thus each directed entropy has the exact linear rate \(2\beta a\). This rate differs from the affinity and overlap rate derived below.

## Affinity pressure and fractional likelihood

Let \(p(\theta)\) be the canonical softened-line pressure per row relative to \(\mu_0\), as in [softened-pressure-regularity.md](softened-pressure-regularity.md). Its accepted normalization and symmetry are
\[
p(0)=p(1)=0,\qquad p(\theta)=p(1-\theta),\qquad
p(1/2)<0.
\]
For every \(0\le\alpha\le1\),
\[
\boxed{
\left|\log Z_h(\alpha)-h\,p(1-\alpha)\right|
\le8\beta^2K_{\rm IR}^2(\alpha+\alpha^2)
(H_h^{\rm harm}+1).
}
\tag{6}
\]

Here is the interface argument, including its limit order. In the stationary \(\mu_1\) background, the block insertion \(e^{-2\beta\alpha S_h}\) changes its seam to amplitude \(1-\alpha\). The [periodic packet theorem](periodic-shape-cost.md#pressure-and-its-finite-size-error), with one-bond packet norm \(2\beta\alpha\), gives
\[
\left|\log\mu_1(e^{-2\beta\alpha S_h})
-h\,p(1-\alpha)\right|
\le8\beta^2\alpha^2K_{\rm IR}^2(H_h^{\rm harm}+1).
\]

To compare that expectation with \(P\), first change the seam of \(\mu_1\) on the finite left block \(-M,\ldots,0\) by \(-2\beta\). Independently interpolate this change and the central block source. Every coupling stays in the admissible interval. The signed energy covariance theorem bounds their mixed logarithm by
\[
8\beta^2\alpha K_{\rm IR}^2
\sum_{i=1}^h\sum_{j=-M}^0(i-j)^{-2}
\le8\beta^2\alpha K_{\rm IR}^2
(H_h^{\rm harm}+1).
\]
At fixed \(h\), canonical local stability sends the left-block background to \(P\) as \(M\to\infty\). The central insertion is bounded, and the sum bound is independent of \(M\). Combining the two estimates proves (6). This uses finite-source limits, rather than an infinite exponential change of measure.

Put
\[
\tau=-p(1/2)>0.
\]
At \(\alpha=1/2\), (6) gives
\[
\boxed{
|\log A_h+\tau h|
\le6\beta^2K_{\rm IR}^2(H_h^{\rm harm}+1).
}
\tag{7}
\]
The [strict midpoint pressure bound](strict-junction-contraction.md#compatible-straight-line-corollary) supplies the explicit lower bound
\[
\tau\ge\log\cosh\!\left(\beta\sqrt{1+2c_1}\right)
>\log\cosh\beta,\qquad
c_1=\frac{\tanh^2\beta\,\operatorname{sech}^4(6\beta)}
{(1+\tanh\beta)^2}.
\tag{8}
\]

For each fixed \(0<\alpha<1\), both directed Rényi divergences coincide by (3), and
\[
\boxed{
\frac1hD_\alpha(Q_h\Vert P)
=\frac1hD_\alpha(P\Vert Q_h)
\longrightarrow
\frac{p(1-\alpha)}{\alpha-1}.
}
\tag{9}
\]
This conclusion retains its stated Rényi range. No infinite outward-coupling state is introduced to extend it. Convexity and (3) also show that the finite-\(h\) Chernoff minimum is exactly at \(\alpha=1/2\).

## Central variance and Gaussian limit

Let
\[
C_{\rm mid}(r)=\operatorname{Cov}_{\mu_{1/2}}(X_0,X_r),\qquad
\chi_{\rm mid}=C_{\rm mid}(0)+2\sum_{r\ge1}C_{\rm mid}(r).
\tag{10}
\]
The stationary midpoint has zero selected energy mean by the compensated line-exchange symmetry. Positive longitudinal transfer and the signed comparison give
\[
C_{\rm mid}(0)=1,\qquad
0\le C_{\rm mid}(r)\le2K_{\rm IR}^2/r^2,\quad r\ge1,
\qquad
1\le\chi_{\rm mid}\le1+4K_{\rm IR}^2\zeta(2).
\]
In fact the accepted one-step lower bound makes \(\chi_{\rm mid}>1\), but only its positive finiteness is needed.

For the actual midpoint block laws in (2),
\[
\boxed{
\frac1h\operatorname{Var}_{\nu_h}(S_h)\longrightarrow\chi_{\rm mid}.
}
\tag{11}
\]
To prove this, fix an offset \(r\). A block anchor whose distance from both ends tends to infinity sees the homogeneous midpoint field in every fixed neighborhood. Canonical local stability therefore makes its covariance tend to \(C_{\rm mid}(r)\), uniformly after excluding a fixed boundary margin. Averaging over anchors and then sending that margin to infinity gives the same limit for the normalized offset sum. The uniform estimate
\[
|\operatorname{Cov}_{\nu_h}(X_i,X_j)|
\le2K_{\rm IR}^2/|i-j|^2,\qquad i\ne j,
\]
and the diagonal bound one control the omitted offsets by a summable tail. This proves (11) without exchanging a growing source and transverse-volume limit.

The established [signed third-row theorem](signed-spatial-third-response.md#row-theorem) gives a constant \(C_3\) such that
\[
\sup_i\sum_{j,k}
|\operatorname{cum}(X_i,X_j,X_k)|\le C_3
\]
in every admissible canonical background, including \(\nu_h\) and its block tilt \(e^{uS_h}\) for \(|u|\le\beta\). Thus the third derivative of the block log moment generating function is at most \(C_3h\) in absolute value. Taylor expansion, (3), and (11) give, for each fixed real \(t\),
\[
\log\nu_h(e^{tS_h/\sqrt h})
=\frac{t^2}{2h}\operatorname{Var}_{\nu_h}(S_h)
+O(C_3|t|^3h^{-1/2})
\longrightarrow\tfrac12\chi_{\rm mid}t^2.
\tag{12}
\]
The variance bound gives tightness; the bounds at twice each real argument give uniform exponential integrability. Every subsequential law therefore has the displayed Gaussian moment generating function, which identifies it. Consequently \(S_h/\sqrt h\) converges to \(N(0,\chi_{\rm mid})\), and its characteristic functions converge pointwise.

## Uniform Fourier damping

The following elementary physical-spin estimate supplies the extra ingredient for a local limit. Choose the left endpoints \((1,0,j)\) on every other row of the block, taking a parity class with at least \(h/2\) sites. They are pairwise nonadjacent. Condition \(\nu_h\) on all remaining physical spins. The selected spins are then independent, their single-site fields have absolute value at most \(6\beta\), and each occurs in exactly one of the selected energy variables \(X_j\).

Conditional on the remaining spins, the contribution of each selected site to \(S_h\) is a sign times that spin. If its conditional mean is \(m\), then \(|m|\le\tanh(6\beta)\), so
\[
|\cos t+i m\sin t|
\le\exp\!\left[-\tfrac12\operatorname{sech}^2(6\beta)\sin^2t\right].
\]
All other contributions are fixed under this conditioning. Multiplication, followed by expectation over the conditioned spins, proves
\[
\boxed{
|\varphi_h(t)|:=
|\nu_h(e^{itS_h})|
\le e^{-c_0h\sin^2t},\qquad
c_0=\tfrac14\operatorname{sech}^2(6\beta)>0.
}
\tag{13}
\]
This is an exact finite-set DLR argument in the actual signed state. It uses neither independence of energy rows nor an infinite-volume Markov chain representation.

## Lattice local limit

The support parity in (3) gives, for \(m\in2\mathbb Z+h\),
\[
\sqrt h\,\nu_h(S_h=m)
=\frac1\pi\int_{-\pi\sqrt h/2}^{\pi\sqrt h/2}
e^{-itm/\sqrt h}\varphi_h(t/\sqrt h)\,dt.
\]
On that integration interval,
\(\sin(|t|/\sqrt h)\ge2|t|/(\pi\sqrt h)\).
Equation (13) therefore bounds the integrand in absolute value by
\(e^{-4c_0t^2/\pi^2}\), independently of \(h\). The characteristic convergence from (12) and dominated convergence make the truncated factor \(\varphi_h(t/\sqrt h)\mathbf1_{\{|t|\le\pi\sqrt h/2\}}\) converge in \(L^1(dt)\) to \(e^{-\chi_{\rm mid}t^2/2}\). The oscillatory Fourier factor has modulus one for every \(m\), so inversion gives the uniform local theorem
\[
\boxed{
\sup_{m\in2\mathbb Z+h}
\left|
\sqrt h\,\nu_h(S_h=m)
-\frac2{\sqrt{2\pi\chi_{\rm mid}}}
e^{-m^2/(2\chi_{\rm mid}h)}
\right|\longrightarrow0.
}
\tag{14}
\]
In particular \(\sup_m\nu_h(S_h=m)\le C/\sqrt h\). The factor two is the lattice span, and cannot be discarded.

## Exact overlap prefactor

Use \(\operatorname{TV}(P,Q)=\tfrac12\int|dP-dQ|\). Equation (2) gives the exact identity
\[
\boxed{
1-\operatorname{TV}(P,Q_h)
=A_h\,\nu_h(e^{-\beta|S_h|}).
}
\tag{15}
\]
Indeed the common mass \(\int\min(dP,dQ_h)\), divided by the square-root density, is \(e^{-|L_h|/2}=e^{-\beta|S_h|}\).

Let
\[
B_\beta(h)=
\begin{cases}
\coth\beta,&h\ \text{even},\\
\operatorname{csch}\beta,&h\ \text{odd}.
\end{cases}
\tag{16}
\]
These are the exact sums of \(e^{-\beta|m|}\) over the two parity classes:
\(\sum_{m\in2\mathbb Z}e^{-\beta|m|}=\coth\beta\) and
\(\sum_{m\in2\mathbb Z+1}e^{-\beta|m|}=\operatorname{csch}\beta\).
The uniform local bound and summability of these weights justify summing (14). Thus
\[
\boxed{
1-\operatorname{TV}(P,Q_h)
=A_h\,\frac{2B_\beta(h)}
{\sqrt{2\pi\chi_{\rm mid}h}}\,(1+o(1)).
}
\tag{17}
\]
Combining (7) and (17) gives the actual complete-law discrimination rate
\[
\boxed{
-\frac1h\log[1-\operatorname{TV}(P,Q_h)]
\longrightarrow\tau=-p(1/2)>0.
}
\tag{18}
\]
The same statements hold for the scalar sufficient statistic and the energy-column laws. Equal-prior optimal testing error is half the common mass in (17).

The prefactor in (17) is relative to the exact affinity \(A_h\). Equation (7) permits an additional polynomial boundary factor in that affinity. Hence (17) does not identify a constant multiple of \(h^{-1/2}e^{-\tau h}\), nor a renormalized individual kink amplitude.

## Scope and review

The new steps are the actual midpoint-block local limit, its finite-energy Fourier damping, the lattice-parity overlap factor, and the information consequences for large finite junction relocations. The exact relocation density, canonical stability, signed energy comparison, signed third-row summability, pressure endpoint estimate, and strict midpoint pressure are accepted inputs. The proofs keep the actual straight unit-shift fields and physical spin observables.

This is a theorem about separating two junction positions and about Gaussian fluctuations in their Hellinger midpoint experiment. It does not identify the native vector's noncontact kernel, prove a shape Ward continuum field, give positive complete-plane overlap, or establish a non-Gaussian bulk amplitude. The [source derivation](../msg/junction-information-limit.md) passed its [independent actual-file review](../msg/junction-information-limit-review.md), which reconstructed all eighteen equations and the exact-affinity scope without correction. This canonical version retains the complete proof with destination-relative links adjusted; its [actual promotion review](../msg/junction-information-limit-review.md#canonical-promotion-review) also passed the complete saved file and the junction-response pointer.
