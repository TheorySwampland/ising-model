# Dense mask normalization

Research date: 2026-10-08. The average of actual full-strength row-mask deformation ratios has an exact physical midpoint representation. Restricting the average to half shifted rows leaves a finite, strictly subunit factor determined by the critical midpoint susceptibility. Central occupancies have an explicit Gaussian normalization, and their partition-weighted masks retain linearly many kinks.

These are annealed averages over finite geometries in the original critical model. The theorem does not determine the large-length cost of one fully shifted interval.

## Actual geometry and exact average

Put \(\beta=\beta_c\), \(K=K_{\rm IR}\ge1\), and \(t=\tanh\beta\). Use the [actual straight unit-shift geometry](line-shift.md): \(\mu_-\) is the canonical straight-twist state, the selected bond energy in row \(j\) is \(X_j\in\{\pm1\}\), and a full shift adds \(2\beta X_j\). For \(I\subset\{1,\ldots,n\}\), define

\[
H_I=\mu_-\exp\!\left(2\beta\sum_{j\in I}X_j\right),
\]

\[
\begin{aligned}
A_n&=2^{-n}\sum_I H_I,\\
A_{n,m}
&=\binom{n}{(n+m)/2}^{-1}
\sum_{\substack{I\subset\{1,\ldots,n\}\\2|I|-n=m}}H_I,
\qquad m\in2\mathbb Z+n,\quad |m|\le n.
\end{aligned}
\tag{1}
\]

Every summand is a literal full flip. Each maximal shifted run restores the same complete straight sign field, and all vertical couplings remain \(+\beta\).

Let \(S_n=\sum_{j=1}^nX_j\) and \(F_n=\mu_-(e^{\beta S_n})\). The identity \(1+e^{2\beta X}=2\cosh\beta\,e^{\beta X}\) gives

\[
Z_n:=\sum_IH_I=(2\cosh\beta)^nF_n,
\qquad
A_n=(\cosh\beta)^nF_n.
\tag{2}
\]

The normalized physical block law and a finite mask-spin joint law are

\[
\nu_n(d\sigma)=F_n^{-1}e^{\beta S_n}\mu_-(d\sigma),
\qquad
\mathbb Q_n(I,d\sigma)=Z_n^{-1}
e^{2\beta\sum_{j\in I}X_j}\mu_-(d\sigma).
\tag{3}
\]

The spin marginal of \(\mathbb Q_n\) is exactly \(\nu_n\). Its selected seam coupling is zero on rows \(1,\ldots,n\), with \(-\beta\) on both exterior half-lines. The midpoint arises from the exact finite sum in (2).

Given the physical spins, the mask signs \(\epsilon_j=2\mathbf1_{\{j\in I\}}-1\) are independent, with

\[
\mathbb Q_n(\epsilon_j=\epsilon\mid\sigma)
=\frac{e^{\beta\epsilon X_j}}{2\cosh\beta},
\qquad
\mathbb E(\epsilon_j\mid\sigma)=tX_j.
\tag{4}
\]

These variables index actual masks; no Ising specification or correlation inequality for a separate mask model is assumed.

## Physical block fluctuation

Let \(\mu_{\rm mid}\) be the stationary canonical zero-seam state. The actual line-exchange symmetry gives \(\mu_{\rm mid}X_0=0\). Define

\[
C_{\rm mid}(r)=\operatorname{Cov}_{\mu_{\rm mid}}(X_0,X_r),
\qquad
\chi_{\rm mid}=1+2\sum_{r\ge1}C_{\rm mid}(r).
\]

