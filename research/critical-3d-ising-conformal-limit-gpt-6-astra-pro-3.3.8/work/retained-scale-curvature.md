# A retained-grid curvature target for the scalar amplitude

Unit: **Ising 3.3.8**. Written 2026-10-08.

**Status.** The projection transfer and the sufficient implication below are proved. The proposed decay or weighted-integral bound on the retained curvature is **unproved**. This is a concrete continuation target on the exact original-state grid record, not a proof of pure-power normalization, an equivalent reformulation advertised as progress, or a new universality assumption. The known geometric-drift identity is credited explicitly; the new input used here is its quantitative transfer to the finite-cell conditional-response record.

## 1. Sources and fixed conventions

Use the exact critical free nearest-neighbor zero-field Ising state from this unit's full problem. All expectations and conditional expectations refer to that one state. Choose the reference `psi` within the class allowed in [amplitude-mechanism.md](amplitude-mechanism.md) to be a nonnegative radial nonincreasing compact smooth plateau, equal to one on a ball containing the unit cube. Use its smooth variance normalizer, and write

\[
A f(u)=-u\cdot\nabla f(u),\qquad
\psi_i=A^i\psi\quad(i=0,1,2),
\]
\[
M_L(f)=\sum_{x\in\mathbb Z^3}\sigma_xf(x/L),
\qquad
\Gamma_L^2=\mathbb E M_L(\psi)^2,
\qquad L\in[2,\infty).
\tag{RC1}
\]

The two sources used are:

| Source | Identity and adopted scope |
| --- | --- |
| This unit, `work/amplitude-mechanism.md` | The independently reviewed conditional cell estimate, signed covariance comparison, `e_{L,r}=chi_r/chi_floor(L)`, real-scale power cutoff, and normalization correction. Author-frozen SHA-256: `931682c864dfee878abd4d2662dac77ea8ea9c7e9cc772fe7eae9a8b6ae13951`. |
| Peer unit, `research/critical-3d-ising-conformal-limit/work/scale-drift.md` | Fully read. Equations (1)--(3) give the smooth geometric drift, its derivative, and uniform covariance bounds; equations (6)--(8) distinguish ratio limits from constant amplitude. Frozen main `27f594bc58edea146ca5e5fe31786d3809807ef5`, Git blob `c941d30cb3f6ca78f80802a151e8628919466b88`. |

The peer's exact differentiation is also reproduced below, so its use does not rely on a conclusion without its hypothesis. No spectral, thermal, or effective-Hamiltonian sign is imported.

## 2. Three explicit sums on the retained grid

For an integer `r>=1`, let

\[
\Sigma_r=\{x\in\mathbb Z^3:\text{some }x_i\in r\mathbb Z\},
\qquad
\mathcal F_r=\sigma(\sigma_x:x\in\Sigma_r),
\qquad
P_r=\mathbb E[\,\cdot\mid\mathcal F_r].
\]

Write the retained grid configuration as `eta`. If `x` lies inside a complementary cell `C`, define the original-temperature finite-cell response

\[
m_{C,x}(\eta_{\partial C})
=\langle\sigma_x\rangle_{C,\,h(\eta)}^{\rm free},
\qquad
h_x(\eta)=\beta_c
\sum_{\substack{z\in\Sigma_r\\|z-x|_1=1}}\eta_z.
\tag{RC2}
\]

Finite-range DLR gives, exactly,

\[
F_i(L,r;\eta):=P_rM_L(\psi_i)
=\sum_{x\in\Sigma_r}\psi_i(x/L)\eta_x
+\sum_C\sum_{x\in C}\psi_i(x/L)m_{C,x}(\eta_{\partial C}),
\quad i=0,1,2.
\tag{RC3}
\]

Only finitely many terms and cell boundaries occur for each `L,r`, since the probes are compactly supported. Thus the three `F_i` are measurable functions of finitely many actual retained spins and finite-cell response functions. Their joint law is the marginal of the prescribed original state; no pair-interaction representation of that marginal is assumed. Spin-flip symmetry implies `E F_i=0`.

