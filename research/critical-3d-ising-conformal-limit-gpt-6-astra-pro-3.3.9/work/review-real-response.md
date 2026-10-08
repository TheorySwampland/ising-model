# Independent review of the magnetic boundary certificate

Ising 3.3.9. Review date: 2026-10-09, Asia/Shanghai. Reviewer: the independently assigned zero-mechanism agent. The complete local `ENTRY.md`, `input/problem.md`, and `input/README.md` were read. Repository comparison used the fixed remote baseline `27f594bc58edea146ca5e5fe31786d3809807ef5`; peer units were read only.

The reviewed draft is [real-response.md](real-response.md), SHA-256 `2c48eff4a4ea910d3fb3104cc5dbd14a1ba68eb82e0bf46c006138733f388174`. The review covers its full written argument, not merely the displayed theorem. Its finite-source proof, normalization, explicit optimizer, scale consequence, and separation budget pass. There is no proof-assistant certification. The phrase “sharp displayed coefficient” should be read as optimal within the stated Jensen-response comparison, with no sharpness assertion for actual Ising laws; “optimized coefficient” is preferable.

The finite-response certificate described in Section 5 below was communicated by the root researcher and independently derived here. It is an additional checked interface, even if placed in a separate root-authored note.

## 1. Actual measure and the local comparison

Use the draft's notation

\[
M_w=\sum_xw_x\sigma_x,\quad V=E M_w^2,\quad
D=-\kappa_4(M_w),\quad W=\sum_xw_x,
\]

where the source is nonzero, nonnegative, and finitely supported. The original measure is the infinite-volume free, zero-field, nearest-neighbor critical state. The parameter h appears directly as `h M_w` in the Gibbs exponent.

The precise upper comparator is valid:

\[
m_w(h)\le Wb_R+hB_R(w),\qquad
B_R(w)=\sum_{x,y}w_xw_y
\mathbf1_{\{y-x\in\Lambda_R\}}
\langle\sigma_0\sigma_{y-x}\rangle^{\mathrm f}_{\Lambda_R,\beta_c,0}.
\tag{R1}
\]

The order of its proof matters. At fixed source and fixed R, start in a free outer box containing every translated local cube centered at a source site. Conditional boundary spins can have either sign. FKG first replaces that boundary by the all-plus boundary. Only after this replacement are the comparison fields all nonnegative, so pointwise GHS applies. Plus boundary produces finite, nonnegative fields on the inner boundary layer; it does not require inserting an infinite magnetic field into the GHS differentiation.

Differentiate the comparison mean along the inhomogeneous source ray. For each y inside the translated cube, GHS permits lowering every source field and every boundary field to zero in the pair covariance. The resulting upper bound is the *free local cube* covariance in (R1). This is stronger than replacing that covariance by the infinite-state G. Its use does not turn the target law into the local free law: only a coefficient in an upper estimate has changed. Summation with the original nonnegative coefficients gives (R1).

All quantities defining the actual tilt are bounded local observables at this fixed source. Free-box exhaustion therefore passes their expectations and ratios, since `E exp(h M_w)>0`. No fourth-cumulant monotonicity, zero monotonicity under changes of coupling, or moving-volume interchange is used.

Repeated derivative labels are allowed. For example,

\[
\kappa_3(\sigma_x,\sigma_x,\sigma_z)
=-2\langle\sigma_x\rangle\operatorname{Cov}(\sigma_x,\sigma_z)\le0
\]

in nonnegative fields, so the diagonal term in (R1) presents no exception. Ordinary GKS and free-volume monotonicity also give `0 <= B_R(w) <= V` and `B_R(w) <= A W chi_R`, with `A=max w_x`.

## 2. Canonical product and the optimizer

Newman's positive-source Lee–Yang theorem and paired product give

\[
L(z)=e^{\gamma z^2}\prod_j(1+q_jz^2),\qquad
\gamma\ge0,\quad q_j>0,
\]

\[
V=2\gamma+2\sum_jq_j,\qquad D=12\sum_jq_j^2.
\tag{R2}
\]

