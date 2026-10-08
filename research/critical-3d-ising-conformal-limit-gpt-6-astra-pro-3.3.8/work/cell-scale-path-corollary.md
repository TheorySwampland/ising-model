# Cell Gaussianization on a complete physical-scale interval

Unit: **Ising 3.3.8**. Batch 02, 2026-10-08 UTC.

**Status.** This is a proved corollary of the original-state conditional cell estimate and the smooth source-jet budget. It strengthens the finite-scale comparison to an entire interval of real physical scales, uniformly with every prescribed finite order of logarithmic-scale derivative. It supplies no decay of the retained physical-scale response itself.

## 1. Source and scope

The following completed proofs were read and their needed arguments reconstructed:

| Source | Adopted content |
| --- | --- |
| [`cell-gaussianization.md`](cell-gaussianization.md), reviewed SHA-256 `ea4ff2955ecf3fe1c8fa5f430e41b278a06317deb9f49eed6b2a80f8b89d2c9b` | Conditional DLR product law, arbitrary-field subgaussian proxy, dimension-free Hilbert moments, colored Gaussian replacement, and the graph-Laplacian comparison to the random local covariance. The complete independent review is [`review-cell-gaussianization.md`](../msg/review-cell-gaussianization.md). |
| [`fk-transport-batch-02.md`](fk-transport-batch-02.md), SHA-256 `5edd350feb5a8d0755bf5c05455a5d51cf79e0c3529ddb69d5d6a01f92bc223c` | Section 2 proves bounded coefficients for every fixed smooth normalization/source jet. Sections 3 and 6 give the elementary Sobolev time-evaluation argument. Only these source and functional-analytic facts are needed; no FK largest-cluster approximation is imported. |

The model remains the exact critical free nearest-neighbor state in this unit's full problem. The actual smooth same-state normalizer is

\[
 \Gamma_L^2=\mathbb E M_L(\psi)^2,\qquad
 X_L(f)=\Gamma_L^{-1}\sum_x\sigma_x f(x/L),
 \qquad L\ge2.
 \tag{CP1}
\]

The approximation uses the very same `Gamma_L`. There is no assumption of a fixed exponent or of regular variation.

## 2. One cell field observed on all scales in an interval

Fix `b>1`, `K>=0`, and real Schwartz probes `f_1,...,f_m`. Put

\[
 I=[0,\log b],\qquad
 \mathcal H=H^{K+1}(I;\mathbb R^m),\qquad
 Z_R(t)=(X_{Re^t}(f_i))_{i=1}^{m},
 \quad R\ge2.
 \tag{CP2}
\]

Choose an integer `2<=r<=floor R`, and hold it fixed while `t` varies on `I`. Let `mathcal F_r` be the revealed grid and `P_r` its conditional expectation. Given that grid, use the independent original cell laws and the independent Gaussian cell vectors

\[
 g_C=Q_C^{1/2}\zeta_C,
 \qquad Q_C(x,y)=\operatorname{Cov}(\sigma_x,\sigma_y\mid\mathcal F_r),
 \tag{CP3}
\]

as defined in the parent cell theorem. The same vector `g_C` is reused at every time. Define the path

\[
 Y_{R,r}(t)=
 \left(P_rX_{Re^t}(f_i)
  +\Gamma_{Re^t}^{-1}\sum_C\sum_{x\in C}g_{C,x}
                       f_i(x/(Re^t))\right)_{i=1}^{m}.
 \tag{CP4}
\]

This is precisely the parent replacement field restricted to a physical-scale interval. It is not a new Gaussian drawn separately at each time. In particular, the construction itself is independent of `K` and the chosen finite probe list; the same random distribution is analyzed for each such choice.

Its conditional mean and full two-time covariance agree exactly with those of `Z_R`:

\[
 \mathbb E[Y_{R,r}(t)\mid\mathcal F_r]=P_rZ_R(t),
 \tag{CP5}
\]
\[
 \boxed{
 \operatorname{Cov}(Y_{R,r}(s),Y_{R,r}(t)\mid\mathcal F_r)
 =\operatorname{Cov}(Z_R(s),Z_R(t)\mid\mathcal F_r).}
 \tag{CP6}
\]

Equation (CP6) includes all scale-jet covariances through order `K` in either time. The Hilbert construction below justifies those derivatives and their interchange with expectation. For the reference probe, the annealed variance remains exactly one at every time.

Define

