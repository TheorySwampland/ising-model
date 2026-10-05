# One macroscopic readout: unrestricted Lee--Yang prediction is cubic to leading order

Research date: 2026-10-05. Read starting remote main: `13dd076454dc9e519a0391ea51cf6e96500388d8`. Original obligation investigated: O3. This is a bounded calibration of a proposed response mechanism, not a positive critical fourth-defect theorem. Only the pro unit is writable; the predecessor is read-only. The preceding cubic spatial evidence is retained and its pending front overlay is reconciled separately.

Unrestricted prediction of ONE variance-normalized positive Ising smear from a Gaussian-noise readout has a universal small-fourth-defect asymptotic. At any fixed compact interval of positive finite signal-to-noise ratios, its advantage over the best linear estimator is `(2/3) s^3/(1+s)^5 delta^2 + O(delta^3)`. Its best cubic estimator captures this to an absolute error `O(delta^3)`, even though the posterior ranges over all measurable functions. The constants are uniform over source supports, coupling graphs and Lee--Yang laws. No i.i.d. decomposition of the Ising source is assumed.

This settles an ALL-DEGREE question only after spatial compression to a single scalar. It does not bound the many-coordinate posterior in the preceding spatial notes. A bounded-strength scalar experiment cannot amplify a vanishing defect beyond its square. Independent weighted spins make the `O(delta^3)` beyond-cubic order sharp; a separate high-signal example shows why diverging strengths are excluded. All five original obligations remain open.

Edgeworth expansions of Fisher information and Gaussian-channel score identities are established methods, not claimed new. The proof below reconstructs a uniform, defect-parametrized version from the Lee--Yang product, without an i.i.d. central limit assumption. The external product input and background literature are distinguished in [the source record](../input/sources/scalar-lee-yang-posterior-calibration.json).

## 1. Exact experiment and theorem

Let X be symmetric, have variance one, and be of Lee--Yang type: it has some Gaussian exponential moment, and its entire moment generating function has only imaginary zeros. Positive weighted sums of finite zero-field pair-ferromagnetic Ising spins, divided by their standard deviation, are examples. Fixed finite-source marginals of the specified infinite free state are examples as well, as explained in Section 6.

Define

\[
 \delta=-\kappa_4(X)/2=(3-E X^4)/2,\qquad k_6=\kappa_6(X).
 \tag{1}
\]

The Lee--Yang product implies `0<=delta<=1`; the lower endpoint is exactly the standard Gaussian law in this class. For independent Z~N(0,1), observe Y_s=sqrt(s) X+Z and put

\[
 \mathcal N_s(X)=E\left|E[X\mid Y_s]-\frac{\sqrt s}{1+s}Y_s\right|^2.
 \tag{2}
\]

This is the improvement over the best linear predictor of the SAME X. Let Gamma_3(X;s) be the improvement achieved by its optimal polynomial estimator of degree at most three, with the same linear baseline. All estimators here use only Y_s; they do not have access to individual spins.

**Theorem.** For each `0<s_0<T<infinity`, constants C and delta_0>0 depending only on this interval satisfy, whenever `0<delta<=delta_0`, uniformly for `s_0<=s<=T`,

\[
 \boxed{\left|\mathcal N_s(X)-\frac23\frac{s^3}{(1+s)^5}\delta^2\right|
          \le C\delta^3,\qquad
        0\le\mathcal N_s(X)-\Gamma_3(X;s)\le C\delta^3.}
 \tag{3}
\]

In particular Gamma_3/N=1+O(delta), uniformly on the interval. The Gaussian delta=0 case has both gains zero. By increasing constants away from delta=0, (3) also gives a two-sided comparison `c delta^2<=N_s<=C delta^2` for every law in the class on this fixed strength interval. An explicit valid lower coefficient, at each s>0, is `(4/15)s^3/(1+s)^5`.

If the fixed interval contains 3/2 in its interior, then

\[
 \boxed{\sup_{s_0\le s\le T}\mathcal N_s(X)
       =\frac{72}{3125}\delta^2+O(\delta^3).}
 \tag{4}
\]

Any maximizers on that interval tend to 3/2 as delta tends to zero. This is NOT a global optimization over strengths diverging with the model.

## 2. The zero product supplies a uniform higher-cumulant scale

