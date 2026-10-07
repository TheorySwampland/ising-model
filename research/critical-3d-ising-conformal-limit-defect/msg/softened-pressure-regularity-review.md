# Softened pressure regularity review

Research date: 2026-10-08. Independent audit of the pressure strengthening obtained by applying the [signed energy product bound](../work/signed-energy-product.md) to the softened seam of [line-shift.md](../work/line-shift.md). Final reading of the canonical [softened-pressure-regularity.md](../work/softened-pressure-regularity.md), equations (1)–(29), passes. This review checks the new limiting argument and the completed presentation; it does not rerun earlier algebraic checks or assert a continuum displacement interpretation.

## Setup

Write \(\beta=\beta_c\), let \(\kappa_t(e(k))=\beta(2t-1)\) on every seam edge \(e(k)=\{(1,0,k),(1,1,k)\}\), and keep all other couplings fixed as in the straight twist. Let \(\mu_t\) denote the unique full-lattice Gibbs state, and \(\mu_{t,W}\) the stationary state on a symmetric transverse strip with free transverse boundary. Put

\[
X(k)=\sigma_{(1,0,k)}\sigma_{(1,1,k)},\qquad
C_{t,W}(n)=\operatorname{Cov}_{\mu_{t,W}}(X(0),X(n)),
\]

and use \(C_t\) for the full-lattice covariance. The existing finite-width transfer calculation gives

\[
p_W'(t)=2\beta\mu_{t,W}(X(0)),\qquad
p_W''(t)=4\beta^2\chi_W(t),\qquad
\chi_W(t)=C_{t,W}(0)+2\sum_{n\ge1}C_{t,W}(n).
\tag{1}
\]

The normalized transfer matrix is positive definite and self-adjoint. Its centered covariance spectral measure is positive and supported in \([0,1]\), so \(C_{t,W}(n)\ge0\) for \(n\ge0\). This positivity uses the unchanged positive longitudinal couplings; it is not a ferromagnetic correlation inequality for the signed state.

## Uniform summability

Apply the signed energy product comparison on finite free cylinders, and then let their longitudinal ends recede at fixed width. The finite positive comparison propagators are bounded by the full critical propagator through ferromagnetic domain monotonicity. This order of limits gives the estimate for the stationary strip state without introducing periodic comparison bonds. For every width, every \(t\in[0,1]\), and every \(n\ne0\),

\[
0\le C_{t,W}(n)
\le G_c(0,0,n)^2+G_c(0,1,n)^2
\le\frac{2K_{\rm IR}^2}{n^2}.
\tag{2}
\]

The same estimate holds after the width limit. The diagonal satisfies \(C_{t,W}(0)\le1\). Conditioning one endpoint spin of \(X(0)\) on all remaining spins bounds its conditional field in magnitude by \(6\beta\). Consequently

\[
|\mu_{t,W}(X(0))|\le\tanh(6\beta),\qquad
C_{t,W}(0)\ge c_\beta:=\operatorname{sech}^2(6\beta).
\tag{3}
\]

Thus, with

\[
M_\beta:=1+\frac{2\pi^2}{3}K_{\rm IR}^2,
\]

the susceptibilities obey

\[
c_\beta\le\chi_W(t),\chi(t)\le M_\beta,
\qquad
2\sum_{n>M}C_{t,W}(n),\;2\sum_{n>M}C_t(n)
\le\frac{4K_{\rm IR}^2}{M}\quad(M\ge1).
\tag{4}
\]

The coefficient in \(M_\beta\) is \(2\pi^2/3\): there are two directions along the line and the off-diagonal comparison coefficient is two.

## Joint local limit

Suppose \(t_j\to t\in[0,1]\) and \(W_j\) exhausts the transverse lattice. Extend \(\mu_{t_j,W_j}\) arbitrarily outside its strip, and take a local weak subsequential limit \(\nu\). For each fixed finite set \(U\), the strip eventually contains \(U\cup\partial U\). Its conditional kernel on \(U\) is then the full nearest-neighbor kernel with couplings \(\kappa_{t_j}\).

