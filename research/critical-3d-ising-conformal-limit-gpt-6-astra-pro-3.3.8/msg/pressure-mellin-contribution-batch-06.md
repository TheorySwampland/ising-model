# Bare-source Lee--Yang factorization and the pressure Mellin identity

Unit **Ising 3.3.8**, batch 06. Contributor: magnetic06.
Date: 2026-10-09 UTC.

This is a coauthor contribution to root's pressure/center-flow manuscript,
not a nonauthor review. It proves the fixed-scale entire-function and Mellin
facts required there. The original critical free state and the prescribed
field normalization are unchanged. No Gaussian factor is dropped by an
unproved limiting assumption.

## 1. Fixed-scale original source

For real L>0 and lattice-coordinate center c in R^3 define
\[
 b_{L,c}(x)=e^{-|x-c|^2/L^2},\qquad
 Y_{L,c}=\sum_{x\in\mathbb Z^3}b_{L,c}(x)\sigma_x,\qquad
 B_{L,c}=\sum_xb_{L,c}(x)<\infty.
 \tag{PM1}
\]
The symbol b here is the bare source, not a quadratic Gaussian factor.
Bounded spins give |Y_(L,c)|<=B_(L,c) deterministically, even though the
source has infinite support. Every source coefficient is positive. On each
compact subset of (0,infinity) times R^3 the source, and every fixed
derivative in L or c, is absolutely summable with a common envelope.
For example, if L<=L_+ and |c|<=C, a polynomial times
exp(-|x|^2/(4L_+^2)) is an envelope after increasing a constant.

In the prescribed state put
\[
 Z_{L,c}(z)=E_0e^{zY_{L,c}},\qquad
 p_{L,c}(u)=\log Z_{L,c}(u),\quad u\ge0.
 \tag{PM2}
\]
The real logarithm is used in the second expression. Spin flip gives
E_0Y=0 and Z(-z)=Z(z), while Z(0)=1. Differentiating the exponential under
the bounded-source expectation proves that Z is entire and
\[
 |Z_{L,c}(z)|\le e^{B_{L,c}|z|}.
 \tag{PM3}
\]
Thus Z has exponential type at most B_(L,c), in particular order at most
one. This remains a fixed-L statement; B_(L,c) grows with L and is not
silently used as a uniform continuum source bound.

## 2. Imaginary zeros survive both limits

First take a nonnegative source supported on a finite set J, and place it
in any finite free outer box V containing J. The classical finite pair-Ising
Lee--Yang theorem applies to its nonnegative site coefficients. The precise
statement used here is Theorem 1 in Newman (1975), which permits arbitrary
nonnegative coefficients in a single linear source, including zero
coefficients. Couplings are finite and nonnegative, and the single-site
prior is the symmetric two-point measure.

The corresponding normalized source transform has no zeros in either
open half-plane Re z>0 or Re z<0. Send V through the prescribed free-box
exhaustion with J fixed. There are only finitely many spin configurations
on J; convergence of their probabilities therefore gives compact-uniform
convergence of the finite source transforms to E_0 exp(zY_J). Alternatively,
the common bound exp(|z| sum_(x in J)b_x) and convergence on compact spin
observables give the same conclusion. The limit is not identically zero,
because its value at zero is one. Hurwitz's theorem on each open half-plane
keeps it free of zeros there.

Now let J increase to the whole lattice. The deterministic source tail
\[
 \|Y-Y_J\|_\infty\le\sum_{x\notin J}b_x\longrightarrow0
\]
implies compact-uniform convergence of transforms: for |z|<=K,
\[
 |E_0e^{zY}-E_0e^{zY_J}|
 \le K e^{K B_{L,c}}\sum_{x\notin J}b_{L,c}(x).
 \tag{PM4}
\]
For this inequality interpolate between zY and zY_J, whose real parts
are at most K B_(L,c), and use the deterministic tail. A second Hurwitz
passage proves that every zero of the entire Z_(L,c) lies on the imaginary
axis. Zero itself is not a root.

Both limits are taken at fixed L,c. There is no simultaneous finite-box,
source-window and critical-scale limit in this argument.

## 3. Why a quadratic Gaussian factor is absent

Pair the zeros as +/- i rho_j, rho_j>0, including multiplicities, and put
lambda_j^bare=rho_j^(-2). The usual entire-function factorization for an
even Lee--Yang transform allows in general
\[
 Z(z)=e^{\gamma z^2}\prod_j(1+\lambda_j^{\rm bare}z^2),
 \qquad \gamma\ge0,\quad
 \sum_j\lambda_j^{\rm bare}<\infty.
 \tag{PM5}
\]
This is exactly Newman's Proposition 2, whose statement and short proof
were directly read in the primary paper. PM3, evenness and the just proved
location of zeros verify all its hypotheses. To match the proposition's
order-two growth formulation, PM3 implies
exp(B|z|)<=exp(B^2/4) exp(|z|^2), so no unstated growth condition is needed.

