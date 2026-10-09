# Bounded amplitude with finite drift energy in a reflection-positive spectral mixture

Scratch analytic derivation for Ising 3.3.2, 2026-10-09. Author: `global_frontier`. Status: complete candidate derivation, not independently reviewed. This is a calibration of proposed covariance-only normalization arguments. It is not a theorem about the prescribed Ising Gibbs state, and it is not a counterexample to the original Ising problem.

## Precise purpose and prior overlap

The current own-unit `work/massive-green-covariance-boundary.md` already realizes failure of regular variation and unbounded amplitude cycles while preserving many lattice covariance constraints. The base unit's `work/normalization-cycle-obstruction.md` already realizes a unique normalized shape with a logarithmic amplitude correction. Both were read in full at repository commit `2b63a3ed6ada2947a7ee7d42574695effad34a52`; the former has blob `a3dc81b713e50e8b0baf19b5d947350a71fa4d20`, the latter `d70fdfc05f046a195f5a0c245888df666015df76`. The own `deterministic-scale-interface.md` already distinguishes bounded from Cauchy signed primitives.

In particular a logarithmic amplitude already defeats the unsupported inference from a limiting exponent or finite squared drift alone to a pure amplitude. The extra boundary here is simultaneous **boundedness above and away from zero of the pure-power amplitude**, unique normalized shape, and finite drift energy/variation. The modulation below is a classical slowly varying construction; no literature-wide novelty is claimed. This note is useful only if such stronger inputs are being proposed as the last normalization step.

## Statement

Fix `1 < p < 3/2` and `0 < epsilon < 1/2`. There exists a fixed stationary cubic-symmetric lattice Gaussian covariance `G`, normalized by `G(0)=1`, with positive massive nearest-neighbor Green spectral representation, all coordinate site/bond and diagonal site covariance reflection positivities, a nonnegative Fourier density obeying the usual infrared upper envelope, and `G(x) comparable to (1+|x|)^(-p)`.

Its exact positive axial transfer interpolation `Q(R)`, `Q(n)=G(n e_1)`, is completely monotone on `R > 0` and satisfies `Q(0)=1`. Put

\[
t=\log R,\qquad P(t)=-\frac{d}{dt}\log Q(e^t),\qquad
A(t)=e^{pt}Q(e^t).
\]

Then, as `t -> infinity`,

\[
P(t)\to p,\qquad
\int_1^\infty|P(t)-p|^2dt<\infty,\qquad
\int_1^\infty|P'(t)|dt<\infty,
\tag{SB1}
\]

while

\[
0<\liminf_{t\to\infty}A(t)
<\limsup_{t\to\infty}A(t)<\infty.
\tag{SB2}
\]

In fact the two extreme limits are explicitly `A_0(1-epsilon)` and `A_0(1+epsilon)`. The normalized covariance has regular variation of index `-p`, and the corresponding field has a unique full Riesz scaling limit after multiplication by the bounded slowly varying correction specified below. There is no constant-times-power normalization giving a nonzero full field limit. Thus ordinary transfer log convexity, a convergent effective exponent, square-integrable centered drift, finite total variation of that drift, bounded pure amplitude and a unique normalized covariance shape still do not prove pure-amplitude convergence.

## Construction and retained lattice positivity

Let

\[
L(v)=1+\epsilon\sin\log(1+v),\qquad v\ge0,
\]

\[
g_m(x)=\frac1{(2\pi)^3}\int_{[-\pi,\pi]^3}
\frac{e^{ik\cdot x}}{m^2+\omega(k)}\,dk,
\qquad \omega(k)=2\sum_{j=1}^3(1-\cos k_j),
\]

\[
Z=\int_0^1m^{p-2}L(\log(1/m))g_m(0)\,dm,
\qquad
G(x)=Z^{-1}\int_0^1m^{p-2}L(\log(1/m))g_m(x)\,dm.
\tag{SB3}
\]

The normalizer is positive and finite because `p>1`, `1-epsilon <= L <= 1+epsilon`, and the three-dimensional massive onsite Green values are uniformly positive and bounded for `0<m<=1`.

