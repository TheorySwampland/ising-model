# An even spectral-gap criterion on one inverse-bubble window

Research date: 2026-10-03. The [covariance-inflation construction](overlap-covariance-inflation.md) rules out an all-model proof of fixed-factor tilted-overlap covariance domination. This note retains the useful microscopic information method while separating it from that overly broad auxiliary conjecture. It gives a sufficient criterion using the *actual Gaussian observation distribution* and an explicit obstruction forced by a vanishing fourth defect. The criterion has not been established for the fixed critical cubic model.

## 1. Gaussian observation and the even spectral gap

Let `X` be a finite sign vector whose law is invariant under `X -> -X`. Let `H` be square-integrable with `E[H|X=x]` even. With independent unit Gaussian noise, define

\[
 Y_s=\sqrt{s}X+Z,\qquad p_s=\operatorname{Law}(Y_s),\qquad
 f_s(y)=\mathbb E[H\mid Y_s=y],\qquad I_H(s)=\operatorname{Var}_{p_s}f_s.
\tag{1}
\]

Both `p_s` and `f_s` are even. Define the even Poincare spectral gap, with the usual Euclidean gradient, by

\[
 \lambda_{\rm ev}(s)=
 \inf_{\substack{g(-y)=g(y)\\0<\operatorname{Var}_{p_s}g<\infty}}
 \frac{\mathbb E_{p_s}|\nabla g|^2}{\operatorname{Var}_{p_s}g}.
\tag{2}
\]

The infimum is over the weighted Sobolev domain; smooth even functions give the same variational infimum by approximation. A unit Gaussian has even gap two, not one. Constants are excluded by the variance condition.

The finite-mixture differentiation and filtering identities are

\[
 \nabla f_s=\sqrt{s}\operatorname{Cov}(H,X\mid Y_s),\qquad
 I_H'(s)=\mathbb E\|\operatorname{Cov}(H,X\mid Y_s)\|^2,
\quad
 \mathbb E|\nabla f_s|^2=sI_H'(s).
\tag{3}
\]

For completeness, use the equivalent sufficient observation `W_s=sX+B_s`. The conditional mean of `H` is a martingale with differential `Cov(H,X|W_s) dot d\widetilde B_s`, where `\widetilde B` is the innovation Brownian motion. Ito isometry gives the middle identity; differentiating the finite posterior sum gives the first. Replacing `H` by its finite conditional mean given `X` justifies differentiability and boundedness. This is the same direct finite filtering argument as in [the earlier criterion](even-channel-curvature-criterion.md), not an unproved continuum interchange.

Applying (2) to `f_s` yields

\[
 \lambda_{\rm ev}(s)I_H(s)\le sI_H'(s).
\tag{4}
\]

**Window theorem.** If `lambda_ev(u)>=gamma(u)` for almost every `s<=u<=T`, then

\[
 \boxed{I_H(s)\le\operatorname{Var}(H)
 \exp\left\{-\int_s^T\gamma(u)\frac{du}{u}\right\}.}
\tag{5}
\]

In particular, a constant lower bound `lambda_ev>=gamma` on just that interval gives

\[
 I_H(s)\le(s/T)^\gamma\operatorname{Var}(H).
\tag{6}
\]

To prove (5), integrate (4) backwards from `T` and use `I_H(T)<=Var(H)`. An integrating factor avoids division by zero. No spectral-gap hypothesis at times below `s` is needed.

This theorem does not require a pointwise Hessian bound for `p_s`, a covariance bound for every input tilt, or log-concavity of the output density. A lower bound in (2) remains a substantive analytic hypothesis.

## 2. A source-specific non-Gaussianity criterion

Use two independent copies of a finite zero-field ferromagnetic Ising model, a nonnegative source `M=sum_x w_x sigma_x`, and observe overlaps `X=rho_D`. Put

\[
 V=\mathbb EM^2>0,\quad D_4=3V^2-\mathbb EM^4,\quad
 F_i=\mathbb E[M\sigma_i],\quad
 A=\sum_{i\in D}F_i^4,
\]

\[
 C=(G(i,j)^2)_{i,j\in D},\quad B=\|C\|,\qquad
 r=\frac{A}{BV^2}\in[0,1].
\tag{7}
\]

A nonempty observation set has `B>=1`. An empty set or `A=0` supplies no positive conclusion. The bound on `r` follows from the joint covariance of `MM'` and `rho_D`.

The finite fourth-defect information inequality and linear projection are

\[
 D_4\ge2(I_o(s)-I_e(s)),\qquad
 I_o(s)\ge\frac{sA}{1+sB},\qquad
 \operatorname{Var}(M^2)=2V^2-D_4\le2V^2.
\tag{8}
\]

These are rederived in Section 3.1 of [the preceding note](even-channel-curvature-criterion.md): given the complete overlap colors, the two same-color spin systems are independent; their weighted susceptibilities are respectively increasing and decreasing in the plus-color set. The overlap law is log-supermodular, and independent coordinate Gaussian readouts preserve that property. Posterior FKG gives the first inequality; the second is ordinary linear regression on the full output. Nonnegative source weights and matched replicas are retained throughout.

Fix `gamma>1` and `tau>0`. If the even gap of the complete observation satisfies

\[
 \lambda_{\rm ev}(s)\ge\gamma\qquad
 (\alpha/B\le s\le\tau/B),
\tag{9}
\]

then (6) and (8) give

\[
 \boxed{\frac{D_4}{V^2}\ge
 \frac{2\alpha r}{1+\alpha}-4(\alpha/\tau)^\gamma.}
\tag{10}
\]

