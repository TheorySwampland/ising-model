# Vanishing thermal shell with fixed four-source loss

Research date: 2026-10-08. This note gives an actual source-excluding thermal response for the four prescribed nonnegative smooth profiles. A fixed compact physical shell can be weakened by an amount tending to zero so that the resulting mixed fourth deficit is a vanishing fraction of its critical value. The construction uses homogeneous subcritical sharpness, a finite GHS boundary estimate, FK conditioning, and the already proved fourth-deficit coupling monotonicity. No current Hölder transport is used.

## Statement

Fix nonzero nonnegative functions \(f_1,\ldots,f_4\in C_c^\infty(\mathbb R^3)\) with pairwise disjoint supports \(K_i\), and put

\[
w_{i,R}(x)=b_R f_i(x/R),\qquad
M_{i,R}=\sum_xw_{i,R}(x)\sigma_x,\qquad b_R>0.
\tag{1}
\]

The common normalization \(b_R\) is arbitrary and is held fixed along every coupling change. There is a bounded physical neighborhood \(\Omega\), whose closure misses all four \(K_i\), and a finite edge window

\[
W_R=\{e:\text{the midpoint of }e/R\text{ lies in }\Omega\},
\qquad |W_R|\le CR^3,
\tag{2}
\]

with the following property. Give edges in \(W_R\) coupling \(\beta_c-s\), give every other edge coupling \(\beta_c\), and denote the resulting canonical state and deficit by

\[
K_R(s)=\beta_c-s\mathbf1_{W_R},\qquad
Q_R(s)=-\kappa_{K_R(s)}(M_{1,R},M_{2,R},M_{3,R},M_{4,R}).
\tag{3}
\]

For \(0<s\le\beta_c/2\), let

\[
\mathfrak m(s)=\inf_{x\ne0}
\frac{-\log G_{\beta_c-s}(0,x)}{\|x\|_1}>0.
\tag{4}
\]

There are constants \(C,\gamma>0\), independent of \(R,s,b_R\), such that for all sufficiently large \(R\),

\[
\boxed{
0<\frac{Q_R(s)}{Q_R(0)}
\le\min\{1,CR^8e^{-\gamma R\mathfrak m(s)}\}.
}
\tag{5}
\]

Consequently there is a deterministic nonincreasing choice \(s_R\downarrow0\), specified below using only the homogeneous subcritical two-point functions and the fixed geometry, for which

\[
\boxed{\frac{Q_R(s_R)}{Q_R(0)}\le CR^{-4}.}
\tag{6}
\]

For derivatives with respect to individual couplings, \(Q_R(J)\) denotes the same fixed-weight mixed deficit at the coupling vector \(J\). Define the actual response along this path by

\[
\mathcal R_R(s)=\sum_{e\in W_R}\partial_{J_e}Q_R\bigl(K_R(s)\bigr)
=-Q_R'(s)\ge0.
\tag{7}
\]

Then

\[
\boxed{
\int_0^{s_R}\mathcal R_R(s)\,ds
\ge(1-CR^{-4})Q_R(0),
\qquad
\int_0^{s_R}\frac{\mathcal R_R(s)}{Q_R(s)}\,ds
\ge4\log R-\log C.
}
\tag{8}
\]

In particular some \(t_R\in(0,s_R)\) satisfies

\[
\frac{\mathcal R_R(t_R)}{Q_R(0)}
\ge\frac{1-CR^{-4}}{s_R}\longrightarrow\infty.
\tag{9}
\]

The theorem provides no explicit power law for \(s_R\) and does not place the response in (9) at the critical endpoint \(s=0\). It is a relative response theorem, not a positive continuum fourth-amplitude theorem.