Each `g_m` is the covariance of the nearest-neighbor massive lattice Gaussian field. Coordinate/diagonal site reflection positivity follows by conditioning on the fixed plane and using independence of the two strict sides; coordinate bond reflection positivity follows by expansion of the positive Gaussian cross term. Positive mass integration preserves the covariance reflection form, and the Gaussian law inherits reflection positivity from its covariance. This is exactly the kernel argument written in full in the own massive-Green proof, not an appeal to a critical Ising theorem for a different measure.

Its Fourier density is

\[
\widehat G(k)=Z^{-1}\int_0^1
\frac{m^{p-2}L(\log(1/m))}{m^2+\omega(k)}\,dm\ge0,
\qquad \widehat G(k)\le C/\omega(k).
\tag{SB4}
\]

The kernel's MMS comparisons and `sum_(|x|<=N) g_m(x) comparable to min(N^2,m^(-2))`, proved in the cited own kernel manuscript, give `chi_G(N) comparable to N^(3-p)`. Axial lower bounds follow by restricting `m<=1/N`; the shell/MMS upper comparison gives `G(x) comparable to (1+|x|)^(-p)` uniformly in direction. These comparability statements use only the fixed upper and lower bounds on `L`.

The original unsimplified reflected lower expression considered in the base normalization note is also bounded below by `c N^(3-2p)`: restrict its summands to the same interior sectors and both mass integrals to `m<=1/(2N)`, using `L>=1-epsilon`. It therefore diverges for the stipulated `p<3/2`. This confirms that the calibration does not evade that particular lower bound. No full current identity or Gibbs specification is thereby inherited.

## Exact positive axial transfer measure

The transfer interpolation is derived rather than guessed from a continuum asymptotic. Write `omega_perp(k)=2(1-cos k_2)+2(1-cos k_3)` and

\[
E_m(k)=\operatorname{arcosh}(1+(m^2+\omega_\perp(k))/2).
\]

The one-dimensional Fourier-series identity for `(cosh E-cos k_1)^(-1)` gives, for integer `n>=0`,

\[
g_m(ne_1)=\int_{[-\pi,\pi]^2}
\frac{e^{-nE_m(k)}}{2\sinh E_m(k)}\frac{dk}{(2\pi)^2}.
\tag{SB5}
\]

Replace `n` by any real `R>=0` on the right, then integrate the mass as in SB3 to define `Q(R)`. It is a positive Laplace transform of total mass one. In particular all alternating derivatives of `Q` are nonnegative and `log Q` is convex in physical distance `R`.

For the quantitative asymptotic, let `rho(v)` be the transverse density of states:

\[
\int_{[-\pi,\pi]^2}F(\omega_\perp(k))\frac{dk}{(2\pi)^2}
=\int_0^8F(v)\rho(v)\,dv.
\]

For sufficiently small positive `v`, the substitution `z_j=2 sin(k_j/2)` followed by polar coordinates gives

\[
\rho(v)=\frac1{8\pi^2}\int_0^{2\pi}
\frac{d\theta}
{\sqrt{1-v\cos^2\theta/4}\sqrt{1-v\sin^2\theta/4}}
=\frac1{4\pi}+O(v).
\tag{SB6}
\]

This local expression and its derivative bounds are analytic for `v<1`. Possible remote density singularities cause no issue, since the full transfer measure is finite and has compact support.

Set `B(s)=2(cosh s-1)`. Changing `v` to `s=arcosh(1+(m^2+v)/2)` in SB5 gives `dv=2 sinh(s) ds`, cancelling the denominator exactly. Thus

\[
Q(R)=\int_0^{s_{\max}}e^{-Rs}\eta(s)\,ds,
\]

\[
\eta(s)=Z^{-1}\int_0^1
m^{p-2}L(\log(1/m))\rho(B(s)-m^2)
\mathbf1_{\{0\le B(s)-m^2\le8\}}\,dm,
\tag{SB7}
\]

with finite `s_max=arcosh(11/2)`. The local transfer spectrum is therefore still positive; no sign-changing spectral perturbation is used.

## Differentiated asymptotic

Let `alpha=p-1`, `ell=log(1/s)`, and `b(s)=sqrt(B(s))=s(1+O(s^2))`. For small `s`, SB6-SB7 imply

