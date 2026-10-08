# Exact normalization for a dense full-strength mask

Research date: 2026-10-08. Averaging the actual full-strength line deformations over all row masks has an exact physical midpoint representation. Constraining half of the rows to be shifted changes that average by a nontrivial finite factor determined by the critical midpoint susceptibility. More generally, every central occupancy has an explicit Gaussian normalization factor. The weighted masks remain dense with exponentially high probability, even after the occupancy constraint.

This is a fixed-model normalization of sums of actual finite-deformation ratios. It does not determine the large-length behavior of the single-interval cost \(c_n=-\log H_{\{1,\ldots,n\}}\).

## Actual masks and exact denominator

Put \(\beta=\beta_c\), \(K=K_{\rm IR}\ge1\), and \(t=\tanh\beta\). Use the actual straight unit-shift geometry: \(\mu_-\) is the canonical straight-twist state, the selected bond energy in row \(j\) is \(X_j=\sigma_{e,j}\in\{\pm1\}\), and its full flip has source \(2\beta X_j\). For \(I\subset\{1,\ldots,n\}\), write

\[
H_I=\mu_-\exp\!\left(2\beta\sum_{j\in I}X_j\right).
\tag{1}
\]

Each \(I\) specifies a literal binary sign field. Every maximal shifted run returns to the same complete straight sign field, and the vertical couplings stay positive and equal to \(\beta\).

Define the uniform all-mask average and the fixed-occupancy average by

\[
\begin{aligned}
A_n&=2^{-n}\sum_{I\subset\{1,\ldots,n\}}H_I,\\
A_{n,m}
&=\binom{n}{(n+m)/2}^{-1}
\sum_{\substack{I\subset\{1,\ldots,n\}\\2|I|-n=m}}H_I,
\qquad m\in2\mathbb Z+n,\quad |m|\le n.
\end{aligned}
\tag{2}
\]

The summands always have full flip amplitude. The average is over their geometric masks, not over retuned source strengths.

Let

\[
S_n=\sum_{j=1}^nX_j,\qquad
F_n=\mu_-(e^{\beta S_n}),\qquad
Z_n=\sum_I H_I.
\]

The pointwise binary identity \(1+e^{2\beta X}=2\cosh\beta\,e^{\beta X}\) gives

\[
\boxed{\quad
Z_n=(2\cosh\beta)^nF_n,
\qquad
A_n=(\cosh\beta)^nF_n.
\quad}
\tag{3}
\]

Introduce the physical finite-source law

\[
\nu_n(d\sigma)=F_n^{-1}e^{\beta S_n}\mu_-(d\sigma).
\tag{4}
\]

Its selected seam coupling is zero on rows \(1,\ldots,n\), and \(-\beta\) on both exterior half-lines. All other couplings are unchanged. In particular this block law has two \(\kappa_-\) exteriors and is not exactly centered by the opposite-junction reflection.

For bookkeeping, define the joint probability law

\[
\mathbb Q_n(I,d\sigma)
=Z_n^{-1}
\exp\!\left(2\beta\sum_{j\in I}X_j\right)\mu_-(d\sigma).
\tag{5}
\]

Its spin marginal is exactly \(\nu_n\). Given the physical spins, the mask signs
\(\epsilon_j=2\mathbf1_{\{j\in I\}}-1\) are independent and satisfy

\[
\mathbb Q_n(\epsilon_j=\epsilon\mid\sigma)
=\frac{e^{\beta\epsilon X_j}}{2\cosh\beta},
\qquad
\mathbb E_{\mathbb Q_n}(\epsilon_j\mid\sigma)=tX_j.
\tag{6}
\]

The mask variables index the original full-strength geometries. They are not asserted to be an additional Ising Gibbs field.

## Physical midpoint block

Let \(\mu_{\rm mid}\) be the stationary canonical state with selected seam coupling zero on every row. The line-exchange symmetry gives \(\mu_{\rm mid}X_0=0\). Write

