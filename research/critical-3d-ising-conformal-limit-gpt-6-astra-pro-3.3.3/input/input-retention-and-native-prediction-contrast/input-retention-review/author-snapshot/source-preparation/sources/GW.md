# Growing physical-scale windows for the original defect and cubic response

Ising 3.3.5, batch 22, author version 2. Authors: response_frontier22 and root.
The division of contributions is recorded in Section 8. Source pin:
`a6b635ee3226ae73f2ccac7c27933a2dcabcc96a` (2026-10-08 23:17:28 UTC).

**Status:** complete author derivation, awaiting a complete nonauthor review.
The new manuscript is confined to the assigned own-unit path; navigation and
publication remain with the coordinator. This note does not claim a solution
of the original fixed-power, full-real-mesh, non-Gaussian, OS and Möbius conjunction.

The new step is a physical-scale comparison whose constants stay uniform when
the scale ratio grows with the small defect. The forward Binder window reaches
`b^2=o(log(1/delta_R))`. Centering the translation variable and using the actual
critical susceptibility comparison gives the backward bound
`delta_r<=C(R/r)^7 delta_R`. The same method applies to the existing cubic
energy J_3 through a positive five-position Gaussian transform, with backward
power eight. Together with the separately reviewed finite-strength deletion
bound, it transfers a small-defect SQ conclusion to an explicit growing
neighborhood of real scales for every vanishing Gaussian strength schedule.

A separate positive-measure construction obeys the stated scalar Binder and
susceptibility constraints, including the sliding power two, while its record
set misses both propagating windows. It supplies a concrete failure of that
deterministic gap inference. It is not a critical Ising counterexample and
does not realize the J_3 tensor or an Ising observation experiment.

## 1. Original state, source, and exact order of limits

Keep the prescribed infinite-volume critical free, zero-field, nearest-neighbor
Ising state on `Z^3`. All spin expectations in Sections 1–6 are in that state. For
each real `R>=1`, set

\[
 w_R(x)=e^{-|x|^2/(2R^2)},\qquad X_R=\sum_xw_R(x)\sigma_x,\qquad
 V_R=EX_R^2,\qquad \lambda_R=E[X_R\sigma_0],
\]
\[
 K_R=3V_R^2-EX_R^4,\qquad
 \delta_R=K_R/(2V_R^2).
 \tag{GW1}
\]

This is the same full Gaussian source and Binder convention as own RC/DE/SPC,
not the compact reference normalization used in peer 3.3.8 RF. No source is
truncated at a moving fraction of R. At each fixed R it is summable; spin sums,
all moments used here, and all finitely many source derivatives are obtained
by first taking the prescribed free-box spin-moment limit at fixed truncated
source and then restoring the fixed summable source. Bounded spins and Gaussian
summability justify these limits. Afterwards R and any ratio b may vary.

Let `G(x-y)=E sigma_x sigma_y` and

\[
 W(x_1,x_2,x_3,x_4)=-U_4(x_1,x_2,x_3,x_4)\ge0.
 \tag{GW2}
\]

The four-point sign is the classical zero-field sign, including repeated
physical labels. Its use and repeated-label reductions were read in full in
peer RF and its review; no thermal derivative or higher-Ursell sign is used.
The state is translation invariant, so W is translation invariant. Uniform
boundedness of spin cumulants and Gaussian summability give

\[
 K_R=\sum_{\boldsymbol x}W(\boldsymbol x)
       e^{-\sum_i|x_i|^2/(2R^2)}.
 \tag{GW3}
\]

The origin quadruple gives `K_R>=2`; positivity gives `K_R>=0`; and
`EX_R^4>=V_R^2` gives `K_R<=2V_R^2`. In particular `0<delta_R<=1` for every
finite real R. The proof uses only the original spin law. It neither compares
two current-record laws nor changes a deleted-domain normalizer.

## 2. Response and variance bounds uniform in every dilation ratio

### Lemma GW-V

For every real `R>0` and every `b>=1`,

\[
 \boxed{\lambda_R\le\lambda_{bR}\le b^3\lambda_R,
 \qquad V_R\le V_{bR}\le b^6V_R.}
 \tag{GW4}
\]

The two lower inequalities follow termwise from `G>=0` and `w_{bR}>=w_R`.
For the upper inequalities, positive definiteness of the spin covariance gives a finite positive
torus measure rho with

\[
 G(z)=\int e^{ik\cdot z}\rho(dk),\qquad
 \lambda_R=\int\widehat w_R(k)\rho(dk),\qquad
 V_R=\int |\widehat w_R(k)|^2\rho(dk).
\]

Poisson summation, in exactly the same convention as peer SD, gives

\[
 \widehat w_R(k)=(\sqrt{2\pi}R)^3
    \sum_{m\in\mathbb Z^3}e^{-R^2|k+2\pi m|^2/2}>0.
\]

Each term decreases when R is replaced by bR after removing the prefactor.
Thus `0<hat w_(bR)<=b^3 hat w_R` pointwise. Integration, with or without a
square, proves GW4. The covariance need not be summable. The Gaussian series is summable at
each fixed R, so all displayed spectral rearrangements are legitimate.

This is a source-variance comparison in the homogeneous infinite state. It is
not asserted for arbitrary deleted graphs or finite free outer boxes, where
translation invariance is unavailable.

For later use, Gaussian source derivatives also have uniform normalization
jets. Every fixed logarithmic derivative of w_R is a fixed polynomial in
`|x|^2/R^2` times w_R and hence is bounded in absolute value by `C_j w_(sqrt2 R)`.
Cauchy–Schwarz for covariance and GW4 bound every fixed derivative of V_R by
`C_j V_R`. Induction on the reciprocal consequently gives

\[
 |V_R^2\partial_{\log R}^{\,j}V_R^{-2}|\le C_j.
 \tag{GW5}
\]

No critical exponent is used.

### Lemma GW-S: the actual critical sliding comparison

The already reviewed peer 3.3.3 CT2–CT4 supply constants `R_0>=2` and
`C_SL<infinity`, depending only on the fixed original model, such that

