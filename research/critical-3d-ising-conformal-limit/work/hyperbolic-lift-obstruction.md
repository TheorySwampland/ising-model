# Reflection positivity fails for the scalar hyperbolic lift

Written 2026-10-02. A positive fractional Poisson extension of the full Euclidean Riesz-covariance field has exactly hyperbolically invariant covariance and satisfies a scalar hyperbolic eigenvalue equation. These statements require no higher-point conformal identity. Nevertheless the extended field fails reflection positivity across a vertical hyperbolic plane already for a linear observable. Its smooth covariance gives an explicit negative reflected square. Thus this deterministic bulk extension does not supply the OS space needed to transfer the [rotation bootstrap](higher-rotation-bootstrap.md) to hyperbolic isometries.

The calculation concerns the full Euclidean field, rather than a scalar process with selected field properties. It does not disprove conformal invariance of the boundary Ising field. In fact full hyperbolic invariance of the extended law is equivalent to the missing boundary Möbius invariance. Neither property is established here.

## Hypothesis and covariance completion

Let \(\Phi\) be a centered real random distribution with covariance

\[
Q(f,h)=\mathbb E[\Phi(f)\Phi(h)]
=A\iint f(u)h(v)|u-v|^{-2\Delta}\,du\,dv,
\qquad A>0,\quad\frac12<\Delta<1.
\tag{1}
\]

For the association and higher-moment conclusions below, also retain the association of nonnegative smooth smearings and the Ising Gaussian pairing domination, including its absolute-test version. These are the inherited hypotheses used in the [Kelvin comparison](kelvin-law-dichotomy.md). The covariance calculation and the failure of reflection positivity use only (1). Full Euclidean or scale invariance of the law is not needed for those two conclusions.

Complete \(C_c^\infty(\mathbb R^3;\mathbb R)\) in the covariance seminorm \(\|f\|_Q=Q(f,f)^{1/2}\), quotienting its null space, and denote the resulting real Hilbert space by \(\mathcal H_Q\). The map \(f\mapsto\Phi(f)\) extends isometrically into \(L^2\) of the underlying probability space.

Every bounded integrable real function \(k\) belongs to this completion. Indeed,

\[
Q(|k|,|k|)
\le A\|k\|_1
\left(\frac{4\pi}{3-2\Delta}\|k\|_\infty+\|k\|_1\right)<\infty.
\tag{2}
\]

This follows by splitting \(|u-v|\le1\) and its complement. Approximate \(k\) in \(L^1\) by smooth compact functions with uniformly bounded \(L^\infty\) norm; (2), applied to their differences from \(k\), gives covariance-norm convergence. Nonnegative approximants can be used when \(k\ge0\). The same argument identifies the extended covariance with its absolutely convergent integral in (1).

Put

\[
\beta=3-\Delta,\qquad s=\frac32-\Delta,
\qquad
c_\Delta^{-1}=\int_{\mathbb R^3}(1+|u|^2)^{-\beta}\,du.
\tag{3}
\]

Here \(\beta>3/2\), so \(c_\Delta\) is finite and strictly positive. On the upper-half-space model

\[
\mathbb H^4=\{X=(z,x):z>0,\ x\in\mathbb R^3\},
\qquad ds_H^2=\frac{dz^2+|dx|^2}{z^2},
\]

define

\[
K_X(u)=c_\Delta
\left(\frac{z}{z^2+|x-u|^2}\right)^\beta,
\qquad B_X=\Phi(K_X).
\tag{4}
\]

Each kernel is nonnegative, bounded, and integrable. Formula (4) means its covariance-completion evaluation, not an assumed point value of \(\Phi\). Equivalently,

\[
B(z,x)=z^\Delta(P_{s,z}*\Phi)(x),\qquad
P_{s,z}(u)=c_\Delta\frac{z^{2s}}{(z^2+|u|^2)^{3/2+s}},
\qquad \int P_{s,z}=1.
\tag{5}
\]

