# Pointwise dilation response and finite-query separation in the original critical state

Unit **Ising 3.3.8**, batch 09. Author: **scale09**.
Date: 2026-10-09 UTC. Status: complete analytic author draft; a complete
nonauthor review is required before treating this as a reviewed result.

The original critical state has a uniformly positive Gaussian dilation
speed at every sufficiently large real scale, uniformly in a fixed real
center. This improves PR08's positive integrated response to a pointwise
estimate. The same argument gives the correct quadratic loss of normalized
overlap at every small scale ratio. Genuine magnetic source experiments
then have two-sided relative-entropy, Hellinger, and total-variation bounds,
including after optimal matching of their magnetic amplitudes. A fixed
finite record of actual spin queries preserves these bounds at arbitrarily
small scale separations, once its query count is a sufficiently large
constant multiple of the native query scale.

These estimates do not prove the signed cancellation that fixes a pure-power
amplitude. Section 7 checks the new spectral hypotheses against the already
proved oscillatory comparison covariance. That comparison continues to pass
them. The prescribed Ising problem remains unproved and unrefuted.

## 1. The original state and the adopted input

Let \(\mu_0=\mu_{\beta_c}^{\mathrm f}\) be exactly the infinite critical
free nearest-neighbor Ising state in the problem, with unit couplings and
zero field. Write
\[
 G(z)=E_0\sigma_0\sigma_z,\qquad
 H(L)=\sum_zG(z)e^{-|z|^2/(2L^2)},\qquad D=L\partial_L.
 \tag{SC1}
\]
The already reviewed original-state bound PR6 is
\[
 1\le H(bL)/H(L)\le C_H b^2,
 \qquad L\ge2,\quad b\ge1.
 \tag{SC2}
\]
The constant is independent of both real scales. It is not one and must
not be differentiated away. Its proof in
[PR08](physical-response-batch-08.md), Section 2, uses the small-domain
Fourier monotonicity in Aizenman--Duminil-Copin and keeps the Fourier volume
and additive Gaussian integral. The proof and the complete
[PR review](../msg/review-physical-response-batch-08.md) were read.
The Gaussian scale conversion and critical free-state passage are used
with exactly that repaired argument, not the printed prefactor in the
primary equation (5.35).

The other adopted two-point input is the positive torus spectral measure
and the Poisson calculation in [TP05](two-point-scale-response-batch-05.md),
TP3--TP28. Those derivations and the full
[TP review](../msg/review-two-point-scale-response-batch-05.md) were read.
They require only the original facts
\(G(0)=1\), \(G\ge0\), translation invariance and positive definiteness.
No density of the critical spectral measure is assumed.

For a real center \(c\in\mathbb R^3\), define
\[
 S_{L,c}=\sum_x e^{-|x-c|^2/L^2}\sigma_x,\qquad
 A_c(L)^2=E_0S_{L,c}^2,\qquad
 Y_{L,c}=S_{L,c}/A_c(L),
\]
\[
 k_c(t)=\partial_t\log A_c(e^t),\quad
 Z_{L,c}=DY_{L,c},\quad
 s_c(t)=E_0Z_{e^t,c}^2.
 \tag{SC3}
\]
All derivatives in this manuscript keep \(c\) fixed. The constants are
uniform over its value. There is no assertion here about differentiating
an arbitrary moving-center path \(c=c(t)\). The auxiliary normalizer
\(A_c\) does not replace the fixed reference in the problem.

## 2. An original spectral-radius estimate at every scale

