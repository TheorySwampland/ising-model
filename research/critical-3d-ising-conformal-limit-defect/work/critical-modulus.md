# Quantitative critical control for a fixed defect probe

Research date: 2026-10-08.

This note retains the general signed-background inverse-distance estimate for arbitrary finite spin observables. The later [clock theorem](signed-energy-product.md) supplies inverse-square decay for every bond-energy covariance in every critical dominated signed background. Its improved finite shape-response consequence is recorded in (8a) below. No inverse-square theorem for arbitrary higher-degree local observables is asserted here.

## Result

The search did not produce a proved power or explicit logarithmic upper rate for the three-dimensional critical plus-boundary magnetization used in [the thermodynamic note](thermodynamic-limit.md). A recent primary paper explicitly identifies a polynomial upper bound as open. There is nevertheless a quantitative improvement for *two fixed local probes*: a further established comparison of Newman, combined with the pointwise infrared bound, gives covariance \(O(r^{-1})\), uniformly over every deterministic zero-field background \(|\kappa_e|\le\beta_c\).

For the exact straight-line vector in [vector-response.md](vector-response.md), this proves

\[
0\le C(n)\le\frac{4K_{\rm IR}}n
\left(\frac{\sinh(2\beta_c)}q\right)^2,
\qquad n\ge1.
\]

Its positive longitudinal spectral measure consequently has cumulative weight \(\rho([1-\varepsilon,1])=O(\varepsilon)\) near the spectral endpoint. This is actual fixed-lattice control; the displacement target would require substantially stronger information of order \(\varepsilon^4\), together with operator matching and a nonzero limiting amplitude. The estimate below is a corollary of known comparison and infrared results. No new critical exponent is asserted.

## Boundary-magnetization audit

The quantity previously used is

\[
m_c(r)=\langle\sigma_0\rangle^+_{B_r(0),\beta_c},
\qquad m_c(r)\longrightarrow0.
\tag{1}
\]

The following primary-source checks determine what can presently be imported into (1).

