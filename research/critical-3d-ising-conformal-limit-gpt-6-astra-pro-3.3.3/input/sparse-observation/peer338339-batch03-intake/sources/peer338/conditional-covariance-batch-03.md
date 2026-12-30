# The predictor and its remaining variance budget

Unit: **Ising 3.3.8**. Batch 03. Research date: 2026-10-08 UTC.

**Status.** This note proves joint constraints on the actual grid predictor and conditional covariance of a nonnegative reference source in the prescribed critical state. The main bound controls the predictor on records where the conditional variance nearly exhausts the original variance. It does not establish self-averaging of that conditional variance, a sign for its covariance with the squared predictor, or convergence of the retained physical-scale law.

The unit's `ENTRY.md`, `input/problem.md`, and `input/README.md` were reread in full. The original non-Gaussian conformal full-sequence problem remains the target.

## 1. Exact model, input and source boundary

Fix the nonnegative smooth compact reference `psi` used for the original variance normalization. For every real `L>=2`, set

\[
 X=\Gamma_L^{-1}\sum_x\psi(x/L)\sigma_x,
 \qquad \mathbb EX=0,\quad \mathbb EX^2=1.
 \tag{CQ1}
\]

Let `r` be an integer, `2<=r<=floor L`, and reveal the original grid `mathcal F_r`. Define

\[
 P=\mathbb E[X\mid\mathcal F_r],\qquad
 Q=\operatorname{Var}(X\mid\mathcal F_r),\qquad D=1-Q.
 \tag{CQ2}
\]

The source is nonnegative throughout this note. Neither a unit variance budget nor the following sharp global moment bound is claimed for an arbitrary signed probe normalized by its own variance.

The inputs are the independently reviewed batch-02 [`cell-gaussianization.md`](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/cell-gaussianization.md), the finite-cell signed-field covariance comparison proved and sourced there, and the nonnegative-source Ising pairing bound. The latter gives the exact normalized Gaussian MGF ceiling

\[
 \mathbb E e^{tX}\le e^{t^2/2},\qquad t\in\mathbb R,
 \tag{CQ3}
\]

by expanding its even moment series. The source is bounded at each fixed `L`, so the expansion and the critical-state passage involve no large-source limiting interchange.

The batch-03 source-response investigator independently established the all-real conditional-pressure estimate used below; its full argument is reproduced in Section 2 to fix its constant and scope. That pressure estimate is credited to [`source-response-batch-03.md`](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/source-response-batch-03.md), frozen SHA-256 `517cc4ab0a11c95ec9b17673245382989471cd91dcd3650ac90fec102783037d`, not claimed as a new result of this branch. The new deductions here are the joint variance-budget kernel, the near-boundary joint tail and moment bound, the signed fourth budget, and their limitations.

For scoped peer intake, both complete texts `fk-fourth-geometry.md` and `cmr-source-sufficiency.md` in unit 3.3.6 were read at frozen remote main `dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef`. Their Git blobs are respectively `ba88f645fb378c56c22c4420c8fd65858e53e2f3` and `16b1911fc492eb0e9b67488e4faefc6bedf27836`. Their relevant source variables condition on a two-replica allocation and colored FK/CMR observation. Those are not the original one-replica spin-grid record in (CQ2). No identification of their even source variance with `Q` is made, and no theorem from those texts is an additional proof input here. Their complete conditional-kernel dependency chain was therefore not re-audited unnecessarily.

## 2. A variance ceiling already follows directly, and an all-real pressure remainder

First record a fact which must not be presented as a new tail theorem. Positivity of `psi`, the cell covariance domination, and nonnegativity of `G` give, **for every grid configuration**,

\[
 \begin{aligned}
 0\le Q
 &=\Gamma_L^{-2}\sum_C\sum_{x,y\in C}
         \psi(x/L)\psi(y/L)Q_C(x,y)\\
 &\le\Gamma_L^{-2}\sum_C\sum_{x,y\in C}
         \psi(x/L)\psi(y/L)G(x-y)\le1.
 \end{aligned}
 \tag{CQ4}
\]