Only finitely many couplings and exterior spins enter this kernel. Since the couplings converge on those edges and their magnitudes remain at most \(\beta_c\), the kernels converge uniformly over their finitely many boundary configurations to the kernel for \(\kappa_t\). The finite-volume DLR identity therefore passes to \(\nu\), including after multiplication by any local exterior observable. Hence \(\nu\) is Gibbs for \(\kappa_t\). The established critical signed-state uniqueness identifies it with \(\mu_t\).

Every subsequential limit is the same, proving

\[
\mu_{t_j,W_j}\longrightarrow\mu_t\quad\text{locally}.
\tag{5}
\]

The same argument without changing the domain proves \(\mu_{t_j}\to\mu_t\). In particular \(t\mapsto C_t(n)\) is continuous for each fixed \(n\). Compactness of \([0,1]\) now upgrades the strip convergence to

\[
\sup_{0\le t\le1}|C_{t,W_j}(n)-C_t(n)|\longrightarrow0
\quad\text{for each fixed }n.
\tag{6}
\]

Indeed, failure of (6) would produce parameters \(t_j\) with a convergent subsequence and contradict (5) together with continuity of the full-lattice covariance. This is the required justification for uniformity in the interpolation parameter; pointwise uniqueness by itself is not being exchanged with a supremum.

## Pressure passage

Finite partial sums in the susceptibility are continuous in \(t\). The uniform tail in (4), followed by (6) on a fixed partial sum, proves

\[
\sup_{0\le t\le1}|\chi_{W_j}(t)-\chi(t)|\longrightarrow0,
\qquad \chi\in C([0,1]).
\tag{7}
\]

There is no susceptibility mass left to concentrate in \(t\) or to escape to long longitudinal distances. Both were possible under the earlier integrated estimate alone.

The existing pressure construction identifies \(p_W\to p\) and \(p_W'\to p'\) uniformly, where \(p\) is the actual finite-segment pressure. To pass the second derivative, use the finite-width integral identity rather than interchange formal derivatives of an infinite-volume partition function:

\[
p_W'(t)-p_W'(0)=4\beta^2\int_0^t\chi_W(s)\,ds.
\]

Uniform convergence yields

\[
p'(t)-p'(0)=4\beta^2\int_0^t\chi(s)\,ds,
\qquad
p\in C^2([0,1]),\qquad p''(t)=4\beta^2\chi(t).
\tag{8}
\]

Here \(C^2([0,1])\) means a continuous second derivative in the interior with the corresponding continuous one-sided derivatives at both endpoints. For example,

\[
p''(0)=\lim_{h\downarrow0}\frac{p'(h)-p'(0)}h,
\qquad
p''(1)=\lim_{h\downarrow0}\frac{p'(1)-p'(1-h)}h.
\]

This does not claim an actual-pressure continuation to \(t<0\) or \(t>1\), where the dominated-coupling hypothesis would fail.

The reflection and gauge symmetry gives \(p(t)=p(1-t)\), \(p(0)=p(1)=0\), and

\[
p'(0)=-2\beta a_\beta,\qquad p'(1)=2\beta a_\beta.
\]

Integrating (8), or directly passing the exact finite-width sum rule through (7), proves the equality

\[
\boxed{\displaystyle\int_0^1\chi(t)\,dt=\frac{a_\beta}{\beta}.}
\tag{9}
\]

The curvature bounds and zero endpoint values give the two-sided pressure estimate

\[
-2\beta^2M_\beta t(1-t)
\le p(t)
\le-2\beta^2c_\beta t(1-t).
\tag{10}
\]

Both signs in (10) have been checked by subtracting the quadratic with the corresponding constant second derivative. In particular \(p\) is strictly convex and has its unique minimum at \(1/2\).

## Optional quantitative width estimate

For the symmetric exhaustion \(W_r\) of the line-shift note, the common-mixture estimate supplies a direct quantitative version of (6). Use the union of radius-\(r\) neighborhoods of the probe endpoints. Every such endpoint has critical plus magnetization at most \(m_c(r)\), and the union remains inside the strip together with its boundary. The raw four-spin moment differs by at most \(8m_c(r)\), and each two-spin mean differs by at most \(4m_c(r)\). Consequently