| Primary source | Exact applicable conclusion or exclusion |
| --- | --- |
| Aizenman–Duminil-Copin–Sidoravicius, [arXiv:1311.1937v3](https://arxiv.org/pdf/1311.1937), Theorem 1.2 and Corollary 1.4 | Critical magnetization vanishes for the homogeneous nearest-neighbor model on \(\mathbb Z^3\); the previously established use gives (1), not a stated finite-radius decay rate. |
| van Engelenburg–Garban–Panis–Severo, [arXiv:2510.23423v2](https://arxiv.org/pdf/2510.23423v2), dated December 17, 2025, p. 8 | The authors explicitly identify a polynomial upper bound for the three-dimensional critical wired one-arm probability, equivalently the finite-box plus magnetization, as open. |
| Same paper, Theorem 1.1, p. 5; Theorems 1.2 and 1.4, pp. 5–6 | The all-dimensional \(c/n\) one-arm estimate is a **lower** bound. The matching upper bound requires \(d>4\), and the upper bound with \((\log n)^{5/2}\) requires \(d=4\). Neither upper bound applies in dimension three. |
| Same paper, Theorems 2.20–2.21, p. 18, and §3.2.1 | The critical field estimate \(m(\beta_c,h)\gtrsim h^{1/3}\) is a lower bound in all dimensions. The complementary upper field estimates used to obtain a finite-box rate require \(d\ge4\). |
| Hutchcroft, [Continuity of the Ising phase transition on nonamenable groups](https://arxiv.org/pdf/2007.15625), Theorem 1.3, p. 6, and discussion p. 11 | The Hölder upper bounds require nonamenability, which \(\mathbb Z^3\) fails. The discussion also explains the nonquantitative nature of the earlier amenable critical-continuity argument. |

The box and graph-ball conventions differ only by bounded radius factors: in dimension three, \(\Lambda_{\lfloor r/3\rfloor}\subset B_r(0)\subset\Lambda_r\). Ferromagnetic domain monotonicity transfers existence or absence of an available power upper estimate between these conventions; it does not repair the missing rate. The all-dimensional lower bound yields \(m_c(r)\gtrsim(r+1)^{-1}\), not an upper estimate usable in the response bound.

No applicable explicit logarithmic upper rate for (1) was verified in this audit. This records the available checked input, rather than claiming an impossibility theorem for such a rate. Numerical exponents, conditional exponent existence, planar RSW estimates, and high-dimensional mean-field results are not used below.

## Two imported comparison statements

Write \(G_c(x-y)=\langle\sigma_x\sigma_y\rangle_{\beta_c}\) for the homogeneous critical ferromagnet. The pointwise spatial infrared estimate in three dimensions is

\[
0\le G_c(z)\le\frac{K_{\rm IR}}{1\vee\|z\|_\infty},
\qquad z\in\mathbb Z^3,
\tag{2}
\]

where \(K_{\rm IR}\ge1\) is finite. A primary statement is Duminil-Copin–Panis, [New lower bounds for the (near) critical Ising and \(\varphi^4\) models' two-point functions](https://www.unige.ch/~duminil/publi/2024_lower_bound_Ising.pdf), April 9, 2024 version, equation (1.6), p. 3. It holds for the homogeneous nearest-neighbor Ising model in \(d\ge3\) for all \(\beta\le\beta_c\). The proof input is the infrared bound **and** the Messager–Miracle-Solé inequalities. A Fourier-space inequality alone is not being inverted to claim a pointwise inequality. The same statement is recorded as (2.25), p. 16, of the 2025 one-arm paper above.

For dimensionless signed nearest-neighbor couplings \(\kappa_e\), Newman, [Disordered Ising systems and random cluster representations](https://math.nyu.edu/faculty/newman/disordered_ising_systems.pdf), printed p. 255, equation (3.6), states

\[
\left|\operatorname{Cov}_{\mu_\kappa}(\sigma_A,\sigma_B)\right|
\le\sum_{x\in A,y\in B}\mu_{|\kappa|}(\sigma_x\sigma_y),
\qquad \sigma_A=\prod_{x\in A}\sigma_x,
\tag{3}
\]

for finite sets \(A,B\), whenever the absolute-coupling ferromagnet has a unique infinite-volume Gibbs state. Its associated signed state is then unique by his Theorem 2. The source's coefficient is one. This is a deterministic, zero-field comparison; the following discussion of random couplings is separate. The source uses exponent \((\beta_N/2)\sum_eJ_e\sigma_x\sigma_y\), so the matching is \(\beta_NJ_e/2=\kappa_e\), as already recorded in the thermodynamic note. Equation (3) is imported as a literature result, rather than claimed as a newly proved correlation inequality.

Under \(|\kappa_e|\le\beta_c\), the uniqueness hypothesis in (3) holds. Indeed, plus magnetization for the absolute-coupling model is bounded above by that of the homogeneous critical ferromagnet, so its infinite-volume plus and minus states coincide. In finite free volumes, the ferromagnetic coupling monotonicity of the two-point function gives its domination by the homogeneous model; taking their unique local limits proves

\[
0\le\mu_{|\kappa|}(\sigma_x\sigma_y)\le G_c(x-y).
\tag{4}
\]

All reflection positivity, MMS, and ferromagnetic monotonicity used here belong to the positive-coupling comparison model. No such property is asserted for the general signed state. In particular, (3) does **not** claim that a signed energy covariance is bounded by the corresponding ferromagnetic energy covariance. Its right side is a sum of *spin two-point functions*, consistent with the obstruction in [fk-domination.md](fk-domination.md).

## Transfer to a local observable

For a real observable \(F\) supported on a finite spin set \(A\), use its finite Walsh expansion

\[
F=\sum_{S\subset A}\widehat F(S)\sigma_S,
\qquad
\widehat F(S)=2^{-|A|}\sum_{s\in\{\pm1\}^A}F(s)\prod_{x\in S}s_x.
\]

Define

\[
w_F(x)=\sum_{S\ni x}|\widehat F(S)|,
\qquad
W(F)=\sum_xw_F(x)=\sum_S|S|\,|\widehat F(S)|.
\tag{5}
\]

The constant coefficient contributes nothing, so \(W(F)\) is invariant under centering. Parseval and Cauchy–Schwarz, or the elementary bound on each coefficient, show that it is finite; for example \(W(F)\le |A|2^{|A|/2}\|F\|_\infty\).

For \(G\) supported on finite \(B\), expand the covariance into finitely many monomial covariances, apply (3), then (4), and interchange the finite sums. This proves

\[
\boxed{\quad
|\operatorname{Cov}_{\mu_\kappa}(F,G)|
\le\sum_{x\in A,y\in B}w_F(x)w_G(y)G_c(x-y).
\quad}
\tag{6}
\]

Consequently, for \(R=\operatorname{dist}_\infty(A,B)\ge1\),

\[
|\operatorname{Cov}_{\mu_\kappa}(F,G)|
\le\frac{K_{\rm IR}W(F)W(G)}R,
\qquad |\kappa_e|\le\beta_c.
\tag{7}
\]

The constants are uniform over deterministic sign backgrounds, coupling weakenings, and placements of supports. The estimate also holds in any finite free subgraph of the cubic lattice: set every coupling outside that graph to zero. The full-lattice model then consists of a finite interacting component and independent exterior spins, with unique signed and absolute-coupling Gibbs states. Equations (3)–(4) apply directly and give the same finite free bound.

This extension does not give (7) for arbitrary finite prescribed-boundary data, which can induce fields. Those approximants still converge to the unique state, and the prior boundary modulus still controls the convergence. Likewise, (7) depends on both supports through their Walsh coefficients; it does not replace the qualitative comparison that was uniform in the support size of the remote observable.

## Separated shape response

Let \(D_1,D_2\) be two disjoint finite flip sets, with \(\mathcal K_i=\sum_{e\in D_i}K_e\), \(K_e\le\beta_c\), and endpoint sets separated by \(R\ge1\) in the sup norm. In the notation of [lattice-response.md](lattice-response.md), the exact connected logarithmic ratio is the integral of

\[
\operatorname{Cov}_{\kappa(s,t)}(H_1,H_2),
\qquad H_i=-2\sum_{e\in D_i}K_e\eta_e\sigma_e,
\qquad (s,t)\in[0,1]^2.
\]

Every intermediate coupling obeys \(|\kappa_e(s,t)|\le\beta_c\), including the zero-coupling midpoint. Applying (3)–(4) to each pair of edge monomials gives a sum over four endpoint pairs. Thus the covariance integrand has absolute value at most \(16K_{\rm IR}\mathcal K_1\mathcal K_2/R\), and

\[
\boxed{\quad
|\mathcal M_\eta(D_1,D_2)|
\le\frac{16K_{\rm IR}\mathcal K_1\mathcal K_2}{R}.
\quad}
\tag{8}
\]

This holds both in finite free volumes and in the canonical infinite-volume signed state. In the latter case the integral identity follows by dominated passage from the finite free formula, as in the local-response note. At unit magnitude it reads \(16K_{\rm IR}\beta_c^2|D_1||D_2|/R\). It improves the qualitative modulus for fixed-size moves, while still allowing divergence when a macroscopic deformation contains an increasing number of edges.

The subsequent [signed energy product theorem](signed-energy-product.md) improves the same admissible interpolation without a graph restriction. For each source-edge pair it gives two products of critical propagators, each at most \(K_{\rm IR}^2/R^2\). Multiplying the two source coefficients and summing therefore gives

\[
\boxed{\quad
|\mathcal M_\eta(D_1,D_2)|
\le\frac{8K_{\rm IR}^2\mathcal K_1\mathcal K_2}{R^2}.
\quad}
\tag{8a}
\]

The finite-free and canonical-state passages are the same as for (8). This controls literal full-strength changes as well as fractional changes whose entire two-parameter path remains in \(|\kappa_e|\le\beta_c\). The [unit-segment theorem](unit-shift-localization.md) uses (8a) on reflected sources before projecting onto the complete physical slab.

## Line spectral consequence

For each component of the exact vector probe, equation (6) of [vector-response.md](vector-response.md) has two degree-two monomials, each with coefficient magnitude \(s/(2q)\), where \(s=\sinh(2\beta_c)\). Hence \(W(V_i)=2s/q\). Every cross-pair of sites in slices separated by \(n\) has sup-norm distance at least \(n\). Equations (6)–(7), followed by the positive spectral theorem in [line-spectral.md](line-spectral.md), prove

\[
\boxed{\quad
0\le C(n)\le\frac{K_V}n,
\qquad
K_V=4K_{\rm IR}\left(\frac{s}{q}\right)^2
\le4K_{\rm IR}M^2,
\quad n\ge1.
\quad}
\tag{9}
\]

No line-specific positivity is needed for the upper estimate. It is needed to convert the estimate into a statement about a positive spectral measure.

For \(0<\varepsilon\le1/2\), choose \(n=\lfloor\varepsilon^{-1}\rfloor\). Then \(n\ge(2\varepsilon)^{-1}\), and \((1-\varepsilon)^n\ge(1-\varepsilon)^{1/\varepsilon}\ge1/4\). The spectral formula gives

\[
\boxed{\quad
\rho([1-\varepsilon,1])
\le4C(n)\le8K_V\varepsilon.
\quad}
\tag{10}
\]

For the energy measure \(\nu\), obtained from \(\lambda>0\) by \(E=-\log\lambda\), the corresponding argument uses \(e^{-nE}\ge e^{-1}\) for \(E\le\varepsilon\), and gives

\[
\nu([0,\varepsilon])\le2eK_V\varepsilon,
\qquad 0<\varepsilon\le1.
\tag{11}
\]

These are upper bounds on cumulative low-energy mass; they do not assert an absolutely continuous spectral density, nonzero weight in every low-energy interval, or a spectral gap. Equations (9)–(11) likewise hold for any fixed real one-slice probe with \(K_F=K_{\rm IR}W(F)^2\), using its centered covariance.

The tail also gives a fractional inverse-energy estimate. For every \(0<\alpha<1\), layer cake and Tonelli's theorem give

\[
\begin{aligned}
\int_{[0,1]}(1-\lambda)^{-\alpha}\,d\rho(\lambda)
&=C(0)+\alpha\int_0^1t^{-\alpha-1}
\rho([1-t,1])\,dt\\
&\le2^\alpha C(0)+
\frac{8\alpha K_V\,2^{\alpha-1}}{1-\alpha}<\infty.
\end{aligned}
\tag{11a}
\]

The value at an interval endpoint does not affect the integral over \(t\). For the bound, use (10) on \((0,1/2]\) and the total mass \(C(0)\) on \([1/2,1]\). Since \(-\log\lambda\ge1-\lambda\) on \((0,1]\), it also follows that

\[
\int_{(0,\infty)}E^{-\alpha}\,d\nu(E)<\infty,
\qquad 0<\alpha<1.
\tag{11b}
\]

No \(\alpha=1\) endpoint estimate follows: a spectral measure with nonzero bounded density near \(1\) obeys (10) but has a divergent first inverse moment. The separate high-energy question of an atom at \(\lambda=0\) is not needed for (11a)–(11b).

Two useful transferred consequences are longitudinal finite-difference control and concentration of line averages. For every integer \(k\ge1\) and \(n\ge2\), splitting the spectral factor \(\lambda^n\) at \(\lfloor n/2\rfloor\) gives

\[
0\le(-1)^k\Delta^k C(n)
=\int\lambda^n(1-\lambda)^k\,d\rho
\le3K_V(2k)^k n^{-k-1}.
\tag{12}
\]

Indeed, \(\lambda^{\lceil n/2\rceil}(1-\lambda)^k\le(2k/n)^k\), and \(C(\lfloor n/2\rfloor)\le3K_V/n\). For \(\overline V_{i,N}=N^{-1}\sum_{j=1}^NV_i(j)\), stationarity and the harmonic-sum bound yield

\[
\operatorname{Var}(\overline V_{i,N})
\le\frac{C(0)+2K_V(1+\log N)}N.
\tag{13}
\]

This does not prove summability of \(\sum_nC(n)\): a logarithmic divergence remains compatible with (9).

## Logical boundary

Qualitative clustering and positive spectral moments alone do not force a rate. For example the probability measure

\[
d\nu(E)=\mathbf1_{(0,e^{-1})}(E)
\frac{dE}{E\log^2(1/E)}
\tag{14}
\]

has no atom at zero. Its Laplace moments decay to zero, obey all the positive-moment and complete-monotonicity inequalities, but are at least \(e^{-1}/\log n\) for \(n\ge e\), by restricting the integral to \(E\le1/n\). This example is not claimed to arise from the specified Ising model. It isolates the missing information in an attempted spectral-only argument. The independently established signed covariance comparison and homogeneous spatial infrared estimate supply the extra input that excludes this slow decay for the actual fixed local probes.

Conversely, the fixed-probe estimate does not quantify (1). Conditioning a spin on an entire prescribed remote boundary is not a correlation with a fixed local function: the support grows, and conditioning can divide by a small event probability. It is therefore consistent for (7) to be known while a polynomial boundary-magnetization upper bound remains open.

Finally, at longitudinal separation \(n\asymp|z|/a\), (9) gives only \(a^{-4}C(n)\lesssim a^{-3}/|z|\), which is inadequate for the proposed displacement normalization. It neither establishes an \(n^{-4}\) upper bound nor a nonzero lower bound in that channel. The bulk non-Gaussian and full conformal-limit requirements are untouched. The reliable new unit-level conclusion is a precise \(1/r\) upper response and \(O(\varepsilon)\) spectral-tail estimate obtained from the checked literature inputs.

## Review record

An independent subagent checked the exact source statement and normalization of Newman's (3.6), the spatial infrared/MMS interface, the absolute-coupling uniqueness and monotonicity step, the finite Walsh transfer, the free-volume extension, and the spectral endpoint calculation. Its full record, including the distinction from the earlier support-independent boundary modulus, is in [spectral-rate-check.md](../msg/spectral-rate-check.md). No previously audited lattice identity or numerical calculation was repeated.