\[
 G(z)\le \frac{C_{\rm SL}\lambda_r}{r^2(1+|z|_\infty)}
 \quad(r\ge R_0,\ |z|_\infty\ge r).
 \tag{GW4a}
\]

Their derivation uses the all-integer susceptibility inequality
`chi_n/n^2<=C chi_m/m^2` for `n>=m>=1`, the axis/shell comparison, and
`chi_floor(r)<=e^(3/2) lambda_r`. It holds at every sufficiently large real r;
no SQ list or regularly spaced record is assumed. The retained primary
theorem is Aizenman–Duminil-Copin v4, Theorem 5.6, equation (5.24), in the
scope stated and checked by CT and its complete review. Those complete texts
were read here; their full primary-paper ancestry is not relabeled as a new
audit.

Here is the additional all-ratio consequence, including constants. Put

\[
 C_\lambda=e^{3/2}+156C_{\rm SL},\qquad
 H_0=e^3(2+\sqrt\pi)^3,\qquad
 C_5=2^{3/2}H_0C_\lambda.
\]

Then for every `r>=R_0` and every `b>=1`,

\[
 \boxed{\lambda_{br}\le C_\lambda b^2\lambda_r,
 \qquad V_{br}\le C_5b^5V_r.}
 \tag{GW4b}
\]

To prove the first inequality, set `s=br`. Inside `|z|_infinity<=r`, the
unweighted susceptibility is at most `e^(3/2) lambda_r`. On a shell
`|z|_infinity=n>=1` there are `24n^2+2<=26(n+1)^2` sites, and
`w_s(z)<=exp[-n^2/(2s^2)]`. Applying GW4a outside that ball gives

\[
 \lambda_s\le e^{3/2}\lambda_r+
 \frac{26C_{\rm SL}\lambda_r}{r^2}
       \sum_{n\ge1}(n+1)e^{-n^2/(2s^2)}
 \le e^{3/2}\lambda_r+156C_{\rm SL}(s/r)^2\lambda_r.
\]

For the last step, the sum is at most `6s^2` for `s>=1`: the unimodal
function `x exp[-x^2/(2s^2)]` has integral `s^2` and maximum at most s, so
its integer sum is at most `s^2+2s<=3s^2`; the decreasing Gaussian sum is at
most `s sqrt(pi/2)<=3s^2`. Absorbing the inner term using `b>=1` proves
the first assertion.

For the second assertion, complete the square in the actual convolution:

\[
 V_r=\sum_zG(z)e^{-|z|^2/(4r^2)}
             \sum_xe^{-|x+z/2|^2/r^2}.
\]

The shifted one-dimensional Gaussian sum lies between `e^(-1)r` and
`(2+sqrt(pi))r` for `r>=1`. For the lower bound there are at least r lattice
points in the shifted interval of length 2r, each with summand at least
`e^(-1)`. For the upper bound, split the unimodal sum at its maximum and
compare the two tails with their integrals, giving `2+sqrt(pi)r`.
Products in three coordinates, followed by GW4 at ratio `sqrt2`, yield

\[
 e^{-3}r^3\lambda_r\le V_r
 \le(2+\sqrt\pi)^3r^3\lambda_{\sqrt2r}
 \le2^{3/2}(2+\sqrt\pi)^3r^3\lambda_r.
 \tag{GW4c}
\]

Combining GW4c with the proved response bound gives the stated C_5.
Thus the power five is a consequence of an existing actual critical
susceptibility input, not a hypothetical power law for G. The exact
constant-one bounds in GW4 remain useful for forward interpolation.

## 3. Forward propagation without a growing prefactor

### Theorem GW-F

Fix `kappa>1`. For **every** `b>=1` and `R>=1`, put

\[
 \theta=\frac{\kappa^2-1}{\kappa^2b^2-1}.
\]

Then

\[
 \boxed{\delta_{bR}\le
     \kappa^{12(1-\theta)}\delta_R^\theta.}
 \tag{GW6}
\]

In particular, choosing `kappa=sqrt2`,

\[
 \boxed{\delta_{bR}\le
       64\,\delta_R^{1/(2b^2-1)}.}
 \tag{GW7}
\]

The sharper factor in GW6 is one when b=1. The coarser constant 64 is useful
because it is uniform in both R and the possibly growing ratio b.

**Proof.** For b>1 the positive measure in GW3 and the identity
`b^(-2)=theta+(1-theta)(kappa b)^(-2)` give the already credited whole-quadruple
Hölder inequality

\[
 K_{bR}\le K_R^\theta K_{\kappa bR}^{1-\theta}.
\]

The new normalization choice is to bound both endpoints by the **target**
variance `V_(bR)`, rather than first measuring the larger endpoint against
`V_R`. Specifically, GW4 and GW1 give

\[
 K_R=2\delta_R V_R^2\le2\delta_R V_{bR}^2,
 \qquad K_{\kappa bR}\le2V_{\kappa bR}^2
                    \le2\kappa^{12}V_{bR}^2.
\]

Insert these two bounds and divide by `2V_(bR)^2`. This proves GW6. The case
b=1 is equality before the final coarsening. The Hölder step acts on the
entire quadruple weight under one positive measure; no mixed-leg Hölder
claim is made. All constants are now independent of b. QED.

If `R_n->infinity`, `delta_(R_n)->0`, and

\[
 L_n=\log(1/\delta_{R_n}),\qquad b_n\ge1,\qquad
 b_n^2=o(L_n),
\]

then GW7 implies

\[
 \sup_{1\le b\le b_n}\delta_{bR_n}\longrightarrow0.
 \tag{GW8}
\]

For example every `b_n=L_n^alpha`, `0<alpha<1/2`, is allowed. Also
`b_n=sqrt(L_n/log L_n)` gives an explicit upper bound `64 L_n^(-1/2)` for all
sufficiently large n. This has a genuinely growing physical ratio. The earlier
fixed-ratio RF comparison alone did not track its constants in this regime.

The same window controls every fixed logarithmic derivative. Indeed the
positive quadruple law at R has, with `T=sum_i|x_i|^2/(2R^2)`,