For the finite source, boundedness makes `gamma=0`: a positive Gaussian factor would contradict `L(h)<=exp(W h)` as h tends to infinity. A nonconstant bounded variable cannot have an empty zero list, because that would make `V=0`. Thus `D>0` before it is used in a denominator.

For completeness, the lower response also holds in (R2) with a Gaussian factor. Put mass `2 gamma/V` at q=0 and mass `2q_j/V` at q=q_j. This is a probability measure, whose mean is `D/(6V)`. Jensen for the convex function `(1+h^2 q)^(-1)` gives

\[
m(h)\ge\frac{Vh}{1+Dh^2/(6V)}.
\tag{R3}
\]

Consequently the optimizer does not depend on excluding Gaussian variance by hand after passing to a scalar weak limit. For the actual finite source, the simpler discrete measure in the draft suffices.

Suppose more generally that

\[
m(h)\le B+Ch\quad(h\ge0),\qquad B>0,\quad 0\le C<V.
\]

Write `r=C/V` and `x=Dh^2/(6V)`. Equations (R3) and this upper bound imply

\[
D\ge c(r)\frac{V^3}{B^2},\qquad
c(r)=6\max_{x\ge0}x\left(\frac1{1+x}-r\right)_+^2.
\tag{R4}
\]

The unique positive maximizing x is

\[
x_r=\frac{3-\sqrt{1+8r}}{1+\sqrt{1+8r}}
=\frac{2(1-r)}{1+2r+\sqrt{1+8r}},
\]

\[
c(r)=\frac{24x_r^3}{(1+x_r)^4}.
\tag{R5}
\]

Indeed, differentiating `sqrt(x)[1/(1+x)-r]` gives
`r(1+x)^2=1-x`. At that point `1/(1+x)-r=2x/(1+x)^2`. The rationalized form has the correct endpoint `x_0=1`. It agrees with the draft's `y(r)` and `6H(r)^2`.

The coarser polynomial response `m(h)>=Vh-Dh^3/6` gives

\[
D\ge\frac89\frac{(V-C)^3}{B^2}.
\tag{R6}
\]

The coefficient comparison in the draft's chain follows directly from

\[
\frac{s}{1+s^2}-rs\ge(1-r)s-s^3,
\]

whose maximum is `2(1-r)^(3/2)/(3 sqrt(3))`. Thus `c(r)>=(8/9)(1-r)^3`. In particular the stated simple cutoff `C<=V/2` gives `D/V^2>=V/(9B^2)`, with the correct constant and direction. The exact optimized coefficient at `r=1/2` is

\[
c(1/2)=\frac34(5\sqrt5-11)\approx0.135254916,
\]

whereas the displayed simple cutoff uses `1/9`. No improvement to that convenient constant is needed for the scale argument.

For (R1), take `B=W b_R` and `C=B_R(w)`. The notation distinction is important: the draft's `B_R(w)` is the slope, while the abstract `B` in (R4) is the intercept.

## 3. Smooth-source comparison and scale order

The elementary fixed-shape covariance comparison can be independently reconstructed without assuming a critical exponent. Let `T_L=sum_{x in Lambda_L} sigma_x` and `v_L=E T_L^2`. Displacement counting gives, in dimension three,

\[
(L+1)^3\chi_L\le v_L\le(2L+1)^3\chi_{2L}.
\tag{R7}
\]

For each fixed c>1, cover `Lambda_{floor(c L)}` by a bounded number, depending only on c, of translates of `Lambda_{floor(L/2)}`; boundary fragments can be bounded by the full small blocks because all coefficients and covariances are nonnegative. The `L^2` triangle inequality, stationarity, and (R7) yield

\[
\chi_{\lfloor cL\rfloor}\le C_c\chi_L
\]

for all sufficiently large L. Applying this with a fixed inverse ratio also compares `chi_{floor(cL)}` and `chi_L` for 0<c<1.

A fixed positive plateau of a nonzero smooth f contains a translated lattice cube of radius proportional to N for large N. A fixed containing cube encloses its support. Combining these cubes with (R7) and the fixed-ratio comparison gives

