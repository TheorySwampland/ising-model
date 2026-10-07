# Review of the softened seam

Reviewed the softened-seam section, equations (25)–(30), of [line-shift.md](../work/line-shift.md) on 2026-10-08. The preceding segment-transfer and inverse-moment proofs were treated as separately reviewed inputs and were not audited again. No numerical test was performed, no source file was edited, and no commit was made.

## Verdict

The susceptibility inequality, existence and continuous differentiability of the infinite-width pressure, and strict interior negativity are valid under the stated symmetric free-strip construction. No substantive correction is required. The review also gives below an optional explicit quadratic bound strengthening the strict negativity, using only a one-spin conditional estimate and the same finite-width positivity.

## State and source boundary

For each \(t\in[0,1]\), the altered seam coupling is \(\beta(2t-1)\), so its magnitude is at most \(\beta=\beta_c\). The thermodynamic theorem therefore supplies a unique zero-field full-lattice state \(\mu_t\), including at the decoupled value \(t=1/2\). The infinite transverse-strip state has the corresponding finite-dimensional positive transfer construction. All longitudinal bonds retain positive coupling, so its centered one-slice covariances are nonnegative and its fixed-width correlations decay exponentially. No ferromagnetic inequality for the transverse signed spins is needed.

The two finite-width symmetry identities require exactly the stated source geometry:

* The transverse set \(W\) is invariant under \(x\mapsto2-x\), includes the two seam endpoints, and has free transverse boundary.
* The source \(Q^t\) is placed on the edge at \(x=1\) in every longitudinal slice when defining \(p_W(t)\) and the stationary softened state.
* When comparing a finite source segment to the full-lattice generating function, both models have the same source on precisely those longitudinal slices. The transverse neighborhood \(U\cup\partial U\) around each affected edge lies inside \(W_r\times\mathbb Z\).

Under these conditions, \(UD_0U=D_0Q\) and \(UQU=Q^{-1}\) imply

\[
US_tU=B^{1/2}D_0Q^{1-t}B^{1/2}=S_{1-t}.
\]

The actual boundary shape is used here. An arbitrary fixed transverse boundary or a periodic geometry with an untreated second twist does not justify this identity. The working note keeps that restriction explicit.

## Finite-width derivative

The leading transfer eigenvalue is positive and simple for every fixed \(W,t\). Hellmann–Feynman gives

\[
p_W'(t)=2\beta\mu_{t,W}(X).
\]

For the second derivative one may use the stationary strip at the parameter \(t\), and differentiate the pressure increment obtained by inserting a further source \(2\beta u\sum_{k=1}^NX(k)\). Its variance divided by \(N\), at finite \(N\), is exactly

\[
C_{t,W}(0)+2\sum_{n=1}^{N-1}(1-n/N)C_{t,W}(n).
\]

At each fixed width, the simple positive transfer matrix has a gap. It makes this covariance sum absolutely convergent, and analytic eigenvalue perturbation identifies its limit with \(p_W''(t)/(4\beta^2)\). Boundary vectors at the two ends have positive Perron overlap, so they affect the finite source generating function by a subextensive term; they do not alter its pressure. Thus equation (27), including its factor \(4\beta^2\), is correct. A gap uniform in width is neither assumed nor needed.

The source identity \(Q=\cosh(2\beta)+\sinh(2\beta)X\) gives \(\mu_{0,W}(X)=-a_{\beta,W}\). The symmetry \(p_W(t)=p_W(1-t)\) gives the opposite derivative at \(t=1\). Consequently

\[
p_W'(1)-p_W'(0)=4\beta a_{\beta,W},
\]

and integration of (27) gives exactly \(a_{\beta,W}/\beta\) in (28), with no missing factor of two.

## Infinite susceptibility

For each fixed \(t,n\), strip convergence and uniqueness imply convergence of the relevant one- and two-point expectations, hence \(C_{t,W_r}(n)\to C_t(n)\). The covariances are bounded and nonnegative. For each finite \(L\), dominated convergence in \(t\) therefore gives

\[
\int_0^1\left[C_t(0)+2\sum_{n=1}^LC_t(n)\right]dt
\le\lim_{r\to\infty}\frac{a_{\beta,W_r}}\beta
=\frac{a_\beta}\beta.
\]

