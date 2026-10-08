# Contact subtraction for the line-vector response

## Result and role

The [spatial-folding theorem](replica-localization.md) makes the original straight-twist vector covariance summable. This supplies an exact local quadratic subtraction and a uniform bound on the remaining macroscopic source response. It also identifies the leading covariance at a weaker, contact normalization. Neither statement by itself constructs a continuum displacement field or proves a central limit theorem. The later [joint vector contact theorem](vector-joint-contact.md) supplies the independent two-component Gaussian law, its full source functional, and actual Schwartz-source shifts; the displacement obstruction below remains unchanged.

Fix one component of the lattice vector in [vector-response.md](vector-response.md). Its mean is zero and its stationary covariance satisfies

\[
C(n)=\mu_\eta(V(0)V(n))\ge0,\qquad
C(n)\le A/n^2\ (n\ge1),\qquad
A=2K_{\rm IR}^2\left(\frac{\sinh(2\beta_c)}q\right)^2.
\]

Write

\[
\chi=C(0)+2\sum_{n=1}^\infty C(n)\in(0,\infty).
\tag{1}
\]

For a real square-summable source \(h=(h_k)_{k\in\mathbb Z}\), define \(Y(h)=\sum_kh_kV(k)\) by its \(L^2(\mu_\eta)\) limit. Then

\[
\boxed{\quad
\mathcal Q(h):=\chi\sum_kh_k^2-\operatorname{Var}Y(h)
=\sum_{n=1}^\infty C(n)\sum_k(h_{k+n}-h_k)^2\ge0.
\quad}
\tag{2}
\]

For a real Schwartz function \(h\) on \(\mathbb R\), put \(h_a(k)=h(ak)\). For \(0<a\le1/2\),