\[
 E_{\nu_R}e^{T/2}=K_{\sqrt2R}/K_R\le64/\delta_R.
\]

For completeness, put `M=64/delta_R`. Markov's inequality gives
`nu_R(T>u)<=min(1,M exp[-u/2])`. Integrating
`j u^(j-1) nu_R(T>u)` and splitting at `2 log M` bounds every positive integer
moment by `C_j[1+log M]^j`. A fixed logarithmic derivative of `exp(-T)` is
that weight times a polynomial in T of the same degree. Consequently the
corresponding derivative of K_R is at most
`C_j K_R[1+log M]^j`. The product rule and GW5 now prove the RF18-type bound
in the original Gaussian normalization:

\[
 |\partial_{\log R}^{\,j}\delta_R|
 \le C_j\delta_R[1+\log(C/\delta_R)]^j.
 \tag{GW9}
\]

Therefore the supremum of every prescribed fixed derivative also tends to zero
over the window in GW8. This is a statement about the scalar original defect
and its source derivatives, not a current-law or posterior-kernel comparison.

## 4. Backward propagation and the translation volume

Monotonicity of the raw defect and GW4 immediately give
`delta_(R/b)<=b^12 delta_R`. Homogeneity permits a better exponent.

### Lemma GW-C: center the four positions

Write `x_i=a+y_i`, with `y_1=0`, and set

\[
 \bar y=\tfrac14(y_2+y_3+y_4),\qquad
 Q(y)=\sum_{i=2}^4|y_i|^2-\tfrac14|y_2+y_3+y_4|^2.
\]

Then `Q(y)>=sum_(i=2)^4|y_i|^2/4` and exactly

\[
 \sum_{i=1}^4|a+y_i|^2=4|a+\bar y|^2+Q(y).
\]

Define the positive relative-position transform

\[
 \widetilde K_R=\sum_{y_2,y_3,y_4}W(0,y_2,y_3,y_4)
                         e^{-Q(y)/(2R^2)}.
 \tag{GW10}
\]

It is finite at fixed R by the coercive lower bound for Q, and is nondecreasing
in R. Translation invariance gives the exact center sum

\[
 K_R=\sum_y W(0,y)e^{-Q(y)/(2R^2)}
           \sum_{a\in\mathbb Z^3}e^{-2|a+\bar y|^2/R^2}.
 \tag{GW11}
\]

For every real `s>=1` and every shift v, the elementary one-dimensional bounds
read in peer SD13 are

\[
 e^{-1}s\le\sum_{k\in\mathbb Z}e^{-(k+v)^2/s^2}
             \le(2+\sqrt\pi)s.
\]

Apply their product at `s=R/sqrt2`. With
`c_0=e^(-3)/2^(3/2)` and `C_0=(2+sqrt(pi))^3/2^(3/2)`, for all `R>=sqrt2`,

\[
 c_0R^3\widetilde K_R\le K_R\le C_0R^3\widetilde K_R.
 \tag{GW12}
\]

Thus, if `r>=sqrt2` and `b>=1`,

\[
 K_{br}\ge(c_0/C_0)b^3K_r.
 \tag{GW13}
\]

### Theorem GW-B

For `R>=r>=R_0`,

\[
 \boxed{\delta_r\le C_7(R/r)^7\delta_R,
 \qquad C_7=H_0C_5^2.}
 \tag{GW14}
\]

To verify, use `K_r<=H_0(r/R)^3K_R` and the actual critical bound
`V_R^2/V_r^2<=C_5^2(R/r)^10` from GW4b. Dividing by the original variances
gives exactly the power seven. Positivity is used before all summations.
Without CT's critical sliding input, GW4 and the same centering proof still
give the more general `delta_r<=H_0(R/r)^9 delta_R` for `r>=sqrt2`.
No selected SQ property or current completion is needed in either case.

The forward and backward scales are different because increasing a Gaussian
probe reveals previously suppressed positive four-point mass, whereas
decreasing the probe only discards such mass. The translation-center sum pays
three powers in the backward comparison of the two variance normalizations.

## 5. An exact interface with gaps in any fixed selected scale set

Let `S` be any already fixed unbounded subset of `[R_0,infinity)`. In
particular S may be the **unchanged** original RC/IB SQ list, or the distinct
3.3.7 susceptibility-record set. This section does not identify those sets.

Suppose `R_n->infinity`, `delta_(R_n)->0`, and set `L_n=log(1/delta_(R_n))`.
For a proposed selected scale `s_n in S`, the following are sufficient:

\[
 \begin{array}{ll}
 s_n\le R_n:& L_n-7\log(R_n/s_n)\longrightarrow+\infty,\\[2mm]
 s_n\ge R_n:& L_n(R_n/s_n)^2\longrightarrow+\infty.
 \end{array}
 \tag{GW15}
\]

Then `delta_(s_n)->0`, by GW14 or GW7. If the choice switches sides, require
the corresponding condition along each infinite side-subsequence. Also retain
`s_n->infinity` whenever a subsequent selected-scale asymptotic theorem needs
it. The comparison itself remains valid without that extra limit.

A single uniform interval makes the condition reviewable. For any
`omega_n->infinity` with `omega_n<L_n`, define

\[
 I_n=\left[
  \max\{R_0,R_ne^{-(L_n-\omega_n)/7}\},\quad
  R_n\sqrt{L_n/\omega_n}\right].
 \tag{GW16}
\]

On this entire interval,

\[
 \sup_{s\in I_n}\delta_s
 \le\max\{C_7e^{-\omega_n},64e^{-\omega_n/2}\}
 \longrightarrow0.
 \tag{GW17}
\]

If its lower endpoint is clipped at R_0, then
`L_n-7 log(R_n/R_0)>=omega_n`, so the same calculation applies. The interval
is nonempty for sufficiently large n. Nothing proves that the old SQ list
intersects it.

If a selected-set theorem were to give `delta_s>=epsilon>0` at all sufficiently
large s in S, GW14 and GW7 would instead force every preceding selected scale
to have