Newman--Wu, arXiv:1708.08820v3, Proposition 13, gives

\[
 M(z):=E e^{zX}=e^{b z^2}\prod_j(1+a_j z^2),\qquad
 b\ge0,\quad a_j>0,\quad b+\sum_j a_j=\frac12.
 \tag{5}
\]

An empty product is allowed. Zero multiplicities are counted; no truncation to the closest zero occurs. Expanding the logarithm at the origin yields

\[
 \delta=6\sum_j a_j^2,\qquad
 k_6=240\sum_j a_j^3,\qquad
 |\kappa_{2m}(X)|=\frac{(2m)!}{m}\sum_j a_j^m\ (m\ge2).
 \tag{6}
\]

Therefore, for m>=2,

\[
 a_*:=\sup_j a_j\le\sqrt{\delta/6},\qquad
 \sum_j a_j^m\le(\delta/6)^{m/2},\qquad
 0\le k_6\le\frac{40}{\sqrt6}\delta^{3/2}.
 \tag{7}
\]

Also `M(t)<=exp(t^2/2)` for real t, since log(1+a_j t^2)<=a_j t^2. Indeed this upper bound holds coefficientwise in t^2, so `E X^(2m)<=(2m-1)!!`. The lower bound EX^4>=1 gives delta<=1. If delta=0, all a_j vanish and (5) is exp(z^2/2).

For `a_* |z|^2<=1/2`, the convergent logarithm with value zero at the origin satisfies

\[
 \log M(z)=\frac{z^2}{2}-\frac{\delta z^4}{12}
                 +\frac{k_6 z^6}{720}+E_8(z),
 \qquad |E_8(z)|\le C\delta^2|z|^8.
 \tag{8}
\]

To see the remainder, bound each logarithmic power-series tail after its cubic term by `|a_j z^2|^4/[4(1-a_*|z|^2)]`, sum, and use (7) with m=4. If the terms beyond z^2 in (8) have modulus at most a fixed constant, exponentiation gives

\[
 \left|M(z)e^{-z^2/2}
       -\left(1-\frac{\delta z^4}{12}+\frac{k_6z^6}{720}\right)\right|
 \le C\delta^2(|z|^8+|z|^{12}).
 \tag{9}
\]

The fourth-degree square is O(delta^2|z|^8); the sixth-degree square is O(delta^3|z|^12). Constants in (7)--(9) do not depend on the distribution. Keeping the sixth term will matter: its derivative is orthogonal to the leading cubic Hermite term.

## 3. Relative density and score: local expansion with global tail control

Write

\[
 r=\frac{s}{1+s},\quad \nu=1-r,\quad
 W=\frac{Y_s}{\sqrt{1+s}}=\sqrt r X+\sqrt\nu Z.
 \tag{10}
\]

W has variance one. On the stated strength interval, r stays strictly positive and nu is bounded below. Let p_r be its strictly positive density, phi the standard Gaussian density, and R_r=p_r/phi. Probabilists' Hermite polynomials are denoted H_j, with `E H_j(Z)H_k(Z)=j! 1_(j=k)`.

We prove the following uniform estimates on `|w|<=L_delta`, with
`L_delta=sqrt(20 log(1/delta))`, for sufficiently small delta:

\[
 \begin{split}
 R_r(w)&=1-\frac{\delta r^2}{12}H_4(w)
                   +\frac{k_6r^3}{720}H_6(w)+e_r(w),\\
 R_r'(w)&=-\frac{\delta r^2}{3}H_3(w)
                   +\frac{k_6r^3}{120}H_5(w)+e_r'(w),\\
 |e_r(w)|+|e_r'(w)|&\le C_T\delta^2(1+|w|^{13}).
 \end{split}                                                   \tag{11}
\]

Here the derivative bound is obtained from the same integral as the function bound; differentiating a bare error notation would not justify it.

### Shifted Gaussian inversion

The entire moment generating function of W is
`F_r(z)=exp(nu z^2/2) M(sqrt(r)z)`. For real theta, Gaussian inversion gives

\[
 p_r(w)=\frac1{2\pi}\int_{\mathbb R}
        e^{-(\theta+it)w}F_r(\theta+it)\,dt.
 \tag{12}
\]

