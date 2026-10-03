# Even Gaussian-channel information from tilted covariance control

Written 2026-10-03 after the partition obstruction batches. This note returns to the microscopic information estimate used for the critical-lattice target. It proves a quantitative analytic reduction, including a version that only needs covariance control in a shrinking field cube. The required uniform covariance bound for the actual critical cubic-lattice overlap law is **not** proved here. Neither the preceding finite partition results nor the concurrently added Gaussian-completion theorem supplies it.

The concurrent remote integration base is `cfbd0fe7bc5a65c684234fdcc33484374fa5e48e`. The finite fourth-defect identity in [the Gaussian-readout note](gaussian-readout-admissibility.md) was read directly; its coordinate-channel case is rederived below. The predecessor remains read-only.

## 1. A finite symmetric input and the precise covariance hypothesis

Let `X` be a sign vector in `{-1,1}^n` with a globally sign-symmetric law `mu`. A target `H` is jointly distributed with `X`; its conditional mean `f(x)=E[H|X=x]` is assumed even. Observation noise is independent. Put

\[
Y_s=\sqrt{s}\,X+Z,\quad Z\sim N(0,I_n),\qquad
I_H(s)=\operatorname{Var}(\mathbb E[H\mid Y_s]).
\tag{1}
\]

For an external field `h`, define the **linear tilt** and its covariance by

\[
\mu_h(x)=\frac{e^{h\cdot x}\mu(x)}{\mathbb E_\mu e^{h\cdot X}},
\qquad C_h=\operatorname{Cov}_{\mu_h}(X).
\tag{2}
\]

The global hypothesis is an operator bound

\[
\boxed{C_h\preceq L I_n\quad\text{for every }h\in\mathbb R^n.}
\tag{3}
\]

It is not just a bound at `h=0`, and is not an entrywise comparison with `C_0`. Always `L=n` is valid, since `tr C_h<=n`. Useful applications require a substantially smaller `L`. An empty observed set is handled separately and gives zero information.

**Even-channel theorem.** Under (3), for `0<=s<=1/L`,

\[
\boxed{I_H(s)\le (sL)^2 e^{2(1-sL)}\operatorname{Var}(H)
\le 8s^2L^2\operatorname{Var}(H).}
\tag{4}
\]

For larger `s`, the unconditional bound `I_H(s)<=Var(H)` remains available. The constant eight uses `e^2<8` and is deliberately not optimized. The result allows an arbitrary target whose conditional mean is even, not just a quadratic spin source. It bounds the **full** vector observation, with no fixed-dimensional coarsening.

### 1.1 Why the input being a sign vector matters

The posterior density given `Y_s=y` is proportional to

\[
\mu(x)\exp\{\sqrt{s}\,y\cdot x-s|x|^2/2\}.
\]

Here `|x|^2=n` is constant. Consequently the posterior is exactly `mu_(sqrt{s}y)`, and the observation potential satisfies

\[
U_s(y)=\tfrac12|y|^2-\log\mathbb E_\mu e^{\sqrt{s}y\cdot X}+\text{constant},
\qquad
\nabla^2 U_s=I_n-sC_{\sqrt{s}y}\succeq(1-sL)I_n.
\tag{5}
\]

A bound for linear tilts of a general unbounded input would not by itself justify this step: a quadratic tilt also appears. Diagonally weighted sign coordinates still have constant squared norm, so the same argument applies to them after replacing (3) by the corresponding weighted covariance bound. Arbitrary correlated Gaussian precision is not covered by this simple reduction.

### 1.2 An even-function Poincare lemma

If a smooth even potential `U` satisfies `Hess U>=kappa I`, then every even function `g` under the probability density proportional to `exp(-U)` satisfies

\[
\operatorname{Var}(g)\le\frac1{2\kappa}\mathbb E|\nabla g|^2.
\tag{6}
\]

The same statement holds on a centrally symmetric convex domain with the conditioned density. To check the factor two, let `mathscr L=Delta-grad U dot grad` and solve `mathscr L u=g-Eg`, choosing `u` even. The usual strongly-convex Poincare inequality applies to every odd derivative `partial_i u`, which has mean zero. The integrated Bochner identity therefore gives

\[
\mathbb E(\mathscr L u)^2
=\mathbb E\|\nabla^2u\|_F^2+
\mathbb E[\nabla u^{\mathsf T}\nabla^2U\nabla u]
\ge2\kappa\mathbb E|\nabla u|^2.
\]

