# Strong contact-score identification from fixed-count original spin queries

Unit **Ising 3.3.8**, batch 10. Author: **root (Lacia)**.
Date: 2026-10-09 UTC. Status: complete author proof, awaiting nonauthor review.

The new result closes the strong-projection gap left by LE09 for its actual
fixed-integer sampling statistic. At native query density, the conditional
projection of the amplified one-site DLR residual converges in quadratic
mean to the score of each limiting Gaussian-convolved spin marginal.
The Gaussian variable describes the sampling limit; no extra noise is
added to the finite record. An exact identity between the count laws at
N and N+1 makes the finite approximation intrinsic to those laws.

The key is a binomial counterpart of the weighted Gaussian-kernel argument
already proved by unit 3.3.2. That method is explicitly credited in §10.
The new ingredients are the exact binomial kernel identity, a cutoff which
pays its endpoint singularities in the original state, the resulting strong
native projection, and its endogenous shrinking-noise query window.

This is a scalar observation theorem. It supplies no fixed pure-power
normalization, no positive non-Gaussian floor, and no selection among
different original spin tangents.

## 1. Original state, source, and the actual record

Use the prescribed infinite free, zero-field, nearest-neighbor critical
Ising state on Z^3, with unit coupling. All L below are real and sufficiently
large. The fixed profile ψ is either the unit's compact smooth nonnegative
reference, positive on a cube, or the Gaussian ψ(u)=exp(−|u|²).
For each of these two choices use its own variance normalization:

\[
 w_x=\psi(x/L),\quad M=\sum_xw_x,\quad A=\sum_xw_x^2,\quad
 C_3=\sum_xw_x^3,\quad
 b=\left[E_0\left(\sum_xw_x\sigma_x\right)^2\right]^{-1/2},
 \qquad B=bM .
 \tag{QS1}
\]

Thus X=bΣw_xσ_x has EX=0, EX²=1, and |X|≤B. This b is only
a diagnostic variance normalization; it does not replace the fixed
pure-power normalization required by the original problem.

Write χ=χ_floor(L). LE09/CR08 and the Gaussian comparison in SC09 give

\[
 M\asymp A\asymp C_3\asymp L^3,\quad
 b^{-2}\asymp L^3\chi,\quad
 B^2\asymp L^3/\chi,\quad
 cL^{4/3}\le\chi\le CL^2 .
 \tag{QS2}
\]

Constants depend on the fixed profile. In particular B²≥cL, B→∞, and

\[
 \epsilon_L:=\sqrt{\chi/L^3}\asymp B^{-1},
 \qquad bB^2\le CL^{-1/2}.
 \tag{QS3}
\]

The original one-site variables are

\[
 m_x=\tanh\!\left(\beta_c\sum_{y\sim x}\sigma_y\right),\quad
 D_x=\sigma_x-m_x,\quad v_x=1-m_x^2,\quad
 \kappa=E_0v_0>0,
\]
\[
 T=\frac{\sum_xw_xD_x}{\kappa bA},\qquad
 \bar v=\frac{\sum_xw_x^2v_x}{\kappa A}.
 \tag{QS4}
\]

The exact DLR identity and previously proved estimates are

\[
 E_0[D_xF]=E_0[v_x\partial_xF],\quad
 \partial_xF=\tfrac12(F(\sigma_x=1)-F(\sigma_x=-1)),
\]
\[
 E_0[TX]=1,\quad E_0\bar v=1,\quad
 0\le\bar v\le\kappa^{-1},\quad
 \|\bar v-1\|_2\le C\epsilon_L,
\]
\[
 E_0e^{tX}\le e^{t^2/2},\qquad
 E_0e^{tT}\le e^{C\chi t^2},\qquad
 E_0T^4\le C\chi^2 .
 \tag{QS5}
\]