\[
 q_{R,r}=\frac{\chi_r}{\chi_{\lfloor R\rfloor}}\le1,
 \qquad
 e_{R,r}=q_{R,r}^{3/2}(r/R)^{3/2},\qquad
 d_{R,r}=q_{R,r}(r/R)^2.
 \tag{CP7}
\]

## 3. The uniform trajectory proxy

For each lattice site, its deterministic Hilbert coefficient is

\[
 v_x(t)=\left(\Gamma_{Re^t}^{-1}
                  f_i(x/(Re^t))\right)_{i=1}^{m}\in\mathcal H.
 \tag{CP8}
\]

Let `A f=-x dot grad f`. The source-jet calculation in the cited FK note gives, for `0<=j<=K+1`,

\[
 v_x^{(j)}(t)
 =\Gamma_{Re^t}^{-1}
     \left(\sum_{h=0}^{j}c_{j,h}(Re^t)
                         A^h f_i(x/(Re^t))\right)_{i=1}^{m},
 \qquad \sup_{L\ge2}|c_{j,h}(L)|<\infty.
 \tag{CP9}
\]

No derivative of a grid spacing occurs here. The bounded coefficients follow by differentiating the actual smooth reference variance and applying the original signed-source covariance envelope to the finitely many `A^h psi`.

For the cell residual and its Gaussian replacement as Hilbert vectors, set

\[
 U_C=\sum_{x\in C}v_x(\sigma_x-m_x),\qquad
 V_C=\sum_{x\in C}v_xg_{C,x},\qquad
 a_C=\chi_r\sum_{x\in C}\|v_x\|_{\mathcal H}^2.
 \tag{CP10}
\]

The original-state cell lemma gives the conditional Hilbert moments

\[
 \mathbb E[\|U_C\|^p+\|V_C\|^p\mid\mathcal F_r]
 \le C_p a_C^{p/2},
 \tag{CP11}
\]

with dimension-free constants. The covariance operators of `U_C,V_C` coincide.

The source-jet formula, the sampled Schwartz-square bound, and
`Gamma_L^2 >= c L^3 chi_floor(L)` show

\[
 \begin{aligned}
 A_r:=\sum_Ca_C
 &\le C\chi_r\int_I\frac{(Re^t)^3}
                 {\Gamma_{Re^t}^2}\,dt
 \le C q_{R,r},\\
 a_*:=\sup_Ca_C
 &\le C\chi_r r^3\int_I\Gamma_{Re^t}^{-2}\,dt
 \le C q_{R,r}(r/R)^3.
 \end{aligned}
 \tag{CP12}
\]

Constants may depend on the fixed interval, source list, and `K`; they are uniform in `R,r` and the revealed grid configuration. In the first bound each differentiated source has a uniformly bounded Schwartz envelope. In the second bound the cell has at most `r^3` sites and each differentiated coefficient is bounded by its supremum. Monotonicity `chi_floor(Re^t)>=chi_floor R` is the only comparison between the scales needed in (CP12).

Consequently

\[
 \sum_Ca_C^{3/2}\le A_r\sqrt{a_*}\le C e_{R,r}.
 \tag{CP13}
\]

The same source budget gives every fixed moment of `||Z_R||_mathcal H` uniformly in `R`. One may integrate the scalar subgaussian square bound over the finite time interval and the finite jet list using Jensen. Conditional Jensen then gives

\[
 \sup_{R,r}\mathbb E\|P_r Z_R\|_{\mathcal H}^p<\infty
 \quad\text{for every fixed }p.
 \tag{CP14}
\]

For fixed `R`, the site coefficient norms are absolutely summable in `mathcal H` by Schwartz decay, uniformly over this compact time interval. This establishes the Hilbert path for the original and predicted fields. Equation (CP12) also gives conditional square-summability of the Gaussian cell sum, hence convergence as a Hilbert-valued Gaussian series.

## 4. A stable interval theorem, including unbounded response observables

For `F in C_b^3(mathcal H)` and a grid-measurable random variable `B` with `|B|<=1`, the conditional third-order replacement lemma and (CP13) give

\[
 \boxed{
 |\mathbb E B[F(Z_R)-F(Y_{R,r})]|
 \le C\|D^3F\|_\infty e_{R,r}.}
 \tag{CP15}
\]

This controls a functional of the entire time interval. It is stronger than a list of pointwise bounds with unrelated Gaussian replacements.

We also need a growing-derivative form. Suppose that, for a fixed nonnegative integer `p`,