Integration by parts against `g-Eg` and Cauchy-Schwarz yield (6). On a smooth convex domain use the Neumann solution; the additional Bochner boundary term is nonnegative. Symmetric convex cubes follow by convex-domain approximation. Smooth approximation and the spectral-gap construction of the Poisson solution extend the calculation to the relevant Sobolev functions. In the present application the posterior mean is smooth and bounded and the potential has Gaussian tails, so the whole-space integrations are integrable.

The ordinary strongly-convex Poincare inequality is the constant-curvature consequence of the Brascamp--Lieb variance inequality ([Brascamp--Lieb, JFA 22 (1976), DOI 10.1016/0022-1236(76)90004-5](https://doi.org/10.1016/0022-1236(76)90004-5)). This proves the even improvement using that standard inequality and the displayed Bochner argument; no stronger ordinary Poincare constant is silently assumed for all functions. The improvement is specific to the even sector.

### 1.3 The Gaussian observation derivative

Let `f_s(y)=E[H|Y_s=y]`. Direct differentiation gives

\[
\nabla_y f_s=\sqrt{s}\operatorname{Cov}(H,X\mid Y_s=y),
\qquad
I_H'(s)=\mathbb E\|\operatorname{Cov}(H,X\mid Y_s)\|^2.
\tag{7}
\]

For clarity, the second identity follows by running the equivalent observation `Z_s=sX+B_s`. Its posterior means are martingales in the observation filtration. The innovation `dW_s=dZ_s-E[X|Z_s]ds` is Brownian, and differentiating the finite posterior sums gives

\[
d\mathbb E[H\mid Z_s]=\operatorname{Cov}(H,X\mid Z_s)\cdot dW_s.
\]

Ito isometry proves (7). Equivalently the finite posterior quotient solves the filtering backward equation. Since `X` has finite support, `H` may first be replaced by `E[H|X]`; the latter is bounded on its finite support, so these steps require no unproved uniform integrability in the graph size.

At a fixed finite input, parity also gives the explicit leading coefficient

\[
I_H(s)=\frac{s^2}{2}\sum_{i,j}\operatorname{Cov}(H,X_iX_j)^2+O(s^3).
\]

It follows by projecting the finite-mixture expansion onto `Y_iY_j-delta_ij`, whose centered Gaussian covariance is `delta_ik delta_jl+delta_il delta_jk`. The finite expansion does not supply a size-uniform remainder. The following argument uses (3) to provide a genuine interval bound instead.

The functions `f_s` and `U_s` are even. Apply (6) with `kappa=1-sL` to obtain

\[
I_H(s)\le\frac{s}{2(1-sL)}I_H'(s),\qquad 0<s<1/L.
\tag{8}
\]

Thus `exp(2Ls) I_H(s)/s^2` is nondecreasing. For `s<T<1/L`,

\[
I_H(s)\le I_H(T)(s/T)^2e^{2L(T-s)}.
\]

Use `I_H(T)<=Var(H)` and send `T` up to `1/L`. This proves (4), without dividing by a possibly zero information value.

## 2. A localized version: only small fields need to be controlled

Suppose `0<=H<=K` and only the following estimate is known:

\[
\boxed{C_h\preceq L I_n\quad\text{when }\|h\|_\infty\le R.}
\tag{9}
\]

Assume `RL>=1` and set `T=1/(2L)`. For `0<s<=T`,

\[
\boxed{I_H(s)\le4e(sL)^2\operatorname{Var}(H)
+\frac{512e\,nK^2s^2}{R^4}
\left(1+\frac{R^2L}{4}\right)e^{-R^2L/4}.}
\tag{10}
\]

**Proof.** Condition the output on the symmetric cube `|y_i|<=R/sqrt{s}`. On it the posterior field belongs to (9), and the conditioned even density has curvature at least `1-sL`. If `epsilon_s` is the probability of leaving the cube, total variance and `0<=f_s<=K` give

\[
I_H(s)\le\frac{s}{2(1-sL)}I_H'(s)+2K^2\epsilon_s.
\tag{11}
\]

The cube's conditional mean is not assumed to equal `E H`; the last term includes the between-event mean difference. Since `Y_s=sqrt{s}X+Z` and `s<=T<=R/2`, a Gaussian union bound gives

\[
\epsilon_s\le2n\exp\{-R^2/(8s)\}.
\tag{12}
\]

Multiplying the resulting differential inequality by `exp(2Ls)/s^2` and integrating from `s` to `T` bounds the error by

\[
8enK^2s^2\int_0^T u^{-3}e^{-a/u}\,du,
\quad a=R^2/8,
\quad
\int_0^T u^{-3}e^{-a/u}\,du
=\frac{1+a/T}{a^2}e^{-a/T}.
\]

The terminal contribution is at most `4e(sL)^2 Var(H)`. Substitution proves (10). No covariance bound outside the field cube is needed; its contribution is controlled by the explicit Gaussian tail and the target's finite bound.

## 3. Consequence for the Ising fourth defect

Let `sigma,sigma'` be matched independent zero-field ferromagnetic Ising replicas, use nonnegative weights, and take

\[
M=\sum_x w_x\sigma_x,\quad V=\mathbb EM^2>0,\quad
D_4=3V^2-\mathbb EM^4=-\kappa_4(M),
\]

\[
X=(\rho_i)_{i\in D},\quad \rho_i=\sigma_i\sigma'_i,
\quad F_i=\mathbb E[M\sigma_i],\quad
r_i=F_i^2,\quad A=\sum_{i\in D}F_i^4,
\quad C=(G(i,j)^2)_{i,j\in D},\quad B=\|C\|_{2\to2}.
\tag{13}
\]

Here `D` is the observation set and `D_4` is a scalar; they are different objects. The squared notation `V^2` means `(E M^2)^2`. Sources need not be observed.

### 3.1 The finite fourth-defect mechanism

Put `A_+=(M+M')^2/4` and `A_-=(M-M')^2/4`. Conditional on the complete overlap coloring, the two equal-color Ising systems are independent, so `Cov(A_+,A_-|rho)=0`. Their conditional expectations are respectively increasing and decreasing functions of the plus-color set, by GKS domain monotonicity and nonnegative source weights.

The color weight is `Z_(2K)(U) Z_(2K)(V_graph minus U)`. Adding a vertex to `U` expands the partition-function ratio into nonnegative even correlations and positive hyperbolic-cosine factors. GKS shows the ratio increases with `U`; hence each factor, and the product, is log-supermodular. A coordinate Gaussian likelihood only adds linear fields in `rho`, preserving this property. Posterior FKG therefore gives `E Cov(A_+,A_-|Y_s)<=0`. Expanding total covariance proves

\[
\boxed{D_4\ge2\{I_o(s)-I_e(s)\},}
\quad
I_o=\operatorname{Var}\mathbb E[MM'\mid Y_s],
\quad I_e=\operatorname{Var}\mathbb E[M^2\mid Y_s].
\tag{14}
\]

The same argument without observations gives `D_4>=0`, hence `Var(M^2)=2V^2-D_4<=2V^2`. This is the coordinate-channel case of the concurrently added [readout identity](gaussian-readout-admissibility.md); no correlated-readout extension is needed here. The only finite-spin inputs are GKS and the positive-measure FKG theorem, not a presumed continuum field.

The linear projection of the odd target on the *whole* output yields

\[
I_o(s)\ge s\,r^{\mathsf T}(I+sC)^{-1}r
\ge\frac{sA}{1+sB}.
\tag{15}
\]

Also `A<=B V^2`, because `Cov(MM',X)=r`, `Var(MM')=V^2`, and the joint covariance matrix is positive semidefinite. These identities use replica matching explicitly.

### 3.2 A global curvature-to-defect inequality

If (3) holds for this overlap marginal, then `L>=B`. Combining (4), (14), and (15) gives, for `sL<=1`,

\[
D_4\ge\frac{2sA}{1+sB}-16s^2L^2\operatorname{Var}(M^2).
\tag{16}
\]

Choose `s=A/(64L^2V^2)` when `A>0`. Since `A<=B V^2<=L V^2`, the smallness requirements hold. Using `Var(M^2)<=2V^2` and `1+sB<=2` gives the explicit bound

\[
\boxed{\frac{D_4}{V^2}\ge\frac1{128}\left(\frac{A}{LV^2}\right)^2.}
\tag{17}
\]

For `A=0` the assertion is just nonnegativity. Taking the unconditional `L=|D|` gives a valid, generally weak finite-volume bound. A volume-independent comparison `L<=C_* B`, when available, would instead give a positive normalized fourth defect whenever `A/(B V^2)` is bounded below. The required critical-cubic bound is not inferred from positivity, FKG, or zero-field covariance alone.

### 3.3 Shrinking-field formulation of the remaining estimate

Consider a sequence of finite systems, or fixed finite probes in free infinite-volume limits, with observation size `n_N`, source maximum

\[
K_N=(\sum_x w_{N,x})^2,
\]

and quantities (13). Suppose `A_N/(B_N V_N^2)>=c>0`. Let

\[
L_N(R_N)=\sup_{\|h\|_\infty\le R_N}\|\operatorname{Cov}_{\mu_{N,h}}(\rho_D)\|,
\qquad x_N=R_N^2B_N.
\]

Assume `x_N` tends to infinity and

\[
\frac{n_N K_N^2}{V_N^2}\,\frac{1+x_N}{x_N^2}e^{-x_N/4}\longrightarrow0.
\tag{18}
\]

If `L_N(R_N)<=C_* B_N` uniformly, equations (10), (14), and (15), with a fixed sufficiently small `s_N B_N=alpha>0`, give

\[
\liminf_N D_{4,N}/V_N^2>0.
\tag{19}
\]

Indeed `alpha<=1/(2C_*)` permits (10), whose main contribution to `I_e/V^2` is at most `8e alpha^2 C_*^2`. The odd term is at least `alpha c/(1+alpha)`. The error divided by `V^2` is bounded by a constant times (18). For example `alpha=c/(64e C_*^2)` makes the linear term dominate. For large `N`, `R_N L_N>=R_N B_N=sqrt(B_N x_N)>=1`, since `B_N>=1` on a nonempty sign observation set.

Consequently, if instead `D_(4,N)/V_N^2` tends to zero, then

\[
\boxed{L_N(R_N)/B_N\longrightarrow\infty.}
\tag{20}
\]

This is an actual consequence for an assumed Gaussian fourth-moment branch, not a statement that the branch has been excluded. A Gaussian branch must exhibit growing overlap susceptibility amplification under some fields inside the prescribed cube.

For a Coulomb-scale test case with `n_N=O(N^3)`, `V_N` bounded above and below, `B_N` and `A_N` comparable to `N`, and `K_N=O(N)`, choose `R_N=(log N)/sqrt(B_N)`. Then (18) holds, while `R_N` tends to zero. These scaling estimates follow, for example, from a stated two-sided Coulomb bound on the relevant spin correlations and a variance-normalized nonnegative block source; they are **hypotheses here**, not new critical-Ising estimates. The useful remaining question is thus a covariance bound under small inhomogeneous *overlap* fields, with the original bubble-scale norm.

For fixed finite probes, the finite-system inequality passes to the free infinite-volume state. The overlap marginal is a finite positive table; linear tilts can be parametrized by `u_i=tanh h_i` in a compact cube. Its tilt denominator is at least `2^n min_x mu(x)>0`. Hence covariance suprema on fixed compact field cubes, as well as the finitely many source moments, are continuous under free-box exhaustion. No exchange of a growing observation set with the thermodynamic limit is assumed.

## 4. What can presently be verified, and what cannot

On an original Ising **tree**, the overlap law is itself the zero-field Ising model with edge reliability `t_e^2`. Ding--Song--Sun, arXiv:2107.09243v3, Corollary 1.3, bounds its truncated spin covariance in every mixed-sign field by its zero-field two-point function. FKG supplies nonnegativity, so Perron comparison yields (3) with `L=B` for every selected subset. Thus (4) is an unconditional full-observation even-information bound on trees with arbitrary source support. It is not the stronger source-profile estimate `C Lambda_D(q) R_D(q)` for arbitrary distant sources. The theorem of Ding--Song--Sun is an external proved dependency, not a result proved by this checker; its precise mixed-sign-field statement was read at [the primary source](https://arxiv.org/html/2107.09243v3#S1).

That dependency cannot simply be applied to the overlap law of a cyclic Ising graph. On a homogeneous square at `t=1/5`, tilt the overlap at vertices 2 and 3 with `tanh h_2=tanh h_3=1/2`, leaving the other fields zero. Exact enumeration gives

\[
(C_0)_{01}=4225/97969,
\quad (C_h)_{01}=6847580025/156896002201,
\]

\[
\boxed{(C_h)_{01}-(C_0)_{01}
=7964958170000/15370944439629769>0.}
\tag{21}
\]

So the entrywise DSS bound fails for this overlap law. This does **not** disprove the weaker operator-norm bound `L<=C_* B`, even for `C_*=1`, and does not disprove a critical-model-specific or localized version. The distinction is important.

The [exact checker](../checks/check_even_channel_curvature.py) verifies the finite posterior identities, evenness, filtering differential identity, matched-replica source moments, initial second-order Hermite coefficient, sample tree-field comparisons, the finite lower bound with certified choices of `L`, and (21). It uses no Gaussian quadrature or Monte Carlo. The analytic channel and localized Poincare inequalities rest on the written proof, not finite testing. See [the report](../output/even-channel-curvature-checks.json) and [self-review](review-even-channel-curvature.md).

This supplies a new, source-specific route from a well-identified covariance estimate to non-Gaussianity. The critical covariance estimate itself, fixed pure-power normalization, full-law uniqueness, and special conformal covariance remain unproved. No independent-agent or proof-assistant certification, and no literature-wide novelty, is claimed.
