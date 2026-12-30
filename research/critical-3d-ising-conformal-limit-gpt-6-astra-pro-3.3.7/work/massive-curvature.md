# Massive radial curvature: a logarithmic Fourier crossover and a finite change of subtraction

Unit **Ising 3.3.7**, batch **008**. Author: **massive_curvature008**.
Date: **2026-10-09 UTC**. Status: complete author derivation, awaiting a complete
nonauthor review. The original non-Gaussian conformal-limit problem remains **OPEN**.

## 1. What is proved, and which model is being varied

The quadratic regulator in this note is a genuine mass in the Gaussian
precision,
\[
 Q_m=\beta(L_{\rm lat}+m^2I),\qquad \beta=\beta_c,\qquad 0<m\le1.
 \tag{MC1}
\]
It changes no off-diagonal Ising coupling. On a fixed finite set, the hard-radius
endpoint still has exactly the original nearest-neighbor Ising weight at
\(\beta_c\): the added diagonal term is constant when every radius is one.
The finite radial paths and all their derivatives have the meanings proved
in [RC1–RC17](radial-curvature.md). No positive-radial-parameter
infinite-volume Gibbs construction is assumed here.

This note studies the thermodynamic limits of those **second derivative
coefficients**, taking the finite-volume derivative first, the outer-volume
limit second with \(m>0\) fixed, and \(m\downarrow0\) last. It proves:

* A uniform lattice Yukawa approximation gives an absolutely summable error
  after extracting the cubic part of the precision-curvature kernel.
* The row-subtracted precision curvature has a quantitative crossover at
  momentum \(k=m\xi\). Its limit is an explicit complete Bernstein function
  of \(|\xi|^2\), with a positive resolvent representation.
* The local row-sum counterterm is
  \(a_\beta\log(1/m)+b_\beta+o(1)\), including existence of a finite part.
  Its subtraction leaves a nonlocal response, and at fixed nonzero lattice
  momentum that response still diverges logarithmically.
* The remaining one-coordinate covariance curvature after row subtraction
  is negative and has the exact leading coefficient
  \(-a_\beta\log(4/3)/(8\pi\beta^2m)\).
  A scalar counterterm that instead cancels this one-coordinate curvature
  differs by the finite amount \(a_\beta\log(4/3)+o(1)\).

The constant \(a_\beta\) is specified below without a numerical value of
\(\beta_c\). These estimates concern the actual original coupling matrix;
they do not supply a non-Gaussian Ising amplitude or a critical interpolation.

