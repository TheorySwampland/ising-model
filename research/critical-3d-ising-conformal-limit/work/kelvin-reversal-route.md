# Kelvin inversion as radial time reversal

Written 2026-10-02. The target range \(1/2<\Delta<1\) permits an \(L^2\) trace of the hypothetical field on every sphere. After multiplication by the scaling weight, these traces form a stationary process in logarithmic radius, and Kelvin inversion is exactly its time reversal. This gives a precise radial-process formulation of the missing symmetry and distinguishes it from the reversal of an arbitrary thick annular probe, which also changes that probe.

The available scalar-process bounds do not supply the required entropy upper estimate. An explicit stationary process below has exactly the sampled covariance of the Riesz field's spherical average, association, spin-flip symmetry, Gaussian pairing bounds, and reflection-positive covariance, yet its noisy time-reversal entropy is bounded below by \(cn-C\). The construction does not realize the full angular covariance or Euclidean field structure of the Ising problem. It rules out an entropy argument using only the listed scalar-process properties, while leaving the actual conformal question open.

## Hypothesis and the annular reversal identity

Retain the hypotheses of the [Kelvin comparison](kelvin-law-dichotomy.md): an existing Ising field \(\Phi\) with Euclidean-invariant and exactly scale-covariant full law, spin-flip symmetry, inherited pairing bounds, and covariance

\[
C(x-y)=A|x-y|^{-2\Delta},
\qquad A>0,\quad\tfrac12<\Delta<1.
\tag{1}
\]