\[
 \log(R_n/s)\ge\{L_n-\log(C_7/\epsilon)\}/7,
 \tag{GW18}
\]

and every succeeding selected scale to satisfy

\[
 (s/R_n)^2\ge\tfrac12\left[1+
               \frac{L_n}{\log(64/\epsilon)}\right].
 \tag{GW19}
\]

These are explicit gap-versus-defect requirements. A bounded-ratio net of
selected scales would close the selection step; a positive logarithmic density
without a gap bound does not provide that premise.

The already proved, possibly vanishing, same-SQ floor can also be transported
without changing a record law. If `s<=R` lies on the original SQ list, own SPC
and IB give, for sufficiently large s,

\[
 \delta_R\ge c(R/s)^{-7}
       s^{-2/5}[\log(2+s)]^{-7/5}.
 \tag{GW20}
\]

This is an original all-real-R lower bound expressed in the actual previous
SQ scale, with its explicit gap cost. It neither proves that such an s has a
bounded ratio to R nor creates a positive limiting amplitude. The input floor
retains SPC/IB priority. This consequence only transfers the deterministic
Binder moment; it does not transfer the optimal capacity, random component,
occupation field, or deleted posterior between scales.

## 6. The cubic energy and the actual full-posterior consequence

### 6.1 One positive five-position measure in the original state

Retain exactly TE4 and DE24–DE25's cubic energy. Write

\[
 U_{X_R}(i,j,k)=\sum_a w_R(a)W(a,i,j,k),\qquad
 P_R=\sum_{i,j,k}w_R(i)w_R(j)w_R(k)U_{X_R}(i,j,k)^2,
\]
\[
 J_3(R)=\frac{P_R}{6\lambda_R^3V_R},\qquad
 j_R=\frac32J_3(R)=\frac{P_R}{4\mathcal D_R},\qquad
 \mathcal D_R=\lambda_R^3V_R.
 \tag{GWJ1}
\]

This is the existing all-ordered-label energy, with every feature and source
coincidence retained. It is not a new current law or a square of a random
deletion response. Its nonnegative source-square expansion is

\[
 P_R=\sum_{a,b,i,j,k}W(a,i,j,k)W(b,i,j,k)
       \exp\left[-\frac{|a|^2+|b|^2+|i|^2+|j|^2+|k|^2}{2R^2}\right].
 \tag{GWJ2}
\]

Thus P_R is the Gaussian Laplace transform of one fixed positive measure on
the five-position energy. The two summed source positions are ordinary
deterministic labels; no second spin replica is sampled. The product of the
two W tensors is nonnegative and translation invariant. Bounded cumulants
and Gaussian summability justify expansion of the square and all exchanges.
The coefficients refer to the same infinite state for every R.

For use in interpolation, `0<j_R<=1` for all `R>=1`. The upper bound is DE25;
the following direct reconstruction checks its precise normalization.
Let `F_i=(G*w_R)(i)`, `q_i=w_R(i)/lambda_R`. The positive spectral measure
multiplied by the positive Gaussian transform gives `0<=F_i<=lambda_R`.
The inherited repeated-inclusive fourth-current minimum gives

\[
 0\le U_{X_R}(i,j,k)
 \le2\min\{F_iG_{jk},F_jG_{ik},F_kG_{ij}\}.
\]

For three nonnegative numbers, their squared minimum is at most the average
of their three distinct pair products. After multiplication by `q_iq_jq_k`
and summation, each of those products is the same positive chain

\[
 \Phi_3=F^{\mathsf T}D_qGD_qGD_qF.
\]

Therefore `P_R/lambda_R^3<=4Phi_3`. The positive operator `T=GD_q` satisfies
`TF<=F`, because `F_i<=lambda_R`. Since `Phi_3=w_R^T T^3F<=w_R^TF=V_R`,
we get `J_3<=2/3` exactly. Finally
`U_(X_R)(0,0,0)=2lambda_R>0`, so the `(i,j,k)=(0,0,0)` term proves strict
positivity. This proof involves only positive deterministic sums in the
original spin state, and needs neither SQ nor a current-record limit.

### 6.2 Growing ratios in both directions

From GW4, `mathcal D_R` is nondecreasing and
`mathcal D_(kappa R)<=kappa^15 mathcal D_R`. Apply whole-five-position
Hölder to GWJ2 with the same theta as GW6. At the target radius bR,

\[
 P_R=4j_R\mathcal D_R\le4j_R\mathcal D_{bR},\qquad
 P_{\kappa bR}\le4\mathcal D_{\kappa bR}
              \le4\kappa^{15}\mathcal D_{bR}.
\]

Hence for every `b>=1`, `R>=1`, and `kappa>1`,

\[
 \boxed{j_{bR}\le\kappa^{15(1-\theta)}j_R^\theta,
 \qquad
 j_{bR}\le2^{15/2}j_R^{1/(2b^2-1)}.}
 \tag{GWJ3}
\]

The second inequality uses `kappa=sqrt2`. In particular a vanishing j_R
propagates uniformly to every `1<=b<=b_R` with
`b_R^2=o(log(1/j_R))`. The denominator contains three responses and one
variance; using the Binder power twelve here would be incorrect.

For the backward direction, write the five positions as `x_l=c+y_l`,
`y_1=0`, and set

\[
 \bar y=\tfrac15\sum_{l=2}^5y_l,\qquad
 Q_5(y)=\sum_{l=2}^5|y_l|^2-\tfrac15\left|\sum_{l=2}^5y_l\right|^2
       \ge\tfrac15\sum_{l=2}^5|y_l|^2.
\]

The exact exponent splits as `5|c+bar y|^2+Q_5(y)`. Define
`mathcal W_5(x_1,...,x_5)=W(x_1,x_3,x_4,x_5)W(x_2,x_3,x_4,x_5)` and

\[
 \widetilde P_R=\sum_{y_2,\ldots,y_5}
       \mathcal W_5(0,y_2,y_3,y_4,y_5)e^{-Q_5(y)/(2R^2)}.
\]

