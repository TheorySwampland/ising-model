# Near-critical comparison of normalized laws

Written 2026-09-29. This note gives an Ising-specific coupling which turns a thermal covariance deficit into a quantitative comparison of the full smeared law. Combined with the conditional bubble estimate, it produces an explicit near-critical approximation to the critical normalized field. It does not prove that either field family converges. The temperature window where the approximation is certified and the window where the available sharp-length estimate certifies a small correlation length do not overlap.

The model, free state, and variance normalization are those of [the problem](../input/problem.md) and [the normalization flow](normalization-flow.md). No critical exponent is assumed to exist.

## A coupling controlled by a variance deficit

Let two zero-field ferromagnetic Ising measures on a common finite graph have edge couplings \(J^-\le J^+\), with free boundary conditions. Write \(\mathbb E_-\) and \(\mathbb E_+\) for their expectations. Fix nonnegative weights \(u_x\), put

\[
S_u=\sum_xu_x\sigma_x,
\qquad V_\pm(u)=\mathbb E_\pm S_u^2.
\]

There is a coupling of the two spin measures such that

\[
\mathbb E[S_u^+\mid S_u^-]=S_u^-.
\tag{1}
\]

In particular,

\[
\mathbb E|S_u^+-S_u^-|^2=V_+(u)-V_-(u).
\tag{2}
\]

Under the same coupling, every real coefficient family \(f\) satisfying \(|f_x|\le C_f u_x\) obeys

\[
\mathbb E|S_f^+-S_f^-|^2
\le C_f^2\,[V_+(u)-V_-(u)].
\tag{3}
\]

Thus a common envelope controls a finite family of signed tests simultaneously. Equation (1) also gives convex ordering of each nonnegatively smeared sum before variance normalization. It does not give convex ordering after the variance is fixed to one.

### Proof