Let \(\mu\) be the positive mass-one measure on \([ -\pi,\pi)^3\) with
\(G(z)=\int e^{ip\cdot z}\mu(dp)\), and let \(\mu^\#\) be its periodic
extension. Define
\[
 \mathcal Z(L)=\int_{\mathbb R^3}e^{-L^2|p|^2/2}\mu^\#(dp),\qquad
 d\zeta_L=\mathcal Z(L)^{-1}e^{-L^2|p|^2/2}\mu^\#(dp),
\]
\[
 R_L(p)=L^2|p|^2/2.
 \tag{SC4}
\]
The letter \(R_L\) in SC4 is a dimensionless spectral radius, not an
observation width. Every periodic alias is retained. Poisson summation gives
\[
 H(L)=(2\pi)^{3/2}L^3\mathcal Z(L).
 \tag{SC5}
\]
Combining SC2 and SC5 yields the useful new form of the scale input:
\[
 \boxed{
 b^{-3}\le E_{\zeta_L}e^{-(b^2-1)R_L}
     =\frac{\mathcal Z(bL)}{\mathcal Z(L)}
     \le C_Hb^{-1},\qquad L\ge2, b\ge1.}
 \tag{SC6}
\]
The lower bound comes from entrywise positivity in position space. The
upper bound uses the sliding-scale input. Neither alone will provide the
nonconcentration argument below.

For clarity, the following inherited moment budget is reproduced. The
spatial probability proportional to \(G(z)e^{-|z|^2/(2L^2)}\) has radius
\(T_L=|z|^2/(2L^2)\). Differentiating SC5 in its two positive
representations gives
\[
 E T_L+E_{\zeta_L}R_L=\tfrac32.
\]
In particular \(E_{\zeta_L}R_L\le3/2\). For \(0\le q<1\),
\[
 E_{\zeta_L}e^{qR_L}
 =(1-q)^{-3/2}\frac{H(\sqrt{1-q}\,L)}{H(L)}
 \le(1-q)^{-3/2}.
 \tag{SC7}
\]
This uses only termwise monotonicity of \(H\), valid at all positive
scales, including a smaller argument below two. Thus every fixed moment
of \(R_L\) is bounded uniformly. Compact positive scale intervals justify
the differentiations under the Gaussian integral.

### 2.1 Small-ball mass has two distinct polynomial bounds

For every \(0<r\le1\) and \(L\ge2\),
\[
 \boxed{
 \frac12(r/3)^{3/2}
 \le\zeta_L(R_L\le r)
 \le e C_H\sqrt r.}
 \tag{SC8}
\]
For the upper bound choose \(b=\sqrt{1+r^{-1}}\) in SC6. On the
event \(R_L\le r\), its exponential is at least \(e^{-1}\).
This proves the right-hand side, including any atom at the endpoint.

For the lower bound put \(b=\sqrt{3/r}\). Under \(\zeta_{bL}\),
SC7 and Markov give \(\zeta_{bL}(R_{bL}\le3)\ge1/2\). The event is
exactly \(\{R_L\le r\}\). Changing measure back to \(\zeta_L\) gives
\[
 \zeta_L(R_L\le r)
 =\frac{\mathcal Z(bL)}{\mathcal Z(L)}
   E_{\zeta_{bL}}\!\left[
       e^{(b^2-1)R_L}\mathbf1_{\{R_{bL}\le3\}}\right]
 \ge\tfrac12b^{-3}.
\]
Only larger physical scales occur in this argument, so its uniform
large-scale input is used inside its valid range.

Choose once and for all \(0<\delta\le1\) so small that
\(eC_H\sqrt\delta\le1/4\). SC8 gives
\[
 \zeta_L(R_L\ge\delta)\ge\tfrac34,
 \qquad
 \zeta_L(R_L\le\delta/2)
       \ge\tfrac12(\delta/6)^{3/2}.
\]
Two independent copies of \(R_L\) therefore give
\[
 \boxed{
 0<v_*:=\frac38(\delta/6)^{3/2}(\delta/2)^2
 \le\operatorname{Var}_{\zeta_L}R_L\le V_*<\infty,
 \qquad L\ge2.}
 \tag{SC9}
\]
Indeed \(\operatorname{Var}R=\tfrac12E(R-R')^2\); its two disjoint
orientations with one copy in each displayed set give the stated lower
bound. The upper bound follows from SC7. This is a bound on the actual
critical covariance spectrum, not a postulated continuum spectral law.

## 3. Fixed real center, with all needed alias derivatives paid

Write
\[
 H_\xi(L)=\sum_zG(z)e^{-|z|^2/(2L^2)}e^{i\xi\cdot z}.
\]
The spectral representation of this Gaussian-weighted covariance gives
\(0\le H_\xi(L)\le H(L)\). Square completion and center Poisson summation
now give, for every real \(c\),
\[
 A_c(L)^2=(\pi/2)^{3/2}L^3H(L)[1+r_c(L)],
\]
\[
 r_c(L)=\sum_{n\ne0}
 e^{-\pi^2L^2|n|^2/2}e^{-2\pi i n\cdot c}
                  \frac{H_{\pi n}(L)}{H(L)}.
 \tag{SC10}
\]
Conjugate modes make this expression real. It need not be nonnegative
at nonintegral \(c\). Its absolute value, and not a false sign claim,
will be used.

For every fixed integer \(j\ge0\),
\[
 |D^jr_c(L)|\le C_j e^{-c_1L^2},\qquad
 |D^j a_c(L)|\le C_j e^{-c_1L^2},\quad
 a_c(L)=\log[1+r_c(L)],\quad L\ge2,
 \tag{SC11}
\]
uniformly in the center. Here \(c_1>0\) can be decreased once to cover
all fixed orders, while \(C_j\) depends on the order. To check this
without differentiating an unproved value error, each physical derivative
of \(H_\xi\) is a polynomial in \(T_L\) times the Gaussian; TP's
spatial analogue of SC7 bounds its absolute sum by \(C_jH(L)\),
uniformly in \(\xi\). Reciprocal differentiation then bounds the jets
of \(H_\xi/H\). Derivatives of the displayed theta factor cost fixed
polynomials in \(L^2|n|^2\), absorbed by its exponential. Finally
\(|r_c(L)|\le\sum_{n\ne0}e^{-\pi^2L^2|n|^2/2}<1/2\) for \(L\ge2\),
so logarithmic differentiation is safe.

For two widths let
\[
 B^2=(L^2+M^2)/2,\qquad
 U^2=L^2M^2/(L^2+M^2),\qquad
 \eta_0=M^2/(L^2+M^2).
\]
The corresponding same-center covariance is exactly
\[
 E_0S_{L,c}S_{M,c}
 =\pi^{3/2}U^3\sum_{n\in\mathbb Z^3}
      e^{-\pi^2U^2|n|^2}e^{-2\pi i n\cdot c}
      H_{2\pi\eta_0 n}(B).
 \tag{SC12}
\]
This is TP25 with the center phase kept. In particular, defining
\[
 \rho_c(L,M)=E_0Y_{L,c}Y_{M,c},\qquad
 K(L,M)=\frac{\mathcal Z(\sqrt{(L^2+M^2)/2})}
                   {\sqrt{\mathcal Z(L)\mathcal Z(M)}},
\]
one has
\[
 \rho_c(L,M)=K(L,M)[1+E_c(L,M)],\qquad
 |E_c(L,M)|\le C e^{-c_2\min(L,M)^2}.
 \tag{SC13}
\]
The value estimate is uniform over all width ratios. Every fixed mixed
logarithmic derivative has the same form on a fixed ratio interval,
uniformly in \(c\). This follows by differentiating SC12: the derivatives
of \(\eta_0\) cost displacement moments at width \(B\), bounded as
in SC11, and \(U\) is comparable to \(\min(L,M)\) on that interval.
All polynomial factors are absorbed by the nonzero theta modes. The
denominators use SC11. No derivative estimate at unbounded width ratios
is asserted or needed.

For an exact interpretation of \(K\), use the unit vector
\[
 q_L(p)=\mathcal Z(L)^{-1/2}e^{-L^2|p|^2/4}
       \quad\hbox{in }L^2(\mu^\#).
\]
Then \(K(L,M)=\langle q_L,q_M\rangle\), and
\[
 Dq_L=(E_{\zeta_L}R_L-R_L)q_L,
 \qquad \|Dq_L\|_2^2=\operatorname{Var}_{\zeta_L}R_L.
 \tag{SC14}
\]
At equal widths both normalized kernels in SC13 equal one, and their
first partial derivatives vanish. Differentiating their logarithms once
in each scale, using the actual mixed derivative estimate in SC13, yields
\[
 \boxed{
 s_c(\log L)=\operatorname{Var}_{\zeta_L}R_L+O(e^{-c_2L^2}),}
 \tag{SC15}
\]
with an error uniform in \(c\). It is consistent with TP18--TP19 and
PR13, with all their center derivatives retained.

There are also uniform bounds
\[
 \|DY_{L,c}\|_2+\|D^2Y_{L,c}\|_2\le C,\qquad L\ge2.
 \tag{SC16}
\]
For detail, SC7, SC10--SC11 and differentiation of the actual variance
bound \(k_c\) and its first derivative. The coefficients of each source
in SC16 are consequently dominated by
\(C A_c(L)^{-1}e^{-|x-c|^2/(2L^2)}\). Its covariance norm is at most
\(C A_c(\sqrt2L)/A_c(L)\), uniformly bounded by SC2 and SC10. Since
\(G\ge0\), coefficientwise absolute domination is legitimate. All
source sums and their derivatives converge uniformly on compact positive
scale intervals; the Hilbert derivatives are therefore actual derivatives.

SC9 and SC15 prove the central new estimate: there are \(L_0<\infty\)
and \(s_*,s^*>0\) such that
\[
 \boxed{s_*\le s_c(\log L)\le s^*,
       \qquad L\ge L_0,\quad c\in\mathbb R^3.}
 \tag{SC17}
\]
No subsequence, regular-scale subset, or fixed integer mesh is present.
This is a pointwise physical dilation estimate. Its lower constant is not
an identified critical exponent.

## 4. The full small-ratio overlap estimate

There are constants \(0<c_0\le C_0<\infty\), after enlarging \(L_0\),
such that for every \(L,M\ge L_0\) and fixed real \(c\),
\[
 \boxed{
 c_0\min\{|\log(M/L)|^2,1\}
 \le1-\rho_c(L,M)
 \le C_0\min\{|\log(M/L)|^2,1\}.}
 \tag{SC18}
\]
The estimate includes arbitrarily close real widths. An additive alias
bound by itself would not suffice in that regime.

Here is the separate payment of the two regimes. By SC7 and SC14,
\(\|D^2q_L\|_2\le C\); for example, differentiating SC14 leaves a
quadratic polynomial in \(R_L\) with uniformly bounded coefficients and
moments. Taylor's formula in the Hilbert space and SC9 give, for some
fixed \(h_0>0\),
\[
 \|q_{e^hL}-q_L\|_2\ge\tfrac12\sqrt{v_*}\,h,
 \qquad 0\le h\le h_0.
\]
Thus \(1-K(L,e^hL)\ge v_*h^2/8\) there.

The ideal overlap is nonincreasing in its larger endpoint. Indeed
\(F(u)=\log\mathcal Z(\sqrt u)\) is convex: its second derivative is
the variance of \(|p|^2/2\) under the corresponding positive Gaussian
tilt. For \(u\ge x>0\),
\[
 \partial_u\log K(\sqrt x,\sqrt u)
 =\tfrac12F'((x+u)/2)-\tfrac12F'(u)\le0.
 \tag{SC19}
\]
Consequently the ideal overlap loses a fixed positive amount once
\(h\ge h_0\), uniformly in the starting scale.

For the actual kernel and sufficiently small \(h\), apply Hilbert Taylor
directly to \(Y_{e^t,c}\), using SC16--SC17. There is a common
\(0<h_1\le h_0\) such that
\(1-\rho_c(L,e^hL)\ge s_*h^2/8\) for \(0\le h\le h_1\).
This step uses the derivative error already paid in SC15; it does not
subtract a fixed error from a quantity of order \(h^2\).
For \(h\ge h_1\), SC19 bounds the ideal overlap by its value at
\(h_1\); the uniform value error in SC13 is absorbed by choosing
\(L_0\) large once. This proves the lower bound for all ratios.

For the upper bound, integrate \(\|DY\|_2\le C\) for \(h\le1\),
and use \(1-\rho_c\le1\) for larger \(h\). The latter follows from
\(0\le\rho_c\le1\), by original covariance positivity and Cauchy--Schwarz.
Symmetry interchanges the two endpoints when necessary.

For later use put \(\tau=|\log(M/L)|\), \(m=\min(|\theta|,|\eta|)\),
and
\[
 Q=E_0(\theta Y_{L,c}-\eta Y_{M,c})^2
   =\theta^2+\eta^2-2\theta\eta\rho_c(L,M),
\]
\[
 \mathcal R^2=(\theta-\eta)^2+m^2\min(\tau^2,1).
\]
Then SC18 implies, uniformly for all real amplitudes,
\[
 \boxed{c\mathcal R^2\le Q\le C\mathcal R^2.}
 \tag{SC20}
\]
For amplitudes of the same sign, use
\(Q=(\theta-\eta)^2+2|\theta\eta|(1-\rho_c)\), write the larger
absolute amplitude as \(m+|\theta-\eta|\), and absorb the cross term
by the two displayed squares. For opposite signs, \(Q\) lies between
\(\theta^2+\eta^2\) and \((|\theta|+|\eta|)^2\), while the latter
is exactly \((\theta-\eta)^2\). This also covers zero amplitudes.

## 5. Genuine magnetic distance, including its total-variation order

Let \(a_{L,c}(x)=e^{-|x-c|^2/L^2}/A_c(L)\), and define the actual laws
\[
 d\mu_{L,c,\theta}
 =e^{\theta Y_{L,c}-p_{L,c}(\theta)}d\mu_0.
 \tag{SC21}
\]
For \(|\theta|,|\eta|\le A_0<\infty\), with \(A_0>0\), there are
positive constants depending on \(A_0\) such that
\[
 \boxed{D(\mu_{L,c,\theta}\Vert\mu_{M,c,\eta})\asymp_{A_0}Q,
 \quad D(\mu_{M,c,\eta}\Vert\mu_{L,c,\theta})\asymp_{A_0}Q,}
\]
\[
 \boxed{h(\mu_{L,c,\theta},\mu_{M,c,\eta})^2\asymp_{A_0}Q,
 \quad \|\mu_{L,c,\theta}-\mu_{M,c,\eta}\|_{\rm TV}
               \asymp_{A_0}\sqrt Q.}
 \tag{SC22}
\]
Here \(h(P,Q)^2=1-\int\sqrt{dP\,dQ}\), and TV is supremum over
events. All constants are uniform in \(L,M\ge L_0\) and \(c\).
The dependence on a bounded magnetic range is essential for these constants.

### 5.1 The signed source difference has a matched positive envelope

For \(v=\theta a_{L,c}-\eta a_{M,c}\), write
\(\|v\|_G^2=\sum_{x,y}v_xG(x-y)v_y\). Then
\[
 \boxed{\||v|\|_G^2\le C Q.}
 \tag{SC23}
\]
If the amplitudes have opposite signs, the coefficients of \(v\) all
have one sign, so this is equality. If they have the same sign, decompose
the difference using the smaller absolute amplitude. For \(\tau\le1\),
the positive coefficient envelope of \(Da_{e^t,c}\) has uniformly bounded
\(G\)-norm by the proof of SC16. Minkowski in that covariance Hilbert
space therefore gives
\[
 \||v|\|_G\le |\theta-\eta|+C m\tau.
\]
For \(\tau\ge1\), use \(\||v|\|_G\le|\theta|+|\eta|\).
SC20 pays both bounds. There is no false upper Loewner comparison inferred
from entrywise correlation bounds.

The adopted DSS arbitrary-real-field inequality gives, for every real
summable source \(b\),
\[
 0\le\operatorname{Cov}_{\mu_b}(\sigma_x,\sigma_y)\le G(x-y),
 \qquad
 \operatorname{Var}_{\mu_b}S(v)\le\||v|\|_G^2.
 \tag{SC24}
\]
For completeness, pass its finite free-box version first for finite sources
to the prescribed free limit, using convergence of all finite cylinder
expectations and the bounded tilt. The zero-field finite covariance is at
most \(G\) by GKS. Then truncate an \(\ell^1\) source: its spin sum
converges uniformly, and so do its bounded source densities at every fixed
truncation limit. This gives SC24 specifically for SC21's genuine tilts.
The lower entrywise bound is FKG. Absolute values precede the upper sum.

Integrating the scalar Hessian along a signed source ray yields
\(E_0e^{uS(v)}\le\exp[u^2\||v|\|_G^2/2]\). In particular, if
\(W=\theta Y_{L,c}-\eta Y_{M,c}\), SC23 and a Gaussian-tail integral give
\[
 E_0W^4\le16\||v|\|_G^4\le C_4 Q^2,
 \qquad E_0|W|\ge a_0\sqrt Q,\quad a_0=C_4^{-1/2}>0.
 \tag{SC25}
\]
The last inequality is Hölder applied to \(E W^2\). Using a tail bound
here avoids inferring fourth-moment coefficient domination from a moment-
generating-function bound with a possibly larger variance proxy.

### 5.2 Entropy and Hellinger follow from the segment Hessian

Set \(h=\theta Y_{L,c}\), \(k=\eta Y_{M,c}\), viewed as odd random
source sums, and let \(b_u=(1-u)k+uh\). Its positive coefficient envelope
has zero-field variance at most \(A_0^2\), so its partition function is
at most \(e^{A_0^2/2}\). The spin-flip independent-copy proof PR17 gives
\[
 e^{-A_0^2}Q
 \le\operatorname{Var}_{\mu_{b_u}}W\le C Q,
 \qquad 0\le u\le1.
 \tag{SC26}
\]
The lower bound uses that \(W\) is odd and \(E_0W^2=Q\). Integrating
with the two Taylor weights gives both KL bounds in SC22, with the lower
constant \(e^{-A_0^2}/2\). The exponential-family affinity is the
exponential of the negative midpoint convexity gap. That gap lies between
\(e^{-A_0^2}Q/8\) and \(CQ/8\). Since \(Q\le4A_0^2\), this proves
the two-sided Hellinger statement.

### 5.3 A spin-flip pairing gives the stronger TV lower bound

The following elementary inequality is useful for any two odd bounded
source sums \(h,k\) under a spin-flip invariant base law. Write
\(p_h=\log E_0e^h\), \(p_k=\log E_0e^k\), \(W=h-k\), and
\(U=(h+k)/2\). Then
\[
 \boxed{
 \|\mu_h-\mu_k\|_{\rm TV}
 \ge\tfrac12 e^{-(p_h+p_k)/2}
                 E_0[e^{-|U|}|W|].}
 \tag{SC27}
\]
To verify the constant and the normalizers, set
\(w=W/2\), \(a=(p_h-p_k)/2\). The absolute density difference at a
configuration is
\(2e^{-(p_h+p_k)/2}e^U|\sinh(w-a)|\). At the spin-flipped
configuration it is
\(2e^{-(p_h+p_k)/2}e^{-U}|\sinh(w+a)|\). Average these two
expressions in the formula TV = one half the density's \(L^1\) norm.
Use
\[
 |\sinh(w-a)|+|\sinh(w+a)|
 \ge2|\sinh w|\cosh a\ge2|w|.
\]
This proves SC27. No sign of a connected four-point function is used.

For the present sources, \(p_h,p_k\le A_0^2/2\). Also \(U\) is
subgaussian with proxy \(A_0^2\). Choose a fixed \(M_{A_0}\) so large
that \(P_0(|U|>M_{A_0})^{1/2}\le a_0/2\), uniformly over the source
pair. By Cauchy--Schwarz and SC25,
\[
 E_0[e^{-|U|}|W|]
 \ge e^{-M_{A_0}}
      [E_0|W|-\sqrt Q\,P_0(|U|>M_{A_0})^{1/2}]
 \ge\tfrac12a_0e^{-M_{A_0}}\sqrt Q.
\]
SC27 gives the claimed TV lower bound. Pinsker and the KL upper bound
give its upper bound. Thus the linear \(\sqrt Q\) behavior does not
come from reversing Pinsker or converting a KL lower bound into TV.

For fixed \(\theta\) with \(|\theta|\le A_0\), minimizing over
\(|\eta|\le A_0\) is now explicit at the covariance level:
\[
 \inf_{|\eta|\le A_0}Q
   =\theta^2(1-\rho_c(L,M)^2),
 \quad\hbox{attained at }\eta=\theta\rho_c(L,M).
 \tag{SC28}
\]
Since \(0\le\rho_c\le1\), SC18 and SC22 imply that the optimized
two oriented KL distances and squared Hellinger distance are comparable
to \(\theta^2\min(\tau^2,1)\), and the optimized TV distance is
comparable to \(|\theta|\min(\tau,1)\). The optimizing amplitudes for
the distances themselves need not equal SC28's covariance optimizer;
the uniform bounds and that admissible choice suffice. These statements
compare actual source experiments on one original configuration space.

## 6. A fixed finite query record preserves arbitrarily small separations

Fix \(b>1\), \(R\ge L_0\), a known fixed center \(c\), and
\(s_0>3/2\). Let
\[
 w(u)=(1+|u|^2)^{-s_0},\quad
 W_{R,c}=\sum_xw((x-c)/R),\quad
 \pi_{R,c}(x)=w((x-c)/R)/W_{R,c}.
\]
Draw \(N\ge1\) independent locations with this probability, independent
of the entire original spin configuration, and observe
\[
 \mathcal U=((J_i,\sigma_{J_i}))_{i=1}^N.
 \tag{SC29}
\]
One record is fixed for all \(L\in[R,bR]\) and all magnetic amplitudes.
Repeated locations return the same original spin and may be cached.
The location distribution is independent of the unknown scale and amplitude.
Its support is noncompact; the theorem bounds the number of queries, not
the maximum query radius. Every probability below includes the independent
location randomness.

The basic sampler and conditional-unbiased entropy lemma are the reviewed
RQ08 construction, not new sampling mechanisms. The full
[RQ proof](random-query-reconstruction-batch-08.md) and complete
[RQ review](../msg/review-random-query-reconstruction-batch-08.md) were read.
The new step below is to match its loss to the just-proved nonvanishing
source-pair metric at every small scale separation.

On the fixed interval, Gaussian decay, SC11 and the bounded slope give
\[
 \sup_x\frac{|a_{L,c}(x)|+|Da_{L,c}(x)|}{w((x-c)/R)}
 \le C_b/A_c(R),\qquad W_{R,c}\asymp R^3,
 \tag{SC30}
\]
uniformly in the real center. The lattice sum comparison follows by covering
space with unit cubes; all shifts of the cubes have the same constants.
For the source difference \(v=\theta a_{L,c}-\eta a_{M,c}\), the two
endpoint decompositions and SC20 yield
\[
 B(v):=\sup_x\frac{|v_x|}{\pi_{R,c}(x)}
 \le C_b\frac{W_{R,c}}{A_c(R)}
                 [|\theta-\eta|+m\tau],
\]
\[
 \boxed{\frac{B(v)^2}{N}\le C_b\varepsilon Q,\qquad
 \varepsilon=\frac{n_*(R)}N,\quad
 n_*(R)=\frac{R^3}{\chi_{\lfloor R\rfloor}}.}
 \tag{SC31}
\]
Here \(A_c(R)^2\asymp R^3\chi_{\lfloor R\rfloor}\), uniformly in
\(c\), by the inherited Gaussian comparison and SC10. Since
\(\tau\le\log b\), the untruncated \(\tau\) on the first line is
controlled by SC20 with a constant depending only on the fixed ratio range.
The factors \(W_{R,c}^2/A_c(R)^2\asymp R^3/\chi_{\lfloor R\rfloor}\)
have all been kept.

Let \(P_h\) and \(P_k\) denote the two actual laws enlarged by the
same independent location law, and \(\pi_h^{\mathcal U},\pi_k^{\mathcal U}\)
their observed marginals. Let \(K_k=P_k(\cdot\mid\mathcal U)\).
The RQ entropy lemma, applied to the scalar difference source, gives
\[
 \boxed{
 0\le D(P_h\Vert P_k)-D(\pi_h^{\mathcal U}\Vert\pi_k^{\mathcal U})
 =D(P_h\Vert K_k\pi_h^{\mathcal U})
 \le C_b\varepsilon Q.}
 \tag{SC32}
\]
The reverse orientation holds too, with its corresponding anchor kernel.
For a direct check of what is conditioned, the estimator
\(\widehat W=N^{-1}\sum_i v(J_i)\sigma_{J_i}/\pi_{R,c}(J_i)\)
has conditional mean \(W\) for each original configuration. Its
conditional centered log Laplace transform at argument one is at most
\(B(v)^2/(2N)\), by the bounded-variable second derivative argument.
Under base law \(P_k\), the auxiliary tilt by \(e^{\widehat W}\)
has logarithmic normalizer between that of the true tilt by \(e^W\)
and that normalizer plus \(B(v)^2/(2N)\). The actual first law still
has conditional mean \(E[\widehat W-W\mid\sigma]=0\). Its divergence
from the auxiliary law is therefore exactly the normalizer difference.
Conditioning on \(\mathcal U\) leaves kernel \(K_k\) for the auxiliary
law; the entropy chain rule proves SC32. The auxiliary record law is
never substituted for the actual observed law.

In particular \(K_k\pi_k^{\mathcal U}=P_k\) exactly. Hellinger and
TV contraction under this same kernel, followed by the triangle inequality
and the forward KL reconstruction bound SC32, give
\[
 h(\pi_h^{\mathcal U},\pi_k^{\mathcal U})
 \ge h(P_h,P_k)-\sqrt{C_b\varepsilon Q/2},
\]
\[
 \|\pi_h^{\mathcal U}-\pi_k^{\mathcal U}\|_{\rm TV}
 \ge\|P_h-P_k\|_{\rm TV}-\sqrt{C_b\varepsilon Q/2}.
 \tag{SC33}
\]
The independent enlargement changes none of the original pair distances.
Thus, for \(\varepsilon\le\varepsilon_0(A_0,b)>0\) sufficiently small,
\[
 \boxed{
 D(\pi_h^{\mathcal U}\Vert\pi_k^{\mathcal U})\asymp_{A_0,b}Q,
 \quad D(\pi_k^{\mathcal U}\Vert\pi_h^{\mathcal U})\asymp_{A_0,b}Q,}
\]
\[
 \boxed{
 h(\pi_h^{\mathcal U},\pi_k^{\mathcal U})^2\asymp_{A_0,b}Q,
 \quad\|\pi_h^{\mathcal U}-\pi_k^{\mathcal U}\|_{\rm TV}
                  \asymp_{A_0,b}\sqrt Q.}
 \tag{SC34}
\]
The KL lower bound also follows directly by subtracting SC32 from SC22.
All upper bounds are data processing. Crucially, the loss is proportional
to \(Q\), not to the squared size of either endpoint alone. Therefore
SC34 holds for every \(L,M\in[R,bR]\), including separations tending
to zero at any rate. There is no \(\sqrt\varepsilon\)-sized lower cutoff
on \(|\log(M/L)|\). Optimal bounded amplitude matching has the same
orders as SC28.

A sufficiently large constant multiple \(N\ge C_{A_0,b}n_*(R)\)
therefore preserves the geometry of this two-parameter experiment. This
does not assert reconstruction of the entire field with vanishing error
at that constant multiple. Those are different accuracy requirements.
The inherited \(\chi_n\ge c n^{4/3}\) permits the concrete finite
choice \(N=\lceil C_{A_0,b}R^{5/3}\rceil=o(R^3)\).

### 6.1 Pointwise profiled Fisher information also survives

For the actual tangent \(\dot\theta Y+\theta\dot tZ\), the conditional
sampling covariance identity gives
\[
 0\le(I^{\mathrm{full}}-I^{\mathcal U})[(\dot t,\dot\theta)]
 \le C_b\varepsilon(\dot\theta^2+\theta^2\dot t^2).
 \tag{SC35}
\]
Indeed the record supplies an unbiased estimator of each tangent; its
conditional covariance is the weighted coefficient square sum minus
the true tangent square, divided by \(N\). The optimum conditional
predictor cannot have larger mean-square error. SC30 and the lattice
square sum bound the former term by the displayed budget, under every
actual tilt. The exact derivative is at a fixed record, so neither
\(N\) nor the location law is differentiated.

PR's spin-flip lower matrix argument and SC17 give
\[
 I^{\mathrm{full}}[(\dot t,\dot\theta)]
 \ge e^{-A_0^2}(\dot\theta^2+s_*\theta^2\dot t^2).
\]
After decreasing \(\varepsilon_0\) once, SC35 and amplitude profiling
therefore imply
\[
 \boxed{c_{A_0,b}\theta^2
 \le J^{\mathcal U}(t,\theta)
 \le C_b\theta^2,
 \quad L=e^t\in[R,bR],\ |\theta|\le A_0.}
 \tag{SC36}
\]
The amplitude diagonal is strictly positive under the same cutoff. At
zero field both physical sides are zero, as they should be.

For the normalized zero-source limit, the exact PR41g residual-matrix
calculation applies to this record. Writing that matrix as
\(\begin{psmallmatrix}a&b_1\\b_1&d\end{psmallmatrix}\), it gives
\[
 j_{R,N,c}(t)=s_c(t)-d-\frac{b_1^2}{1-a},\qquad
 0\le s_c-j_{R,N,c}\le\frac{C_b\varepsilon}{1-C_b\varepsilon}.
 \tag{SC37}
\]
The regression term remains present. In the geometric schedule
\(R_j=2^jR_0\), \(N_j=\lceil R_j^{5/3}(1+j)^p\rceil\), \(p>1\),
the inherited susceptibility bound makes \(\sum_j\varepsilon_j<\infty\).
Consequently the finite-record speed in the amplitude criterion is bounded
away from zero at every sufficiently late real time, and its difference
from \(s_c\) is absolutely integrable. At \(c=0\) this is precisely
PR41h's criterion, now with a pointwise positive retained density.

## 7. What this pays, and why centered cancellation is still unpaid

The new input beyond the earlier TP identities is SC2's strict gain from
the trivial upper exponent three to exponent two. Its two uses in SC8
prevent the normalized spectral radius from collapsing onto a single
value. This yields SC17 at every scale and SC18 for every scale ratio,
and makes the actual retained experiment uniformly sensitive to local
dilation even after amplitude adjustment.

It does not control the centered primitive
\[
 \int^{T}[s_0(t)-(3-\kappa)]\,dt
\]
or its finite-query version. A positive pointwise lower bound on the
uncentered density provides no sign for that primitive or its increments.
PR39 still requires its Cauchy property, with the slope endpoint retained.

There is a concrete check of the strength of the added hypothesis, using
an existing reviewed comparison rather than a new repeated construction.
TP42--TP44 with \(\alpha=3/4\) give a positive, positive-definite lattice
covariance with
\[
 H_{\mathcal G}(L)\asymp L^{3/2},
\]
and a nonconstant periodic prefactor in
\(A_{\mathcal G}(L)/L^{9/4}\). Its already proved asymptotic has a
positive leading bracket, so for all \(M\ge L\ge2\), after adjusting
a single constant on the fixed initial interval,
\[
 1\le H_{\mathcal G}(M)/H_{\mathcal G}(L)
 \le C(M/L)^{3/2}\le C(M/L)^2.
 \tag{SC38}
\]
The first inequality is termwise positivity. Thus this old comparison
also satisfies the newly added SC2, and hence all the spectral, center,
pointwise-speed and overlap estimates through SC20. Its oscillatory
amplitude persists. This is a new check against the enlarged hypothesis
set, not a new covariance construction or a critical Ising counterexample.
No DLR, all Ising inequalities, or original nearest-neighbor realization
is claimed for \(\mathcal G\).

The exact original target therefore still needs information beyond these
two-point spectral bounds: signed scale cancellation, fixed amplitude,
full-sequence law selection, a non-Gaussian witness, the complete OS
requirements and finite-image Möbius covariance. The present positive
information is a response of actual source experiments on the same spin
space. It is compatible with convergence of unperturbed field laws.

## 8. Source and verification record

The complete AGENTS.md, ENTRY.md, input/problem.md and input/README.md were
read. AGENTS2.md was not read. Only this branch's two assigned new files
were written. No git operation, rule change or other-unit edit was made.

The proof uses the following adopted objects with an explicit read boundary:

| Object | Actual reading and mathematical use |
| --- | --- |
| PR08 main, final 968 LF | Read completely; original Gaussian all-ratio proof, actual tilt and profiled response, finite-query source estimate and amplitude criterion |
| PR08 nonauthor review, final 682 LF | Read completely; especially its primary-domain and Fourier-volume check, mixed-derivative check and actual-record Schur complement |
| TP05 main | Read physical lines 1--440 through TP30, and 620--722 containing complete Section 7; adopted TP3--TP28 and the already proved comparison asymptotic in TP44 |
| TP05 nonauthor review, final 257 LF | Read completely; center phase and variance conventions, all fixed derivative budget, two-width formula and comparison scope |
| RQ08 main, final 559 LF | Read completely after rereading the tail omitted by one combined tool output; adopted conditional-unbiased entropy lemma, original covariance risk and fixed-record source comparison |
| RQ08 nonauthor review, final 349 LF | Read completely; entropy anchor orientation, exact conditional kernel and finite-query covariance budget |

Fresh primary reading covered Aizenman--Duminil-Copin,
[arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), the complete
Section 5.3 and Appendix A.3, and Ding--Song--Sun,
[arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3), finite model (1.1),
Theorem 1.1, Corollary 1.3, boundary interpretation, Remark 1.4 and both
Section 3 deductions of Corollary 1.3. The primary theorem inputs remain
established theorems; the complete DSS induction and the ADC four-dimensional
current argument are not newly reconstructed here. Neither high-temperature
mixing nor four-dimensional Gaussianity is used. The general transverse
mass bound printed in ADC (A.21) is not adopted; its covariance mass in
(5.16) and the repaired scale conversion in PR remain the relevant scope.

The new analytic steps are SC8--SC9, their uniform-center pointwise transfer,
SC18--SC20, the matched source envelope and TV argument, and the relative
finite-query separation SC31--SC37. Importance sampling and its native
query order are credited to the antecedent already documented in RQ,
including Galicza--Pete. No fresh primary Galicza--Pete read is claimed in
this branch; that attribution is not an added premise of the explicit
sampler calculation.

**New mathematical programs executed: zero. Old checker reruns: zero.**
Every mathematical verification above is analytic. Exact byte and hash
metadata, if computed before review, do not constitute a mathematical
test. The detailed route and failure record is
[scale-attempts-batch-09.md](../msg/scale-attempts-batch-09.md).