This is finite and nondecreasing. The three-dimensional center sum is
`sum_c exp[-5|c+bar y|^2/(2R^2)]`. Applying the proved shifted Gaussian
estimate with `s=R sqrt(2/5)` bounds it between
`e^(-3)(2/5)^(3/2)R^3` and `(2+sqrt(pi))^3(2/5)^(3/2)R^3` whenever
`R>=sqrt(5/2)`. Its upper/lower constant ratio is again H_0. Therefore

\[
 P_r\le H_0(r/R)^3P_R\qquad(R\ge r\ge\sqrt{5/2}).
 \tag{GWJ4}
\]

At `R>=r>=R_0`, GW4b gives
`mathcal D_R/mathcal D_r<=C_lambda^3 C_5(R/r)^11`. Dividing GWJ4 by the
actual normalizers proves

\[
 \boxed{J_3(r)\le C_8(R/r)^8J_3(R),
 \qquad C_8=H_0C_\lambda^3C_5.}
 \tag{GWJ5}
\]

The same inequality holds for j. The translation volume costs only three
powers, regardless of the four relative positions. Without the CT input the
exact Fourier growth bound would instead give power twelve; the stated
power eight uses its actual critical sliding estimate.

### 6.3 The unchanged SQ set, its new neighborhood, and the strength schedule

Now, and only here, choose starting scales `s_n` from the original SQ list.
Concretely, retain the one previously fixed quasirecord constant in
`H(m)=(m+1)^(3/2)G(m e_1)` and the list `s_n=floor(n_n/16)` for which
`H(n_n)>=eta_0>0` and `H(m)<=C_rec H(n_n)` for all `m<=n_n`.
No susceptibility-record set is substituted or intersected with this list.
Assume `s_n->infinity` and `delta_(s_n)->0`, and put
`L_n=log(1/delta_(s_n))`. Neither the existence of such a vanishing branch nor
a gap bound for this fixed SQ list is asserted.

The previously reviewed TE6/TE18 bound, with its peer SB weak-L4 priority,
is `J_3(s_n)<=C_TE exp[-(2/3)L_n]`. Let
`A=max(1,3C_TE/2)`. Thus `j_(s_n)<=min(1,A exp[-(2/3)L_n])`.
For any real `r_n>=R_0`, the following conditions suffice for
`J_3(r_n)->0`:

\[
 \begin{array}{ll}
 r_n\le s_n:& \tfrac23L_n-8\log(s_n/r_n)\longrightarrow+\infty,\\[1mm]
 r_n\ge s_n:& L_n(s_n/r_n)^2\longrightarrow+\infty.
 \end{array}
 \tag{GWJ6}
\]

The first is exactly `L_n-12 log(s_n/r_n)->infinity` after multiplication by
3/2, and follows from GWJ5. The second follows from GWJ3 and
`theta>=1/(2(r_n/s_n)^2)`. If the radius switches sides, impose the
corresponding condition on each infinite side-subsequence.

More explicitly, for any `omega_n->infinity` with `0<omega_n<L_n`, set

\[
 \mathcal I_n=\left[
  \max\{R_0,s_ne^{-(L_n-\omega_n)/12}\},\quad
  s_n\sqrt{L_n/\omega_n}\right].
 \tag{GWJ7}
\]

Then the entire real interval satisfies

\[
 \boxed{\sup_{r\in\mathcal I_n}J_3(r)
 \le\frac{2A}{3}\max\{C_8e^{-2\omega_n/3},
                         2^{15/2}e^{-\omega_n/3}\}
 \longrightarrow0.}
 \tag{GWJ8}
\]

Indeed on the lower half GWJ5 gives
`j_r<=C_8 A exp[-(2/3)L_n+8log(s_n/r)]<=C_8 A exp[-2omega_n/3]`.
On the upper half, theta is at least `omega_n/(2L_n)`. Since `A>=1` and
`theta<=1`, GWJ3 gives
`j_r<=2^(15/2) A exp[-(2/3)L_n theta]<=2^(15/2)A exp[-omega_n/3]`.
Clipping the lower endpoint at R_0 only improves the first inequality.

To identify the observation consequence, on each of these actual real scales
use the original **single-replica** Gaussian record

\[
 Y_{r,i}(t)=\sqrt{t\,w_r(i)/\lambda_r}\,\sigma_i+Z_i,
 \qquad i\in\mathbb Z^3,
\]

with independent standard normal noises independent of the spin state.
Let `P_G(r,t)` be `E(E[X_r|Y_r(t)])^2` and `P_lin(r,t)` the squared norm of
the exact projection onto the closed linear span of this same record. Define
`N(r,t)=P_G(r,t)-P_lin(r,t)>=0`.
The separate [FD manuscript](finite-strength-deletion-energy.md), whose
[complete nonauthor review](review-finite-strength-deletion-energy.md) was
read after its final freeze, proves for every real `r>=1`, `t>0`,

\[
 0\le\frac{N(r,t)}{t^3V_r}\le J_3(r)+2t.
 \tag{GWJ9}
\]

Consequently, for any prescribed positive numbers `tau_n->0`,

\[
 \boxed{\sup_{\substack{r\in\mathcal I_n\\0<t\le\tau_n}}
          \frac{N(r,t)}{t^3V_r}\longrightarrow0.}
 \tag{GWJ10}
\]

This includes every choice `r_n in mathcal I_n` with `r_n->infinity` and
every `t_n->0`, without comparing `t_n` to `log r_n` or to `delta_(s_n)`.
The starting SQ hypothesis supplies only TE's energy estimate; all propagating
radii and their observation records are the original real-scale ones.

The finite-strength inequality is root's separately reviewed FD result.
Its proof first eliminates the current and deleted-density quantities in a
finite graph, then takes the free-box limit at fixed `r,t` and finite
observation set, and finally exhausts the observations in L2. This note's
deterministic source-square limits are also completed at each fixed r before
any scale or strength varies. No infinite-current coupling, rate-uniform
Taylor expansion, or interchange with a scale derivative is added here.