Use a monotone coupling of the two FK-Ising bond configurations. Its finer \(J^-\) clusters partition each coarser \(J^+\) cluster. The finite-graph FK monotonicity and Edwards–Sokal coloring are the only probabilistic inputs; see [van Engelenburg–Garban–Panis–Severo, Section 1.1 and Section 2.2](https://arxiv.org/html/2510.23423v2). They apply to ordered nonnegative edge couplings, with the FK edge parameter \(1-e^{-2J_e}\).

The needed monotonicity can also be checked directly. Conditional on all other edges, an edge with parameter \(r\) is open with probability \(r\) if its endpoints are already connected, and \(r/[r+2(1-r)]\) otherwise. Both probabilities increase with \(r\), and opening other edges can only increase the conditional probability. Updating both finite configurations with the same random edge and uniform random number preserves their order; a stationary limit gives the monotone coupling.

Inside a coarse cluster \(C\), enumerate the fine clusters as \(C_i\), and set

\[
w_i=\sum_{x\in C_i}u_x,
\quad W=\sum_iw_i,
\quad v_i=\sum_{x\in C_i}f_x.
\]

Give all fine clusters independent fair signs \(\varepsilon_i\). Independently choose an index \(I\) in this coarse cluster with probability \(w_i/W\), and give the entire coarse cluster the sign \(\varepsilon_I\). When \(W=0\), use a fresh fair sign. Conditional on both bond configurations and the selected indices, the coarse signs are independent and fair: distinct coarse clusters select signs from disjoint collections of fine clusters. Both spin marginals therefore have exactly the required Edwards–Sokal law.

Conditional on the bond configurations and the fine signs,

\[
\mathbb E_I\left[W\varepsilon_I\right]
=\sum_iw_i\varepsilon_i.
\]

Summing over coarse clusters proves (1). For completeness, the squared-error calculation for a signed test is also explicit. Conditional on the selected index \(I=i\), averaging the fine signs gives

\[
\mathbb E_\varepsilon\left|
\varepsilon_i\sum_jv_j-\sum_jv_j\varepsilon_j
\right|^2
=\left(\sum_{j\ne i}v_j\right)^2+\sum_{j\ne i}v_j^2.
\]

Since \(|v_i|\le C_fw_i\), this is at most

\[
C_f^2\left[(W-w_i)^2+\sum_{j\ne i}w_j^2\right].
\]

Averaging with weights \(w_i/W\) reduces the bracket exactly to \(W^2-\sum_iw_i^2\). Errors from distinct coarse clusters have zero cross expectation. Finally, Edwards–Sokal gives

\[
V_+(u)-V_-(u)
=\mathbb E\sum_{C\text{ coarse}}\left[W_C^2-\sum_{C_i\subset C}w_i^2\right].
\]

This proves (2)–(3). No stochastic ordering of the zero-field spin configurations has been used.

For infinite-volume free states, first keep the weights finitely supported and exhaust the lattice by finite free boxes. A subsequence of the joint spin laws on that finite support passes the coupling and its bounded-observable identities to the limit. For absolutely summable weights, truncate their support and take another joint-law limit; the deterministic tail bound \(|\sum_{x\notin F}u_x\sigma_x|\le\sum_{x\notin F}u_x\) justifies passage. This avoids any assumption about coloring infinite FK clusters.

## Uniform thermal continuity from the bubble estimate

Assume the critical covariance upper bound

\[
G_c(x):=G_{\beta_c}(x)\le C(1+|x|)^{-p},
\qquad 1<p\le\frac32.
\tag{H}
\]

The [bubble and susceptibility argument](boundary-magnetization-bound.md#bubble-estimate-from-critical-covariance) gives, for small \(s>0\),

\[
B(\beta_c-s):=\sum_xG_{\beta_c-s}(x)^2
\le
\begin{cases}
C s^{-\zeta},&1<p<3/2,\quad \zeta=(3-2p)/p,\\
C\log(e/s),&p=3/2.
\end{cases}
\tag{4}
\]

These are conditional bounds derived from (H), not assumed off-critical power laws. In particular \(\zeta<1\) whenever \(p>1\).

In a finite free box, differentiation and the four-point Wick upper bound give

\[
\begin{aligned}
0\le\partial_\beta\langle\sigma_x\sigma_y\rangle_{\Lambda,\beta}
&=\sum_{uv\in E(\Lambda)}
\operatorname{Cov}_{\Lambda,\beta}(\sigma_x\sigma_y,\sigma_u\sigma_v)\\
&\le\sum_{uv\in E(\Lambda)}
\left[G_\beta(x-u)G_\beta(y-v)+G_\beta(x-v)G_\beta(y-u)\right]\\
&\le6B(\beta).
\end{aligned}
\tag{5}
\]

The middle line uses finite-volume GKS domination by the infinite-volume free two-point function; the last line uses Cauchy–Schwarz for each of the six lattice directions. Repeated vertices cause no problem. The derivative identity is [EGPS Lemma 2.4](https://arxiv.org/html/2510.23423v2#S2.SS1); the four-point bound follows from the nonpositive Ursell function in [Aizenman–Duminil-Copin, Section 3.2](https://arxiv.org/pdf/1912.07973v4), or the general Wick inequality recorded in [the compactness note](compactness-route.md#lattice-moment-inequality).

Integrate (5) between \(\beta_c-t\) and \(\beta_c\) in the finite box, using the integrable upper bound (4), and then take the free thermodynamic limit. This proves a bound uniform in \(x\):

\[
0\le G_c(x)-G_{\beta_c-t}(x)\le C\omega_p(t),
\qquad
\omega_p(t)=
\begin{cases}
t^\alpha,&1<p<3/2,\quad \alpha=3(p-1)/p,\\
t\log(e/t),&p=3/2.
\end{cases}
\tag{6}
\]

No differentiation of an infinite-volume correlation at criticality is needed. At the infrared endpoint \(p=1\), the bound supplied by (4) is proportional to \(s^{-1}\); this particular integration does not supply a vanishing modulus. The coupling (1)–(3) itself remains unconditional.

## Quantitative transfer to the critical field

Let \(N\ge1\) be a real spatial scale and fix the normalization bump \(\psi\) used in the earlier notes. Define

\[
V_N=\mathbb E_c\left[\sum_x\psi(x/N)\sigma_x\right]^2,
\quad
X_N(f)=V_N^{-1/2}\sum_xf(x/N)\sigma_x^{c},
\quad
Z_{N,t}(f)=V_N^{-1/2}\sum_xf(x/N)\sigma_x^{\beta_c-t}.
\tag{7}
\]

The critical normalization is deliberately used for both fields. Under (H), the [local susceptibility proof](boundary-magnetization-bound.md#sharp-length-from-local-susceptibility), at criticality, and the cube variance comparison give

\[
V_N\ge cN^{3+\theta},
\qquad \theta=\frac{2(3-p)}{5-2p}.
\tag{8}
\]

For a finite list of real Schwartz tests \(f_1,\ldots,f_m\), take lattice envelope \(u_x=\sum_j|f_j(x/N)|\). It is absolutely summable, with \(\sum_xu_x\le C_{f_1,\ldots,f_m}N^3\). Equations (3), (6), and (8) yield a coupling satisfying

\[
\mathbb E\sum_{j=1}^m
|X_N(f_j)-Z_{N,t}(f_j)|^2
\le C_{f_1,\ldots,f_m}\epsilon_N(t),
\qquad
\epsilon_N(t):=N^{3-\theta}\omega_p(t).
\tag{9}
\]

In particular, the quadratic Wasserstein distance of the two finite-dimensional vectors is at most \(C\sqrt{\epsilon_N(t)}\), and the difference of their characteristic functions at a fixed argument has the same upper bound. This conclusion concerns the full spin law, although its right side uses only a covariance deficit.

If a sequence \(t_N\downarrow0\) satisfies

\[
\epsilon_N(t_N)\longrightarrow0,
\tag{10}
\]

then \(X_N\) and \(Z_{N,t_N}\) have identical subsequential limiting laws in strong \(\mathcal S'\). Each family converges fully if and only if the other does, with the same limit. To justify the topology, covariance domination \(G_{\beta_c-t}\le G_c\) supplies the common Schwartz covariance bound and hence tightness for the second family, just as for the first. Equation (9) identifies all joint characteristic-functional limits. The Wick bound supplies uniform higher moments, so corresponding mixed moments also have the same limits. This is convergence of laws; a single coupling on all scales is not asserted.

The same conclusion holds if the subcritical field is normalized by its own \(\psi\) variance. Indeed, (6) and (8) give

\[
0\le1-\frac{V_{N,\beta_c-t}(\psi)}{V_N}
\le C\epsilon_N(t),
\tag{11}
\]

so the ratio of the two normalizers tends to one under (10).

The coupling also gives an unconditional version without (H): it is enough that, for each envelope in a determining family, its thermal variance deficit divided by \(V_N\) tends to zero. The explicit modulus and powers in (9) are the conditional part.

## The missing overlap with a small correlation length

For \(1<p<3/2\), the available sharp-length estimate is

\[
L(\beta_c-t)\le Ct^{-\nu_*},
\qquad \nu_*:=\frac{5-2p}{2p}.
\tag{12}
\]

Here \(\nu_*\) denotes an upper-bound exponent, not the existence or value of a correlation-length critical exponent. This estimate certifies \(L(\beta_c-t_N)/N\to0\) if

\[
\frac{t_N^{-\nu_*}}{N}\longrightarrow0.
\tag{13}
\]

The stability estimate (9) certifies thermal approximation when \(N^{3-\theta}t_N^\alpha\to0\). These two sufficient conditions are incompatible, since

\[
(3-\theta)\nu_*-\alpha
=\frac{5(3-2p)}{2p}>0.
\tag{14}
\]

Equivalently, setting \(t_N=N^{-z}\), thermal approximation is certified for

\[
z>\frac{p(9-4p)}{3(p-1)(5-2p)},
\]

whereas (13) holds for \(z<2p/(5-2p)\). There is a strict gap. This does not prove that the actual approximation and length regimes cannot overlap: both are one-sided estimates and may be far from sharp.

At \(p=3/2\), the powers meet but the logarithms still separate the available bounds. The two sufficient conditions become

\[
N^{3/2}t_N\log(e/t_N)\longrightarrow0
\quad\text{and}\quad
\frac{N^{3/2}t_N}{\log(e/t_N)}\longrightarrow\infty,
\tag{15}
\]

respectively. They cannot both hold. Thus the present estimates do not justify replacing the critical field by a field whose correlation length is already negligible on the observation scale. Nor does thermal comparison by itself compare two geometric scales at criticality. A limiting law for the near-critical family in (10) remains a separate construction problem.

## A finite Ising check on a thermal ratio sign

Even a proposed thermal monotonicity of normalized geometric variance ratios requires additional structure. Consider the nearest-neighbor three-site chain at positions \(e_1,e_1+e_2,e_2\), with \(\rho=\tanh\beta\). Gaussian smearing gives weights proportional to \((1,q,1)\), with \(0<q<1\), so its variance after removing the common weight is

\[
V_\rho(q)=q^2+4\rho q+2+2\rho^2.
\]

Increasing the spatial scale by \(\sqrt2\) replaces \(q\) by \(\sqrt q\). The removed common weights have zero thermal derivative. Consequently the thermal logarithmic derivative of the variance ratio is

\[
(1-\rho^2)\left[
\frac{4(\sqrt q+\rho)}{V_\rho(\sqrt q)}
-\frac{4(q+\rho)}{V_\rho(q)}
\right].
\tag{16}
\]

At \(\rho=1/2\), this equals \(16/245>0\) for \(q=1/4\), and \(-3240/3486553<0\) for \(q=81/100\). Thus GKS positivity of each unnormalized variance derivative does not fix the derivative of their ratio. This finite example does not rule out a theorem specific to the infinite critical cubic model.

## Scope and review

The new useful comparison is the FK martingale coupling: for ordered Ising couplings, closeness of appropriate two-point sums controls the full normalized law. It supplies a rigorous thermal approximation and a covariance-based criterion for transferring a future near-critical construction to criticality. It does not establish a Cauchy estimate between critical geometric scales, regular variation of the critical normalization, uniqueness of a limiting law, or the constant amplitude required by the target.

An independent agent checked the coupling, both spin marginals, the infinite-volume passage, the thermal modulus, and the non-overlap algebra. A second agent supplied the finite thermal-sign countercheck, whose rational values were independently reproduced. A complete-note review by the research lead passed the martingale and envelope calculation, both limiting passages, the normalization and moment transfer, and the power and logarithmic window comparison.