The positive longitudinal spectrum and signed energy comparison give \(0\le C_{\rm mid}(r)\le2K^2/r^2\) for \(r\ge1\). At zero mean, the two-spin [physical feature bound](strict-junction-contraction.md#physical-one-step-covariance), equation (7), gives \(C_{\rm mid}(1)\ge t^2\). Therefore

\[
\boxed{\quad
1+2t^2\le\chi_{\rm mid}\le1+4K^2\zeta(2).
\quad}
\tag{5}
\]

The two minus exteriors of \(\nu_n\) do not give exact centering. Compare an interior row with \(\mu_{\rm mid}\), changing only the two outside half-lines by coupling increment \(-\beta\). The normalized signed covariance bound gives

\[
|\nu_nX_j|
\le2\beta K^2
\left[\sum_{q\le0}(j-q)^{-2}
+\sum_{q\ge n+1}(q-j)^{-2}\right].
\]

One first interpolates finitely many remote rows in finite free volumes, removes those boundaries at fixed sources, and then exhausts the remote rows. The summable bound and canonical continuity justify the passage. Summing the two half-lines yields

\[
\boxed{\quad
|\nu_nS_n|
\le4\beta K^2\sum_{r\ge1}\frac{\min(n,r)}{r^2}
\le4\beta K^2(H_n^{\rm harm}+1)
=O(\log(n+1)),
\quad}
\tag{6}
\]

where \(H_n^{\rm harm}=\sum_{r=1}^n r^{-1}\).

At each fixed lag, covariance observations far from both ends converge locally to the stationary midpoint covariance. Averaging over anchors and then enlarging the boundary margin gives the fixed-lag contribution. The diagonal bound one and uniform off-diagonal bound \(2K^2/|i-j|^2\) control the remaining lags. Hence

\[
n^{-1}\operatorname{Var}_{\nu_n}(S_n)\longrightarrow\chi_{\rm mid}.
\tag{7}
\]

The [signed third-row bound](signed-spatial-third-response.md#row-theorem) bounds the third log-moment derivative of \(\nu_n(e^{uS_n})\) by \(C_3n\) whenever \(|u|\le\beta\). This tilt only changes the zero interior coupling to the admissible value \(u\). For fixed real \(s\),

\[
\log\nu_n(e^{sS_n/\sqrt n})
=\frac{s\nu_nS_n}{\sqrt n}
+\frac{s^2}{2n}\operatorname{Var}_{\nu_n}(S_n)
+O(C_3|s|^3n^{-1/2})
\longrightarrow\frac{\chi_{\rm mid}s^2}{2}.
\tag{8}
\]

The variance gives tightness, and the same bounds at twice each real argument give uniform exponential integrability. Every subsequential limit therefore has the displayed Gaussian moment generating function. Thus \(S_n/\sqrt n\) converges to \(N(0,\chi_{\rm mid})\), with the possible \(O(\log n)\) mean retained in the proof.

## Mask local limit

Write

\[
M_n=\sum_{j=1}^n\epsilon_j=2|I|-n,
\qquad
v=1-t^2+t^2\chi_{\rm mid}.
\]

Conditional expectation and variance in (4) give

\[
\mathbb EM_n=t\nu_nS_n,
\qquad
\operatorname{Var}(M_n)=n(1-t^2)+t^2\operatorname{Var}_{\nu_n}(S_n),
\qquad
1+2t^4\le v\le1+4t^2K^2\zeta(2).
\tag{9}
\]

For \(|u|<\pi/2\), put
\(r(u)=\sqrt{\cos^2u+t^2\sin^2u}\) and
\(\theta(u)=\arctan(t\tan u)\). The exact characteristic function is

\[
\varphi_{M,n}(u)
=\nu_n\prod_{j=1}^n(\cos u+itX_j\sin u)
=r(u)^n\nu_n(e^{i\theta(u)S_n}).
\tag{10}
\]

Equation (8), \(\sqrt n\,\theta(s/\sqrt n)\to ts\), and
\(r(s/\sqrt n)^n\to e^{-(1-t^2)s^2/2}\) give
\(\varphi_{M,n}(s/\sqrt n)\to e^{-vs^2/2}\).
Each conditional factor in the product has modulus \(r(u)\), independently of the spins. Hence, for every real \(u\),

\[
|\varphi_{M,n}(u)|
\le[1-\operatorname{sech}^2\beta\,\sin^2u]^{n/2}
\le e^{-\frac12n\operatorname{sech}^2\beta\,\sin^2u}.
\tag{11}
\]

Since \(M_n\in2\mathbb Z+n\), the Fourier inversion interval has length \(\pi\). After rescaling, (11) is bounded on that interval by
\(\exp[-2\operatorname{sech}^2\beta\,s^2/\pi^2]\).
The zero-extended characteristic factors \(\varphi_{M,n}(s/\sqrt n)\mathbf1_{\{|s|\le\pi\sqrt n/2\}}\) converge in \(L^1(ds)\) to \(e^{-vs^2/2}\). Inversion therefore proves

\[
\boxed{\quad
\sup_{m\in2\mathbb Z+n}
\left|
\sqrt n\,\mathbb Q_n(M_n=m)
-\frac2{\sqrt{2\pi v}}e^{-m^2/(2vn)}
\right|\longrightarrow0.
\quad}
\tag{12}
\]

The factor two is the parity-lattice span; it will cancel against the same binomial factor.

## Central occupancy normalization

Let \(B_n(m)=2^{-n}\binom{n}{(n+m)/2}\), the corresponding probability for uniform independent mask signs. The actual weighted mask marginal is \(H_I/Z_n\), so

\[
\frac{A_{n,m}}{A_n}
=\frac{\mathbb Q_n(M_n=m)}{B_n(m)}.
\tag{13}
\]

The binomial local limit has variance one and span two. Its denominator stays bounded below at order \(n^{-1/2}\) on every fixed central range. Combining it with (12) proves, uniformly for matching-parity \(|m|\le R\sqrt n\), \(R<\infty\),

\[
\boxed{\quad
\frac{A_{n,m}}{A_n}
-
\frac1{\sqrt v}
\exp\!\left[\frac{m^2}{2n}(1-v^{-1})\right]
\longrightarrow0.
\quad}
\tag{14}
\]

For \(m_n/\sqrt n\to x\), the limit is \(v^{-1/2}e^{x^2(1-v^{-1})/2}\). In particular, along even \(n\),

\[
\boxed{\quad
\frac{A_{n,0}}{A_n}\longrightarrow v^{-1/2},
\qquad
(1+4t^2K^2\zeta(2))^{-1/2}
\le v^{-1/2}
\le(1+2t^4)^{-1/2}<1.
\quad}
\tag{15}
\]

This is a finite normalization relative to the exact all-mask average \(A_n\). Every numerator and denominator in (13)–(15) remains a sum of original full-strength finite-geometry ratios.

## Positive kink density

Let \(D_n=\sum_{j=1}^{n-1}\mathbf1_{\{\epsilon_j\ne\epsilon_{j+1}\}}\) count internal mask kinks. Given the physical spins, choose \(L=\lfloor n/2\rfloor\) disjoint adjacent mask pairs. Their disagreement indicators are independent and have probabilities

\[
\frac{1-t^2X_{2j-1}X_{2j}}2
\ge p_0:=\operatorname{sech}^2\beta/2.
\]

Thus \(D_n\) stochastically dominates \(\operatorname{Bin}(L,p_0)\), first conditionally and then after averaging the spins. Its lower-tail exponential bound, and (12) for a central occupancy, give

\[
\boxed{\quad
\mathbb Q_n(D_n\le Lp_0/2)\le e^{-Lp_0/8},
\qquad
\mathbb Q_n(D_n\le Lp_0/2\mid M_n=m)
\le C_R\sqrt n\,e^{-Lp_0/8}
\quad}
\tag{16}
\]

for matching-parity \(|m|\le R\sqrt n\), for all sufficiently large \(n\). Therefore the partition-weighted contributions to the averages have linearly many actual kinks, including after a central occupancy constraint. The fixed exterior sign field is unchanged, so each finite mask still closes. This uses conditional independence from (4), not an Ising inequality for mask variables.

## Pressure and unresolved boundary term

Let \(p(\theta)\) be the stationary softened-line pressure relative to \(\mu_-\), and put \(\tau=-p(1/2)\), \(\rho=\tau-\log\cosh\beta\). The [strict midpoint pressure bound](strict-junction-contraction.md#compatible-straight-line-corollary) gives

\[
\tau\ge\log\cosh(\beta\sqrt{1+2c_1})>\log\cosh\beta,
\qquad
c_1=\frac{t^2\operatorname{sech}^4(6\beta)}{(1+t)^2},
\]

so \(\rho>0\). The block source in \(F_n\) has coefficient norm \(\beta\) per row. The periodic packet endpoint estimate and (2) therefore give

\[
\boxed{\quad
|\log A_n+\rho n|
\le2\beta^2K^2(H_n^{\rm harm}+1).
\quad}
\tag{17}
\]

All central occupancy averages have this same exponential rate. Their finite prefactor is determined relative to the exact \(A_n\), retaining its possible \(O(\log n)\) boundary correction. No constant asymptotic for \(e^{\rho n}A_n\) is asserted.

The full single interval lies at the extreme occupancy \(m=n\), outside (14). Its self-cost \(c_n=-\log H_{\{1,\ldots,n\}}\) remains unresolved: this theorem proves neither finiteness nor divergence of its large-length limit. It proves a canonical annealed normalization for genuinely dense full-strength masks.

The [extreme mask boundary theorem](extreme-mask-boundary.md) reaches occupancies near the full interval: a hole fugacity with \(z\log n\to0\) recovers its actual boundary normalization after the exact bulk pressure is removed. It also gives a quantitative rare-hole Poisson law and the uniform fixed-\(r\) deletion average \(q^r+O_r(\log n/n)\), retaining \(H_n\) itself in the denominator. Finiteness of the large-length self-cost remains open.

## Source and review

The [complete source](../msg/dense-mask-normalization.md), equations (1)–(23), contains the exact physical annealing, the two-minus-exterior estimate, the uniform lattice local limit, and both density bounds. Its [completed independent review](../msg/dense-mask-normalization-review.md) and the research lead's full reconstruction passed all constants, parity factors, physical limits, and the distinction from the unresolved single-interval cost. This canonical consolidation adds no new claim.

The complete canonical file, equations (1)–(17), and the single pointer in [dense-kink-pressure.md](dense-kink-pressure.md) passed the separate [independent actual-file audit](../msg/dense-mask-normalization-canonical-review.md). The audit confirms the annealed scope, exact denominator, central occupancy range, and retained unresolved \(c_n\) limit.