GWJ10 is an upper collapse statement. It does not extend PE's matching
two-sided cubic approximation, an explicit cubic posterior estimator, or
TE's `K_3-J_3` comparison to all real scales. Covering an arbitrary mesh by
these neighborhoods still requires the displayed gap conditions for the
**actual SQ set**. The positive density theorem for the different
susceptibility-record set supplies no such identification.

## 7. A simultaneous positive-measure and record-gap obstruction

The following construction is **not an Ising covariance or spin law**. Its
scope is the scalar Binder and susceptibility constraints specified below:
a common response/variance normalizer with sliding power two, all fixed
normalization jets, raw and centered positive Laplace transforms, positive
bounded defect with the RF derivative inequalities, and strict-record
density and subscale ratios. It obeys them simultaneously but fails the
gap condition in GW15. No G or four-tensor W realizing these functions is
constructed. In particular it is not claimed to satisfy DLR, all spin moment
identities, the original H(r)-based SQ definition, or the J_3/FD relations
of Section 6.

### 7.1 One common susceptibility and normalizer

Let `T_n=3^n`, `n>=1`. Define a continuous piecewise affine function u_0 on the
real line by `u_0(t)=t` for `t<=3`, and on each `[T_n,3T_n]` by

\[
 u_0(t)=
 \begin{cases}
  2t-T_n,&T_n\le t\le2T_n,\\
  3T_n,&2T_n\le t\le3T_n.
 \end{cases}
 \tag{GW21}
\]

These definitions agree at all endpoints. For t>=0, `t<=u_0(t)<=2t`; almost
everywhere `0<=u_0'<=2`. Choose an even nonnegative smooth probability kernel
phi supported in `[-1/10,1/10]`, and let `u=phi*u_0`. Then u is smooth,
`0<=u'<=2`, every higher derivative is uniformly bounded, and for t>=0
`t<=u(t)<=2t` (near zero u=t exactly). On
`[2T_n+1/10,3T_n-1/10]`, it is exactly the constant `3T_n`.

Set, for all R>0,

\[
 \Xi(R)=e^{u(\log R)},\qquad
 V(R)=R^3\Xi(R),\qquad
 D(R)=V(R)^2/R^3=R^3\Xi(R)^2.
 \tag{GW22}
\]

For R>=1 and b>=1 these obey, simultaneously,

\[
 R\le\Xi(R)\le R^2,\qquad
 1\le\Xi(bR)/\Xi(R)\le b^2,
\]
\[
 b^3\le V(bR)/V(R)\le b^5,\qquad
 b^3\le D(bR)/D(R)\le b^7.
 \tag{GW23}
\]

The relation `V=R^3 Xi` is exact, not merely comparability with unrelated
functions. All fixed logarithmic normalization jets are uniformly bounded.
The three ratio bounds in GW23 hold for every R>0 because `0<=u'<=2`
on the whole real line. Only `R<=Xi(R)<=R^2` is restricted to R>=1.
In particular the scalar sliding bound holds with constant one.

Choose any fixed `0<eta<1`, put
`s_j=log_2 Xi(2^j)`, and take the actual strict running records of
`s_j-eta j`. Let E_eta be the union of their half-open dyadic scale intervals.
The scalar hypotheses of the SD counting proof hold with a stronger upper
increment: `0<=s_j-s_(j-1)<=2` and `s_j>=j`. Here is the full counting
argument with that improvement. Set `h_j=s_j-eta j`, `h_0=0`, and
`M_J=max_(0<=j<=J) h_j`. Then `M_J>=(1-eta)J`. Each strict record increases
this maximum by at most `h_j-h_(j-1)<=2-eta`; nonrecords do not increase it.
Thus there are at least `(1-eta)J/(2-eta)` strict records up to J.
Each corresponding dyadic interval has logarithmic length log2, so

\[
 \liminf_{A\to\infty}\frac1{\log A}
       \int_1^A1_{E_\eta}(R)\frac{dR}{R}
 \ge\frac{1-\eta}{2-\eta}>0.
 \tag{GW24}
\]

In particular the good set here is genuinely the record set of the same
susceptibility used in the normalizer.
The usual subscale ratio also holds for this same set. If R belongs to the
record interval `[2^j,2^(j+1))` and `1<=r<=R`, choose
`k=floor(log_2 r)`. For `k<j`, the record property gives
`s_(k+1)-s_j<=-eta(j-k-1)`; monotonicity and the interval endpoints imply
`Xi(r)/Xi(R)<=4^eta(r/R)^eta`. For k=j, monotonicity and `r/R>=1/2`
give the same bound. This checks the deterministic ratio property together
with the quantitative density, not just an unrelated dense subset.

### 7.2 A fixed positive measure with a positive defect on every record scale

Let p(t) equal zero on the union of the open intervals

\[
 J_n=(2T_n+4,3T_n-4),
\]

and equal one elsewhere. Empty initial intervals are harmless. Define a fixed
positive measure on `(0,infinity)` by

\[
 d\mu(v)=c_*D(\sqrt v)\,p(\tfrac12\log v)\,\frac{dv}{v},
\]

where c_*>0 will be chosen small, and set

\[
 F(R)=2+\int_0^\infty e^{-v/R^2}\,d\mu(v),\qquad
 K(R)=R^3F(R),\qquad
 d(R)=\frac{K(R)}{2V(R)^2}=\frac{F(R)}{2D(R)}.
 \tag{GW25}
\]

Near zero `D(s)=s^5`; at infinity `D(s)<=s^7`. Thus the measure has locally
finite polynomial mass and all these Laplace integrals and fixed derivatives
converge. `F=K/R^3` is a positive Laplace transform in `R^(-2)`, with an atom
of mass two at zero. K itself is also a positive Laplace transform, since
`R^3=a^(-3/2)` is one, and products of these positive transforms correspond
to convolution of their positive measures. In particular `K(R)>=2` for R>=1.

For z<=1, GW23 implies `D(R sqrt z)/D(R)<=z^(3/2)`; for z>=1 the ratio is at
most `z^(7/2)`. Substitution `v=R^2z` yields

\[
 \frac{F(R)}{D(R)}\le\frac2{D(R)}+
 c_*\left\{\int_0^1e^{-z}z^{1/2}dz+
                  \int_1^\infty e^{-z}z^{5/2}dz\right\}.
 \tag{GW26}
\]