\[
V_N\asymp_f N^3\chi_N,\qquad W_N\asymp_f N^3.
\tag{R8}
\]

For `x in supp(w_N)`, all displacements y-x within the source lie in a fixed multiple of `Lambda_N`, hence

\[
F_{N,x}=\sum_yw_{N,y}G(y-x)\le C_f\chi_N,
\qquad
\frac{w_{N,x}F_{N,x}}{V_N}\le\frac{C_f}{N^3}.
\tag{R9}
\]

For x outside the support the last fraction is zero. Therefore the maximum relevant to separation does not require a comparison for an arbitrary far-away translated covariance sum.

The remaining source-scale inputs in the draft are `chi_R<=C(R+1)^2`, the nearest-neighbor critical infrared bound, and `chi_N->infinity`. With them, choosing `R_N=floor(alpha_f sqrt(chi_N))` gives `B_{R_N}(w_N)/V_N<=1/2` for a sufficiently small fixed `alpha_f` and sufficiently large N. Its rounding and `R_N>=1` are harmless after increasing the finite starting index. Sending N to infinity occurs only after the fixed-source, fixed-radius outer free limit already proved in Section 1.

Critical continuity and plus-volume monotonicity give `b_R downarrow 0`; no rate is supplied. The resulting statement

\[
\frac{D_N}{V_N^2}\frac{N^3}{\chi_N}\longrightarrow\infty
\]

is valid. It does not imply `liminf D_N/V_N^2>0`. It should not be advertised as a stronger global estimate than the best current/capacity result of other units: the root researcher identified an existing native path-capacity implication of the same qualitative amplification. The present value is the independent magnetic proof and its explicit dependence on `b_R`.

There is also a qualitative check requiring no choice of an infrared radius. At every fixed R,

\[
\frac{B_R(w_N)}{V_N}\le\frac{A_NW_N\chi_R}{V_N}\longrightarrow0
\]

by (R8) and susceptibility divergence. Equation (R4) gives

\[
\liminf_{N\to\infty}\frac{D_NW_N^2}{V_N^3}
\ge\frac{3}{2b_R^2}.
\]

This holds for every fixed R, and `b_R->0`; hence the left-hand ratio tends to infinity. This is an iterated lower-bound argument, not an interchange of a finite-volume limit with the field-scaling limit.

## 4. Separation and the remaining amplitude

For any of the six choices of a close marked pair, use the *crossed* pairing in the exact bound

\[
0\le-U_4(x_1,x_2,x_3,x_4)
\le2G_{13}G_{24}.
\]

Summing the other two labels produces `2 w_x w_y F_x F_y`; division by the original `2V^2` leaves precisely `p_x p_y`, with `p_x=w_xF_x/V`. A union bound over the six pairs therefore gives the draft's coefficient six. It remains valid on repeated labels because the finite Ising four-point bound includes them. No conditioning on the good event, renormalization after discarding close labels, or replacement by enhanced-current connectivity occurs.

Since p is a probability mass function and (R9) holds,

\[
\sum_{\|x-y\|_\infty\le s}p_xp_y
\le (2s+1)^3\max_y p_y\le C_f(2s+1)^3/N^3.
\]

The positive-part version in the draft follows because the separated defect is itself nonnegative. Its mesoscopic budget is valid. A statement about four fixed macroscopic separated probes would still require a separate argument, and the draft correctly does not infer one.

For the unit-variance source, the two envelopes become

\[
\frac{t}{1+Kt^2/6}\le\mathfrak m(t)\le a+rt,
\qquad K=D/V^2,\quad a=Wb_R/\sqrt V.
\]

Thus `r<=theta<1` and `a<=a_*<infinity` imply a uniform positive K. Conversely, a Gaussianizing sequence must have `a^2>=c(theta)/K`. This is a quantitatively correct boundary-to-bulk obstruction. The proof does not establish the needed bounded a, nor the original pure-power amplitude, full-sequence convergence, or conformal covariance.

## 5. Independently checked finite-response interface