\[
\sup_{t,n\ge1}|C_{t,W_r}(n)-C_t(n)|\le16m_c(r),\qquad
\sup_t|C_{t,W_r}(0)-C_t(0)|\le8m_c(r).
\tag{11}
\]

The longitudinal stationarity of each compared state permits the product of the means to be treated as a square; the same constant also follows by bounding its two factors separately. Because both susceptibility tails are nonnegative, their difference in absolute value is at most the larger tail. Therefore (4) and (11) imply

\[
\sup_t|\chi_{W_r}(t)-\chi(t)|
\le(8+32M)m_c(r)+\frac{4K_{\rm IR}^2}{M},\qquad M\ge1.
\tag{12}
\]

Taking \(M\) proportional to \(m_c(r)^{-1/2}\) yields \(O(\sqrt{m_c(r)})\) convergence. No decay exponent for \(m_c\) is needed for the qualitative theorem. This estimate is supplementary; the compactness proof already establishes (7).

## Actual finite-segment pressure

Let

\[
F_N(t)=\mu_0\!\left(e^{2\beta t\sum_{k=1}^NX(k)}\right),\qquad
f_N(t)=\frac1N\log F_N(t),\qquad
\frac{d\nu_{t,N}}{d\mu_0}
=\frac{e^{2\beta t\sum_{k=1}^NX(k)}}{F_N(t)}.
\]

The finite-deformation theorem identifies \(\nu_{t,N}\) with the canonical Gibbs law whose seam coupling is softened only on \(1,\ldots,N\). All these couplings remain in the admissible interval. Differentiating this bounded finite insertion gives

\[
\frac{f_N''(t)}{4\beta^2}
=\frac1N\sum_{i,j=1}^N
\operatorname{Cov}_{\nu_{t,N}}(X(i),X(j)).
\tag{13}
\]

The all-background energy product estimate gives the absolute bound \(2K_{\rm IR}^2/|i-j|^2\) off the diagonal and the bound one on the diagonal. Individual off-diagonal covariances in this inhomogeneous finite-segment state are not asserted to be nonnegative. Consequently

\[
0\le f_N''(t)\le4\beta^2M_\beta,
\]

and the part of (13) with \(|i-j|>M\) has absolute value at most \(4K_{\rm IR}^2/M\), uniformly in \(N,t\). The homogeneous susceptibility has the same tail bound.

For fixed \(M\), retain centers \(i\) at least \(R+M+2\) sites from either segment endpoint. For \(|h|\le M\), a radius-\(R\) neighborhood of the endpoints of \(e(i)\) and \(e(i+h)\) lies inside the softened block. The local conditional kernels of \(\nu_{t,N}\) and of the corresponding translated stationary state \(\mu_t\) agree on that neighborhood. The common-mixture estimate therefore bounds the covariance difference by \(16m_c(R)\), uniformly in \(t,N,i,h\). The diagonal admits the smaller bound \(8m_c(R)\).

This uniform bulk comparison can alternatively be proved without a quantitative modulus: translate a putative sequence of bad bulk probes to the origin, extract \(t_j\to t\), and use local convergence of the couplings and uniqueness as in (5). The softened block endpoints recede in that translated sequence.

There are at most \(2(R+M+2)\) discarded centers. Since any covariance of two \(\{\pm1\}\)-valued observables has magnitude at most one, this gives, for sufficiently large \(N\),

\[
\sup_{0\le t\le1}
\left|\frac{f_N''(t)}{4\beta^2}-\chi(t)\right|
\le\frac{8K_{\rm IR}^2}{M}
+(2M+1)\left[16m_c(R)+\frac{4(R+M+2)}N\right].
\tag{14}
\]

The two tails contribute additively in (14), because the finite-segment tail need not be nonnegative. First take \(N\to\infty\) with \(M,R\) fixed, then \(R\to\infty\), then \(M\to\infty\). This proves uniform convergence of the second derivatives. The exact anchors

\[
f_N(0)=p(0)=0,\qquad
f_N'(0)=2\beta\mu_0(X(0))=p'(0)
\]

then imply convergence of the first derivatives and values by integrating once and twice. Therefore

