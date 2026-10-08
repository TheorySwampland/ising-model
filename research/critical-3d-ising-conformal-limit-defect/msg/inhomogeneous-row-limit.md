# Inhomogeneous signed-row energy as a random distribution

Research date: 2026-10-08. The diffuse-score theorem in [weighted line response](../work/weighted-line-response.md) gives a full distribution limit for arbitrary deterministic signed and nonstationary critically dominated row backgrounds. The limiting energy field is white noise with a deterministic, possibly nonconstant intensity. The intensity is exactly the vague limit of the rescaled covariance row sums, even though individual row sums need not be positive.

This extends the distribution-space argument in [line-distribution-limit.md](../work/line-distribution-limit.md). That earlier note treats a stationary contact component and uses its separate folded moment estimate. Here the signed-row covariance bound gives tightness, and the weighted concentration theorem supplies all moments without a stationarity or association assumption. This is a one-dimensional energy field, not the three-dimensional bulk spin field.

## Convention and input

Let \(N\) range over positive integers. For each \(N\), choose a deterministic nearest-neighbor coupling field \(\kappa^{(N)}\) satisfying \(|\kappa^{(N)}_e|\le\beta_c\), and let \(\mu_N\) be its canonical state. Both the row couplings and the off-row background may vary with \(N\). On the transverse row put

\[
E_i=\sigma_{(0,0,i)}\sigma_{(1,0,i)},\qquad
m_N(i)=\mu_N(E_i),\qquad
C_N(i,j)=\operatorname{Cov}_{\mu_N}(E_i,E_j).
\tag{1}
\]

Retain the established constants

\[
K=\max\{1,K_{\rm IR}\},\qquad
L=2K^2,\qquad
c=\operatorname{sech}^2(6\beta_c),\qquad
A=1+\frac{2\pi^2}{3}K^2.
\tag{2}
\]

The accepted row comparison and coercivity theorem give

\[
\frac c2 I\le C_N\le AI,\qquad
|C_N(i,j)|\le \frac{L}{|i-j|^2}\quad(i\ne j),\qquad
0\le C_N(i,i)\le1.
\tag{3}
\]

In particular,

\[
\sup_{N,i}\sum_j|C_N(i,j)|\le
1+2L\zeta(2)=A.
\tag{4}
\]

The additional input is the diffuse-score and concentration theorem in weighted line response: uniformly over these signed baselines, bounded-\(\ell^2\), vanishing-\(\ell^\infty\) score arrays with convergent variance have Gaussian limits and locally uniform complex Laplace convergence, including all polynomial moments. The present note does not reprove that theorem or presume a variance bound for an infinite outward-perturbed Gibbs state.

Define the absolutely convergent row sum and the locally finite signed measure

\[
\chi_N(i)=\sum_{j\in\mathbb Z}C_N(i,j),\qquad
\rho_N=\frac1N\sum_{i\in\mathbb Z}\chi_N(i)\delta_{i/N}.
\tag{5}
\]

The measures \(\rho_N\) are deterministic and may be signed. They are not probability measures. Define the centered random tempered distribution

\[
\mathsf Z_N=
\frac1{\sqrt N}\sum_{i\in\mathbb Z}
[E_i-m_N(i)]\delta_{i/N}.
\tag{6}
\]

For each fixed \(N\), this series acts absolutely on every real or complex Schwartz test function, since \(|E_i-m_N(i)|\le2\). All covariance calculations below use real tests; complex tests follow by complex linear extension.

## Distribution theorem

The signed measures \((\rho_N)\) are relatively sequentially compact for vague convergence against continuous compactly supported functions. Every limit has the form

\[
\boxed{\rho=a(x)\,dx,\qquad \frac c2\le a(x)\le A
\quad\hbox{for Lebesgue-almost every }x.}
\tag{7}
\]

The field laws are tight in the separable Hermite Hilbert space \(\mathcal H_{-3}\), with the convention in the proof below. Along any subsequence for which \(\rho_N\) converges vaguely to \(a(x)\,dx\),

