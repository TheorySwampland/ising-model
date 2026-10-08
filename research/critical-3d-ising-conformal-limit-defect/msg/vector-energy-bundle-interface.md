# Vector contact field through a finite energy bundle

Research date: 2026-10-08. The actual two-component straight-defect probe is an exact linear combination of four transverse bond energies per longitudinal slice. This note records that interface and the resulting joint distribution argument. The proved [finite-bundle response theorem](../work/finite-bundle-response.md) supplies a diffuse-score limit for the entire energy bundle in arbitrary real directions. Together these identify the joint Gaussian contact field. Separate scalar limits are not substituted for the bundle input.

## Four fixed bond types

Work in the single canonical straight-defect state \(\mu_\eta\) of [vector-response.md](../work/vector-response.md). At longitudinal coordinate \(k\), write

\[
A_k=(0,0,k),\quad B_k=(1,0,k),\quad
C_k=(0,1,k),\quad D_k=(1,1,k).
\tag{1}
\]

The four unordered bonds and energies are

\[
\begin{array}{c|c|c|c}
\nu& e_\nu(k)&E_\nu(k)&\eta_{e_\nu(k)}\\ \hline
R&B_kD_k&\sigma_{B_k}\sigma_{D_k}&-1\\
L&A_kC_k&\sigma_{A_k}\sigma_{C_k}&+1\\
B&A_kB_k&\sigma_{A_k}\sigma_{B_k}&+1\\
T&C_kD_k&\sigma_{C_k}\sigma_{D_k}&+1.
\end{array}
\tag{2}
\]

Thus \(R,L\) are the \(y\)-oriented bonds at \(x=1,0\), and \(B,T\) are the \(x\)-oriented bonds at \(y=0,1\). These are four distinct bond-translation orbits under \(k\mapsto k+1\). Every longitudinal endpoint offset is zero. Bonds at the same slice share plaquette corners; bonds at different slices have no common endpoint. A bundle theorem must therefore allow repeated endpoint copies and mixed transverse bond orientations. There are no repeated physical bonds in this application.

Put

\[
s=\sinh(2\beta_c),\qquad
q_0=\mu_\eta\!\left(e^{-2\beta_c\eta_e\sigma_{\partial e}}\right),
\qquad b=\frac{s}{2q_0}>0.
\tag{3}
\]

The value \(q_0\) is the same on all four bond types and all slices by the compensated square symmetries. It is bounded between \(e^{-2\beta_c}\) and \(e^{2\beta_c}\). Expanding the elementary insertion as
\(e^{-2\beta_c\eta E}=\cosh(2\beta_c)-\eta sE\)
gives the exact identities

\[
\boxed{
V_x(k)=b[E_R(k)+E_L(k)],\qquad
V_y(k)=b[E_B(k)-E_T(k)].
}
\tag{4}
\]

These are identities of observables in the same fixed state \(\mu_\eta\). They involve neither a quotient of random observables nor a change of the source law. The normalization \(q_0\), and hence \(b\), is held fixed when a score is tilted or differentiated. Recomputing the normalization at the tilted coupling would define a different observable.

If \(a_0=(\cosh(2\beta_c)-q_0)/s\), the common insertion mean gives

\[
\mu_\eta E_R=-a_0,\qquad
\mu_\eta E_L=\mu_\eta E_B=\mu_\eta E_T=a_0.
\tag{5}
\]

Consequently (4) is also exactly the same linear combination of the four individually centered energies. In arbitrary finite free approximants the symmetry need not hold, so use individually centered finite-volume energies there and pass to the canonical state. No zero mean or transverse isotropy is imposed on a nonsymmetric approximating box.

## Exact covariance at every separation

The symmetries used here are spatial transformations combined with their compensating gauge transformations. In the branch convention (2), reflection \(x\mapsto1-x\), with gauge sign \(-1\) above \(y=1/2\), changes \(V_x\) to \(-V_x\) and fixes \(V_y\). Reflection \(y\mapsto1-y\) fixes \(V_x\) and changes \(V_y\) to \(-V_y\). A compensated quarter-turn acts as \((V_x,V_y)\mapsto(V_y,-V_x)\). Canonical uniqueness makes these state symmetries; their overall spin-sign ambiguity is irrelevant for the even energy observables.