Thus `0<=D<=1` deterministically. Any upper-tail estimate above `Q=1` would be redundant. Total variance also gives

\[
 \mathbb EP^2=\mathbb ED,
 \qquad
 \mathbb Ee^{tP}\le\mathbb Ee^{tX}\le e^{t^2/2}.
 \tag{CQ5}
\]

The second assertion is conditional Jensen. Grid spin flip sends `(P,D)` to `(-P,D)` in law.

For a cell put

\[
 U_C=\Gamma_L^{-1}\sum_{x\in C}\psi(x/L)(\sigma_x-m_x),
 \qquad
 a_C=\chi_r\Gamma_L^{-2}\sum_{x\in C}\psi(x/L)^2,
 \tag{CQ6}
\]

and define the deterministic quantities

\[
 S=\sum_Ca_C^{3/2},\qquad \lambda=\tfrac23 S,
 \qquad q=\chi_r/\chi_{\lfloor L\rfloor},\quad \rho=r/L.
 \tag{CQ7}
\]

The batch-02 cell proxy gives

\[
 \sum_Ca_C\le Cq,\qquad \max_Ca_C\le Cq\rho^3,
 \qquad S\le Cq^{3/2}\rho^{3/2}.
 \tag{CQ8}
\]

For every real source tilt within a cell, the covariance Schur bound is still `a_C`. Consequently the centered tilted variable is subgaussian with variance proxy `a_C`. Its variance is at most `a_C`, and integrating its subgaussian tail gives a fourth centered moment at most `16 a_C^2`. Cauchy--Schwarz therefore bounds its absolute third centered moment by `4 a_C^(3/2)`. This holds for every real tilt, with the same constant.

Let

\[
 K(t)=\log\mathbb E[e^{tX}\mid\mathcal F_r].
\]