\[
C_{\rm mid}(r)=\operatorname{Cov}_{\mu_{\rm mid}}(X_0,X_r),
\qquad
\chi_{\rm mid}=1+2\sum_{r\ge1}C_{\rm mid}(r).
\tag{7}
\]

Positive longitudinal transfer and the signed energy comparison give

\[
0\le C_{\rm mid}(r)\le2K^2/r^2\quad(r\ge1).
\]

The [physical feature lower bound](../work/strict-junction-contraction.md#physical-one-step-covariance), equation (7), is stronger at this midpoint than its uniform finite-energy specialization: with \(m=0\) and a two-spin probe it gives \(C_{\rm mid}(1)\ge t^2\). The canonical passage of that local bound is already established. Hence

\[
\boxed{\quad
1+2t^2\le\chi_{\rm mid}\le1+4K^2\zeta(2).
\quad}
\tag{8}
\]

The two minus exteriors in (4) produce a small but nonzero possible mean. Compare row \(j\), \(1\le j\le n\), with \(\mu_{\rm mid}\). The only changed couplings are \(-\beta\) on the two exterior half-lines. Integrating their finite truncations against \(X_j\), using the signed covariance comparison, and then exhausting those rows gives

\[
|\nu_nX_j|
\le2\beta K^2
\left[
\sum_{q\le0}(j-q)^{-2}
+\sum_{q\ge n+1}(q-j)^{-2}
\right].
\]

The interpolation stays in the allowed coupling interval. The comparison is first performed in finite free volumes and passed to the canonical states at fixed observed row. Its right side is summable. Summing over \(j\) proves

\[
\boxed{\quad
|\nu_nS_n|
\le4\beta K^2\sum_{r\ge1}\frac{\min(n,r)}{r^2}
\le4\beta K^2(H_n^{\rm harm}+1)
=O(\log(n+1)).
\quad}
\tag{9}
\]

Here \(H_n^{\rm harm}=\sum_{r=1}^n r^{-1}\). Thus the mean divided by \(\sqrt n\) tends to zero; no exact centering has been assumed.

For each fixed lag \(r\), an anchor sufficiently far from both block ends sees the stationary midpoint field in every fixed neighborhood. Canonical local agreement gives convergence of its covariance to \(C_{\rm mid}(r)\). Averaging over anchors first, and then increasing their retained boundary margin, gives the stationary fixed-lag contribution. The uniform tail bound

\[
|\operatorname{Cov}_{\nu_n}(X_i,X_j)|
\le2K^2/|i-j|^2\quad(i\ne j)
\]

and the diagonal bound one control all remaining lags. Consequently

\[
\boxed{\quad
n^{-1}\operatorname{Var}_{\nu_n}(S_n)\longrightarrow\chi_{\rm mid}.
\quad}
\tag{10}
\]

The accepted [signed third-row theorem](../work/signed-spatial-third-response.md#row-theorem) gives a constant \(C_3\) with absolute anchored third-cumulant sum at most \(C_3\) in every admissible background. For the block tilt \(\nu_n(e^{uS_n})\), all couplings remain admissible when \(|u|\le\beta\), so its third log-moment derivative is at most \(C_3n\). For fixed real \(s\), Taylor expansion at \(u=s/\sqrt n\), together with (9)–(10), gives

\[
\log\nu_n(e^{sS_n/\sqrt n})
=\frac{s\,\nu_nS_n}{\sqrt n}
+\frac{s^2}{2n}\operatorname{Var}_{\nu_n}(S_n)
+O(C_3|s|^3n^{-1/2})
\longrightarrow\frac{\chi_{\rm mid}s^2}{2}.
\tag{11}
\]

The uniform variance bound gives tightness. The same estimates at twice each real argument give uniform exponential integrability, so every subsequential limit has the displayed Gaussian moment generating function. Therefore \(S_n/\sqrt n\) converges in law to \(N(0,\chi_{\rm mid})\).

## Mask fluctuation and local limit

Let

\[
M_n=\sum_{j=1}^n\epsilon_j=2|I|-n,
\qquad
v=1-t^2+t^2\chi_{\rm mid}.
\tag{12}
\]

Conditional independence in (6) gives the exact identities

\[
\mathbb E_{\mathbb Q_n}M_n=t\,\nu_nS_n,\qquad
\operatorname{Var}_{\mathbb Q_n}(M_n)
=n(1-t^2)+t^2\operatorname{Var}_{\nu_n}(S_n).
\tag{13}
\]

In particular the mean is \(o(\sqrt n)\) and the variance divided by \(n\) tends to \(v\). From (8),

\[
\boxed{\quad
1+2t^4\le v\le1+4t^2K^2\zeta(2).
\quad}
\tag{14}
\]

There is a stronger Fourier identity. For \(|u|<\pi/2\), define

\[
r(u)=\sqrt{\cos^2u+t^2\sin^2u},
\qquad
\theta(u)=\arctan(t\tan u).
\]

Then

\[
\begin{aligned}
\varphi_{M,n}(u)
&=\nu_n\prod_{j=1}^n(\cos u+i tX_j\sin u)\\
&=r(u)^n\,\nu_n(e^{i\theta(u)S_n}).
\end{aligned}
\tag{15}
\]

Since \(\sqrt n\,\theta(s/\sqrt n)\to ts\) and
\(r(s/\sqrt n)^n\to e^{-(1-t^2)s^2/2}\), equation (11) implies

\[
\varphi_{M,n}(s/\sqrt n)\longrightarrow e^{-vs^2/2}.
\]

Each conditional factor in the first line of (15) has the same modulus \(r(u)\), independently of the spin configuration. Thus, on the whole real line,

\[
\boxed{\quad
|\varphi_{M,n}(u)|
\le[1-\operatorname{sech}^2\beta\,\sin^2u]^{n/2}
\le e^{-\frac12n\operatorname{sech}^2\beta\,\sin^2u}.
\quad}
\tag{16}
\]

This damping follows from the exact mask construction; it needs no Ising comparison for the auxiliary mask variables.

The support is \(M_n\in2\mathbb Z+n\). Fourier inversion on one span-two interval gives

\[
\sqrt n\,\mathbb Q_n(M_n=m)
=\frac1\pi\int_{-\pi\sqrt n/2}^{\pi\sqrt n/2}
e^{-ism/\sqrt n}\varphi_{M,n}(s/\sqrt n)\,ds.
\]

On this interval, (16) is bounded by the integrable function
\(\exp[-2\operatorname{sech}^2\beta\,s^2/\pi^2]\).
The rescaled characteristic functions, restricted to this interval and extended by zero outside it, therefore converge in \(L^1(ds)\) to \(e^{-vs^2/2}\). This proves the uniform lattice local limit

\[
\boxed{\quad
\sup_{m\in2\mathbb Z+n}
\left|
\sqrt n\,\mathbb Q_n(M_n=m)
-\frac2{\sqrt{2\pi v}}e^{-m^2/(2vn)}
\right|\longrightarrow0.
\quad}
\tag{17}
\]

The factor two is the parity-lattice span.

## Renormalized occupancy constraint

Let

\[
B_n(m)=2^{-n}\binom{n}{(n+m)/2}
\]

be the corresponding probability for uniform independent mask signs. The definitions give the exact cancellation

\[
\boxed{\quad
\frac{A_{n,m}}{A_n}
=\frac{\mathbb Q_n(M_n=m)}{B_n(m)}.
\quad}
\tag{18}
\]

The binomial local limit, obtained also by the same inversion with characteristic function \((\cos u)^n\), has variance one and the same span-two factor. Hence, uniformly for \(m\in2\mathbb Z+n\) with \(|m|\le R\sqrt n\), for every fixed \(R<\infty\),

\[
\boxed{\quad
\frac{A_{n,m}}{A_n}
-
\frac1{\sqrt v}
\exp\!\left[\frac{m^2}{2n}(1-v^{-1})\right]
\longrightarrow0.
\quad}
\tag{19}
\]

For a sequence \(m_n/\sqrt n\to x\), this gives the limit
\(v^{-1/2}e^{x^2(1-v^{-1})/2}\). In particular, for even \(n\),

\[
\boxed{\quad
\frac{A_{n,0}}{A_n}\longrightarrow\frac1{\sqrt v},
\qquad
\frac1{\sqrt{1+4t^2K^2\zeta(2)}}
\le\frac1{\sqrt v}
\le\frac1{\sqrt{1+2t^4}}<1.
\quad}
\tag{20}
\]

The balanced constraint therefore leaves a strictly positive, strictly subunit normalization factor. All numerators and denominators are sums of actual full-strength finite-geometry ratios at the original critical coupling.

## The contributing masks are dense

Let \(D_n=\sum_{j=1}^{n-1}\mathbf1_{\{\epsilon_j\ne\epsilon_{j+1}\}}\) count internal mask kinks. Given the physical spins, choose \(L=\lfloor n/2\rfloor\) disjoint adjacent pairs. Their disagreement indicators are independent and have probabilities

\[
\frac{1-t^2X_{2j-1}X_{2j}}2
\ge p_0:=\frac{\operatorname{sech}^2\beta}{2}.
\]

Since \(D_n\) dominates their sum, it stochastically dominates a \(\operatorname{Bin}(L,p_0)\) variable. The elementary Bernoulli exponential bound gives

\[
\mathbb Q_n(D_n\le Lp_0/2)\le e^{-Lp_0/8}.
\tag{21}
\]

This conditional comparison is uniform in the physical spins, so averaging preserves it. For \(|m|\le R\sqrt n\) with matching parity, (17) bounds \(\mathbb Q_n(M_n=m)\) below by a positive \(R\)-dependent multiple of \(n^{-1/2}\), for all sufficiently large \(n\). Therefore

\[
\boxed{\quad
\mathbb Q_n(D_n\le Lp_0/2\mid M_n=m)
\le C_R\sqrt n\,e^{-Lp_0/8}.
\quad}
\tag{22}
\]

Thus the partition-weighted masks contributing to both averages, including the central fixed-occupancy average, have linearly many actual kinks with exponentially high probability. The fixed exterior mask is unchanged, so every individual finite sign field still closes. The statement does not apply an Ising correlation inequality to the mask variables.

## Pressure rate and remaining boundary term

Let \(p(\theta)\) be the canonical softened-line pressure relative to \(\mu_-\), and put

\[
\tau=-p(1/2),\qquad
\rho=\tau-\log\cosh\beta.
\]

The [strict midpoint pressure theorem](../work/strict-junction-contraction.md#compatible-straight-line-corollary) gives
\(\tau\ge\log\cosh(\beta\sqrt{1+2c_1})>\log\cosh\beta\), where \(c_1=t^2\operatorname{sech}^4(6\beta)/(1+t)^2>0\), hence \(\rho>0\).
The midpoint block in (3) has source norm \(\beta\) per row. Its uniform packet endpoint bound gives

\[
\boxed{\quad
|\log A_n+\rho n|
\le2\beta^2K^2(H_n^{\rm harm}+1).
\quad}
\tag{23}
\]

Equation (19) implies the same exponential rate \(\rho\) for every central occupancy average, with the displayed finite factor relative to the exact \(A_n\). The possible \(O(\log n)\) boundary correction in (23) is retained. The proof does not replace \(A_n\) by a constant multiple of \(e^{-\rho n}\).

The single full interval corresponds to the extreme occupancy \(m=n\), outside the central regime in (19). None of (17)–(23) determines whether its actual cost \(c_n=-\log H_{\{1,\ldots,n\}}\) converges or diverges. The result is instead a concrete canonical normalization for dense full-strength geometries, with an exact physical denominator and an explicit susceptibility-dependent prefactor.

## Review

The complete actual file, equations (1)–(23), passed the [independent review](dense-mask-normalization-review.md). The audit checks the exact mask normalization, two-minus-exterior mean, covariance and third-response limits, zero-extended Fourier argument, parity factors, occupancy normalization, positive density, and the remaining pressure-boundary term. The research lead's separate full read also passed. Neither review interprets the central mask limit as an asymptotic for the single full interval.