Monotone convergence in \(L\) proves (25). In particular the result is an inequality, not an unjustified equality after both limits. A limit of second-derivative densities can have mass not captured by the fixed-lag covariance sum. The argument correctly makes no endpoint susceptibility claim.

For (26), the partial sums of the spectral geometric series are nonnegative, so monotone convergence gives

\[
C_t(0)+2\sum_{n\ge1}C_t(n)
=\int\frac{1+\lambda}{1-\lambda}\,d\rho_t(\lambda)
\]

as an extended nonnegative quantity. Measurability causes no gap: the finite-lag moments are Borel in \(t\), and polynomials are dense in \(C([0,1])\), making the uniquely determined positive spectral measures weakly measurable. Alternatively, the integrated expression can be defined directly as the increasing limit of its measurable partial sums. Tonelli then proves the claimed equivalence. Finite integrated susceptibility gives finiteness for almost every \(t\), with no conclusion at either specified endpoint.

## Pressure limit and continuous derivative

Let \(L_N(t)\) be the finite-segment logarithm in (29), divided by \(N\), and \(L_{N,W_r}(t)\) its strip version. The already established local comparison applies to the segment source even near either longitudinal endpoint, since both compared local specifications contain exactly the same partial seam. Therefore

\[
|L_N(t)-L_{N,W_r}(t)|\le8\beta t\,m_c(r).
\]

At fixed \(r,t\), the transfer matrix gives \(L_{N,W_r}(t)\to p_{W_r}(t)\). For the stationary softened states the same comparison gives the displayed uniform estimate

\[
\sup_{t\in[0,1]}
|p_{W_r}'(t)-2\beta\mu_t(X)|
\le8\beta m_c(r)\longrightarrow0.
\]

Each finite-width derivative is continuous in \(t\). The uniform limit is consequently continuous, and integration from \(p_{W_r}(0)=0\) gives uniform convergence of the pressures to a \(C^1\) function \(p\), whose derivative is \(2\beta\mu_t(X)\). Here endpoint derivatives are one-sided derivatives of the function on \([0,1]\). There is no separate assumption that an infinite spatially extended perturbation is differentiable: the uniform finite-width argument proves that fact.

Finally, for every fixed \(r,t\),

\[
p_{W_r}(t)-8\beta t m_c(r)
\le\liminf_NL_N(t)
\le\limsup_NL_N(t)
\le p_{W_r}(t)+8\beta t m_c(r).
\]

Letting \(r\to\infty\) identifies both limits with \(p(t)\), proving (29) without interchanging width and length limits. The symmetry, endpoint values, and convexity pass from \(p_W\). Since \(q<1<\cosh(2\beta)\), the stated \(a_\beta\) is strictly positive, so \(p'(0)<0\). Convexity and equal zero endpoint values then force \(p(t)<0\) at every interior point: negativity holds near zero by the derivative, and the chord from any such point to \(t=1\) proves it for every later interior point.

## Optional quantitative strengthening

There is a uniform strong-convexity bound available from the same proof. Condition on all spins other than \(\sigma_u\), where \(u=(1,0,0)\) is one endpoint of \(X=\sigma_u\sigma_v\). Its conditional field is \(h_u=\sum_{w\sim u}\kappa_{uw}\sigma_w\), whose absolute value is at most \(6\beta\) in both the full lattice and any free strip. Thus

\[
|\mu_{t,W}(X)|
=\left|\mu_{t,W}(\sigma_v\tanh h_u)\right|
\le\tanh(6\beta),
\qquad
C_{t,W}(0)\ge\operatorname{sech}^2(6\beta).
\]

All lag covariances are nonnegative, so (27) yields

\[
p_W''(t)\ge4\beta^2\operatorname{sech}^2(6\beta).
\]

Subtracting \(2\beta^2\operatorname{sech}^2(6\beta)t^2\) makes a convex function. Applying its endpoint chord bound, and then taking the uniform width limit, proves

\[
\boxed{
p(t)\le-2\beta^2\operatorname{sech}^2(6\beta)\,t(1-t),
\qquad 0\le t\le1.
}
\]

This is an explicit positive excess free-energy density for every interior softened coupling. It neither makes this coupling path a geometric displacement nor proves endpoint susceptibility finiteness. It was sent to the author and research lead as an optional strengthening, not as a correction needed to validate (25)–(30).