Conditional independence of cells and their exact third-cumulant formula imply `|K'''(t)|<=4S` for every real `t`. Taylor's formula about zero, using `K'(0)=P` and `K''(0)=Q`, proves the source investigator's bound

\[
 \boxed{
 |K(t)-tP-\tfrac12t^2Q|\le\lambda|t|^3,
 \qquad t\in\mathbb R.}
 \tag{CQ9}
\]

Every sum is finite for the compact reference at fixed `L`. The bound is pathwise in the revealed grid and has no hidden constant depending on `t`. It is a conditional-pressure estimate, not merely an unconditional characteristic-function approximation.

## 3. A native joint exponential constraint

Use the lower bound in (CQ9) and then the exact global ceiling (CQ3):

\[
 \mathbb E\exp(tP+\tfrac12t^2Q)
 \le e^{\lambda|t|^3}\mathbb Ee^{tX}
 \le e^{t^2/2+\lambda|t|^3}.
\]

Equivalently,

\[
 \boxed{
 \mathbb E\exp(tP-\tfrac12t^2D)
 \le e^{\lambda|t|^3},\qquad t\in\mathbb R.}
 \tag{CQ10}
\]

This relates the actual predictor to the *remaining* variance budget `D=1-Q`. It is not an assertion that `P`, conditionally on `D`, has Gaussian MGF at variance `D`; only the displayed joint expectation is bounded.

There is a useful positive integral certificate at every finite scale. For any `a>0` define

\[
 \mathcal K_{\lambda,a}(p,d)
 =\sqrt{\frac a{2\pi}}
    \int_{\mathbb R}
      \exp\left(tp-\tfrac12(a+d)t^2-\lambda|t|^3\right)dt.
 \tag{CQ11}
\]

Then

\[
 \boxed{\mathbb E\mathcal K_{\lambda,a}(P,D)\le1.}
 \tag{CQ12}
\]

The kernel is finite and nonnegative. Multiply (CQ10) by
`sqrt(a/(2pi)) exp(-a t^2/2-lambda |t|^3)`, integrate, and apply Tonelli. The right side is the standard normalized Gaussian integral. This proves (CQ12).

Keeping the cubic damping in (CQ11) matters: directly integrating `exp(lambda |t|^3)` against any nondegenerate Gaussian gives infinity when `lambda>0`. An undamped finite-scale Gaussian integral would be an invalid strengthening.

## 4. Near the variance-budget boundary, the predictor is small

For `s>0`, `0<=delta<=1`, and `t>=0`, apply (CQ10) separately to the two signs of `P`. On the event `|P|>=s, D<=delta`, one obtains

\[
 \boxed{
 \mathbb P(|P|\ge s,\ D\le\delta)
 \le2\inf_{t\ge0}
       \exp\left(-ts+\tfrac12\delta t^2+\lambda t^3\right).}
 \tag{CQ13}
\]

For positive `delta,lambda`, choose

\[
 t=\min\left\{\frac{s}{2\delta},
               \sqrt{\frac{s}{4\lambda}}\right\}.
\]

Both positive terms in the exponent are then at most `st/4`. Thus

\[
 \boxed{
 \mathbb P(|P|\ge s,\ D\le\delta)
 \le2\exp\left[-\tfrac14
       \min\left\{\frac{s^2}{\delta},
                   \frac{s^{3/2}}{\sqrt\lambda}\right\}\right].}
 \tag{CQ14}
\]

Zero parameters use their evident limiting convention, or follow directly from (CQ13). The right side may of course be capped by one.

Integrating the joint tail gives, for every fixed `p>0`,

\[
 \boxed{
 \mathbb E\bigl[|P|^p\mathbf1_{\{D\le\delta\}}\bigr]
 \le C_p\left(\delta^{p/2}+\lambda^{p/3}\right)
 \le C_{p,\psi}\left(\delta^{p/2}
                         +q^{p/2}\rho^{p/2}\right).}
 \tag{CQ15}
\]

Indeed `exp(-min(u,v))<=exp(-u)+exp(-v)`, and the two tail integrals have scales `sqrt(delta)` and `lambda^(1/3)`. In particular,

\[
 \boxed{
 \mathbb E[P^2\mathbf1_{\{Q\ge1-\delta\}}]
 \le C_\psi\left(\delta+\frac{\chi_r}{\chi_{\lfloor L\rfloor}}
                                      \frac rL\right).}
 \tag{CQ16}
\]

All quantities here are from the original critical state and use its same-law normalizer. The estimate concerns records in a small layer below the deterministic variance ceiling. In many finite-scale situations the exact event `Q=1` is already empty; the meaningful new statement is the bound on a shrinking **neighborhood** of that ceiling, not an upper-tail bound above it.

### Why the elementary positivity facts alone do not supply this bound

The facts `0<=D<=1`, `EP^2=ED`, and a subgaussian marginal for `P` do not imply (CQ15). For example, let `D` be zero or one with equal probabilities, take `P=+1` or `-1` fairly when `D=0`, and `P=0` when `D=1`. These three elementary properties hold, but `E[P^2 1_(D=0)]=1/2`. The example is not an Ising construction; it demonstrates why the joint conditional-pressure input is doing additional work.

Even adding a fourth-moment budget is insufficient in general. Take `P` symmetric, with `P^2=1/4,D=0` with probability `1/4`, and `P^2=11/12,D=1` with probability `3/4`. Then `EP^2=ED=3/4`, `|P|<1`, and

\[
 \mathbb E[P^4-6P^2D+3D^2]=-\frac{59}{48}<0,
\]

but the predictor is still nonzero on `D=0`. It violates (CQ10) with `lambda=0` at large real sources. The full real-source constraint carries information beyond its fourth coefficient.

## 5. A signed mixed fourth budget in the original state

There is also a direct four-point statement with a controlled finite-scale error. Let

\[
 T_3=\sum_C\kappa_3(U_C\mid\mathcal F_r),\qquad
 T_4=\sum_C\kappa_4(U_C\mid\mathcal F_r).
 \tag{CQ17}
\]

The same centered moment estimates give deterministically

\[
 |T_3|\le4S,\qquad
 |T_4|\le19\sum_Ca_C^2
          \le Cq^2\rho^3.
 \tag{CQ18}
\]

The constant `19` uses `|kappa_4|<=E U_C^4+3(Var U_C)^2`, with the bounds `16a_C^2` and `a_C` above. Conditional independence gives the exact identity

\[
 \mathbb E[X^4\mid\mathcal F_r]
 =P^4+6P^2Q+3Q^2+4PT_3+T_4.
 \tag{CQ19}
\]

Using (CQ5) and `Q=1-D`, its annealed form is

\[
 \boxed{
 \kappa_4(X)
 =\mathbb E[P^4-6P^2D+3D^2]
      +4\mathbb E(PT_3)+\mathbb ET_4.}
 \tag{CQ20}
\]

The original nonnegative source has `kappa_4(X)<=0` by the Ising four-point bound. Since `E|P|<=1`,

\[
 \boxed{
 \mathbb E[P^4-6P^2D+3D^2]
 \le C_\psi q^{3/2}\rho^{3/2}.}
 \tag{CQ21}
\]

Equivalently,

\[
 6\mathbb E(P^2D)
 \ge \mathbb EP^4+3\mathbb ED^2
       -C_\psi q^{3/2}\rho^{3/2}.
 \tag{CQ22}
\]

This is a signed constraint on the *joint* predictor and covariance record. It does not bound `Var Q` separately. Its leading error is the correlation `E(PT_3)`, not the mean third cumulant: spin flip gives `E T_3=0` but does not set `E(PT_3)` to zero. The independently verified batch-02 [`cell-fourth-response-obstruction.md`](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/cell-fourth-response-obstruction.md) already shows that the fourth change under conditional Gaussianization can have either sign even for a nonnegative source in a finite ferromagnet. Nothing here contradicts that failure record.

At finite `lambda`, (CQ21) cannot be obtained just by comparing fourth Taylor coefficients in (CQ10): its stated error is cubic in `|t|`. The exact conditional cumulant calculation supplies the finite fourth-order control separately.

## 6. Necessary structure of a subsequential joint limit

Take any real scales tending to infinity and deterministic `r(L)=o(L)`. Then `lambda->0` by (CQ8). The marginal subgaussian bound on `P`, together with `D in [0,1]`, makes the pairs tight. Along any joint subsequential limit `(P_*,D_*)`, uniform integrability of fixed powers gives

\[
 0\le D_*\le1,\qquad
 \mathbb EP_*^2=\mathbb ED_*,\qquad
 (P_*,D_*)\overset{\rm law}=(-P_*,D_*).
 \tag{CQ23}
\]

The nonnegative continuous integrand in (CQ10) and the portmanteau inequality give, for every fixed real `t`,

\[
 \boxed{\mathbb E\exp(tP_*-\tfrac12t^2D_*)\le1.}
 \tag{CQ24}
\]

Continuity and the marginal exponential moment bound identify one version valid for all real `t`; alternatively one may first take a countable dense set. Gaussian integration of (CQ24) is now legitimate and explicit:

\[
 \boxed{
 \mathbb E\left[
   \sqrt{\frac a{a+D_*}}
   \exp\left(\frac{P_*^2}{2(a+D_*)}\right)\right]\le1,
 \qquad a>0.}
 \tag{CQ25}
\]

It follows, in particular, that `P_*=0` almost surely on `{D_*=0}`. Otherwise the contribution of that event in (CQ25) would diverge as `a` decreases to zero. Also

\[
 \mathbb E[|P_*|^p\mathbf1_{\{D_*\le\delta\}}]
 \le C_p\delta^{p/2}
 \tag{CQ26}
\]

by applying the exact `lambda=0` tail argument directly to (CQ24). The fourth budget passes to

\[
 \mathbb E[P_*^4-6P_*^2D_*+3D_*^2]\le0.
 \tag{CQ27}
\]

The cell replacement theorem further identifies the corresponding scalar field subsequential law as

\[
 P_*+\sqrt{1-D_*}\,Z,
 \qquad Z\sim N(0,1)\ \text{independent of }(P_*,D_*).
 \tag{CQ28}
\]

Its variance is one, and its fixed moments transfer. This describes a necessary retained record for any such subsequence; it does not identify its law or make it independent of the subsequence.

## 7. Why these joint bounds do not give self-averaging or a covariance sign

The following exact Gaussian examples test the strength of the proved constraints. They are not changes to the original Ising problem and are not counterexamples to a theorem requiring additional Ising-specific input.

First let `D_*` independently equal `1/4` or `3/4` fairly, and put `P_*=sqrt(D_*) Z_1`, with `Z_1` standard normal. Then (CQ24) is an equality for every `t`; `P_*+sqrt(1-D_*) Z_2` is exactly a standard normal. Nevertheless

\[
 \operatorname{Var}(Q_*)=\frac1{16}>0,
 \qquad \operatorname{Cov}(P_*^2,Q_*)=-\frac1{16},
 \quad Q_*=1-D_*.
 \tag{CQ29}
\]

Thus random conditional covariance alone does not enforce non-Gaussianity, and the complete real-source constraint does not force that covariance to become deterministic.

Even the opposite sign of the mixed covariance is possible under the same exact constraints. Choose `0<a<b<1` and `c^2>b`. Take independent Gaussians

`Z~N(0,a)`, `W~N(0,b-a)`, and `V~N(0,1-b)`.

The original variable `X=Z+W+V` is standard normal. Reveal `Z` always, and reveal `W` only if `|Z|<c`. For this actual observation record,

\[
 (P,D)=
 \begin{cases}
 (Z,a),&|Z|\ge c,\\
 (Z+W,b),&|Z|<c.
 \end{cases}
 \tag{CQ30}
\]

Conditionally the unobserved residual is exactly Gaussian with variance `1-D`. Hence (CQ24) holds with equality, not merely inequality. Let

\[
 p=\mathbb P(|Z|\ge c)>0,\quad
 u=\mathbb E[Z^2\mathbf1_{\{|Z|\ge c\}}],\quad d=b-a.
\]

A direct conditional expectation gives

\[
 \operatorname{Cov}(P^2,Q)
 =d\{u-bp+dp^2\}>0,
 \tag{CQ31}
\]

since `u>=c^2 p>bp`. For example `a=1/4,b=3/4,c=1` suffices. This construction also preserves joint spin-flip symmetry. It demonstrates why a negative sign for `Cov(P^2,Q)` cannot be inferred from Gaussian residuals, variance preservation, symmetry, or the joint exponential inequality alone. The observation is adaptive Gaussian disclosure, not the fixed Ising grid; any Ising-specific sign remains a separate theorem.

## 8. Initial attempt, remaining native estimate and verification

For two distinct cells, conditional independence gives

`Cov(U_C^2,U_D^2)=Cov(Var(U_C|F_r),Var(U_D|F_r))`.

An attempted direct use of the original Lebowitz inequality stops here: `U_C` subtracts a nonlinear conditional predictor and is not an original linear spin source. No Lebowitz sign was assigned to that expression. The positive-source restriction and the all-real conditional pressure instead produced Sections 3--6.

The useful unresolved target is now a genuinely Ising-specific control of the joint record away from the variance-budget boundary: for example a quantitative covariance fluctuation bound, a signed physical-scale response estimate, or a contraction selecting one joint law. Equations (CQ16), (CQ21), and (CQ25) constrain that record but allow a substantial interior region of random `D`. They do not remove a slowly varying normalization factor or prove non-Gaussianity.

The finite-scale fourth identity and the exact Gaussian comparison calculations are calibrated in [`check_conditional_covariance.py`](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/check/check_conditional_covariance.py): **186 exact rational assertions passed**, recorded in [`conditional-covariance-result.json`](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/check/conditional-covariance-result.json). These check the normalized four-cumulant decomposition in a finite ferromagnetic star, the two insufficiency examples, and the covariance algebra in the exact Gaussian comparison constructions. The new near-boundary theorem and positive-kernel certificate are analytic inequalities; finite checks do not establish them, and no critical-temperature numerical surrogate is used. No previous manuscript is modified and this branch performs no commit or push.
