# Normalization countercheck

This note tests the normalization and uniqueness implications in [the compactness route](compactness-route.md). It constructs comparison lattice fields satisfying stationarity, spin-flip symmetry, nonnegative covariance, association, Gaussian pairing bounds, and coordinate reflection positivity for observables in an open lattice half-space. One has a unique nonzero variance-normalized scaling limit but needs a logarithmic factor in its normalization. Another has an explicit circle of normalized subsequential limits and a log-periodic normalization.

These are Gaussian comparison fields, **not** nearest-neighbor Ising spins. Their site variables are unbounded, and no nearest-neighbor Gibbs representation is claimed. They do not disprove the exact problem. They identify what the cited covariance, association, positivity, and compactness estimates alone cannot establish. All calculations below are explicit; the interval of powers is chosen to respect the coarse exponent window currently relevant to the Ising investigation.

## Positive-mass construction

Fix

\[
 1<p<\frac32,
 \qquad \Delta=\frac p2,
 \qquad \kappa=3-\frac p2.
\]

For a positive function \(w\), define, for \(r>0\),

\[
 K_w(r)=\frac1{4\pi r}\int_0^\infty m^{p-2}w(m)e^{-mr}\,dm.
 \tag{1}
\]

The two choices used below are

\[
 w_{\log}(m)=\log(e+m^{-1}),
 \qquad
 w_{\mathrm{per}}(m)=1+\varepsilon\cos(\omega\log m),
 \quad0<\varepsilon<1,\quad\omega>0.
 \tag{2}
\]

Each \(K_w\) is a positive mixture of three-dimensional massive free covariances \(e^{-m|x|}/(4\pi|x|)\). Its Fourier quadratic form is

\[
 Q_w(f,f)=\frac1{(2\pi)^3}\int_0^\infty m^{p-2}w(m)
 \int_{\mathbb R^3}\frac{|\widehat f(q)|^2}{|q|^2+m^2}\,dq\,dm\ge0.
 \tag{3}
\]

This is finite and continuous for Schwartz \(f\). At small \(m\), bound the inner integral by \(\int |\widehat f(q)|^2|q|^{-2}\,dq\), finite in three dimensions; the remaining mass integral is finite because \(p>1\), including the logarithmic weight. At large \(m\), bound the inner integral by \(m^{-2}\|\widehat f\|_2^2\); the remaining mass integral is finite because \(p<3\). Thus \(Q_w\) is the covariance of a real centered Gaussian random tempered distribution \(H_w\).

