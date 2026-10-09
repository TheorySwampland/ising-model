# Actual real response under ordered positive sources

Unit: **Ising 3.3.9**. Batch 09, 2026-10-09. Author: Lacia / `patch_response`.

**Status.** This note proves a uniform comparison of actual pressure, magnetization, susceptibility and magnetic entropy when only the nonnegative source is changed in one fixed zero-field ferromagnetic pair-Ising law. If the relative zero-field variance loss is `d`, the comparison holds on every window `|t| <= T` with `T sqrt(d) -> 0`. A two-spin example prevents a universal extension to a fixed positive multiple of `d^(-1/2)` for pressure or entropy. The source-erasure pressure estimate itself was already proved in `work/deletion-geometry.md`, DG17. The direct response estimates, their joint growing window and the endpoint obstruction are the additional results here.

Newman (1975) was obtained and read at the original-theorem/proof level. The relevant results do not establish the general energy-covariance coefficient inequality EF13. This note supplies neither that inequality nor a positive critical fourth-cumulant amplitude.

## 1. Finite model, actual fields, and the comparison statement

Let `E` be the zero-field law of a finite Ising system

\[
 E F=\frac{\sum_{\sigma\in\{-1,1\}^{\Lambda}}
 F(\sigma)\exp\{\sum_{\{i,j\}}J_{ij}\sigma_i\sigma_j\}}
 {\sum_{\sigma\in\{-1,1\}^{\Lambda}}
 \exp\{\sum_{\{i,j\}}J_{ij}\sigma_i\sigma_j\}},
 \qquad J_{ij}\ge0.
 \tag{GSR1}
\]

The graph and its finite couplings are arbitrary. There is no background magnetic field. Choose two nonzero sources with `0 <= w^- <= w^+` coordinatewise, and put

\[
 M_\pm=\sum_iw_i^\pm\sigma_i,\qquad
 V=E M_+^2,\quad v=E M_-^2,\quad
 q=\frac vV=1-d\in(0,1].
 \tag{GSR2}
\]

Repeated occurrences of a source vertex are combined into its weight. Define

\[
 U=\frac{M_+}{\sqrt V},\qquad
 Z=\frac{M_-}{\sqrt V},\qquad
 Y=\frac{M_-}{\sqrt v},\qquad
 D=U-Z,\quad b=E D^2.
 \tag{GSR3}
\]

`D` has nonnegative source coefficients; it is not asserted to be a pointwise nonnegative random variable. For any one of these linear observables `X`, the actual response functions are

\[
 \begin{split}
 p_X(t)&=\log E e^{tX},\\
 m_X(t)&=p_X'(t)=E_{tX}X,\\
 s_X(t)&=p_X''(t)=\operatorname{Var}_{tX}(X),\\
 \mathcal H_X(t)&=t m_X(t)-p_X(t).
 \end{split}
 \tag{GSR4}
\]

Here `E_{tX}` is the exponential tilt of the original law by `exp(tX)`. Thus `p_U(t)` and `p_Z(t)` use the same raw scalar field `h=t/sqrt(V)` against their respective sources. The final comparison `U` versus `Y` uses each source's own zero-field variance, so the raw field for `Y` is `t/sqrt(v)`. Magnetic entropy means the relative entropy of the tilted law with respect to the original zero-field law; GSR4 is its exact finite identity.

**Theorem 1.** For every real `t`,

\[
 \boxed{\begin{aligned}
 |p_U(t)-p_Y(t)|&\le\tfrac12d t^2,\\
 |m_U(t)-m_Y(t)|&\le d|t|,\\
 |s_U(t)-s_Y(t)|&\le d+4|t|\sqrt d,\\
 |\mathcal H_U(t)-\mathcal H_Y(t)|&\le\tfrac12d t^2.
 \end{aligned}}
 \tag{GSR5}
\]

There is also the more informative susceptibility bound

\[
 |s_U(t)-s_Y(t)|
 \le d+4|t|\max\{\sqrt b,\ q(1-\sqrt q)\}.
 \tag{GSR6}
\]

No bound on the size of the source support occurs in this theorem. In particular, it is not the `|Q| <= 5` coupling comparison from `work/edge-field.md`.

## 2. Finite GHS input and the centered tilted bound on the whole real axis