The subsequent [charged-cut response estimate](stopping-residual-charge-bonus.md#endpoint-in-the-unchanged-thermal-collar) supplies the weaker unconditional endpoint bound \(\mathcal R_R(0)/Q_R(0)\ge cR e^{-CR^2}\) in this same source-excluding window. It keeps the four original profiles and uses complete separating cuts within the existing collar. This exponentially small lower bound does not move the large mean-value response in (9) to the endpoint.

The subsequent [polynomial critical support-bridge floor](pair-critical-bridge-floor.md) strengthens the endpoint conclusion to \(\mathcal R_R(0)/Q_R(0)\ge cR^{-27}\), with the same four profiles, collar, and cooling coordinates. Its original critical ordinary-leg and actual current bridge-count estimates are at least \(cR^{-8}\). This polynomial floor leaves the staircase unchanged and does not place the large mean-value response in (9) at the endpoint or prove a nonzero continuum fourth amplitude.

## Fixed source-excluding geometry

Because the compact supports are disjoint, choose a finite union \(P\) of closed axis-parallel physical cubes such that \(K_1\subset\operatorname{int}P\) and \(P\cap(K_2\cup K_3\cup K_4)=\varnothing\). A sufficiently fine finite cubical cover of a small neighborhood of \(K_1\) has these properties, even if the supports have many components or one support surrounds another. The boundary \(\partial P\) lies in a finite union of bounded rectangular faces.

Choose \(\eta>0\) so small that every support is at sup-norm distance at least \(10\eta\) from \(\partial P\), and set

\[
\Omega=\{u:\operatorname{dist}_\infty(u,\partial P)<3\eta\}.
\tag{10}
\]

This fixes \(\Omega\) independently of \(R,s\). Its closure misses the sources. Let

\[
Z_R=\{z\in\mathbb Z^3:
\operatorname{dist}_\infty(z,R\partial P)\le1\},
\qquad r_R=\lfloor\eta R\rfloor.
\tag{11}
\]

The finite face cover gives \(|Z_R|\le CR^2\). For all sufficiently large \(R\), every edge touching the cube \(B_\infty(z,r_R)\), including its boundary-crossing edges, belongs to \(W_R\), for every \(z\in Z_R\).

Every nearest-neighbor path from a source-1 site to a source-2 site crosses \(R\partial P\) and therefore visits \(Z_R\). Each such visited vertex is at distance greater than \(r_R\) from the source endpoints. Hence an open FK path between these two sources implies that some \(z\in Z_R\) connects to the exterior of \(B_\infty(z,r_R)\).

## Subcritical ball estimate

The only imported sharpness input is [Duminil-Copin–Tassion, *A new proof of the sharpness of the phase transition for Bernoulli percolation and the Ising model*, Theorem 2.1(3), printed p. 9](https://www.ihes.fr/~duminil/publi/sharpness%20perco%20Ising.pdf), in the January 20, 2018 corrected version. For every finite-range homogeneous Ising model at \(\beta<\beta_c\), it supplies a positive exponential rate for the infinite-volume two-point function. This proves the strict positivity in (4); the free state is below the displayed plus-state correlation. The critical comparison conventions are those already used in the unit.

The required plus-boundary estimate follows from a finite GHS calculation. In a cube \(B=B_\infty(z,r)\), pin the exterior neighbors to plus. The resulting model on \(B\) has coupling \(\beta'\) internally and nonnegative boundary fields

\[
h_y=\beta'\#\{u\notin B:u\sim y\}\le6\beta_c,
\qquad 0<\beta'\le\beta_c.
\]

Let \(F(t)=\langle\sigma_z\rangle_{B,\beta',th}\). Spin symmetry gives \(F(0)=0\). The nonuniform-field GHS inequality gives

\[
F''(t)=\sum_{y,u}h_yh_u
\kappa_{B,\beta',th}(\sigma_z,\sigma_y,\sigma_u)\le0.
\]

Its hypotheses for arbitrary nonnegative fields on a finite ferromagnetic pair graph are stated explicitly in [Camia–Garban–Newman, *Planar Ising magnetization field I*, Theorem 3.6, printed p. 27](https://arxiv.org/pdf/1205.6610); the inequality itself is not restricted to their planar application. Thus

\[
\begin{aligned}
m^+_{B,\beta'}(z)
&=F(1)\le F'(0)
=\sum_yh_yG^{\rm free}_{B,\beta'}(z,y)\\
&\le CR^2e^{-\mathfrak m(s)r}
\quad\text{if }\beta'=\beta_c-s\text{ and }r\asymp R.
\end{aligned}
\tag{12}
\]

The last step uses ferromagnetic domain monotonicity, (4), and the \(O(r^2)\) inner boundary sites. The prefactor can be chosen uniformly for \(0<s\le\beta_c/2\).

Now work in any finite free outer box containing the shell and all these local balls. Conditional on all FK edges with neither endpoint in a local ball, the induced partition of its exterior neighbors is dominated by full wiring. Every internal and boundary-crossing ball edge remains random and has the same softened coupling \(\beta_c-s\). Therefore

\[
\phi_{K_R(s)}(z\leftrightarrow B_\infty(z,r_R)^c)
\le m^+_{B_\infty(z,r_R),\beta_c-s}(z).
\tag{13}
\]

Full wiring here is the usual plus condition on the exterior neighbors; the finite boundary fields in (12) include the crossing edges. No critical exterior one-arm estimate is used. Combining the deterministic path observation, the union bound over \(Z_R\), and (12) gives, uniformly in the outer box,

\[
\epsilon_R(s):=
\sup_{\substack{x\in\operatorname{supp}w_{1,R}\\
y\in\operatorname{supp}w_{2,R}}}
G_{K_R(s)}(x,y)
\le CR^4e^{-\gamma R\mathfrak m(s)}.
\tag{14}
\]

After increasing \(C\), take \(\gamma=\eta/2\), since \(r_R\ge\eta R/2\) at large \(R\). The estimate passes to the canonical infinite-volume state at fixed \(R,s\).

## Four-source normalization

Write \(A_{i,R}=\sum_xw_{i,R}(x)\) and \(C_{ij,R}(s)=\langle M_{i,R}M_{j,R}\rangle_{K_R(s)}\). The switching upper bound and ordinary two-point coupling monotonicity give

\[
Q_R(s)\le2C_{12,R}(s)C_{34,R}(s)
\le2\epsilon_R(s)A_{1,R}A_{2,R}C_{34,R}(0).
\tag{15}
\]

For the denominator, the [source-star lower bound](collective-response-transfer.md) is

\[
-U_{4,c}(x_1,x_2,x_3,x_4)
\ge2G_c(x_1,x_3)G_c(x_2,x_3)G_c(x_3,x_4).
\tag{16}
\]

All four physical supports lie in one fixed bounded set. The critical pointwise lower estimate \(G_c(x,y)\ge c(1+\|x-y\|_\infty)^{-2}\), already source-qualified in that note, gives \(G_c(x_1,x_3),G_c(x_2,x_3)\ge c_*R^{-2}\) on the indicated source tuples. Summing every source coordinate independently in (16) yields

\[
Q_R(0)\ge2c_*^2R^{-4}
A_{1,R}A_{2,R}C_{34,R}(0)>0.
\tag{17}
\]

Dividing (15) by (17) cancels the unchanged covariance \(C_{34,R}(0)\) and both source masses before any scaling estimate:

\[
\frac{Q_R(s)}{Q_R(0)}\le c_*^{-2}R^4\epsilon_R(s).
\tag{18}
\]

Equations (14) and (18) prove the exponential part of (5). The bound by one is precisely the fourth-deficit coupling monotonicity proved by the [exact clock theorem](signed-energy-product.md). The weights have never been fused, retuned, or rescaled during the perturbation. The normalization \(b_R\) cancels entirely. Positive couplings and the source-star inequality also give \(Q_R(s)>0\) throughout the stated range.

## A deterministic vanishing weakening

Set \(s_n=\beta_c/(2n)\). For all sufficiently large \(R\), define

\[
n_R=\max\left\{1\le n\le\lfloor R\rfloor:
\mathfrak m(s_n)\ge\frac{12\log R}{\gamma R}\right\},
\qquad s_R=s_{n_R}.
\tag{19}
\]

The set is nonempty eventually because \(\mathfrak m(s_1)>0\). For each fixed \(n\), its defining inequality holds for every sufficiently large \(R\), so \(n_R\to\infty\) and \(s_R\to0\). Since \(\log R/R\) decreases for \(R>e\) and the integer cap increases, \(n_R\) is eventually nondecreasing. Choose one sufficiently large starting scale and extend \(s_R\) constantly to smaller \(R\), preserving the nonincreasing choice also when \(R\) ranges over real values.

Inserting (19) in (5) gives \(Q_R(s_R)/Q_R(0)\le CR^{8-12}=CR^{-4}\), proving (6). This is a choice based on the actual homogeneous subcritical exponential mass, not a condition imposed on the unknown fourth deficit. The known sharpness theorem supplies positivity of each mass but no explicit dependence needed to turn (19) into a power of \(R\).

## Response and order of limit

At fixed \(R\), the changed edge set is finite. The [critical uniqueness argument](thermodynamic-limit.md) applies along the whole path: these couplings are nonnegative and dominated by \(\beta_c\), so every plus-state magnetization is at most the vanishing homogeneous critical plus-state magnetization. The plus and minus states therefore coincide, and free boxes converge to this unique state.

The critical expectation tilted by \(\exp[-s\sum_{e\in W_R}\sigma_e]\), divided by its strictly positive expectation, has the modified Gibbs specification and hence is exactly that unique state. This bounded local tilt gives differentiability, the usual edge derivative, and passage of the derivative through free-box exhaustion. Every source observable and energy insertion is supported on a finite set at this stage, so the necessary derivatives of the normalized tilt are bounded local expectations. Each source sum is finite before \(R\) is allowed to increase.

The clock theorem gives \(\mathcal R_R(s)\ge0\). Integrating (7), and then its logarithmic form, gives the exact identities

\[
\int_0^{s_R}\mathcal R_R(s)\,ds=Q_R(0)-Q_R(s_R),
\qquad
\int_0^{s_R}\frac{\mathcal R_R(s)}{Q_R(s)}\,ds
=\log\frac{Q_R(0)}{Q_R(s_R)}.
\tag{20}
\]

Equation (6) proves (8), and the integral mean bound proves (9). The critical pointwise lower input enters only after the outer-volume limit at fixed \(R\); it is not asserted uniformly near arbitrary free boundaries.

This produces a source-excluding thermal path with an actual almost-total relative loss over a vanishing coupling interval. It lies outside the specified source-window response-plus-Hölder certificate analyzed in [thermal-response-budget.md](../msg/thermal-response-budget.md). Moving the large derivative in (9) to \(s=0\), giving a useful power scale for \(s_R\), or turning this relative response into a nonzero limiting fourth amplitude requires further estimates. No such conclusion is asserted here.

## Critical contact consequence

The separately proved [thermal-contact comparison](../msg/fourth-monotone-contact.md) converts the same relative loss into an estimate under the original critical collision-component law. With \(N_R=|K\cap V(W_R)|\), \(\kappa_R=-\log(1-s_R/\beta_c)\), and \(A_c=6\beta_c\coth\beta_c\), it gives

\[
\mathbb E_{\nu_{R,\mathrm{crit}}}e^{-A_c\kappa_RN_R}\le CR^{-4},
\qquad
\nu_{R,\mathrm{crit}}\!\left(
N_R\le\frac{2\log R}{A_c\kappa_R}\right)\le CR^{-2}.
\]

The proof retains the exact component and partition normalizations, then bounds the conditional edge multiplicities before passing to the critical component-set law. It requires no infinite colored-current law. These contact estimates concern a fixed compact physical shell excluding the four sources; their mass-dependent scale has no proved comparison with \(R\). The full derivation and its [independent review](../msg/fourth-monotone-contact-review.md) retain this qualification.

## Review

The subsequent [critical-endpoint transport](../msg/critical-shell-response.md) expresses the logarithmic loss as its original endpoint tangent response plus twice an exact vacuum fluctuation cost minus a nonnegative numerator gap. The available \(CR^4\tau_R^2\) cost allowance makes the certificate obtained from this note's capped staircase and guaranteed logarithmic loss eventually zero. This does not upper-bound the actual critical response or the exact cost; it identifies the missing fluctuation control needed by that transport route. Its [independent review](../msg/critical-shell-response-review.md) checks the identity and finite curvature calibrations.

The later [skeleton-localization theorem](critical-response-localization.md) retains the exterior cancellation in that transport. Its correction is an explicit vacuum deletion cost averaged under the original charged-skeleton law. The same factorization transfers this note's relative loss to compact contact of the skeleton itself and to an exact residue-vacuum clearing experiment. The localized cost cancels arbitrary bridge-attached vacuum spectators, but its required macroscopic bound remains unproved.

The [independent actual-manuscript review](../msg/fourth-monotone-response-review.md) passed the subcritical ball argument, GHS boundary fields, FK boundary domination, fixed-profile source-star cancellation, vanishing-weakening diagonal, and order of limit. The research lead separately read and reconstructed the complete proof and reopened the primary sharpness and general finite-graph GHS statements. The contact consequence has the separate written audit linked above. The result is a derived application of those established inequalities and the unit's clock and source-star theorems; historical novelty is not claimed.

The later [parity response theorem](parity-response-control.md) proves an actual length-exponential response floor throughout this same thermal path and a critical upper bound \(\delta_R(0;W_R)\le CR^2\log R\). It also gives relative stability of the same deficit for initial tangent cooling with \(u_RR^2\log R\to0\). This note's prescribed staircase satisfies \(\tau_R\ge c/R\), so it lies outside that sufficient stability regime; the fixed-loss conclusion and original source normalization are retained.