Suppose `r>=c>0`, and choose

\[
 \alpha=\min\left\{1,\ \tau/2,\
 \left(\frac{c\tau^\gamma}{8}\right)^{1/(\gamma-1)}\right\}>0.
\tag{11}
\]

Then the right side of (10) is at least `c alpha/2`. Thus a gap bounded strictly above one on this single fixed-ratio inverse-bubble window yields a uniformly positive normalized fourth defect.

The gap lower bound in (9) is not a conclusion of this note for the critical lattice. It replaces, rather than proves, the earlier missing tilted-covariance estimate. No fixed-dimensional reduction of `Y_s` is permitted.

## 3. A Gaussian fourth-moment branch forces a microscopic low even mode

The converse has a concrete test function. Suppose a sequence satisfies `r_N>=c>0` and `D_(4,N)/V_N^2 -> 0`. For fixed `0<alpha<tau`, (8) implies, for all sufficiently large `N`,

\[
 I_{e,N}(\alpha/B_N)
 \ge\frac{c\alpha}{2(1+\alpha)}V_N^2.
\tag{12}
\]

The posterior information is nondecreasing and therefore positive on the whole interval. Its *source-specific Rayleigh quotient* is

\[
 Q_N(s)=\frac{sI'_{e,N}(s)}{I_{e,N}(s)}
 =\frac{\mathbb E|\nabla f_{N,s}|^2}
 {\operatorname{Var}f_{N,s}},\qquad
 f_{N,s}=\mathbb E[M_N^2\mid Y_s].
\tag{13}
\]

Using `I_e(tau/B)<=2V^2`, the exact logarithmic integral is bounded by

\[
 \frac1{\log(\tau/\alpha)}
 \int_{\alpha/B_N}^{\tau/B_N} Q_N(s)\frac{ds}{s}
 =\frac{\log[I_e(\tau/B_N)/I_e(\alpha/B_N)]}{\log(\tau/\alpha)}
 \le\frac{\log[4(1+\alpha)/(c\alpha)]}{\log(\tau/\alpha)}.
\tag{14}
\]

Consequently there is an `s_N` in this interval such that

\[
 \lambda_{{\rm ev},N}(s_N)\le Q_N(s_N)
 \le\frac{\log[4(1+\alpha)/(c\alpha)]}{\log(\tau/\alpha)}.
\tag{15}
\]

For every `delta>0` and `tau>0`, choose `alpha` sufficiently small, independently of `N`, to make the last ratio at most `1+delta`. For example impose `alpha<=min(1,tau/2)` and `alpha^delta<=c tau^(1+delta)/8`. This proves

\[
 \boxed{\text{A vanishing fourth-defect branch with }r_N\ge c
 \text{ forces an even Rayleigh quotient at most }1+\delta
 \text{ within }[\alpha/B_N,\tau/B_N].}
\tag{16}
\]

The witness is the actual nonlinear posterior of the source square, not an unspecified hypothetical eigenfunction. No existence theorem for a discrete eigenvalue is needed; the variational gap suffices. Statement (16) is conditional on the stated moment and source-profile assumptions. It does not assert the branch exists or exclude it.

### Comparison with a Gaussian having exactly the same output covariance

The actual output covariance is `I+sC`. A centered Gaussian with that covariance has even spectral gap `2/||I+sC||=2/(1+sB)`: diagonalize its covariance and use the degree-two Hermite eigenfunctions. If `0<tau<1`, this is at least `2/(1+tau)>1` throughout the same window.

Choosing `delta<2/(1+tau)-1` in (16) separates the microscopic output's even spectral behavior from that covariance-matched Gaussian benchmark. This is not contradicted by convergence of finitely many probes: weak convergence and fixed moments do not control a sequence of Poincare gaps or a growing-dimensional family of posterior functions.

## 4. Relation to tilted curvature and to the new obstruction

If `C_h<=L I` for every tilt and `L<=C_*B`, then `Hess(-log p_s)>= (1-sL)I`. The earlier even-function Bochner argument gives

\[
 \lambda_{\rm ev}(s)\ge2(1-sL)\ge2(1-C_*\tau)
 \quad(s\le\tau/B).
\tag{17}
\]

Thus `tau<1/(2C_*)` supplies (9) with some `gamma>1`. This proves the logical implication from the earlier global sufficient condition to the new one. A converse, or a strict separation within the critical model, has not been proved.

The covariance-inflation counterexamples involve exceptional deterministic linear tilts. They do not establish low even gaps for the Gaussian output laws at inverse-bubble signal strength. In particular, a positive outcome for (9) is not ruled out by those counterexamples. Its proof must involve the actual observation distribution rather than silently restoring the false all-model supremum bound.

## 5. Verification and scope

[The checker](../checks/check_even_spectral_gap.py) verifies the finite posterior derivative identities used in (3), the parity of the source posterior, the odd linear-projection lower bound's covariance quantities, and the algebraic constants and window choices in (10)-(16). It uses exact rational arithmetic. A scalar Gaussian example with target `X^2` checks analytically the sharp equality `Q(s)=2/(1+s Var X)` against the Hermite gap.

No numerical spectral gap of a large critical system is computed or certified. The variational integration is proved above; the missing lower bound (9) is explicitly excluded from the test claims. See [the self-review](review-even-spectral-gap.md).

The principal target still requires fixed pure-power normalization, convergence without subsequences, non-Gaussianity, and conformal covariance. This note isolates a less pointwise sufficient condition for only the non-Gaussianity part. All changes are confined to this unit. No independent-agent or formal-proof certification, and no literature-wide novelty, is claimed.
