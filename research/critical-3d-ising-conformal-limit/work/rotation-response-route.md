# Rotation response route

Written 2026-09-29 for the exact nearest-neighbor critical free state in [the problem](../input/problem.md). The result is conditional: the stipulated isotropic covariance limit implies strong convergence of its discrete first derivatives away from coincidence. An exact fourth-cumulant identity then leaves only a weighted angular response of the random-current connection probability, with an explicit error tending to zero. This decomposition alone does not prove that response vanishes.

Later update: the [point insertion theorem](point-operator-rotation.md#application-and-remaining-gap) resolves this last cancellation under the same full pure-power covariance convergence hypothesis, even without a unique field-law limit. Every field tangent then has a global Riesz covariance and a rotationally invariant fourth moment; compactness forces the full-family fourth Ward defect to vanish, and equation (11) below gives (12). The subsequent [endpoint-cluster bootstrap](higher-rotation-bootstrap.md) extends tangent rotation invariance and full-family Ward cancellation to every fixed moment order. The original decomposition and its proof are retained. Uniqueness and a positive connection-probability limit remain unproved.

## Result and input

Write \(p=2\Delta\in(1,2)\), \(G(x)=\mathbb E\sigma_0\sigma_x\), and, on \(a\mathbb Z^3\),

\[
C_a(ax)=c^2a^{-p}G(x),\qquad C(r)=|r|^{-p}.
\]

Assume the proposed second-moment convergence with its prescribed isotropic covariance. The [two-point regularity note](two-point-regularity.md) already proves, under precisely that assumption,

\[
C_a\longrightarrow C\quad\text{locally uniformly off }0,
\qquad
|C_a(r+ae_i)-C_a(r)|\le C_{\rho,R}a
\tag{1}
\]

on every fixed annulus \(\rho\le|r|\le R\), with a slightly larger annulus allowed on the right. Its unconditional source input is the nearest-neighbor positive spectral representation for the transverse test \((\delta_0+\delta_{x_\perp})/\sqrt2\):

\[
G(ne_i)+G(ne_i+x_\perp)=\int_0^\infty e^{-ns}\,d\mu_{x_\perp}(s),\qquad n>0.
\tag{2}
\]

The axial covariance has the same positive representation. In particular, both sequences in (2) are convex in \(n\). These statements follow first below criticality and pass to the specified critical free state through their finite correlation inequalities. The primary source is [Aizenman–Duminil-Copin, §5, especially the proof of Proposition 5.9](https://arxiv.org/abs/1912.07973), with exact formulas available in the [archived source](../input/arxiv/1912.07973v4/source/4D_triviality_June_2021_final.tex). No four-dimensional triviality assertion is used.

## Derivative improvement

Let \(D_{i,a}\) be the centered difference with denominator \(2a\). Then

\[
\boxed{
a^3\sum_{\substack{r\in a\mathbb Z^3\\\rho\le|r|\le R}}
|D_{i,a}C_a(r)-\partial_iC(r)|\longrightarrow0.
}
\tag{3}
\]

This improves the existing uniform convergence of values. Uniform convergence and a Lipschitz bound alone would not justify (3); the positive spectral representation supplies the extra convexity.

Here is a quantitative proof. Fix \(0<\delta<\rho/2\), and let

\[
\epsilon_a(\delta)=
\sup_{\substack{r\in a\mathbb Z^3\\\delta/2\le|r|\le R+1}}
|C_a(r)-C(r)|.
\]

Choose \(0<h<\min(\delta,\rho,1)/4\), \(a<h/2\), and \(\ell=a\lfloor h/a\rfloor\in[h/2,h]\). For a point with \(r_i=t\ge\delta\), keep \(r_\perp\) fixed and consider the two piecewise-linear convex functions on the positive coordinate axis whose lattice values are

\[
q_a(t)=C_a(te_i),\qquad
w_a(t)=C_a(te_i)+C_a(te_i+r_\perp).
\]

Their limits on the relevant interval are \(t^{-p}\) and \(t^{-p}+|te_i+r_\perp|^{-p}\). A centered slope of a convex sequence lies between its backward and forward secant slopes of length \(\ell\). Comparing these secants with those of their smooth limits gives

\[
\sup_{\substack{\rho\le|r|\le R\\r_i\ge\delta}}
|D_{i,a}C_a(r)-\partial_iC(r)|
\le C_p\delta^{-p-2}h+\frac{12\epsilon_a(\delta)}h.
\tag{4}
\]

Indeed, the function-value errors for \(q_a\) and \(w_a\) are at most \(\epsilon_a\) and \(2\epsilon_a\); divide their endpoint errors by \(\ell\ge h/2\), then subtract the two slope estimates. The second derivatives of their limits are bounded by \(C_p\delta^{-p-2}\). Coordinate reflection proves the same estimate for \(r_i\le-\delta\).

The omitted slab \(|r_i|<\delta\) has discrete volume at most \(C_R(\delta+a)\). Both derivatives there are uniformly bounded by (1), since the full displacement still stays at distance \(\rho\) from zero. Consequently

\[
a^3\sum_{\rho\le|r|\le R}
|D_{i,a}C_a(r)-\partial_iC(r)|
\le C_{\rho,R,p}
\left(\delta+a+\delta^{-p-2}h+\frac{\epsilon_a(\delta)}h\right).
\tag{5}
\]

Take \(a\downarrow0\), then \(h\downarrow0\), then \(\delta\downarrow0\). This proves (3). It also proves uniform derivative convergence on compact sets avoiding both the origin and the coordinate plane \(r_i=0\).

For rotations in the first two coordinates, define

\[
\ell_a=r_1D_{2,a}-r_2D_{1,a}.
\]

Since \((r_1\partial_2-r_2\partial_1)C=0\), (3) implies

\[
\|\ell_a C_a\|_{L^1_{a}(\rho\le|r|\le R)}\longrightarrow0.
\tag{6}
\]

This is still conditional on the isotropic covariance limit. Convexity does not establish that isotropic limit in the first place.

## Tangent-profile consequence

The same argument has an unconditional regularity consequence for the profiles already constructed in [the two-point note](two-point-regularity.md#compactness-without-an-exponent). Let

\[
\chi_N=\sum_{|x|_\infty\le N}G(x),\qquad
H_N(x/N)=\frac{N^3}{\chi_N}G(x).
\]

Along any subsequence on which their interpolants converge locally uniformly off zero to \(H\), the existing gradient bound makes \(H\) locally Lipschitz there. Extend each centered lattice derivative of \(H_N\) constantly over its mesh cell. Then, for every finite \(q\ge1\), these extended derivatives converge to the weak derivatives of \(H\) in \(L^q_{\mathrm{loc}}(\mathbb R^3\setminus\{0\})\).

To prove this, work away from the coordinate plane for the derivative in question. The axial profile and its sum with a fixed transverse slice are convex after piecewise-linear interpolation, and converge locally uniformly. At almost every point their limiting one-dimensional derivatives exist. Squeezing the centered slopes at approaching mesh points between fixed-width secants, first passing to the subsequential limit and then shrinking the secant width, identifies the limiting derivative. Continuity in the transverse coordinate, together with local uniform convergence, justifies using the approaching mesh transverse coordinates in this argument. The exceptional set has measure zero by one-dimensional differentiability of convex functions and Fubini. Subtracting the axial derivative gives the derivative of \(H\). The unconditional uniform gradient bound on every punctured compact set then gives dominated convergence in every finite \(L^q\). Piecewise constant extension avoids evaluating an almost-everywhere-defined weak derivative on the lattice itself.

This improves compactness of the gradients along each chosen tangent subsequence. It does not identify a unique tangent profile, its homogeneity, or its rotational invariance.

## Exact fourth-cumulant response

Choose four smooth compact tests with pairwise separated supports. Put \(z_i=ax_i\),

\[
F(z_1,z_2,z_3,z_4)=\prod_{i=1}^4f_i(z_i),\qquad
H_a=C_a(z_2-z_1)C_a(z_4-z_3).
\]

Let \(\Pi_a(z_1,z_2,z_3,z_4)\in[0,1]\) be the connection probability from the [current identity](non-gaussian-route.md#exact-current-identity). It is defined as the limit of free finite-box probabilities, or equivalently by the ratio of infinite-volume correlations. The switching lemma gives the exact integrated identity

\[
\kappa_{4,a}(f_1,f_2,f_3,f_4)
=-2a^{12}\sum F H_a\Pi_a.
\tag{7}
\]

Use the uncut lattice rotation on tests,

\[
B_af(z)=z_1D_{2,a}f(z)-z_2D_{1,a}f(z),\qquad
\mathscr B_a=\sum_{i=1}^4
\left(z_{i1}D_{i2,a}-z_{i2}D_{i1,a}\right).
\]

Both are skew under lattice summation: each coefficient is independent of the differentiated coordinate. Compact test support removes every boundary term. Define

\[
\mathcal D_{4,a}=
\sum_{i=1}^4\kappa_{4,a}(f_1,\ldots,-B_af_i,\ldots,f_4).
\]

An exact discrete product identity yields

\[
\boxed{
\mathcal D_{4,a}
=-2a^{12}\sum F H_a\mathscr B_a\Pi_a
-2a^{12}\sum F\Pi_a\mathscr B_aH_a
+E_a,
\qquad |E_a|\le C_fa.
}
\tag{8}
\]

The bound uses (1), but requires no regularity of \(\Pi_a\). For completeness, write \(\delta^+g=g(\cdot+ae_{i\mu})-g\) and \(D^+g=\delta^+g/a\). With \(v_{i1}=-z_{i2}\), \(v_{i2}=z_{i1}\), the exact remainder is

\[
E_a=a^{12}\sum_{i=1}^4\sum_{\mu=1}^2\sum
D^+_{i\mu}(Fv_{i\mu})\,
\delta^+_{i\mu}H_a\,
\delta^+_{i\mu}\Pi_a.
\tag{9}
\]

To verify it, the centered-difference product remainder is

\[
D(H\Pi)-\Pi DH-H D\Pi
=\frac{\delta^+H\delta^+\Pi-\delta^-H\delta^-\Pi}{2a}
=\frac12D^-(\delta^+H\delta^+\Pi),
\]

where \(\delta^-g=g(\cdot-ae)-g\) in the middle expression, and \(D^-J=[J-J(\cdot-ae)]/a\) in the last. Summing this difference by parts proves (9). On a fixed small neighborhood of the four supports, \(|\delta^+H_a|\le C_fa\), \(|\delta^+\Pi_a|\le1\), and \(D^+(Fv)\) is uniformly bounded. The normalized volume of that neighborhood is bounded, proving the error estimate.

The covariance term has additional cancellation:

\[
\mathscr B_aH_a
=C_a(z_4-z_3)\ell_aC_a(z_2-z_1)
+C_a(z_2-z_1)\ell_aC_a(z_4-z_3).
\tag{10}
\]

There is no product remainder in (10), since the two factors involve disjoint pairs of variables. Their displacements stay in fixed annuli, so (6) kills this term even when multiplied by the arbitrary bounded function \(\Pi_a\). More quantitatively, suitable annuli and the same parameters as in (5) give

\[
\boxed{
\left|\mathcal D_{4,a}
+2a^{12}\sum F H_a\mathscr B_a\Pi_a\right|
\le C_f\left(a+\delta+\delta^{-p-2}h+
\frac{\epsilon_a(\delta)}h\right).
}
\tag{11}
\]

Replacing \(-B_af_i\) with the continuum test generator \(-z_1\partial_2f_i+z_2\partial_1f_i\) costs \(O(a^2)\) in this separated-support formula: the test error is \(O(a^2)\), while \(H_a\Pi_a\) is uniformly bounded on the summation region.

The full fourth-moment response differs from \(\mathcal D_{4,a}\) by the derivatives of its three covariance products. Those terms vanish under the assumed isotropic covariance convergence. Thus (11) isolates the remaining response at fourth order, not merely one arbitrarily selected summand of it.

Thus the first connected rotation defect has been reduced to an angular response of the connection probability itself. Positivity \(0\le\Pi_a\le1\) bounds that response after summation by parts, but does not make it small. No estimate of

\[
a^{12}\sum F H_a\mathscr B_a\Pi_a\longrightarrow0
\tag{12}
\]

is supplied by this argument. Nor does a positive lower bound on a current connection probability, useful for non-Gaussianity, imply (12).

## Gaussian comparison

There is a quantitative simplification under a Gaussian approximation, with a limitation directly relevant to this problem. Let \(T=-z_1\partial_2+z_2\partial_1\), choose \(h\in C_c^\infty\) nonnegative with \(h\ge|f_i|,|Tf_i|\), and set

\[
V_a=\mathbb E\Phi_a(h)^2,\qquad
K_a=-\kappa_4(\Phi_a(h))\ge0,
\]

\[
\delta_a=\max_{i,j}
\left|\mathbb E\Phi_a(Tf_i)\Phi_a(f_j)
+\mathbb E\Phi_a(f_i)\Phi_a(Tf_j)\right|.
\]

For a product of \(2n\) such tests, the exact rotation derivative of its Wick functional is bounded by \(n(2n-1)!!V_a^{n-1}\delta_a\). The [Ising Wick-defect inequality](non-gaussian-route.md#weighted-connection-criterion) bounds the difference between the actual and Wick response, term by term after taking test absolute values. For \(n\ge2\),

\[
\left|\sum_{i=1}^{2n}
\mathbb E\Phi_a(Tf_i)\prod_{j\ne i}\Phi_a(f_j)\right|
\le n(2n-1)!!V_a^{n-1}\delta_a
+3n\binom{2n}{4}(2n-5)!!V_a^{n-2}K_a.
\tag{13}
\]

Here \((-1)!!=1\). At fourth order the sharper connected-response bound is simply \(|\sum_i\kappa_{4,a}(f_1,\ldots,Tf_i,\ldots,f_4)|\le4K_a\), by the sign of the lattice four-point cumulant.

Therefore isotropic covariance convergence, bounded \(V_a\), and \(K_a\to0\) for every such envelope imply every polynomial rotation Ward identity. With the Ising exponential moment bounds, these determine rotation invariance of the limiting law. This is a usable sufficient estimate, not an assumption of the Ward identity itself. However, demanding \(K_a\to0\) for all envelopes makes the limiting field Gaussian by the same Ising inequality. It cannot prove the requested non-Gaussian conformal field. A bound on angular variation of the connected kernel, preserving its nonzero size, is needed instead.

Under the field and moment limit, the strong norm limit in [the projected-score note](projected-ward-score.md#limit-theorem) then also gives \(\mathcal I_{a,\eta}\to0\) for every fixed positive smoothing scale. This is a consequence of the Gaussian approximation and isotropic covariance, not an independent cancellation created by smoothing.

Gaussian convergence of smooth averages also does not renormalize microscopic stress composites. The exact local cubic mixing estimates in [the boundary-regression note](boundary-regression-bound.md#boundary-cubic-remains-visible) show why replacing local spin products by their Gaussian Wick contractions can discard a contribution of linear-spin order. Similarly, the [Hubbard–Stratonovich Ward identity](lattice-ward-route.md) has microscopic increments with a strictly positive conditional variance. Its bond chain-rule defect does not become small merely because the auxiliary Gaussian noise vanishes after macroscopic smearing.

## Bond derivative limitation

For a finite free box and real bond perturbation \(k_e\), differentiating the exact Ising measure gives

\[
\left.\frac d{dt}\mathbb E_{\beta+tk}F\right|_{t=0}
=\operatorname{Cov}\left(F,\sum_e k_e\sigma_{e^-}\sigma_{e^+}\right).
\tag{14}
\]

This provides exact responses to changing horizontal versus vertical coupling strengths. It does not identify those responses with moving the observation points by a rotation. A continuous rotation changes the embedded bond directions beyond the fixed nearest-neighbor graph; no corresponding continuous family of graph automorphisms exists. Moreover, the infinitesimal metric strain of a rigid rotation is zero. A stress derivation must supply a controlled coordinate-deformation identity and its lattice residual, rather than identify (14) with a rotation Ward identity by terminology alone. The finite spin and Hubbard–Stratonovich identities already provide such residuals. The later endpoint-cluster theorem and Ward passage now give rotational inserted cancellation under full nonzero pure-power covariance convergence; the special-conformal cancellation remains unproved.

## Reflection comparison and its boundary

Coordinate-plane reflection positivity, translations, cubic symmetry, and pure-power homogeneity by themselves do not force radial covariance. For \(s=(3-p)/2\in(1/2,1)\), take positive unequal \(a_1,a_2,a_3\), sum over the six permutations, and define a Gaussian spectral density

\[
\widehat C_*(k)=\sum_{\pi\in S_3}
\left(\sum_{i=1}^3a_{\pi(i)}k_i^2\right)^{-s}.
\tag{15}
\]

This defines a positive tempered covariance, homogeneous of position degree \(-p\), with signed-permutation symmetry. It is nonradial because strict convexity gives

\[
\widehat C_*(e_1)=2\sum_i a_i^{-s}
>6\left(\frac{a_1+a_2+a_3}3\right)^{-s}
=\widehat C_*((1,1,1)/\sqrt3).
\]

Coordinate reflection positivity follows directly from

\[
z^{-s}=\frac{\sin\pi s}{\pi}\int_0^\infty\frac{t^{-s}}{z+t}\,dt:
\]

each diagonal anisotropic resolvent has, after transverse Fourier transformation, a positive multiple of \(e^{-\omega(u+v)}\) across the selected coordinate reflection. Its low-momentum singularity \(O(|k|^{-2s})\) is compatible with the lattice infrared upper bound. At the target normalization that bound rescales with the diverging prefactor \(a^{1-p}\), so it does not impose a sharp finite continuum \(|k|^{-2}\) domination.

This comparison does **not** reproduce every reflection property of the nearest-neighbor model. Diagonal lattice mirrors with normals \(e_i\pm e_j\) also give reflection positivity: their fixed-site plane separates the graph, and conditioning on its spins expresses the reflected expectation as a square. The property passes to a field limit for tests strictly on one side. The covariance (15) generally fails this stronger condition. For example, with \((a_1,a_2,a_3)=(1,1,\lambda)\), \(\lambda\ne1\), rotate the momentum coordinates to \(q(e_1+e_2)/\sqrt2+r(e_1-e_2)/\sqrt2+ue_3\). Two denominators contain

\[
\frac{1+\lambda}{2}(q^2+r^2)+u^2
\ \pm\ (\lambda-1)rq.
\]

For \(r\ne0\) their complex branch points have nonzero real parts. A positive spectral representation across this diagonal mirror would make the transverse fiber a Stieltjes function of \(q^2\), analytic away the imaginary \(q\)-axis. The displayed branch points violate that requirement. Thus (15) only refutes the restricted coordinate-reflection shortcut. It is not a counterexample to all inherited Ising constraints or to the research target. Whether the full finite set of inherited mirror positivities, together with scaling and other Ising input, forces radiality was not settled here.

The commonly cited anisotropy calculation of [Campostrini–Pelissetto–Rossi–Vicari](https://arxiv.org/abs/cond-mat/9612164) assumes a rotationally invariant fixed point and estimates the leading rotational-symmetry-breaking correction using expansions. It therefore supplies no missing rigorous estimate for (12) or for the isotropic covariance assumption used in this note.

## Review and remaining estimate

The derivative argument, discrete product sign and remainder, and current-response decomposition were independently derived and checked. A full written review also checked the unconditional tangent-gradient consequence and the coefficient in (13); it caught a missing displayed plus sign before \(E_a\), which was corrected. Separate review checked the coordinate-reflection comparison and identified its essential failure at diagonal mirrors. The research lead checked the complete main derivation. These limits are retained explicitly.

The concrete advance in this note is (3)–(11): nearest-neighbor spectral positivity upgrades conditional covariance convergence sufficiently to remove the covariance term even under an arbitrary bounded current weight. This decomposition does not itself remove the current term. The later point insertion theorem proves its signed cancellation under full pure-power covariance convergence, and the endpoint-cluster bootstrap extends the rotational conclusions to all orders. Neither establishes a nonzero connected fourth function or special conformal covariance. No continuum action, local stress tensor, or conformal fixed point is assumed as an established property of this lattice limit.
