# A positive four-point measure controls physical-scale defect flow

Unit: **Ising 3.3.8**. Batch 04. Research date: 2026-10-08 UTC.

**Status.** This note proves an original-model comparison between genuinely
different physical scales, and a small-defect bound for every fixed order of
the dilation response. It then transfers that comparison to a bulk joint
functional of the grid predictor and its random conditional covariance, even
when the grids at the two scales are unrelated. The new input beyond the
earlier conditional Gaussian approximations is the entrywise sign of the
original four-point Ursell function, used as a positive measure in a Gaussian
source transform. It supplies neither a positive limiting defect nor a
contraction of the retained law. The full problem remains open.

`ENTRY.md`, `input/problem.md`, and `input/README.md` were reread in full. All
expectations below are in their prescribed critical free, zero-field,
nearest-neighbor state on `Z^3`.

## 1. The original normalizer is retained

Keep exactly the earlier compact, nonnegative reference `psi`, with
`psi>=1` on `[0,1]^3`, and put

\[
 M_L(f)=\sum_x f(x/L)\sigma_x,\qquad
 \Gamma_L^2=\mathbb E M_L(\psi)^2,\qquad
 X_L(f)=M_L(f)/\Gamma_L,\qquad L\ge2.
 \tag{RF1}
\]

Only the observed probe is now chosen Gaussian:

\[
 g(u)=e^{-|u|^2},\qquad
 v_L=\mathbb EX_L(g)^2.
 \tag{RF2}
\]

In particular `v_L` need not equal one. No Gaussian reference normalization is
silently substituted. The already proved source-envelope and normalization-jet
bounds in [the physical-scale FK note](fk-transport-batch-02.md), (FT3)--(FT8),
give, for fixed Schwartz `f` and every fixed `j`,

\[
 \operatorname{Var}X_L(|f|)\le C_f,\qquad
 \left|\Gamma_L^4\partial_{\log L}^{\,j}\Gamma_L^{-4}\right|\le C_j.
 \tag{RF3}
\]

These bounds need no critical exponent. To recall their native justification,
tile the lattice by translates of a cube of side `floor L`. Translation
invariance and the `L^2` triangle inequality bound each weighted tile by its
coefficient supremum times the same cube variance. Positivity of the two-point
function and the reference lower bound on the cube put that variance below
`Gamma_L^2`. Summability of Schwartz tile suprema proves the first estimate.
Differentiating the deterministic reference variance produces finitely many
covariances of `A^i psi`, where `A=-u dot grad`; the same envelope and
Cauchy--Schwarz prove the second estimate by induction.

There is also a lower bound `v_L>=c_g>0`: on the compact support of `psi`,
`psi<=C g` pointwise. Nonnegativity of every two-point correlation therefore
gives `Gamma_L^2<=C^2 Var M_L(g)`. Consequently

\[
 0<c_g\le v_L\le C_g<\infty.
 \tag{RF4}
\]

Let `h=log L` and `k(h)=partial_h log Gamma_(e^h)`. Equation (RF3) implies
`|k|<=k_0`, so, whenever `L,bL>=2`,

\[
 e^{-k_0|\log b|}\le\Gamma_{bL}/\Gamma_L
                   \le e^{k_0|\log b|}.
 \tag{RF5}
\]

Thus all fixed-factor comparisons below are with the same original-state
normalizer. No new MMS estimate is required.

## 2. The four-point measure and its exact Laplace transform

For ordered lattice quadruples write

\[
 W(x_1,x_2,x_3,x_4)
 =-\operatorname{cum}(\sigma_{x_1},\sigma_{x_2},
                       \sigma_{x_3},\sigma_{x_4})\ge0.
 \tag{RF6}
\]

