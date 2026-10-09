# Harmonic grid reconstruction and the complete nonlinear prediction budget

Unit **Ising 3.3.8**, batch 07. Date: 2026-10-09 UTC.
Authors: **interface07 and root**. A complete nonauthor review is required.

**Result.** The original critical Ising field admits an explicit linear
reconstruction from its actual grid spins, with a Gaussian Laplace bound
on the reconstruction error. Its weights are lattice harmonic measures;
the spins keep their original joint law. This bounds the **entire**
nonlinear prediction excess, sharpens the spacing-two result to matching
order, and gives an exact composition rule and an energy-orthogonal
cross-grid budget. It also preserves the original variance normalization
up to a quantitative relative error. These statements do not establish a
growing nonlinear or FK interface lower bound. They locate a range where
such a macroscopic nonlinear gain is impossible.

The full fixed-power, all-real-mesh, all-Schwartz-moment, non-Gaussian,
OS and finite-image Möbius target remains open. In particular, an exact
composition rule for deterministic grid reconstruction is not a contraction
of the remaining critical field law under physical dilation.

## 1. Original state, source, and the Gaussian domination input

Let \(\mu=\mu_{\beta_c}^{\mathrm f}\) be exactly the state in the problem.
For a real finitely supported or absolutely summable lattice source \(a\),
write

\[
 S(a)=\sum_xa_x\sigma_x,\qquad
 (\mathscr L u)_x=\sum_{y:y\sim x}(u_x-u_y),
 \qquad
 \mathcal D(u,v)=\sum_{\{x,y\}:x\sim y}(u_x-u_y)(v_x-v_y).
 \tag{HG1}
\]

Every unoriented nearest-neighbor edge is counted once. Thus
\(\mathcal D(u,u)=\langle u,\mathscr L u\rangle\), and
\(\mathscr L=6I-\mathrm{Adj}\). The Ising Boltzmann weight is
\(\exp(\beta_c\sum_{\{x,y\}}\sigma_x\sigma_y)\), with unit couplings.
All the random variables below are evaluated in this one original state.

The classical Gaussian domination theorem on even tori gives, with this
edge and temperature convention,

\[
 Z(v):=\sum_\sigma
 \exp\left\{-\frac\beta2
   \sum_{\{x,y\}}(\sigma_x-\sigma_y-v_x+v_y)^2\right\}
 \le Z(0).
 \tag{HG2}
\]

The omitted spin-independent constant at \(v=0\) has no effect on ratios.
Nearest-neighbor reflection positivity and the common two-point one-site
measure meet the hypotheses of Fröhlich--Israel--Lieb--Simon,
*Phase Transitions and Reflection Positivity. I*, Theorem 4.6. Its proof
deduces the bound from the chessboard estimate; Theorem 4.4 takes the
second derivative to obtain the usual infrared bound. The full Laplace
inequality HG2, before taking that derivative, is used here.

Insert \(v=t u/\beta\), expand the square, and divide by \(Z(0)\).
For every real finitely supported \(u\) on a sufficiently large torus,

\[
 E_{\beta,\mathrm{tor}}e^{tS(\mathscr L u)}
 \le \exp\left\{\frac{t^2}{2\beta}\mathcal D(u,u)\right\}.
 \tag{HG3}
\]

In particular the factor is \(1/\beta\) for the variance bound with HG1's
Laplacian. No normalization of a random-walk Green function is left
implicit. The source \(\mathscr L u\) has total sum zero, including all
boundary fluxes.

To pass to the required state, use the already adopted critical uniqueness
theorem of Aizenman--Duminil-Copin--Sidoravicius. Its nearest-neighbor
three-dimensional case follows from Theorem 1.2 and Corollary 1.5; the
boundary-state implication is explained in Proposition B.1. Every torus
subsequential local limit is a Gibbs state for the nearest-neighbor
specification. Uniqueness identifies it with \(\mu\), so all local torus
expectations converge to the required free state. For fixed \(u,t\) the
exponential in HG3 is a bounded cylinder function, and its finite torus
energy equals the infinite-lattice energy once the support and its neighbor
set embed without wrapping. Hence

\[
 \boxed{
 E_\mu e^{tS(\mathscr L u)}
 \le e^{t^2\mathcal D(u,u)/(2\beta_c)},
 \qquad
 \operatorname{Var}_\mu S(\mathscr L u)
 \le\beta_c^{-1}\mathcal D(u,u).
 }
 \tag{HG4}
\]