The score has a useful spatial distinction: `psi_0` includes the plateau, while `psi_1` and `psi_2` are supported in the transition annulus. The coefficient `psi_2=A^2 psi` can change sign. The estimate sought below must preserve that annular cancellation.

Set

\[
D_{L,r}=\operatorname{Var}(F_0),
\qquad
K_{L,r}=\frac{\operatorname{Cov}(F_0,F_1)}{D_{L,r}},
\]
\[
\boxed{
\mathcal C_{L,r}
=\frac{\operatorname{Var}(F_1)+\operatorname{Cov}(F_0,F_2)}{D_{L,r}}
-2\left[\frac{\operatorname{Cov}(F_0,F_1)}{D_{L,r}}\right]^2.
}
\tag{RC4}
\]

These quantities will only be used when `D_{L,r}>0`, which the approximation bound below guarantees for all sufficiently large scales of the selected cutoff. In particular `mathcal C` contains no proposed or unknown exponent `kappa`.

There is also a directly measurable two-copy form. Let `eta,eta'` be independent copies of the original retained grid law at the same `L,r`; primes denote evaluation on the second copy. Define

\[
\mathscr H_{L,r}(\eta,\eta')
=\frac{F_0^2(F_1'^2+F_0'F_2')-2F_0F_1F_0'F_1'}{D_{L,r}^2}.
\tag{RC5}
\]

Independence of the copies and the zero means give

\[
\mathbb E_{\eta,\eta'}\mathscr H_{L,r}
=\mathcal C_{L,r}.
\tag{RC6}
\]

This displays the proposed native residual as a signed polynomial in six explicit cell-response sums. The normalization `D_{L,r}` is a deterministic second moment of that same record. The intended estimate is for `|E mathscr H|`, not `E|mathscr H|` or a mean-square contraction of the record.

## 3. Exact derivative at fixed grid spacing

Put `t=log L`. With `r` fixed, the conditional projection does not depend on `t`. Local differentiation of the compact lattice sum therefore gives

\[
\partial_tF_0=F_1,\qquad
\partial_tF_1=F_2,\qquad
\partial_tD_{L,r}=2\mathbb EF_0F_1.
\]

Consequently

\[
\partial_t\log\sqrt{D_{e^t,r}}=K_{e^t,r},
\qquad
\partial_tK_{e^t,r}=\mathcal C_{e^t,r}.
\tag{RC7}
\]

Equation (RC7) is asserted **only with `r` held fixed**. If `r=r(L)` has floors or jumps, no derivative of the changing projection is asserted. The comparison in the next section bypasses that issue completely.

## 4. Transfer to the original smooth curvature

Write

\[
k(t)=\partial_t\log\Gamma_{e^t},
\qquad
q_{ij}(L)=\frac{\operatorname{Cov}(M_L(\psi_i),M_L(\psi_j))}{\Gamma_L^2}.
\]

Differentiating the original smooth sums, without a grid, gives the peer's exact identities

\[
k(\log L)=q_{01}(L),
\qquad
k'(\log L)=q_{11}(L)+q_{02}(L)-2q_{01}(L)^2.
\tag{RC8}
\]

For the projected covariances, define

\[
\widetilde q_{ij}(L,r)
=\frac{\operatorname{Cov}(F_i,F_j)}{D_{L,r}}.
\]

The signed covariance comparison and normalizer correction in `amplitude-mechanism.md` imply, for the finite probe list `psi_0,psi_1,psi_2`,

\[
\left|q_{ij}(L)-\widetilde q_{ij}(L,r)\right|
\le C_\psi e_{L,r},
\qquad
e_{L,r}=\frac{\chi_r}{\chi_{\lfloor L\rfloor}},
\tag{RC9}
\]

whenever `C_psi e_{L,r}<=1/2`. To check the denominator, first normalize both families by `Gamma_L`: conditional orthogonality identifies their covariance difference as the residual covariance, of size `O(e)`. Next use `D_{L,r}/Gamma_L^2=1-d_{L,r}`, with `0<=d<=C_psi e`. Dividing by `1-d` changes each uniformly bounded covariance by only `O(e)`. In particular `D_{L,r}>0`.

The same uniform covariance bounds control `q_01` and `tilde q_01`, so the difference of their squares is also `O(e)`. Combining (RC4), (RC8), and (RC9) proves

\[
\boxed{
\left|k'(\log L)-\mathcal C_{L,r}\right|
\le C_\psi e_{L,r}.
}
\tag{RC10}
\]

This statement is pointwise in the pair `(L,r)`. It remains valid after choosing any deterministic integer `r(L)` in its error range, whether or not that choice is continuous or nested. It involves the derivative of the original smooth normalizer only.

Fix once and for all

\[
0<\delta<2/3,\qquad
r(L)=\max\!\left\{1,\,
2^{\lfloor(2/3-\delta)\log_2 L\rfloor}\right\},
\qquad
\mathcal C_L=\mathcal C_{L,r(L)}.
\tag{RC11}
\]

The proved susceptibility estimates give, for **every sufficiently large real `L`**,

\[
e_{L,r(L)}\le C_\delta L^{-2\delta},
\qquad
|k'(\log L)-\mathcal C_L|
\le C_{\psi,\delta}L^{-2\delta}.
\tag{RC12}
\]

Nothing in this comparison differentiates the floor in (RC11).

## 5. A sufficient native estimate, with all-real-scale quantifiers

**Conditional continuation lemma.** Fix `psi,delta,r(L)` as above. Suppose there is `L_0>=2` such that

\[
\boxed{
\int_{L_0}^{\infty}(1+\log L)
\left|\mathbb E\mathscr H_{L,r(L)}\right|\,\frac{dL}{L}
<\infty.
}
\tag{RC13}
\]

The integral is over the full real scale axis. Equivalently one can use weight `1+log(L/L_0)`. The piecewise-continuous retained quantities are measurable. Then there exist finite `kappa in R` and `gamma_psi in (0,infinity)` such that

\[
k(\log L)\longrightarrow\kappa,
\qquad
\frac{\Gamma_L}{L^\kappa}\longrightarrow\gamma_\psi
\quad\text{as real }L\longrightarrow\infty.
\tag{RC14}
\]

**Proof.** Define, for `t>=t_0=log L_0`,

\[
g(t)=|\mathcal C_{e^t}|+C_{\psi,\delta}e^{-2\delta t}.
\]

Increasing `L_0` to the range of (RC12) only removes a finite initial interval. Equation (RC13) gives `int (1+t)g(t)dt<infinity`, while (RC12) gives `|k'(t)|<=g(t)`. Hence `k` has a finite limit `kappa`, and

\[
|k(t)-\kappa|\le\int_t^\infty g(s)\,ds,
\qquad
\int_{t_0}^\infty|k(t)-\kappa|\,dt
\le\int_{t_0}^\infty(s-t_0)g(s)\,ds<\infty.
\tag{RC15}
\]

The last inequality is Tonelli's theorem for the nonnegative bound. Thus `log Gamma_(e^t)-kappa t` has a finite real limit `c_psi`, giving `gamma_psi=exp(c_psi)>0`. The quantitative tail bound is

\[
\left|\log\frac{\Gamma_L}{\gamma_\psi L^\kappa}\right|
\le
\int_L^\infty\log(v/L)
\left(|\mathcal C_v|+C_{\psi,\delta}v^{-2\delta}\right)\frac{dv}{v}.
\tag{RC16}
\]

This proves full real-scale convergence directly, without a separate interpolation assumption between dyadic points. \(\square\)

A concrete stronger target is the following single signed boundary-response estimate: there exist `omega>0`, `C<infinity`, and `L_0<infinity` such that, **for every real `L>=L_0`**,

\[
\boxed{
\left|
D_{L,r}\big(\mathbb EF_1^2+\mathbb EF_0F_2\big)
-2\big(\mathbb EF_0F_1\big)^2
\right|
\le C L^{-\omega}D_{L,r}^2,
\qquad r=r(L).
}
\tag{RC17}
\]

Equation (RC17) is exactly `|E mathscr H|<=C L^(-omega)` for the explicitly defined retained response record. It has no `kappa` parameter and implies (RC13). With `epsilon=min(omega,2delta)>0`, the proof yields

\[
|k(\log L)-\kappa|\le C'L^{-\epsilon},
\qquad
\left|\log\frac{\Gamma_L}{\gamma_\psi L^\kappa}\right|
\le C''L^{-\epsilon}.
\tag{RC18}
\]

The constants can absorb the factors `epsilon^(-1)` and `epsilon^(-2)` from the two integrations. A bound only at `L=2^j` is not the hypothesis of this lemma; controlling values on those points alone does not establish (RC13) between them.

## 6. Why this asks for more than a ratio limit

A fixed-ratio limit `Gamma_(bL)/Gamma_L -> b^kappa` for every fixed `b>0` permits a slowly varying factor. For example, the scalar function

\[
\Gamma_L=L^\kappa(\log L)^\alpha,\qquad L>1,
\tag{RC19}
\]

has all those ratio limits for every real `alpha`, but its pure-power amplitude tends to zero or infinity when `alpha` is nonzero. Here

\[
k(t)=\kappa+\alpha/t,\qquad k'(t)=-\alpha/t^2.
\]

Even the unweighted total variation `int |k'(t)|dt` is finite, while its first logarithmic moment diverges. The weight in (RC13) pays for the second integration that fixes the amplitude. This example is a scalar logical countercheck, not an alternative construction of the prescribed Ising state.

Conversely the weighted absolute criterion is sufficient rather than necessary: `Gamma_L=L^kappa exp(sin(log L)/log L)` has pure-power amplitude one, but its logarithmic curvature has a nonintegrable weighted absolute value. Thus (RC13) is a stronger native cancellation target, not a tautological equivalent form of the desired amplitude conclusion. Polynomial decay in (RC17) is stronger still.

## 7. What a continuation must actually estimate

The proved new transfer places the curvature on a sparse, explicit original-state record. To exploit it, a future argument must bound the signed bulk/annular cancellation in (RC17), or its weighted integral, using properties of the retained marginal and the nonlinear finite-cell responses in (RC2). Both terms are generally of their natural order before cancellation. Applying absolute covariance envelopes or triangle inequalities separately to them gives only an order-one bound after normalization.

The uniform conditional covariance estimate controls what the grid projection discards. It does not make the retained curvature small. Likewise, the tower identity compares different cell sizes at one fixed `L`; it gives no sign or decay for (RC4) as the physical scale changes. GKS and GHS do not give a geometric sign for the `A^2 psi` term, and the exact finite Ising reversals in the cited scale-drift note exclude that universal shortcut. The retained marginal cannot be replaced by a positive pair Hamiltonian without a new argument.

A useful next attempt should therefore keep the spatial annulus and the signed response combination intact, for example by an exact identity relating the plateau/annulus response terms before applying any absolute bound. Proving decay of each random response or comparing the same-sample fields in mean square is not required by this target and would impose a different, generally excessive condition.

Even if (RC13) or (RC17) were proved, this lemma would establish a finite scalar exponent and a fixed positive reference amplitude only. It does **not** locate `kappa` in the interval required by the full problem, establish a non-Gaussian limit, prove full field-law uniqueness, or give rotation or special-conformal covariance. Those conclusions require their own original-state estimates. No part of the presently unproved native bound is asserted as a completed result.

## 8. Verification scope

The author reconstructed (RC7)--(RC10) directly from finite-probe differentiation, conditional orthogonality, and the reviewed denominator correction. The implication (RC13)--(RC18) is an elementary two-integration argument with an explicit real-scale tail bound. No numerical check or new estimate on the critical model enters the proof. Root independently proposed the same retained-curvature formula before reading this note and will review the completed exposition; that agreement is not itself recorded as a completed review.