This is the positive fractional Poisson kernel in [Caffarelli–Silvestre, Section 2.4, equation (2.3)](https://arxiv.org/html/math/0608640v2), with their \(n=3\), \(a=1-2s\), and height \(y=z\). The normalization and every property used below follow directly from (3)–(5); no boundary conformal invariance or bulk field axiom is taken from that reference.

## Positive smearing and mean-square regularity

Choose smooth cutoffs \(0\le\chi_R\le1\) converging pointwise to one. The covariance integral and dominated convergence give

\[
\Phi(\chi_RK_X)\longrightarrow B_X\quad\text{in }L^2.
\tag{6}
\]

The same convergence holds in every finite \(L^p\) under pairing domination. For even \(2m\), the absolute-test bound gives

\[
\mathbb E|\Phi(h)|^{2m}
\le (2m-1)!!\,Q(|h|,|h|)^m.
\tag{7}
\]

Apply this to the differences of the cutoff kernels, whose absolute covariance norms tend to zero. Hölder's inequality then passes each mixed moment to the limit. In particular the usual nonnegative Ising pairing bound remains valid for any finite family \((B_{X_i})\), and odd moments remain zero when the original law is spin-flip symmetric.

The vectors of cutoff smearings are associated. Their convergence in law passes the association inequality to bounded continuous coordinatewise increasing functions. Thus the bulk point variables are associated in the same sense needed for the covariance comparison bounds. More general nonnegative bulk smearings have the same property by positive integration and approximation.

For a compact set \(L\Subset\mathbb H^4\) and every derivative multi-index \(\alpha\), direct differentiation of (4) gives

\[
|\partial_X^\alpha K_X(u)|
\le C_{L,\alpha}(1+|u|^2)^{-\beta},
\qquad X\in L.
\tag{8}
\]

Consequently \(X\mapsto K_X\) is smooth into \(\mathcal H_Q\), and \(X\mapsto B_X\) is smooth in mean square. Its covariance is jointly smooth even on the bulk diagonal. No almost-sure pointwise regularity assertion is required in what follows.

## Exact hyperbolic covariance

Write \(g\) for a boundary Möbius map and \(G\) for its hyperbolic extension. Its boundary conformal factor satisfies \(g^*\delta=\Omega_g^2\delta\). Away from the possible pole,

\[
\begin{aligned}
K_{GX}(gu)&=\Omega_g(u)^{-\beta}K_X(u),\\
|gu-gv|&=\Omega_g(u)^{1/2}\Omega_g(v)^{1/2}|u-v|,\\
|\det Dg(u)|&=\Omega_g(u)^3.
\end{aligned}
\tag{9}
\]

These identities can be checked on the generators. Translations and orthogonal maps act on \(x,u\), while a dilation acts on \(z,x,u\) with the same factor. For inversion,

\[
g(u)=\frac{u}{|u|^2},\qquad
G(z,x)=\frac{(z,x)}{z^2+|x|^2},\qquad
\Omega_g(u)=|u|^{-2},
\]

and

\[
\frac{z'}{(z')^2+|x'-gu|^2}
=|u|^2\frac{z}{z^2+|x-u|^2},
\qquad (z',x')=G(z,x).
\tag{10}
\]

The generator identities compose to give (9). Substitute \(gu,gv\) into the positive, finite covariance integral for \(B_{GX},B_{GY}\). At each boundary variable the total conformal exponent is

\[
-\beta-\Delta+3=0.
\]

Hence

\[
\mathbb E[B_{GX}B_{GY}]=\mathbb E[B_XB_Y]
\qquad\text{for every hyperbolic isometry }G.
\tag{11}
\]

Removing the finite exceptional boundary points does not change these integrals; their absolute convergence justifies the substitutions. This is invariance of the bulk covariance, with no transformation of the boundary probability law assumed.

The upper-half-space Laplace operator is

\[
\Delta_H=z^2(\partial_z^2+\Delta_x)-2z\partial_z.
\]

Direct differentiation of (4) yields

\[
\Delta_H K_X=\beta(\beta-3)K_X
=-\lambda K_X,
\qquad \lambda=\Delta(3-\Delta)>0.
\tag{12}
\]

By (8), this proves the mean-square equation \((\Delta_H+\lambda)B=0\), and the same equation in either variable of its covariance.

Hyperbolic isometries act transitively on pairs at a fixed distance. Therefore write

\[
\mathbb E[B_XB_Y]=F(r),\qquad
r=d_H(X,Y),\qquad V=F(0)>0.
\tag{13}
\]

The diagonal value is finite by (2), strictly positive by the positive integrand in (1), and independent of the point by (11). The radial form of (12) is

\[
F''(r)+3\coth r\,F'(r)+\lambda F(r)=0,
\qquad r>0.
\tag{14}
\]

Smoothness and isotropy at the diagonal give a smooth even extension along a geodesic, with \(F'(0)=0\). Taking the limit in (14) gives \(4F''(0)+\lambda V=0\). Thus

\[
F(r)=V-\frac{\lambda V}{8}r^2+O(r^4).
\tag{15}
\]

No explicit special-function formula for \(F\) is needed.

## A negative reflected square

Consider the vertical hyperbolic plane \(x_1=0\), with reflection

\[
\vartheta(z,x_1,x_2,x_3)=(z,-x_1,x_2,x_3).
\]

At a fixed height \(z>0\), set

\[
C_z(t)=\mathbb E[B(z,0)B(z,te_1)].
\]

The distance formula is

\[
\cosh d_H((z,0),(z,te_1))=1+\frac{t^2}{2z^2}.
\]

Consequently (15) gives

\[
C_z(t)=V-\frac{\lambda V}{8z^2}t^2+O(t^4).
\tag{16}
\]

For \(t>0\), the linear observable

\[
H_t=B(z,te_1)-B(z,2te_1)
\]

uses two bulk points strictly on the positive side. Translation invariance of the covariance along the boundary directions gives

\[
\begin{aligned}
\mathbb E[(\Theta H_t)H_t]
&=C_z(2t)-2C_z(3t)+C_z(4t)\\
&=-\frac{\lambda V}{4z^2}t^2+O(t^4)<0
\end{aligned}
\tag{17}
\]

for every sufficiently small positive \(t\). Here \(\Theta\) reflects the bulk arguments; all coefficients are real.

This also violates reflection positivity formulated using compact smooth bulk tests. Fix a small \(t\) for which (17) is negative and replace each point variable by a nonnegative unit-integral mollification supported near that point, wholly within \(x_1>0\). Joint covariance continuity makes the reflected square converge to (17), so it remains negative for sufficiently concentrated mollifiers. Either Euclidean or hyperbolic volume can be used with its corresponding unit-integral normalization; both are preserved by this reflection.

Thus the scalar bulk lift fails even linear reflection positivity. The original boundary planar reflection positivity does not contradict this: \(K_X(u)>0\) on both sides of every boundary plane, even when \(X\) lies strictly on one side of the corresponding vertical plane. Positive smearing preserves association, but this smearing does not preserve the half-space support algebra required by reflection positivity. The obstruction is present even when the original field is Gaussian and conformally invariant.

## Boundary recovery and the law-level intertwiner

For a real Schwartz function \(f\), integration in \(x\) defines the bulk smear in \(L^2\), and (5) gives

\[
z^{-\Delta}\int f(x)B(z,x)\,dx
=\Phi(P_{s,z}*f).
\tag{18}
\]

For example the Bochner integral exists because \(\|B(z,x)\|_2=\sqrt V\) and \(f\in L^1\). The kernel in (5) is a probability density of the form \(z^{-3}P_{s,1}(u/z)\). Thus its Fourier multiplier \(m_z(p)\) satisfies \(|m_z(p)|\le1\) and \(m_z(p)\to1\) for every \(p\). The Riesz covariance has Fourier form

\[
Q(f,f)=a_\Delta\int |\widehat f(p)|^2|p|^{2\Delta-3}\,dp,
\qquad a_\Delta>0,
\tag{19}
\]

with the constant depending on the Fourier convention and \(A\). Formula (19) follows, for example, by writing \(|x|^{-2\Delta}=\Gamma(\Delta)^{-1}\int_0^\infty t^{\Delta-1}e^{-t|x|^2}\,dt\) and Fourier-transforming the Gaussian. Its right side is finite for Schwartz \(f\). Dominated convergence therefore proves

\[
\Phi(P_{s,z}*f)\longrightarrow\Phi(f)
\quad\text{in }L^2\quad(z\downarrow0).
\tag{20}
\]

Möbius transformations at the law level need their distributional domain specified. Initially take a compact smooth test \(f\) supported away from the pole of \(g\), and define

\[
\begin{aligned}
(T_g\Phi)(f)&=\Phi(U_gf),\\
(U_gf)(gu)&=\Omega_g(u)^{\Delta-3}f(u).
\end{aligned}
\tag{21}
\]

This is the test-function meaning of \((T_g\Phi)(u)=\Omega_g(u)^\Delta\Phi(gu)\). Its covariance is again (1). The punctured compact tests are dense in \(\mathcal H_Q\): cutting out a ball of radius \(\varepsilon\) around a fixed point costs \(O(\varepsilon^{6-2\Delta})\) in squared covariance norm for a bounded compact test, by rescaling the covariance integral. Ordinary large-radius cutoffs provide the other required approximations. Thus the isometry \(U_g\) extends uniquely to \(\mathcal H_Q\); the inverse Möbius map gives its inverse. This defines the unique covariance-continuous extension of (21), without assuming a direct pullback of every Schwartz function through the pole.

Equation (9) now gives the exact identity in \(\mathcal H_Q\)

\[
U_gK_X=K_{GX},
\qquad
B_X(T_g\Phi)=B_{GX}(\Phi).
\tag{22}
\]

One may verify the first equality by cutting off \(K_X\) at infinity and near the pole, applying (21), and using dominated convergence in the positive covariance integral. Both sides are therefore legitimate covariance-completion evaluations.

If the boundary law is invariant under all the transforms (21), including their covariance-continuous extensions, (22) immediately makes every finite-dimensional bulk law invariant under all hyperbolic isometries. Conversely suppose those finite-dimensional bulk laws are invariant. For each \(g\), (22) identifies the finite-dimensional bulk laws built from \(\Phi\) and \(T_g\Phi\). Mean-square Riemann approximation and the \(L^1\) bound used in (18) then identify their smeared bulk laws. Apply (20), jointly to any finite family of compact smooth tests, to obtain

\[
T_g\Phi\stackrel{\mathrm{law}}=\Phi.
\tag{23}
\]

The recovery argument applies to \(T_g\Phi\) because its covariance is still (1). Equality on punctured tests, followed by covariance-continuous cutoff limits, is an equivalent formulation. This is a full-field law statement, rather than a conclusion drawn from the radial covariance alone.

The scalar deterministic extension therefore gives an exact reformulation of the missing Möbius symmetry, while losing the reflection positivity needed by the proposed bulk operator argument. An extension with additional bulk randomness or a different observable representation would require a separate construction and a separate positivity proof; no impossibility claim about such extensions follows from (17).

## Review

An independent collaborator read and passed the complete written note. The review checked covariance completion, positive-smearing limits, kernel weights and the Möbius intertwiner, the hyperbolic Laplace eigenvalue, the radial Taylor coefficient, the negative reflected square and its smooth-test version, the punctured-domain cutoff extension, and both directions of boundary-law recovery. The cited primary source's Section 2.4 and equation (2.3) were inspected and matched to the notation in (5). The strongest negative conclusion concerns the explicit deterministic lift (4), and does not exclude the boundary Ising conformal limit or another bulk construction.
