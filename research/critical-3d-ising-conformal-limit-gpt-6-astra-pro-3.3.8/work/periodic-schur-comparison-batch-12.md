# Periodic conditional elimination: covariance, contact term and scale amplitude

Unit **Ising 3.3.8**, batch 12. Author: **audit_geometry**.
Research date: 2026-10-11 UTC. **Status: complete analytic author draft;
independent nonauthor review is pending.**

The actual period-seven elimination constructed in unit 3.3.9 preserves
the two-point function of every pair of real Schwartz sources, on the
original mesh, with an absolute error of order \(N^3\). Relative to the
original critical variance the error is \(O(\chi_{\lceil N\rceil}^{-1})\).
The same source-independent coarse observable preserves every fixed
Gaussian scale derivative and the existing signed amplitude criterion.
These are comparisons for one actual elimination. They do not provide
contraction between successive effective models.

The conditional-projection part of the covariance estimate is already a
direct consequence of PD. The additional estimate here retains PD's one
closed-star observable for all sources: signed periodic relocation has
variance \(O(N)\), which pays its cross covariance with a critical smooth
field at order \(N^3\). The averaged conditional residual also has an
explicit, strictly positive contact covariance at the \(N^{-3/2}\) scale.
No Gaussian law or independence is inferred from that covariance.

## 1. Original model, adopted results and the exact coarse observable

Throughout,
\[
 \mu=\mu_{\beta_c}^{\mathrm f},\qquad
 G(x-y)=E_\mu\sigma_x\sigma_y
 \tag{PC1}
\]
is the zero-field infinite critical free state of the specified
three-dimensional nearest-neighbor Ising model with unit couplings.
The state is translation invariant and spin-flip symmetric. All
conditional expectations and covariances below refer to this state.
There is no change of inverse temperature, mesh or trace law.