These are unconditional zero-field inequalities. They are not asserted for
every mixed boundary state or every magnetic tilt. In particular, no
matrix covariance domination at arbitrary positive magnetic fields is
being used.

## 2. An explicit operator supported on the original grid

For an integer \(r\ge2\) and an arbitrary integer phase \(\tau\), let

\[
 \Sigma_{r,\tau}=
 \{x\in\mathbb Z^3:\text{some }x_i-\tau_i\in r\mathbb Z\},
 \qquad I_{r,\tau}=\mathbb Z^3\setminus\Sigma_{r,\tau}.
 \tag{HG5}
\]

The components of \(I_{r,\tau}\) are translates of
\(C_r=\{1,\ldots,r-1\}^3\). Let \(\mathscr L_{r,\tau}\) be the direct
sum of their Dirichlet Laplacians: it is the principal matrix of
\(\mathscr L\) on each cell, with diagonal six also at its inner boundary.
For finite \(a\), solve separately in the finitely many relevant cells

\[
 u_r=0\text{ on }\Sigma_{r,\tau},\qquad
 (\mathscr L u_r)_x=a_x\quad(x\in I_{r,\tau}),
 \qquad R_ra:=a-\mathscr L u_r.
 \tag{HG6}
\]

The phase is suppressed when it is fixed. This construction leaves
\(R_ra\) supported on exactly the actual observed grid. More explicitly,

\[
 (R_ra)_y=a_y+\sum_{x\in I_{r,\tau}:x\sim y}u_r(x)
 \quad(y\in\Sigma_{r,\tau}),
 \qquad
 u_r|_C=\mathscr L_C^{-1}a|_C.
 \tag{HG7}
\]

All crossing-edge multiplicities are included. There is no boundary
condition imposed on the Ising spins in HG6; it is a deterministic equation
for source weights.

Let \(X_n\) be simple nearest-neighbor random walk, used only to specify
these deterministic weights, and let \(T_r\) be its first grid hit. Its
starting cell is finite, so \(T_r<\infty\) almost surely. Define
\(h_r(x,y)=P_x(X_{T_r}=y)\), with \(h_r(x,y)=\mathbf1_{x=y}\) for an
already observed \(x\). The finite Dirichlet equation, or the identity
\(\mathscr L_C^{-1}=\frac16\sum_{n\ge0}P_C^n\), proves

\[
 (R_ra)_y=\sum_xa_xh_r(x,y),\qquad
 h_r(x,y)\ge0,\qquad\sum_yh_r(x,y)=1.
 \tag{HG8}
\]

Consequently

\[
 R_r\text{ preserves total source mass},\qquad
 \|R_ra\|_1\le\|a\|_1,
 \qquad R_r^2=R_r.
 \tag{HG9}
\]

Its support transport stays in the starting cell and its boundary. The
auxiliary random walk is not identified with an FK cluster or a physical
spin dynamics. HG8 simply supplies deterministic nonnegative coefficients
for a linear function of the original grid spins.

The exact lowest eigenvalue in one cube is

\[
 \lambda_r=12\sin^2\frac\pi{2r},\qquad
 \kappa_r:=\lambda_r^{-1}\le\frac{r^2}{12},
 \qquad\kappa_2=\frac16.
 \tag{HG10}
\]

Indeed, tensor products of the one-dimensional Dirichlet sine vectors have
eigenvalues \(\sum_{i=1}^3(2-2\cos(k_i\pi/r))\). The minimum has
\(k_1=k_2=k_3=1\); \(\sin(\pi/(2r))\ge1/r\) gives the displayed bound.
Therefore the deterministic energy

\[
 E_r(a):=\mathcal D(u_r,u_r)
 =\langle a_I,\mathscr L_{r,\tau}^{-1}a_I\rangle
 \le\kappa_r\|a_I\|_2^2
 \tag{HG11}
\]

is uniform in the phase. Also \(\|u_r\|_2\le\kappa_r\|a_I\|_2\).
For absolute summability, the maximum principle and the barrier
\(x_1(r-x_1)/2\) give
\(\sup_x\sum_z\mathscr L_C^{-1}(x,z)\le r^2/8\); symmetry gives the
same column bound. Thus \(\|u_r\|_1\le(r^2/8)\|a_I\|_1\).