\[
\boxed{\displaystyle f_N\longrightarrow p\quad\text{in }C^2([0,1]).}
\tag{15}
\]

This is the actual full-lattice finite-segment pressure, not only the auxiliary strip pressure. No Markov property along the full-lattice line, uniform transfer gap, or exchange of the width and segment-length limits is used.

## Entropy and fidelity

For any \(s,t\in[0,1]\), all finite-source laws \(\nu_{s,N}\) and \(\nu_{t,N}\) are mutually absolutely continuous. Their exact relative entropy is

\[
\frac1N D(\nu_{t,N}\Vert\nu_{s,N})
=(t-s)f_N'(t)-f_N(t)+f_N(s).
\]

By (15), its limit, uniformly in \(s,t\), is

\[
d(t\Vert s)=(t-s)p'(t)-p(t)+p(s),
\qquad
2\beta^2c_\beta(t-s)^2
\le d(t\Vert s)\le2\beta^2M_\beta(t-s)^2.
\tag{16}
\]

The reverse rate is \(d(s\Vert t)\). Their sum is \((t-s)[p'(t)-p'(s)]\), bounded between \(4\beta^2c_\beta(t-s)^2\) and \(4\beta^2M_\beta(t-s)^2\). In particular both directed endpoint rates equal \(2\beta a_\beta\).

The full-law Hellinger affinity has the exact expression

\[
\mathcal A(\nu_{s,N},\nu_{t,N})
=\frac{F_N((s+t)/2)}{\sqrt{F_N(s)F_N(t)}}.
\]

Hence its logarithm divided by \(N\) converges uniformly in \(s,t\) to \(-k(s,t)\), where

\[
k(s,t)=\frac{p(s)+p(t)}2-p\!\left(\frac{s+t}2\right),
\qquad
\frac{\beta^2c_\beta}{2}(t-s)^2
\le k(s,t)\le\frac{\beta^2M_\beta}{2}(t-s)^2.
\tag{17}
\]

For distinct fixed amplitudes, the affinity decays exponentially and total variation tends to one, since \(1-\|\nu_{s,N}-\nu_{t,N}\|_{\rm TV}\le\mathcal A(\nu_{s,N},\nu_{t,N})\). At \(s=0,t=1\), the affinity exponent is \(k(0,1)=-p(1/2)>0\).

More generally, the Chernoff coefficient with parameter \(\lambda\in[0,1]\) equals

\[
\int(d\nu_{s,N})^{1-\lambda}(d\nu_{t,N})^\lambda
=\frac{F_N((1-\lambda)s+\lambda t)}
{F_N(s)^{1-\lambda}F_N(t)^\lambda}.
\tag{18}
\]

Uniform pressure convergence permits optimization in \(\lambda\). The Chernoff information rate is the maximum of

\[
(1-\lambda)p(s)+\lambda p(t)-p((1-\lambda)s+\lambda t).
\]

For \(s\ne t\), strict convexity gives a unique interior maximizing parameter, characterized by the derivative of \(p\) equaling the secant slope between \(s\) and \(t\). The maximizing parameter is \(1/2\) for the symmetric pair \(t=1-s\); that value is not asserted for a general pair. In particular the endpoint Chernoff information rate is \(-p(1/2)\).

Equations (16)–(18) concern full finite-source Gibbs laws. They do not determine the translated Perron-vector overlap from the segment-shift transfer representation, and they do not identify affinities or entropy rates of complete-plane marginals. No infinite-line Radon–Nikodym derivative is asserted. Also, with the segment written as \(1,\ldots,N\), the left endpoint stays fixed: the bulk comparison does not assert \(\nu_{t,N}\to\mu_t\) locally at the fixed origin. An independent endpoint-and-fidelity check reached the same distinction.

## Final canonical check

The final [canonical note](../work/softened-pressure-regularity.md) has been checked in full, including its regularity theorem, both \(C^2\) limits, the uniform fluctuation summary, full-law entropy and affinity rates, global mutual singularity, and fidelity limitation. All of its equations (1)–(29) pass without a mathematical correction.

### Fluctuation summary