\[
\boxed{\quad
0\le\mathcal Q(h_a)
\le A\big(16\|h\|_{L^2}^2+5\|h'\|_{L^2}^2\big).
\quad}
\tag{3}
\]

Thus the raw quadratic response equals a local term of order \(a^{-1}\), minus a uniformly bounded nonnegative remainder. This resolves one contact contribution explicitly rather than treating it as a putative macroscopic displacement signal.

## Exact quadratic identity

For finite support, stationarity gives

\[
\operatorname{Var}Y(h)
=C(0)\sum_kh_k^2+2\sum_{n\ge1}C(n)\sum_kh_kh_{k+n}.
\]

Subtract this from (1) times \(\sum h_k^2\), and use

\[
\sum_k(h_{k+n}-h_k)^2
=2\sum_kh_k^2-2\sum_kh_kh_{k+n}.
\]

This proves (2). Absolute summability of \(C\) also gives \(\operatorname{Var}Y(h)\le\chi\|h\|_{\ell^2}^2\), for example by Cauchy–Schwarz in each translated inner product. Finite truncations of any \(\ell^2\) source are therefore Cauchy in \(L^2\), and the bounded quadratic forms pass to the limit. The series on the right of (2) is finite, since each difference norm is at most \(4\|h\|_{\ell^2}^2\).

For an absolutely summable source, \(Y(h)\) is a bounded random variable because the local vector is bounded. Consequently the normalized source partition function has

\[
\log\mu_\eta(e^{tY(h)})
=\frac{t^2}{2}\operatorname{Var}Y(h)+O_h(t^3).
\]

Subtracting \(\tfrac12t^2\chi\sum h_k^2\) from this logarithm leaves quadratic coefficient \(-\mathcal Q(h)/2\). With the free-energy convention \(-\log Z\), the corresponding remainder has positive coefficient \(\mathcal Q(h)/2\). Only the quadratic coefficient is being renormalized here; no uniform bound on the higher-order source remainder is asserted.

## Longitudinal momentum

The absolutely convergent covariance Fourier series is

\[
S(\theta)=C(0)+2\sum_{n=1}^\infty C(n)\cos(n\theta),
\qquad \theta\in[-\pi,\pi].
\]

It is nonnegative, since it is the continuous spectral density of a stationary covariance, and \(S(0)=\chi\). Equation (2) has the Fourier symbol

\[
\psi(\theta)=\chi-S(\theta)
=2\sum_{n=1}^\infty C(n)(1-\cos(n\theta))\ge0.
\]

The inverse-square upper bound gives

\[
\boxed{\quad
\psi(\theta)\le A\left(\pi|\theta|-\frac{\theta^2}{2}\right)
\le\pi A|\theta|,\qquad |\theta|\le\pi.
\quad}
\tag{4}
\]

Indeed, \(\sum_{n\ge1}(1-\cos(n\theta))/n^2=\pi|\theta|/2-\theta^2/4\) on this interval. One direct derivation expands \(-\log(1-re^{i\theta})\), takes its imaginary part, sends \(r\uparrow1\), and integrates the limiting sine series \((\pi-\theta)/2\) from zero to \(\theta\in[0,2\pi]\); the integrated series is absolutely convergent. Symmetry handles negative \(\theta\).

Thus the local subtraction leaves a quadratic form bounded by the lattice version of a half derivative of the source. The momentum \(\theta\) here is Fourier dual to longitudinal translation; it is distinct from the positive transfer eigenvalue \(\lambda\) used in the line spectral theorem. Equation (4) bounds the change from zero momentum, not a global Lipschitz estimate for \(S\).

## Macroscopic source estimate

Let \(D_n(a)=\sum_k[h(a(k+n))-h(ak)]^2\). The fundamental theorem of calculus and Cauchy–Schwarz give

\[
D_n(a)\le an\sum_k\int_{ak}^{a(k+n)}|h'(x)|^2\,dx
=a n^2\|h'\|_{L^2}^2.
\tag{5}
\]

The equality holds because almost every real point belongs to exactly \(n\) of these intervals. Also

\[
D_n(a)\le4\sum_kh(ak)^2,
\qquad
\sum_kh(ak)^2\le\frac2a\|h\|_{L^2}^2+2a\|h'\|_{L^2}^2.
\tag{6}
\]

To obtain the sampling estimate, for \(x\in[ak,a(k+1)]\) use \(|h(ak)|^2\le2|h(x)|^2+2a\int_{ak}^{a(k+1)}|h'|^2\), integrate in \(x\), and sum over cells.

Take \(N=\lfloor1/a\rfloor\). For \(n\le N\), (5) and \(C(n)\le A/n^2\) give a contribution at most \(A\|h'\|_2^2\). For the tail, \(\sum_{n>N}n^{-2}\le1/N\le2a\), so (6) gives at most

\[
8Aa\left(\frac2a\|h\|_2^2+2a\|h'\|_2^2\right)
\le16A\|h\|_2^2+4A\|h'\|_2^2.
\]

Their sum proves (3). The numerical constants are convenient, not optimal. No continuum covariance identification or uniform approximation to the unsmeared correlator is used.

## Contact covariance at a weaker normalization

Define the auxiliary line variable

\[
X_a(h)=\sqrt a\sum_{k\in\mathbb Z}h(ak)V(k).
\tag{7}
\]

Then (2)–(3) imply

\[
\operatorname{Var}X_a(h)
=a\chi\sum_kh(ak)^2-a\mathcal Q(h_a)
\longrightarrow\chi\int_{\mathbb R}h(x)^2\,dx.
\tag{8}
\]

For example the diagonal error is explicitly bounded by

\[
\left|\operatorname{Var}X_a(h)-\chi\|h\|_2^2\right|
\le a\left[2\chi\|h\|_2\|h'\|_2
+A(16\|h\|_2^2+5\|h'\|_2^2)\right].
\tag{9}
\]

Here \(|a\sum_kh(ak)^2-\int h^2|\le a\int|(h^2)'|\le2a\|h\|_2\|h'\|_2\), obtained cell by cell. Polarization gives, for real Schwartz \(h,g\),

\[
\operatorname{Cov}(X_a(h),X_a(g))
\longrightarrow\chi\int h(x)g(x)\,dx.
\tag{10}
\]

This argument proves convergence of covariances to a contact kernel, often called white-noise covariance. The separate [associated-line theorem](line-average-limit.md) supplies the additional input for Gaussian convergence in law of each fixed component's finite family of smears, and the [folded exponential bound](line-moment-bound.md) proves convergence of all their mixed moments. Covariance convergence by itself would not imply either assertion.

The contact amplitude \(\chi\) receives contributions from the entire summable lattice covariance. It does not require a transfer atom at \(\lambda=0\), which the local inverse-transfer estimate has already excluded. A continuum contact limit and absence of that microscopic spectral atom are therefore compatible.

## Displacement boundary

The proposed physical displacement normalization is much stronger: the elementary bulge has normal displacement and segment length of order \(a\), suggesting a local factor \(a^{-2}\) only after a shape Ward matching theorem. Its smeared candidate would be proportional to \(a^{-1}\sum_k h(ak)V(k)\), whose quadratic contact term is of order \(a^{-3}\). The present subtraction leaves an upper remainder of order \(a^{-2}\), which need not stay finite. Thus (3) is useful ultraviolet control, not convergence at the displacement normalization.

For the elementary vector alone, the scalar CLT now proves a sharper obstruction. Fix a nonzero real Schwartz function \(h\), and put

\[
D_a(h)=a^{-1}\sum_kh(ak)V(k)=a^{-3/2}X_a(h).
\]

By [the associated-line theorem](line-average-limit.md), \(X_a(h)\) converges to a centered Gaussian with strictly positive variance \(\chi\|h\|_2^2\). Therefore, for every deterministic centering \(b_a\in\mathbb R\) and every fixed \(M<\infty\),

\[
\boxed{\quad
\mathbb P\big(|D_a(h)-b_a|\le M\big)\longrightarrow0.
\quad}
\tag{11}
\]

Indeed, the event asks that \(X_a(h)\) lie in an interval of radius \(Ma^{3/2}\) centered at \(a^{3/2}b_a\). If the centers escape to infinity, tightness of \(X_a(h)\) makes its probability vanish. Every bounded sequence of centers has a convergent subsequence; along that subsequence, the interval eventually lies in an arbitrarily small closed neighborhood of a fixed point. Portmanteau and the absence of Gaussian atoms make its limiting probability zero. Applying these two alternatives to a putative subsequence with positive limiting probability proves (11).

The variance divergence is correspondingly precise:

\[
\operatorname{Var}D_a(h)
=\chi a^{-3}\|h\|_2^2+O_h(a^{-2}).
\tag{12}
\]

Equation (11), rather than variance divergence alone, proves failure of tightness. It rules out a real random-distribution limit of this elementary vector under pure \(a^{-2}\) local multiplication, even after deterministic additions. Any such distributional convergence would imply tightness of each fixed test evaluation; choose a nonzero compactly supported smooth test for \(\mathcal D'\), or any nonzero Schwartz test for \(\mathcal S'\). It does not rule out a displacement Schwinger functional defined with contact counterterms, a different observable with genuine operator mixing, or a shape Ward limit. Subtracting a local covariance term in the source free energy is not itself subtraction of a deterministic random-field mean.

The later [local-noise theorem](local-noise-obstruction.md) strengthens the obstruction to every fixed nonconstant single-slice local probe, including nonlinear and transverse mixing, without using the CLT. The [longitudinal-filter theorem](longitudinal-filter-obstruction.md) separately treats fixed finite linear improvements across slices. Contact-renormalized functionals, more general multiple-slice observables, and mesh-dependent constructions retain their stated scope.

The original target concerns a three-dimensional bulk spin field and all of its Schwartz moments. The one-dimensional variables (7) are auxiliary defect observables; their contact covariance does not answer that target or supply a bulk interaction witness. The result here identifies exactly which leading quadratic information is local and how much remains uncontrolled after its removal.

The subsequent [noncontact response theorem](../msg/vector-noncontact-response.md) identifies a compact family of limits of this exact quadratic subtraction. Their separated kernels are completely monotone and bounded by an inverse square. Full-mesh convergence of all these forms is equivalent to existence of \(\lim_n n^2C(n)\); neither that limit nor a positive coefficient is established. A reviewed symmetry estimate realizes every such subsequential form through actual weak sources after contact subtraction. A separate [nonoverlapping-source theorem](../msg/separated-vector-source-response.md) bounds actual nonlinear mixed partition costs by \(O(\varepsilon_a^2)\) under \(\varepsilon_a\log(e/a)\to0\), including profiles with touching zero boundaries. These results keep noncontact source response distinct from an ordinary displacement random field.