Every assertion extends to \(a\in\ell^1\): approximate by finite sources,
use HG9 for the transported source, the last bound for \(u_r\), and HG10
for energy continuity. In particular \(S(a)\), \(S(R_ra)\), and their
deterministic coefficient limits exist absolutely. No infinite covariance
inverse is used.

## 3. Laplace control and the full nonlinear excess

Set

\[
 D_r(a)=S(a)-S(R_ra)=S(\mathscr L u_r).
\]

HG4 and HG11 give the original-model bound

\[
 \boxed{
 E e^{tD_r(a)}\le e^{t^2E_r(a)/(2\beta_c)},
 \qquad
 \|D_r(a)\|_q\le C_q\sqrt{E_r(a)/\beta_c}
 \quad(1\le q<\infty).
 }
 \tag{HG12}
\]

For the moment assertion, Chernoff's bound gives
\(P(|D_r(a)|\ge v)\le2e^{-\beta_cv^2/(2E_r(a))}\); integration proves
the claim, with the zero-energy case understood as zero. The \(\ell^1\)
passage in the preceding section is uniform in the random spins and hence
also justifies the exponential limit at every fixed source and real \(t\).

Let \(P_r=E[\,\cdot\mid\sigma|_{\Sigma_{r,\tau}}]\), and let \(\Pi_r\)
be orthogonal projection onto the **entire closed linear span** of all
observed grid spins in \(L^2(\mu)\). The explicit \(S(R_ra)\) belongs to
that span, including for \(\ell^1\) sources by finite approximation.
Pythagoras therefore proves

\[
 \boxed{
 \underbrace{\|S(a)-P_rS(a)\|_2^2}_{Q_r(a)}
 +\underbrace{\|P_rS(a)-\Pi_rS(a)\|_2^2}_{N_r(a)}
 =\underbrace{\|S(a)-\Pi_rS(a)\|_2^2}_{T_r(a)}
 \le\beta_c^{-1}E_r(a)
 \le\frac{\kappa_r}{\beta_c}\|a_I\|_2^2.
 }
 \tag{HG13}
\]

The equality uses \(\Pi_rP_r=\Pi_r\). Every source is real and may have
arbitrary signs. The inequality bounds the entire nonlinear excess
\(N_r\), not merely one cubic Gram contribution to it. It does not infer
an upper bound on \(T_r\) from an upper bound on \(Q_r\); it constructs
and evaluates an admissible linear predictor first.

The same argument for all linear combinations of a finite list of sources
gives the corresponding covariance-matrix order. For example, for a single
cell \(C\), its finite outer boundary \(O\), and

\[
 T_C=G_{C,C}-G_{C,O}G_{O,O}^{-1}G_{O,C},\qquad
 Q_C=E\operatorname{Cov}(\sigma_C\mid\sigma_O),\qquad N_C=T_C-Q_C,
\]

one obtains the sharper matrix statement

\[
 \boxed{0\preceq Q_C+N_C=T_C
                 \preceq\beta_c^{-1}\mathscr L_C^{-1}.}
 \tag{HG14}
\]

Finite spin covariance matrices are invertible by finite energy. HG14
uses only the finite boundary as the linear observation. HG13 permits the
larger full-grid linear span, which can improve a linear predictor even
though DLR already makes the full conditional mean depend only on \(O\).
These two linear spaces must not be silently equated.

There is also a full Laplace assertion for the difference between the
actual conditional predictor and the explicit harmonic one:

\[
 P_rS(a)-S(R_ra)=E[D_r(a)\mid\sigma|_{\Sigma_{r,\tau}}],
\]

so conditional Jensen gives the same right side as HG12. No \(L^q\)
boundedness of the abstract orthogonal projection \(\Pi_r\), for
\(q\ne2\), is assumed.

### 3.1 Matching order at spacing two

For phase zero, the unobserved sites at \(r=2\) are
\(H=(2\mathbb Z+1)^3\). They are singleton cells, and
\(E_2(a)=\frac16\sum_{x\in H}a_x^2\). Retain the already proved IG06
constants

\[
 q_\beta=E\operatorname{sech}^2
       \left(\beta\sum_{y\sim0}\sigma_y\right)>0,
 \qquad c_\beta>0
\]

from IG18--IG24, evaluated in the same critical state at \(\beta=\beta_c\).
The complete IG proof and its complete nonauthor review were read. Its
strict lower bound is against the same full infinite grid linear span.
Given that grid, center spins are independent and have their exact local
means. Therefore IG24 and HG13 together give