Choose, for example,
`c_*=[4(1+Gamma(3/2)+Gamma(7/2))]^(-1)`. Since `D(R)>=R^5`, this gives
`0<d(R)<=1` for every R>=2. For the probability measure proportional to
`exp(-v/R^2)dmu(v)`, including F's atom at zero, put `T=v/R^2`. Then
`E exp(T/2)=F(sqrt2 R)/F(R)<=2^(7/2)/d(R)` by GW23 and `F<=2D`.
The explicit Markov-tail integration used for GW9 bounds every moment of T
by `C_j[1+log(C/d)]^j`. The polynomial derivative formula for F and the
bounded reciprocal jets of D therefore prove, for every fixed j,

\[
 |\partial_{\log R}^{\,j}d(R)|
 \le C_jd(R)[1+\log(C/d(R))]^j.
 \tag{GW27}
\]

No derivative of the discontinuous p is taken: p is part of one fixed
positive measure, and its Laplace transform is smooth. The bounded jets of D
handle the normalization. Also `F'>=0` and `D'/D=3+2u'<=7`, with primes in
log R, give the one-sided inequality `d'>=-7d`. The target-normalization
proof of GW7 applies on R>=2, since `V(bR)<=b^5V(R)<=b^6V(R)` and `d<=1`.
The exact centered representation K=R^3F gives
`d(r)<=(R/r)^7d(R)` for `R>=r>=2`. Thus both propagated-window bounds
under discussion hold in this example.

For every sufficiently large R in E_eta, p equals one throughout the interval
`[log R-1,log R+1]`. Here is the complete spacing check. If a dyadic time
`t_j=j log2` belongs to
`[2T_n+1/10+log2,3T_n-1/10]`, both t_j and its predecessor lie on the same
constant plateau of u. Thus `s_j-eta j` strictly decreases at that step and
j cannot be a record. The whole half-open interval attached to a possible
record therefore avoids
`[2T_n+1/10+2log2,3T_n-1/10)`. The unit-neighborhood of J_n is contained
strictly inside this excluded interval, because
`1/10+2log2<3`. This proves the claim.

Restricting the positive integral in GW25 to `v/R^2 in [e^(-2),e^2]` and using
GW23 now gives a fixed c>0 such that

\[
 \boxed{d(R)\ge c>0\quad\hbox{for all sufficiently large }R\in E_\eta.}
 \tag{GW28}
\]

The constant need not depend on R. A lower bound on this fixed compact
integration interval follows, for example, from
`D(R sqrt z)/D(R)>=min(z^(3/2),z^(7/2))`.

### 7.3 Vanishing defects deep in the gaps

Take `R_n=e^(5T_n/2)`. In log coordinates `h=log(s/R_n)`, p vanishes whenever
`-T_n/2+4<h<T_n/2-4`. On the past part, GW23 bounds the D ratio by e^(3h);
on the future part, it bounds that ratio by e^(7h). Since u(5T_n/2)=3T_n,
`D(R_n)=e^(27T_n/2)`. The change of variables `v=R_n^2 exp(2h)` gives
`d(R_n)=1/D(R_n)+c_* integral exp[-exp(2h)] D(R_n exp h)/D(R_n) p(log R_n+h) dh`.
Consequently

\[
 d(R_n)\le e^{-27T_n/2}+\frac{c_*}{3}e^{-3(T_n/2-4)}+
 C\exp\{-\tfrac12e^{T_n-8}\}\longrightarrow0.
 \tag{GW29}
\]

The last bound follows by substituting `z=e^(2h)` in the future tail and
using `integral_A^infinity e^(-z)z^(5/2)dz<=C e^(-A/2)` for A>=1.
Conversely, restricting the past integral to log source positions in
`[2T_n+1,2T_n+2]`, where p=1 and u=3T_n, gives
`d(R_n)>=c' e^(-3T_n/2)`. On that interval the ratio of the D values is
exactly `exp[3h]`, and `exp[-exp(2h)]` is bounded below for all sufficiently
large n, so c'>0 is uniform. Thus

\[
 \log(1/d(R_n))=\tfrac32T_n+O(1).
 \tag{GW30}
\]

Every E_eta scale is at logarithmic distance at least `T_n/2-O(1)` from R_n,
by the plateau exclusion just proved. The preceding good set misses the
backward window in GW15 since `L_n-7(T_n/2-O(1))=-2T_n+O(1)->-infinity`; the following
good set is much farther away than the forward `O(log L_n)` logarithmic
window. Yet the same good set has the positive logarithmic lower density
GW24 and the nonvanishing defect GW28.

This is a simultaneous obstruction, not just two unrelated examples. It
retains one common susceptibility and normalizer, exact monotonicity and
all-ratio growth bounds, all fixed normalization jets, raw and centered
positive Laplace transforms, a uniform finite defect bound, all RF-type
small-defect derivative estimates, and the actual strict-record selection
with its quantitative density. These deterministic inputs alone do not
yield the missing scale intersection. A further actual-Ising relation or a
quantitative record-gap estimate is necessary. The example does not state
that any such gap or vanishing branch occurs in the critical Ising model.
In particular, the example is not a counterexample to the original SQ
selection or to the source-energy and posterior inequalities it does not
realize.

## 8. Peer priority, intake, and continuation boundary

The whole-quadruple positive transform, fixed-ratio propagation, and the
logarithmic derivative damping belong to peer **3.3.8 RF**. The source-square
Poisson technique, uniform shifted Gaussian sums, and strict-record counting
input are explicitly credited to peer **3.3.7 SD** and its classical
antecedents. The actual all-real susceptibility sliding theorem belongs to
peer **3.3.3 CT** and the primary theorem retained there. TE/DE already define
the same cubic square and its bounds; TE's complete review already expands
that square into five source/feature labels for a conditional continuum
limit. This manuscript applies that existing nonnegative square as a fixed
positive Laplace measure for physical-scale propagation. The finite-strength
posterior inequality GWJ9 is the separate new FD theorem, not reproved or
reclaimed here.

