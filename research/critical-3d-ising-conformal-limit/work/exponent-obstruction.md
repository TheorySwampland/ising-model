# A necessary exponent range for the exact target

Status: a conditional consequence of the stated target and established lattice theorems. It does not prove existence of an exponent or scaling limit. Written 2026-09-29.

The target can hold only with

\[
\boxed{\frac12<\Delta_\sigma\leq\frac34.}
\]

The upper endpoint is included. The argument below uses smeared moment convergence itself, so it does not silently identify a continuum exponent with a separately assumed lattice pointwise exponent.

## Lattice input

Let \(G(x)=\langle\sigma_0\sigma_x\rangle_{\beta_c}^{\mathrm f}\) and \(q(n)=G(ne_1)\). We use the following statements for the exact nearest-neighbor model.

* \(G(x)\geq0\), translation invariance, and spin-flip symmetry hold.
* The Messager–Miracle-Solé inequalities imply that \(q\) is nonincreasing and
    \[
    q(|x|_1)\leq G(x)\leq q(|x|_\infty).
    \]
* The critical bubble diagram diverges in dimension three:
    \[
    \sum_{x\in\mathbb Z^3}G(x)^2=\infty.
    \]

The second statement is recorded in footnote 1 of Duminil-Copin–Panis, [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), and the third is its Theorem 1.8. Their measures are free-boundary infinite-volume measures, matching the target. No conjectured power law is a premise of either statement.

## Upper bound from one smeared variance

Suppose the target's second-moment convergence holds at an exponent \(\Delta\). Choose \(f\in C_c^\infty\), \(f\geq0\), with \(f\geq1\) on \([-1/24,1/24]^3\). For \(a=1/n\), restrict the variance sum to pairs with \(x/n,y/n\) in this cube. There are at least \(c_0 n^6\) such pairs for all sufficiently large integers \(n\), and every pair obeys \(|x-y|_1\leq n/4\leq n\). Positivity and MMS give

\[
\mathbb E\Phi_{1/n}(f)^2
\geq c^2 n^{-6+2\Delta}c_0n^6q(n)
=c_1 n^{2\Delta}q(n).
\]

The left side is bounded by moment convergence. Adjusting a constant at finitely many small \(n\) proves

\[
q(n)\leq C(1+n)^{-2\Delta},\qquad
G(x)\leq C(1+|x|_\infty)^{-2\Delta}.
\tag{1}
\]

Only boundedness of this single smeared variance was needed, together with the lattice inequalities. In particular, (1) does not require pointwise convergence of rescaled lattice correlations.

In fact law convergence alone is enough to supply this bounded variance for these Ising fields. The [compactness route](compactness-route.md#one-test-compactness-criterion) proves, by the pairing inequality and Paley–Zygmund, that scalar tightness of a nonnegative smeared field implies bounded second moments. Its block argument then controls every Schwartz test. Thus the obstruction below also rules out mere law convergence at a pure-power exponent greater than \(3/4\), even if moment convergence is not separately required. The exact axial-amplitude conclusion later still uses the target's specified separated covariance.

## Bubble obstruction

If \(\Delta>3/4\), the upper bound (1) gives

\[
\sum_xG(x)^2
\leq C^2\sum_x(1+|x|_\infty)^{-4\Delta}<\infty,
\]

because a three-dimensional shell of radius \(n\) contains \(O(n^2)\) sites and \(4\Delta>3\). This contradicts critical bubble divergence. At \(\Delta=3/4\), the comparison series is harmonic and no contradiction follows.

Equivalently, for every candidate \(\Delta>3/4\) and the fixed test \(f\) above, the proposed variances cannot stay bounded as \(a\downarrow0\). This rules out that subrange of candidates, not the existential proposition with its remaining range.

## Lower bound from separated smearing

The full target gives more. Choose nonzero nonnegative smooth compactly supported \(f,g\) with supports separated in the first coordinate by a gap of at least one: \(v_1-u_1\geq1\) whenever \(u\in\operatorname{supp}f\) and \(v\in\operatorname{supp}g\). Their limiting covariance is strictly positive by the required separated-point kernel:

\[
\mathbb E\Phi_{1/n}(f)\Phi_{1/n}(g)\longrightarrow
I=\iint f(u)g(v)|u-v|^{-2\Delta}\,du\,dv>0.
\]

Every contributing pair has \(|x-y|_\infty\geq n\), so MMS and monotonicity imply \(G(y-x)\leq q(n)\). The two weighted lattice sums are each \(O(n^3)\). Consequently

\[
\mathbb E\Phi_{1/n}(f)\Phi_{1/n}(g)
\leq C n^{2\Delta}q(n).
\]

For all large \(n\), the left side is at least \(I/2\). Therefore \(q(n)\geq c_2n^{-2\Delta}\). Applying the other MMS inequality and equivalence of the two norms yields

\[
c_3(1+|x|_\infty)^{-2\Delta}
\leq G(x)\leq C_3(1+|x|_\infty)^{-2\Delta}.
\tag{2}
\]

Thus the exact target implies existence of the logarithmic lattice exponent \(\eta=2\Delta-1\). Theorem 1.5 of the same source supplies the alternative route \(\eta\leq1/2\). The bubble proof has fewer premises: its upper bound requires neither a nonzero separated covariance nor an independently postulated \(\eta\).

## Exact axial amplitude

The separated-point normalization actually forces

\[
\lim_{n\to\infty}c^2n^{2\Delta}G(ne_1)=1.
\tag{3}
\]

To see this without assuming pointwise lattice convergence, use nonnegative unit-integral smooth bumps \(f_\epsilon,g_{\epsilon,t}\) supported in cubes of radius \(\epsilon\), centered at \(0\) and \(te_1\). Fix \(0<t<1\) and \(\epsilon<(1-t)/6\), also small enough for disjoint supports. All contributing displacements at mesh \(1/n\) have \(\ell^1\) length less than \(n\). With

\[
A_n=\left(n^{-3}\sum_x f_\epsilon(x/n)\right)
\left(n^{-3}\sum_y g_{\epsilon,t}(y/n)\right)\longrightarrow1,
\]

MMS gives \(\mathbb E\Phi_{1/n}(f_\epsilon)\Phi_{1/n}(g_{\epsilon,t})\geq c^2n^{2\Delta}q(n)A_n\). Taking limits bounds the limsup in (3) by

\[
I_{\epsilon,t}=\iint f_\epsilon(u)g_{\epsilon,t}(v)|u-v|^{-2\Delta}\,du\,dv.
\]

Letting \(\epsilon\downarrow0\) gives \(I_{\epsilon,t}\to t^{-2\Delta}\), then letting \(t\uparrow1\) gives limsup at most one.

For the other direction, fix \(t>1\), choose \(\epsilon<(t-1)/2\), and keep the bumps disjoint. Every contributing displacement has first coordinate greater than \(n\), hence \(G(y-x)\leq q(n)\). The inequality reverses, giving liminf at least \(I_{\epsilon,t}\). First \(\epsilon\downarrow0\), then \(t\downarrow1\), yields liminf at least one. These are sequential limits; no uniformity in \(t\) or \(\epsilon\) is assumed.

## Limit of the conclusion

The comparison (2) and axial amplitude (3) are conditional, not newly proved unconditional critical asymptotics. The standalone argument here identifies only the axial amplitude. The subsequent [two-point regularity argument](two-point-regularity.md#upgrade-from-smeared-covariance) uses reflection positivity to upgrade the same target hypothesis to uniform isotropic pointwise asymptotics in every direction. Neither argument proves the hypothesized scaling limit, convergence of higher correlations, or non-Gaussianity.