Only LE09's weaker local self-averaging bound is used. The sharper
even-local decay estimate of unit 3.3.2 is not an input. For the Gaussian
profile, the same proof of LE33 uses the translated Schwartz envelope
CR19–CR23; M,A,C_3 have the Gaussian Riemann-sum orders in QS2.
The parity proof of the exponential bound for Σw_xD_x passes by its
ℓ² limit. All sums in QS1 and QS4 are also absolutely convergent at
each fixed L. The one-site conditional identity applies to bounded
measurable functions of X; summation follows by absolute domination.
No auxiliary infinite Gibbs state is introduced.

For an integer N≥4, choose J_1,…,J_N independently with probabilities
π_x=w_x/M, independently of the original configuration, and set

\[
 Z_N=\frac BN\sum_{i=1}^N\sigma_{J_i},\qquad
 Q_N=E_0[T\mid Z_N],\qquad
 v=\frac{B^2}{N},\quad \delta=\frac{2B}{N},\quad z_k=-B+\delta k .
 \tag{QS6}
\]

Repeated queries return the same original spin. Conditional on that
configuration the independently chosen locations make the answers
independent Bernoulli draws with success probability (1+X/B)/2.
Consequently, conditional on X,

\[
 P(Z_N=z_k\mid X=x)=K_x(k):=
 {N\choose k}\left(\frac{1+x/B}{2}\right)^k
 \left(\frac{1-x/B}{2}\right)^{N-k},\quad 0\le k\le N.
 \tag{QS7}
\]

This does not assert independence of the underlying Ising spins.
Let p_{N,k}=E_0K_X(k). Any formula divided by p_{N,k} is used only
where it is positive; elsewhere a version can be assigned zero.

The endpoint-safe finite statistic to be compared with Q_N is

\[
 R_N(z_k)=\frac{1}{v}E_0[Z_N-X\mid Z_N=z_k].
 \tag{QS8}
\]

It is not called the derivative of a lattice density. Direct conditioning gives

\[
 E_0[R_NZ_N]=1-B^{-2},\quad E_0[Q_NZ_N]=1,
 \qquad E_0Z_N^2=1+v-N^{-1}.
 \tag{QS9}
\]

Thus even their linear pairings differ at finite L; an exact finite-scale
Stein equality between Q_N and R_N would be false.

## 2. The strong finite-count estimate

**Theorem QS-A.** For all sufficiently large real L and all integers N≥4,

\[
\begin{split}
 \|Q_N-R_N(Z_N)\|_2\le C\bigg[
 &\frac{\epsilon_L}{\sqrt v}
 +\frac{b}{v}\exp(Cb^2/v)(1+b^2/v)
 +\frac{1}{B^2\sqrt v}\\
 &+\left(\sqrt\chi+B^{-1}+v^{-1/2}\right)e^{-cB^2}
 \bigg].
\end{split}
 \tag{QS10}
\]

The constants do not depend on N. The profile is fixed as in §1.

In particular, whenever 0<v_-≤B²/N≤v_+<∞, its right side is
O(ε_L)=O(L^−1/2). The estimate concerns the conditional projection
onto the scalar Z_N, not automatically the projection onto the full
location-and-answer record.

### A binomial weighted identity

For |x|<B put d=B²−x². For real shifts s,t for which the kernels are
defined, the binomial theorem gives exactly

\[
 \boxed{\quad
 \sum_{k=0}^N\frac{K_{x+s}(k)K_{x+t}(k)}{K_x(k)}
       =\left(1+\frac{st}{d}\right)^N .
 \quad}
 \tag{QS11}
\]

Indeed, with p=(1+x/B)/2, the two terms inside the binomial sum are
(p+s/(2B))(p+t/(2B))/p and their two complementary factors
divided by 1−p. Their sum is 1+st/(B²−x²).

Define the Hilbert norm
\[
 \|H\|_x^2=\sum_k H(k)^2/K_x(k).
 \tag{QS12}
\]
All sums here are finite. Differentiating QS11 is legitimate and gives,
with a=1+u²/d,