The sign is the zero-field ferromagnetic four-point inequality, including
coincident positions. The relevant primary random-current identity was read
directly in Aizenman--Duminil-Copin,
[arXiv:1912.07973v4, Sections 3.1--3.2, (3.6)--(3.11)](https://arxiv.org/html/1912.07973v4#S3.SS2).
For distinct positions it represents `W` as twice a product of two-point
functions and a connection probability. For repetitions, the patterns
`4,31,22,211` give respectively
`2, 2G_ab, 2G_ab^2, 2G_ab G_ac`. The sign passes from finite free boxes to the
specified state through bounded spin moments. No four-dimensional decay or
triviality conclusion from that source is used.

Define

\[
 \begin{split}
 K(L)&=-\kappa_4(M_L(g))
      =\sum_{\boldsymbol x}W(\boldsymbol x)
              e^{-R(\boldsymbol x)/L^2},\\
 R(\boldsymbol x)&=\sum_{i=1}^4|x_i|^2,\qquad
 \Delta(L)=K(L)/\Gamma_L^4=-\kappa_4(X_L(g)).
 \end{split}
 \tag{RF7}
\]

Every sum and every fixed derivative is absolutely convergent at fixed
positive `L`, since `W` is uniformly bounded and the weights are Gaussian.
The diagonal quadruple at the origin has `W(0,0,0,0)=2`, hence `K(L)>=2`.
Also `K(L)<=3(Var M_L(g))^2`; the sharper constant 2 is unnecessary. Thus

\[
 0<\Delta(L)\le C_0 \qquad(L\ge2).
 \tag{RF8}
\]

In inverse squared scale `a=L^{-2}`, the function

\[
 \mathcal L(a)=\sum_{\boldsymbol x}W(\boldsymbol x)e^{-aR(\boldsymbol x)}
 \tag{RF9}
\]

is a Laplace transform of a fixed positive measure. In particular
`(-1)^j mathcal L^(j)(a)>=0` for every nonnegative integer `j`, and it is
log-convex. These signs concern the **source dilation parameter** with the
Gibbs law fixed. They assert no thermal derivative sign of `U_4` as couplings
change.

## 3. Actual comparisons between different physical scales

For any `1<b<B`, define

\[
 \theta=\frac{b^{-2}-B^{-2}}{1-B^{-2}}\in(0,1).
 \tag{RF10}
\]

Hölder with respect to the positive measure `W`, applied to
`e^{-R/(bL)^2}=(e^{-R/L^2})^theta(e^{-R/(BL)^2})^(1-theta)`, gives the exact
unnormalized comparison

\[
 \boxed{K(L)\le K(bL)\le K(L)^\theta K(BL)^{1-\theta}.}
 \tag{RF11}
\]

The first inequality is pointwise monotonicity of the Gaussian source weights.
This is not a monotonicity claim about `Delta`.
For an elementary warning, two independent zero-field spins with weights
`1,q`, `0<q<1`, have raw defect `2(1+q^4)` but unit-variance defect
`2(1+q^4)/(1+q^2)^2`. Increasing `q` increases the first and decreases the
second. No normalization-monotonicity inference is made here.

For fixed `B`, apply (RF3) to the fixed enlarged probe `g_B(u)=g(u/B)`. It gives
`K(BL)<=C_B Gamma_L^4`. Divide (RF11) by `Gamma_(bL)^4`, and use (RF5):

\[
 \boxed{
 c_b\Delta(L)\le\Delta(bL)
              \le C_{b,B}\Delta(L)^\theta.}
 \tag{RF12}
\]

The constants are uniform over all real `L>=2`. For example `B=2b` permits
`theta=3/(4b^2-1)`. This compares two different physical observations of the
original state, without requiring a relation between any auxiliary grids.
In particular, for every fixed `b>0` and sequence `L_n->infinity`,

\[
 \Delta(L_n)\longrightarrow0
 \quad\Longleftrightarrow\quad
 \Delta(bL_n)\longrightarrow0.
 \tag{RF13}
\]

For `b<1` apply the proved inequalities to the base `bL_n` and ratio `1/b`.
The result preserves a vanishing four-point-defect branch across fixed
physical ratios; it does not show that such a branch exists or is absent.

## 4. Every fixed dilation derivative becomes small with the defect

Normalize the positive weights in (RF7) to a probability measure `nu_L` on
quadruples, and let

\[
 T=R(\boldsymbol x)/L^2\ge0.
 \tag{RF14}
\]

The important exponential-moment identity has its original normalizer intact:

\[
 \mathbb E_{\nu_L}e^{T/2}
 =\frac{K(\sqrt2 L)}{K(L)}
 \le\frac{C_*}{\Delta(L)}.
 \tag{RF15}
\]

Here `C_*` is obtained from (RF3) with the one fixed probe `g_(sqrt2)`, just as
in Section 3. Increase it if needed so that `C_*/Delta>=e` everywhere. No
probability law of the spins was changed; `nu_L` is a normalized positive
four-point weight used only inside this proof.

For every fixed integer `j>=1`, Chernoff and integration of the tail imply

\[
 \mathbb E_{\nu_L}T^j
 \le C_j\left[1+\log\frac{C_*}{\Delta(L)}\right]^j.
 \tag{RF16}
\]

Indeed `P(T>u)<=min(1,exp(A-u/2))`, where
`A=log(C_*/Delta)`. Split `j integral u^(j-1)P(T>u)du` at `2A`; the remaining
exponential tail is bounded by a constant times `(1+A)^j`. A bare exponential
moment bound without this split would lose the small-defect factor below.

Differentiating `e^{-T}` in `h=log L` gives

\[
 \partial_h^{\,j}e^{-T}=p_j(T)e^{-T},\qquad
 p_0=1,\quad p_{j+1}(T)=2T\{p_j(T)-p_j'(T)\}.
 \tag{RF17}
\]

Thus `p_j` is a polynomial of degree at most `j`, and
`K^(j)(L)=K(L) E_(nu_L)p_j(T)`, where superscripts here mean `h` derivatives.
Using (RF16), then Leibniz with (RF3), proves, for every fixed `j>=0`,

\[
 \boxed{
 \left|\partial_{\log L}^{\,j}\Delta(L)\right|
 \le C_j\Delta(L)
       \left[1+\log\frac{C_*}{\Delta(L)}\right]^j.}
 \tag{RF18}
\]

This improves an `O(1)` source-jet bound precisely near a small four-point
defect. It is an estimate on the actual critical-state source response, not
on a replacement error.

There is an especially direct first-order form. Jensen in (RF15) gives
`E_(nu_L)T<=2 log(C_*/Delta)`, and exact differentiation gives

\[
 \frac{\partial_h\Delta}{\Delta}
 =2\mathbb E_{\nu_L}T-4k(h).
 \tag{RF19}
\]

Consequently

\[
 -4k_0\Delta\le\partial_h\Delta
 \le4\Delta\log(C_*/\Delta)+4k_0\Delta.
 \tag{RF20}
\]

In particular `|Delta'|<=C Delta log(H/Delta)` with a fixed `H>e C_0`.
Writing `y(h)=log(H/Delta(e^h))>=1` gives `|y'|<=C y`, and hence

\[
 e^{-C|t|}y(h)\le y(h+t)\le e^{C|t|}y(h),
 \qquad e^h,e^{h+t}\ge2.
 \tag{RF21}
\]

This is the Osgood form of the propagation estimate. If
`Delta(L_n)->0`, then, for every fixed `T_0<infinity` and integer `j>=0`,

\[
 \boxed{
 \sup_{|t|\le T_0}
 \left|\partial_t^{\,j}\Delta(L_ne^t)\right|
 \longrightarrow0.}
 \tag{RF22}
\]

For `j=0`, use (RF21). For larger `j`, use (RF18) and the elementary limit
`z(1+log(C_*/z))^j->0` as `z->0`. Thus the entire compact physical-scale
trajectory, with every prescribed finite jet, stays on the vanishing-defect
branch. This conclusion by itself concerns the Gaussian probe's fourth
cumulant, not Gaussianity of the full field.

## 5. A bulk joint functional of the predictor and random covariance

For an integer `2<=r<=floor L`, use the actual one-replica grid and define

\[
 P_{L,r}=\mathbb E[X_L(g)\mid\mathcal F_r],\qquad
 Q_{L,r}=\operatorname{Var}(X_L(g)\mid\mathcal F_r),\qquad
 D_{L,r}=v_L-Q_{L,r}.
 \tag{RF23}
\]

Positivity of `g`, finite-cell covariance domination, and the original
two-point function imply `0<=Q<=v_L` pathwise. Thus `0<=D<=v_L`, and total
variance gives `EP^2=ED`. These use `v_L`, not the number one.

Define the annealed joint functional

\[
 \mathcal J(L,r)
 =6\mathbb E(P_{L,r}^2D_{L,r})
   -\mathbb EP_{L,r}^4-3\mathbb ED_{L,r}^2.
 \tag{RF24}
\]

This tests the whole bulk record, including `D>0`; it is not a restriction
to the near-ceiling event from batch 03. The exact original conditional fourth
cumulant identity, with
`T_j=sum_C kappa_j(X_C-P_rX_C|F_r)`, is

\[
 \boxed{\Delta(L)=\mathcal J(L,r)
                     -4\mathbb E(P_{L,r}T_3)-\mathbb ET_4.}
 \tag{RF25}
\]

The normalization change from unit variance is harmless: expanding
`Q=v_L-D`, the terms `6v_L EP^2-6v_L ED` cancel, and the deterministic
`3v_L^2` cancels in the cumulant. The batch-02 arbitrary-field cell bounds
therefore give

\[
 \boxed{|\mathcal J(L,r)-\Delta(L)|\le E_{L,r},\qquad
 E_{L,r}=C_g\varepsilon_{L,r},\quad
 \varepsilon_{L,r}=\left(\frac{\chi_r}{\chi_{\lfloor L\rfloor}}\right)^{3/2}
                            (r/L)^{3/2}.}
 \tag{RF26}
\]

Explicitly, `|T_3|<=4 sum_C a_C^(3/2)`,
`|T_4|<=19 sum_C a_C^2`, and `E|P|<=sqrt(v_L)<=C_g`, with the Gaussian
probe's Schwartz cell budget. Infinite support causes no issue: its
coefficients are absolutely summable at each fixed `L`, and the moment bounds
justify cell truncation. The original Gaussianized scalar
`Y=P+sqrt(Q)Z`, with `Z` independent conditionally, has
`-kappa_4(Y)=mathcal J`; its random `Q` is never averaged.

Put `J_+(L,r)=max(mathcal J(L,r),0)`. Since `Delta>=0`, (RF26) also implies
`|J_+-Delta|<=E`. For **any** two integers `r<=floor L` and
`s<=floor(bL)`, with no divisibility or nesting requirement, (RF12) gives

\[
 \boxed{
 \begin{split}
 J_+(bL,s)+E_{bL,s}
 &\ge c_b\big(J_+(L,r)-E_{L,r}\big)_+,\\
 J_+(bL,s)
 &\le C_{b,B}\big(J_+(L,r)+E_{L,r}\big)^\theta+E_{bL,s}.
 \end{split}}
 \tag{RF27}
\]

The only comparison common to the two records is the same actual-state
four-point measure. This is a physical-scale transfer estimate for a retained
joint quantity, rather than consistency obtained by deleting intermediate
levels of one fixed terminal grid.

For sublinear choices at both endpoints the errors tend to zero. A vanishing
joint fourth defect at one endpoint therefore propagates to every fixed
physical ratio. The estimate does not claim small distance between the two
complete joint distributions.

## 6. The retained physical-scale response inherits the damping

Fix a compact logarithmic interval `[0,log b]`, an anchor `R`, and one grid
spacing `r<=floor R` throughout that interval. The batch-02
[cell physical-scale corollary](cell-scale-path-corollary.md), (CP18)--(CP19),
applies to this same Gaussian probe with the same conditional cell Gaussian
vectors reused at all times. Since the colored replacement preserves the
two-point variance exactly, its fourth-moment jet estimate gives

\[
 \boxed{
 \sup_{0\le t\le\log b}
 \left|\partial_t^{\,j}\{\mathcal J(Re^t,r)-\Delta(Re^t)\}\right|
 \le C_{j,b}\varepsilon_{R,r},\qquad j\ge0\text{ fixed}.}
 \tag{RF28}
\]

Combining with the new native bound (RF18) yields

\[
 |\partial_t^{\,j}\mathcal J(Re^t,r)|
 \le C_j\Delta(Re^t)
       [1+\log(C_*/\Delta(Re^t))]^j
       +C_{j,b}\varepsilon_{R,r}.
 \tag{RF29}
\]

Therefore, if `Delta(R_n)->0` and `r_n=o(R_n)`, all fixed jets of this joint
functional vanish uniformly on the entire compact interval. The random
conditional covariance may still fluctuate strongly in the bulk. This is a
constraint on the signed combination (RF24), not separately on its three
terms. A grid chosen adaptively at each physical time is not differentiated;
its endpoint comparisons are (RF27).

## 7. Two tempting extensions that the argument does not justify

**Mixed-leg Hölder is different.** Entrywise positivity of a symmetric
four-tensor alone does not imply
`W(f,f,f,h)<=W(f,f,f,f)^(3/4)W(h,h,h,h)^(1/4)`.
For example a positive symmetric measure supported only on permutations of
`(a,a,a,b)` has positive left side for `f=1_a,h=1_b`, while both diagonal
terms vanish. This is an abstract positive-measure example, not an Ising
counterexample. The valid Hölder step in (RF11) interpolates the **whole
quadruple weight** under a single measure and never makes that mixed-leg
inference.

**Positive-cone covariance domination is not Loewner domination.** Even a
zero-field finite ferromagnet need not satisfy
`Cov(sigma)-Cov(sigma|record)>=0` as a matrix for every record. In the
previously calibrated star with center `S`, observed `A,B`, and edge tanh
parameters `1/2,4/5`, the original covariance in order `(A,B,S)` is

\[
 G=\begin{pmatrix}1&2/5&1/2\\2/5&1&4/5\\1/2&4/5&1\end{pmatrix}.
 \tag{RF30}
\]

For record `A=-B`, `Var(S|A,B)=3/4`; all other conditional entries vanish.
The Schur complement of `G-diag(0,0,3/4)` in its upper `2x2` block is
`1/4-19/28=-3/7<0`. The source direction
`(-3/14,-5/7,1)` gives that negative quadratic form exactly.
This finite unequal-coupling example does not refute an additional theorem
specific to the cubic critical grid. It does prohibit upgrading the DSS
entrywise argument used in (RF23) to such a general matrix order. In particular
this paper retains its Gaussian **nonnegative** source in (RF7).

## 8. Why positive Laplace structure still leaves a uniqueness gap

Complete monotonicity does not force a unique normalized scale limit. One
explicit positive-measure test is

\[
 d\mu(u)=u^{\alpha-1}[1+\eta\cos(\omega\log u)]\,du,
 \qquad \alpha>0,\quad0<\eta<1.
 \tag{RF31}
\]

Its Laplace transform is

\[
 F(a)=a^{-\alpha}
 \left\{\Gamma(\alpha)+\eta\operatorname{Re}
          [a^{-i\omega}\Gamma(\alpha+i\omega)]\right\}.
 \tag{RF32}
\]

This follows directly by the substitution `v=au` in the absolutely convergent
integral, using Euler's Gamma integral. One can choose `omega>0` small so that
the complex coefficient is nonzero, simply by dominated continuity from its
positive value at zero. Thus `a^alpha F(a)` has a nonconstant periodic
oscillation in `log a`, although the underlying measure is positive and `F`
is completely monotone. With a pure-power denominator the corresponding
normalized defect can stay strictly positive and oscillate. Conversely,
absorbing that oscillation into the denominator would produce a non-pure-power
normalizer with bounded fixed logarithmic jets.

This example is not an Ising state or a negative answer to the unit's problem.
It isolates what positivity, fixed-factor bounds, and the proved damping do
not decide in the interior of a positive-defect branch. We have not supplied
a non-Gaussian lower bound, a covariance fluctuation estimate, summable drift,
or a contraction selecting one retained law. Further genuinely critical
information must exclude such persistent bulk freedom in the original model.

## 9. Provenance, bounded peer intake, and verification

The old source envelopes, reference jets, cell fourth-cumulant bound, and
trajectory approximation are used only with their original same-law
normalizer and their already audited hypotheses. The new steps in this note
are (RF9)--(RF22) and the resulting different-grid physical comparisons and
small-defect joint response (RF27)--(RF29).

At frozen remote main `3a3508a4335e81173eb42b3517cce6b2e4fddad2`, the complete
unit-3.3.6 files `work/fourth-ursell-derivative-attempt.md` (blob
`24e0489e885a14856d69f0f2dc5839e1ecd1703b`) and
`work/source-cumulant-thermal-decomposition.md` (blob
`b6ec61138ded51f671da8538cf6f76382b84dc97`) were read. Their thermal derivative
changes pair couplings under an `exp(lambda X^2)` tilt, and the latter's
observations concern a two-replica allocation. Neither is the fixed-state
physical source dilation or one-replica grid record used here. Their unproved
M4 input is not adopted. No sixth-Ursell assertion, signed-tensor PSD claim,
or generic thermal monotonicity theorem enters this note.

The positive transform and response bounds have complete analytic proofs
above. The new
[`check_retained_joint_flow.py`](../check/check_retained_joint_flow.py)
passed **301 exact rational assertions**, recorded in
[`retained-joint-flow-result.json`](../check/retained-joint-flow-result.json).
It checks the four-point measure and its source cumulant transform on a free
four-site equal-coupling chain, exact inverse-scale log-convexity, the
physical-jet polynomial coefficients, and the explicit covariance and
normalization obstructions. It checks only finite algebra, not an
infinite-volume critical asymptotic. No original temperature is estimated or
fitted. Old manuscripts remain frozen, and this branch does not commit or push.