Let v be any proved finite free lower bound on V. It can be obtained from a partial nonnegative source on a finite induced free graph, retaining the original couplings and source coefficients. GKS compares this variance to the original V, so `0<v<=V`.

For fixed R define the finite upper function

\[
U_R(h)=\sum_xw_x\langle\sigma_x\rangle^+_{x+\Lambda_R,\,hw}.
\]

The same conditional-boundary argument gives `m_w(h)<=U_R(h)`. Equation (R3) then yields the explicit certificate, for every h>0,

\[
\boxed{\quad
K\ge\left[\frac6{hU_R(h)}-\frac6{vh^2}\right]_+.
\quad}
\tag{R10}
\]

The direction of the variance substitution is correct: `-1/V >= -1/v` when `v<=V`. Every input to the right side is a finite-box quantity or chosen h. This does not identify v with the unknown infinite variance.

If `U_R(h)<=B+Ch` for all h>=0 and `C<v`, then (R6) and the increasing function `(V-C)^3/V^2`, whose derivative has positive sign for V>C, give

\[
K\ge\frac89\frac{(v-C)^3}{v^2B^2}.
\tag{R11}
\]

Equivalently, optimize (R10) directly. With `r=C/v`, the exact optimized value is `c(r)v/B^2`, using (R5). The elementary threshold `C<=v/2` permits, for example, the explicit choice `h=3B/v` in (R10), which gives

\[
K\ge\frac{2v}{15B^2}.
\]

These are finite computable lower certificates and can be useful for rigorous numerical work with interval input. Their persistence across N remains an additional question; performing a finite-box calculation at each scale cannot replace proving a uniform bound.

If (R10) gives `K>=k>0`, the canonical first-zero inequality `K<=6/R_1^2` gives `R_1<=sqrt(6/k)` for the variance-normalized first zero. For the unnormalized first zero `rho_1=R_1/sqrt(V)`, one also obtains `rho_1<=sqrt(6/(kv))`. These conversions have the correct inequality direction.

## 6. Source check and scope

The following primary passages were opened and read during this independent review on 2026-10-09, Asia/Shanghai:

- C. M. Newman, *Inequalities for Ising Models and Field Theories which Obey the Lee–Yang Theorem*, CMP **41** (1975), [original PDF](https://fig.if.usp.br/~marchett/rg/inequalities-ising-models-field-theories-which-obey-lee-yang-theorem_newman.pdf), Theorem 1, Proposition 2, and Theorem 3. They supply the positive weighted ray, nonnegative Gaussian coefficient in the product, and alternating scalar cumulant sign. The response optimizer above is derived here.
- J. L. Lebowitz, *GHS and other Inequalities*, CMP **35** (1974), [original PDF](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf), Section 1 and (1.8). The required domain is nonnegative fields and ferromagnetic pair couplings. Boundary replacement by FKG occurs first in the local proof.
- M. Aizenman, H. Duminil-Copin, V. Sidoravicius, *Random Currents and Continuity of Ising Model's Spontaneous Magnetization*, [author-hosted paper](https://www.unige.ch/~duminil/publi/Ising3d.pdf), Section 1.3, Theorem 1.2, and Section 1.4, Corollary 1.4 with the nearest-neighbor application. This gives the critical uniqueness/continuity input; the limit of decreasing plus-box means then equals zero.
- H. Duminil-Copin, V. Tassion, *A new proof of the sharpness of the phase transition for Bernoulli percolation and the Ising model*, [arXiv:1502.03050v3](https://arxiv.org/pdf/1502.03050v3), Proposition 2.2. It states critical plus-state susceptibility divergence; uniqueness of the prescribed critical nearest-neighbor state identifies that covariance with the free-state covariance used here. Its Proposition 2.3 is a *lower* magnetic-response bound and is not used as the missing upper amplitude estimate.

This review does not independently reprove the infrared bound or every auxiliary result in the peer repository. The nearest-neighbor critical infrared susceptibility estimate is the stated classical input for the quantitative radius choice; the qualitative iterated argument above does not need it. The write-up retains the original model, the nonnegative fixed source, and the required order of limits throughout.
