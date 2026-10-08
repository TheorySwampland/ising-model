# Continuous-scale FK trajectory and its retained response

Unit: **Ising 3.3.8**. Research batch 02, 2026-10-08 UTC.

**Status.** The interval approximation and response identities below are proved for the exact critical free nearest-neighbor state in the problem. They do not prove that the retained response decays, that a normalization ratio has a limit, or that a field law converges along the full scale sequence. The new estimate is uniform over an entire interval of real physical scales, including every prescribed finite order of scale derivative. It is not obtained by differentiating the largest-cluster ordering at a moving scale.

## 1. Result and provenance

Fix a scale ratio `b>1`, an integer `K>=0`, and a finite list of real Schwartz probes. Observe all physical sizes `L=R exp(t)`, with `t` in `I=[0,log b]` and arbitrary real `R>=2`, on the **same** free Edwards--Sokal probability space. Normalize at each `L` by the standard deviation of the same fixed smooth reference probe in that same original state.

Each FK cluster then carries a smooth vector-valued **trajectory** `a_C(t)`, rather than a vector at finitely many selected sizes. Sort these trajectories once by their `H^(K+1)(I)` norm. Retain `J` cluster colors, and replace every other color by an independent standard Gaussian multiplying that cluster's complete trajectory. Then:

1. The full random conditional covariance kernel at every pair of times, including covariance of all jets up to order `K`, is preserved exactly.
2. The law on `H^(K+1)(I)` has error `O(1/J)` against every bounded functional with bounded fourth Fréchet derivative.
3. Characteristic functions have `O(1/J)` error **uniformly in time, after up to `K` physical logarithmic-scale derivatives**. Every fixed mixed moment, including mixed time derivatives, has the same uniform rate.
4. For the self-normalized reference probe, the scalar characteristic flow has an exact decomposition into a random conditional-covariance response and a nonlinear cluster-color response. The latter can be restricted to these `J` trajectories at error `O(1/J)`, uniformly on the interval.

The constant is independent of `R` and `J`; it may depend on the fixed interval, probe list, derivative order, and observable. No limiting exponent, amplitude, or regular variation is assumed.

### Adopted source and scope