\[
 \|K_{x+u}\|_x^2=a^N,
\]
\[
 \|\partial_uK_{x+u}\|_x^2
 =\frac Nd a^{N-1}+\frac{N(N-1)u^2}{d^2}a^{N-2},
\]
\[
\begin{split}
 \|\partial_u^2K_{x+u}\|_x^2
 =\frac{N(N-1)}{d^2}\bigg[
 2a^{N-2}+4(N-2)\frac{u^2}{d}a^{N-3}
 +(N-2)(N-3)\frac{u^4}{d^2}a^{N-4}\bigg].
\end{split}
 \tag{QS13}
\]

In particular, if |x|≤7B/8 and |u|≤2b‖ψ‖∞, all the kernels
along an actual spin-flip segment remain defined, and these formulas imply

\[
 \|\partial_u^jK_{x+u}\|_x
 \le C v^{-j/2}\exp(Cb^2/v)(1+b^2/v),
 \qquad j=0,1,2.
 \tag{QS14}
\]

For j=0 the factor v^0 is used. The estimate follows from
N/d≤C/v, a^N≤exp(Nu²/d), and the positive coefficients in QS13.
At u=0 the sharper identity for j=1 is N/d.
No approximation of the binomial kernel by a Gaussian is used here.

For random vectors H(k), pointwise Cauchy–Schwarz and summation give

\[
 \sum_k\frac{|E_0H(k)|^2}{p_{N,k}}
 \le E_0\sum_k\frac{|H(k)|^2}{K_X(k)} .
 \tag{QS15}
\]

This form is used only when H vanishes at any zero of K_X, or is
supported on |X|≤7B/8, so that no division by zero is hidden.
It also applies directly to H=Y K_X for any square-integrable Y.

### Cutoff and the exact spin finite difference

Choose a fixed even smooth φ_0 with 0≤φ_0≤1, φ_0=1 on [−1/2,1/2],
and φ_0=0 outside (−3/4,3/4). Put φ(x)=φ_0(x/B) and

\[
 H_k(x)=\phi(x)K_x(k).
 \tag{QS16}
\]

Extend H_k by zero where needed outside its compact interior support.
For large L, 2b‖ψ‖∞≤B/8. If H_k or one of its first two
derivatives is nonzero at x+u, |u|≤2b‖ψ‖∞, then |x|≤7B/8.
The product rule, QS13, and N≥4 therefore give uniformly in the
original configuration and in an actual flip segment

\[
 \|H_k''(X+u)\|_X
 \le \frac C v\exp(Cb^2/v)(1+b^2/v).
 \tag{QS17}
\]

Here the notation means the norm of the vector indexed by k. The
terms containing φ' or φ'' cost respectively (B√v)^−1 and B^−2;
they are at most constant multiples of v^−1 because B²/v=N≥4.
If |X|>7B/8 all derivatives along the segment vanish instead.

Set a_x=bw_x. At either actual value of σ_x the exact formula is

\[
 \partial_xH_k(X)
 =a_x\int_0^1H_k'(X-2a_x\sigma_xt)\,dt
 =a_xH_k'(X)+r_{x,k},
\]
\[
 r_{x,k}
 =-2a_x^2\sigma_x\int_0^1t\int_0^1
       H_k''(X-2a_x\sigma_xtu)\,du\,dt .
 \tag{QS18}
\]

Applying the DLR identity, summing the coefficients of T, and using
\(\sum_xw_xa_xv_x/(\kappa bA)=\bar v\), with the local factor retained, gives

