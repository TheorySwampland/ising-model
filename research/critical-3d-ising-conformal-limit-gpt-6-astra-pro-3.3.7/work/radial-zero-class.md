# RZ: Radial pinning, Kummer zeros, and a complete Hankel obstruction hierarchy

**Unit:** Ising 3.3.7. **Batch:** 007. **Author:** root / Lacia.
**Status:** complete finite-dimensional proofs; independent review pending.
The original three-dimensional critical non-Gaussian conformal limit remains **OPEN**.

The connection explored here is to orthogonal polynomials, complex entire functions,
and finite moment matrices. It decides exactly which scalar radial pinning laws have
the imaginary-axis zero property. More concretely, it produces a finite cumulant
certificate for every parameter outside the even integers. These are tools and
limitations for the actual radial interpolations of [GC](gaussian-cluster.md) and
[PT](pinning-tangent.md), not a replacement model satisfying the original task.

The initial eighth-order determinant was suggested by `radial_matching007`; root
independently checked its coefficients and developed the all-order rank-and-degree
argument below. The Kummer and Laguerre identities are classical. No novelty claim
is made for those identities or for the classical Kummer zero classification.

## 1. The exact scalar law and its entire transform

### RZ1. Standing conventions

For real $t\ge0$ and $q>0$, let

\[
 d\rho_{t,q}(x)=Z_{t,q}^{-1}|x|^t e^{-qx^2/2}\,dx,
 \qquad Z_{t,q}=(2/q)^{(t+1)/2}\Gamma((t+1)/2).
\]

Write $\mathcal M_{t,q}(z)=E_{t,q}e^{zX}$. It is an even entire function,
strictly positive on the real axis, and equals one at zero. Entire analyticity
follows directly by dominating the integrand uniformly on every compact set of
complex $z$ by $C|x|^t e^{-qx^2/4}$. “Imaginary-axis zero property” here means
that **every** complex zero of this one-variable MGF is imaginary, allowing a
zero-free Gaussian. This definition by itself includes no assertion about a
multivariate transform, a sign marginal, or an infinite-volume limit.

### RZ2. Gamma moments and the ordinary Kummer normalization

The change of variables $u=qx^2/2$ gives

\[
 EX^{2m}=q^{-m}\prod_{j=0}^{m-1}(t+2j+1),\qquad EX^{2m+1}=0. \tag{RZ2.1}
\]

Use the **ordinary**, not regularized, Kummer function

\[
 M(a;b;w)=\sum_{m=0}^{\infty}\frac{(a)_m}{(b)_m m!}w^m,
 \qquad b=\tfrac12.
\]

Since $(2m)!=4^m m!(1/2)_m$, the moment expansion gives

\[
 \mathcal M_{t,q}(z)
 =M((t+1)/2;1/2;z^2/(2q))
 =e^{z^2/(2q)}F_t(-z^2/(2q)),
 \quad F_t(w):=M(-t/2;1/2;w). \tag{RZ2.2}
\]

In particular, a positive real zero $r$ of $F_t$ produces the pair

\[
 z=\pm i\sqrt{2qr}. \tag{RZ2.3}
\]

### RZ3. Differential equation and transformation, with direct justification

Comparing adjacent series coefficients proves

\[
 wF_t''+(\tfrac12-w)F_t'+\tfrac t2F_t=0,\qquad F_t(0)=1. \tag{RZ3.1}
\]

For fixed $b=1/2$, this equation has a unique analytic solution with value one
at zero: its coefficient recursion divides only by $(m+1)(m+b)>0$.
Substitution shows that $e^wM(b-a;b;-w)$ solves the equation with parameter
$a$ and has value one at zero. Hence

\[
 M(a;b;w)=e^wM(b-a;b;-w), \tag{RZ3.2}
\]

which proves the transformation used in RZ2 without importing a zero theorem.
The series and transformation agree with DLMF 13.2.2 and 13.2.39. DLMF 13.2.4
relates ordinary $M$ to regularized $\mathbf M$ by
$M=\Gamma(b)\mathbf M$; that distinction is needed in RZ7's integral.

## 2. Complete zero classification

### RZ4. Classification theorem

For $q>0$ and $t\ge0$,

