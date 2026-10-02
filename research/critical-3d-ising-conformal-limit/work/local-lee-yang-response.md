# Local Lee–Yang response

The [first-zero covariance cone](first-zero-covariance-cone.md) proves a quantitative covariance-column representation on finite trees and identifies its three-source general-graph equivalent. The general lattice property remains unproved, and an exact later-zero tree example prevents applying the cone to every zero.

Written 2026-10-02. A quantitative edge inequality gives a nonvanishing bound for a pinned characteristic function with finite field support, uniformly in the enclosing volume. Consequently every real zero has nonzero site derivatives of one common sign, including in the infinite-volume free state. Every positive-source radial zero is simple, the ordered-source comparison is strict, and the positive zero-velocity decomposition holds directly in the critical state. The explicit constants deteriorate with the size of the support and do not supply a summable normalization budget. No novelty claim is made.

The state is the nearest-neighbor critical free state in [the problem](../input/problem.md). The proof also applies at any positive inverse temperature for which the free-box limit is used. Write \(J=\beta_c>0\) for the common edge coupling. All fields and sources below have finite support. This note strengthens the infinite-volume statements in [the source-weight comparison](source-weight-zero-comparison.md), whose weak comparison and variance-deficit estimates remain valid.

## Edge inequality

For a finite free graph, put

\[
F(\theta)=\mathbb E\exp\!\left(i\sum_x\theta_x\sigma_x\right),
\qquad F_x=\partial_{\theta_x}F,
\qquad F_{xy}=\partial_{\theta_x}\partial_{\theta_y}F.
\]

Spin-flip symmetry makes these functions real for real \(\theta\). The following inequality holds at every real field vector and every edge \(xy\):

\[
\boxed{
F^2+F_x^2+F_y^2+F_{xy}^2
\leq 2\coth(2J)\bigl(F_xF_y-FF_{xy}\bigr).
}
\tag{1}
\]

Here is a derivation from the usual multivariate Lee–Yang theorem. Its finite-graph statement is available as Theorem 2 of the [archived Srivastava–Szegedy paper](../input/arxiv/1407.5991v1/paper.pdf); for disconnected graphs, apply it to each component. The source's edge activity is \(e^{-2J}\).

First, every zero-field Ising characteristic function \(H\) on a finite ferromagnetic graph obeys the trigonometric Rayleigh inequality

\[
H_xH_y-HH_{xy}\geq0.
\tag{2}
\]

Indeed,

\[
P(t)=\mathbb E\prod_v(1+it_v\sigma_v)
\]

is a real multiaffine polynomial. The substitution \(z_v=(1+it_v)/(1-it_v)\) and Lee–Yang nonvanishing show that \(P\) is nonzero when every \(\operatorname{Im}t_v>0\). Specializing other variables to real values preserves this property or gives the zero polynomial. For a real bivariate polynomial \(a+bs+ct+dst\), this nonvanishing implies \(bc-ad\geq0\): solve for its root in \(s\) and inspect its imaginary part when \(\operatorname{Im}t>0\). Thus \(P_xP_y-PP_{xy}\geq0\) on real arguments. Using \(t_v=\tan\theta_v\) and \(H(\theta)=\prod_v\cos\theta_v\,P(t)\) proves (2) where the cosines are nonzero; continuity covers the remaining points. Multiplication by any real constant does not affect the inequality.

Now remove edge \(xy\), and let \(H\) be its unnormalized characteristic sum divided by the original partition function. With \(c=\cosh J\), \(s=\sinh J\), insertion of that edge gives

\[
F=cH-sH_{xy},\qquad H=cF+sF_{xy},
\qquad H_x=cF_x-sF_y,\qquad H_y=cF_y-sF_x.
\]

The identity \(\partial_x^2H=-H\) also gives \(H_{xy}=cF_{xy}+sF\). Substitution into (2) yields

\[
0\leq\cosh(2J)(F_xF_y-FF_{xy})
-\tfrac12\sinh(2J)(F^2+F_x^2+F_y^2+F_{xy}^2),
\]

which is (1).

For the infinite free state, take increasing free boxes containing the field support and the edge. Every term in (1) is the expectation of a bounded local observable, so (1) passes directly to the limit. In particular, this passage does not require a zero of each finite-box characteristic function near the prescribed infinite-volume zero.

## Pinned amplitude

Define

\[
R_x(\theta)=\sqrt{F(\theta)^2+F_x(\theta)^2}.
\]

For every edge \(xy\), every real \(\delta\), and every finite real field vector,