\[
\eta(s)=\frac1{4\pi Z}\int_0^{b(s)}
m^{\alpha-1}L(\log(1/m))\,dm+O(s^{\alpha+2}).
\]

On making the substitution `m=b(s)e^(-y)`, the integral is

\[
b(s)^\alpha\int_0^\infty e^{-\alpha y}
L(\log(1/b(s))+y)\,dy.
\]

The elementary derivative bounds

\[
L'(v)=\frac{\epsilon\cos\log(1+v)}{1+v},
\qquad |L''(v)|\le\frac{2\epsilon}{(1+v)^2}
\]

justify Taylor expansion under the exponentially integrable `y` kernel, uniformly for small `s`. Since `log(1/b(s))=ell+O(s^2)`, this yields

\[
\eta(s)=d\,s^{p-1}
\left[L(\ell)+\frac{L'(\ell)}{p-1}+O(\ell^{-2})\right],
\qquad d=\frac1{4\pi Z(p-1)}.
\tag{SB8}
\]

No derivative of an unspecified remainder is needed below. For each `j=0,1,2`, differentiate the exact positive Laplace integral SB7, put `u=Rs`, and set `t=log R`. Splitting the `u` integral at `R^(-1/2)` and `R^(1/2)` proves

\[
R^{p+j}(-1)^jQ^{(j)}(R)
=d\Gamma(p+j)
\left[L(t)+c_jL'(t)+O(t^{-2})\right],
\]

\[
c_j=\frac1{p-1}-\psi(p+j),
\tag{SB9}
\]

where `psi` is the logarithmic derivative of Gamma. Here is a direct domination check. On the middle interval, `t-log u` lies between `t/2` and `3t/2`, and

\[
L(t-\log u)=L(t)-L'(t)\log u+O((\log u)^2/t^2),
\]

\[
L'(t-\log u)=L'(t)+O(|\log u|/t^2).
\]

The Gamma kernel `e^(-u)u^(p+j-1)` has finite first and second logarithmic moments. The lower tail is exponentially small in `t` because `p+j>0`; the upper tail is superexponentially small. The part of the original measure with `s` bounded away from zero is exponentially small in `R`, because it is a finite measure. This proves SB9 independently for each derivative order, including its stated error.

In particular, with

\[
A_0=d\Gamma(p)=\frac{\Gamma(p-1)}{4\pi Z},
\]

one has

\[
e^{pt}Q(e^t)=A_0[L(t)+c_0L'(t)+O(t^{-2})].
\tag{SB10}
\]

The differences `c_1-c_0=-1/p` and `c_2-c_0=-1/p-1/(p+1)` give, using `L>=1-epsilon`,

\[
P(t)=p-\frac{L'(t)}{L(t)}+O(t^{-2}),
\]

\[
e^{2t}\frac{Q''(e^t)}{Q(e^t)}
=p(p+1)-(2p+1)\frac{L'(t)}{L(t)}+O(t^{-2}).
\tag{SB11}
\]

Differentiate the definition of `P` using the exact `Q` derivatives:

\[
P'(t)=P(t)+P(t)^2-e^{2t}Q''(e^t)/Q(e^t).
\tag{SB12}
\]

The constant and first-order terms of SB11 cancel in SB12. Consequently `|P(t)-p|<=C/(1+t)` and `|P'(t)|<=C/(1+t)^2` eventually, proving all three assertions in SB1. The latter did not follow by differentiating the `O(t^(-2))` term in the first line of SB11.

At the sequences

\[
t_n^+=\exp(\pi/2+2\pi n)-1,
\qquad
t_n^-=\exp(3\pi/2+2\pi n)-1,
\]

`L(t_n^+)=1+epsilon` and `L(t_n^-)=1-epsilon`, while the correction in SB10 tends to zero. Because `L` always remains in this interval, SB2 follows with the claimed exact extreme values.

The logarithmic primitive has the exact identity

\[
\int_u^v(P(t)-p)\,dt=-\log[A(v)/A(u)].
\tag{SB13}
\]

It is bounded on every late interval, but its supremum over all intervals in the remote tail does not tend to zero. For the two extreme sequences that supremum has lower limit at least `log((1+epsilon)/(1-epsilon))`. This directly diagnoses the missing tail-Cauchy conclusion despite SB1 and bounded amplitude.

## Unique normalized Riesz shape

For each fixed `lambda>0`, SB10 and `L(t+log lambda)/L(t)->1` imply

\[
Q(\lambda R)/Q(R)\to\lambda^{-p}.
\]

The full spatial statement can be seen without an inherited Ising radiality theorem. For the lattice Gaussian field with covariance SB3, use

\[
\Psi_N(f)=\frac{N^{-3+p/2}}{\sqrt{L(\log N)}}
\sum_x\xi_x f(x/N),\qquad N>1.
\]

The exact rescaled Fourier density is

\[
F_N(k)=\frac{N^{p-3}\widehat G(k/N)}{L(\log N)}
=Z^{-1}\int_0^N
\frac{u^{p-2}L(\log N-\log u)/L(\log N)}
{u^2+N^2\omega(k/N)}\,du.
\tag{SB14}
\]

For fixed nonzero `k`, the integrand ratio tends to one at each fixed positive `u`. It is bounded by `(1+epsilon)/(1-epsilon)`, and on the expanding torus `N^2 omega(k/N)>=c|k|^2`. Thus `F_N(k)<=C|k|^(p-3)` and dominated convergence gives

\[
F_N(k)\longrightarrow Z^{-1}\int_0^\infty
\frac{u^{p-2}}{u^2+|k|^2}\,du.
\]

Pairing this common locally integrable envelope with the periodized Schwartz Fourier transforms proves all Schwartz covariance limits by the exact argument already used in the base positive-mixture manuscript. Gaussianity then gives full law and fixed mixed-moment convergence. The limiting covariance is `A_0 |x-y|^(-p)` by the continuum Yukawa Fourier identity. A single further constant normalizes its amplitude to one. This is an auxiliary Gaussian Riesz field; it makes no assertion of non-Gaussianity for the Ising model.

For any fixed nonzero positive Gaussian probe, its uncorrected variance divided by `N^(6-p)` equals `L(log N)` times a fixed positive limit. It therefore has two different positive subsequential limits. Any different power tends to zero or infinity by the bounds on `L`. This proves the absence of a nonzero full constant-times-power field limit in the calibration, even though the shape-normalized full limit exists.

## Optional bounded-spin realization and exact limitation

If bounded spins are needed for the diagnostic, put `sigma_x=sign(xi_x)`. The base normalization proof gives the full inverse-M Gaussian-sign pairing and GKS argument for every positive mixture of massive lattice Green functions. Applying that already proved lemma here retains the specified lattice reflection positivities, GKS and all even zero-field pairing upper bounds. Its covariance is

\[
G_{\rm sign}(x)=\frac2\pi\arcsin G(x)
=\frac2\pi G(x)+O(G(x)^3).
\]

Since `p>1`, the covariance of the Hermite remainder is summable. Its normalized smooth smears have variance `O(N^(p-3))`, so the same corrected full Gaussian Riesz limit and nonconvergent bounded pure amplitude persist. The corresponding positive axial interpolation is `(2/pi) arcsin Q(R)`; the positive arcsine series preserves complete monotonicity, and its effective exponent differs from `P(t)` by `O(e^(-2pt))`. The finite energy/variation conclusions follow as well from the exact first two derivatives.

This optional conclusion imports that fully read base lemma; it is not an independent re-proof of the sign pairing/GKS result. Neither version of the construction is shown to obey the original nearest-neighbor Ising DLR specification. GHS and Lee-Yang are not established for the sign law, and its macroscopic limit is Gaussian. These absent constraints may be exactly what an actual-model normalization argument has to use.

## Assessment

No new all-scale estimate for the actual Ising covariance was extracted solely from its positive transfer spectrum. The calculation gives a sharper diagnostic: even regular variation, bounded amplitude, ordinary log convexity, finite centered logarithmic drift energy and finite total variation of that drift do not imply a convergent amplitude. The proof obligation remains a tail-Cauchy signed primitive or a stronger Ising-specific mechanism implying it. This note should be integrated as a short failure record only if a current route is using one of the excluded shortcuts; it should not be promoted into another independent program of auxiliary reduction.