\[
 \boxed{
 c_{\beta_c}\sum_{x\in H}a_x^2
 \le N_2(a)
 \le\left(\frac1{6\beta_c}-q_{\beta_c}\right)
                \sum_{x\in H}a_x^2.
 }
 \tag{HG15}
\]

The upper coefficient is consequently strictly positive, without a
numerical estimate of \(\beta_c\). This is not a new computation of the
local Walsh coefficient; that established result is reused without a
checker rerun. For every fixed nonzero real Schwartz \(f\), the source
\(a_x=\Gamma_L^{-1}f(x/L)\) is allowed, and the sublattice Riemann sum gives

\[
 N_2(a)\asymp_{f,\beta_c}\frac{L^3}{\Gamma_L^2}.
 \tag{HG16}
\]

Thus the **whole** spacing-two nonlinear excess has microscopic order.
This strengthens IG25, which bounded it only from below by a quantity of
that order. It does not claim the same lower estimate at a growing spacing.

## 4. Exact composition and a native cross-grid energy budget

Fix the phase \(\tau\). If \(r\mid s\), then
\(\Sigma_{s,\tau}\subset\Sigma_{r,\tau}\). The exit distribution of a
walk from its \(s\)-cell is obtained by first stopping at the \(r\)-grid
and then continuing to the \(s\)-grid. The strong Markov property, or
uniqueness of the finite harmonic extension, proves

\[
 \boxed{R_sR_r=R_rR_s=R_s.}
 \tag{HG17}
\]

For the second equality, a source already supported on \(\Sigma_s\) is
fixed by \(R_r\). The walk stays in the relevant finite \(s\)-cell until
its first \(s\)-grid hit, so no condition at infinity enters. The source
operators are deterministic and their composition is exact in \(\ell^1\).

For the same source \(a\), let \(u_r,u_s\) be defined by HG6. If \(v\)
vanishes on the finer grid and has finite support, then

\[
 \mathcal D(u_s,v)=\langle a,v\rangle=\mathcal D(u_r,v).
 \tag{HG18}
\]

Thus \(u_r\) is the Dirichlet-energy orthogonal projection of \(u_s\)
onto the finer-grid zero-boundary space. In particular

\[
 E_s(a)-E_r(a)=\mathcal D(u_s-u_r,u_s-u_r)\ge0.
 \tag{HG19}
\]

Take an arbitrary finite hierarchy
\(1=r_0\mid r_1\mid\cdots\mid r_J\), with \(u_1=0\) and \(R_1=I\).
Set

\[
 w_j=u_{r_j}-u_{r_{j-1}},\qquad
 e_j=E_{r_j}(a)-E_{r_{j-1}}(a),\qquad
 Y_j=S(R_{r_{j-1}}a-R_{r_j}a)=S(\mathscr Lw_j).
 \tag{HG20}
\]

The spaces are nested, so HG18 gives
\(\mathcal D(w_i,w_j)=0\) for \(i\ne j\), and
\(\sum_je_j=E_{r_J}(a)\). Apply HG4 to \(\sum_jt_jw_j\):

\[
 \boxed{
 E\exp\left(\sum_{j=1}^Jt_jY_j\right)
 \le \exp\left(\frac1{2\beta_c}\sum_{j=1}^Je_jt_j^2\right)
 \quad\text{for every }(t_1,\ldots,t_J)\in\mathbb R^J.
 }
 \tag{HG21}
\]

This pays a hierarchy of actual linear-spin increments only once to its
terminal deterministic energy. Differentiating at zero and taking the
trace give

\[
 \operatorname{Cov}(Y_1,\ldots,Y_J)
       \preceq\beta_c^{-1}\operatorname{diag}(e_1,\ldots,e_J),
 \qquad
 \sum_jE Y_j^2\le\beta_c^{-1}E_{r_J}(a).
 \tag{HG22}
\]

The Ising increments have not been shown independent, orthogonal in
\(L^2(\mu)\), or Gaussian. Only their deterministic potentials are
orthogonal in Dirichlet energy. HG21 does not identify a lattice grid
change with physical dilation of the source. Its role is to remove an
unnecessary failure of consistency in the reconstruction map itself.

There is an actual nonlinear-prediction consequence for the successively
reconstructed sources. Put
\(A_j=P_{r_j}-\Pi_{r_j}\), the orthogonal projection onto the part of the
coarser-grid measurable space orthogonal to its full linear spin span.
Because \(S(R_{r_j}a)\) already belongs to that linear span,