These identities imply, for every \(k,l\in\mathbb Z\),

\[
\boxed{
\mu_\eta V_i(k)=0,\qquad
\operatorname{Cov}_{\mu_\eta}(V_i(k),V_j(l))
=\delta_{ij}C(|k-l|).
}
\tag{6}
\]

The cross covariance vanishes also at contact. Longitudinal stationarity and commutativity give evenness of the same-component kernel. The restriction to distinct slices in the deformation-ratio formula of the source note does not restrict (6).

The previously proved spectral and spatial estimates give

\[
C(0)=\frac{s^2}{2q_0^2}>0,\qquad
C(n)\ge0,\qquad C(n)=O(n^{-2}),
\]

\[
\chi=\sum_{n\in\mathbb Z}C(|n|)\in(0,\infty).
\tag{7}
\]

Only summability and this positive finite intensity are needed in the covariance limit below. No identification of the full slice process as Markov is used.

## Bundle input

Index the four energies by \((k,\nu)\in\mathbb Z\times\{R,L,B,T\}\). The [finite-bundle theorem](../work/finite-bundle-response.md), with its [independent full review](finite-bundle-response-review.md), proves the following statement for a fixed finite collection of distinct bond-translation orbits, including coincident endpoint copies: for critically dominated signed baselines and real arrays \(d_n\),

\[
\sup_n\|d_n\|_2<\infty,\qquad
\|d_n\|_\infty\to0,\qquad
\operatorname{Var}(X_{d_n})\to v,
\tag{8}
\]

imply \(X_{d_n}\Rightarrow N(0,v)\), where

\[
X_d=\sum_{k,\nu}d(k,\nu)
[E_\nu(k)-\mu E_\nu(k)].
\]

The real directions are arbitrary; they need not define admissible alternative coupling fields. This qualification matters here. Already the two coefficients of \(V_x\) have the same sign on bonds whose baseline couplings are saturated at opposite signs. An inward-only score theorem would not generally apply.

The theorem also supplies locally uniform complex Laplace convergence and uniform exponential bounds for the diffuse arrays. These establish the stronger joint exponential conclusion below. The scalar single-row theorem alone would not establish (8) for this bundle.

## Linear combination and variance limit

Let \(F_x,F_y\) be real Schwartz functions, and let \(a\downarrow0\) through arbitrary positive mesh sizes. Define

\[
S_a=\sqrt a\sum_k
[F_x(ak)V_x(k)+F_y(ak)V_y(k)].
\tag{9}
\]

Its exact energy-bundle coefficients, in the order \((R,L,B,T)\), are

\[
d_a(k,\cdot)=b\sqrt a\,
(F_x(ak),F_x(ak),F_y(ak),-F_y(ak)).
\tag{10}
\]

There is no longitudinal shift or gauge-dependent random coefficient. In particular,

\[
\|d_a\|_2^2
=2b^2a\sum_k[F_x(ak)^2+F_y(ak)^2],
\qquad
\|d_a\|_\infty
\le b\sqrt a\max_i\|F_i\|_\infty\to0.
\tag{11}
\]

The square norm is uniformly bounded by the usual cellwise sampling estimate. Equation (6) gives

\[
\operatorname{Var}(S_a)
=\sum_{i\in\{x,y\}}\sum_{n\in\mathbb Z}C(|n|)
\left[a\sum_kF_i(ak)F_i(a(k+n))\right].
\tag{12}
\]

For fixed \(n\), the bracket tends to \(\int F_i^2\) by sampling and translation continuity. Its absolute value is at most \(a\sum_kF_i(ak)^2\), uniformly bounded independently of \(n,a\), by Cauchy–Schwarz. Summability in (7) therefore proves