We use finite-volume GHS for ferromagnetic pair interactions in a coordinatewise nonnegative field, together with FKG and spin reversal. A primary proof of the required finite GHS statement is Lebowitz, *GHS and other inequalities*, Commun. Math. Phys. **35** (1974), 87--92, DOI [10.1007/BF01646608](https://doi.org/10.1007/BF01646608), especially (2.3), (2.5a). Its complete original six-page text was read, and the formulas on printed pp. 89--91 were visually checked. This same finite source had already been used for scope in `work/wired-response.md`; no new inequality is attributed to it here.

For linear observables `A,B,C` with nonnegative coefficients, the finite consequences at any nonnegative field are

\[
 \operatorname{Cov}(A,B)\ge0,\qquad
 \kappa_3(A,B,C)\le0.
 \tag{GSR7}
\]

The repeated-index cases in GHS need no extension of its distinct-index statement. For example,

\[
 \kappa_3(\sigma_i,\sigma_i,\sigma_j)
 =-2\langle\sigma_i\rangle
       \operatorname{Cov}(\sigma_i,\sigma_j)\le0,
 \tag{GSR8}
\]

and the all-equal case follows by setting `j=i`. Multilinearity then proves GSR7 for all the sources used here.

Fix a nonnegative linear source `X` and write `a=E X^2`. GHS along the ray `rX`, for `r >= 0`, gives

\[
 0\le p_X''(r)\le a.
 \tag{GSR9}
\]

Because the original law has zero field, `p_X` is even. Therefore GSR9 holds for **every real** `r`. This observation is required when a negative increment from a positive tilt crosses zero. In particular, for any actual tilt `tX`, any real `z`, and `C=X-E_{tX}X`, Taylor's integral formula gives

\[
 \begin{aligned}
 \log E_{tX}e^{zC}
 &=p_X(t+z)-p_X(t)-z p_X'(t)\\
 &=z^2\int_0^1(1-r)p_X''(t+r z)\,dr
 \le\tfrac12 a z^2.
 \end{aligned}
 \tag{GSR10}
\]

Thus the centered tilted variable has a Gaussian exponential-moment bound with the **zero-field** variance as proxy, uniformly over the whole real field ray. We do not claim GHS around an arbitrary vector of mixed-sign fields.

Chernoff's bound for both signs of `C`, followed by a tail integral, yields

\[
 \begin{split}
 P_{tX}(|C|\ge x)&\le2e^{-x^2/(2a)},\\
 E_{tX} C^4
 &=4\int_0^\infty x^3P_{tX}(|C|\ge x)\,dx
 \le16a^2,\\
 |p_X'''(t)|=|E_{tX}C^3|
 &\le\sqrt{E_{tX}C^2\,E_{tX}C^4}
 \le4a^{3/2}.
 \end{split}
 \tag{GSR11}
\]

The `a=0` case is constant and is treated directly. GSR11 was obtained from a probability tail and Cauchy--Schwarz, not by differentiating an inequality between moment-generating functions.

## 3. Common raw field: direct differentiation of the source

Interpolate only the source, leaving the original Ising law fixed:

\[
 X_s=Z+sD,\quad 0\le s\le1,\qquad
 a_s=E X_s^2\le1,
 \qquad c_s=E(X_sD).
 \tag{GSR12}
\]

The zero-field two-point function is nonnegative. Consequently

\[
 d=1-q=2E(ZD)+b,\qquad
 0\le b\le d,\qquad
 c_s\ge0,\qquad
 \int_0^1c_s\,ds=\frac d2.
 \tag{GSR13}
\]

For `t >= 0`, GHS integrated from zero field along `tX_s`, and GKS for the mean, imply

\[
 \begin{split}
 0\le E_{tX_s}D&\le t c_s,\\
 0\le\operatorname{Cov}_{tX_s}(X_s,D)&\le c_s,\\
 \operatorname{Var}_{tX_s}D&\le b.
 \end{split}
 \tag{GSR14}
\]

For example the derivative of `E_{rX_s}D` is `Cov_{rX_s}(D,X_s)`, and the derivative of that covariance is `kappa_3(D,X_s,X_s) <= 0`. The last line uses `kappa_3(D,D,X_s) <= 0`. All directions have nonnegative coefficients.

In the following derivatives `t` is the actual scalar field parameter. Direct finite differentiation gives

\[
 \begin{split}
 \partial_s p_{X_s}(t)
 &=tE_{tX_s}D,\\
 \partial_s m_{X_s}(t)
 &=E_{tX_s}D
   +t\operatorname{Cov}_{tX_s}(X_s,D),\\
 \partial_s\mathcal H_{X_s}(t)
 &=t^2\operatorname{Cov}_{tX_s}(X_s,D),\\
 \partial_s s_{X_s}(t)
 &=2\operatorname{Cov}_{tX_s}(X_s,D)
   +t\kappa_{3;tX_s}(X_s,X_s,D).
 \end{split}
 \tag{GSR15}
\]

The second and fourth lines are derivatives of the actual finite tilted expectations; they are not derivatives of a pressure upper bound. The third line follows directly from the first two and GSR4.

Integrating the first three lines of GSR15 with GSR13--14 proves

\[
 \boxed{\begin{aligned}
 0\le p_U(t)-p_Z(t)&\le\tfrac12dt^2,\\
 0\le m_U(t)-m_Z(t)&\le dt,\\
 0\le\mathcal H_U(t)-\mathcal H_Z(t)&\le\tfrac12dt^2.
 \end{aligned}}
 \tag{GSR16}
\]

In raw variables, the first two bounds read

\[
 \begin{split}
 0\le\log E e^{hM_+}-\log E e^{hM_-}
 &\le\tfrac12(V-v)h^2,\\
 0\le E_{hM_+}M_+-E_{hM_-}M_-
 &\le(V-v)h,
 \qquad h\ge0.
 \end{split}
 \tag{GSR17}
\]

The first line is the ordered-weight version of the already established DG17 source-erasure argument. Its proof is included to expose the exact common field and to support the response estimates.

For susceptibility, GHS makes the last term of GSR15 nonpositive. Its magnitude is controlled under the same actual tilt: with `C_s=X_s-E_{tX_s}X_s`,

\[
 \begin{aligned}
 |\kappa_{3;tX_s}(X_s,X_s,D)|
 &=|E_{tX_s}[C_s^2(D-E_{tX_s}D)]|\\
 &\le\sqrt{E_{tX_s}C_s^4\,
                  \operatorname{Var}_{tX_s}D}\\
 &\le4a_s\sqrt b\le4\sqrt b.
 \end{aligned}
 \tag{GSR18}
\]

The factors in this estimate come respectively from GSR11 and GSR14. Therefore

\[
 \boxed{-4t\sqrt b\le s_U(t)-s_Z(t)\le d,
 \qquad t\ge0.}
 \tag{GSR19}
\]

Susceptibility itself has no general source monotonicity at a fixed nonzero field. Already for a single fair spin, `M_+=a sigma`, `M_-=b sigma`, `a>b>0`, the actual variances are `a^2 sech^2(ah)` and `b^2 sech^2(bh)`; the first is smaller for all sufficiently large `h`. This explains why GSR19 preserves two different one-sided estimates.

## 4. Each source's own variance

Write `r=sqrt(q)`. Since `Z=rY`,

\[
 \begin{aligned}
 p_Z(t)&=p_Y(rt),&
 m_Z(t)&=r m_Y(rt),\\
 s_Z(t)&=q s_Y(rt),&
 \mathcal H_Z(t)&=\mathcal H_Y(rt).
 \end{aligned}
 \tag{GSR20}
\]

For the variance-one positive source `Y`, GHS gives, for `t >= 0`,

\[
 0\le m_Y(t)\le t,\qquad
 0\le s_Y(t)\le1,\qquad
 -4\le s_Y'(t)\le0.
 \tag{GSR21}
\]

The numerical lower bound on the derivative is GSR11, so no Lee--Yang representation is needed for this normalization step.

Integration of `m_Y` and `t s_Y(t)`, respectively, gives

\[
 \begin{split}
 0\le p_Y(t)-p_Z(t)&\le\tfrac12dt^2,\\
 0\le\mathcal H_Y(t)-\mathcal H_Z(t)&\le\tfrac12dt^2.
 \end{split}
 \tag{GSR22}
\]

For magnetization, keep both terms from the normalization:

\[
 \begin{aligned}
 0\le m_Y(t)-r m_Y(rt)
 &=[m_Y(t)-m_Y(rt)]+(1-r)m_Y(rt)\\
 &\le(1-r)t+(1-r)rt=dt.
 \end{aligned}
 \tag{GSR23}
\]

Thus, in each of pressure, magnetization and entropy, the `U` and `Y` values lie in the same interval above the common `Z` value specified in GSR16. Their difference is bounded by that interval's width, proving the first, second and fourth lines of GSR5 without doubling the constant.

For susceptibility, monotonicity and the derivative bound in GSR21 give

\[
 \begin{aligned}
 s_Z(t)-s_Y(t)
 &=q[s_Y(rt)-s_Y(t)]-d s_Y(t),\\
 -d\le s_Z(t)-s_Y(t)&\le4q(1-r)t.
 \end{aligned}
 \tag{GSR24}
\]

Adding GSR19 yields the two-sided estimate

\[
 -d-4t\sqrt b
 \le s_U(t)-s_Y(t)
 \le d+4q(1-\sqrt q)t.
 \tag{GSR25}
\]

This proves GSR6. Since `b <= d` and `q(1-sqrt(q)) <= d <= sqrt(d)`, it also proves the susceptibility bound in GSR5. Spin reversal makes pressure, susceptibility and entropy even in `t`, and magnetization odd. All conclusions therefore hold for negative fields too. If `d=0`, GSR13 gives `E D^2=0`, hence `U=Z=Y` almost surely; every comparison is an identity at all real fields. This completes the proof of Theorem 1.

## 5. A growing window and an explicit endpoint obstruction

**Corollary 2.** Suppose `d <= epsilon < 1`. For every `T >= 0`,

\[
 \boxed{\begin{split}
 \sup_{|t|\le T}\bigl(
 |p_U-p_Y|+|m_U-m_Y|+|s_U-s_Y|
       +|\mathcal H_U-\mathcal H_Y|\bigr)
 \le \epsilon(1+T+T^2)+4T\sqrt\epsilon.
 \end{split}}
 \tag{GSR26}
\]

Hence, along any family with `epsilon -> 0` and `T sqrt(epsilon) -> 0`, all four actual responses agree uniformly on the whole window. For example, every fixed `0 < alpha < 1/2` permits `T=epsilon^(-alpha)`, with explicit upper bound

\[
 \epsilon+\epsilon^{1-\alpha}
       +\epsilon^{1-2\alpha}+4\epsilon^{1/2-\alpha}.
 \tag{GSR27}
\]

The bound applies separately in every finite graph, without a graph-dependent constant. For a prescribed infinite-volume free state, first exhaust the graph with the two finite sources held fixed; their boundedness passes all actual finite-field functions and the inequalities to that state. One may then vary source scale and field window. This passage does not compare two different coupling laws.

A directly checkable source-approximation condition is

\[
 0\le w^+-w^-\le\eta w^+,\qquad 0\le\eta<1.
 \tag{GSR28}
\]

Positivity of the zero-field covariance kernel gives `q >= (1-eta)^2` and `b <= eta^2`. In GSR6, `q(1-sqrt(q)) <= eta` as well. Consequently pressure and entropy errors are at most `eta t^2`, magnetization error at most `2 eta |t|`, and susceptibility error at most `2 eta+4 eta |t|`. These are uniform source-approximation estimates; GSR28 is a stated sufficient condition, not an assertion about an arbitrary sharp spatial cutoff of the original probe.

**Proposition 3 (the scale order cannot be improved universally).** Take two independent fair spins `sigma_1,sigma_2` in one fixed zero-field law and

\[
 M_-=\sigma_1,\qquad
 M_+=\sigma_1+\eta\sigma_2,\qquad \eta>0.
 \tag{GSR29}
\]

Then `v=1`, `V=1+eta^2`, `d=eta^2/(1+eta^2)`, and `b=d`. At `t_eta=c/sqrt(d)`, for any fixed `c>0`,

\[
 \begin{aligned}
 p_U(t_\eta)-p_Y(t_\eta)
 &=\log\cosh(c/\eta)+\log\cosh c
       -\log\cosh(c\sqrt{1+\eta^2}/\eta)\\
 &\longrightarrow\log\cosh c>0.
 \end{aligned}
 \tag{GSR30}
\]

Indeed `log cosh` is 1-Lipschitz and the difference of the two diverging arguments is
`c eta/(sqrt(1+eta^2)+1) -> 0`. This is an analytic counterexample, not a numerical experiment.

For `H_0(x)=x tanh(x)-log cosh(x)`, one has `H_0(x) -> log 2` as `x -> infinity`. The entropy difference in the same example is

\[
 \mathcal H_U(t_\eta)-\mathcal H_Y(t_\eta)
 =H_0(c/\eta)+H_0(c)
       -H_0(c\sqrt{1+\eta^2}/\eta)
 \longrightarrow H_0(c)>0.
 \tag{GSR31}
\]

The last strict inequality follows from `H_0(0)=0` and `H_0'(x)=x sech^2(x)>0` for `x>0`. Thus a universal comparison including pressure or entropy cannot in general have vanishing error at the endpoint `T=c/sqrt(d)`. GSR26 achieves the corresponding open scale range.

## 6. What the Newman source proves, and the normalization obstruction

The primary source is C. M. Newman, *Gaussian correlation inequalities for ferromagnets*, Z. Wahrscheinlichkeitstheorie verw. Gebiete **33** (1975), 75--93, DOI [10.1007/BF00538350](https://doi.org/10.1007/BF00538350), [original PDF](https://link.springer.com/content/pdf/10.1007/BF00538350.pdf). With unnormalized correlations `T(A)=Z_0 <sigma_A>`, Theorems 1--4 (printed pp. 80--83) cover finite pair Ising, nonnegative inhomogeneous fields and repeated marked labels. In particular, for an admissible family of bipartitions,

\[
 Z_0T(A)\le\sum_{\{B,C\}\in\mathcal F}T(B)T(C).
 \tag{GSR32}
\]

Their proof counts two-colored edge subgraphs: for each fixed multigraph, a realizable prescribed boundary is a coset of its cycle space, with the same cardinality as the zero-boundary subgraphs. Admissibility supplies a realizable right-hand boundary. Ghost spins and labeled occurrences handle fields and repetitions. The resulting Taylor-coefficient inequality proves derivative positivity of the **unnormalized** remainder. Equation (3.11), extending to general numbers of parts, is explicitly conjectural.

For example Theorem 4 gives, at positive field,

\[
 \operatorname{Cov}(\sigma_v,\sigma_B)
 \le\sum_{i\in B}\langle\sigma_v\sigma_i\rangle
                    \langle\sigma_{B\setminus\{i\}}\rangle.
 \tag{GSR33}
\]

The right side uses raw pair moments. No connected-pair replacement is obtained there.

Here is the precise independent calculus obstruction. Suppose a source theorem establishes that `Z_0^k R` has all mixed coupling derivatives nonnegative. For one coupling `J_e`, its first derivative supplies exactly

\[
 \partial_{J_e}(Z_0^kR)
 =Z_0^k\bigl(\partial_{J_e}R+kG_eR\bigr)\ge0,
 \qquad G_e=\langle\sigma_u\sigma_v\rangle.
 \tag{GSR34}
\]

Even if `R >= 0` and `G_e >= 0`, this proves only `partial_{J_e}R >= -k G_e R`. It does not prove `partial_{J_e}R >= 0`. For a purely algebraic illustration, `Z_0=e^J` and `R=e^{-J}` make `Z_0^2 R=e^J` have every derivative positive while `R'<0`; this illustration is not asserted to be an Ising counterexample. The missing normalization term therefore cannot be discarded as a proof step.

The desired general finite coefficient comparison in EF13 is

\[
 C_e(A)\ \le\!
 \sum_{\{i,j\}\subset A} C_e(\{i,j\})
                         G_{A\setminus\{i,j\}},
 \qquad
 C_e(A)=\operatorname{Cov}_0(\sigma_u\sigma_v,\sigma_A).
 \tag{GSR35}
\]

The right side contains a connected energy derivative multiplied by an actual residual source moment. GSR32--34 do not furnish it. Likewise replacing the raw factor in GSR33 by `Cov(sigma_v,sigma_i)` would reduce that right side by a nonnegative amount, and is not licensed by GSR33. These are exact unpaid steps, not assertions that GSR35 is false.

The independently verified `|A|=4` result in `work/fourth-order-transfer.md` and the source-polynomial argument in `work/edge-field.md` remain the adopted general-graph coupling inputs. The present source interpolation changes the exponent's linear coefficients and never differentiates in `J_e`.

## 7. Source acquisition scope and relation to the original problem

The retrieval log, canonical URLs, obtained/unobtained distinctions and reading locations are recorded in `msg/gaussian-response-source.md`. Two additional primary readings were used to check the putative stronger-source route: Sylvester (1975), the complete appendix on printed pp. 219--220; and the Brydges--Fröhlich--Spencer original preprint, Section 5 on printed pp. 45--48. The former has the same unnormalized bipartition scope, and the latter is raw Gaussian domination for polynomial tests. Neither reading supplied GSR35. No theorem was adopted from a title, abstract, citation list, or another unit's summary.

GSR26 improves the actual-field comparison window for **source changes in a fixed law**. The logarithmic window in PR31--PR36 still applies to the more general ordered-coupling comparison; no polynomial window for that task follows here. In particular, the source-erasure factor in DG16 can be controlled this way, while the complementary-graph factor still needs its own coupling estimate.

For a fixed positive-platform free patch, a variance-retention lower bound `q >= c_f > 0` does not imply `d -> 0`; Theorem 1 does not turn that retention certificate into a positive limiting nonlinearity. Nor do the new bounds establish uniqueness, rotational/conformal covariance, or any other unresolved part of the complete three-dimensional critical scaling-limit target. Their contribution is an explicit finite actual-response theorem, a usable joint field/source-error scale, and a proved obstruction to a stronger universal endpoint.