Positive mass superpositions are the usual generalized-free-field construction; see [Dütsch–Rehren, Section 1, equation (1.1)](https://arxiv.org/pdf/math-ph/0209035). Here (1)–(3) specify the Euclidean construction completely.

### Reflection positivity

For a positive-time test \(f\), the massive covariance satisfies

\[
 Q_m(\theta f,f)=\int_{\mathbb R^2}\frac{dk}{(2\pi)^2}
 \frac1{2\sqrt{|k|^2+m^2}}
 \left|\int_0^\infty e^{-t\sqrt{|k|^2+m^2}}\widehat f(t,k)\,dt\right|^2\ge0.
\]

Integrating against \(m^{p-2}w(m)\,dm\) preserves positivity. Gaussian covariance reflection positivity implies polynomial reflection positivity by the positive-semidefinite exponential-matrix argument given in [the formulation audit](formulation-audit.md). This argument uses the positive spectral weight, rather than an assumption that every nonnegative radial covariance is reflection positive.

### A finite-variance lattice field

Choose a nonnegative radial \(\rho\in C_c^\infty(\mathbb R^3)\), supported in the ball of radius \(1/4\), with \(\int\rho=1\). Put \(\rho_x(z)=\rho(z-x)\), and define

\[
 v_w=Q_w(\rho,\rho)>0,
 \qquad Z_x=v_w^{-1/2}H_w(\rho_x),\quad x\in\mathbb Z^3.
 \tag{4}
\]

Then \(\mathbb E Z_x^2=1\), and

\[
 G_w(x)=\mathbb E Z_0Z_x
 =v_w^{-1}\iint\rho(u)\rho(v)K_w(|x+u-v|)\,du\,dv\ge0.
 \tag{5}
\]

The field is stationary, invariant under signed coordinate permutations, and spin-flip symmetric. Reflection through a coordinate lattice plane is positive on the **open-half algebra**: if \(x_1\ge1\), the test \(\rho_x\) is supported in positive time, while radiality ensures that reflection commutes with \(x\mapsto\rho_x\). Every observable involving these strictly positive lattice sites is therefore an observable in the positive continuum half-space. This is exactly the algebra needed for the positive-open-time OS smearings in the compactness argument. It does not claim reflection positivity for an enlarged algebra that also uses sites on \(x_1=0\): their mollifiers cross the plane. The same support argument does give bond-plane positivity for reflection \(x_1\mapsto1-x_1\), with positive sites \(x_1\ge1\).

All its even spin-product moments are nonnegative Wick sums, including repeated sites. In particular the pairing inequality used by the compactness argument holds with equality, and every fourth truncated moment is zero. Association follows from the entrywise nonnegative Gaussian covariance. A direct verification is useful: interpolate a joint Gaussian pair \((U_t,V_t)\) with identical covariance \(C\) in each block and cross covariance \(tC\). For smooth bounded increasing \(F,G\), Gaussian differentiation gives

\[
 \frac d{dt}\mathbb E[F(U_t)G(V_t)]
 =\sum_{i,j}C_{ij}\mathbb E[\partial_iF(U_t)\partial_jG(V_t)]\ge0.
\]

At \(t=0\) the blocks are independent; at \(t=1\) they coincide. Approximation gives association. This is also the content of [Pitt's Gaussian association theorem](https://doi.org/10.1214/aop/1176993872).

For \(N>3\), stationarity and \(\mathbb E|Z_0|<\infty\) give

\[
 \mathbb E\sum_x(1+|x|)^{-N}|Z_x|<\infty.
\]

Thus, on one event of probability one, all the lattice Schwartz sums below define tempered distributions. This replaces the deterministic bounded-spin estimate that is unavailable for Gaussian sites.

## Unique limit with a logarithm

Take \(w=w_{\log}\). Substituting \(s=mr\) in (1) gives

\[
 K_{\log}(r)=\frac{r^{-p}}{4\pi}
 \int_0^\infty s^{p-2}e^{-s}\log(e+r/s)\,ds.
\]

For \(r\to\infty\), divide the integral by \(\log r\). Its integrand tends to \(s^{p-2}e^{-s}\). Dominated convergence follows by separating \(s<1\) and \(s\ge1\), using the integrability of \(s^{p-2}|\log s|\) at zero and exponential decay at infinity. Hence

\[
 K_{\log}(r)\sim\frac{\Gamma(p-1)}{4\pi}r^{-p}\log r,
 \qquad
 G_{\log}(x)\sim A|x|^{-p}\log|x|,
 \quad
 A=\frac{\Gamma(p-1)}{4\pi v_{\log}}>0.
 \tag{6}
\]

The second asymptotic follows uniformly in direction because the shifts \(u-v\) in (5) are bounded and \(r^{-p}\log r\) is unchanged to relative error \(o(1)\) under bounded shifts. There is also a global bound

\[
 0<G_{\log}(x)\le C(1+|x|)^{-p}\log(e+|x|).
 \tag{7}
\]

For \(0<a<e^{-1}\), define

\[
 Y_a(f)=a^{3-p/2}[\log(1/a)]^{-1/2}
 \sum_xZ_x f(ax).
 \tag{8}
\]

These fields converge in law, without subsequence extraction, to the centered Gaussian field with covariance

\[
 Q_\infty(f,g)=A\iint f(z)g(w)|z-w|^{-p}\,dz\,dw.
 \tag{9}
\]

Here is a direct verification. Replace the covariance sum by an integral over lattice cells. For distinct \(z,w\), (6) gives

\[
 \frac{a^{-p}}{\log(1/a)}
 G_{\log}(\lfloor z/a\rfloor-\lfloor w/a\rfloor)
 \longrightarrow A|z-w|^{-p}.
 \tag{10}
\]

The cell geometry makes \(a(1+|\lfloor z/a\rfloor-\lfloor w/a\rfloor|)\) comparable to \(a+|z-w|\). Bound (7), together with

\[
 \frac{\log(e+r/a)}{\log(1/a)}
 \le 1+\log(e+r)\qquad(0<a\le e^{-1}),
\]

therefore supplies an integrable envelope of the form

\[
 C|z-w|^{-p}[1+\log(e+|z-w|)]
\]

against any pair of Schwartz envelopes. Its local singularity is integrable because \(p<3\). Dominated convergence proves (9). Gaussian characteristic functionals now converge pointwise to \(\exp[-Q_\infty(f,f)/2]\). This functional is continuous at zero; the strong-\(\mathcal S'\) Lévy theorem cited in [the compactness route](compactness-route.md) gives the asserted law convergence. Wick's formula gives convergence of all moments on this same full limit.

Fix the nonnegative compact normalization test \(\psi\) of that route, and set

\[
 V_a=\operatorname{Var}\!\left(\sum_xZ_x\psi(ax)\right),
 \qquad b_a=V_a^{-1/2}.
\]

Equations (8)–(9) imply

\[
 V_a\sim a^{-6+p}\log(1/a)Q_\infty(\psi,\psi),
 \qquad
 b_a\sim Q_\infty(\psi,\psi)^{-1/2}
 a^\kappa[\log(1/a)]^{-1/2}.
 \tag{11}
\]

Thus the variance-normalized law has a unique nonzero limit and

\[
 \frac{b_{\lambda a}}{b_a}\longrightarrow\lambda^\kappa
 \quad\text{for every }\lambda>0.
 \tag{12}
\]

Nevertheless \(b_a/a^\kappa\to0\), not to a positive constant. In fact **no pure-power normalization gives a finite nonzero Gaussian limit** in this example. With an arbitrary candidate exponent \(\delta\), the variance of \(c a^{3-\delta}\sum_xZ_x\psi(ax)\) is asymptotic to

\[
 c^2Q_\infty(\psi,\psi)a^{p-2\delta}\log(1/a).
\]

It tends to zero for \(\delta<p/2\), and diverges for \(\delta\ge p/2\). A centered Gaussian scalar with diverging variance is not tight. The zero-variance case produces only the zero field, by the same covariance bounds.

This is a direct counterexample to the inference “a unique variance-normalized limit forces a positive constant pure-power amplitude.” The limiting Gaussian field in (9) even has full Euclidean and Möbius covariance and clustering; the defect is in the normalization of its lattice approximants. It is also a counterexample to extracting the desired constant amplitude from ratio regular variation alone.

## A log-periodic family

Take \(w=w_{\mathrm{per}}\). The Mellin integral is explicit:

\[
 K_{\mathrm{per}}(r)=\frac{\Gamma(p-1)}{4\pi}r^{-p}
 \left[1+\operatorname{Re}\!\left(D e^{-i\omega\log r}\right)\right],
 \qquad
 D=\varepsilon\frac{\Gamma(p-1+i\omega)}{\Gamma(p-1)}.
 \tag{13}
\]

The Gamma function has no zeros, so \(D\ne0\). Its integral representation gives \(|D|\le\varepsilon<1\), consistent with positivity of the original mass weight. Convolution by the fixed mollifier changes the large-distance kernel by \(O(|x|^{-p-1})\), because the radial derivative of (13) is \(O(r^{-p-1})\). Consequently

\[
 G_{\mathrm{per}}(x)=A r^{-p}
 \left[1+\operatorname{Re}\!\left(D e^{-i\omega\log r}\right)\right]
 +O(r^{-p-1}),\quad r=|x|\to\infty,
 \quad A=\frac{\Gamma(p-1)}{4\pi v_{\mathrm{per}}}.
 \tag{14}
\]

For each phase \(\theta\in\mathbb R/(2\pi\mathbb Z)\), choose meshes with \(\omega\log a_j\to\theta\) modulo \(2\pi\). The pure-power fields \(a_j^\kappa\sum_xZ_x f(a_jx)\) converge to a Gaussian field with covariance kernel

\[
 C_\theta(r)=A r^{-p}
 \left[1+\operatorname{Re}\!\left(D e^{i\theta}e^{-i\omega\log r}\right)\right].
 \tag{15}
\]

The proof is the same cell dominated-convergence calculation as before, now with the simpler envelope \(C|z-w|^{-p}\). Every phase is attained, for example by \(a_j=\exp((\theta-2\pi j)/\omega)\).

Let

\[
 W(\theta)=\iint\psi(z)\psi(w)C_\theta(|z-w|)\,dz\,dw>0.
\]

For the variance normalization,

\[
 b_a=a^\kappa W(\omega\log a)^{-1/2}[1+o(1)],
 \tag{16}
\]

and the normalized subsequential covariance is \(C_\theta/W(\theta)\). The error in (16) tends to zero along all meshes: otherwise select a contradicting sequence and then a convergent phase subsequence, where the already proved covariance convergence applies.

The normalized kernels for distinct phases are distinct. If \(C_{\theta_1}/W(\theta_1)=C_{\theta_2}/W(\theta_2)\), compare coefficients of the linearly independent functions \(1\), \(\cos(\omega\log r)\), and \(\sin(\omega\log r)\) after multiplying by \(r^p\). The constant coefficient first gives \(W(\theta_1)=W(\theta_2)\), and the other two then give \(\theta_1=\theta_2\) modulo \(2\pi\). Thus the normalized cluster set is an actual circle of different laws.

To ensure that the normalization itself oscillates, choose \(\omega>0\) sufficiently small after fixing \(\psi\). Indeed,

\[
 J_\psi(\omega)=\iint\psi(z)\psi(w)|z-w|^{-p-i\omega}\,dz\,dw
\]

is continuous at zero and \(J_\psi(0)>0\). Therefore \(J_\psi(\omega)\ne0\) for all sufficiently small \(\omega\), and \(W(\theta)\) is nonconstant. In that case, for every dilation \(\lambda\) with \(\omega\log\lambda\notin2\pi\mathbb Z\),

\[
 \frac{b_{\lambda a}}{b_a}
 =\lambda^\kappa
 \sqrt{\frac{W(\omega\log a)}{W(\omega\log a+\omega\log\lambda)}}[1+o(1)]
\]

has no limit. Indeed, a constant ratio \(W(\theta)/W(\theta+\delta)\) would have to equal one by integrating the resulting identity over a period; the nonzero single harmonic of \(W\) then forces \(\delta\in2\pi\mathbb Z\). Dilation acts on the cluster circle by a phase rotation. Compactness and connectedness of the cluster set do not force a common fixed law under every dilation or a singleton.

## Compatibility with the coarse estimate

In both examples \(G_w(x)\to0\), so the Gaussian lattice laws cluster. Every subsequential continuum kernel displayed above also decays to zero; Wick's formula proves clustering at every order. The examples do not hide a global random-amplitude mixture.

Since \(1<p<3/2\), their tails also satisfy, for suitable positive constants and all sufficiently large \(|x|\),

\[
 c(1+|x|)^{-3/2}\le G_w(x)\le C(1+|x|)^{-1}.
\]

Their bubble sums diverge, their box susceptibilities lie within the corresponding coarse powers, and their normalization exponent \(\kappa\) lies in \((9/4,5/2)\). Thus these broad bounds do not exclude either mechanism. This statement concerns compatibility with the displayed estimates; it makes no claim that the full collection of nearest-neighbor Ising identities is satisfied.

The logical separation is now explicit:

* The logarithmic model has a unique normalized limit and regular variation, but lacks a positive constant pure-power amplitude.
* The log-periodic model has compact normalized subsequences and all the listed covariance/positivity bounds, but lacks uniqueness and generally lacks regular variation.
* Excluding these mechanisms for the specified Ising state requires an additional model-specific argument. Neither comparison is an exact-model negation.