| Source | Adopted fact and verification |
| --- | --- |
| This unit, [`block-mechanism.md`](block-mechanism.md), published in commit `c955e67a06d956b61e07435ac655a4a39c9da9d9` | Fully read, including the exact critical-state coloring, signed-source pairing envelope, conditional Gaussian replacement, and selected-tail failure. The finite-dimensional replacement argument is extended and reproved below in a Hilbert trajectory space. |
| This unit, [`amplitude-mechanism.md`](amplitude-mechanism.md), same published commit | Smooth same-state reference normalization and its real-scale scope. Only its normalization convention is needed; the elementary uniform envelope bound is reproved below, without importing a susceptibility exponent. |
| This unit, [`retained-scale-curvature.md`](retained-scale-curvature.md), same published commit | Read Sections 1--4 for the established distinction between a fixed internal approximation and physical scale differentiation. The present note uses no derivative of an adaptive grid or a moving cluster rank. |
| Panis, [arXiv:2406.15243v2, Section 1.1](https://arxiv.org/html/2406.15243v2#S1.SS1) | The critical free state has the free FK coloring representation with no infinite FK cluster, and `G(x-y)=phi(x connected to y)`. This is the precise state input already audited in the published block note; no macroscopic IIC convergence is adopted. |

The previously published finite-probe `O(1/J)` estimate is not claimed anew. The increment is a single retained set on an entire real-scale interval, uniform response control, and the corresponding tie-free nonlinear scale-flow identity. A generality check is useful: most estimates here hold for other zero-field Ising states with the same coloring and pairing inputs. They are genuine estimates of the prescribed state, but contain no newly proved critical decay in `R`.

## 2. Smooth normalization and a uniform budget for every fixed jet

Choose a nonnegative `psi` in `C_c^infinity(R^3)` which is at least one on `[0,1]^3`. Define

\[
 M_L(f)=\sum_{x\in\mathbb Z^3}\sigma_x f(x/L),\qquad
 \Gamma_L^2=\mathbb E M_L(\psi)^2,\qquad
 X_L(f)=\Gamma_L^{-1}M_L(f),\qquad L\ge2.
 \tag{FT1}
\]

Let `A f(u)=-u dot grad f(u)`. At fixed real `L`, sampled Schwartz coefficients and all their scale derivatives are absolutely summable. Thus `M_(exp(s))(f)` and its deterministic covariance are smooth in `s`, with

\[
 \partial_s^j M_{e^s}(f)=M_{e^s}(A^j f).
 \tag{FT2}
\]

Here is a direct uniform moment bound which avoids an exponent assumption. Put `N=floor L` and `Q_N={0,...,N-1}^3`. Positivity of `G` and `psi>=1` on the cube give

\[
 \Gamma_L^2\ge \mathbb E\left(\sum_{x\in Q_N}\sigma_x\right)^2.
 \tag{FT3}
\]

Tile the lattice by translates of `Q_N`. On each tile bound `|f(x/L)|` by its supremum on that tile. The `L^2` triangle inequality and translation invariance, followed by (FT3), give

\[
 \operatorname{Var}X_L(|f|)\le C_{s,\psi}\,p_s(f)^2,
 \qquad
 p_s(f)=\sup_u(1+|u|)^s|f(u)|,\quad s>3.
 \tag{FT4}
\]

The sum of tile suprema is uniformly bounded because `N/L` stays in `[1/2,1]`. This is a bound, not a differentiation of the floor function. The Ising pairing inequality then gives, for every integer `p>=1`,

\[
 \mathbb E|X_L(f)|^{2p}
 \le(2p-1)!!\,C_{s,\psi}^{p}p_s(f)^{2p}.
 \tag{FT5}
\]

For a signed `f`, take the absolute envelope before the pairing bound. No signed-probe fourth-cumulant inequality is assumed.

Write `V(s)=Gamma_(exp(s))^2`. By (FT2),

\[
 \frac{V^{(j)}(s)}{V(s)}
 =\sum_{i=0}^{j}\binom ji
 \mathbb E[X_{e^s}(A^i\psi)X_{e^s}(A^{j-i}\psi)].
 \tag{FT6}
\]

Every right side is uniformly bounded by (FT4) and Cauchy--Schwarz. Differentiating `Gamma^2=V` recursively therefore shows that

\[
 \sup_{L\ge2}
 \left|\Gamma_L\,\partial_{\log L}^{,j}\Gamma_L^{-1}\right|
 <\infty
 \quad\text{for every fixed }j.
 \tag{FT7}
\]

Consequently, for every fixed jet order `j`,

\[
 \partial_{\log L}^{,j}X_L(f)
 =\sum_{i=0}^{j}c_{j,i}(L)X_L(A^if),
 \qquad \sup_{L\ge2}|c_{j,i}(L)|<\infty.
 \tag{FT8}
\]

This is again a sampled signed source with a uniformly bounded positive envelope. Equations (FT4)--(FT5) apply to it with constants depending on the fixed jet. In particular, for some `c_j>0`,

\[
 \sup_{L\ge2}\mathbb E\exp\left(
 c_j\left|\partial_{\log L}^{,j}X_L(f)\right|^2\right)<\infty.
 \tag{FT9}
\]

To obtain (FT9), expand the exponential and use `(2p-1)!!/p!` and the geometric-binomial series. Bounded coefficients in (FT8) can alternatively be handled by a finite Hölder inequality.

## 3. The full FK path is a Hilbert-valued colored sum

Fix real Schwartz probes `f_1,...,f_m`, put `I=[0,log b]`, and use the Hilbert space

\[
 \mathcal H=H^{K+1}(I;\mathbb R^m),\qquad
 \|z\|_{\mathcal H}^2
 =\sum_{i=1}^{m}\sum_{j=0}^{K+1}
       \int_I|z_i^{(j)}(t)|^2\,dt.
 \tag{FT10}
\]

For an arbitrary real anchor `R>=2`, set

\[
 Z_R(t)=\bigl(X_{Re^t}(f_i)\bigr)_{i=1}^{m},
 \qquad
 a_{C,R}(t)
 =\left(\frac{\sum_{x\in C}f_i(x/(Re^t))}{\Gamma_{Re^t}}\right)_{i=1}^{m}.
 \tag{FT11}
\]

All the normalizers in (FT11) are those of the exact same-state reference in (FT1). Conditional on the FK bonds,

\[
 Z_R=\sum_C\epsilon_C a_{C,R}
 \quad\text{as an }\mathcal H\text{-valued random variable}.
 \tag{FT12}
\]

For each fixed `R`, convergence is even absolute in `mathcal H`: the sum of the norms of the one-site trajectory coefficients is finite by the Schwartz bounds, uniform on the fixed interval and for its finitely many derivatives. Grouping those site coefficients by cluster proves absolute convergence of the cluster paths. Thus there is no unmentioned interchange of a conditionally convergent cluster series with a time derivative.

Define the random trace budget

\[
 Q_R=\sum_C\|a_{C,R}\|_{\mathcal H}^2
     =\mathbb E[\|Z_R\|_{\mathcal H}^2\mid\omega].
 \tag{FT13}
\]

Equations (FT8)--(FT9) and Jensen's inequality over the finite jet index and the finite time interval give

\[
 \sup_{R\ge2}\mathbb E e^{c\|Z_R\|_{\mathcal H}^2}<\infty
 \quad\text{for some }c>0.
\]

Indeed, write the sum of integrals in (FT10) as its total measure times an average, apply Jensen to that average, and choose `c` smaller than the finitely many constants in (FT9) divided by this total measure. Conditional Jensen in (FT13) then yields

\[
 \boxed{\sup_{R\ge2}\mathbb E e^{cQ_R}<\infty.}
 \tag{FT14}
\]

In particular every fixed moment of `Q_R` is uniformly bounded. The constants depend on `K`, `b`, the probe list, and the reference. There is no assertion uniform in an increasing probe dimension or derivative order.

## 4. One retained set on the entire interval

For this `R`, order the trajectories by their Hilbert norm,

\[
 \|a_{1,R}\|_{\mathcal H}\ge
 \|a_{2,R}\|_{\mathcal H}\ge\cdots.
\]

A fixed enumeration of lattice sites resolves ties measurably. **This is one ordering for the entire interval `I`.** It can depend on `R`, the geometry, and the chosen jet order. No derivative in `R` of this ordering is claimed or used. When differentiating in `t`, the retained set remains fixed.

Let `gamma_C` be independent standard Gaussian variables, independent of all bonds and colors, and define the actual hybrid path

\[
 \widetilde Z_{R,J}
 =\sum_{k\le J}\epsilon_k a_{k,R}
   +\sum_{k>J}\gamma_k a_{k,R}.
 \tag{FT15}
\]

The Gaussian series converges in `L^2` and almost surely in `mathcal H`, conditionally on the bonds, because its covariance has trace at most `Q_R<infinity`. The second term is a Gaussian **path**, not a collection of independent Gaussian replacements at different times.

Its conditional covariance kernel is

\[
 T_{R,J}(s,t)=\sum_{k>J}a_{k,R}(s)a_{k,R}(t)^{\mathsf T}.
 \tag{FT16}
\]

The exact identity is

\[
 \operatorname{Cov}(\widetilde Z_{R,J}(s),\widetilde Z_{R,J}(t)\mid\omega)
 =\sum_Ca_{C,R}(s)a_{C,R}(t)^{\mathsf T}
 =\operatorname{Cov}(Z_R(s),Z_R(t)\mid\omega).
 \tag{FT17}
\]

The same holds after any time derivatives up to order `K` in either argument. Evaluation of these derivatives is a bounded functional on `mathcal H`, and hence (FT17) follows from the covariance-operator identity in that Hilbert space. In particular, the annealed variance of the self-normalized reference is still exactly one at every time.

This construction retains the random covariance kernel with its full dependence on the retained geometry. It does not replace `T` by `E T`.

## 5. Uniform path approximation

For a four-times Fréchet differentiable functional `F:mathcal H -> C`, define

\[
 M_4(F)=\sup_{z\in\mathcal H,\ \|h\|_{\mathcal H}=1}
             |D^4F(z)[h,h,h,h]|.
\]

If `F` and its required derivatives are bounded, the Hilbert-valued Lindeberg replacement gives

\[
 \boxed{
 |\mathbb EF(Z_R)-\mathbb EF(\widetilde Z_{R,J})|
 \le\frac{M_4(F)}{6(J+1)}\,\mathbb E Q_R^2.}
 \tag{FT18}
\]

The proof is the one-dimensional Taylor formula on each Hilbert line. At a single replacement `epsilon a -> gamma a`, the moments through order three agree. The sum of the two fourth absolute moments is `1+3=4`, so the remainder is at most `M_4(F)||a||^4/6`. The fixed trajectory ordering gives

\[
 \sum_{k>J}\|a_{k,R}\|_{\mathcal H}^4
 \le \frac{Q_R^2}{J+1}.
 \tag{FT19}
\]

First perform the replacements for finitely many clusters. Dominated convergence and the fourth-moment budget pass to the infinite series. The proof also permits a multiplier of absolute value at most one, measurable with respect to the bonds and the retained `J` colors, exactly because these data are unchanged by every tail replacement.

### A polynomially growing fourth derivative

We will need a mild extension. If

\[
 |D^4F(z)[h,h,h,h]|
 \le C_F(1+\|z\|_{\mathcal H}^{q})\|h\|_{\mathcal H}^4,
 \tag{FT20}
\]

for a fixed nonnegative integer `q`, then

\[
 |\mathbb EF(Z_R)-\mathbb EF(\widetilde Z_{R,J})|
 \le \frac{C_{F,q}}{J+1}
       \mathbb E[Q_R^2+Q_R^{2+q/2}]
 \le\frac{C'_{F,q}}{J+1}.
 \tag{FT21}
\]

Here and below a constant polynomial term has the obvious interpretation when `Q_R=0`.

For completeness, condition on the geometry. A sum `W` of any mixture of independent Rademacher and standard Gaussian multiples of Hilbert vectors with squared-norm sum at most `Q_R` satisfies

\[
 \mathbb E[\|W\|_{\mathcal H}^{2p}\mid\omega]
 \le (2p-1)!!\,Q_R^p.
 \tag{FT22}
\]

One proof first works in a finite-dimensional span and integrates the scalar moment bound against an auxiliary standard Gaussian vector `g`. The identity `E_g <g,w>^(2p)=(2p-1)!! ||w||^(2p)` reduces the claim to `E_g (sum <g,a_i>^2)^p <= (2p-1)!! (sum ||a_i||^2)^p`. Diagonalize its nonnegative covariance matrix and use the triangle inequality in `L^p` for the nonnegative weighted squares of independent standard Gaussians. Finite-rank approximation proves the Hilbert statement.

In the Taylor remainder for (FT20), the intermediate point is `W+theta xi a`, with `xi` one standard sign or Gaussian. Its `q`th moment is bounded by `C_q Q_R^(q/2)` by (FT22), Cauchy--Schwarz if needed for odd `q`, and `||a||<=sqrt(Q_R)`. The fourth power of `xi` only changes the fixed moment constant. Summing the remainder and using (FT19) proves (FT21). Equation (FT14) supplies the uniform expectation. This argument is not a moment inequality for the selected tail as an Ising state.

## 6. Characteristic flow and all fixed moment jets

Since `H^(K+1)(I)` embeds continuously into `C^K(I)`, all evaluation maps `z -> z^(j)(t)` for `j<=K` have operator norms bounded uniformly in `t`.

For a fixed `u in R^m`, define

\[
 \varphi_R(t,u)=\mathbb E e^{i\langle u,Z_R(t)\rangle},\qquad
 \widetilde\varphi_{R,J}(t,u)
 =\mathbb E e^{i\langle u,\widetilde Z_{R,J}(t)\rangle}.
 \tag{FT23}
\]

For `0<=q<=K`, the functional

\[
 F_{t,q}(z)=\partial_t^q e^{i\langle u,z(t)\rangle}
\]

is an exponential of absolute value one times a fixed polynomial in the evaluation jets through order `q`. Its fourth Fréchet derivative satisfies (FT20) with exponent at most `q`, uniformly in `t`. Apply (FT21), and use the same moment bounds to pass the time derivative through expectation. We obtain the uniform physical-scale response theorem

\[
 \boxed{
 \sup_{R\ge2}\sup_{t\in I}
 |\partial_t^q\varphi_R(t,u)
  -\partial_t^q\widetilde\varphi_{R,J}(t,u)|
 \le\frac{C_{K,u}}{J+1},\qquad 0\le q\le K.}
 \tag{FT24}
\]

The constants can be chosen uniformly for `u` in any fixed compact set. Endpoints use the one-sided restriction of the smooth original path, or equivalently the extension to a slightly larger fixed interval. No analytic continuation in the scale variable is required.

There is also a joint-time version. Fix finitely many coordinate indices `i_l`, derivative orders `0<=q_l<=K`, and times `t_l in I`. Applying (FT21) to the polynomial product of evaluation jets gives

\[
 \boxed{
 \sup_{R\ge2}\sup_{t_1,\ldots,t_n\in I}
 \left|
 \mathbb E\prod_{\ell=1}^nZ_{R,i_\ell}^{(q_\ell)}(t_\ell)
 -\mathbb E\prod_{\ell=1}^n
       \widetilde Z_{R,J,i_\ell}^{(q_\ell)}(t_\ell)
 \right|
 \le\frac{C_{n,\mathbf q,\mathbf i}}{J+1}.}
 \tag{FT25}
\]

These are the mixed time derivatives of the corresponding joint moments. Coincident times and repeated coordinates are permitted. The total number of probes, moments, and requested derivatives is fixed before taking the scale limit.

At dyadic anchors `R_j=2^j`, choose `J_j=ceil((1+j)^(1+epsilon))`, with `epsilon>0`. Equations (FT24)--(FT25) then have summable errors on every interval `[R_j,bR_j]`, for each fixed requested derivative and moment. With `b=2` these patches cover all sufficiently large real observation scales. In particular the accumulated error in the integral of the first characteristic response over these logarithmic-scale intervals is absolutely summable. This would not follow just by differentiating the pointwise finite-probe approximation from batch 01, whose retained set could jump with the observation scale.

### Compatibility of overlapping physical-scale patches

Let `R'=exp(s)R`, with `0<s<log b`, and put `I_s=[0,log b-s]`. The two original paths agree exactly on their common physical interval:

\[
 Z_R(t+s)=Z_{R'}(t),\qquad t\in I_s.
 \tag{FT25a}
\]

Restricting and translating from either full interval to `I_s` is a norm-at-most-one map between the corresponding Sobolev spaces. Consequently, for a bounded `C^4` functional `F` on `H^(K+1)(I_s)`, two independently constructed retained approximations satisfy

\[
 \left|\mathbb E F(\widetilde Z_{R,J}(\cdot+s))
       -\mathbb E F(\widetilde Z_{R',J'}(\cdot))\right|
 \le C M_4(F)\left(\frac1{J+1}+\frac1{J'+1}\right).
 \tag{FT25b}
\]

This follows by comparing each approximation to the identical path in (FT25a). Its characteristic and moment-jet versions follow from (FT24)--(FT25), including at a shared endpoint. This is consistency of the approximate laws on an overlapping physical interval; it does not claim a small same-sample difference between Gaussian paths built with different retained sets, nor that the scale-normalized field at different physical times is Cauchy.

## 7. An exact retained nonlinear scale response

Specialize now to the single probe `f=psi`, so that

\[
 X(t)=X_{Re^t}(\psi),\qquad \mathbb EX(t)^2=1.
\]

Use the interval-retained set from Sections 3--4 with `K>=1`. Suppress `R` in the notation and put

\[
 a_C(t)=a_{C,R}(t),\qquad b_C(t)=a_C'(t),
\]
\[
 q(t)=\sum_Ca_C(t)^2,\qquad
 B(t)=\sum_Ca_C(t)b_C(t)=\tfrac12 q'(t),\qquad
 R_{31}(t)=\sum_Ca_C(t)^3b_C(t).
 \tag{FT26}
\]

The symbol `Q_R` remains the Hilbert trajectory budget; `q(t)` is the instantaneous scalar conditional variance. Sobolev evaluation and Cauchy--Schwarz imply that `|q(t)|+|B(t)|` is bounded by a constant times `Q_R`, uniformly in time. The same bounds justify differentiation under all expectations. Exact self-normalization gives

\[
 \mathbb E q(t)=1,\qquad \mathbb E B(t)=0.
 \tag{FT27}
\]

Let

\[
 C(t,u;\omega)=\prod_C\cos(u a_C(t)),\qquad
 h(z)=\sin z-z\cos z.
 \tag{FT28}
\]

Differentiate the product by writing each summand with its own cosine omitted; never divide by a cosine. Then the original characteristic flow has the exact identity

\[
 \boxed{
 \begin{aligned}
 \partial_t\varphi_R(t,u)
 ={}&-u^2\operatorname{Cov}_\phi\bigl(B(t),C(t,u;\omega)\bigr)\\
 &-u\,\mathbb E_\phi\sum_C b_C(t)h(u a_C(t))
                      \prod_{D\ne C}\cos(u a_D(t)).
 \end{aligned}}
 \tag{FT29}
\]

The first term uses (FT27). Covariance with a complex characteristic function is bilinear here: `Cov(B,C)=E(BC)-(EB)(EC)`, without complex conjugation. The formula holds at zeros of individual cosines. Absolute convergence follows either from the coefficient summability or from `|h(z)|<=|z|^3/3` and the trajectory budget. The latter bound follows by integrating `h'(z)=z sin z` from zero.

Equation (FT29) identifies two different retained responses. Self-normalization removes only the **mean** covariance velocity. Its covariance with the conditional characteristic function need not vanish. In addition there is a nonlinear cluster-color response which is not specified by the covariance kernel.

For the Gaussian hybrid, put

\[
 C_J(t,u;\omega)
 =\exp\left(-\tfrac12u^2T_{R,J}(t,t)\right)
   \prod_{k\le J}\cos(u a_k(t)).
 \tag{FT30}
\]

Differentiating its fixed head and its actual tail covariance gives the exact **finite-head** response

\[
 \boxed{
 \begin{aligned}
 \partial_t\widetilde\varphi_{R,J}(t,u)
 ={}&-u^2\operatorname{Cov}_\phi(B(t),C_J(t,u;\omega))\\
 &-u\,\mathbb E_\phi\left[
 e^{-u^2T_{R,J}(t,t)/2}
 \sum_{k\le J}b_k(t)h(u a_k(t))
                  \prod_{\substack{\ell\le J\\\ell\ne k}}
                         \cos(u a_\ell(t))\right].
 \end{aligned}}
 \tag{FT31}
\]

Here `B` includes the complete covariance velocity of head and Gaussian tail, and is not replaced by its zero expectation. Equations (FT24) and (FT31) give an explicit retained original-geometry expression for the full characteristic response with uniform `O(1/J)` error.

There is a direct bound on the nonlinear omitted color response in (FT29). By the Sobolev evaluation bound and (FT19),

\[
 \begin{aligned}
 \mathbb E_\phi\sum_{k>J}|b_k(t)|\,|a_k(t)|^3
 &\le C_{K,b}\,\mathbb E\sum_{k>J}\|a_{k,R}\|_{\mathcal H}^4\\
 &\le \frac{C_{K,b}\,\mathbb E Q_R^2}{J+1}.
 \end{aligned}
 \tag{FT32}
\]

Multiplying by `|u|^4/3` bounds that omitted nonlinear term uniformly in `R,t`. No positivity is assigned to the signed velocity `b_C`.

### Fourth-defect response

Conditional coloring gives

\[
 \kappa_4(X(t))
 =3\operatorname{Var}_\phi q(t)-2\mathbb E_\phi\sum_Ca_C(t)^4.
 \tag{FT33}
\]

Its physical-scale derivative is therefore

\[
 \boxed{
 \partial_t\kappa_4(X(t))
 =12\operatorname{Cov}_\phi(q(t),B(t))
   -8\mathbb E_\phi R_{31}(t).}
 \tag{FT34}
\]

For the hybrid, the covariance term is identical and only the head contributes to the conditional fourth cumulant:

\[
 \partial_t\kappa_4(\widetilde X_{R,J}(t))
 =12\operatorname{Cov}_\phi(q(t),B(t))
   -8\mathbb E_\phi\sum_{k\le J}a_k(t)^3b_k(t).
 \tag{FT35}
\]

The difference of (FT34) and (FT35) is bounded by `8` times (FT32). Thus this scalar non-Gaussian response has a particularly simple, uniformly controlled finite-head form. The fourth balance itself was prior input; the interval selection is what makes its scale derivative and uniform tail bound legitimate without a rank-jump term.

## 8. A covariance-only shortcut fails even with an exact physical dilation

The following finite example does not replace the critical cubic state and is not a counterexample to its scaling-limit conjecture. It tests whether a proposed deduction from the conditional coloring and covariance identities is valid.

Take two independent Ising spins at lattice sites `0` and `e_1` in `Z^3`, at zero coupling, and use the smooth Gaussian probe `f(u)=exp(-|u|^2)` on this finite graph. Physical dilation gives the unnormalized source `sigma_0+p(L)sigma_1`, where `p(L)=exp(-1/L^2)`. Its actual variance-normalized form is

\[
 X_L=\frac{\sigma_0+p(L)\sigma_1}{\sqrt{1+p(L)^2}}.
 \tag{FT36}
\]

There are two deterministic singleton FK clusters. The conditional variance is identically `q(L)=1`, hence `B(L)=0` and every covariance-fluctuation term in (FT29) or (FT34) is zero. Nevertheless

\[
 \kappa_4(X_L)
 =-2\frac{1+p(L)^4}{(1+p(L)^2)^2},\qquad
 \frac{d\kappa_4}{dp}
 =\frac{8p(1-p^2)}{(1+p^2)^3}>0\quad(0<p<1).
 \tag{FT37}
\]

Thus covariance control alone cannot remove the nonlinear retained-color response, even for a same-law normalizer and a fixed source undergoing physical dilation. The example has a limit as `L` increases; its role is to disprove the intermediate implication that a deterministic constant conditional covariance makes the characteristic flow stationary. In the original model, any successful covariance route must additionally control the second term in (FT31), or an equivalent higher source response.

## 9. What remains to be estimated in the original state

Choose the dyadic patch budget in Section 6. The full characteristic response on every physical-scale patch differs by an absolutely summable integrated error from the explicit right side of (FT31). What has **not** been established is decay or integrability of that retained right side as the anchor tends to infinity.

A sufficient law-level input, for each fixed finite probe list and compact source-parameter set, would be an integrable bound in logarithmic scale for the sum of the retained covariance-response term and the retained nonlinear-color term. Such a bound must preserve their possible signed cancellation. Separately bounding either summand by the uniform trajectory budget gives only `O(1)`, which is not integrable over an infinite logarithmic-scale interval.

The available estimates therefore provide a continuous real-scale record and a valid differentiated approximation, while leaving a concrete native correlation to control. Summability of approximation errors does not prove that these retained trajectories, their transforms, or their moments form a Cauchy family. The interval covariance kernel stays random throughout.

Even a completed variance-normalized law argument would leave the reference amplitude problem as a separate obligation: (FT1) has not been replaced by the fixed pure power in the original problem. Non-Gaussianity, the permitted exponent, rotation restoration, separated-point smoothness, the Osterwalder--Schrader conditions, and special-conformal covariance retain their original proof obligations.

## 10. Verification scope

The Hilbert replacement and uniform time-derivative estimates are analytic arguments, not consequences of a finite numerical scan. The companion exact check, `check/check_fk_transport.py`, passes **935 exact rational assertions**. It independently compares finite spin enumeration with FK bond/color enumeration on four graphs, checks every possible fixed head size, and checks the physical-dilation covariance-only obstruction. It does not evaluate `beta_c` or certify an infinite-volume limit.

The checker also calibrates the order `1/J` for a derivative. Take `2J` independent signs with `J` trajectories `cos(theta(t))/sqrt(J)` and `J` trajectories `sin(theta(t))/sqrt(J)`, where `theta(t)=pi/4+t-|I|/2` and `0<|I|<pi/2`. Reflection about the midpoint makes all `H^(K+1)` norms equal; a deterministic tie rule may retain the cosine group. The variance is identically one and at the midpoint the derivative of the fourth-moment replacement error has absolute value `2/J`. The Hilbert trace budget is bounded independently of `J`. This shows that an improved derivative rate cannot be obtained from the trajectory moment budget alone. These trajectories are a finite coloring calibration, not a claimed physical dilation in the critical cubic model.

This draft changes no published batch-01 file. It is left for independent review and root integration; no commit or push is performed by this investigator.