\[
 E_0[T\phi(X)K_X(k)]
 =E_0[\bar v\,\phi(X)K'_X(k)]
  +E_0[\bar v\,\phi'(X)K_X(k)]
  +\mathcal E_k .
 \tag{QS19}
\]

Minkowski, QS15, QS17, 0≤v_x≤1, and
Σw_xa_x²/(κbA)=bC_3/(κA) yield

\[
 \left(\sum_k\frac{|\mathcal E_k|^2}{p_{N,k}}\right)^{1/2}
 \le \frac{Cb}{v}\exp(Cb^2/v)(1+b^2/v).
 \tag{QS20}
\]

In particular the small denominator p_{N,k} is paid globally by the
weighted kernel identity, not by an unquantified positive density minimum.

### Paying all cutoff and coefficient terms

The original sub-Gaussian bound in QS5 implies
P(|X|>B/2)≤2exp(−B²/8). Conditional expectation is an L²
contraction, and Cauchy–Schwarz with E T⁴≤Cχ² gives

\[
 \|E_0[T(1-\phi(X))\mid Z_N]\|_2
 \le C\sqrt\chi\,e^{-cB^2}.
 \tag{QS21}
\]

The term involving φ' in QS19 is at most
CB^−1exp(−cB²) in the weighted norm, by QS15, boundedness of
\bar v, and the support of φ'. On the support of φ,

\[
 K'_X(k)=\frac{z_k-X}{v(1-X^2/B^2)}K_X(k),\qquad
 \sum_k\frac{K'_X(k)^2}{K_X(k)}
       =\frac{1}{v(1-X^2/B^2)} .
 \tag{QS22}
\]

Thus QS15 pays the replacement of \bar v by one in that term at cost

\[
 \left(\sum_k
 \frac{|E_0[(\bar v-1)\phi(X)K'_X(k)]|^2}{p_{N,k}}\right)^{1/2}
 \le C\epsilon_L/\sqrt v .
 \tag{QS23}
\]

Finally compare E[φ(X)K'_X(k)] with the numerator of R_N.
Let A_0(x)=φ(x)/(1−x²/B²) in the interior and set it to zero at
the endpoints. Conditional variance of Z_N gives

\[
\begin{split}
 &\sum_k\frac{\left|E_0\left[
 \left(A_0(X)-1\right)\frac{z_k-X}{v}K_X(k)\right]\right|^2}
 {p_{N,k}}\\
 &\hspace{20mm}\le
 \frac1v E_0\left[(A_0(X)-1)^2(1-X^2/B^2)\right]
 \le \frac C v\left(B^{-4}+e^{-cB^2}\right).
\end{split}
 \tag{QS24}
\]

For |X|≤B/2 the integrand is bounded by CX⁴/B⁴.
On B/2<|X|≤3B/4 it is bounded uniformly. Beyond 3B/4 it
is 1−X²/B², also bounded; at |X|=B it is zero. The fourth
moment of X is uniformly bounded by QS5. This proves QS24 without
using the singular uncut binomial score at the endpoints.

Combining QS19–QS24 proves QS10 and Theorem QS-A.

## 3. A range with vanishing endogenous sampling noise

**Corollary QS-B.** Suppose v=B²/N≤v_+ and

\[
             N=o(B^4),\qquad L\longrightarrow\infty .
 \tag{QS25}
\]

Then ‖Q_N−R_N(Z_N)‖₂→0 along all real scales.

Indeed vB²=B⁴/N→∞. QS3 gives ε_L/√v≤C/(B√v)→0
and b/v=(bB²)/(vB²)→0. Also b²/v→0 and
(B²√v)^−1→0. The exponentially small terms remain negligible:
v^−1/2=√N/B=o(B), while χ is polynomially bounded.

For example,

\[
 N(L)=\left\lceil B_L^2\log(2+L)\right\rceil
 \tag{QS26}
\]

has v→0, N=o(B⁴), and N=O(L^{5/3}log L)=o(L³).
It is still the original repeated-spin sampler. This statement compares
two quantities at the same finite L and N. It gives no convergence to
an unsmoothed density score, no density for an original spin tangent,
and no bounded limiting Fisher information as v tends to zero.

## 4. The finite approximation is determined by two adjacent count laws

Let p_{N+1,k} be the success-count law for N+1 independent locations
with the same profile, source normalization b, and hence the same B.
The elementary binomial identity

\[
 \frac{1+x/B}{2}K^{(N)}_x(k)
 =\frac{k+1}{N+1}K^{(N+1)}_x(k+1)
 \tag{QS27}
\]

implies, wherever p_{N,k}>0,

\[
 E_0\left[\frac{1+X/B}{2}\,\middle|\,Z_N=z_k\right]
 =\frac{k+1}{N+1}\frac{p_{N+1,k+1}}{p_{N,k}},
\]
\[
 \boxed{\quad
 R_N(z_k)=\frac2B\left[
 k-\frac{N(k+1)}{N+1}\frac{p_{N+1,k+1}}{p_{N,k}}
 \right].
 \quad}
 \tag{QS28}
\]

The adjacent laws use different physical grids for their displayed Z's;
QS27–QS28 use their integer success indices, so no grid identification
is being suppressed. This is a law-level identity. It does not assert
that the two unknown probability arrays can be estimated from one
sample record at no cost.

## 5. Local kernel convergence at native query density

For the rest of §§5–8 assume

\[
 L_j\to\infty,\quad v_j=B_j^2/N_j\to v_0\in(0,\infty),
 \qquad X_j\Rightarrow X_\infty .
 \tag{QS29}
\]

The following proof identifies the finite posterior without assuming
convergence of conditional expectations from weak convergence alone.

At a lattice point z_k, Fourier inversion of QS7 gives

\[
 \frac{K_x(k)}{\delta}
 =\frac1{2\pi}\int_{-\pi/\delta}^{\pi/\delta}
 e^{-itz_k}
 \left[\cos(Bt/N)+i(x/B)\sin(Bt/N)\right]^N dt .
 \tag{QS30}
\]

On this integration interval |Bt/N|≤π/2. When |x|≤B/2,

\[
 \left|\cos(Bt/N)+i(x/B)\sin(Bt/N)\right|^N
 \le \exp(-cv t^2).
 \tag{QS31}
\]

This follows by squaring the modulus, using 1−x²/B²≥3/4,
sin²u≥4u²/π² for |u|≤π/2, and 1−y≤e^−y.
For every fixed R, the bracket to the power N converges uniformly
for |x|≤R and bounded t to exp(ixt−v_0t²/2):
expand the elementary logarithm at Bt/N=v_jt/B_j.
The uniform Gaussian majorant QS31 therefore proves

\[
 \sup_{|x|\le R}\sup_{k}
 \left|\frac{K_x(k)}{\delta}-\gamma_{v_0}(z_k-x)\right|
 \longrightarrow0 ,
 \quad
 \gamma_v(u)=\frac{e^{-u^2/(2v)}}{\sqrt{2\pi v}}.
 \tag{QS32}
\]

It also gives K_x(k)/δ≤C for all |x|≤B/2. Outside that
range the trivial bound 1/δ≤CB, combined with the uniform
sub-Gaussian tail of X, has vanishing expectation even with any
fixed polynomial weight in X. First truncate |X|≤R, then take
j→∞ and finally R→∞. Weak convergence in QS29 and uniform
equicontinuity of the Gaussian kernels give, uniformly on each
fixed compact set of grid points,

\[
 \frac{p_{N_j,k}}{\delta_j}\longrightarrow
 p_\infty(z_k):=E\gamma_{v_0}(z_k-X_\infty),
\]
\[
 \frac{E[X_jK_{X_j}(k)]}{\delta_j}\longrightarrow
 E[X_\infty\gamma_{v_0}(z_k-X_\infty)] .
 \tag{QS33}
\]

For the term with |X|>B/2, the needed estimate is
CB E[(1+|X|)1_{|X|>B/2}]→0; it is a direct consequence of
QS5. Thus no binomial endpoint mass was silently omitted.

The function p_\infty is positive and smooth. On a compact interval,
Chebyshev and E X_\infty²=1 give the explicit lower bound

\[
 p_\infty(z)\ge
 \frac{3}{4\sqrt{2\pi v_0}}
 \exp\left(-\frac{(|z|+2)^2}{2v_0}\right).
 \tag{QS34}
\]

The unit variance here follows from uniform sub-Gaussian integrability.
Dividing QS33 is now legitimate. It proves local uniform convergence
of the grid function R_N to

\[
 s_\infty(z):=-p_\infty'(z)/p_\infty(z)
 =v_0^{-1}\left[z-
 \frac{E[X_\infty\gamma_{v_0}(z-X_\infty)]}{p_\infty(z)}\right].
 \tag{QS35}
\]

## 6. Global quadratic convergence and exact limiting Fisher information

Conditional Hoeffding applied to the sampled Bernoulli variables gives

\[
 E[e^{t(Z_N-X)}\mid X]\le e^{vt^2/2},\qquad
 E e^{tZ_N}\le e^{(1+v)t^2/2}.
 \tag{QS36}
\]

In particular, for each fixed r≥1 and v in a compact positive range,

\[
 E|R_N(Z_N)|^r\le v^{-r}E|Z_N-X|^r\le C_r,
 \quad
 E[R_N(Z_N)^2 1_{\{|Z_N|>R\}}]\le Ce^{-cR^2}.
 \tag{QS37}
\]

The second claim follows from the fourth-moment bound, Cauchy–Schwarz,
and the sub-Gaussian tail of Z_N. This tail estimate is what is needed
in addition to the compact convergence in QS35.

For completeness the limiting score has a linear growth bound

\[
                    |s_\infty(z)|\le C(1+|z|).
 \tag{QS38}
\]

Indeed the posterior probability that |X_\infty|>r, given z under
its Gaussian convolution, is at most
C exp(C(1+z²)−r²/2), by QS34, the bounded Gaussian kernel,
and the inherited sub-Gaussian tail. Integrating the minimum of
this bound and one over r≥0 gives a posterior first absolute
moment bounded by C(1+|z|). QS35 proves QS38.

QS35–QS38 and truncation of |Z_N| at a fixed R now imply

\[
 \|R_{N_j}(Z_{N_j})-s_\infty(Z_{N_j})\|_2\longrightarrow0 .
 \tag{QS39}
\]

The original RQ08 sampling limit can be used here; it also follows
directly from QS36 and the conditional characteristic function in
QS30 that

\[
 (X_j,Z_{N_j})\Rightarrow
 (X_\infty,Z_\infty),\qquad
 Z_\infty=X_\infty+\sqrt{v_0}\,G,
 \quad G\ \hbox{independent of }X_\infty .
 \tag{QS40}
\]

The same exponential bounds give every fixed polynomial moment of
(X_j,Z_{N_j}). Combining Theorem QS-A with QS39 proves the promised
strong upgrade of LE43:

**Theorem QS-C.**

\[
 \boxed{\quad
 \|Q_{N_j}-s_\infty(Z_{N_j})\|_2\longrightarrow0,\qquad
 (Z_{N_j},Q_{N_j})\Rightarrow
 (Z_\infty,s_\infty(Z_\infty)).
 \quad}
 \tag{QS41}
\]
\[
 \boxed{\quad
 E Q_{N_j}^2\longrightarrow I(p_\infty)
 :=\int \frac{p_\infty'(z)^2}{p_\infty(z)}\,dz,
 \qquad \frac1{1+v_0}\le I(p_\infty)\le\frac1{v_0}.
 \quad}
 \tag{QS42}
\]

The joint convergence has convergence of second moments and therefore
also quadratic Wasserstein convergence on R². No claim of all moments
of Q_N is made from the L² estimate. The upper Fisher bound follows
from the conditional Gaussian score; the lower bound follows from
E[s_\infty(Z_\infty)Z_\infty]=1 and E Z_\infty²=1+v_0.
Gaussian kernel integration by parts is justified by truncation and
the just-proved growth and sub-Gaussian bounds.

Every joint limit now has Q_\infty=s_\infty(Z_\infty) almost surely.
The weaker conclusion E[Q_\infty|Z_\infty]=s_\infty(Z_\infty)
from LE09 no longer leaves an additional conditional fluctuation
for this particular scalar record at native query density.

## 7. A same-scale formulation without assuming a spin limit

Let p_{L,v}^G be the density of X_L+√v G in an auxiliary comparison
experiment, and s_{L,v}^G=−∂log p_{L,v}^G. The actual record remains
Z_N from QS6. If v_L=B_L²/N_L stays in [v_-,v_+], then

\[
          \|Q_{N_L}-s_{L,v_L}^G(Z_{N_L})\|_2\longrightarrow0.
 \tag{QS43}
\]

Here the comparison Gaussian is only used to define a deterministic
function on the real line. To prove QS43 without any assumption of
full-sequence spin convergence, argue by contradiction. Uniform
sub-Gaussian bounds make every sequence of X_L laws precompact;
a subsequence also makes v_L converge in its compact range.
Along that subsequence the preceding kernel proof applies. Gaussian
convolution itself gives local uniform convergence of s_{L,v_L}^G
to s_\infty, and the proof of QS38 gives a uniform linear growth
bound for all these comparison scores. QS36 pays the tails, so
QS41 yields the contradiction. This proves the asserted all-real
approximation. It is not an assertion that the functions s_{L,v_L}^G
converge to one fixed function.

## 8. What this says about Gaussian and non-Gaussian tangents

For a fixed limit v_0>0 define the finite observed excess

\[
 \mathcal F_L=E Q_{N_L}^2-
       \frac{1}{1+v_L-N_L^{-1}}\ \ge0 .
 \tag{QS44}
\]

Nonnegativity is exact by QS9 and Cauchy–Schwarz. Along a spin-law
subsequence its limit, by QS42, is

\[
             I(p_\infty)-(1+v_0)^{-1}.
 \tag{QS45}
\]

It vanishes if and only if X_\infty is a centered unit Gaussian.
Indeed equality in the Fisher lower bound forces
s_\infty(z)=z/(1+v_0) for p_\infty-almost every z. Positivity and
smoothness of p_\infty solve the resulting differential equation,
so p_\infty is the corresponding Gaussian density. Dividing its
characteristic function by exp(−v_0t²/2) identifies X_\infty
as the unit Gaussian. The converse is direct.

For the nonnegative sources in §1, the existing scalar Lee–Yang
product provides another equivalent marker. If
\(\Delta_4(L)=3-E X_L^4\), then

\[
 \Delta_4(L)=12\sum_j\lambda_j(L)^2,\qquad
 \sum_j\lambda_j(L)=\tfrac12
 \tag{QS46}
\]

at each finite L, and Gaussian mass at zero is allowed in limiting
root measures. Consequently, for any sequence with v_L→v_0>0,

\[
 \boxed{\quad
 \Delta_4(L)\to0
 \quad\Longleftrightarrow\quad
 X_L\Rightarrow\mathcal N(0,1)
 \quad\Longleftrightarrow\quad
 \mathcal F_L\to0 .
 \quad}
 \tag{QS47}
\]

For the first implication, Δ_4→0 gives max λ_j→0.
In log Eexp(zX)=Σlog(1+λ_jz²), on every fixed disk the error
from z²Σλ_j=z²/2 is bounded by C_zΣλ_j² once the largest
root coordinate is small. The converse follows from uniform
moment integrability. For the last equivalence, apply QS41–QS45
to every possible subsequential spin law, using precompactness.

This is a criterion for detecting degeneration in a given sequence.
It supplies neither a positive lower bound for \(\mathcal F_L\) nor
one for Δ_4. The scalar convolution map is injective, so a unique
limiting record law at fixed v_0 would select a unique scalar spin
law; that uniqueness has not been proved.

## 9. Boundaries and discarded continuations

1. Dividing by 1−X²/B² without a cutoff is not justified. At X=±B
   the binomial parameter is degenerate, and its usual parameter
   score formula is singular. QS16–QS24 keep this mass and pay it
   in the original state.

2. Weak convergence of (X_L,Z_L) does not in general imply strong
   convergence of their conditional expectations. The local kernel
   calculation and global tail estimates in §§5–6 are essential.

3. Adding uniform cell jitter creates a piecewise constant density,
   whose classical Fisher information is not supplied by its
   within-cell derivative. That initially considered route is
   discarded. No classical Fisher information is assigned to a
   raw lattice pmf in this note.

4. The full location record can retain information which its signed
   sum loses. QS10 and QS41 apply to the stated scalar conditional
   projection, not every admissible observation policy.

5. QS25 allows a vanishing endogenous noise level, but QS29–QS47
   identify limiting density scores only when v tends to a positive
   finite number. An unsmoothed score theorem would need new input.

6. The Gaussian profile extension uses its own source variance.
   It does not identify the reference normalization b with a fixed
   power of L, or with the Gaussian normalization exactly.

7. No physical dilation derivative or entropy monotonicity follows
   from score identification. The conditional dilation covariance
   isolated by unit 3.3.2 remains a separate, potentially cumulative
   quantity. The original full field, all mixed moments, OS,
   clustering, Euclidean, and Möbius requirements remain unpaid.

## 10. Sources, credit, and actual reading scope

The root author fully read the following three peer main texts at
commit 1b13e762a9e22e6ad3301324844fcd07a5fa73c1, before writing
this proof. Their hypotheses were screened separately; no theorem
was adopted just from a filename or a summary.

- Unit 3.3.2,
  [dlr-score-smoothed-projection.md](https://github.com/TheorySwampland/ising-model/blob/1b13e762a9e22e6ad3301324844fcd07a5fa73c1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/dlr-score-smoothed-projection.md),
  blob 6b1f10341aab768dc1a23f2adf4c945b11691f6e. Sections 3–5
  already prove the weighted Cauchy method and the shifted Gaussian
  derivative estimate for strong DLR projection under externally
  added Gaussian noise. That method prompted QS11–QS24. The
  binomial identity and endpoint treatment are proved here.
  Its sharper N^−1 local covariance estimate is not imported.

- Unit 3.3.2,
  [gaussian-law-flow-entropy-and-score.md](https://github.com/TheorySwampland/ising-model/blob/1b13e762a9e22e6ad3301324844fcd07a5fa73c1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/gaussian-law-flow-entropy-and-score.md),
  blob 543f20d59f014c964fbc96ef9c2c4fbc8fdf90af. Its entire
  §§1–9 were read. Its Gaussian-noise score, fourth-defect detection,
  and signed conditional-covariance boundary are antecedents, not
  results being renamed as new here. Its additional native
  fourth-defect lower bound and even-local estimate are not inputs
  to QS10 or QS41.

- Unit 3.3.3,
  [sparse-trial-score-stability.md](https://github.com/TheorySwampland/ising-model/blob/1b13e762a9e22e6ad3301324844fcd07a5fa73c1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/sparse-trial-score-stability.md),
  blob 63eddbf7ec08ed1451aa5e607aafa7ba8ad37973. Its complete
  text concerns a planar Bernoulli mask and a linear/cubic
  variational optimum, with a separate limiting residual premise.
  It is screened as a distinct score problem; no assertion from
  it is used here and its cited ancillary proofs were not read
  for this branch.

Own antecedents are LE09, especially LE5–LE9 and LE26–LE43 and
its complete formal review; RQ08's original sampling construction;
CR08's translated source envelope; SC09's Gaussian variance comparison;
and MR07/QZ09's scalar Lee–Yang product. Their existing publication
and review identifiers are retained in the batch source ledger.
QS5 uses only the exact conditional identity, the parity exponential
bound, native comparisons, and the already reviewed weaker
self-averaging proof; all kernel and limiting-score steps are
included above.

For a primary external check of the elementary binomial parameter
score and Fisher formula, the author read the formula in §7.5 of Charles J. Geyer's
[Stat 5421 likelihood notes](https://www.stat.umn.edu/geyer/5421/notes/likelihood.html)
(web text around lines 381–392, retrieved 2026-10-09). Its
I_N(p)=N/[p(1−p)] agrees, under p=(1+x/B)/2, with QS22.
No asymptotic likelihood theorem from those notes is invoked.
The Fourier local limit is proved directly in QS30–QS33.