The coefficient gamma must vanish here. For u>=0 all factors in PM5 are
at least one, hence Z(u)>=exp(gamma u^2). On the other hand PM3 gives
Z(u)<=exp(Bu). If gamma>0 these inequalities contradict one another at
large u. Therefore
\[
 \boxed{Z_{L,c}(z)=\prod_j
          (1+\lambda^{\rm bare}_{L,c,j}z^2),\qquad
          \sum_j\lambda^{\rm bare}_{L,c,j}<\infty.}
 \tag{PM6}
\]
This is a proof of the missing-factor assertion at each fixed original
source. It is not inferred merely from imaginary zeros. In a later limit
where the deterministic source bound is lost, a Gaussian factor can arise;
PM6 is not asserted without checking that new limit.

The same conclusion can be read directly from the order-one version of
Hadamard's theorem: its exponential prefactor has degree at most one,
pairing the genus-one factors at +/- i rho cancels their linear
exponentials, and evenness removes the remaining linear factor. The
argument using PM5 and PM3 above already suffices, so no separate stronger
factorization theorem is a hidden premise.

In this model the root family is nonempty. Indeed, G>=0 and G(0)=1 give
Var_0Y>=sum_x b_(L,c)(x)^2>0. If the product were empty after gamma=0,
Z would equal one and this variance would vanish. Expanding PM6 at zero
also gives Var_0Y=2 sum lambda^bare, with the paired-root convention used
throughout the unit.

## 4. Finite pressure Mellin integral and exact constant

For every real u>=0,
\[
 0\le p_{L,c}(u)
    \le\min\{B_{L,c}^2u^2/2,\ B_{L,c}u\}.
 \tag{PM7}
\]
The lower bound is Jensen. The linear bound is deterministic boundedness.
For the quadratic bound, symmetry gives Z(u)=E cosh(uY)<=cosh(uB), and
log cosh(v)<=v^2/2 follows by integrating tanh(v)<=v for v>=0. This
bound requires no susceptibility estimate or new correlation inequality.

Fix a real exponent p with 1<p<2. The pressure transform
\[
 \mathcal M_p(L,c)=\int_0^\infty
                       p_{L,c}(u)\,u^{-p-1}\,du
 \tag{PM8}
\]
is finite: PM7 bounds the small-u integrand by a constant times u^(1-p),
and the large-u integrand by a constant times u^(-p). Both powers are
integrable in their respective ranges precisely for the displayed open
interval. No uniform estimate as p approaches one or two is claimed.

For positive real u, PM6 gives the nonnegative sum
\[
 p_{L,c}(u)=\sum_j\log(1+\lambda^{\rm bare}_{L,c,j}u^2).
\]
Tonelli's theorem allows the sum and the Mellin integral to be exchanged
without a prior fractional-root summability assumption. For lambda>0,
with s=p/2,
\[
 \begin{aligned}
 \int_0^\infty\log(1+\lambda u^2)u^{-p-1}\,du
 &=\frac{\lambda^{p/2}}2
       \int_0^\infty\log(1+t)t^{-s-1}\,dt\\
 &=\frac{\lambda^{p/2}}{2s}
       \int_0^\infty\frac{t^{-s}}{1+t}\,dt\\
 &=\frac{\pi}{p\sin(\pi p/2)}\lambda^{p/2}.
 \end{aligned}
 \tag{PM9}
\]
For the integration by parts, t^(-s) log(1+t) vanishes at both endpoints
because 0<s<1. The last integral is B(1-s,s), with both beta parameters
positive; Euler's beta identity and gamma reflection give pi/sin(pi s).
These formulas were directly checked in DLMF 5.12.1, 5.12.3 and 5.5.3.

Combining PM8--PM9 proves
\[
 \boxed{\mathcal M_p(L,c)=C_p
       \sum_j(\lambda^{\rm bare}_{L,c,j})^{p/2}<\infty,
       \qquad C_p=\frac{\pi}{p\sin(\pi p/2)}>0.}
 \tag{PM10}
\]
The finiteness of the fractional root sum is a conclusion. Sum lambda
alone would not imply it when p/2<1, so this step cannot be skipped.

## 5. Original normalization and center averaging