Canonical equations (18)–(22) agree with the complete [uniform fluctuation proof](softened-energy-fluctuation.md), whose 29 equations were independently checked in this audit. The direct physical fold through \(y=1/2\) puts all signs in the modular rung field, so the selected energy variables are associated and their laws increase with the softened coupling. The identity \(X_k+Y_k=2V_x(k)/v\) gives the required physical-energy convex-order comparison at the first endpoint; the reflection and gauge map gives the second endpoint for both signs of the Laplace parameter.

The uniform block comparison constants, determinant norm constants, and both signs of the endpoint stochastic-order argument check. In the independent-block power comparison, using \(b=e^{-q}\) ensures \(|b|\le1\) for every \(q\ge0\); no hidden smallness restriction on \(q\) is needed. The author incorporated that clarification. The resulting exponential envelope proves uniform integrability of every fixed power and of compact families of real Laplace transforms, including parameters approaching either endpoint at an arbitrary rate. The harmonic-number symbol used in that envelope is only notation and does not change a constant.

### Global singularity

For each fixed \(t\), write \(A_N=N^{-1}\sum_{k=1}^N X_k\). Stationarity and the covariance sum give

\[
\operatorname{Var}_{\mu_t}(A_N)\le\frac{\chi_*}{N}.
\]

For each \(\varepsilon>0\), the probabilities \(\mu_t(|A_{2^j}-m(t)|>\varepsilon)\) have finite sum. Borel–Cantelli, applied to a countable sequence of positive \(\varepsilon\), gives \(A_{2^j}\to m(t)\) almost surely. The event of this limiting mean is measurable in the full spin configuration. Since \(m'(t)=2\beta\chi(t)>0\), distinct parameters have distinct limits and disjoint events of probability one. This proves \(\mu_s\perp\mu_t\) for each pair \(s\ne t\).

No ergodic theorem, independence, or event asserted simultaneously for uncountably many parameters is needed. These events use energies at indefinitely many longitudinal sites. The conclusion therefore does not establish singularity of a fixed physical-slice marginal, nor determine overlap of transfer Perron vectors.

### Fidelity normalization

Canonical equation (29) uses the normalized Perron vector of the physical symmetric transfer matrix

\[
T_t=D_t^{1/2}BD_t^{1/2},\qquad
P_t=T_t/\Lambda_t,\qquad \|\psi_t\|=1.
\]

Since \(D_t'=2\beta XD_t\), one has \(T_t'=\beta(XT_t+T_tX)\), and \(\Lambda_t'/\Lambda_t=2\beta m_t\). Put \(f_t=(X-m_t)\psi_t\). Differentiation of the normalized eigenvector equation gives

\[
(I-P_t)\partial_t\psi_t
=\beta(I+P_t)f_t,\qquad
\langle\psi_t,\partial_t\psi_t\rangle=0.
\]

The reduced inverse on \(\psi_t^\perp\) and the spectral measure of \(f_t\) therefore yield exactly

\[
\|\partial_t\psi_t\|^2
=\beta^2\int\left(\frac{1+\lambda}{1-\lambda}\right)^2
d\rho_t(\lambda).
\]

Thus the coefficient \(\beta^2\), centering, and square in canonical (29) are correct. The inverse-square covariance estimate gives uniform inverse-gap moments of every order strictly less than two. It does not imply the second inverse-gap moment needed here: for instance, the abstract positive spectral measure with density proportional to \(1-\lambda\) has moments proportional to \([(n+1)(n+2)]^{-1}\), finite first inverse-gap moment, and divergent second inverse-gap moment. This is a check of the logical limitation, not a claim that the actual model has that measure.

## Verdict

The uniform susceptibility bound, joint local limit, uniform width convergence, continuous second pressure derivative, one-sided endpoint interpretation, exact integrated susceptibility identity, two-sided quadratic pressure bounds, actual finite-segment \(C^2\) convergence, uniform fluctuation theorem, full-law entropy and affinity rates, global mutual singularity, and fidelity distinction all pass in the canonical presentation. The proof requires no uniform transfer gap. It neither identifies a continuum displacement field nor resolves the translated Perron overlap.