For the bounded Ising sources this follows directly by completing the Gaussian square and Fubini. The same argument works for the stated Lee--Yang class because of the real sub-Gaussian bound. The integral and its w derivative are absolutely integrable. Set theta=w after differentiating when necessary. Then

\[
 |e^{-(w+it)w}F_r(w+it)|
 \le e^{-w^2/2}e^{-\nu t^2/2},
 \tag{13}
\]

using `|M(sqrt(r)(w+it))|<=M(sqrt(r)w)<=exp(rw^2/2)`. The inverse integral for `p_r'+w p_r` has the additional factor `-it`. This fixes both the tail domination and the score derivative.

Split (12) at `|t|=delta^(-1/16)`. On the inner part and `|w|<=L_delta`, the hypotheses of (8)--(9) hold uniformly once delta is small. Multiplying the error in (9) by the remaining Gaussian factor gives the integrable bound
`C delta^2 e^(-w^2/2) e^(-t^2/2)(|w+it|^8+|w+it|^12)`.
For the derivative use the additional |t| factor. Its integrals are bounded by `C delta^2 phi(w)(1+|w|^13)`. The omitted tails of the true and comparison integrals are, after division by phi(w), bounded by a fixed polynomial times `exp(-c_T delta^(-1/8))`; this is smaller than any required power of delta. Integrating z^4 and z^6 in the Gaussian comparison produces H_4 phi and H_6 phi, respectively. This proves (11).

In particular, on this window,

\[
 \frac12\le R_r(w)\le\frac32,
 \quad |R_r(w)-1|\le C_T\delta(1+|w|^{13})
 \tag{14}
\]

for small delta. Only the first bound is used pointwise; the polynomial second bound is integrated against phi below.

### Exact score identity and the tails of the actual loss

Gaussian differentiation gives, exactly,