\[
\operatorname{Var}(S_a)
\longrightarrow\chi(\|F_x\|_2^2+\|F_y\|_2^2).
\tag{13}
\]

Thus every real linear combination needed for the joint limit meets the hypotheses of the bundle theorem. For any finite family of component-labeled tests \((i_r,f_r)\) and real coefficients \(u_r\), take
\(F_i=\sum_{r:i_r=i}u_rf_r\).
This is the Cramér–Wold step for the mixed vector, not an inference from two separate scalar limits.

## Joint distribution consequence

Applying the finite-bundle input (8), the finite-dimensional evaluations of

\[
\mathsf Z_a^{\,i}=\sqrt a\sum_kV_i(k)\delta_{ak}
\]

converge jointly to a centered Gaussian pair with covariance

\[
\mathbb E[\mathsf W_i(f)\mathsf W_j(g)]
=\delta_{ij}\chi\int f(x)g(x)\,dx.
\tag{14}
\]

In particular the two limiting white noises are independent. Independence follows from the proved joint Gaussian law and its block-diagonal covariance; zero cross covariance alone would not suffice.

The existing [distribution theorem](../work/line-distribution-limit.md) already gives joint tightness in \(\mathcal H_{-3}\times\mathcal H_{-3}\), using a common uniform \(\mathcal H_{-2}\) bound. The product Hilbert space is separable, and its finite Hermite-coordinate laws determine its Borel probability law. The mixed finite-dimensional limit therefore identifies every tight subsequential limit as the pair in (14). Applying the argument to every sequence \(a_n\downarrow0\) gives the full mesh-family convergence in the product Hilbert space, and hence in the strong dual \(\mathcal S'(\mathbb R)^2\).

The same existing distribution theorem supplies uniform moments of every finite order of the product \(\mathcal H_{-2}\) norm. It follows that every mixed product of component-labeled Schwartz evaluations is uniformly integrable. Once (14) is obtained from the bundle theorem, all its mixed moments pass to the Gaussian Wick formula:

\[
\lim_{a\downarrow0}\mathbb E\prod_{r=1}^{2m}\mathsf Z_a^{\,i_r}(f_r)
=\sum_{\pi\ {\rm pairing}}
\prod_{\{r,s\}\in\pi}
\left[\delta_{i_ri_s}\chi\int f_r f_s\right].
\tag{15}
\]

Odd mixed moments tend to zero. Every finite positive moment of the product \(\mathcal H_{-3}\) norm also converges, by the higher uniform moments and continuity of that norm.

Every fixed-mesh Schwartz evaluation is a bounded random variable: its absolute value is at most \(\sqrt a\,\|V_i\|_\infty\sum_k|f(ak)|<\infty\). Thus its finite-family joint moment generating function is entire before taking a limit. Apply the bundle theorem's uniform all-real Laplace bounds for diffuse bounded-square-mass arrays to the real coefficients in (10). For a finite test family, Hölder gives uniform exponential integrability of the sum of the absolute evaluations at every fixed parameter. Joint weak convergence then gives locally uniform convergence of the entire joint moment generating functions, together with every exponentially weighted mixed polynomial moment. This stronger passage uses the exponential bundle input, rather than the old folded polynomial bound alone.

## Scope and review

The finite-energy interface resolves no infinite-slice Markov or conditional halfspace-uniqueness question. The bundle theorem gives the joint contact law without that premise. It changes neither the absence of a shape Ward identification nor the non-tightness of pure elementary displacement normalization, and it says nothing about Gaussianity of the original three-dimensional bulk spin field.

The exact four-energy identity, compensated gauge action, and all-separation covariance interface were checked independently by two readers against the actual vector and joint-limit notes. The [independent application review](vector-energy-bundle-interface-review.md) checks the full deduction from the explicit bundle input. That input is now proved and has passed the separate [finite-bundle review](finite-bundle-response-review.md), including the four distinct plaquette-side orbits used here. The joint-limit conclusion is therefore unconditional within the stated lattice setting.
