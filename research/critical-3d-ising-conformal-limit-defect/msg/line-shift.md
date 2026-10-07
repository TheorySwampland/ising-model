# Segment-shift report

The complete derivation is [work/line-shift.md](../work/line-shift.md). This batch obtains new critical-lattice estimates, rather than a new conditional continuum criterion. It uses the already reviewed critical signed-state uniqueness and uniform boundary comparison. No commit was made by this worker.

## Shape object

For the straight twist with negative seam \(x\ge1\), let

\[
Q(k)=e^{2\beta_c\sigma_{(1,0,k)}\sigma_{(1,1,k)}},
\qquad H_N=\mu_\eta\prod_{k=1}^NQ(k),\qquad H_0=1.
\]

Adjacent bulges cancel their shared transverse edges, so this product shifts one length-\(N\) segment by one lattice step and leaves two endpoint connectors. It is the actual finite-deformation partition ratio in the canonical infinite straight background.

## Main control

On a transverse strip invariant under \(x\mapsto2-x\), that reflection combined with the gauge \(g=-1\) on \(y\ge1\) maps the original straight seam to its one-step translate and preserves the longitudinal transfer kernel. The two transfer matrices therefore have identical largest eigenvalues exactly, with no assertion about an arbitrary transverse box or a periodic partner twist.

This gives

\[
H_N=\int_{(0,1]}\lambda^N\,d\nu(\lambda),
\]

where \(\nu\) is a probability measure. Put

\[
R_\beta=\frac{1+\sqrt{\tanh\beta}}{1-\sqrt{\tanh\beta}},
\qquad\delta_\beta=(1-e^{-2\beta})\tanh\beta,
\qquad\beta=\beta_c.
\]

For a symmetric strip of transverse size \(n_r=(2r+3)(2r+4)\), the finite-width Perron overlap and the critical boundary comparison imply

\[
0\le-\log H_N\le2n_r\log R_\beta+8\beta N m_c(r),
\qquad \frac{-\log H_N}{N}\longrightarrow0.
\]

Thus the shifted segment has no positive asymptotic cost per unit length, and \(\sup\operatorname{supp}\nu=1\). This is stronger than \(o(1)\) clustering of fixed observables. It still allows the finite-width endpoint overlap to vanish as width grows; \(\nu(\{1\})>0\) is unproved.

Local two-spin transfer identities also establish

\[
e^{-2\beta}\le q:=H_1\le1-\delta_\beta^2<1,
\qquad
\int\lambda^{-2}\,d\nu\le e^{4\beta}\coth^2\beta,
\qquad
\int\lambda^{-1}\,d\nu=2\cosh(2\beta)-q.
\]

The strict bound on \(q\) is available to sharpen the vector variance formula. The inverse moment excludes a spectral contact atom at zero for this segment measure.

## Exact endpoint sum

Define

\[
\mathcal E_N=\log\frac{H_{N+2}H_N}{H_{N+1}^2}.
\]

It is precisely the mixed logarithmic response for extending both endpoints of the already shifted length-\(N\) segment by one step. The two extension bonds are separated by \(N+1\) slices. Strict spectral log convexity and the zero exponential rate give

\[
\mathcal E_N>0,
\qquad
\sum_{N=0}^\infty\mathcal E_N=-\log q\in(0,2\beta],
\]

and the tail estimate

\[
\sum_{k=N}^\infty\mathcal E_k
\le\frac{2n_r\log R_\beta}{N}+8\beta m_c(r).
\]

This is an actual summable family of deformation interactions in a sequence of bent-line backgrounds. Distant-endpoint terms cancel the specified local geometric counterterms. The complete bare sum contains microscopic contact terms and is not claimed to be invariant under arbitrary renormalization.

## Integrated susceptibility

For every longitudinal slice, interpolate the changed coupling as \(\beta(2t-1)\), \(0\le t\le1\), and denote the canonical state by \(\mu_t\). With \(X(k)=\sigma_{(1,0,k)}\sigma_{(1,1,k)}\), set

\[
C_t(n)=\operatorname{Cov}_{\mu_t}(X(0),X(n)),
\qquad a_\beta=\frac{\cosh(2\beta)-q}{\sinh(2\beta)}>0.
\]

The longitudinal channel remains positive, and

\[
\int_0^1\left[C_t(0)+2\sum_{n=1}^\infty C_t(n)\right]dt
\le\frac{a_\beta}{\beta}.
\]

At fixed width this is an equality, obtained from the second derivative of the Perron pressure; the width limit uses dominated convergence for finite partial sums and then monotone convergence. It proves summability for almost every interpolation parameter, without claiming endpoint summability at the physical straight twist.

The full-lattice pressure

\[
p(t)=\lim_{N\to\infty}N^{-1}\log\mu_0
\exp\!\left[2\beta t\sum_{k=1}^NX(k)\right]
\]

exists and is continuously differentiable. It is convex, obeys \(p(t)=p(1-t)\), has \(p(0)=p(1)=0\), and has derivative \(p'(0)=-2\beta a_\beta<0\). Therefore \(p(t)<0\) for every \(0<t<1\). The softened intermediate seam has a positive free-energy cost per unit length, even though the two geometrically translated endpoints have equal pressure. A derivative along this coupling path cannot simply be declared a generator of cost-free spatial translation.

## Remaining interface

The segment measure \(\nu\), the energy measure along softened seams, and the vector measure \(\rho\) in the displacement candidate are different objects. The new sum rule and low-energy support do not transfer to \(\rho\) without a further identity or comparison. No displacement scaling exponent, positive continuum coefficient, or bulk non-Gaussianity follows yet.

The exact finite-width overlap \(|\langle\chi,U\chi\rangle|^2\) is a concrete next object. A width-uniform positive lower bound or a quantitative relation to the physical vector channel would improve the present result; neither is assumed.

## Review

A delegated reviewer checked the strip symmetry, transfer identity, quantitative overlap, strict elementary cost, inverse moment, and endpoint geometry and telescoping sum. The reviewer then approved the complete written note, including the susceptibility coefficient and limit passage, uniform pressure-derivative convergence, and strict negative pressure inside the interpolation interval. One prose typo was corrected; no mathematical error was identified.
