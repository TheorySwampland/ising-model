# Continuous line response and a renormalized infinite insertion

Research date: 2026-10-08. This note strengthens the [line-coupling equivalence theorem](line-coupling-equivalence.md). In arbitrary critically dominated signed backgrounds, the row-energy covariance operator has a uniform logarithmic Lipschitz modulus in the row couplings. Square-summable changes have an actual centered exponential density, with a uniform quadratic approximation. Infinitesimal-amplitude, bounded-square-mass changes consequently have Gaussian likelihood limits without assuming stationarity, allocation association, or a central limit theorem in the starting state.

The subsequent [signed third-response theorem](signed-spatial-third-response.md) improves the covariance modulus to a Lipschitz bound, so the information remainders below are now \(O(\|d\|_2^2\|d\|_\infty)\). Its later addendum proves the actual softened pressure is \(C^{3,1/11}\). The [weighted propagation theorem](weighted-line-response.md) further gives Gaussian score limits in every diffuse direction, complete real Laplace and likelihood-power limits, and moderate deviations. The original estimates and density construction below remain valid.

These are response statements for the complete lattice Gibbs law. They do not assert Gaussianity of the three-dimensional bulk spin field or identify a physical-plane or Perron overlap.

## Row and constants

Use the disjoint transverse bonds

\[
e_j=\{x_j,y_j\},\quad x_j=(0,0,j),\quad y_j=(1,0,j),
\qquad E_j=\sigma_{e_j},\qquad j\in\mathbb Z.
\tag{1}
\]

Fix all other couplings arbitrarily in \([-\beta_c,\beta_c]\). A row profile \(k=(k_j)\) also takes values in this interval. Let \(\mu_k\) be the unique canonical zero-field Gibbs state, and write

\[
m_j(k)=\mu_k(E_j),\qquad
C(k)_{ij}=\operatorname{Cov}_{\mu_k}(E_i,E_j).
\tag{2}
\]

Enlarge the standing infrared constant to \(K=\max\{1,K_{\rm IR}\}\), and put

\[
A=1+\frac{2\pi^2}{3}K^2,
\quad c=\operatorname{sech}^2(6\beta_c),
\quad B=8K^2\coth\beta_c.
\tag{3}
\]