\[
 |D^3F(z)[h,h,h]|
 \le C_F(1+\|z\|_{\mathcal H}^{p})\|h\|_{\mathcal H}^3.
 \tag{CP16}
\]

Then

\[
 \boxed{
 |\mathbb E B[F(Z_R)-F(Y_{R,r})]|
 \le C_{F,p} e_{R,r}.}
 \tag{CP17}
\]

**Proof of the extra statement.** Condition on the grid. During a single replacement the common background is `W=P_r Z_R+W_0`. The centered vector `W_0` is a sum of independent conditional cell residuals and Gaussians. Multiplying their directional subgaussian bounds gives a trace proxy at most `A_r<=C`. The same Gaussian-integration argument as in the parent Hilbert moment lemma gives conditional moments of `W_0` bounded by fixed constants.

The Taylor remainder from (CP16) is bounded by a constant times

`||U_C||^3 (1+||W||^p+||U_C||^p)`,

and analogously for `V_C`. Conditional independence of `W` and the replaced cell, (CP11), and `a_C<=A_r<=C` give a bound

`C a_C^(3/2) (1+||P_r Z_R||^p)`.

Sum over cells, use (CP13), and average using (CP14). A bounded grid insertion does not change this estimate. Uniform higher moments and finite-cell truncation justify the infinite sum and all polynomial expectations. This proves (CP17). Only the first two Taylor terms cancel; no conditional odd symmetry is imposed. ∎

## 5. Uniform characteristic and mixed-moment scale derivatives

The one-dimensional embedding `H^(K+1)(I) -> C^K(I)` makes every evaluation map through order `K` bounded, uniformly in time. Fix `u in R^m` and `0<=q<=K`. The functional

\[
 F_{t,q}(z)=\partial_t^q e^{i\langle u,z(t)\rangle}
\]

is an exponential of modulus one times a polynomial in the evaluation jets. Its third Fréchet derivative satisfies (CP16), uniformly in `t`, with a fixed polynomial degree at most `q`. Applying (CP17), and passing the time derivative through expectation by the same moment bounds, gives

\[
 \boxed{
 \sup_{t\in I}\left|
 \partial_t^q\mathbb E[B e^{i\langle u,Z_R(t)\rangle}]
 -\partial_t^q\mathbb E[B e^{i\langle u,Y_{R,r}(t)\rangle}]
 \right|\le C_{K,u} e_{R,r}.}
 \tag{CP18}
\]

The insertion `B` is fixed during differentiation and measurable with respect to the fixed grid. Constants are uniform for `u` in a fixed compact set. No scale analyticity is required.

More generally, for any fixed coordinate list and time-derivative orders `0<=q_l<=K`,

\[
 \boxed{
 \sup_{t_1,\ldots,t_n\in I}
 \left|\mathbb E B\left[
 \prod_{\ell=1}^{n}Z_{R,i_\ell}^{(q_\ell)}(t_\ell)
 -\prod_{\ell=1}^{n}Y_{R,r,i_\ell}^{(q_\ell)}(t_\ell)
 \right]\right|
 \le C e_{R,r}.}
 \tag{CP19}
\]

Apply (CP17) to the corresponding polynomial functional. Repeated coordinates and coincident times are allowed. For total polynomial degrees one and two, the difference is exactly zero conditionally by (CP5)--(CP6), including the time derivatives. The approximation and every fixed-order estimate use the same field construction.

## 6. The random local covariance also has an interval version

Let `lambda_x=sum_(y in C) Q_C(x,y)`, with `lambda_x=0` on the grid, as in the parent local approximation. Use one family of independent standard Gaussians `xi_x` for the entire physical-scale interval and define

\[
 Y^{\rm loc}_{R,r}(t)
 =P_rZ_R(t)+\sum_x\sqrt{\lambda_x}\,\xi_x v_x(t).
 \tag{CP20}
\]

It is local white noise in the spatial lattice coordinate, with random intensity determined by the revealed grid. It is **not** white noise in the scale variable: the same `xi_x` is used at all times.

The graph-Laplacian identity lifts exactly to the trajectory space. The covariance operator added when passing from the colored Gaussian to (CP20) is

\[
 \mathcal D_{R,r}
 =\frac12\sum_C\sum_{x,y\in C}Q_C(x,y)
                  (v_x-v_y)\otimes(v_x-v_y)\succeq0,
 \tag{CP21}
\]

with conditional trace