\[
\boxed{R_y(\theta+\delta e_x)\leq\coth J\,R_x(\theta).}
\tag{3}
\]

To verify it, form the real matrix

\[
A=\begin{pmatrix}F&F_x\\F_y&F_{xy}\end{pmatrix}.
\]

Inequality (1) says \(\|A\|_{\mathrm F}^2\leq-2\coth(2J)\det A\). If \(A\ne0\), its singular values \(s_1\geq s_2>0\) therefore satisfy

\[
\frac{s_1}{s_2}+\frac{s_2}{s_1}
\leq2\coth(2J)=\coth J+\tanh J,
\qquad s_1\leq\coth J\,s_2.
\]

Since \(R_x=\|A^{\mathsf T}e_1\|\geq s_2\), whereas \(R_y(\theta+\delta e_x)=\|A(\cos\delta,\sin\delta)^{\mathsf T}\|\leq s_1\), this proves (3). If \(A\) is singular, (1) forces \(A=0\), and (3) still holds. Also,

\[
R_x(\theta+\delta e_x)=R_x(\theta),
\tag{4}
\]

by the exact sine-cosine rotation of \((F,F_x)\).

Let \(K\) be a finite set containing the field support, and choose any finite nearest-neighbor walk \(x=x_0,x_1,\ldots,x_m\) visiting every vertex of \(K\). Define \(\gamma_{x,K}=(\tanh J)^m>0\) using this chosen walk. Erase the phase at the current vertex, use (3) to move to the next vertex, and repeat. Erasure preserves the current amplitude by (4). After erasing the last phase, every phase vanishes, and the last amplitude is one. Consequently,

\[
\boxed{F(\theta)^2+F_x(\theta)^2\geq\gamma_{x,K}^2
\qquad(\operatorname{supp}\theta\subset K).}
\tag{5}
\]

This bound holds in every finite free box containing the walk and directly in the infinite free state. The walk may start outside \(K\). Optimizing its length improves the constant but is unnecessary here. Since \(\mathbb E\sigma_x=0\), \(F-iF_x=\mathbb E[e^{i\sum\theta_v\sigma_v}\mid\sigma_x=+]\); thus \(R_x\) is precisely the modulus of this pinned characteristic function.

## Simple zero

At a real zero of \(F\), (1) becomes

\[
F_x^2+F_y^2+F_{xy}^2\leq2\coth(2J)F_xF_y.
\tag{6}
\]

Bound (5) makes each \(F_x\) nonzero. Equation (6) shows that adjacent derivatives have the same sign, and connectedness extends that sign to every site. Solving the quadratic inequality in \(F_x/F_y\) gives

\[
\tanh J\leq\frac{F_x}{F_y}\leq\coth J
\qquad(x\sim y, F=0).
\tag{7}
\]