The [energy comparison](signed-energy-product.md) and the conditional finite-energy lower bound in [line-coupling equivalence](line-coupling-equivalence.md#uniform-quadratic-response) give bounded positive operators on \(\ell^2(\mathbb Z)\):

\[
\frac c2 I\le C(k)\le AI,
\qquad
|C(k)_{ij}|\le\frac{2K^2}{|i-j|^2}\quad(i\ne j).
\tag{4}
\]

No sign is imposed on the off-diagonal entries in an arbitrary signed background.

For \(\delta>0\), define the increasing modulus

\[
\omega(\delta)=\min\left\{
2A,\;
\delta\left[2A+8K^2+8B\left(1+\log(1+\delta^{-1})\right)\right]
\right\},\qquad \omega(0)=0.
\tag{5}
\]

In particular \(\omega(\delta)=O(\delta\log(e/\delta))\) as \(\delta\downarrow0\).

## Covariance operator theorem

**Theorem.** For any two admissible row profiles, including differences with infinite support,

\[
\boxed{\quad
\|C(k')-C(k)\|_{\ell^2\to\ell^2}
\le\omega(\|k'-k\|_\infty).
\quad}
\tag{6}
\]

Their inverse covariance operators therefore satisfy

\[
\|C(k')^{-1}-C(k)^{-1}\|
\le\frac4{c^2}\omega(\|k'-k\|_\infty).
\tag{7}
\]

The modulus does not require the profiles to be stationary, positive, or square summable. The backgrounds away from the selected row must be the same.

**Third-response estimate.** The fixed-order [clock response theorem](clock-response-comparison.md#higher-connected-response), applied at order one, gives

\[
|\operatorname{cum}_{\mu_k}(E_i,E_j,E_l)|
\le4\coth\beta_c
\bigl[G_c(x_i,x_j)G_c(y_i,y_j)
+G_c(x_i,y_j)G_c(y_i,x_j)\bigr].
\]

The cumulant is symmetric in the three energy observables. Select the two whose longitudinal separation is largest, and use the infrared estimate, including the trivial diagonal bound. Then

\[
\boxed{\quad
|\operatorname{cum}_{\mu_k}(E_i,E_j,E_l)|
\le\frac{B}{[1\vee\operatorname{diam}\{i,j,l\}]^2}.
\quad}
\tag{8}
\]

Repeated indices are permitted. This bound uses only the established signed higher-response inequality; it does not presume the stronger cyclic spatial bound available for a positive background.

**Finite profile difference.** Suppose \(d=k'-k\) has finite support and put \(\delta=\|d\|_\infty\). Along the actual admissible path \(k+td\), differentiation of a bounded local tilt gives

\[
C(k')_{ij}-C(k)_{ij}
=\int_0^1\sum_l d_l
\operatorname{cum}_{\mu_{k+td}}(E_i,E_j,E_l)\,dt.
\tag{9}
\]

For \(n=|i-j|\ge1\), the exact geometric sum is bounded by

\[
\sum_{l\in\mathbb Z}
\frac1{[\operatorname{diam}\{i,j,l\}]^2}
=\frac{n+1}{n^2}+2\sum_{r>n}\frac1{r^2}
\le\frac4n.
\tag{10}
\]

Together with the two separate covariance bounds in (4), this proves

\[
|C(k')_{ij}-C(k)_{ij}|
\le\min\left\{\frac{4B\delta}{n},\frac{4K^2}{n^2}\right\}.
\tag{11}
\]

For the diagonal, differentiating the mean and summing the absolute covariance row gives \(|m_i(k')-m_i(k)|\le A\delta\). Since \(C(k)_{ii}=1-m_i(k)^2\),

\[
|C(k')_{ii}-C(k)_{ii}|\le2A\delta.
\tag{12}
\]

Choose \(M=\lceil\delta^{-1}\rceil\). Summing (11) over both directions up to \(M\), then its inverse-square bound beyond \(M\), gives the absolute row-sum estimate

\[
\sup_i\sum_j|C(k')_{ij}-C(k)_{ij}|
\le2A\delta+8B\delta\sum_{n=1}^M\frac1n
+8K^2\sum_{n>M}\frac1{n^2}
\le\delta[2A+8K^2+8B(1+\log(1+\delta^{-1}))].
\tag{13}
\]

Schur's bound and the trivial operator bound \(2A\) prove (6). Equation (7) follows from the inverse identity and (4).

**Infinite profile difference.** Truncate \(d\) to finite intervals. Every interpolating field remains admissible. The truncated final fields converge locally to \(k'\), so uniqueness passes each fixed covariance to its canonical limit. The entrywise bounds (11)–(12) therefore hold in the limit. Their summable row envelope proves (13) and the operator bound directly. No operator-norm convergence is inferred merely from local convergence.

## Mean response in the equivalence class

Suppose \(d\in\ell^2\) and \(k+d\) is admissible. Then the mean difference is an \(\ell^2\) vector and obeys the exact norm-convergent integral

\[
\boxed{\quad
m(k+d)-m(k)=\int_0^1 C(k+td)d\,dt.
\quad}
\tag{14}
\]

For finite \(d\), each coordinate follows by the local tilt derivative; the right side is an \(\ell^2\) vector by (4). For infinite \(d\), its truncations converge in \(\ell^2\), and the corresponding covariance operators converge uniformly along the path by (6), since the sup norm of the discarded tail tends to zero. The right sides therefore converge in \(\ell^2\). Local convergence of the canonical states identifies every coordinate of the limit, proving (14).

Consequently,

\[
\|m(k+d)-m(k)\|_2\le A\|d\|_2,
\qquad
\langle d,m(k+d)-m(k)\rangle\ge\frac c2\|d\|_2^2,
\tag{15}
\]

and the linear-response error has the uniform bound

\[
\boxed{\quad
\|m(k+d)-m(k)-C(k)d\|_2
\le\omega(\|d\|_\infty)\|d\|_2.
\quad}
\tag{16}
\]

This is relative Fréchet differentiability on the admissible coupling set, with derivative \(C(k)\). It asserts expansions along admissible increments; it does not create an open neighborhood beyond the critical coupling boundary.

## Centered infinite insertion

For \(d\in\ell^2\), the random variable

\[
X_d=\lim_{n\to\infty}
\sum_{|j|\le n}d_j[E_j-m_j(k)]
\quad\text{in }L^2(\mu_k)
\tag{17}
\]

exists by (4). If \(k+d\) is admissible, then

\[
\boxed{\quad
\Psi_k(d):=\log\mu_k(e^{X_d})<\infty,
\qquad
\frac{d\mu_{k+d}}{d\mu_k}
=e^{X_d-\Psi_k(d)}.
\quad}
\tag{18}
\]

This constructs a centered exponential insertion; it is not an unrenormalized infinite product of bond weights.

To prove (18), let \(d^{(n)}\) be finite truncations and \(c_n=\log\mu_k(e^{X_{d^{(n)}}})\). Finite response gives \(0\le c_n\le A\|d^{(n)}\|_2^2/2\). For two truncations, put \(h=d^{(n)}-d^{(m)}\). The centered log moment of the additional finite tilt, now in \(\mu_{k+d^{(m)}}\), has a remainder at most \(A\|h\|_2^2/2\). Its mean is
\(\langle h,m(k+d^{(m)})-m(k)\rangle\), bounded by \(A\|h\|_2\|d^{(m)}\|_2\) using (15). Hence

\[
|c_n-c_m|
\le A\|h\|_2\|d^{(m)}\|_2+\frac A2\|h\|_2^2\longrightarrow0.
\tag{19}
\]

The [equivalence theorem](line-coupling-equivalence.md#infinite-square-summable-change) gives \(L^1(\mu_k)\) convergence of the normalized finite densities to the actual canonical density. On the other hand, (17) and (19) make these densities converge in probability to \(e^{X_d-\lim c_n}\). The limits agree, and the density integrates to one. This proves (18), including \(\Psi_k(d)=\lim c_n\). It also shows directly that the density is strictly positive almost surely.

Passing the finite second-derivative identity through (6) yields

\[
\Psi_k(d)=\int_0^1(1-t)\langle d,C(k+td)d\rangle\,dt.
\tag{20}
\]

Let \(V_k(d)=\langle d,C(k)d\rangle\), \(S=\|d\|_2^2\), and \(\varepsilon=\|d\|_\infty\). Equations (6) and (20) give

\[
\boxed{\quad
\left|\Psi_k(d)-\tfrac12V_k(d)\right|
\le\tfrac12S\omega(\varepsilon).
\quad}
\tag{21}
\]

The exact forward and reverse entropies are

\[
D(\mu_k\Vert\mu_{k+d})=\Psi_k(d),
\qquad
D(\mu_{k+d}\Vert\mu_k)
=\langle d,m(k+d)-m(k)\rangle-\Psi_k(d).
\tag{22}
\]

For the identity involving expectation under \(\mu_{k+d}\), the truncated scores also converge in \(L^2(\mu_{k+d})\): their centered variances are bounded by (4), and their mean differences converge by (14). Mutual absolute continuity identifies this limit with (17). Both entropy integrals are therefore legitimate. In the displayed order in (22), their values are the integrals of \(\langle d,C(k+td)d\rangle\) with weights \(1-t\) and \(t\), respectively.

Each entropy differs from \(V_k(d)/2\) by at most \(S\omega(\varepsilon)/2\). Likewise the exact midpoint formula and its triangular integration weight give

\[
\boxed{\quad
\left|-\log\mathcal A(\mu_k,\mu_{k+d})
-\tfrac18V_k(d)\right|
\le\tfrac18S\omega(\varepsilon).
\quad}
\tag{23}
\]

The midpoint identity is
\(-\log\mathcal A=\frac12\Psi_k(d)-\Psi_k(d/2)\).
The integration weight is \(\frac12\min(t,1-t)\), whose integral is \(1/8\). This proves the error constant in (23) without subtracting two separate remainder bounds.

## Gaussian likelihood limit

Consider any sequence of admissible backgrounds \(k^{(N)}\) and increments \(d^{(N)}\in\ell^2\), with common couplings off their respective selected row within each comparison. Suppose

\[
\sup_N\|d^{(N)}\|_2<\infty,
\qquad
\|d^{(N)}\|_\infty\longrightarrow0,
\qquad
V_{k^{(N)}}(d^{(N)})\longrightarrow v\in[0,\infty).
\tag{24}
\]

The baseline configurations need not be stationary. Let \(X_N\) be their centered scores (17). Uniformly for \(0\le t\le1\), the path \(k^{(N)}+td^{(N)}\) is admissible, and (21) gives

\[
\log\mu_{k^{(N)}}(e^{tX_N})
\longrightarrow\frac12t^2v.
\tag{25}
\]

This one-sided Laplace interval suffices to prove

\[
X_N\ \Longrightarrow\ \mathcal N(0,v),
\qquad
\log\frac{d\mu_{k^{(N)}+d^{(N)}}}{d\mu_{k^{(N)}}}
\ \Longrightarrow\ \mathcal N(-v/2,v)
\quad\text{under the baseline law}.
\tag{26}
\]

Indeed \(\mathbb E X_N^2=V_{k^{(N)}}(d^{(N)})\) gives tightness. For every \(t\in(0,1)\), the exponential moments in (25) are uniformly integrable by using any larger parameter in \((t,1]\). Every weak subsequential limit therefore has Laplace transform \(e^{vt^2/2}\) on that interval. Exponentially tilting at one interior parameter gives a moment generating function on a neighborhood of zero, which uniquely identifies the tilted Gaussian law and hence the original Gaussian law. No negative-parameter admissibility is assumed.

The likelihoods themselves converge to \(e^{\sqrt v Z-v/2}\). They have mean one, as does the limit, so they are uniformly integrable. Consequently

\[
\boxed{\quad
\operatorname{TV}(\mu_{k^{(N)}+d^{(N)}},\mu_{k^{(N)}})
\longrightarrow2\Phi(\sqrt v/2)-1,
\qquad
\mathcal A\longrightarrow e^{-v/8},
\quad}
\tag{27}
\]

and both relative entropies tend to \(v/2\), directly by (21)–(22). Here \(\Phi\) is the standard normal distribution function. Under the alternative law the log likelihood converges to \(\mathcal N(v/2,v)\), by the same uniform-integrable likelihood weighting. For \(v=0\), use the degenerate Gaussian convention.

The argument above gives the weak likelihood law and the displayed information limits. The subsequent [uniform signed-row score bound](signed-spatial-third-response.md#uniform-score-moment) upgrades these score and log-likelihood limits to every polynomial moment, under both initial and admissible alternative laws. The later [weighted line response](weighted-line-response.md#likelihood-and-rényi-limit) also proves convergence of every real likelihood power and both orientations of every finite positive-order Rényi divergence. Its score Gaussian theorem no longer requires the perturbation direction to be admissible. The separate homogeneous softened-seam fluctuation theorem retains its own uniform all-moment and compact-Laplace conclusions.

## Softened pressure consequence

For the homogeneous softened seam, changing the amplitude from \(s\) to \(t\) changes each row coupling by \(2\beta_c(t-s)\). The entrywise row-sum proof of (13), rather than operator convergence alone, bounds the susceptibility difference. The [proved pressure identity](softened-pressure-regularity.md) therefore yields

\[
|\chi(t)-\chi(s)|\le\omega(2\beta_c|t-s|),
\qquad
|p''(t)-p''(s)|
\le4\beta_c^2\omega(2\beta_c|t-s|).
\tag{28}
\]

In particular the actual pressure has a uniform Taylor remainder

\[
p(t+h)=p(t)+hp'(t)+\tfrac12h^2p''(t)
+O\!\left(|h|^3\log(e/|h|)\right),
\qquad t,t+h\in[0,1].
\tag{29}
\]

This argument improves the modulus of second-order regularity. The later signed third-response theorem supplies a third derivative by a different, absolutely summable spatial estimate. Analyticity, the second inverse-gap bound, and positive entire-line overlap remain unproved.

## Review

The [independent actual-file review](../msg/line-response-continuity-review.md) passed all (1)–(29), including the operator modulus, infinite exponential insertion, entropy and affinity constants, one-sided Laplace uniqueness, Gaussian likelihood limit, and pressure consequence. The research lead reconstructed these steps and corrected the entropy prose to name the relevant law explicitly. The earlier normalized response, uniqueness, and line-equivalence theorems are used as established inputs and are not reaudited here.