\[
 A_jS(R_{r_{j-1}}a)=A_jY_j.
\]

Projection contracts \(L^2\), so HG22 proves the joint budget

\[
 \boxed{
 \sum_{j=1}^J
 \|(P_{r_j}-\Pi_{r_j})S(R_{r_{j-1}}a)\|_2^2
 \le\sum_{j=1}^JEY_j^2
 \le\beta_c^{-1}E_{r_J}(a).
 }
 \tag{HG22a}
\]

This controls nonlinear prediction generated by feeding each explicitly
reconstructed finer-grid source into the next actual observation. The
source on the left changes with the level. It is not a sum of the original
quantities \(N_{r_j}(a)\), and no monotonicity of those nonlinear excesses
is inferred. Thus restarting a local nonlinear argument at many levels
does not evade the terminal energy budget in this specified experiment.

## 5. Every real observation scale and the nonlinear exclusion window

Use exactly the previously fixed nonnegative compact reference \(\psi\),
and retain the established comparison

\[
 \Gamma_L^2=E\left(\sum_x\psi(x/L)\sigma_x\right)^2
 \asymp_\psi L^3\chi_{\lfloor L\rfloor},\qquad
 \chi_n=\sum_{|z|_\infty\le n}G(z).
 \tag{HG23}
\]

The observation size \(L\ge2\) is real; it is not rounded before sampling
the source. Set

\[
 X_L(f)=\Gamma_L^{-1}S(f(\cdot/L)),\qquad
 Z_{L,r,\tau}(f)=\Gamma_L^{-1}S(R_{r,\tau}f(\cdot/L)),
 \qquad \varepsilon_{L,r}=\frac{r^2}{\chi_{\lfloor L\rfloor}}.
 \tag{HG24}
\]

The sampled-square estimate
\(\sum_x|f(x/L)|^2\le C_sL^3p_s(f)^2\), where
\(p_s(f)=\sup_x(1+|x|)^s|f(x)|\) and \(s>3\), proves

\[
 \boxed{
 \|X_L(f)-Z_{L,r,\tau}(f)\|_q
       \le C_{q,s,\psi}\sqrt{\varepsilon_{L,r}}\,p_s(f),
 \qquad
 N_{r,\tau}\bigl(\Gamma_L^{-1}f(\cdot/L)\bigr)
       \le C_{s,\psi}\varepsilon_{L,r}p_s(f)^2.
 }
 \tag{HG25}
\]

The constants are uniform in the actual integer phase and in the integer
spacing \(r\ge2\). No monotonicity, divisibility, or continuity is required
of a choice \(r=r(L)\) in HG25. A translated physical probe
\(f((x-c)/L)\) has the same sampled-square bound uniformly in \(c\).

In particular,

\[
 r(L)=o\!\left(\sqrt{\chi_{\lfloor L\rfloor}}\right)
 \quad\Longrightarrow\quad
 \text{the entire normalized nonlinear prediction excess tends to zero}.
 \tag{HG26}
\]

The inherited original-model bound \(\chi_n\ge cn^{4/3}\) gives the explicit
sufficient range \(r(L)=o(L^{2/3})\). This is an upper-bound theorem about
the actual predictor, not merely a failure of the old lower bound to grow.
Conversely, for a fixed probe, a positive liminf of its normalized nonlinear
excess forces \(\liminf r(L)^2/\chi_{\lfloor L\rfloor}>0\). No lower bound
on the excess at that larger spacing follows.

For a fixed finite probe list and \(\varepsilon_{L,r}\le1\), the already
established Ising moment bounds on \(X_L\), HG25, and Hölder give

\[
 \left|E\prod_{i=1}^nX_L(f_i)
             -E\prod_{i=1}^nZ_{L,r,\tau}(f_i)\right|
 \le C_{n,s,\psi}\sqrt{\varepsilon_{L,r}}\prod_{i=1}^np_s(f_i).
 \tag{HG27}
\]

To see this, telescope the product one factor at a time, use the \(L^n\)
bound on the difference factor and the uniform \(L^n\) bounds on the other
factors. For \(n=1\), both expectations are zero. The estimate is also
valid for an actual joint list of different observation scales, charging
each source its own HG25 error. No independent copy is used. The harmonic
map is not the conditional expectation, so the sharper \(O(\varepsilon)\)
mixed-moment estimate of the older conditional decomposition is not
claimed here.