Take a nonzero source \(w\geq0\), supported in \(K\), and use the notation \(S_w,V_w,\rho_j(w)\) from the [source-weight comparison](source-weight-zero-comparison.md#ordered-zero). Every zero of \(r\mapsto F(rw)\) is simple, including in the infinite state, because its derivative is a sum of nonzero terms of the same sign. More quantitatively, with \(W=\sum_xw_x\) and \(\gamma_K=\min_{x\in K}\gamma_{x,K}>0\),

\[
\left|\frac{d}{dr}F(rw)\bigg|_{r=\rho_j}\right|
\geq\sum_{x\in K}w_x\gamma_{x,K}\geq\gamma_K W.
\tag{8}
\]

For the variance-normalized characteristic function \(\varphi_w(s)=F(sw/\sqrt{V_w})\), the derivative at a zero is at least \(\gamma_K W/\sqrt{V_w}\geq\gamma_K\), since \(V_w\leq W^2\). Moreover \(|\varphi_w''(s)|\leq1\). Taylor's theorem between two consecutive zeros therefore gives the uniform separation

\[
\boxed{\sqrt{V_w}\,[\rho_{j+1}(w)-\rho_j(w)]\geq2\gamma_K.}
\tag{9}
\]

The constants in (8)–(9) work simultaneously for all root indices, all nonnegative weights supported in \(K\), and all sufficiently large enclosing free boxes.

The implicit-function theorem now applies to every ordered zero in the infinite state. Its source derivative is

\[
\frac{\partial\rho_j}{\partial w_x}
=-\rho_j a_{j,x},\qquad
a_{j,x}=\frac{F_x(\rho_jw)}{w\cdot\nabla F(\rho_jw)}>0.
\tag{10}
\]

At a zero source coordinate this denotes the derivative of the local analytic root branch; restricting to nonnegative sources gives the one-sided derivative. The existing weak ordered-source comparison, together with simplicity and (10) along a compact weight segment, now yields

\[
\boxed{0\leq w\leq v,\quad w\ne v,\quad w\ne0
\quad\Longrightarrow\quad \rho_j(v)<\rho_j(w)\quad\text{for every }j.}
\tag{11}
\]

This strictness concerns raw source zeros. It does not order variance-normalized zeros.

## Infinite-state velocity

Write \(G_{xy}=\mathbb E\sigma_x\sigma_y\). The edge comparison also controls differentiation of the product over all zeros. Fix a source site \(y\) with \(w_y>0\). For any site \(x\), iteration of (7) along a path of length \(d(x,y)\) gives

\[
0<a_{j,x}\leq\frac{(\coth J)^{d(x,y)}}{w_y}
\qquad\text{for every }j.
\tag{12}
\]

This bound is locally uniform in the source weights, including coordinates initially equal to zero. Along a source segment with one fixed positive anchor weight, (10) bounds the logarithmic derivative of every inverse-square root uniformly in its index. The summability \(2\sum_j\rho_j^{-2}=V_w\) then justifies termwise differentiation, also from the nonnegative side at zero coordinates.

Put \(\pi_j=2/(V_w\rho_j^2)\), so that \(\sum_j\pi_j=1\). Differentiating the variance identity gives the spatial barycenter formula, now directly in the infinite critical state:

\[
\boxed{\frac{(Gw)_x}{V_w}=\sum_j\pi_j a_{j,x}.}
\tag{13}
\]

In particular, \(p_{j,x}=w_xa_{j,x}\) and \(q_x=w_x(Gw)_x/V_w\) are probability vectors on the source support, and \(q=\sum_j\pi_jp_j\), as in the earlier finite-graph formula.

For a differentiable nonnegative source path that is nonzero at every time and whose support is contained in a fixed finite set on every compact time interval, define

\[
\ell_j=\sum_x\dot w_xa_{j,x},\qquad
k=\frac{\dot w^{\mathsf T}Gw}{V_w}=\frac12\frac{d}{dt}\log V_w.
\]

At an interior time, a differentiable nonnegative coordinate that vanishes has derivative zero, so this formula also accommodates sites entering a smooth source. Equations (10), (12), and (13) give

\[
\boxed{
-\frac{d}{dt}\log\rho_j=\ell_j,\qquad
k=\sum_j\pi_j\ell_j,\qquad
\dot\pi_j=2\pi_j(\ell_j-k).
}
\tag{14}
\]

The differentiated series converge absolutely and locally uniformly under a continuously differentiable source path. In particular, (14) applies to the actual geometric source \(w_x(t)=\psi(e^{-t}x)\) in [the scale-drift note](scale-drift.md), on each compact time interval. It requires no differentiable selection through multiple limiting zeros, because (5)–(9) exclude those zeros for each finite support.

For an increasing source, \(\ell_j\geq0\), but the centered velocity still has no sign. The exact remaining quantity is

\[
\frac12\sum_j|\dot\pi_j|
=\sum_j\pi_j|\ell_j-k|.
\tag{15}
\]

The path comparison (7) implies a common lower bound for the source-response probabilities on any fixed finite support: if its nearest-neighbor graph (\(\ell^1\)) diameter is \(D\), then \(p_{j,x}\geq(\tanh J)^D w_x/W\). This bound decreases exponentially as the support diameter grows. Likewise \(\gamma_K\) in (5) can decrease exponentially in the length of a walk visiting the support. Neither bound controls the integral of (15) on the unbounded geometric scale interval. In particular, the argument proves neither normalized-law convergence, a limiting variance exponent, nor the finite amplitude integral required by the target.

A stronger possible comparison would replace the path factor by the full two-point function: \(G_{xy}\leq F_x/F_y\leq G_{xy}^{-1}\) at every finite-support real zero. No proof of that statement was obtained, and no conclusion here uses it. The missing normalization input is a bound on the centered response in (15) that remains useful as the geometric support grows.

Two independent derivation reviews checked the edge algebra, the all-phase infinite-volume passage, the amplitude transfer and erasure, and the resulting zero simplicity and source monotonicity. Two independent complete written reviews subsequently checked every section, including normalized zero separation, termwise differentiation at zero source coordinates, the pointwise barycenter, smooth geometric source entry, and the support-dependent constants. An additional lead review checked the full proof. The resulting typography and scope clarifications were incorporated; none of these reviews identified a remaining mathematical correction. The stronger two-point comparison and the centered normalization budget remain unresolved.