**Late comparison with an already published peer result.** After this
derivation and its single exact calibration were complete, root identified
Ising 3.3.6 B15's [RV manuscript](https://github.com/TheorySwampland/ising-model/blob/2b63a3ed6ada2947a7ee7d42574695effad34a52/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch15-radial-matched-source.md)
and its [complete review](https://github.com/TheorySwampland/ising-model/blob/2b63a3ed6ada2947a7ee7d42574695effad34a52/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/batch15-radial-matched-source-review.md).
Both were then read completely at the displayed immutable revision.
RV24–RV28 already prove the same matched multiplier and the same finite
\(\log(4/3)\) difference, with the opposite multiplier sign convention.
Those are credited overlapping results, independently derived here, and
are not claimed as a new discovery by this batch. RV also proves a
positive full Gaussian-source contraction not asserted in this note.
The additional statements here, relative to that checked manuscript,
are the uniform spatial error and \(O_R(m)\) crossover rate, the
existence and explicit separation of the local finite part, the
fixed-lattice-momentum obstruction, and the complete Bernstein/resolvent
representation. Section 10 gives the exact comparison and reading boundary.

## 2. Definitions and main statements

Use the Fourier conventions
\[
 q(k)=2\sum_{j=1}^3(1-\cos k_j),\quad
 {\mathbb T}^3=[-\pi,\pi]^3,\quad
 G_m(z)=\frac1\beta\int_{{\mathbb T}^3}
       \frac{e^{ik\cdot z}}{q(k)+m^2}\frac{dk}{(2\pi)^3},
 \quad g_m=G_m(0),\quad g=G_0(0).
 \tag{MC2}
\]
Opposite boundary faces in the torus are identified. In particular, a
nonzero torus momentum means \(k\notin2\pi\mathbb Z^3\).
The massless integral exists because \(q(k)\asymp |k|^2\) near zero.

Let \(B(r)=\arcsin(r)/\sqrt{1-r^2}-r\), as in RC3. The infinite-volume
off-diagonal and diagonal second-response coefficients are
\[
 \begin{split}
 w_m(z)&=\frac2{g_m}B\!\left(\frac{G_m(z)}{g_m}\right),\qquad z\ne0,\\
 \mu_m&=-\frac1{g_m}\sum_{z\ne0}G_m(z)w_m(z),\\
 S_m&=\sum_{z\ne0}w_m(z),\qquad
 \eta_m^{\rm row}=\mu_m+S_m,\\
 \psi_m(k)&=\sum_{z\ne0}w_m(z)(1-\cos(k\cdot z)),\\
 \alpha_m&=\frac1{48\pi^3\beta^3g_m^4},\qquad
 a_\beta=4\pi\alpha_0=\frac1{12\pi^2\beta^3g^4}.
 \end{split}
 \tag{MC3}
\]
All sums in MC3 are absolutely convergent when \(m>0\).
The infinite-volume diagonal \(\mu_m\) is the diagonal of the matrix called
\(M\) in RC4, not the diagonal of \(Q_m\).

For a scalar local second jet \(\eta\), the precision-curvature symbol and
the one-coordinate covariance-curvature coefficient are
\[
 \begin{split}
 P^{(2)}_{m,\eta}(k)
   &=\eta-\eta_m^{\rm row}+\psi_m(k),\\
 {\cal V}_m(\eta)
   &=\int_{{\mathbb T}^3}
      \frac{\eta_m^{\rm row}-\eta-\psi_m(k)}
           {\beta^2(q(k)+m^2)^2}\frac{dk}{(2\pi)^3}.
 \end{split}
 \tag{MC4}
\]
Section 8 verifies that these are the ordered limits of actual finite
RC derivatives. Notation \({\cal V}_m\) deliberately does not assert that
one may differentiate an already constructed infinite-volume law.

**Theorem 1 — lattice tail with summable error.** Uniformly for
\(0\le m\le1\) and \(z\in\mathbb Z^3\setminus\{0\}\),
\[
 \begin{split}
 &\left|G_m(z)-\frac{e^{-m|z|}}{4\pi\beta|z|}\right|
       \le \frac{C_\beta}{|z|^2},\qquad
 g_m=g-\frac{m}{4\pi\beta}+O_\beta(m^2),\\
 &w_m(z)=\alpha_m\frac{e^{-3m|z|}}{|z|^3}+e_m(z),
       \qquad |e_m(z)|\le C_\beta|z|^{-4},\\
 &e_m\longrightarrow e_0\quad\hbox{in }\ell^1(\mathbb Z^3\setminus\{0\}),
       \qquad \mu_m\longrightarrow\mu_0.
 \end{split}
 \tag{MC5}
\]
There are finite lattice-dependent constants \(b_w,b_\beta\) such that
\[
 S_m=a_\beta\log(1/m)+b_w+o(1),\qquad
 \eta_m^{\rm row}=a_\beta\log(1/m)+b_\beta+o(1),
 \qquad b_\beta=b_w+\mu_0.
 \tag{MC6}
\]

Define \(I(0)=0\), and for \(u>0\) set
\[
 \begin{split}
 I(u)
 &=\int_0^\infty e^{-3r}
       \left(1-\frac{\sin(ur)}{ur}\right)\frac{dr}{r}\\
 &=\frac12\int_0^1\log\!\left(1+\frac{u^2v^2}{9}\right)dv\\
 &=\frac12\log(1+u^2/9)-1+\frac3u\arctan(u/3).
 \end{split}
 \tag{MC7}
\]

**Theorem 2 — Fourier crossover and its spectral structure.** For each
finite \(R\) there is a constant \(C_{\beta,R}\) such that
\[
 \sup_{|\xi|\le R}
 \left|\psi_m(m\xi)-a_\beta I(|\xi|)\right|
 \le C_{\beta,R}m
 \tag{MC8}
\]
for all sufficiently small positive \(m\). Set \(F(s)=I(\sqrt s)\).
It has the exact positive representations
\[
 \begin{split}
 F(s)&=\int_9^\infty
       \frac{s}{s+t}\frac{1-3/\sqrt t}{2t}\,dt,\qquad s\ge0,\\
 F(s)&=\int_0^\infty(1-e^{-su})\ell(u)\,du,\qquad
 \ell(u)=\frac12\int_9^\infty(1-3/\sqrt t)e^{-tu}\,dt.
 \end{split}
 \tag{MC9}
\]
In particular \(\ell\) is completely monotone, so \(F\) is a complete
Bernstein function in the definition recalled in Section 6. The function
\(F\) is strictly increasing, is analytic on
\(\mathbb C\setminus(-\infty,-9]\), and
\[
 \begin{split}
 &\frac16\log(1+s/9)\le F(s)
       \le\frac12\log(1+s/27),\\
 &F(s)=\frac{s}{54}-\frac{s^2}{1620}+O(s^3)\quad(s\downarrow0),\\
 &F(s)=\frac12\log s-\log3-1+O(s^{-1/2})\quad(s\to\infty).
 \end{split}
 \tag{MC10}
\]
For every fixed nonzero torus momentum \(k\), there is a finite
\(b(k)\) with
\[
 \psi_m(k)=a_\beta\log(1/m)+b(k)+o(1).
 \tag{MC11}
\]
Consequently, for any scalar choice \(\eta_m\), the two quantities
\(P^{(2)}_{m,\eta_m}(0)\) and \(P^{(2)}_{m,\eta_m}(k)\) cannot both remain
bounded as \(m\downarrow0\). This last assertion concerns fixed lattice
momenta; it does not contradict the rescaled finite limit MC8.

**Theorem 3 — covariance response and the finite difference of subtractions.**
For any uniformly bounded scalar family \(\eta_m\),
\[
 \lim_{m\downarrow0}\frac{m\,{\cal V}_m(\eta_m)}{\log(1/m)}
       =\frac{a_\beta}{8\pi\beta^2}.
 \tag{MC12}
\]
The row-subtracted coefficient instead satisfies
\[
 \lim_{m\downarrow0}m\,{\cal V}_m(\eta_m^{\rm row})
       =-\frac{a_\beta}{8\pi\beta^2}\log(4/3).
 \tag{MC13}
\]
There is a unique scalar \(\eta_m^{\rm var}\) which makes
\({\cal V}_m(\eta_m^{\rm var})=0\), and
\[
 \begin{split}
 \eta_m^{\rm row}-\eta_m^{\rm var}
      &\longrightarrow a_\beta\log(4/3),\\
 P^{(2)}_{m,\eta_m^{\rm var}}(m\xi)
      &\longrightarrow
          a_\beta\big[I(|\xi|)-\log(4/3)\big]
 \end{split}
 \tag{MC14}
\]
locally uniformly in \(\xi\). Thus exact cancellation of this coefficient
of one-coordinate variance is different from cancellation of the
zero-momentum precision coefficient. MC14 specifies a scalar coefficient,
not an infinite-volume variance-matching Gibbs branch.

## 3. A uniform lattice Yukawa estimate

### 3.1 Positivity, basic bounds, and the correlation gap

On a finite set \(H\), retain diagonal \(\beta(6+m^2)\) at the boundary:
\[
 Q_{m,H}=\beta((6+m^2)I-A_H).
\]
Its Neumann expansion is nonnegative and increases, on each fixed pair,
to the full-space expansion as \(H\uparrow\mathbb Z^3\). For \(m>0\),
the latter expansion gives exactly
\[
 G_m\ge0,\qquad
 \sum_zG_m(z)=\frac1{\beta m^2},\qquad
 \frac1{7\beta}\le g_m\le g,\qquad G_m(z)\le G_0(z).
 \tag{MC15}
\]
The diagonal lower bound uses the zero-step term. Fourier integration
shows \(g<\infty\). The finite Gaussian conditional-variance identity
used in RC22 gives, for every distinct pair,
\[
 0\le \frac{G_{m,H}(x,y)}
                  {\sqrt{G_{m,H}(x,x)G_{m,H}(y,y)}}
 \le r_*:=\sqrt{1-\frac1{7\beta g}}<1.
 \tag{MC16}
\]
The expression under the square root is positive since
\(g\ge1/(6\beta)\). Passage to the fixed-pair limit gives the same gap
for \(G_m(z)/g_m\). Thus the Taylor remainder in the cubic expansion of
\(B\) is uniform for all these correlations. No uniform lower bound on
the spectral gap of a massless finite box is being used.

### 3.2 The spatial error by two Fourier derivatives

Take a smooth cutoff \(\chi\), equal to one near zero and supported in
a ball strictly inside the torus. On this ball,
\[
 q(p)\asymp|p|^2,\quad
 |p|^2-q(p)=O(|p|^4),\quad
 \partial^\gamma(|p|^2-q(p))=O(|p|^{4-|\gamma|})
 \quad(|\gamma|\le2).
\]
Let
\[
 A_m(p)=\chi(p)
 \left[\frac1{q(p)+m^2}-\frac1{|p|^2+m^2}\right].
\]
The quotient rule and the preceding vanishing orders imply
\[
 |\partial^\gamma A_m(p)|
   \le C(|p|^2+m^2)^{-|\gamma|/2},
 \qquad |\gamma|\le2,\quad 0<m\le1,
 \tag{MC17}
\]
after including a harmless fixed bound on the support where derivatives
of the cutoff occur. To check this estimate, each derivative on the
fourth-order numerator loses at most one power of \(|p|\), and each
derivative on the inverse denominators loses at most one power of
\((|p|^2+m^2)^{1/2}\). The numerator then restores four such powers.
In three dimensions, the bound on every second derivative is uniformly
integrable. Two integrations by parts in a coordinate with
\(|z_j|\ge |z|/\sqrt3\) give
\[
 |\check A_m(z)|\le C|z|^{-2}.
\]

The torus multiplier \((1-\chi)/(q+m^2)\) has uniformly integrable
second derivatives. It is periodic and smooth, so the same integrations
have no boundary term at integer \(z\). For the continuum multiplier
\((1-\chi)/(|p|^2+m^2)\), its second derivatives on \(\mathbb R^3\) are
uniformly integrable: at infinity they are \(O(|p|^{-4})\), and its
support avoids zero. Its inverse Fourier transform is consequently
bounded by \(C|z|^{-2}\) away from zero as well.

The last statement can be formulated without a nonconvergent absolute
Fourier integral. Regard the multiplier as a tempered distribution.
Multiplication of its inverse transform by \(-z_j^2\) equals the
ordinary bounded continuous inverse transform of its \(L^1\) second
derivative. On the open set \(z_j\ne0\), this identifies the distribution
with a function and gives the stated bound. This also follows by smooth
Fourier cutoffs and integration by parts against a Schwartz test function;
no unsuppressed boundary integral at infinity is retained.

Finally, the continuum inverse transform of \((|p|^2+m^2)^{-1}\) is
\[
 \int_0^\infty e^{-m^2t}(4\pi t)^{-3/2}
            e^{-|z|^2/(4t)}\,dt
   =\frac{e^{-m|z|}}{4\pi|z|}.
 \tag{MC18}
\]
The Gaussian transform justifies the identity as a distribution, and the
positive heat integral evaluates the function off the origin. For example,
substitute \(u=|z|/(2\sqrt t)\), then use
\(\int_0^\infty e^{-u^2-a^2/u^2}du=(\sqrt\pi/2)e^{-2a}\).
The latter identity follows by differentiating in \(a>0\), substituting
\(v=a/u\) in the derivative, and fixing the constant at \(a=0\).
Combining the three multiplier pieces proves the spatial estimate in MC5.
At \(m=0\), the same result follows by dominated convergence of the torus
integral and the explicit continuum expression. In particular,
\(G_0(z)\le C_\beta/|z|\) for nonzero lattice \(z\).

### 3.3 The diagonal expansion

Subtract the two torus resolvents:
\[
 g-g_m=\frac1\beta\int_{{\mathbb T}^3}
       \frac{m^2}{q(p)(q(p)+m^2)}\frac{dp}{(2\pi)^3}.
\]
Replacing the low-momentum integrand by
\(m^2/[|p|^2(|p|^2+m^2)]\), and completing its integral to
\(\mathbb R^3\), incurs \(O_\beta(m^2)\).
Indeed the low-momentum difference is bounded by
\(Cm^2/(|p|^2+m^2)\): apply the mean-value theorem to
\(v\mapsto[v(v+m^2)]^{-1}\), use \(q-|p|^2=O(|p|^4)\),
and \(q\asymp |p|^2\). This bound is uniformly integrable after division
by \(m^2\). The omitted and added high-momentum terms are also
\(O(m^2)\), since their denominator is bounded away from zero locally
and their continuum tail is \(O(m^2|p|^{-4})\).
The full continuum integral is
\[
 \int_{\mathbb R^3}\frac{m^2}{|p|^2(|p|^2+m^2)}
             \frac{dp}{(2\pi)^3}
 =\frac{m^2}{2\pi^2}\int_0^\infty\frac{dr}{r^2+m^2}
 =\frac{m}{4\pi}.
 \tag{MC19}
\]
This proves the diagonal expansion, and in particular
\(\alpha_m-\alpha_0=O_\beta(m)\).

### 3.4 Extraction of the cubic tail

The correlation gap MC16 and the already proved positive expansion
\(B(r)=\frac23r^3+O(r^5)\) imply
\[
 w_m(z)=\frac4{3g_m^4}G_m(z)^3+O_\beta(G_m(z)^5).
\]
Both \(G_m(z)\) and its Yukawa approximation are bounded by \(C_\beta/|z|\).
The difference of their cubes is therefore \(O_\beta(|z|^{-4})\), by
the spatial estimate. This gives precisely the constant \(\alpha_m\)
and the remainder in MC5. Pointwise resolvent convergence and the
summable \(|z|^{-4}\) bound imply \(e_m\to e_0\) in \(\ell^1\).
Also
\[
 |G_m(z)w_m(z)|\le C_\beta|z|^{-4}.
\]
Together with \(g_m\to g>0\), this proves \(\mu_m\to\mu_0\).
This closes all local and summability assertions in Theorem 1.

## 4. The logarithmic local counterterm, including its finite part

Put \(h_m(z)=e^{-3m|z|}/|z|^3\) for \(z\ne0\), and set \(h_m(0)=0\).
Let \(C_z=z+[-1/2,1/2]^3\), with boundaries disregarded. The difference
between \(h_m(z)\) and its integral over \(C_z\) is bounded by
\(C|z|^{-4}\) for \(|z|\ge2\), uniformly for \(0\le m\le1\).
In fact
\[
 |\nabla(e^{-3m|x|}|x|^{-3})|
 \le C e^{-3m|x|}
       \left(m|x|^{-3}+|x|^{-4}\right)
 \le C|x|^{-4};
\]
the last step uses boundedness of \(u e^{-u}\).
The finitely many remaining noncentral cells cause no singularity.

It follows by dominated convergence that the sum of these cell
differences has a finite limit. Define
\[
 \begin{split}
 \kappa_{\rm lat}
 &=\sum_{z\ne0}
     \left[|z|^{-3}-\int_{C_z}|x|^{-3}\,dx\right]
       +\int_{B_1\setminus C_0}|x|^{-3}\,dx,\\
 c_{\rm rad}
 &=\int_0^1\frac{e^{-3u}-1}{u}\,du
       +\int_1^\infty\frac{e^{-3u}}u\,du .
 \end{split}
 \tag{MC20}
\]
Here \(C_0\subset B_1\). Every sum and integral displayed in MC20 is
absolutely convergent. Splitting the continuum integral outside \(C_0\)
at the unit sphere gives
\[
 \sum_{z\ne0}h_m(z)
 =4\pi\log(1/m)+\kappa_{\rm lat}+4\pi c_{\rm rad}+o(1).
 \tag{MC21}
\]
For its radial part, change variables \(u=mr\) in
\(\int_1^\infty e^{-3mr}\,dr/r\), subtract \(1/u\) between \(m\) and
one, and use dominated convergence. This proves the finite part without
using an unspecified continuum cutoff constant.

Since
\((\alpha_m-\alpha_0)\log(1/m)=O(m\log(1/m))\to0\)
and \(e_m\to e_0\) in \(\ell^1\), the constants in MC6 can be chosen as
\[
 b_w=\sum_{z\ne0}e_0(z)
       +\alpha_0(\kappa_{\rm lat}+4\pi c_{\rm rad}),
 \qquad b_\beta=b_w+\mu_0.
 \tag{MC22}
\]
The finite lattice constants need not be evaluated to obtain the
universal difference in Theorem 3.

## 5. Quantitative passage from the lattice symbol to the crossover

### 5.1 The summable error contributes only \(O(|k|)\)

Annular counting and \(1-\cos(k\cdot z)\le C\min\{|k|^2|z|^2,1\}\) give
\[
 \left|\sum_{z\ne0}e_m(z)(1-\cos(k\cdot z))\right|
 \le C_\beta |k|,\qquad k\in[-\pi,\pi]^3 .
 \tag{MC23}
\]
For \(0<|k|\le1\), sum the \(|z|^{-4}\) bound below and above
\(|z|=|k|^{-1}\); both contributions are \(O(|k|)\).
For larger \(k\), use the uniform \(\ell^1\) norm and enlarge the
constant. This estimate does not require a derivative of \(e_m\).

### 5.2 A cell comparison with a uniform \(O_R(m)\) error

Fix \(|\xi|\le R\), and define on \(\mathbb R^3\setminus\{0\}\)
\[
 f_{m,\xi}(x)=e^{-3m|x|}|x|^{-3}
                  (1-\cos(m\xi\cdot x)).
\]
Near zero, \(f_{m,\xi}(x)\le C_Rm^2/|x|\), so its integral over \(C_0\)
is \(O_R(m^2)\). At radius \(r\ge1/2\), its gradient is bounded by a
constant times
\[
 e^{-3mr}\left[
  (mr^{-3}+r^{-4})\min\{R^2m^2r^2,1\}
       +mRr^{-3}\min\{Rmr,1\}\right].
\]
The integral of this bound over \(r\ge1/2\) is \(O_R(m)\).
After setting \(u=mr\), the three radial integrals are \(m\) times
convergent integrals respectively bounded near zero by \(Cu\), \(C\),
and \(C\). Their tails have exponential decay. The same bound controls
the sum of suprema over noncentral unit cells: on cells of sufficiently
large radius, neighboring radii are comparable and the exponential
ratio is uniformly bounded; the finitely many other cells give
\(O_R(m^2)\). The mean-value theorem on each cell therefore yields
\[
 \left|\sum_{z\ne0}h_m(z)(1-\cos(m\xi\cdot z))
       -\int_{\mathbb R^3}f_{m,\xi}(x)\,dx\right|
 \le C_Rm.
 \tag{MC24}
\]
Changing variables \(y=mx\) and integrating over the sphere gives exactly
\[
 \int_{\mathbb R^3}f_{m,\xi}(x)\,dx
   =4\pi\int_0^\infty e^{-3r}
       \left(1-\frac{\sin(|\xi|r)}{|\xi|r}\right)\frac{dr}{r}.
\]
Combining MC23, MC24 and
\(\alpha_m-\alpha_0=O_\beta(m)\) proves MC8, including its uniformity.

A bound needed for the all-momentum integral in Section 7 is
\[
 T_m(k):=\sum_{z\ne0}h_m(z)(1-\cos(k\cdot z))
       \le C\log\!\left(1+\frac{|k|^2}{m^2}\right),
 \quad 0<m\le1,\ k\in[-\pi,\pi]^3.
 \tag{MC25}
\]
To prove it, use the same annular count with
\(\min\{|k|^2r^2,1\}\).
When \(|k|\le m\), the bound by \(|k|^2r^2\) gives \(C|k|^2/m^2\),
which is comparable to the right side. When \(|k|>m\), split at
\(r=|k|^{-1}\) and \(r=m^{-1}\); the contributions are bounded by
a constant, \(C\log(|k|/m)\), and a constant. If \(|k|>1\), the
first splitting radius is below the lattice spacing and can be omitted.
The right side is then already bounded below by a positive constant.
The finitely many smallest shells obey the same bounds.

### 5.3 Fixed lattice momentum is a different limit

For a fixed nonzero torus momentum, choose \(j\) with \(e^{ik_j}\ne1\).
For \(m>0\), absolute summation permits the identity
\[
 \sum_z h_m(z)e^{ik\cdot z}
 =\frac1{1-e^{ik_j}}\sum_z
      [h_m(z)-h_m(z-e_j)]e^{ik\cdot z}.
 \tag{MC26}
\]
The differences on the right are bounded by \(C|z|^{-4}\) outside a
fixed finite set, uniformly in \(m\), by the gradient estimate in
Section 4. They converge pointwise. Thus the right side has a finite
limit as \(m\downarrow0\). This is a defined conditional Fourier value
for \(h_0\), not a claim that \(h_0\in\ell^1\).

Subtracting its real part from MC21, then using the \(\ell^1\) limit
of the remainders and \(\alpha_m-\alpha_0=O(m)\), proves MC11.
The identity
\[
 P^{(2)}_{m,\eta_m}(k)-P^{(2)}_{m,\eta_m}(0)=\psi_m(k)
\]
then proves the two-momentum obstruction, for arbitrary signs or
divergence rates of the scalar counterterm.

## 6. Evaluation, positive spectrum, and the logarithmic operator

Use
\(\sin(ur)/(ur)=\int_0^1\cos(uvr)\,dv\).
All integrands in the resulting difference are nonnegative, so Tonelli
applies. Differentiation in a real parameter \(a\) gives
\[
 \frac{d}{da}\int_0^\infty e^{-3r}
                    (1-\cos(ar))\,\frac{dr}{r}
 =\int_0^\infty e^{-3r}\sin(ar)\,dr
 =\frac{a}{9+a^2}.
\]
The integral vanishes at \(a=0\), so it equals
\(\frac12\log(1+a^2/9)\). Integrating in \(v\) gives both remaining
expressions in MC7, with a removable singularity at \(u=0\).

For \(c>0\),
\[
 \log(1+s/c)=\int_c^\infty\frac{s}{t(t+s)}\,dt.
\]
Insert \(c=9/v^2\) in the middle expression of MC7 and interchange
positive integrals. At a fixed \(t\ge9\), the allowed interval is
\(3/\sqrt t\le v\le1\). This proves the first MC9 representation.
Using
\[
 \frac{s}{s+t}=\int_0^\infty(1-e^{-su})\,t e^{-tu}\,du
\]
proves the second one. For \(u>0\), differentiating \(\ell\) any finite
number of times under its exponential integral shows
\((-1)^n\ell^{(n)}(u)\ge0\). Its Lévy integrability
\(\int_0^\infty\min\{1,u\}\ell(u)\,du<\infty\) follows from \(F(1)<\infty\),
since \(1-e^{-u}\) is comparable to \(\min\{1,u\}\).
This directly verifies the definition: a complete Bernstein function
has a Bernstein Lévy representation with a completely monotone density.
Only this terminology and definition are taken from the primary source
listed in Section 10; no representation theorem is needed for our proof.

The resolvent integral is locally uniformly convergent on
\(\mathbb C\setminus(-\infty,-9]\), proving the stated analyticity.
It also has nonnegative imaginary part in the upper half-plane because
\[
 \operatorname{Im}\frac{s}{s+t}
   =\frac{t\,\operatorname{Im}s}{|s+t|^2}\ge0.
\]
This is an explicit positive spectral representation of the **curvature
symbol**. It is not a proved spectral representation of a positive-parameter
interacting two-point function.

The lower bound in MC10 uses concavity:
\(\log(1+av^2)\ge v^2\log(1+a)\) for \(0\le v\le1\).
The upper bound is Jensen's inequality and \(\int_0^1v^2\,dv=1/3\).
The Taylor coefficients are
\[
 F(s)=\sum_{n\ge1}
       \frac{(-1)^{n+1}}{2n(2n+1)9^n}s^n,
 \qquad |s|<9.
 \tag{MC27}
\]
The large-\(s\) assertion follows directly from MC7. The integral
derivative is strictly positive on \(s\ge0\), and \(F(s)\to\infty\).

One concrete operator interpretation, requiring no transfer theorem, is
\[
 I(|\xi|)
 =\int_{\mathbb R^3}(1-\cos(\xi\cdot y))
       \frac{e^{-3|y|}}{4\pi|y|^3}\,dy.
 \tag{MC28}
\]
The positive spatial measure has finite integral against
\(\min\{1,|y|^2\}\); thus on Schwartz functions this defines a
nonnegative translation-invariant quadratic form with multiplier
\(F(|\xi|^2)\). Its low-momentum behavior is \(|\xi|^2/54\);
its high-momentum growth is \(\log|\xi|\) up to an additive constant.
The descriptive connection to a logarithmic function of the Laplacian
is exactly this multiplier statement.

The positive resolvent representation also proves a finite-dimensional
matrix monotonicity fact directly. If \(0\le A\le B\) are Hermitian
matrices, then
\((A+tI)^{-1}\ge(B+tI)^{-1}\) for \(t>0\), by conjugation with
\((A+tI)^{1/2}\) and inversion of a matrix at least \(I\).
Hence \(A(A+tI)^{-1}\le B(B+tI)^{-1}\). Integrating in MC9 gives
\(F(A)\le F(B)\). No claim about a critical Gibbs measure follows
from this property of the limiting coefficient.

## 7. The remaining covariance response and the constant \(\log(4/3)\)

Write
\[
 A_m=\int_{{\mathbb T}^3}
       \frac1{\beta^2(q(k)+m^2)^2}\frac{dk}{(2\pi)^3},
 \qquad
 J_m=\int_{{\mathbb T}^3}
       \frac{\psi_m(k)}{\beta^2(q(k)+m^2)^2}\frac{dk}{(2\pi)^3}.
 \tag{MC29}
\]
These are positive for \(m>0\), and
\({\cal V}_m(\eta)=(\eta_m^{\rm row}-\eta)A_m-J_m\).

### 7.1 All momenta in the rescaled integral are controlled

The torus bound \(q(k)\ge c|k|^2\) gives
\[
 mA_m\longrightarrow
 \frac1{\beta^2}\int_{\mathbb R^3}
        \frac1{(1+|\xi|^2)^2}\frac{d\xi}{(2\pi)^3}
 =\frac1{8\pi\beta^2}.
 \tag{MC30}
\]
Indeed, set \(k=m\xi\), extend by zero outside the expanding torus,
and dominate by \(C(1+|\xi|^2)^{-2}\).

For \(J_m\), first separate
\(\psi_m=\alpha_m T_m+E_m^{\rm sym}\), where MC23 gives
\(|E_m^{\rm sym}(k)|\le C_\beta|k|\).
The entire latter contribution after multiplication by \(m\) is bounded by
\[
 C_\beta m\int_0^{\pi\sqrt3}
              \frac{r^3}{(r^2+m^2)^2}\,dr
       =O_\beta(m\log(1/m)+m)\longrightarrow0.
 \tag{MC31}
\]
One must not instead try to dominate its rescaled integrand by
\(|\xi|/(1+|\xi|^2)^2\), which is not integrable in dimension three.

For the leading term, MC25 gives the integrable rescaled majorant
\[
 \frac{C_\beta\log(1+|\xi|^2)}{(1+|\xi|^2)^2}.
\]
MC24 gives its pointwise limit. Therefore
\[
 mJ_m\longrightarrow
 \frac{a_\beta}{\beta^2}\int_{\mathbb R^3}
       \frac{I(|\xi|)}{(1+|\xi|^2)^2}\frac{d\xi}{(2\pi)^3}.
 \tag{MC32}
\]
This proves that using only a compact-\(\xi\) crossover has not discarded
an uncontrolled momentum tail.

### 7.2 Exact evaluation of the continuum integral

For \(a,b>0\), differentiation in \(b\), partial fractions, and the
vanishing limit after subtracting \((\pi/a)\log b\) at \(b=\infty\)
give
\[
 \int_0^\infty\frac{\log(r^2+b^2)}{r^2+a^2}\,dr
    =\frac{\pi}{a}\log(a+b).
\]
The differentiated integrals are absolutely convergent. The constant
can also be fixed by dominated convergence of
\(\log(1+r^2/b^2)/(r^2+a^2)\) as \(b\to\infty\).
Applying \(1+(a/2)\partial_a\) to this identity and setting \(a=1\)
gives, after subtracting the constant \(2\log b\),
\[
 \int_0^\infty\frac{r^2}{(1+r^2)^2}
       \log(1+r^2/b^2)\,dr
 =\frac\pi2\left[\log(1+1/b)+\frac1{1+b}\right].
 \tag{MC33}
\]
Use the middle formula MC7, set \(b=3/v\), and apply Tonelli.
The sum of the two elementary integrals
\[
 \int_0^1\log(1+v/3)\,dv=4\log(4/3)-1,\qquad
 \int_0^1\frac{v}{3+v}\,dv=1-3\log(4/3)
\]
then yields
\[
 \int_{\mathbb R^3}
       \frac{I(|\xi|)}{(1+|\xi|^2)^2}\frac{d\xi}{(2\pi)^3}
 =\frac1{2\pi^2}\int_0^\infty
       \frac{r^2 I(r)}{(1+r^2)^2}\,dr
 =\frac{\log(4/3)}{8\pi}.
 \tag{MC34}
\]
The positive sign agrees with MC28.

Combining MC6 and MC29–MC34 proves MC12 and MC13.
Since the slope of \({\cal V}_m\) in \(\eta\) is \(-A_m<0\), its
unique scalar zero is
\[
 \eta_m^{\rm var}=\eta_m^{\rm row}-J_m/A_m.
 \tag{MC35}
\]
Equations MC30 and MC32–MC34 give
\(J_m/A_m\to a_\beta\log(4/3)\).
MC8 and MC4 now give both claims in MC14.
In particular the limiting variance-matched precision curvature is
negative at \(\xi=0\) and changes sign at the unique positive \(u\)
satisfying \(I(u)=\log(4/3)\).
This is a sign change of a derivative coefficient, not an instability
theorem for an actual interacting covariance.

## 8. Ordered finite-volume origin and unchanged hard Ising endpoint

Fix \(m>0\). On each finite \(H\), use \(Q_{m,H}\) as in Section 3.1,
choose the first radial jet
\(\tau'_{H,x}(0)=G_{m,H}(x,x)^{-1}\), and choose a fixed scalar
second jet \(\tau''_{H,x}(0)=\eta\).
RC6 is then an identity between actual finite-volume derivatives:
\[
 C''_{m,H}(0)=G_{m,H}(M_{m,H}-\eta I)G_{m,H}.
\]
Every fixed-pair entry of \(M_{m,H}\) converges to the kernel with
off-diagonal \(w_m\) and diagonal \(\mu_m\). The diagonal claim follows
by the uniform fourth-power majorant already used in MC5.

For completeness, the contractions also converge. Uniformly in \(H\),
\[
 0\le G_{m,H}(x,y)\le G_m(x-y),\quad
 0\le (M_{m,H})_{xy}\le C_\beta G_m(x-y)^3\ (x\ne y),\quad
 |(M_{m,H})_{xx}|\le C_\beta .
\]
For fixed \(m>0\), \(G_m\in\ell^1\cap\ell^2\) by MC15. The double
off-diagonal majorant for the entry at \(0,0\) is summable, for example
by the convolution bound
\(\|G_m\|_2^2\|G_m^3\|_1<\infty\).
The diagonal majorant is \(C_{\beta,\eta}\|G_m\|_2^2\).
Dominated convergence therefore identifies its outer-volume limit
with MC4. Fourier transformation is valid because all convolution
kernels are summable at fixed positive mass.
Taking \(\eta=\eta_m^{\rm row}\) or \(\eta_m^{\rm var}\) is legitimate
for each fixed \(m\); both are finite real numbers.

The explicit positive jet realization in RC13 applies to every such
finite \(Q_{m,H}\) and every finite local second jet. It has
\(\tau_x(t)\ge0\), the prescribed first and second jets, and a bounded
difference \(\tau_x(t)-t\) for fixed \(m,H\). Its finite hard endpoint
is the Ising model with off-diagonal coupling \(J_{xy}=\beta_c\) on
nearest-neighbor edges. The diagonal contribution
\(\frac12\beta_c(6+m^2)\sum_x\phi_x^2\) at \(|\phi_x|=1\) is
independent of the signs, so neither the mass nor the retained boundary
diagonal changes that free-boundary sign law.

The statement is thus tied to the original Ising coupling and
finite endpoint. The conclusions here have the order
\[
 \text{two radial derivatives in finite }H
 \quad\longrightarrow\quad H\uparrow\mathbb Z^3\text{ at fixed }m>0
 \quad\longrightarrow\quad m\downarrow0 .
 \tag{MC36}
\]
The separate finite hard-radius limit is taken on a fixed \(m,H\).
No exchange with that limit, no positive-time thermodynamic radial
construction, and no uniform Taylor remainder in \(m,H\) has been proved.
In particular the logarithmic growth of the chosen jets prevents
invoking RC14 with a mass-independent bound on those jets.

## 9. What this decides and the next usable estimate

**A local mass subtraction does not remove the new spatial response.**
Its divergent part and finite lattice part are explicitly separated
in MC6 and MC22. After row subtraction, MC8 retains a positive
nonlocal symbol with a resolved momentum dependence. At fixed
nonzero lattice momentum it even retains the logarithmic divergence
MC11. A scalar local counterterm cannot make the zero and a fixed
nonzero momentum simultaneously bounded at the coefficient level.

**A variance condition and a zero-momentum condition have a finite,
nonzero difference.** The precise difference MC14 was invisible to
the order estimates \(L\log L\) and \(\log L\) alone. It comes from
integrating the full crossover with two massive propagators.
The ultraviolet lattice-dependent finite part cancels in this
difference; the remaining number is \(a_\beta\log(4/3)\).

**The spectral connection is controlled.** The complete Bernstein
representation applies to the calculated curvature multiplier. Its
positive resolvent density starts at the dimensionless value \(9=3^2\),
as follows from three Yukawa propagators. It supplies positivity and
matrix monotonicity for this coefficient. It does not establish
reflection positivity, a Källén–Lehmann representation, or conformal
covariance for an interacting Ising scaling field.

**The next parameter scale is explicit but not yet justified.**
At \(k=m\xi\), the unperturbed precision has size
\(\beta m^2(1+|\xi|^2)\), whereas the second precision coefficient
has a nonzero \(O(1)\) crossover. A radial parameter of order \(t=m\)
therefore makes its formal quadratic correction comparable to the
unperturbed precision. Turning this comparison into a theorem requires
a positive-parameter construction and a remainder estimate uniform
in the joint regime \(t=sm\), outer volume large, and bounded
\(\xi\). No such estimate is inferred from the two derivatives.
One concrete continuation is to seek that uniform remainder for the
row or variance subtraction and then estimate the normalized
fourth-response integral for the original growing spatial source.

The original fixed pure-power normalization, nonzero fourth-deficit
amplitude, all-real-mesh law and Schwartz mixed moments, full OS
including clustering, smooth off-diagonal kernels, and full Möbius
covariance all remain unproved. Neither the regulator nor the
coefficient limits change those goals.

## 10. Sources, validation, and reading boundary

The complete root AGENTS.md, own ENTRY.md, input/problem.md and
input/README.md were read. AGENTS2.md was not read.
The complete [RC manuscript](radial-curvature.md) and
[complete nonauthor RC review](../msg/radial-curvature-review.md)
were read, including the finite path realization, the meaning of
inverse-covariance derivatives, and the prohibited limit exchanges.
Only their already reviewed finite response formula and endpoint
realization are used as inherited mathematical premises. The massive lattice
bounds, exact crossover, finite part, fixed-momentum obstruction,
and coefficient integrals in this note were derived before the late peer
comparison described in Section 1.

For that comparison, the complete actual RV1–RV34 manuscript of Ising
3.3.6 B15 and its complete nonparticipant review were read at commit
2b63a3ed6ada2947a7ee7d42574695effad34a52. Their Git blobs are respectively
c0194526e0feceec0cac4fb0a776c270b2138109 and
87d94066130f7b0e7ce38563c05bf8422ab6d596.
With \(\mu=m\), its \(\Gamma=a_\beta\),
\(a_\mu=J_m/A_m=\eta_m^{\rm row}-\eta_m^{\rm var}\), and
\(\mathcal M_\mu(k)=-P^{(2)}_{m,\eta_m^{\rm var}}(k)\).
Thus RV25–RV28 contain the limit and scalar difference in MC14 and the
radial function MC7; MC13 also follows from its scalar difference and
its massive convolution normalization. RV uses finite periodic tori
with the actual local matching branch, whereas our finite origin in
Section 8 uses killed Gaussian matrices and fixed scalar second jets,
followed by the same fixed-mass translation-invariant coefficient.
Neither argument identifies a positive-time infinite-volume matching
law or an original Ising scaling limit. Its further positive Gaussian
source theorem RV32–RV34 was read and found consistent, but is not
silently included among this branch's claims. No RV theorem was needed
to repair or complete the analytic proof above, and no experiment was
rerun after the comparison. The handoff preserves the pre-comparison
author identity and the exact overlap map.

For terminology, the primary paper by Chang-Song Deng and René L.
Schilling, [Complete Bernstein functions and subordinators with nested
ranges: a note on a paper by P. Marchal](https://arxiv.org/pdf/1606.04610v2),
arXiv:1606.04610v2, was opened. Its definition of Bernstein and complete
Bernstein functions across printed pages 1–2 was read, in addition to
the surrounding paper text returned by retrieval. Only that definition
is used: the claimed class membership follows from the explicit
positive density and differentiation proof in Section 6. The paper's
nested-range theorem and its representation characterizations are
not needed. An initial search also returned book listings and mirrors;
none supplies an adopted theorem. This note makes no priority claim
relative to the literature.

The new exact-arithmetic calibration is
[check/massive_curvature.py](../check/massive_curvature.py), with its
single execution recorded in
[check/massive_curvature.json](../check/massive_curvature.json).
It compares independently expressed Taylor coefficients from the
radial integral, closed form, and spectral density, and verifies the
rational partial fractions used to evaluate the remaining continuum
integral. It does not test a thermodynamic limit or replace the
analytic estimates. No old checker is executed. The
[handoff](../msg/massive-curvature.md) records exact artifact identities,
actual execution details, and the proof points for independent review.