\[
\boxed{
\mathsf Z_N\Longrightarrow\mathsf W_a
\quad\hbox{in }\mathcal H_{-3}
\quad\hbox{and hence in }\mathcal S'(\mathbb R),
}
\tag{8}
\]

where \(\mathsf W_a\) is the centered real Gaussian random distribution with covariance

\[
\mathbb E[\mathsf W_a(f)\mathsf W_a(g)]
=\int_{\mathbb R}a(x)f(x)g(x)\,dx.
\tag{9}
\]

The embedding into \(\mathcal S'\) is continuous for its strong dual topology. In particular the result also holds for the weak distribution topology.

The full sequence of field laws converges in \(\mathcal S'\) if and only if the full sequence \(\rho_N\) converges vaguely. Thus every subsequential field law is Gaussian with a deterministic bounded positive intensity, and every limiting intensity is obtained from the corresponding susceptibility measures. No assertion is made that every function satisfying (7) can be realized by an Ising background.

For every finite family of real Schwartz tests, convergence includes all mixed moments and locally uniform convergence of the joint moment generating function on every compact subset of complex parameter space. In particular,

\[
\lim_N\mathbb E_{\mu_N}\prod_{r=1}^{2m}\mathsf Z_N(f_r)
=
\sum_{\pi\ {\rm pairing}}
\prod_{\{r,s\}\in\pi}\int a(x)f_r(x)f_s(x)\,dx,
\tag{10}
\]

and every odd mixed moment tends to zero.

## Covariance localization

For a real Schwartz function \(f\), write

\[
d_{N,f}(i)=N^{-1/2}f(i/N),\qquad
R_{N,f}^2=\|d_{N,f}\|_2^2.
\]

The elementary cellwise sampling bound and the fundamental theorem of calculus give

\[
R_{N,f}^2\le
2\bigl(\|f\|_2^2+N^{-2}\|f'\|_2^2\bigr),
\tag{11}
\]

\[
\|\tau_1d_{N,f}-d_{N,f}\|_2^2
\le N^{-2}\|f'\|_2^2.
\tag{12}
\]

Consequently, for every integer \(n\),

\[
\|\tau_nd_{N,f}-d_{N,f}\|_2^2
\le \min\{n^2N^{-2}\|f'\|_2^2,\ 4R_{N,f}^2\}.
\tag{13}
\]

The covariance symmetry gives the exact identity

\[
\int f^2\,d\rho_N-
\operatorname{Var}_{\mu_N}\mathsf Z_N(f)
=\frac12\sum_{i,j}C_N(i,j)
[d_{N,f}(i)-d_{N,f}(j)]^2.
\tag{14}
\]

All sums are absolutely convergent by (4), so rearranging them is legitimate even when their terms have different signs. Split the positive displacement \(n=|i-j|\) at \(n=N\), and use (13). Since \(\sum_{n>N}n^{-2}\le N^{-1}\), this yields

\[
\begin{aligned}
\left|\int f^2\,d\rho_N-
\operatorname{Var}_{\mu_N}\mathsf Z_N(f)\right|
&\le \frac{L}{N}
\bigl(\|f'\|_2^2+4R_{N,f}^2\bigr)\\
&\le\frac{Q(f)}N,
\end{aligned}
\tag{15}
\]

where

\[
Q(f)=L\bigl(8\|f\|_2^2+9\|f'\|_2^2\bigr).
\tag{16}
\]

The same symmetric identity for two different tests, followed by Cauchy–Schwarz with the absolute covariance envelope, gives

\[
\boxed{
\left|\operatorname{Cov}_{\mu_N}
(\mathsf Z_N(f),\mathsf Z_N(g))
-\int fg\,d\rho_N\right|
\le\frac{\sqrt{Q(f)Q(g)}}N.
}
\tag{17}
\]

Thus the localization error is \(O(N^{-1})\), uniformly over the allowed nonstationary signed backgrounds. This estimate uses the actual row sums; it does not replace the covariance by a positive kernel.

## Why the limiting intensity is positive

Equation (4) gives \(|\chi_N(i)|\le A\). The total variation of \(\rho_N\) on any fixed compact interval is therefore uniformly bounded by \(A\) times its length plus an \(O(N^{-1})\) endpoint error. Compact-interval weak compactness and a diagonal argument give vague relative sequential compactness.

If \(\rho_N\to\rho\) vaguely along a subsequence, then for every continuous compactly supported \(g\),

\[
\left|\int g\,d\rho\right|
\le A\lim_N\frac1N\sum_i|g(i/N)|
=A\int|g(x)|\,dx.
\tag{18}
\]

Hence \(\rho=a(x)\,dx\) with \(|a|\le A\). For every real smooth compactly supported \(f\), combine (3), (15), and the Riemann-sum limit to obtain

\[
\frac c2\int f^2
\le \int a f^2
\le A\int f^2.
\tag{19}
\]

Density of smooth compactly supported functions in local \(L^2\), together with the already bounded density, implies \(c/2\le a\le A\) almost everywhere. This proves (7) without asserting positivity of any finite-\(N\) row sum.

Vague convergence here also passes integrals of every Schwartz function. Indeed, if \(|g(x)|\le D_p(1+|x|)^{-p}\) with \(p>1\), then for \(R\ge1\) the lattice tails satisfy

\[
\sup_{N\ge1}\frac1N\sum_{|i/N|>R}|g(i/N)|
\le\frac{2D_p}{p-1}R^{1-p}.
\tag{20}
\]

The same tail control applies to the bounded limiting density. Cut off \(g\) on a compact interval, use vague convergence there, and then send the cutoff to infinity. In particular \(\int fg\,d\rho_N\to\int a fg\) for Schwartz \(f,g\).

## Tightness and Gaussian identification

Use the real normalized Hermite functions \(e_n\), \(n\ge0\), and define

\[
\|T\|_{\mathcal H_{-s}}^2
=\sum_{n\ge0}(n+1)^{-2s}|T(e_n)|^2.
\tag{21}
\]

As established in the earlier distribution note, \(\mathcal H_{-2}\) embeds compactly into \(\mathcal H_{-3}\), and \(\mathcal H_{-3}\) embeds continuously into the strong dual \(\mathcal S'\). These facts concern the deterministic Hermite scale and do not depend on the baseline model.

Since \(\|e_n\|_2=1\) and \(\|e_n'\|_2^2=n+1/2\), (3) and (11) imply

\[
\mathbb E_{\mu_N}|\mathsf Z_N(e_n)|^2
\le2A\bigl(1+N^{-2}(n+1/2)\bigr)
\le3A(n+1).
\]

Tonelli therefore gives

\[
\boxed{
\sup_N\mathbb E_{\mu_N}
\|\mathsf Z_N\|_{\mathcal H_{-2}}^2
\le3A\zeta(3).
}
\tag{22}
\]

The Hermite coefficient sequence consequently belongs to \(\mathcal H_{-2}\) almost surely, and agrees with the originally defined tempered distribution: Hermite partial sums of each Schwartz test converge in the Schwartz topology. Coordinate measurability gives a Borel random variable in the separable Hilbert space. Markov's inequality and the compact embedding prove tightness in \(\mathcal H_{-3}\).

Suppose now that \(\rho_N\to a\,dx\) vaguely. For any fixed real Schwartz \(f\), its weights satisfy

\[
\sup_N\|d_{N,f}\|_2<\infty,\qquad
\|d_{N,f}\|_\infty\le N^{-1/2}\|f\|_\infty\to0.
\]

Equations (15) and (20) identify their variance limit as \(\int a f^2\). The accepted diffuse-score theorem gives the corresponding scalar Gaussian limit. Apply this statement to every linear combination of a finite family of tests to obtain their joint Gaussian law with covariance (9).

For precision, the Gaussian distribution with this covariance can be constructed from an isonormal Gaussian process \(\mathsf W\) over \(L^2(\mathbb R)\) by setting \(\mathsf W_a(f)=\mathsf W(\sqrt a\,f)\). This is an \(L^2\) isonormal construction, not multiplication of a pathwise distribution by an arbitrary measurable function. Its Hermite coordinate variances are at most \(A\), so

\[
\mathbb E\|\mathsf W_a\|_{\mathcal H_{-2}}^2
\le A\zeta(4)<\infty.
\]

Tightness and the finite Hermite-coordinate laws identify every subsequential Hilbert-space limit with \(\mathsf W_a\), because those coordinates generate its Borel sigma-field. This proves (8). The coefficients are generally correlated in the Hermite basis when \(a\) is nonconstant; white noise here means the covariance (9), including independence of Gaussian evaluations with disjoint test supports.

## Moment passage

The weighted concentration theorem also gives all-order bounds uniformly in \(N\), without using the folded stationary moment theorem. Retain its constants

\[
B=\max\{1,2K_{\rm IR}\},\qquad
q^2=\sum_{n\in\mathbb Z}(1+|n|)^{-2}.
\]

For any real \(\ell^2\) score \(X_d\), that theorem has \(H(d)\le2Bq\|d\|_2\), \(r(d)\le H(d)\), and

\[
\log\mu(e^{\lambda X_d})
\le\frac{H(d)^2\lambda^2}{4(1-|\lambda|r(d))}.
\]

Taking \(\lambda=\pm[2H(d)]^{-1}\) gives
\(\mu(e^{|X_d|/[2H(d)]})\le2e^{1/8}\). The zero-score case is interpreted separately. Thus, for every integer \(m\ge1\),

\[
\mu|X_d|^{2m}\le K_m\|d\|_2^{2m},
\qquad
K_m=2e^{1/8}(2m)!(4Bq)^{2m}.
\tag{23}
\]

Minkowski applied to finite sums of squared Hermite coefficients, followed by monotone convergence, yields

\[
\boxed{
\sup_N\mathbb E_{\mu_N}
\|\mathsf Z_N\|_{\mathcal H_{-2}}^{2m}
\le K_m[3\zeta(3)]^m.
}
\tag{24}
\]

This gives uniform integrability of every finite product of Schwartz evaluations. Their joint Gaussian law therefore passes all mixed moments, proving (10). It also gives convergence of every finite positive moment of the \(\mathcal H_{-3}\) norm along the subsequences in (8).

For the stronger joint Laplace statement, apply the diffuse-score exponential bound to each member of a finite test family. Hölder gives uniform exponential integrability of the sum of their absolute evaluations at every fixed exponential parameter. Joint weak convergence then passes each complex exponential, and these same bounds give local equicontinuity and uniform convergence on compact complex parameter sets. This also passes all exponentially weighted mixed polynomial moments.

## Necessity and scope

If the full sequence of field laws converges in \(\mathcal S'\), take any subsequence of its susceptibility measures. Relative compactness gives a further vague subsequence, and (8) identifies its field limit as \(\mathsf W_a\). The assumed full field limit therefore identifies the same Gaussian law for every possible susceptibility limit.

The law determines \(\int a f^2\) for every real compactly supported smooth \(f\); polarization determines \(\int a fg\), and taking one factor equal to one on the support of the other determines the measure. Thus two distinct susceptibility limits cannot give the same law. Relative compactness and uniqueness of the vague cluster point prove full vague convergence of \(\rho_N\). This proves the stated equivalence.

The intensity is deterministic because the baseline array is deterministic. No quenched or annealed random-background mixture is claimed. The conclusion permits a nonconstant intensity when it occurs as a susceptibility limit; it does not construct backgrounds realizing all bounded positive functions. No conclusion about Gaussianity of the original three-dimensional bulk spin field, a continuum displacement field, or a transfer-state overlap follows.

## Review

The note takes the row covariance comparison, coercivity, canonical-state construction, and weighted diffuse-score/concentration theorem as inputs. Their independent reviews remain attached to their respective source notes. The [independent actual-file review](inhomogeneous-row-limit-review.md) passed all (1)–(24), including the localization constant, signed-measure positivity, distribution classification, mixed and Hilbert norm moments, and joint complex Laplace convergence. A second independent full-file read also passed; its sole prose clarification specifies that it is the Hermite partial sums of each Schwartz test that converge in the Schwartz topology.