Let \(\mu\) denote the restriction of this law to \(\mathcal D'(\mathbb R^3\setminus\{0\})\), write \(\nu=K_*\mu\) on that punctured space, and use

\[
(T_\lambda\Phi)(x)=\lambda^\Delta\Phi(\lambda x),
\qquad
(K\Phi)(f)=\Phi(K_\Delta f),
\qquad
K_\Delta f(y)=|y|^{2\Delta-6}f(y/|y|^2).
\tag{2}
\]

For a fixed real punctured compact test \(f\), let \(P_n^f\) be the law under \(\mu\) of

\[
Z_j^f=(T_{2^j}\Phi)(f)+\xi_j,
\qquad0\le j<n,
\tag{3}
\]

with independent \(N(0,\sigma^2)\) noises at a fixed \(\sigma>0\). Define \(Q_n^f\) using \(\nu\). If \(\mathscr R_n\) reverses the coordinate order, then

\[
\boxed{\quad Q_n^f=(\mathscr R_n)_*P_n^{K_\Delta f}.\quad}
\tag{4}
\]

Indeed \(T_{2^j}K=KT_{2^{-j}}\), so the signal under \(\nu\) is the \(K_\Delta f\) signal at time \(-j\) under \(\mu\). Stationarity shifts these times to \(n-1-j\), and the independent noises are invariant under reversal.

Thus \(Q_n^f\) is not in general the reversal of \(P_n^f\). For the doubled probe \((f,K_\Delta f)\), the correct relation is

\[
Q_n^{(f,K_\Delta f)}
=(\mathscr S\mathscr R_n)_*P_n^{(f,K_\Delta f)},
\tag{5}
\]

where \(\mathscr S\) swaps the two channels at every time. Their noises must be identically distributed, as in (3), for this exact relation. In particular, ordinary reversibility of the doubled process alone would not justify dropping the channel swap. For a Kelvin-fixed test \(K_\Delta f=f\), (4) becomes ordinary reversal, but an arbitrary separating annular test need not have this property.

## Sphere trace in the target interval

Let \(q\in C^\infty(S^2)\) be real. Choose a nonnegative even \(\eta\in C_c^\infty(\mathbb R)\) with unit integral and put \(\eta_\epsilon(u)=\epsilon^{-1}\eta(u/\epsilon)\). For fixed \(t\in\mathbb R\), define the genuine punctured compact test

\[
f_{t,\epsilon,q}(x)
=|x|^{\Delta-3}\eta_\epsilon(\log|x|-t)
q(x/|x|),
\qquad
\Psi_{t,\epsilon}(q)=\Phi(f_{t,\epsilon,q}).
\tag{6}
\]

The formal limit is

\[
\Psi_t(q)=e^{\Delta t}\int_{S^2}q(\omega)\Phi(e^t\omega)\,d\omega.
\tag{7}
\]

Formula (7) is notation for the following \(L^2\) construction, not an assumption that the field has point values. Changing to logarithmic polar coordinates in the covariance gives the kernel

\[
\mathcal C(u;\omega,\omega')
=A[2\cosh u-2\omega\cdot\omega']^{-\Delta}.
\tag{8}
\]

For bounded angular tests its absolute value is dominated by the integrable angular kernel

\[
A|\omega-\omega'|^{-2\Delta}.
\tag{9}
\]

The integral near the angular diagonal behaves as \(\int_0^1r^{1-2\Delta}dr\), finite precisely for \(\Delta<1\). Dominated convergence therefore makes

\[
B_{q,r}(u)
=\iint_{S^2\times S^2}
q(\omega)r(\omega')\mathcal C(u;\omega,\omega')
\,d\omega\,d\omega'
\tag{10}
\]

continuous in \(u\). Covariances of (6) are its two mollifications in the time variables. They converge to \(B_{q,r}(t-s)\), proving that \(\Psi_{t,\epsilon}(q)\) is Cauchy in \(L^2\). Its limit \(\Psi_t(q)\) is independent of the mollifier and satisfies

\[
\mathbb E[\Psi_t(q)\Psi_s(r)]=B_{q,r}(t-s).
\tag{11}
\]

Every finite mixed moment also converges. For details, write a signed angular test as \(q=(q+M)-M\), where \(M\ge\|q\|_\infty\). Both nonnegative smooth angular tests have uniformly bounded radially mollified variances by (9), and hence uniformly bounded even moments by the Ising pairing inequality. The inequality \(|U-V|^{2r}\le2^{2r-1}(|U|^{2r}+|V|^{2r})\) gives the same boundedness for the signed trace approximation. Interpolation between the \(L^2\) convergence and a higher uniform moment bound gives convergence in every fixed finite \(L^p\). Hölder's inequality finishes each finite mixed product. No pointwise ordering of random smearings is used.

The same argument gives \(L^2\) continuity in \(t\), including for a smoothly varying angular test \(q_t\). No almost-sure continuity of the entire trace process is needed or asserted.

## Stationarity, pure reversal, and recovery

The definitions give

\[
\Psi_t^{T_\lambda\Phi}(q)=\Psi_{t+\log\lambda}^{\Phi}(q),
\qquad
\Psi_t^{K\Phi}(q)=\Psi_{-t}^{\Phi}(q).
\tag{12}
\]

For the second identity, (2) sends \(f_{t,\epsilon,q}\) exactly to \(f_{-t,\epsilon,q}\), because \(\eta\) is even. Passing to the \(L^2\) limits proves (12). Hence \(\Psi\) is stationary under \(\mu\), and Kelvin inversion is ordinary time reversal of this surface process, with no angular channel swap.

The process determines the entire punctured field. For \(f\in C_c^\infty(\mathbb R^3\setminus\{0\})\), put

\[
q_t(\omega)=e^{(3-\Delta)t}f(e^t\omega).
\]

Then

\[
\Phi(f)=\int_{\mathbb R}\Psi_t(q_t)\,dt
\quad\text{in }L^2.
\tag{13}
\]

One proof first integrates (6), whose test converges to \(f\) in the punctured smooth test topology. The continuity established after (11) passes to the \(L^2\) integral and also permits ordinary Riemann-sum approximation on the compact time support. Thus finite collections of surface observations recover every punctured characteristic functional. The entire surface process is time-reversal invariant if and only if \(\mu=K_*\mu\) as punctured laws. The covariance-continuous extension through the origin is the separate extension already proved in the Kelvin comparison; no global Schwartz-space Kelvin map is assumed here.

For fixed angular tests \(q_1,\ldots,q_m\), a sampling interval \(h>0\), and independent isotropic Gaussian noise, let \(\mathsf P_n\) be the law of

\[
(\Psi_{jh}(q_1),\ldots,\Psi_{jh}(q_m))+\xi_j,
\qquad0\le j<n.
\]

Its Kelvin comparison is exactly \((\mathscr R_n)_*\mathsf P_n\). Every one-time marginal agrees with its reversed counterpart automatically. The missing information lies in joint radial observations. A single angular probe on a single fixed grid is not asserted to determine the full field; the equivalence preceding this paragraph uses all finite angular observations and times, or a dense determining collection with the continuity in (11).

## What reflection positivity would have to provide

Reflection in a Euclidean plane through the origin sends \((t,\omega)\) to \((t,R\omega)\): it fixes log radius and reflects an angular coordinate. An affine plane gives a more complicated map in these coordinates, still not radial time reversal. Similarities send planes to planes, so they cannot turn inherited planar reflection positivity into reflection through the unit sphere by a change of coordinates. Using a Möbius map to do so would require precisely the missing transformation law.

This identifies a gap in that proposed transfer; it is not a counterexample to an implication using the full family of Euclidean positivity constraints. Such an implication, if available, would be an additional theorem.

Full polynomial reflection positivity in radial time would already imply the desired reversal identities. Let \(P\) be a real polynomial in finitely many positive-time surface observables, and let \(\Theta\) reverse time and conjugate coefficients. Applying the reality part of reflection positivity to \(F=1+iP\) gives

\[
0=\operatorname{Im}\mathbb E[(\Theta F)F]
=\mathbb EP-\mathbb E\Theta P.
\tag{14}
\]

Stationarity moves any finite collection of times into the positive half-line, so (14) supplies all reversal moment identities. The inherited exponential moment bounds then identify the finite-dimensional laws. Thus radial reflection positivity cannot be inserted as a premise while treating its reversal consequence as established from ordinary planar positivity. Positive radial covariance alone concerns only the linear part of this claim.

## An exact covariance countermodel for the scalar route

The spherical average, with \(q=(4\pi)^{-1}\), has variance

\[
v_\Delta=\frac{A4^{-\Delta}}{1-\Delta}.
\]

Direct angular integration in (8) gives its normalized covariance

\[
\begin{aligned}
R_\Delta(t)
&=2^{-p}e^{(1-\Delta)|t|}
\left[(1+e^{-|t|})^p-(1-e^{-|t|})^p\right]\\
&=\sum_{k\ge0}w_ke^{-(\Delta+2k)|t|},
\qquad
p=2-2\Delta\in(0,1),\quad
w_k=2^{1-p}\binom p{2k+1}>0.
\end{aligned}
\tag{15}
\]

For the integration, the unnormalized covariance is

\[
\frac{A}{4(1-\Delta)}
\left[(2\cosh t+2)^{1-\Delta}
-(2\cosh t-2)^{1-\Delta}\right].
\]

The odd binomial coefficients in (15) are positive because their numerator has an even number of negative factors. Expanding first at \(e^{-|t|}<1\) and then using monotone convergence as \(t\to0\) proves \(\sum_kw_k=1\).

Fix a sampling interval \(b>0\), for example \(b=\log2\), and set \(\rho_k=e^{-b(\Delta+2k)}\). Let \(\epsilon_{k,j}\), \(k\ge0\), \(j\in\mathbb Z\), be independent fair signs. Define independent stationary autoregressive processes and their sum by

\[
X_j^{(k)}
=\sqrt{1-\rho_k^2}\sum_{r\ge0}\rho_k^r\epsilon_{k,j-r},
\qquad
Y_j=\sum_{k\ge0}\sqrt{w_k}\,X_j^{(k)}.
\tag{16}
\]

The last sum converges in \(L^2\), since the summands are independent and their variances sum to one. It converges in every fixed finite \(L^p\) as well: finite partial sums satisfy Gaussian moment domination uniformly, and interpolation upgrades their \(L^2\) convergence. No convergence of \(\sum_k\sqrt{w_k}\) is needed.

The process is stationary, spin-flip symmetric, and associated. Each finite truncation is a coordinatewise increasing linear function of independent fair spins, and passage to the limit preserves association. The same representation proves the inherited pairing upper bound for every finite collection of nonnegative linear combinations of the \(Y_j\): expand the products in the independent spins and compare each surviving even multiplicity with its Gaussian pairing count. All coefficients are nonnegative. In particular every such scalar combination \(V\) satisfies

\[
\mathbb EV^{2m}\le(2m-1)!!(\mathbb EV^2)^m.
\tag{17}
\]

The covariance is exactly

\[
\mathbb E[Y_iY_j]
=\sum_kw_k\rho_k^{|i-j|}
=R_\Delta(b(i-j)).
\tag{18}
\]

It decays exponentially and is reflection positive. For example, for \(i,j\ge0\),

\[
\sum_{i,j}\overline a_i a_jR_\Delta(b(i+j))
=\sum_kw_k\left|\sum_i a_i\rho_k^i\right|^2\ge0.
\tag{19}
\]

Reflection between two adjacent times adds a factor \(\rho_k\) in each nonnegative summand. Thus the countermodel even matches the correct scalar covariance at every sampled radial separation, rather than merely its exponential upper bound.

## Fourth-order irreversibility survives noise

A standardized component in (16), with parameter \(\rho\), has

\[
\kappa_4(X_0)=-2\frac{1-\rho^2}{1+\rho^2}.
\]

Using \(X_1=\rho X_0+\sqrt{1-\rho^2}\epsilon_1\) and independence gives

\[
\mathbb E[X_0^3X_1-X_0X_1^3]
=-2\rho\frac{(1-\rho^2)^2}{1+\rho^2}<0.
\tag{20}
\]

Fourth cumulants add over independent components, and the Wick parts cancel in this antisymmetric combination. Therefore

\[
d:=\mathbb E[Y_0^3Y_1-Y_0Y_1^3]
=-2\sum_kw_k^2\rho_k
\frac{(1-\rho_k^2)^2}{1+\rho_k^2}<0.
\tag{21}
\]

The series is absolutely convergent. Add independent \(N(0,\sigma^2)\) noise to obtain \(Z_j=Y_j+\xi_j\), with any fixed \(\sigma>0\). The two fourth moments gain the same term \(3\sigma^2\mathbb E[Y_0Y_1]\), so their difference remains \(d\).

A bounded smooth antisymmetric witness can be chosen explicitly:

\[
h_s(x,y)=\sin(sx)\sin(2sy)-\sin(2sx)\sin(sy).
\tag{22}
\]

It obeys \(|h_s|\le2\) and \(\|\partial_i h_s\|_\infty\le3s\) for \(s>0\). Taylor expansion, justified by the finite sixth moments, gives

\[
\mathbb Eh_s(Y_0,Y_1)=s^4d+O(s^6).
\]

Independent Gaussian averaging multiplies this expectation exactly by \(e^{-5\sigma^2s^2/2}\). Choose a sufficiently small fixed \(s>0\) and change the sign of \(h_s\), calling the result \(h\), so that

\[
m:=\mathbb Eh(Z_0,Z_1)>0,
\qquad h(y,x)=-h(x,y).
\tag{23}
\]

Thus the noisy process is not reversible, although its covariance is.

## Linear noisy reversal entropy

Let \(P_n\) be the law of \((Z_0,\ldots,Z_{n-1})\) in the countermodel, let \(Q_n=(\mathscr R_n)_*P_n\), and set

\[
H_n=\sum_{j=0}^{n-2}h(Z_j,Z_{j+1}).
\tag{24}
\]

Under \(P_n\) its mean is \((n-1)m\); under \(Q_n\) its mean is \(-(n-1)m\). Write \(M=\|h\|_\infty\), \(L=\max_i\|\partial_i h\|_\infty\), and \(\rho_0=e^{-b\Delta}<1\).

Changing the innovation \(\epsilon_{k,\ell}\) changes (24) by at most

\[
B_k=\frac{4L\sqrt{w_k}\sqrt{1-\rho_k^2}}{1-\rho_k}
\quad(0\le\ell<n),
\qquad
B_k\rho_k^{-\ell}\quad(\ell<0).
\]

Innovations with \(\ell\ge n\) do not affect it. Changing one Gaussian noise value arbitrarily changes at most two summands, and hence changes \(H_n\) by at most \(4M\). Summing the squared influences gives

\[
\begin{aligned}
\sum c_i^2
&\le\sum_k B_k^2
\left(n+\frac{\rho_k^2}{1-\rho_k^2}\right)
+16M^2n\\
&\le16n\left(\frac{L^2}{(1-\rho_0)^2}+M^2\right)
=:C_*n.
\end{aligned}
\tag{25}
\]

For completeness, reveal the independent inputs one at a time. The Doob martingale increment has conditional mean zero and conditional range length at most the corresponding influence \(c_i\). The elementary bounded-variable exponential estimate gives conditional moment generating function at most \(e^{t^2c_i^2/8}\). Multiplying these estimates and optimizing the exponential Markov bound gives

\[
\mathbb P\{|H_n-\mathbb EH_n|\ge u\}
\le2e^{-2u^2/(C_*n)}.
\tag{26}
\]

Initially truncate the component number and past depth. Equation (25) is uniform in both truncations. The bounded Lipschitz function \(h\), \(L^2\) convergence of (16), and boundedness of (24) for fixed \(n\) pass its moment generating function and mean to the limit, proving (26) for the full countable construction. No independence of successive observations is assumed.

The event \(\{H_n\ge0\}\) distinguishes \(P_n\) and \(Q_n\) with both errors at most \(e^{-\gamma n}\), after choosing \(\gamma>0\) depending on the fixed witness and increasing the starting \(n\). The same binary entropy argument as in the Kelvin note gives

\[
\boxed{\quad
cn-C\le D(P_n\Vert Q_n),\ D(Q_n\Vert P_n)
\le n/\sigma^2.
\quad}
\tag{27}
\]

The upper bound uses the independent-signal Gaussian coupling and \(\mathbb EY_j^2=1\). Thus smoothing neither destroys the radial arrow of time nor makes its entropy sublinear in this comparison process.

## Remaining conformal mechanism

The scalar countermodel has no claimed realization as a random distribution on \(\mathbb R^3\), no full angular Riesz covariance, and no Euclidean planar reflection identities for higher moments. Its linear combinations use auxiliary independent spins rather than the critical nearest-neighbor state. It is therefore not a counterexample to the fixed Ising problem, or to a possible theorem combining its full Euclidean structure with scale invariance. The precise conclusion is that the scalar covariance, scalar-process association, spin-flip symmetry, pairing upper bound, and linear reflection positivity cannot by themselves yield the needed noisy entropy upper estimate, even when that scalar covariance is matched exactly.

A successful radial route must control higher angular and temporal information. For example, a separately proved stationary Markov description with a reversible radial transition kernel would suffice, but neither the surface-trace construction nor the microscopic Gibbs property proves such a description for the limiting trace. Likewise, polynomial spherical reflection positivity would suffice by (14), and remains unproved. The existing projected lattice Ward-score estimate is for fixed finite observations; it supplies no growing radial-block bound below \(n/\log n\).

No entropy upper improvement for the actual Ising field is established here. The [\(o(n/\log n)\) criterion](kelvin-entropy-amplification.md) remains open under the exact full-law scaling premise, as do the existence and non-Gaussianity requirements of the original problem.

## Review

Two independent collaborators read and passed the complete written note. They checked the log-polar Jacobian and angular integrability, signed-trace moment bounds, punctured-law domain, recovery by \(L^2\) integration, both reversal formulas, the precise planar-versus-radial positivity distinction, exact covariance weights, fourth-order defect, Gaussian sine multiplier, countable-input concentration, and both entropy bounds. A further independent calculation check agreed on the scalar countermodel. The reviews requested explicit punctured-law notation and a two-positive-test proof of signed moment bounds; both refinements are incorporated. The certification concerns the trace reduction and scalar-process obstruction, not an entropy upper bound for the actual Ising field.