Let the same bare source be divided by the already fixed Gamma_L:
X_(L,c)=Y_(L,c)/Gamma_L. Its transform obeys
Z_norm(z)=Z_bare(z/Gamma_L). Thus the roots and product coefficients scale as
\[
 \rho^{\rm norm}_{L,c,j}=\Gamma_L\rho^{\rm bare}_{L,c,j},
 \qquad
 \boxed{\lambda^{\rm bare}_{L,c,j}
       =\Gamma_L^2\lambda^{\rm norm}_{L,c,j}.}
 \tag{PM11}
\]
Gamma_L is independent of c here: it is the existing centered compact
reference normalizer, not a newly chosen center-dependent variance.
It follows pointwise in c that
\[
 \sum_j(\lambda^{\rm bare}_{L,c,j})^{p/2}
 =\Gamma_L^p\sum_j(\lambda^{\rm norm}_{L,c,j})^{p/2}.
 \tag{PM12}
\]
Equivalently the pressure integral of p_norm(theta,c) equals
Gamma_L^(-p) times PM8, by theta=Gamma_L u. Both ways fix the same power
and prevent its reciprocal from being introduced accidentally.

The scalar fractional root sum has a canonical measurable definition by
PM10. Indeed PM7 and its local common envelope show that M_p(L,c) is
continuous in L,c by dominated convergence, without choosing individual
roots continuously across a collision. Original integer translation
invariance gives period one in each real center coordinate for Z and p;
the same periodicity follows for M_p and the root sum.

On every compact L interval away from zero, B_(L,c) has a common bound
for c in [0,1]^3. Hence all PM8--PM12 identities can be integrated over
that unit cube. Tonelli handles their nonnegative integrands. In
particular
\[
 \int_{[0,1]^3}\mathcal M_p(L,c)\,dc
 =C_p\Gamma_L^p\int_{[0,1]^3}
             \sum_j(\lambda^{\rm norm}_{L,c,j})^{p/2}\,dc.
 \tag{PM13}
\]
No center-dependent root labeling or unstated integrability condition is
needed. At this point the result is a fixed-scale identity; monotonicity,
thermodynamic identification and the finiteness of any L->infinity limit
require the separate pressure-flow argument.

## 6. A useful differentiation bound for that pressure-flow argument

Suppose the real parameter t varies L,c smoothly over a compact set and
let Y_t denote the derivative of Y. Its deterministic bound B_t=sum_x
|partial_t b_x| is finite and locally bounded. Spin flip gives E_0Y_t=0.
For fixed u,
\[
 \partial_t p(u)=uE_{uY}Y_t.
\]
Along the real source strength, partial_s E_(sY)Y_t=Cov_(sY)(Y_t,Y).
Since |Y|<=B and |Y_t|<=B_t, covariance Cauchy--Schwarz gives the bound
B B_t. Integrating from zero and also using |E_(uY)Y_t|<=B_t yields
\[
 |\partial_t p(u)|
 \le\min\{u^2B B_t,\ uB_t\},\qquad u\ge0.
 \tag{PM14}
\]
The same small- and large-u integrability used in PM8 therefore permits
one physical-scale derivative under the pressure Mellin integral, locally
in positive L, and under a compact center average. This estimate concerns
a first parameter derivative. It does not assert an integrable bound for
an unaveraged second center derivative at u->infinity. The center
Laplacian cancellation should be done at each fixed u before its Mellin
integration; a large-u covariance term must not be suppressed without
proof.

## 7. Source and role record

The full own-unit input and the complete PF05/MC05 manuscripts and their
reviews had been read before this contribution. The key finite-graph
classical statements were newly read in the primary source:

- Charles M. Newman, *Inequalities for Ising Models and Field Theories
  which Obey the Lee--Yang Theorem*, Commun. Math. Phys. 41 (1975), 1--9,
  [university-hosted paper](https://fig.if.usp.br/~marchett/rg/inequalities-ising-models-field-theories-which-obey-lee-yang-theorem_newman.pdf):
  model (1.1), Theorem 1, Section 2's type/growth definition, Proposition 2
  and its proof were directly read. The surrounding Sections 2--3 were
  available in the same retrieval, but no additional infinite-field theorem
  is adopted. In particular Theorem 10 is not used to infer a full-sequence
  critical field.
- [NIST DLMF 5.12](https://dlmf.nist.gov/5.12), formulas 5.12.1 and 5.12.3,
  and [DLMF 5.5](https://dlmf.nist.gov/5.5), formula 5.5.3: exact real
  parameter ranges and reflection factor checked for PM9.

Newman's scalar factorization is credited. The fixed original-state
double passage, exclusion of its Gaussian factor by the deterministic
bound, pressure Mellin integrability, explicit normalization conversion,
and local first-derivative control are provided above rather than assumed.
No mathematical program or prior checker was run for this contribution.
The root supplied the planned center-averaged pressure virial and
mesoscopic thermodynamic direction; magnetic06 proposed the pressure
Mellin/root-moment interface and developed the present argument. These
roles make the combined pressure-flow result coauthored; this file is
not an independent review of that result.