\[
 \operatorname{Tr}\mathcal D_{R,r}
 =\frac12\sum_C\sum_{x,y\in C}Q_C(x,y)
                     \|v_x-v_y\|_{\mathcal H}^2.
 \tag{CP22}
\]

For every jet in (CP9), the spatial coefficient difference is bounded by `(r/(Re^t))` times a Schwartz gradient envelope divided by `Gamma_(Re^t)`. Points within a cell have uniformly comparable polynomial envelopes since their scaled separation is at most `sqrt(3)`. Summing the conditional row bound, then integrating the finite jet list, gives the deterministic estimate

\[
 \boxed{\operatorname{Tr}\mathcal D_{R,r}
        \le C q_{R,r}(r/R)^2=C d_{R,r}.}
 \tag{CP23}
\]

Thus an added conditionally independent centered Gaussian path of this covariance couples `Y_(R,r)` to the local law. Taylor expansion through degree one gives a stable `C_b^2(mathcal H)` error at most `C ||D^2F||_infinity d_(R,r)`. If the second derivative grows polynomially, the same argument as in Section 4 uses (CP14) and Gaussian moments to give `C_F d_(R,r)`. The covariance trace is uniformly bounded, so all higher remainder powers are controlled by that same small parameter.

Combining with (CP17) proves that (CP18)--(CP19) hold for `Y^loc` with the right side replaced by

\[
 C\{e_{R,r}+d_{R,r}\}.
 \tag{CP24}
\]

No row mass is averaged over the grid. The local version has the stated small covariance error, while the colored version preserves (CP6) exactly.

## 7. Cross-patch consistency and a summable real-scale response error

For one fixed `r`, the construction already defines `Y_(L,r)` for all real `L` on the same enlarged probability space. Restrictions to overlapping scale intervals are therefore exactly consistent if the same conditional Gaussian cell vectors are reused.

For two different adaptive choices `r` and `r'` on intervals anchored at `R` and `R'=exp(s)R`, `0<s<log b`, their restrictions to the common interval need not agree pathwise. Nevertheless the original paths satisfy `Z_R(t+s)=Z_(R')(t)`. Applying (CP15) on each side gives, for any bounded `C^3` functional on the common Sobolev path space,

\[
 \left|\mathbb EF(Y_{R,r}(\cdot+s))
       -\mathbb EF(Y_{R',r'}(\cdot))\right|
 \le C\|D^3F\|_\infty\{e_{R,r}+e_{R',r'}\}.
 \tag{CP25}
\]

The characteristic and moment-jet forms follow from (CP18)--(CP19); the local version adds the two `d` errors. This compares laws at the same physical times, not the original field at two different times.

Set `b=2`, `R_j=2^j`, and

\[
 r_j=\max\left\{2,\left\lfloor\frac{2^j}{(1+j)^p}\right\rfloor\right\},
 \qquad p>\frac23,
 \tag{CP26}
\]

after a finite initial segment so that `r_j<=floor R_j`. Then

\[
 e_{R_j,r_j}\le C(1+j)^{-3p/2},\qquad
 d_{R_j,r_j}\le C(1+j)^{-2p}.
 \tag{CP27}
\]

Both are summable. Therefore the approximation errors for every fixed characteristic-flow derivative and every fixed mixed-moment jet are summable across a covering of **all** sufficiently large real scales. In particular the error in integrating a first response over all these fixed-length logarithmic intervals is absolutely summable.

Every interval derivative holds with its cell grid fixed. The argument never differentiates the floored schedule `r_j` or asserts a derivative for a discontinuous adaptive replacement field at a patch boundary. Equation (CP25) is the relevant compatibility statement there.

## 8. What this closes and what it does not

The cell replacement can now be used inside a physical-scale response calculation. Uniform approximation of a value alone would not justify differentiation; (CP18)--(CP19) supply that additional estimate. The Gaussianized record keeps the actual predictor and the random covariance as one coherent process on an entire interval, with the original same-law normalizer at every time.

The remaining response can still be of order one. Its bound must control the physical evolution of the predictor and random covariance; summability of the replacement error does not provide that control. The source-response decomposition in the separate FK trajectory note is one explicit way to see the additional nonlinear retained response.

No normalizer amplitude, full-sequence law, non-Gaussian lower bound, or conformal covariance is established by this corollary. It contains no new numerical experiment: the additional steps are the fully displayed Hilbert coefficient estimates, polynomial remainder control, and bounded time-jet evaluation. The finite calibration and original-state source assumptions remain those already independently reviewed in the two parent notes.