There is a direct strong-\(\mathcal S'\) version. Let
\(\rho(x)=(1+|x|^2)^{-m}\), \(m>3/2\), and \(h>3/2\). Fourier
integration of HG12 for the coefficients
\(\Gamma_L^{-1}\rho(x/L)e^{-ik\cdot x/L}\) gives

\[
 E\|\rho(X_L-Z_{L,r,\tau})\|_{H^{-h}(\mathbb R^3)}^2
 \le C_{h,m,\psi}\varepsilon_{L,r}.
 \tag{HG28}
\]

Real and imaginary parts, or the Hermitian extension of the real covariance
bound, justify the complex Fourier probe. Its absolute envelope is
independent of \(k\), and \(\int(1+|k|^2)^{-h}\,dk<\infty\). Multiplication
by \(\rho^{-1}\) maps \(H^{-h}\) continuously into strong \(\mathcal S'\):
for every bounded Schwartz set \(B\),
\(\sup_{f\in B}|T(f)|\le\|\rho T\|_{H^{-h}}
\sup_{f\in B}\|f/\rho\|_{H^h}\), with a finite second factor.
Thus HG28 implies convergence of the difference to zero in probability in
the strong dual whenever \(\varepsilon_{L,r(L)}\to0\). The harmonic field
is a tempered distribution because it is the harmonic extension of bounded
original grid spins, sampled on the original lattice. This proves a
law-transfer statement with its moments, not the existence or uniqueness
of either limiting law.

## 6. A stronger covariance error and the original normalizer cocycle

The Laplace estimate contains a useful additional cancellation for
two-point functions. Let \(\nu\) be the positive spectral measure of the
translation-invariant original covariance, and put
\(\omega(k)=2\sum_{j=1}^3(1-\cos k_j)\). HG4 implies

\[
 \int\omega^2|\widehat u|^2\,d\nu
 \le\beta_c^{-1}\int\omega|\widehat u|^2\,dm,
 \tag{HG29}
\]

where \(m\) is normalized torus Haar measure. Density of trigonometric
polynomials in continuous functions, applied to their squares, implies
the measure inequality \(\omega^2\nu\le\beta_c^{-1}\omega m\).
Consequently \(\nu=g\,m\) off zero, with
\(0\le\omega g\le\beta_c^{-1}\). A possible atom at zero is annihilated
by \(\omega\); no pointwise two-point bound or absence of that atom is
needed in this step. The translation-invariant operator with multiplier
\(\omega g\) is positive with norm at most \(\beta_c^{-1}\). Therefore

\[
 |\operatorname{Cov}(S(a),S(\mathscr L u))|
 \le\beta_c^{-1}\|a\|_2\|u\|_2.
 \tag{HG30}
\]

This formula follows first for finite \(a,u\); the \(\ell^1\) and energy
continuity established above extends the application to the current
sources. The zero-frequency flux cancellation must be kept. Replacing
\(\mathscr L u\) by its absolute envelope would lose HG30.

Expand the covariance of \(S(R_ra)=S(a)-D_r(a)\). Using HG30,
\(\|u_r\|_2\le\kappa_r\|a\|_2\), and HG12 for the error covariance gives

\[
 \boxed{
 |\operatorname{Cov}(S(R_ra),S(R_rb))
       -\operatorname{Cov}(S(a),S(b))|
 \le\frac{3\kappa_r}{\beta_c}\|a\|_2\|b\|_2.
 }
 \tag{HG31}
\]

The same grid and phase are used on both sources in HG31. Different grids
instead give the coefficient
\(\beta_c^{-1}(\kappa_r+\kappa_s+\sqrt{\kappa_r\kappa_s})\).
This estimate is \(O(\varepsilon)\) after normalization, even though the
general fixed-moment comparison HG27 is only \(O(\sqrt\varepsilon)\).

Let
\(\Gamma^{\mathrm H}_{L,r,\tau}
 =\|S(R_{r,\tau}\psi(\cdot/L))\|_2\). Then

\[
 \left|\frac{(\Gamma^{\mathrm H}_{L,r,\tau})^2}{\Gamma_L^2}-1\right|
 \le C_\psi\varepsilon_{L,r}.
 \tag{HG32}
\]

For \(C_\psi\varepsilon_{L,r}\le1/2\), this normalizer is positive and
\(\left|\log(\Gamma^{\mathrm H}_{L,r,\tau}/\Gamma_L)\right|
\le C'_\psi\varepsilon_{L,r}\). The sign of the difference of variances
is not fixed: the harmonic map is not an orthogonal projection under
\(\mu\). For any fixed dilation factor \(b>0\), with \(L,bL\ge2\)
and both endpoints satisfying \(C_\psi\varepsilon\le1/2\), the
corresponding **logarithmic** normalizer cocycles satisfy

\[
 \left|
 \log\frac{\Gamma^{\mathrm H}_{bL,r(bL),\tau(bL)}}
               {\Gamma^{\mathrm H}_{L,r(L),\tau(L)}}
       -\log\frac{\Gamma_{bL}}{\Gamma_L}\right|
 \le C'_\psi\{\varepsilon_{L,r(L)}
              +\varepsilon_{bL,r(bL)}\}.
 \tag{HG33}
\]

For example, along \(L_j=2^j\), the choice
\(r_j=\max\{2,\lfloor2^{2j/3}/(1+j)^p\rfloor\}\) has summable
covariance and log-normalizer errors for \(p>1/2\), and summable HG25
norm and HG27 moment errors for \(p>1\). These spacings need not form
a divisibility hierarchy; HG17--HG22 are a separate exact statement when
one is chosen. These error bounds do not remove a slowly varying factor
already present in the original normalizer.

## 7. The explicit original-FK consequence

Keep PM05's separately annealed, finite-cell matrices \(K_C,Q_C,J_C\):
\(K_C\) is the covariance carried by original FK clusters wholly confined
to \(C\), and \(J_C\) is the geometry remainder after the boundary spins
are observed. They satisfy \(Q_C=K_C+J_C\). Let \(D_C\) be PM24's actual
boundary diagonal, retaining every crossing-edge multiplicity and the
coefficient \(p/[4(1-p)\pi_c]\).

The complete PM05 proof and its complete nonauthor review were read. Its
input is \(K_C^{-1}-Q_C^{-1}\succeq D_C\), with all inverses taken after
their stated annealing and with positivity paid by hidden singletons.
Combining that input with HG14 gives

\[
 \boxed{
 K_C+J_C+N_C\preceq\beta_c^{-1}\mathscr L_C^{-1},
 \qquad
 K_C\preceq(\beta_c\mathscr L_C+D_C)^{-1}.
 }
 \tag{HG34}
\]

Indeed \(Q_C\preceq\beta_c^{-1}\mathscr L_C^{-1}\) implies
\(Q_C^{-1}\succeq\beta_c\mathscr L_C\); add the separately proved PM
precision cost and invert. The first inequality includes the entire
finite-boundary nonlinear spin-prediction covariance \(N_C\). That term
is distinct from \(J_C\); none of it is relabeled as FK geometry.

This is an explicit lattice elliptic upper bound on original confined
covariance, not a lower comparison with a free-cell susceptibility.
It supplies no polynomial lower bound for the contact mass. Together
with HG26 it states where an attempt to obtain a macroscopic nonlinear
predictor gain must leave the small-grid reconstruction regime.

## 8. Failed direction and source boundary

The initial independent candidate was to connect PM's boundary mass-square
budget to the derivative of CM03's exact cluster-placement formula
\(\mathfrak m_r=E[|K(0)|w_r(K(0))]\). It exposes a real mismatch: newly
admissible placements count the entire mass of a cluster, whereas a
boundary susceptibility row counts roots on its contact face. A connected
cluster may reach a face at a single tip. Finiteness and finite energy
alone do not bound its total mass by a uniform multiple of its face mass.
No inequality replacing these two biases was obtained, and no resulting
critical growth claim is made.

The alternative high-frequency reconstruction argument then produced the
Dirichlet source construction. Root independently sent the same
\(u=\mathscr L_C^{-1}a\), \(a-\mathscr Lu\) construction while this branch
was developing it. The construction and its application direction are
recorded as joint work. The full Laplace extension, exact nested-grid
composition, energy budget, spectral covariance refinement, and their
scope are developed here and require the separate nonauthor review.

The initial author freeze was 27,415 bytes / 708 LF, SHA256
`4cb6e3094e16d41dabef76f38c397d90eea30098bbba8689ae83a3c19c443c6d`,
Git blob `cbb61b3aa011460f45f9043ff7eb9e49c20ffa13`.
Before a nonauthor review began, the direct corollary HG22a was added,
with its changing-source qualifier. No previous mathematical statement
was changed, and no checker was executed for this analytic addition.
During the complete nonauthor review, magnetic07 noted that HG28's
Fourier integration needs the actual harmonic-error bound HG12, rather
than the optimal-linear-residual bound HG13. That single cross-reference
was corrected; the displayed estimate and its proof are unchanged.
The reviewer also requested that HG33 explicitly name the logarithmic
cocycle and state the small-error condition at both endpoints. Its full
log-ratio difference and those conditions were written out; no estimate
for an unlogged normalizer ratio is claimed.

Several limits are substantive:

1. A grid reconstruction is a linear observable of correlated original
   spins. Replacing their joint law by independent free blocks is not part
   of HG6--HG34 and would discard the dependence being retained.
2. HG15 proves that the full microscopic nonlinear excess vanishes after
   normalization. It does not forbid a non-Gaussian limit of the retained
   linear grid field, whose spin law remains interacting.
3. The cutoff in HG26 is a sufficient vanishing regime and a necessary
   departure scale for a positive nonlinear excess. There is no matching
   lower estimate at \(r\asymp\sqrt\chi_L\) or at \(r\asymp L\).
4. HG21 is a Gaussian Laplace majorant. The actual increment covariance
   need not be diagonal, so actual variances cannot be telescoped as if
   those increments were independent.
5. Higher fixed-moment comparison is charged at the square root of the
   covariance error. No signed-direction GHS bound or unproved magnetic
   matrix monotonicity is inserted to improve it.
6. The source normalizer remains the original \(\Gamma_L\). Nothing in
   the construction selects a fixed exponent, an amplitude, or a unique
   law for its still-correlated retained grid record.

### Source read

The repository AGENTS.md, ENTRY.md, input/problem.md and input/README.md
were read completely; AGENTS2.md was not read. Only this unit is writable.
The complete IG06 main and its review, PM05 main and its review, and CM03
main were read. The source convention and comparison in the first part of
curvature-batch-02.md and amplitude-mechanism.md Section 4 were read;
the frozen block-mechanism.md definition and susceptibility input were
checked for the inherited \(4/3\) corollary. Their older checkers were not
rerun. No new result from another unit is adopted by this manuscript.

Primary sources actually inspected for the new use were:

* [Fröhlich--Israel--Lieb--Simon (1978), primary scanned paper](https://math.caltech.edu/SimonPapers/93.pdf),
  Theorems 4.1--4.4 and 4.6 and the surrounding Gaussian domination proof,
  especially printed pages 23--28. The finite even-torus and common
  one-site-measure hypotheses were checked. The Laplace coefficient in
  HG3 was derived anew from HG2 with the stated unoriented-edge convention.
  This was a targeted proof read, not a new audit of the paper's long-range
  or quantum extensions. PDF screenshot retrieval was requested for the
  two relevant formula pages; its returned markers were not treated as
  additional mathematical evidence beyond the extracted source and the
  explicit expansion above.
* [Aizenman--Duminil-Copin--Sidoravicius, arXiv:1311.1937](https://arxiv.org/pdf/1311.1937),
  Theorem 1.2, the nearest-neighbor example in Section 1.4, Corollaries
  1.4--1.5, Section 3.3 and the full Proposition B.1 proof were read for
  the original critical-state passage. The full infinite-current proof
  of the published continuity theorem was not rederived. This theorem
  was already an adopted input in curvature-source-addendum.md, which
  was also read completely. Its boundary-state scope is used without a
  quantitative one-arm or critical exponent assumption.

A targeted attempt to open arXiv:1912.07973v4 timed out; no new statement
was adopted from that failed retrieval. Search snippets and unrelated
answers were not used as mathematical premises. The actual new proof is
analytic. **New mathematical programs executed: zero. Old checker reruns:
zero.** No beta-c numerical value, finite-graph simulation, or numerical
evidence for a critical exponent is part of this manuscript.

The reusable output is the original-state bound HG12--HG16, the exact
cross-grid structure HG17--HG22, the all-real-scale reconstruction and
full nonlinear exclusion HG25--HG28, the normalizer comparison HG31--HG33,
and the original-FK upper budget HG34. The missing growth mechanism must
control the retained correlated grid record at larger spacings, or a
different original-model quantity that survives this reconstruction.
