# FK boundary prediction

This note isolates an exact bound for prediction from the whole boundary of a cube. It gives a concrete sufficient input beyond the white-tangent domain-transfer theorem: the squared spin mass carried by FK clusters that reach the boundary must vanish. The existing free/full covariance comparison does not establish this input.

The later [conditional-white theorem](fk-conditional-white-noise.md) proves Gaussian white noise conditional on the whole FK geometry from covariance collapse alone. It extends the criterion below to bounded Lipschitz bulk observables through an exact nonlinear boundary inequality. The boundary-attached squared-mass estimate itself remains additional.

The subsequent [reflected-current screen theorem](reflected-current-screen.md#white-sequence-consequence) proves conditional white-law concentration along a hypothetical white tangent, given every exterior spin of a cube, for fixed compactly supported bulk probes a positive macroscopic distance inside the cube. Its reflection/current argument does not establish the marked FK mass estimate below or concentration after jointly revealing FK geometry and exterior spins. The marked-mass criterion, absolute flux contraction, and white-endpoint exclusion remain open.

## Finite-volume identity and bound

Let a finite graph carry the zero-field ferromagnetic Ising measure with free boundary condition. In its Edwards–Sokal coupling, write \(\omega\) for the FK configuration and \(\mathcal C(\omega)\) for its open clusters. For disjoint vertex sets \(D,B\), real weights \(w_x\), and

\[
M=\sum_{x\in D}w_x\sigma_x,
\qquad
m_C=\sum_{x\in C\cap D}w_x,
\]

one has

\[
\begin{aligned}
\operatorname{Var}\bigl(\mathbb E[M\mid\sigma_B]\bigr)
&\leq
\operatorname{Var}\bigl(\mathbb E[M\mid\omega,\sigma_B]\bigr)\\
&=
\mathbb E_{\rm FK}
\sum_{C\in\mathcal C(\omega):\,C\cap B\ne\varnothing}m_C^2.
\tag{1}
\end{aligned}
\]

The first step is monotonicity of the norm of an orthogonal projection under enlargement of the conditioning sigma-field. Conditional on \(\omega\), each cluster has an independent fair sign \(\varepsilon_C\). Observing \(\sigma_B\) determines exactly the signs of the clusters meeting \(B\). Consequently,

\[
\mathbb E[M\mid\omega,\sigma_B]
=\sum_{C:\,C\cap B\ne\varnothing}m_C\varepsilon_C.
\tag{2}
\]

Its conditional mean given \(\omega\) is zero, and its conditional second moment is the sum in (1). In particular, the equality on the second line of (1) does not require nonnegative weights.

For nonnegative weights, the last expression is the nonnegative marked connectivity sum

\[
\mathcal A_D(w;B)
:=\sum_{x,y\in D}w_xw_y\,
\phi\bigl(x\leftrightarrow y,\ C(x)\cap B\ne\varnothing\bigr).
\tag{3}
\]

For signed weights, (1) also gives an upper bound by \(\mathcal A_D(|w|;B)\).

The reveal-more step is the linear-observable specialization of Galicza–Pete, [arXiv:2406.09232v2, Section 6.3, equation (6.10)](https://arxiv.org/html/2406.09232v2#S6.SS3). The primary source is archived at [SR2.revised.tex](../input/arxiv/2406.09232v2/source/SR2.revised.tex), lines 3520–3559. Equations (1)–(3) above include the direct proof so that their exact scope and inequality direction are explicit.

## Closed boundary and white tangent

For nearest-neighbor Ising, let \(D\subset\mathbb Z^3\) be finite and let

\[
B=\partial_{\rm ext}D
=\{z\notin D:\operatorname{dist}_1(z,D)=1\}.
\]

The spatial Markov property gives

\[
\mathbb E[M\mid\sigma_{D^c}]
=\mathbb E[M\mid\sigma_B].
\tag{4}
\]

The critical free state has an Edwards–Sokal coupling with no infinite FK cluster, by continuity of the critical magnetization. The same cluster-color proof therefore gives (1)–(4) directly in that state. All sums over \(x,y\) are finite.

Take a fixed bounded cube \(D_0\), a nonnegative test function \(f\) compactly supported in its interior, and lattice approximations \(D_N\) and \(B_N=\partial_{\rm ext}D_N\). Use the white-tangent normalization

\[
w_{N,x}=\frac{f(x/N)}{\sqrt{N^3\chi_N}},
\qquad
X_N(f)=\sum_{x\in D_N}w_{N,x}\sigma_x,
\qquad
\chi_N=\sum_{|z|_\infty\leq N}G(z).
\]

If, along the proposed white sequence,

\[
\mathcal A_{D_N}(w_N;B_N)\longrightarrow0,
\tag{5}
\]

then prediction of \(X_N(f)\) from the entire exterior tends to zero in \(L^2\). This concerns the linear spin smear; the argument does not by itself establish the analogous assertion for arbitrary nonlinear functions of the field.

Choose \(\delta>0\) below the \(\ell^\infty\) distance from \(\operatorname{supp}f\) to \(\partial D_0\). For all sufficiently large \(N\), a cluster contributing to (3) has \(\ell^\infty\) diameter at least \(\delta N\). Hence a stronger sufficient condition is

\[
\mathbb E_{\rm FK}
\sum_C
\left(\sum_{x\in C}w_{N,x}\right)^2
\mathbf1_{\{\operatorname{diam}_\infty C\geq\delta N\}}
\longrightarrow0.
\tag{6}
\]

This is a mass-weighted cluster-radius condition. White covariance convergence only gives, for nonnegative tests with separated supports,

\[
\mathbb E_{\rm FK}
\sum_C
\left(\sum_{x\in C}w^f_{N,x}\right)
\left(\sum_{y\in C}w^g_{N,y}\right)
\longrightarrow0.
\tag{7}
\]

Equation (7) controls products of mass in two separated regions. It does not supply a quantitative lower bound on the mass accumulated by a cluster between the support of \(f\) and the boundary it reaches. A thin connecting path is precisely the geometry that such a lower bound must handle. No implication from (7) to (5) or (6) is proved here.

## Why the domain covariance deficit is insufficient

There are two different quantities. Adding the exterior may join previously distinct interior FK clusters, increasing the variance of an interior spin sum. Observing the exterior can also reveal the sign of a cluster that merely attaches to the boundary. The latter need not produce any merger of interior clusters.

A one-edge Ising system makes this distinction exact. Let the graph have vertices \(u,v\), one coupling \(\beta>0\), \(D=\{u\}\), \(B=\{v\}\), and \(t=\tanh\beta\). Then

\[
\operatorname{Var}_{\{u,v\}}(\sigma_u)
-\operatorname{Var}^{\rm free}_{\{u\}}(\sigma_u)=0,
\qquad
\mathbb E[\sigma_u\mid\sigma_v]=t\sigma_v,
\qquad
\operatorname{Var}(\mathbb E[\sigma_u\mid\sigma_v])=t^2>0.
\tag{8}
\]

The FK edge is open with probability \(t\), so the upper bound (1) equals \(t\). Thus neither equality of the full and free interior covariance nor equality of their marginal laws forces small exterior prediction. This is a finite nearest-neighbor Ising check of that inference, not a counterexample to the critical \(\mathbb Z^3\) target.

The same inequality direction appears in total variance. The arbitrary-field covariance bound used in [white-tangent-domain-transfer.md](white-tangent-domain-transfer.md) gives, for a nonnegative spin sum,

\[
\mathbb E\operatorname{Var}(M\mid\sigma_B)
\leq\operatorname{Var}^{\rm free}_{D}(M).
\]

Therefore

\[
\operatorname{Var}(\mathbb E[M\mid\sigma_B])
\geq\operatorname{Var}(M)-\operatorname{Var}^{\rm free}_{D}(M),
\tag{9}
\]

which is a lower bound on the predictor variance. The established vanishing of the right-hand side along a white sequence gives no upper bound.

## Source scope and next estimate

Galicza–Pete Proposition 1.12, equivalently Proposition 6.2, bounds magnetization prediction from an independent random observation set by its maximum revealment times a ratio of third and second cluster-size moments. A deterministic boundary has maximum revealment one, so this result alone gives no small parameter. Theorem 1.10 excludes sparse reconstruction under strong spatial mixing; its stated Ising application is \(\beta<\beta_c\). Theorem 1.6 gives sparse reconstruction on transitive finite graphs when susceptibility diverges. It does not assert reconstruction from the prescribed boundary of a free cube. The respective source locations are lines 390–403, 465–470, 483–496, and 3583–3608 of the archived TeX.

The new usable criterion is (5), or its stronger radius form (6). It complements the free-boundary response criterion in [white-tangent-domain-transfer.md](white-tangent-domain-transfer.md); neither is presently bounded by the white-tangent hypothesis. Even proving (5) would settle a conditional-prediction limit, not by itself the absolute free-boundary flux estimate required to contradict the critical finite-size criterion. The numerical full-space response majorant discussed in that note remains an upper bound and supplies no lower bound on either actual response or actual predictor variance.

## Review

The root agent and the independent boundary-inequality reviewer checked the complete note against the archived primary source. Both reviews passed the projection direction, cluster-color identity, critical-state extension for fixed finite \(D,B\), diameter criterion, one-edge check, and total-variance direction. The root agent also independently verified the archive and extracted-file hashes. No absence-of-contact conclusion is claimed.