The new parts of this manuscript are the target-normalizer comparisons
GW6–GW8 and GWJ3, the four- and five-position centering bounds, the actual
sliding consequences with backward powers seven and eight, the explicit
gap/window criteria and joint response consequence, and the simultaneous
scalar obstruction with sliding power two. Response_frontier22 supplied the
growing-ratio interpolation, translation-center analysis, positive-measure
energy extension and detailed proofs. After reading author version 1, root
supplied the CT refinement from power nine to seven, its corresponding
five-position refinement from twelve to eight, the revised slope-two
obstruction profile, and the proposed SQ-neighborhood/FD combination. Root
and response_frontier22 are therefore coauthors. Their calculations and
source checks are not independent reviews of this new manuscript.
No repository-wide or literature-wide priority claim is made.

The complete pinned proofs and nonauthor reviews read in this branch are:

| Peer | File | Read range and use |
| --- | --- | --- |
| 3.3.8 | `work/retained-joint-flow-batch-04.md` | LF1–507, complete. Adopt RF6–RF22's positive-measure mechanism and source-jet reasoning; its cell and joint-predictor sections are context only. |
| 3.3.8 | `msg/review-retained-joint-flow-batch-04.md` | LF1–224, complete review read. |
| 3.3.7 | `work/scale-density.md` | LF1–358, complete. Adopt the Gaussian sum/Poisson calculation and deterministic counting proof; do not import the heat-bath law into a current law. |
| 3.3.7 | `msg/scale-density-review.md` | LF1–65, complete review read. |
| 3.3.3 | `work/component-containment-and-reflected-hilbert-tails.md` | LF1–243, complete. Adopt CT2–CT4's all-real critical sliding input; the complete-current escape and plane-Hilbert arguments are context. Exact bytes agree between the retained batch-21 snapshot and the new a6b635ee fetch. |
| 3.3.3 | `work/review-component-containment-and-reflected-hilbert-tails.md` | LF1–296, complete review read and newly fetched at the same batch-22 pin. |
| 3.3.7 | `work/cluster-flow.md` | LF1–351, complete. Frontier/context: actual ordinary-FK short-pair variance is `C(r/R)^3`; its mean and the large-cluster compensation remain separate. Not a premise of GW6–GW30. |
| 3.3.7 | `msg/cluster-flow-review.md` | LF1–116, complete review read. |
| 3.3.6 | `work/batch10-trace-spatial-compatibility.md` | LF1–121, complete. Frontier/context: bounded trace on the original ball forces vanishing signal; not a premise of this note. |
| 3.3.6 | `msg/batch10-trace-spatial-review.md` | LF1–72, complete review read. |

All three peers' ENTRY files and their latest pinned reports were read in full.
The selected earlier 3.3.6 `work/weak-allocation-observation.md` was also read
LF1–377 for overlap awareness; its review was not newly read, and none of its
formulas is an adopted premise. It observes **q=sigma tau** through BSCs and
leaves its own uniform even posterior estimate WA0 open. It does not establish
a new theorem about the single-replica Gaussian spin posterior.

Own RC was read LF1–180 for the exact existing SQ definition and original
Gaussian convention. The following own-unit inputs were also read completely
for the final version:

| Input | Fresh complete reading and use |
| --- | --- |
| `work/single-positive-component-capacity.md` and `work/review-single-positive-component-capacity.md` | LF1–329 and LF1–206. Adopt the existing same-SQ floor SPC6 in GW20; its native path/IB ancestry remains credited. |
| `work/three-pin-response.md` and `work/three-pin-review.md` | LF1–398 and LF1–332. Adopt TE1/TE4/TE6/TE17–TE18 for the original energy and the same-SQ weak-L4 upper bound; the remaining material is scope and normalization context. |
| `work/deletion-energy-response.md` and `work/deletion-energy-review.md` | LF1–371 and LF1–284. Adopt the all-real Gaussian maximum and DE25 normalization, directly reconstructed in Section 6; the original current interpretation and fixed-scale limits are retained at their stated scope. |
| `work/finite-strength-deletion-energy.md` and `work/review-finite-strength-deletion-energy.md` | LF1–273 and LF1–197, exact final batch-22 author and nonauthor freezes. Adopt FD1/FD24 for GWJ9, with its complete finite-graph/source/observation passage. These two new files were not present at the initial main pin. |

The FD main is 16779 bytes, Git blob
`8f3f6ab6b46b35a64af11e5e6fbd081345caed0f`, SHA256
`edcbd10879e669e1113897d7c43952dd7c10571640b96983a50cfb8d168b2f6a`.
Its separate source_audit22 review is 17647 bytes, Git blob
`834f036b6f95953ffa7b67fc8861ce03a9e1498e`, SHA256
`e5058b11bf9957be2eb6d7e1e3c24340cd0c03069f5af27572a79083be4ea0f8`.
That review certifies FD, not the present growing-scale argument.

The first author version was preserved unchanged in the scratch
`batch22-response-growing-scale-v1.freeze.md` with a separate identity record
before the CT/J_3 revisions. Its general power-nine estimate remains valid,
but that retired version is not the final review subject. No mathematical
enumeration, simulation, density quadrature or old checker execution was used
for this note. Metadata programs count bytes/LF and verify hashes only.

This branch does not claim a fresh full audit of all primary or repository
ancestors named by the adopted texts. Exact bytes, Git blobs, SHA256 hashes,
source pin or new author freeze, local copies, and explicit read ranges are in
`batch22-response-source-manifest.json`; raw connector responses and the three
complete nontruncated peer trees are preserved separately.

The full original problem remains open. The useful next quantitative input is
an actual SQ gap bound meeting GW15 or GWJ6, according to which direction is
needed, or another actual critical relation excluding the scalar freedom in
Section 7. Positive density of the distinct susceptibility records, or
ordinary-FK short-pair fluctuation concentration by itself, does not supply
that input. Neither the original fixed-power/full-real-mesh/non-Gaussian/
OS/Möbius conjunction nor a positive native or cubic amplitude is closed.