The complete main proof and complete nonauthor review of unit 3.3.9's
[periodic-decimation.md](https://github.com/TheorySwampland/ising-model/blob/36dd5e1c01205d9a62dc71c9704ccd316e4aabaa/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/periodic-decimation.md)
were read at the displayed fixed remote main. They are referred to as
PD. Its author is **cycle_scale**; its review is
[review-periodic-decimation.md](https://github.com/TheorySwampland/ising-model/blob/36dd5e1c01205d9a62dc71c9704ccd316e4aabaa/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/msg/review-periodic-decimation.md).
The present note adopts these precise interfaces:

* PD1--PD2: with
  \[
   S=\{x:x_1+2x_2+3x_3=0\pmod7\},\quad Q=\mathbb Z^3\setminus S,
   \quad D_*=\{0,\pm e_1,\pm e_2,\pm e_3\},
   \tag{PC2}
  \]
  the stars \(C_s=s+D_*\), \(s\in S\), partition the lattice. Write
  \(c(x)\) for the center of the unique star containing \(x\).
* PD5--PD6 and PD29: conditional on \(\tau=\sigma_S\), the actual
  system on \(Q\) is the unique degree-five Ising state with its induced
  mixed fields. Its conditional covariance is entrywise nonnegative and
  bounded by a deterministic simple-path kernel \(B_Q\), with
  \[
   \sup_x\sum_yB_Q(x,y)\le C_*,\qquad
   B_Q(x,y)\le C_*\rho^{\|x-y\|_1},\qquad
   C_*=3125,\quad\rho=2499/2500<1.
   \tag{PC3}
  \]
  This is conditional mixing on \(Q\). No mixing of the critical trace
  law is assumed.
* PD11--PD18: the finite-neighborhood conditional means \(m_{x,R}\)
  satisfy, under the actual dependent trace law,
  \[
   E\left|\sum_{x\in Q}w_x(m_x-m_{x,R})\right|^2
       \le\epsilon_R^2 V_c(|w|),\quad
   \epsilon_R\le C(R+1)^3\rho^R,
   \tag{PC4}
  \]
  where \(m_x=E(\sigma_x\mid\tau)\), and
  \(V_c(w)=\operatorname{Var}_\mu\sum_xw_x\sigma_x\).
* PD7: for a fixed nonzero nonnegative compact smooth reference \(\psi\),
  \[
   \Gamma_N^2:=\operatorname{Var}_\mu\sum_x\psi(x/N)\sigma_x
     \asymp_\psi N^3\chi_{\lceil N\rceil},\qquad
   \chi_n\longrightarrow\infty,
   \tag{PC5}
  \]
  for every sufficiently large real \(N\). The rounding is retained.

The inherited degree-five numerical bound is not recomputed here. PD's
earlier multi-port ancestor is used only through the precise, fully read
PD interfaces above; this is not a fresh complete audit of that ancestor.

For a real Schwartz function \(f\), a real scale \(N\ge1\), and a fixed
real center \(c_0\in\mathbb R^3\), define
\[
 f_{N,c_0}(x)=f((x-c_0)/N),\qquad
 \bar f_{N,c_0}(x)=f((c(x)-c_0)/N),\qquad
 d_{N,c_0}(f)=f_{N,c_0}-\bar f_{N,c_0},
 \tag{PC6}
\]
and
\[
 M_N(f)=\sum_xf_{N,c_0}(x)\sigma_x,\quad
 \Psi_s=\tau_s+\sum_{d\in D_*\setminus\{0\}}m_{s+d}(\tau),\quad
 U_N(f)=\sum_{s\in S}f((s-c_0)/N)\Psi_s.
 \tag{PC7}
\]
The center is suppressed from \(M_N,U_N\). Every constant below is
uniform in its fixed value. The series are absolutely convergent at
each scale. The same bounded odd increasing random variable \(\Psi_s\),
already constructed in PD36, is used for every \(f,N,c_0\). Exactly,
\[
 U_N(f)=E_\mu(M_{\bar f_{N,c_0}}\mid\tau),\qquad
 M_w:=\sum_xw_x\sigma_x.
 \tag{PC8}
\]
In particular this is not a newly chosen conditional observable for
each source and scale.

## 2. The critical spectral input and every period-seven alias

The Fourier input used here is stronger than bare positive definiteness,
but is an actual nearest-neighbor Ising infrared bound. On
\(\mathbb T^3=[-\pi,\pi)^3\), with normalized Lebesgue measure, the
critical covariance has a density \(g_c\) satisfying
\[
 0\le g_c(p)\le C\mathcal E(p)^{-1}\le C'|p|_{\mathbb T}^{-2}
 \quad\hbox{for almost every }p,\qquad
 \mathcal E(p)=2\sum_{i=1}^3(1-\cos p_i).
 \tag{PC9}
\]
Here \(|p|_{\mathbb T}\) is distance to zero on the torus. The value at
zero need not be assigned. The density is integrable, although the
critical lattice covariance is not assumed absolutely summable.

For precision, this critical passage follows from the classical
subcritical infrared bound stated in Aizenman--Duminil-Copin,
[arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Section 5.2,
equations (5.7)--(5.14) and Proposition 5.2. That section applies in
dimension \(d>2\); its use here is unrelated to the paper's
four-dimensional Gaussian conclusion. For
\(\beta\in[\beta_c/2,\beta_c)\), its subcritical spectral densities
are bounded by one common \(C/\mathcal E\), integrable in dimension
three. Moreover
\[
 G_\beta(z)\uparrow G_{\beta_c}^{\mathrm f}(z)
 \quad(\beta\uparrow\beta_c).
\]
Indeed both sides are suprema of the finite free-box two-point
functions: monotonicity and finite-volume continuity let the supremum
over boxes commute with the supremum over subcritical \(\beta\).
Their spectral measures therefore converge weakly, since trigonometric
polynomials are dense in the continuous functions. The common
integrable domination passes to the limiting measure, proving PC9 and
excluding a singular component. This argument uses no critical
uniqueness assertion and no formal absolutely convergent Fourier series
for \(G_c\).

For \(w,v\in\ell^1(\mathbb Z^3)\), PC9 gives the exact covariance
representation
\[
 \operatorname{Cov}(M_w,M_v)
   =\int_{\mathbb T^3}\widehat w(p)\overline{\widehat v(p)}
                         g_c(p)\,\frac{dp}{(2\pi)^3},\qquad
 \widehat w(p)=\sum_xw_xe^{-ip\cdot x}.
 \tag{PC10}
\]
Finite sums prove the identity first, and absolute source summability
passes to the displayed formula.

Put \(a_*=(1,2,3)\), \(\kappa_j=2\pi j a_*/7\pmod{2\pi}\), and
\[
 h(p)=\frac17\sum_{d\in D_*}e^{-ip\cdot d}
     =\frac{1+2\sum_{i=1}^3\cos p_i}{7}.
 \tag{PC11}
\]
The seven aliases are distinct. The residue identity in PC2 gives
\[
 h(0)=1,\quad\nabla h(0)=0,\quad
 h(\kappa_j)=0\ (j=1,\ldots,6),\quad |h|\le1.
 \tag{PC12}
\]
Thus \(1-h(p)=O(|p|_{\mathbb T}^2)\) near zero, and
\(h(p)=O(|p-\kappa_j|_{\mathbb T})\) near each nonzero alias.

Write \(F_N=\widehat{f_{N,c_0}}\). Since
\(1_S(x)=7^{-1}\sum_{j=0}^6e^{i\kappa_j\cdot x}\), the exact
closed-star transform is
\[
 \widehat{\bar f_{N,c_0}}(p)
      =h(p)\sum_{j=0}^6F_N(p-\kappa_j),
\]
\[
 \widehat{d_{N,c_0}(f)}(p)
   =(1-h(p))F_N(p)-h(p)\sum_{j=1}^6F_N(p-\kappa_j).
 \tag{PC13}
\]
No alias on the right is discarded.

Poisson summation for a Schwartz function implies, for every fixed
integer \(m\ge0\),
\[
 |F_N(p)|\le C_m(f)N^3(1+N|p|_{\mathbb T})^{-m},\qquad N\ge1.
 \tag{PC14}
\]
One way to verify uniformity in \(c_0\) is to retain all factors
\(e^{-i(p+2\pi n)\cdot c_0}\) in the Poisson formula
\(N^3\sum_n e^{-i(p+2\pi n)\cdot c_0}\widehat f(N(p+2\pi n))\).
Their absolute values are one. The constants require only finitely
many Schwartz seminorms, and may be chosen uniformly on bounded sets
of such seminorms. In particular,
\[
 \int|F_N(p)|^2\,dp\le C_fN^3,\quad
 \int|p|_{\mathbb T}^2|F_N(p)|^2\,dp\le C_fN,\quad
 \operatorname{Var}M_N(f)\le C_fN^5.
 \tag{PC15}
\]
The last integral uses \(r^{-2}\) in three dimensions and PC9.

## 3. Signed relocation has variance of order \(N\)

For all the real scales and centers above,
\[
 \boxed{\operatorname{Var}_\mu M_{d_{N,c_0}(f)}\le C_fN.}
 \tag{PC16}
\]
To prove this, choose disjoint torus balls of one fixed sufficiently
small radius around the seven \(\kappa_j\). On the ball around zero,
the first term of PC13 is bounded by \(C|p|^2|F_N(p)|\). Its squared
PC10 integrand is bounded by \(C|p|^2|F_N|^2\), with integral \(O(N)\)
by PC15. Every other \(F_N(p-\kappa_j)\) in that ball is bounded by
\(C_mN^{3-m}\). Their squared contribution against the integrable
weight in PC9 is \(O(N^{6-2m})\).

On the ball around a nonzero \(\kappa_j\), the density in PC9 is
bounded. The matching shifted term is bounded by
\(C|p-\kappa_j|\,|F_N(p-\kappa_j)|\), whose squared integral is
\(O(N)\). The unshifted term and the five other shifted terms are
again \(O_m(N^{3-m})\). Outside all seven balls every transformed
source has that rapid bound, and the spectral density is bounded.
The square of a sum of seven terms is at most seven times the sum of
their squares. Taking, for example, \(m\ge4\), proves PC16.

This estimate uses signs before taking a covariance norm. The bound on
the absolute relocation envelope in PD38--PD40 gives only \(O(N^3)\)
for its variance; that envelope cannot exhibit PC12's cancellations.
With PC15, Cauchy--Schwarz now yields
\[
 |\operatorname{Cov}(M_{d_{N,c_0}(f)},M_N(g))|
       \le C_{f,g}N^3,
 \qquad
 |\operatorname{Cov}(M_{d(f)},M_{d(g)})|\le C_{f,g}N.
 \tag{PC17}
\]
In particular, writing \(\bar M_N(f)=M_{\bar f_{N,c_0}}\),
\[
 \left|\operatorname{Cov}(M_N(f),M_N(g))
             -\operatorname{Cov}(\bar M_N(f),\bar M_N(g))\right|
       \le C_{f,g}N^3.
 \tag{PC18}
\]
This proof does not assume a critical exponent or any Riesz asymptotic.

## 4. Covariance comparison for the one actual coarse field

Define the averaged conditional covariance kernel by
\[
 K(x,y)=E_\mu\operatorname{Cov}(\sigma_x,\sigma_y\mid\tau).
 \tag{PC19}
\]
It vanishes if either index is in \(S\). It is positive semidefinite,
entrywise nonnegative, invariant under simultaneous translations by
\(S\), and satisfies
\[
 0\preceq K\preceq C_*I,\qquad
 K(x,y)\le C_*\rho^{\|x-y\|_1}.
 \tag{PC20}
\]
The matrix inequality follows from the symmetric row-sum bound in
PC3: for a finitely supported real \(w\),
\(\sum_{x,y}|w_x|K(x,y)|w_y|\le C_*\sum_xw_x^2\).
Conditional covariance gives the exact identity
\[
 \operatorname{Cov}(M_w,M_v)
 =\operatorname{Cov}(E(M_w\mid\tau),E(M_v\mid\tau))+K(w,v).
 \tag{PC21}
\]
It follows that
\[
 \left|\operatorname{Cov}(\bar M_N(f),\bar M_N(g))
                   -\operatorname{Cov}(U_N(f),U_N(g))\right|
       =|K(\bar f_{N,c_0},\bar g_{N,c_0})|
       \le C_{f,g}N^3.
 \tag{PC22}
\]
Here each star has seven points, so the squared coefficient sums are
bounded by a constant times \(N^3\). Combining PC18 and PC22 proves
the main comparison:
\[
 \boxed{
 \left|\operatorname{Cov}(M_N(f),M_N(g))
                   -\operatorname{Cov}(U_N(f),U_N(g))\right|
       \le C_{f,g}N^3.}
 \tag{PC23}
\]
For a finite family of sources this bounds the entire covariance matrix,
in any fixed finite-dimensional matrix norm. Neither sign of the
full covariance difference is asserted: only PC22 before relocation
is a positive-semidefinite loss.

With the common original normalizer PC5, this gives
\[
 \boxed{
 \left|\operatorname{Cov}(M_N(f)/\Gamma_N,M_N(g)/\Gamma_N)
       -\operatorname{Cov}(U_N(f)/\Gamma_N,U_N(g)/\Gamma_N)\right|
     \le\frac{C_{f,g,\psi}}{\chi_{\lceil N\rceil}}.}
 \tag{PC24}
\]
For \(f=g=\psi,c_0=0\), the coarse variance divided by
\(\Gamma_N^2\) tends to one with this error. The normalizer here is
used only to state the scale of a two-point comparison; it does not
replace the problem's prescribed fixed pure power.

There is also a finite-neighborhood version. Let \(\Psi_{s,R}\) be
PD36 with \(m_{s+d,R}\), and let \(U_{N,R}\) use the same coefficients
as PC7. The source envelope of \(|\bar f_{N,c_0}|\) is bounded by
\(C_f(1+|x-c_0|/N)^{-8}\). A smooth wider envelope and PC9, or PD's
Schwartz covariance estimate, give \(V_c(|\bar f_{N,c_0}|)\le C_fN^5\).
Thus PC4 gives
\[
 \|U_N(f)-U_{N,R}(f)\|_2\le C_f\epsilon_RN^{5/2}.
\]
PC15--PC16 and conditional contraction also give
\(\|U_N(f)\|_2\le C_fN^{5/2}\). Consequently
\[
 \left|\operatorname{Cov}(M_N(f),M_N(g))
              -\operatorname{Cov}(U_{N,R}(f),U_{N,R}(g))\right|
 \le C_{f,g}\{N^3+(\epsilon_R+\epsilon_R^2)N^5\}.
 \tag{PC25}
\]
For example,
\[
 R_N=\left\lceil\frac{3\log(2+N)}{|\log\rho|}\right\rceil
 \tag{PC26}
\]
keeps the right side \(O(N^3)\), since
\(\epsilon_{R_N}\le C(1+\log(2+N))^3(2+N)^{-3}\).
The dependence radius in physical coordinates tends to zero:
\((R_N+2)/N\to0\). This supplies local approximants to the same
one-step map. No scale derivative of the discontinuous integer choice
\(R_N\) will be taken in Section 6.

**Schur-complement boundary.** The kernel \(K\) is the residual after
projection onto *all* square-integrable trace functions. For a finite
linear regression onto retained spins, the ordinary covariance Schur
complement is the residual after projection onto their linear span.
The latter residual is greater than or equal to \(K\) as a quadratic
form, because its projection space is smaller. An upper bound on \(K\)
therefore does not prove that same upper bound for the linear Schur
complement. PC20--PC24 make no such substitution.

## 5. The conditional residual has a strictly positive contact covariance

Set \(r_x=\sigma_x-m_x(\tau)\), using \(m_s=\tau_s\) on \(S\), and
\[
 R_s=\sum_{x\in C_s}r_x,\qquad
 q(z)=E_\mu(R_0R_z),\quad z\in S.
 \tag{PC27}
\]
Every \(R_s\) is orthogonal to every trace-measurable \(L^2\) variable.
By PC19--PC20,
\[
 q(z)=\sum_{d,e\in D_*}K(d,z+e)\ge0,
 \quad q(-z)=q(z),
 \quad q(z)\le C\rho^{\|z\|_1},
\]
\[
 \gamma:=\frac17\sum_{z\in S}q(z)
   =\frac17\sum_{d\in D_*}\sum_{y\in\mathbb Z^3}K(d,y),
 \qquad
 \frac67\operatorname{sech}^2(6\beta_c)
        \le\gamma\le\frac67C_*.
 \tag{PC28}
\]
The exponential bound absorbs the at most two units of star displacement.
Evenness follows from symmetry of covariance and simultaneous
\(S\)-translation invariance. For the strict lower bound, for every
\(x\in Q\) the single-site DLR formula implies
\(|m_x(\tau)|\le\tanh(6\beta_c)\), since the local field given all
other spins has absolute value at most \(6\beta_c\). Hence
\(K(x,x)=E(1-m_x^2)\ge\operatorname{sech}^2(6\beta_c)\).
There are six such representatives in \(D_*\), and all other terms in
PC28 are nonnegative. The upper bound is the six row-sum bounds PC3.

The common-cell residual is exactly
\[
 \bar M_N(f)-U_N(f)=\sum_{s\in S}f((s-c_0)/N)R_s.
\]
Its two-point asymptotic, on all real scales, is
\[
 \boxed{
 K(\bar f_{N,c_0},\bar g_{N,c_0})
   =\gamma N^3\int_{\mathbb R^3}f(u)g(u)\,du+O_{f,g}(N).}
 \tag{PC29}
\]
To verify the error rather than only the limit, write the left side as
\(\sum_{z\in S}q(z)\sum_{s\in S}
 f((s-c_0)/N)g((s+z-c_0)/N)\).
Poisson summation on the covolume-seven sublattice gives, for each
fixed sufficiently large integer \(m\),
\[
 \sum_{s\in S}f((s-c_0)/N)g((s+z-c_0)/N)
  =\frac{N^3}{7}\int f(u)g(u+z/N)\,du+O_{f,g,m}(N^{3-m}).
 \tag{PC30}
\]
This error is uniform in \(z\in S,c_0\in\mathbb R^3\). Indeed every
needed derivative has an \(L^1\) bound uniform in \(v=z/N\), by
\(\|\partial^\alpha[f(\cdot)g(\cdot+v)]\|_1
 \le\sum_{\beta\le\alpha}\binom\alpha\beta
 \|\partial^\beta f\|_1\|\partial^{\alpha-\beta}g\|_\infty\).
The nonzero dual-lattice sum is summable when the derivative order
exceeds three. The real center contributes only phases.

Average the terms \(z\) and \(-z\) in the integral in PC30. Taylor's
formula with bounded second derivatives gives
\[
 \left|\frac12\int f(u)[g(u+z/N)+g(u-z/N)-2g(u)]\,du\right|
       \le C_{f,g}|z|^2/N^2.
\]
The second moment of \(q\) is finite by PC28. Multiplication by \(N^3\)
therefore costs \(O(N)\). The Poisson errors sum absolutely against
\(q\) and are smaller, proving PC29.

For the actual original/coarse difference, define the explicit relocation
term
\[
 \mathcal L_N(f,g)=
   \operatorname{Cov}(M_{d(f)},M_N(g))
  +\operatorname{Cov}(M_N(f),M_{d(g)})
  -\operatorname{Cov}(M_{d(f)},M_{d(g)}).
 \tag{PC31}
\]
The correct expansion is
\[
 \operatorname{Cov}(M_N(f),M_N(g))
       -\operatorname{Cov}(U_N(f),U_N(g))
  =\gamma N^3\int fg+\mathcal L_N(f,g)+O_{f,g}(N),
 \quad |\mathcal L_N(f,g)|\le C_{f,g}N^3.
 \tag{PC32}
\]
It would be unjustified to replace the entire right side by the contact
term plus \(o(N^3)\). The zero-frequency second-order part of \(1-h\)
can contribute at the same order under the infrared upper bound; its
size depends on the unknown leading critical two-point behavior.

In particular, with
\(\mathcal R_N(f)=N^{-3/2}(\bar M_N(f)-U_N(f))\), PC29 says
\[
 E\mathcal R_N(f)\mathcal R_N(g)
       =\gamma\int fg+O_{f,g}(N^{-2}).
 \tag{PC33}
\]
It identifies a contact *covariance*, not a limiting probability law.
Also, by conditional orthogonality and PC20,
\[
 E[\mathcal R_N(f)A(\tau)]=0\quad(A\in L^2),\qquad
 \left|E\mathcal R_N(f)\frac{M_N(g)}{\Gamma_N}\right|
       \le C_{f,g,\psi}\chi_{\lceil N\rceil}^{-1/2}.
 \tag{PC34}
\]
For any proposed normalization
\(cN^{\Delta-3}M_N(g)\), the same cross covariance is
\(O_{f,g,c}(N^{\Delta-3/2})\), which vanishes for
\(\Delta\in(1/2,1)\). Neither this vanishing covariance nor the
exact trace orthogonality proves independence, Gaussianity, or
convergence of the residual law.

## 6. Gaussian scale derivatives and the existing amplitude criterion

This section is a composition corollary of PC23, not a second
independent mechanism. Set
\(\mathscr D f(u)=-u\cdot\nabla f(u)\) and \(D=N\partial_N\),
keeping \(c_0\) fixed. Direct differentiation of the absolutely
summable sources gives
\[
 D^jM_N(f)=M_N(\mathscr D^jf),\qquad
 D^jU_N(f)=U_N(\mathscr D^jf).
 \tag{PC35}
\]
No map, conditional law or cutoff is differentiated. Leibniz's rule
and PC23 therefore imply, for every fixed \(j\ge0\),
\[
 \left|D^j\{\operatorname{Cov}(M_N(f),M_N(g))
                  -\operatorname{Cov}(U_N(f),U_N(g))\}\right|
       \le C_{f,g,j}N^3.
 \tag{PC36}
\]
The proof is a finite sum over the Schwartz pairs
\((\mathscr D^kf,\mathscr D^{j-k}g)\); it does not differentiate
an already known big-O value bound.

For the Gaussian \(g(u)=e^{-|u|^2}\), use the notation
\[
 S_N=M_N(g),\quad T_N=U_N(g),\quad
 A(N)^2=E S_N^2=:V(N),\quad
 B(N)^2=E T_N^2=:W(N),
\]
\[
 Y_N=S_N/A(N),\quad Y_N^\Psi=T_N/B(N),\quad
 k=D\log A,\quad k^\Psi=D\log B,\quad
 s(\log N)=E(DY_N)^2,\quad s^\Psi(\log N)=E(DY_N^\Psi)^2.
 \tag{PC37}
\]
The original Gaussian results used here are
[SC09](scale-cancellation-batch-09.md), SC2, SC10--SC11,
[AR10](amplitude-response-batch-10.md), AR1--AR4, and the explicit
susceptibility bound PR2 in
[PR08](physical-response-batch-08.md):
\[
 V(N)\asymp N^3\chi_{\lceil N\rceil},\qquad
 |D^jV(N)|\le C_jV(N),\qquad
 \chi_{\lceil N\rceil}\ge cN^{4/3},
 \quad 0<s_*\le s(\log N)\le s^*.
 \tag{PC38}
\]
All comparisons are for sufficiently large real \(N\); fixed-factor
rounding changes only constants. To see explicitly the normalizer-jet
bound needed here, every \(\mathscr D^jg\) is a fixed polynomial times
\(g\), bounded in absolute value by \(C_jg(\cdot/\sqrt2)\). The
entrywise positivity of \(G\), followed by the established Gaussian
fixed-ratio variance bound, gives
\(|D^jV(N)|\le C_jV(\sqrt2N)\le C_j'V(N)\).
This reproduces that interface without differentiating a scale-ratio
inequality. PC38's susceptibility lower bound is inherited from the
previously audited native susceptibility estimate; it is not a new
exponent theorem in this note.

Equations PC36 and PC38 imply
\[
 \left|D^j\frac{W-V}{V}\right|
       \le C_j\chi_{\lceil N\rceil}^{-1}.
\]
For clarity, each derivative of \(1/V\) is bounded by \(C_j/V\),
by its exact reciprocal differentiation formula and PC38. Multiplying
the finite sums with the PC36 numerator derivatives proves this bound.
No derivative of the step function \(\chi_{\lceil N\rceil}\) is
taken. Since \((W-V)/V\to0\), \(W>0\) at all sufficiently large
scales, and differentiation of \(\tfrac12\log[1+(W-V)/V]\) proves
\[
 \boxed{
 |D^j\log(B(N)/A(N))|
       \le C_j\chi_{\lceil N\rceil}^{-1},\qquad j\ge0.}
 \tag{PC39}
\]
In particular the two amplitudes have ratio tending to one, and
\(k^\Psi-k=O(\chi^{-1})\).

The speed estimate also follows only from covariance matrices. Exactly,
\[
 s=\frac{E(DS_N)^2}{V}-k^2,\qquad
 s^\Psi=\frac{E(DT_N)^2}{W}-(k^\Psi)^2.
\]
Apply PC36 to \(\mathscr Dg,\mathscr Dg\), and the bounded-jet
argument above, to obtain
\[
 \boxed{|D^j(s^\Psi-s)|\le C_j\chi_{\lceil N\rceil}^{-1},
 \qquad j\ge0.}
 \tag{PC40}
\]
At zero source this speed is the covariance after projecting out the
amplitude direction in the two-parameter source family. This algebra
is valid for the actual nonlinear coarse observable; no Ising, GHS
or Lee--Yang property for \(\Psi\) is needed. It is not an assertion
about all finite magnetic tilts of that observable.

Since \(N=e^t\), the error is absolutely integrable:
\[
 \int_{t_1}^\infty|s^\Psi(t)-s(t)|\,dt
       \le C\int_{t_1}^\infty e^{-4t/3}\,dt<\infty,
 \qquad s^\Psi(t)\ge s_*/2\quad(t\text{ sufficiently large}).
 \tag{PC41}
\]
Adopt the existing, properly endpoint-corrected equivalence PR39 in
[physical-response-batch-08.md](physical-response-batch-08.md),
Section 7, with its fixed-center extension AR41--AR43 in
[amplitude-response-batch-10.md](amplitude-response-batch-10.md).
The latter supplies
\(s_{c_0}=3-k_{c_0}+\tfrac12 k_{c_0}'+e_{c_0}\),
\(e_{c_0}\in L^1(dt)\), and retains the slope endpoint in exactly
the same amplitude proof. For every proposed real \(\kappa\), it gives
\[
 \begin{aligned}
 &\lim_{N\to\infty}A(N)/N^\kappa\in(0,\infty)\\
 \Longleftrightarrow\;&\lim_{N\to\infty}B(N)/N^\kappa\in(0,\infty)\\
 \Longleftrightarrow\;&\lim_{T\to\infty}\int_{t_1}^{T}
                     [s^\Psi(t)-(3-\kappa)]\,dt
                    \text{ exists and is finite}.
 \end{aligned}
 \tag{PC42}
\]
The two amplitudes have the same positive limiting constant when it
exists. The first equivalence uses PC39; the second uses PR39's
fixed-center extension AR41--AR43 and the absolutely integrable
difference PC41. That proof retains the slope endpoint; no such
endpoint is silently removed here.
The same observation transfers every corresponding Cauchy criterion
for the signed primitive. It proves none of their convergence.

## 7. What is new, and what remains unpaid

The source-dependent predictor \(E(M_N(f)\mid\tau)\) already has an
\(O(N^3)\) covariance loss by PD6 and total covariance. PC22 is that
old mechanism with common-cell weights. PD also already proved
vanishing field errors for candidate pure powers and supplied the
source-independent \(\Psi_s\). Those constructions are credited to
PD, not claimed anew.

The added estimates are PC16's signed relocation norm, PC23's two-point
comparison for the same \(\Psi_s\), PC29's quantitative contact
covariance, and the explicit composition PC39--PC42 with this unit's
native Gaussian scale-amplitude test. They use a genuine original
conditional law and have no assumed pure-power input.

This comparison preserves the obstruction to fixed amplitude; it
does not shrink that obstruction. Relabeling \(S\) by an integer
basis of determinant seven changes coordinates but leaves a nonlinear
observable and an induced many-body trace action. Nothing here
identifies that action with the original nearest-neighbor Ising action,
controls an iterated map, or provides a contraction constant. Unit
3.3.10's sparse-bond moment response assumes its stated original-mesh
second-moment input and concerns actual nonnegative nearest-neighbor
bond perturbations. It does not remove the induced many-body action
and is not used to justify an iteration here.

In particular the original problem still lacks a proved fixed exponent
and positive constant, control of signed scale drift, a unique limit
on the full real mesh with all Schwartz mixed moments, a non-Gaussian
witness, the full OS package including clustering, and the smooth
separated-point and full finite-image Möbius covariance assertions.
The present contact covariance is not a fourth-cumulant estimate or a
Ward identity.

## 8. Source, authorship and verification record

The complete root AGENTS.md, this unit's ENTRY.md, input/problem.md and
input/README.md were read. AGENTS2.md was not read, consistently with
the root exploration instruction. Only this unit's authorized files
are written. No remote repository or forum mutation is performed by
this author.

The mathematical intake is fixed remote main
`36dd5e1c01205d9a62dc71c9704ccd316e4aabaa`. PD's complete main text
and review were read. The PD main Git blob is
`3bf5b071186c27b871150722e05f392ff5f60def`; its UTF-8 SHA-256 is
`d317b1509eb0e8b57498b79b140aef7bcfddc2be94e4eb3d71fa707f227d3ccd`.
The fresh primary reading is the original model convention and
Section 5.2 of arXiv:1912.07973v4, in particular (5.7)--(5.14) and
Proposition 5.2. Its four-dimensional conclusion, printed (5.35)
prefactor, later position-space comparisons and appendix formulas are
not inputs to PC9. The complete primary paper was not freshly reread.

For the own-unit composition, SC09 Sections 1--3 and 6.1--7,
AR10's AR1--AR5 and the complete fixed-center amplitude argument
AR41--AR43, and PR08's PR2 and Section 7 through PR41 were read. Their
previously reviewed interfaces are explicitly adopted in PC38 and
PC42; their complete manuscripts and review files are not described
as freshly reread by this author. The finite-jet algebra needed for
PC39--PC40 is reproduced in full above. The cross-unit audit's other
results are context only, not undisclosed proof inputs.

Root suggested investigating periodic conditional covariance matching,
then suggested the common-cell contact coefficient and the composition
with the native amplitude criterion. This author developed the
period-seven Fourier proof and supplied the derivations written here.
Those discussions are formation input and do not count as independent
review. A separate complete nonauthor review is required before
promotion to reviewed status.

No numerical or symbolic mathematical program was run or rerun. The
proof consists of exact conditional identities, the scoped classical
infrared input, Poisson summation and analytic estimates. The
companion [attempt record](../msg/periodic-attempt-batch-12.md) records
discarded shortcuts, source limits and review-sensitive points.