\[
 \boxed{\mathcal M_{t,q}\text{ has only imaginary zeros}
 \quad\Longleftrightarrow\quad t\in2\mathbb N_0.} \tag{RZ4.1}
\]

At $t=2n$, it is a Gaussian factor times $n$ positive quadratic factors.
For every other $t>0$, it has infinitely many zeros off the imaginary axis.
The proof in RZ5–RZ10 is self-contained apart from elementary complex analysis
(Cauchy's theorem, the argument principle/Rouché theorem) and the Gamma integral.

### RZ5. A Rodrigues formula at $t=2n$

Direct differentiation by the product rule yields

\[
 F_{2n}(w)=\frac{w^{1/2}e^w}{(1/2)_n}
 \frac{d^n}{dw^n}\big(e^{-w}w^{n-1/2}\big). \tag{RZ5.1}
\]

For completeness, the coefficient of $w^j$, $0\le j\le n$, in the
right side is

\[
 \frac{(-1)^j\binom nj\Gamma(n+1/2)}
 {(1/2)_n\Gamma(j+1/2)}
 =\frac{(-n)_j}{(1/2)_j j!},
\]

and no other powers remain. Thus this is exactly the terminating series in RZ2.
It is the usual Laguerre polynomial of parameter $-1/2$, normalized to one
at zero; the coefficient calculation fixes all normalization and sign choices.

### RZ6. All $n$ roots are simple and positive

For every polynomial $p$ of degree below $n$, integrating RZ5 by parts $n$
times gives

\[
 \int_0^\infty p(w)F_{2n}(w)e^{-w}w^{-1/2}\,dw=0. \tag{RZ6.1}
\]

At infinity all boundary terms vanish exponentially. At zero the derivatives
of $e^{-w}w^{n-1/2}$ of orders at most $n-1$ are $O(w^{1/2})$ or smaller
in magnitude, and the polynomial derivatives remain bounded. Thus every boundary
term also vanishes there.

If $F_{2n}$ had fewer than $n$ sign-changing roots in $(0,\infty)$, let
$p$ be the product of $w-r$ over those roots. The function $pF_{2n}$
would have one nonzero constant sign except at its finitely many zeros. Its
integral against the strictly positive weight in RZ6.1 could not vanish, while
$\deg p<n$. This contradiction forces $n$ distinct positive roots and
uses the entire degree. Denote them $r_1,\ldots,r_n$. Then

\[
 F_{2n}(w)=\prod_{j=1}^n(1-w/r_j),\qquad
 \mathcal M_{2n,q}(z)=e^{z^2/(2q)}
       \prod_{j=1}^n(1+z^2/(2qr_j)). \tag{RZ6.2}
\]

For $n=0$, $F_0=1$. This proves the “if” part of RZ4.

### RZ7. Pinning outside the even integers has finitely many real $F_t$-zeros

Suppose $t>0$ and $t\notin2\mathbb N$. Put $a=-t/2$, $b=1/2$, and
$k=\lfloor t/2\rfloor+1$, so $c=a+k\in(0,1)$ and $d=b+k>c$.
Differentiating the series gives

\[
 F_t^{(k)}(w)=\frac{(a)_k}{(b)_k}M(c;d;w). \tag{RZ7.1}
\]

The Beta integral, expanded term by term, proves the correctly normalized formula

\[
 M(c;d;w)=\frac{\Gamma(d)}{\Gamma(c)\Gamma(d-c)}
 \int_0^1 e^{wu}u^{c-1}(1-u)^{d-c-1}\,du>0
 \quad(w\in\mathbb R). \tag{RZ7.2}
\]

The integrability conditions are $c>0$ and $d-c>0$, both verified above.
Therefore $F_t^{(k)}$ has a fixed nonzero sign. Rolle's theorem shows that
$F_t$ has at most $k$ distinct real zeros. It has no negative real zero:
for $w<0$, choose real $z=\sqrt{-2qw}$ in RZ2 and use
$F_t(w)=e^w\mathcal M_{t,q}(z)>0$. Also $F_t(0)=1$.

Only finiteness is required. The stronger classical exact positive-zero count
is recorded in DLMF 13.9.1; it is not assumed in this proof.

### RZ8. An elementary finite-zero factorization lemma

**Lemma.** If an entire function $f\not\equiv0$ has a bound
$|f(w)|\le C e^{A|w|}$ and only finitely many zeros, then
$f(w)=e^{cw+d}P(w)$ for a polynomial $P$.

**Proof.** Factor out the polynomial $P$ containing every zero with its
multiplicity. The entire quotient has no zeros. Its logarithmic derivative has
an entire primitive on $\mathbb C$, hence $f/P=e^H$ for an entire $H$.
On $|w|=R$, with $R$ sufficiently large, $|P(w)|\ge c_0R^{\deg P}$,
so $\sup\operatorname{Re}H\le AR+C_0$. Write $H(w)=\sum_{m\ge0}h_mw^m$.
The mean-value identity and the $m$-th Fourier coefficient of
$\operatorname{Re}H(Re^{i\theta})$ imply, for $m\ge1$,

\[
 |h_m|\le\frac{2}{R^m}
  \big(\sup_{|w|=R}\operatorname{Re}H(w)-\operatorname{Re}H(0)\big). \tag{RZ8.1}
\]

Indeed, integrate the nonnegative difference between the supremum and the
harmonic function against $e^{-im\theta}$; its mean is exactly the difference
on the right. Sending $R\to\infty$ gives $h_m=0$ for every $m\ge2$.
Thus $H$ is affine, proving the lemma. $\square$

### RZ9. The differential equation excludes finite zero sets

For fixed negative noninteger $a=-t/2$, the ratios
$|(a)_m/(b)_m|$ are bounded uniformly in $m$: eventually each successive
factor $(a+m)/(b+m)$ lies between zero and one. Consequently

\[
 |F_t(w)|\le C_t e^{|w|}. \tag{RZ9.1}
\]

If $F_t$ had finitely many complex zeros, RZ8 would give $F_t=e^{cw+d}P_N$
with a degree-$N$ polynomial. Substitution into the Kummer equation gives

\[
 wP_N''+[b+(2c-1)w]P_N'
 +[(c^2-c)w+bc-a]P_N=0. \tag{RZ9.2}
\]

The coefficient of $w^{N+1}$ forces $c=0$ or $c=1$. For $c=0$, the
coefficient of $w^N$ forces $a=-N$. For $c=1$, it forces $a=b+N$.
Neither is possible for a negative noninteger $a$. Thus $F_t$ has infinitely
many complex zeros.

### RZ10. Completion of the classification

RZ7 gives only finitely many real zeros, while RZ9 gives infinitely many total
zeros. Thus there are infinitely many nonreal $F_t$-zeros. For each such zero
$w$, either square root solving $-z^2/(2q)=w$ is neither real nor imaginary.
Equation RZ2 therefore gives infinitely many MGF zeros off the imaginary axis.
Together with RZ6 this proves RZ4, for every $q>0$.

This is an independent proof of the needed specialization of the classical
Kummer zero statements. It does not infer an Ising claim from a numerical
plot or from unverified asymptotics of complex zeros.

## 3. Stability of the obstruction, and escape near integers

### RZ11. Failure persists under small genuine ferromagnetic couplings

Fix a nonempty finite graph $(V,E)$, nonnegative edge weights $J_e$, and
$t>0$, $t\notin2\mathbb N$. Consider

\[
 d\nu_{t,q,\varepsilon}(\phi)\propto
 \prod_{x\in V}|\phi_x|^t
 \exp\left[-\frac q2\sum_x\phi_x^2+
       \varepsilon\sum_{\{x,y\}\in E}J_{xy}\phi_x\phi_y\right]d\phi.
 \tag{RZ11.1}
\]

For sufficiently small $|\varepsilon|$, its quadratic precision remains
positive definite, bounded below by $qI/2$. Its positive uniform-source MGF
$E e^{z\sum_x\phi_x}$ converges locally uniformly in $z$ as
$\varepsilon\to0$ to $\mathcal M_{t,q}(z)^{|V|}$. This follows by dominated
convergence with a uniform Gaussian majorant on each complex compact set.

Choose an off-axis zero of the limiting function and a closed disk centered
there, disjoint from the imaginary axis, with no zero on its boundary. Uniform
convergence and Rouché's theorem retain at least one zero in the disk for every
sufficiently small positive $\varepsilon$. Therefore the failure is present
also on connected graphs with strictly positive, sufficiently weak couplings.
The same proof permits continuously varying positive diagonal coefficients
$q_x(\varepsilon)$ with $q_x(0)=q$.

The threshold depends on the fixed graph, parameter and chosen disk. This is
not an estimate at the original critical coupling or in increasing volume.

### RZ12. Off-axis zeros escape every compact set near an even integer

For each fixed $n\ge0$, and any compact set of the $w$-plane, all nonreal
zeros of $F_t$ eventually lie outside that compact set as real $t\to2n$.

To prove this, note first that the series for $F_t(w)$ is locally uniformly
convergent jointly in complex $t,w$. On a bounded set of $t$, its Pochhammer
ratio grows at most polynomially in the series index, whereas the denominator
contains a factorial. Thus the series defines a jointly analytic function.
Each of the $n$ simple positive roots at $2n$ continues uniquely by the
analytic implicit-function theorem. For real $t$, conjugation symmetry and
local uniqueness make the continuing root real; continuity makes it positive.

Given a radius $R$, choose a larger circle enclosing all $n$ polynomial roots
and with no root on the circle. Uniform convergence and Rouché give exactly $n$
roots inside it for nearby $t$, already supplied by the $n$ continuing real
roots. There are no other roots inside. For $n=0$, apply Rouché directly to
$F_0=1$. If $q(t)$ is continuous and strictly positive near $2n$, RZ2
transfers this escape statement to off-axis MGF zeros.

Accordingly, good Taylor expansions on bounded source sets do not preserve the
global imaginary-axis property. The obstruction may enter from arbitrarily
large complex sources even as all fixed-order moments vary continuously.

## 4. Exact Hankel determinants at every order

### RZ13. Logarithmic-derivative polynomials

In a neighborhood of zero define

\[
 -\frac{F_t'(w)}{F_t(w)}=\sum_{k\ge1}A_k(t)w^{k-1}. \tag{RZ13.1}
\]

Substitution in RZ3 gives

\[
 A_1=t,\qquad
 (k-\tfrac12)A_k=A_{k-1}+
       \sum_{i=1}^{k-1}A_iA_{k-i},\quad k\ge2. \tag{RZ13.2}
\]

This recurrence defines a rational polynomial $A_k(t)$ for every complex $t$,
independently of whether $t$ defines an integrable radial density.

### RZ14. Degree, positivity, and the first coefficients

Induction in RZ13 gives $\deg A_k\le k$. For every real $t>0$, all
$A_k(t)>0$. In particular,

\[
 A_2=\frac23t(t+1),\qquad
 A_3=\frac4{15}t(t+1)(2t+1),
\]
\[
 A_4=\frac8{315}t(t+1)(17t^2+17t+3). \tag{RZ14.1}
\]

Every scalar even cumulant above order two therefore has the alternating sign
usually associated with imaginary zeros, including outside the even integers.
RZ20–RZ22 will show why those individual signs are insufficient.

### RZ15. Cumulant normalization, including the Gaussian exception

Let $\kappa_j(t,q)$ be the cumulants of $X\sim\rho_{t,q}$. For $k\ge2$,
define

\[
 p_k(t,q)=\frac{(-1)^{k-1}\kappa_{2k}(t,q)}{2(2k-1)!}.
\]

Integrating RZ13 at zero and substituting RZ2 gives

\[
 \log\mathcal M_{t,q}(z)=\frac{z^2}{2q}
 +\sum_{k\ge1}\frac{(-1)^{k-1}A_k(t)}{k(2q)^k}z^{2k}.
\]

Consequently

\[
 p_k=\frac{A_k(t)}{(2q)^k}\quad(k\ge2),\qquad
 \kappa_2=\frac{t+1}{q}. \tag{RZ15.1}
\]

One must **not** extend the $p_k$ formula to $k=1$ using the full variance:
the explicit Gaussian factor supplies the additional variance $1/q$.

### RZ16. All-order determinant theorem

Define the leading Hankel determinant built from coefficients of orders at least
two by

\[
 H_m(t)=\det[A_{i+j+2}(t)]_{i,j=0}^{m-1},\qquad m\ge1.
\]

There is a strictly positive rational constant $C_m$, depending only on $m$,
such that the following polynomial identity holds for all complex $t$:

\[
 \boxed{H_m(t)=C_m\prod_{n=0}^{m-1}
       [(t-2n)(t+2n+1)]^{m-n}.} \tag{RZ16.1}
\]

For example, $C_1=2/3$ and $C_2=16/4725$. A fully constructive specification
at every order is

\[
 C_m=\frac{H_m(2m)}{\prod_{n=0}^{m-1}[(2m-2n)(2m+2n+1)]^{m-n}}, \tag{RZ16.2}
\]

where $H_m(2m)$ is computed by the rational recurrence RZ13. Strict positivity
is proved below; no closed formula for the Laguerre discriminant is needed.

### RZ17. Rank deficiency implies determinant multiplicity

If a polynomial $m\times m$ matrix $B(t)$ has rank at most $n<m$ at
$t=t_0$, its determinant is divisible by $(t-t_0)^{m-n}$.

Indeed, choose a constant invertible column change of basis whose final $m-n$
columns are in the kernel of $B(t_0)$. Every entry in these columns of the
transformed matrix vanishes at $t_0$, hence each column has a factor $t-t_0$.
Factoring them out in the determinant proves the assertion. A smaller actual
rank only increases the multiplicity.

### RZ18. The positive even and negative odd rank points

At $t=2n$, RZ6 gives

\[
 A_k(2n)=\sum_{j=1}^n r_j^{-k},\qquad k\ge1. \tag{RZ18.1}
\]

Thus the Hankel matrix is a sum of $n$ rank-one positive matrices, with atoms
$u_j=r_j^{-1}>0$ and weights $u_j^2$:

\[
 [A_{i+j+2}(2n)]_{i,j}
 =\sum_{j=1}^n u_j^2
  (1,u_j,\ldots,u_j^{m-1})^{\mathsf T}
  (1,u_j,\ldots,u_j^{m-1}). \tag{RZ18.2}
\]

Its rank is at most $n$. At the negative odd point $t=-2n-1$, the Kummer
transformation gives the **formal analytic identity**

\[
 F_{-2n-1}(w)=e^wF_{2n}(-w),\qquad
 A_k(-2n-1)=(-1)^kA_k(2n)\quad(k\ge2). \tag{RZ18.3}
\]

The corresponding Hankel matrices are related by congruence with the diagonal
matrix $\operatorname{diag}((-1)^i)_{i=0}^{m-1}$, and have the same rank.
No radial probability law is asserted at these negative odd parameters: their
sole role is polynomial interpolation and determinant multiplicity.

### RZ19. Degree exhaustion and positivity prove RZ16

Every determinant summand has degree at most

\[
 \sum_{i=0}^{m-1}(i+\pi(i)+2)=m(m+1). \tag{RZ19.1}
\]

RZ17–RZ18 force the factors $(t-2n)^{m-n}$ and $(t+2n+1)^{m-n}$ for
$n=0,\ldots,m-1$. These are distinct roots and their multiplicities sum to
$m(m+1)$, exhausting the degree bound. Therefore $H_m$ is a constant multiple
of the product in RZ16, possibly the zero polynomial at this stage.

At $t=2m$, however, RZ18 is the Gram matrix of $m$ distinct positive atoms
with positive weights. The Vandermonde matrix has full rank, so $H_m(2m)>0$.
Every factor in RZ16 evaluated at $2m$ is also positive. The constant is
therefore nonzero and positive. Rationality follows from the recurrence. This
proves RZ16 for **every** $m$, independently of the finite algebra checks.

### RZ20. The first negative leading determinant on each interval

If $2k<t<2k+2$, $k\in\mathbb N_0$, then

\[
 H_m(t)>0\quad(1\le m\le k+1),\qquad
 H_{k+2}(t)<0. \tag{RZ20.1}
\]

The first assertion follows because all factors have $t-2n>0$. For the second,
the sole negative factor is the one with $n=k+1$, and its exponent is one.
All $t+2n+1$ factors remain positive. Thus the first failure among these
leading determinants has size exactly $k+2$. This is not a claim that every
other smaller moment-matrix minor has been classified.

At $t=2n$, $H_m>0$ for $m\le n$ and $H_m=0$ for $m>n$, as also
follows directly from the positive-atom representation.

### RZ21. A finite cumulant obstruction to a positive canonical product

Consider any even entire MGF admitting a product

\[
 \mathcal M(z)=e^{g z^2/2}\prod_j(1+\theta_jz^2),\qquad
 g\ge0,\quad\theta_j\ge0,\quad\sum_j\theta_j<\infty. \tag{RZ21.1}
\]

Expanding the logarithm in a small disk shows that its normalized cumulants
defined as in RZ15 satisfy $p_k=\sum_j\theta_j^k$ for $k\ge2$. The series
and derivative interchanges are justified by $\sum_j\theta_j<\infty$.
For each real vector $v=(v_0,\ldots,v_{m-1})$,

\[
 \sum_{i,j}v_iv_jp_{i+j+2}
 =\sum_\ell\theta_\ell^2
    \left(\sum_i v_i\theta_\ell^i\right)^2\ge0. \tag{RZ21.2}
\]

Its entire Hankel matrix is positive semidefinite. For the actual radial scalar
law, row and column scaling in RZ15 gives instead

\[
 \boxed{\det[p_{i+j+2}(t,q)]_{i,j=0}^{m-1}
 =\frac{C_m}{(2q)^{m(m+1)}}
    \prod_{n=0}^{m-1}[(t-2n)(t+2n+1)]^{m-n}.} \tag{RZ21.3}
\]

For $2k<t<2k+2$, take $m=k+2$. Its negative determinant, formed solely
from cumulants through order $4(k+2)$, excludes every representation RZ21.1.
This finite certificate is independent of the scale $q$, since the prefactor
is positive. Individual alternating cumulant signs would not detect it.

We do not silently use a Hadamard representation theorem to equate an arbitrary
imaginary-axis zero statement with RZ21.1. The full zero classification was
already proved independently in RZ4–RZ10. Here the directly proved implication
“positive canonical product implies positive Hankel matrices” suffices.

### RZ22. The eighth-order example and contributor attribution

The first nontrivial case is

\[
 \kappa_4=-\frac{2t(t+1)}{q^2},\quad
 \kappa_6=\frac{8t(t+1)(2t+1)}{q^3},\quad
 \kappa_8=-\frac{16t(t+1)(17t^2+17t+3)}{q^4}.
\]

Consequently

\[
 p_2=\frac{t(t+1)}{6q^2},\quad
 p_3=\frac{t(t+1)(2t+1)}{30q^3},\quad
 p_4=\frac{t(t+1)(17t^2+17t+3)}{630q^4},
\]
\[
 \boxed{p_2p_4-p_3^2
 =\frac{t^2(t+1)^2(t-2)(t+3)}{18900q^6}.} \tag{RZ22.1}
\]

It is negative on $0<t<2$. `radial_matching007` supplied this initial
diagnostic, and root independently reproduced it from Gamma moments before
generalizing to RZ16. Thus that agent is a contributor to this manuscript and
should not be designated its sole independent reviewer. RZ16's all-order
rank-and-degree proof is root's derivation within this unit.

## 5. Relation to the original Ising path, evidence, and decisions

### RZ23. What this applies to in GC and PT

The finite continuous-coordinate radial law is

\[
 d\nu_{t,H}(\phi)\propto
 e^{-\phi^{\mathsf T}Q_H\phi/2}
 \prod_{x\in H}|\phi_x|^t e^{-\tau_x(t)\phi_x^2/2}\,d\phi.
\]

For the original finite-volume precision
$Q_H=\beta_c(L_{\mathrm{lat}})_{HH}$, the diagonal is **always**
$d=6\beta_c$, including at a free boundary. On the one-site graph $H=\{0\}$,
the GC choice is $q(t)=d+t$. The PT choice has $g=1/d$ and

\[
 \tau(t)=t+(d-1)\frac{t}{1+t},\qquad q(t)=d+\tau(t)>0.
\]

Both therefore have the imaginary-axis property exactly at the even integers.
This refutes a proposed **general finite-volume preservation principle** along
the whole continuous radial parameter. RZ11 shows the failure also with small
nonzero ferromagnetic interactions. Neither statement determines the zero set
at the original fixed critical coupling on large cubes for a given parameter
outside the even integers.

At even integers on arbitrary finite ferromagnetic graphs, the separate
[RM manuscript](radial-matching.md) proves the stronger multivariate
half-plane property by a replicated Wick matching identity. That proof,
its positive-source variance factor, and its original-coupling bounds have
their own assumptions and independent review. RZ6 does not use RM and introduces
no circular proof dependency. The RM matching theorem does not extend to an
arbitrary signed source or to the sign marginal after radial averaging.

### RZ24. Mechanisms retained, mechanisms rejected

**Retained:** the discrete sequence $t=2n$ has a precise algebraic positivity
structure; the Hankel formula gives an exact finite-order way to audit attempts
to extend it. The even-integer path can be combined with the endpoint estimates
of [RE](radial-endpoint.md), provided every required volume, source and moment
cost is actually paid.

**Rejected:** continuity in $t$, first-order covariance matching, or alternating
even cumulants cannot justify uniform Lee–Yang arguments on the entire radial
path. RZ12 explains why bounded-source or low-order evidence can miss the
obstruction. The determinant test order increases with the integer interval.

**Still missing:** no theorem here establishes an infinite-volume positive-$t$
critical radial path, a uniform four-point amplitude, a non-Gaussian continuum
limit, uniqueness of all-real-mesh limits, or the original model's full OS and
Möbius conclusion. The negative results concern proposed proof tools and
auxiliary finite laws, not a counterexample to the original Ising conjecture.

### RZ25. Source and checking scope

Root freshly checked the following official NIST source scope on 2026-10-09:

- [DLMF §13.2](https://dlmf.nist.gov/13.2): ordinary series 13.2.2, equation
  13.2.1, regularized conversion 13.2.4, and transformation 13.2.39 with its
  neighboring notation. The transformations' TeX endpoints returned tool errors;
  the HTML displayed the complete adopted formulas.
- [DLMF §13.4](https://dlmf.nist.gov/13.4): equation 13.4.1 and its hypotheses
  $\operatorname{Re}b>\operatorname{Re}a>0$. It is written for regularized
  $\mathbf M$; RZ7 includes the necessary extra $\Gamma(d)$.
- [DLMF §13.9(i)](https://dlmf.nist.gov/13.9): the opening zero statement and
  13.9.1–13.9.7 were read for classical attribution and assumption comparison.
  No zero asymptotic, precise root count, or original historical paper is adopted
  without proof. RZ5–RZ10 supply the complete specialization needed here.

The new checker [radial_zero_class.py](../check/radial_zero_class.py) ran **once**
on 2026-10-09 and produced [radial_zero_class.json](../check/radial_zero_class.json),
status **PASS**. It uses only exact standard-library Fraction arithmetic. It
expands determinants by the permutation definition for $1\le m\le5$, checks
all polynomial coefficients, compares coefficients against an independently
implemented Gamma-moment-to-cumulant recurrence through order 20, and checks the
formal negative-odd Kummer reflection. It performs no numerical zero search.

Recorded counts are 5 polynomial determinants, 30 rank-root values, 12 interval
negativities, 15 integer positivities, 144 Gamma/cumulant comparisons, 78 reflection
coefficients, and 16 eighth-order identities. The all-$m$ theorem follows from
the analytic rank/degree proof, not from extrapolating those five determinants.
No old checker was rerun.

### RZ26. Review and continuation obligations

The nonauthor review must check every proof, especially: Rodrigues boundary
terms; the finite-zero factorization lemma; RZ7's derivative hypotheses;
the distinction between $A_1$ and physical variance; multiplicities at both
positive even and formal negative odd parameters; degree exhaustion; the
strictly positive constant; weak-coupling compact convergence; and the separation
of continuous coordinates, signs, positive sources, and the original model.

After this classification, the productive continuation is to estimate the
spatial matching gap at even integers, or to identify and control the nonlocal
inverse-covariance response in [RC](radial-curvature.md). Repeating finite zero
searches at additional values outside the even integers would add no evidence.