\[
 E[X\mid W=w]-\sqrt r\,w
       =\frac{\nu}{\sqrt r}\frac{R_r'(w)}{R_r(w)},\qquad
 \mathcal N_s(X)=\frac{\nu^2}{r}
           \int\frac{R_r'(w)^2}{R_r(w)}\phi(w)\,dw.
 \tag{15}
\]

This is the usual Gaussian-channel score identity, derived by differentiating its convolution density. The normalization is important: the factor is nu^2/r for standardized W. It is not an assertion about the unsmoothed prior density, which may be discrete.

A local relative-density expansion by itself does not permit division by p_r over the entire line. We instead bound the ACTUAL loss outside the window. Put m(W)=E[X|W]. Conditional Jensen and Cauchy--Schwarz give

\[
 E[m(W)^2 1_{|W|>L}]
 \le E[X^2 1_{|W|>L}]
 \le\sqrt{EX^4}\sqrt{P(|W|>L)}
 \le\sqrt6 e^{-L^2/4}.
 \tag{16}
\]

W is also variance-proxy-one sub-Gaussian by independence in (10). Its truncated second moment is at most `C(1+L^2)e^(-L^2/2)`. Equations (2), (10), (16) imply

\[
 E[(m(W)-\sqrt rW)^2 1_{|W|>L}]
       \le C(1+L^2)e^{-L^2/4}.
 \tag{17}
\]

At L=L_delta this is O(delta^4), after enlarging a constant. It is uniform in the law and in the fixed strength interval. Thus small or atypical likelihood denominators have not been ignored.

On the central window insert (11) into (15). The cross integral of H_3 and H_5 vanishes on the full Gaussian line; replacing the window by the line incurs only an O(delta^3) tail error. The square of the H_5 coefficient is O(k_6^2)=O(delta^3). Cross terms with e_r' are O(delta^3), by its polynomial bound and Gaussian integrability. Replacing 1/R_r by 1 costs O(delta^3), using (14) and the same polynomial estimates. Consequently

\[
 \int\frac{R_r'^2}{R_r}\phi
       =\frac{\delta^2 r^4}{9}\,E H_3(Z)^2+O_T(\delta^3)
       =\frac23\delta^2 r^4+O_T(\delta^3).
 \tag{18}
\]

Equation (17) justifies the integral outside the central window, through (15). Multiplication by nu^2/r proves the first assertion of (3). Merely dropping the sixth-order term before this calculation would give the weaker O(delta^(5/2)) estimate; its Hermite orthogonality is the reason the displayed O(delta^3) is valid.

## 4. An exact cubic formula and a sharp beyond-cubic order

The best cubic subspace is span{W,W^3}, since even polynomials are orthogonal to X. The cubic direction orthogonal to W is
`P=W^3-(3-2 delta r^2)W`. Direct moment-cumulant expansion gives

\[
 EP^2=6-18\delta r^2+r^3k_6-4\delta^2r^4,
 \quad E[(X-\sqrt rW)P]=-2\delta\nu r^{3/2}.
\]

The Gaussian convolution density makes EP^2 strictly positive. Thus

\[
 \boxed{\Gamma_3(X;s)=
 \frac{4\delta^2\nu^2r^3}
      {6-18\delta r^2+r^3k_6-4\delta^2r^4}.}               \tag{19}
\]

By (7) this equals `(2/3)delta^2 nu^2 r^3+O(delta^3)`. Since Gamma_3<=N, the second assertion of (3) follows. The explicit lower coefficient stated after (3) follows from `EP^2<=EW^6<=15`. The uniform upper comparison for all delta extends the small-delta bound by `N<=1` on `delta>=delta_0`.

The function `(2/3)s^3/(1+s)^5` has its unique maximum at s=3/2, with value 72/3125. Continuity of the finite-noise risk and uniformity of (3) prove (4) and the maximizer statement. No maximization over s leaving the fixed interval is involved.

The O(delta^3) order for the additional information in degrees above three is not generally improvable to o(delta^3). To calibrate, first take

\[
 X_\epsilon=\sqrt{1-\epsilon^2}\,G+\epsilon\sigma,
 \qquad G\sim N(0,1),\quad P(\sigma=\pm1)=1/2,
 \tag{20}
\]

independently. This is Lee--Yang, with delta=epsilon^4 and k_6=16 epsilon^6. Let Gamma_5 be the best degree-five improvement over the linear estimator. At every fixed s>0, finite moment/Gram algebra gives

\[
 \boxed{\lim_{\epsilon\downarrow0}
 \frac{\Gamma_5(X_\epsilon;s)-\Gamma_3(X_\epsilon;s)}{\epsilon^{12}}
       =\frac{32}{15}\nu^2 r^5>0.}                       \tag{21}
\]

Here is the leading calculation. For H_5(W), its covariance with X-sqrt(r)W is `nu r^(5/2) k_6`. Its covariance with the cubic direction is O(epsilon^4), so projecting off that direction changes this source covariance by O(epsilon^8). Its residual variance tends to `E H_5(G)^2=120`. Squaring the leading `16 nu r^(5/2)epsilon^6` term proves (21). This argument uses actual polynomial projections, not the coefficient of a posterior Taylor expansion.

A bounded positive-source Ising version replaces the Gaussian term in (20) by a sum of n=m^12 independent fair spins with coefficient `sqrt((1-m^(-2))/n)`, and sets epsilon=1/m. Then variance is exactly one,
`delta=m^(-4)+O(m^(-12))`, `k_6=16m^(-6)+O(m^(-24))`, and all higher cumulants needed for (21) have the same leading orders. Independent-cumulant addition and the same finite Gram calculation prove (21) along this sequence. These are legitimate zero-coupling ferromagnetic Ising sources, not the critical cubic lattice. They demonstrate sharpness of the UNIFORM scalar theorem only.

## 5. Two necessary scope guards

**Fourth matching without Lee--Yang is insufficient.** The symmetric law assigning mass 2/3 to 0 and 1/6 to each of +/-sqrt(3) has variance one and fourth moment three, but sixth cumulant -6. It is sub-Gaussian with variance proxy one: its even moments are `3^(m-1)` for m>=1, bounded by `(2m-1)!!` by induction. It is not Lee--Yang, since its mgf `(2+cosh(sqrt(3)z))/3` has zeros off the imaginary axis. Its cubic advantage is zero and its degree-five advantage is strictly positive. The exact checker gives the rational value at s=1. Thus neither symmetry, sub-Gaussianity nor matching four moments alone proves (3).

**Diverging strength can resolve the source's microscopic lattice.** Let `X_n=n^(-1/2)sum_(j=1)^n sigma_j` for independent fair spins, so delta_n=1/n. Its support spacing is 2/sqrt(n). Take s_n=n log(n). Round `Y_(s_n)/sqrt(s_n)` to this lattice, clipping at the support endpoints. This estimator is exact whenever `|Z|<sqrt(s_n/n)`. Everywhere else its squared error is at most `4Z^2/s_n`. Hence

\[
 \operatorname{mmse}(X_n\mid Y_{s_n})
 \le\frac4{s_n}E[Z^2 1_{|Z|\ge\sqrt{\log n}}]=o(s_n^{-1}).
\]

The linear mean-square error is exactly 1/(1+s_n), so

\[
 \boxed{\mathcal N_{s_n}(X_n)\sim\frac1{n\log n}
              \gg\delta_n^2.}                           \tag{22}
\]

This is a bounded positive Ising source, and its standardized macroscopic law tends to Gaussian. The strength condition in (3) is essential. Formula (4) must not be called a global optimal strength for all possible n-dependent experiments.

## 6. Actual critical-state scope and research consequence

For a fixed finite nonnegative source w in the specified critical infinite FREE state, first exhaust by finite free boxes. Its bounded local moment generating functions converge locally uniformly; ordinary weighted Lee--Yang and Hurwitz give the same property in the limit. Its nonzero variance permits standardization. The source has bounded support as a random variable, so it is in the class used above. Hidden spins are never removed or replaced by a source-sized free box.

Now take any fixed nonzero f>=0 in C_c^infinity(R^3), put `M_N=sum f(x/N)sigma_x`, `V_N=E M_N^2`, and `X_N=M_N/sqrt(V_N)`. At EVERY N with delta_N(f) sufficiently small, (3) applies to

\[
 Y_{N,s}=\sqrt{s}\,X_N+Z,
 \qquad\delta_N(f)=-\kappa_4(M_N)/(2V_N^2).
 \tag{23}
\]

There is no inner-scale exponent, selected subsequence, covariance tangent or additional Hilbert--Schmidt premise in this finite estimate. If delta_N tends to zero along any sequence, the uniform asymptotic applies on that sequence. It does not prove that this antecedent occurs. A finite nonzero delta already gives a positive cubic response, but this is not a scale-uniform positive lower bound as N grows.

The normalization in (23) is the exact one-source variance. It is not the unknown pure-power normalization in the original CFT problem. Nor is Y_(N,s) the vector of independent noisy spins: it is ONE coarse readout. Discarding microscopic outputs changes both the conditional predictor and the best linear baseline, so a nonlinear advantage for this coarse experiment cannot be transferred to the full experiment by bare data processing. The preceding cubic-spatial theorem controls many-index cubic kernels under its own assumptions; this scalar theorem controls all degrees after spatial compression. Neither contains the other.

This result closes the scalar higher-degree amplification proposal at fixed strength: even the best unrestricted predictor has only a squared-defect response, with an asymptotically cubic leading estimator. It provides no independent lower bound on delta_N, no general sixth-point spatial minimum, no complete many-coordinate posterior theorem beyond the existing scope, and no normalization/uniqueness/conformal conclusion. The next original-target step must involve an independently positive macroscopic mixed response, a new higher-order SPATIAL estimate, or native-current geometry. Repeating scalar polynomial orders or optimizing (4)'s constant is not prioritized.

## 7. Verification boundary

The standalone checker evaluates exact rational moments of finite positive Ising sources and noisy-output polynomial Gram matrices through degree nine. It checks (19) against independent projection, the source/noise cumulant conventions, zero-mass power inequalities, Gaussian Hermite orthogonality, and the leading sharpness calculation (21) symbolically. It retains the non-Lee--Yang fourth-matching counterexample and exact algebra underlying the rounding guard. Finite projections do not certify the all-measurable posterior: that step is the contour, denominator and actual-loss-tail proof in Section 3.

Exploratory floating-point quadrature of binomial mixtures was used only as a diagnostic and is not part of the exact-check report or a proof dependency. An earlier deterministic-phase search produced no certified result and is not registered. The source record credits the Lee--Yang product and relevant Fisher/Edgeworth literature. No independent-agent, proof-assistant or literature-priority certification is claimed. The live metadata update keeps every original obligation open and retains the CJN quarantine.
