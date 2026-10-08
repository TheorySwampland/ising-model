# Positive boundary-geometry response and a native pivotal-mass lower bound

Unit **Ising 3.3.8**, batch 04. Date: 2026-10-08 UTC. The unit entry and both input documents were read completely again, together with the repository `AGENTS.md`. The complete fixed-power, full-sequence, non-Gaussian conformal problem remains open.

**Status.** The boundary-geometry remainder from batch 03 is not merely a positive-semidefinite covariance. In the original model it is also entrywise nonnegative, and splits into two kernels having both properties. A further conditional Bernoulli projection yields a quantitative native lower bound in terms of pivotal cluster masses. In particular the geometry mass dominates the square of an internal-cluster boundary susceptibility trace, with an explicit temperature-dependent coefficient. No same-scale comparison with the bulk susceptibility, or polynomially growing contact-mass lower bound, is claimed.

The previous manuscript [contact-mass-batch-03.md](contact-mass-batch-03.md), SHA256 `0c6aa74384fb7859c5e53fc02f4a771c80dc4df603cf9395a10853ac4522683e`, is kept frozen. Its deliberately limited statement about entrywise positivity is strengthened here by a new proof, not silently changed. Batch-03 publication is `08c9a2bfb9d68af4985323a87780c2e4225a1098`; this batch's fresh read-only peer snapshot is `3a3508a4335e81173eb42b3517cce6b2e4fddad2`.

## 1. A finite-cell version inside the original state

Use the prescribed critical free state `mu` on `Z^3` and its ordinary Edwards--Sokal joint law. Set

\[
p=1-e^{-2\beta_c}\in(0,1),\qquad
C=C_r=\{1,\ldots,r-1\}^3,\qquad
\mathcal F_r=\sigma(\sigma|_{\Sigma_r}).
\tag{CL1}
\]

Let `partial C` be the external nearest-neighbor boundary of `C`, and let `E_C` consist of the nearest-neighbor edges having at least one endpoint in `C`. All the required connection events can be determined on the finite graph with vertices `C union partial C` and edges `E_C`: a path from an interior site to the infinite grid has a first grid hit in `partial C`. Continuing the path beyond that hit is irrelevant.

Write

\[
A_x(\omega)=\mathbf1_{\{x\leftrightarrow\partial C\}},\qquad
b_x(\sigma,\omega)=\sigma_x A_x(\omega),\qquad x\in C.
\tag{CL2}
\]

In the original joint law, `b_x=E[sigma_x|F_r,omega]`: the sign of every cluster hitting the grid is observed, whereas every cluster avoiding it retains a fair sign. Conditioning on the full geometry here does not condition on the interior spins. Given all spins, however, each agreeing edge is an independent Bernoulli `p` coin, and every disagreeing edge is closed. This second description is also exact in the original Edwards--Sokal law.

It is convenient to write the following identities conditional on the actual grid boundary `tau`. Its induced finite Ising law is `mu_C^tau`, which is ferromagnetic even when `tau` has mixed signs. The conditional bond marginal need not be an ordinary free or all-wired FK measure; no FKG claim is made for that mixed-color bond marginal.

Define

\[
Q^\tau(x,y)=\operatorname{Cov}_{\mu_C^\tau}(\sigma_x,\sigma_y),
\quad
K^\tau(x,y)=E[\mathbf1_{\{x\leftrightarrow y, K(x)\cap\partial C=\varnothing\}}\mid\mathcal F_r=\tau],
\]
\[
J^\tau(x,y)=\operatorname{Cov}(b_x,b_y\mid\mathcal F_r=\tau).
\tag{CL3}
\]

Conditional total covariance is the batch-03 identity

\[
Q^\tau=K^\tau+J^\tau.
\tag{CL4}
\]

All these matrices are finite. `K^tau` is an expected block matrix with ones on each unobserved cluster, hence is positive semidefinite and entrywise nonnegative. The old proof already established that `J^tau` is PSD. The new result below establishes its entrywise sign as well.

## 2. Two positive contributions to the geometry covariance

For a full spin configuration on the finite graph put

\[
\theta_x(\sigma)=E_\omega[A_x(\omega)\mid\sigma],
\qquad
\beta_x(\sigma)=E_\omega[b_x\mid\sigma]=\sigma_x\theta_x(\sigma).
\tag{CL5}
\]

Define

\[
B^\tau(x,y)=E_{\mu_C^\tau}
   [\operatorname{Cov}_\omega(b_x,b_y\mid\sigma)],
\qquad
H^\tau(x,y)=\operatorname{Cov}_{\mu_C^\tau}(\beta_x,\beta_y).
\tag{CL6}
\]

Total covariance, now conditioning on **all** spins, gives

\[
\boxed{J^\tau=B^\tau+H^\tau,
\qquad Q^\tau=K^\tau+B^\tau+H^\tau.}
\tag{CL7}
\]

Each of the three terms on the right is PSD and entrywise nonnegative, for every fixed grid boundary.

**Proof of the bond term's entrywise sign.** Fix `sigma`. If `sigma_x=sigma_y`, both `A_x` and `A_y` are increasing functions of the independent active edge coins. Their covariance is nonnegative by product association, and multiplication by `sigma_x sigma_y=1` preserves it. If `sigma_x` and `sigma_y` have opposite signs, their connection events depend on disjoint coin families: one uses only edges of the plus induced subgraph and the other only edges of the minus induced subgraph. Those families are independent conditional on `sigma`, so the covariance is zero. This proves the entrywise sign of `B^tau`; its PSD property is a conditional covariance property.

**Proof of the spin term's entrywise sign.** The function `beta_x` is increasing in every spin coordinate. To see this, couple the Bernoulli experiments by one independent uniform variable on each edge and change one spin from minus to plus. If this is not the spin at `x` and `sigma_x=+1`, the plus induced subgraph can only grow, so `theta_x` cannot decrease. If `sigma_x=-1`, the minus induced subgraph can only shrink; `theta_x` cannot increase, so `-theta_x` cannot decrease. If the changed spin is at `x`, the value changes from the interval `[-1,0]` to `[0,1]`. This proves coordinatewise monotonicity. It also handles a boundary spin change, although for the conditional application the boundary is held fixed.

Conditional Ising FKG under `mu_C^tau` now gives `H^tau(x,y)>=0`. PSD follows again from covariance. The proof works with mixed fixed boundary signs and never invokes association of the mixed-color bond marginal. Together with the already observed properties of `K^tau`, this proves CL7. ∎

After averaging over the **original** grid law, write `k_r,B_r,H_r,j_r` for these matrices. Then

\[
\boxed{q_r=k_r+B_r+H_r,
\qquad j_r=q_r-k_r=B_r+H_r\succeq0,
\qquad j_r(x,y)\ge0.}
\tag{CL8}
\]

The scalar `g_r` in batch 03 is exactly `r^{-3} sum_{x,y}j_r(x,y)`. Every summand in CL8 has the same cell support and, after annealing, the same grid periodicity. The native row bound on `q_r` therefore bounds each row of these nonnegative component kernels as well. Their positive contact/convolution estimates can be applied separately without an absolute-value loss. This is a finite-cell structural improvement; it supplies no comparison between their masses at two different radii.

## 3. A frozen-spin first-order bond projection

Let `a_x>=0` be deterministic source coefficients on `C`, and put

\[
b_a=\sum_{x\in C}a_xb_x.
\]

Fix `sigma`. For an edge `e={u,v}` with agreeing endpoint spins, write `Delta_e b_a` for the difference obtained by setting that coin to one or zero while keeping every other edge fixed. If its two components without `e` are distinct and exactly one hits `partial C`, opening `e` reveals the sign of the other component. Consequently

\[
\Delta_e b_a=\sigma_u\,M_e(a,\omega_{\ne e}),
\tag{CL9}
\]

where `M_e` is the nonnegative `a`-mass of that unobserved component. It is zero if the components coincide, both meet the boundary, or both avoid it. Only the agreeing-edge case is used; inactive edges contribute zero. Define its conditional mean

\[
I_e(a;\sigma)=E_{\omega_{\ne e}\mid\sigma}M_e(a,\omega_{\ne e})
\quad\hbox{on }\{\sigma_u=\sigma_v\}.
\tag{CL10}
\]

For independent Bernoulli `p` coins, the centered variables
`(omega_e-p)/sqrt(p(1-p))` are orthonormal in `L^2`. The coefficient of `b_a` on the `e`th variable is
`sqrt(p(1-p)) E_{omega_ne_e} Delta_e b_a`.
Projection onto their span therefore gives

\[
\operatorname{Var}_\omega(b_a\mid\sigma)
\ge p(1-p)\sum_{e\in E_C}
 \mathbf1_{\{\sigma_u=\sigma_v\}}I_e(a;\sigma)^2.
\tag{CL11}
\]

This is a lower bound from orthogonal projection, not an Efron--Stein upper bound with its direction reversed. It is valid simultaneously for every source vector if the signed edge differences are retained. Nonnegativity of `a` is used only in CL9--CL10 to represent their magnitude by a nonnegative pivotal mass.

Combining CL7 and CL11 gives the native quantitative lower bound

\[
\boxed{
\operatorname{Var}(b_a\mid\mathcal F_r=\tau)
\ge p(1-p)\sum_{e\in E_C}
 E_{\mu_C^\tau}
 [\mathbf1_{\{\sigma_u=\sigma_v\}}I_e(a;\sigma)^2].}
\tag{CL12}
\]

The unprojected higher-order bond variance is nonnegative as a quadratic form. No entrywise sign for a difference obtained by subtracting this first-order projection is asserted.

This response is defined by varying an auxiliary edge coin with the spin law frozen. It is **not** a derivative of the original Ising temperature or a derivative along a physical dilation. Changing `p` in the original Edwards--Sokal representation would also change the spin law; that extra derivative has not been discarded.

## 4. A boundary susceptibility trace squared controls `g_r`

Let `partial_E C` be the edges `e={u,v}` with `u in C` and `v in partial C`. Define the original internal-cluster susceptibility row

\[
A_r(u)=\sum_{y\in C}k_r(u,y)
=E_\phi[|K(u)|;K(u)\subset C].
\tag{CL13}
\]

For `a=1` and such a boundary edge, the pivotal-mass mean has the exact annealed identity

\[
\boxed{
E_\mu[\mathbf1_{\{\sigma_u=\sigma_v\}}I_e(\mathbf1;\sigma)]
=\frac{A_r(u)}{2(1-p)}.}
\tag{CL14}
\]

To verify the factor, first require the actual edge coin to be closed. Given agreeing spins, this has probability `1-p`, independently of the other coins. When `e` is closed, its boundary endpoint already belongs to an observed component; its interior endpoint contributes pivotal mass exactly when its original FK cluster is inside `C`. On that event the interior cluster has a fair sign independent of the boundary cluster sign, so the conditional probability of agreement is `1/2`. Thus

\[
\begin{aligned}
(1-p)E_\mu[\mathbf1_{\{\sigma_u=\sigma_v\}}I_e]
&=E_{\rm ES}[\mathbf1_{\{\sigma_u=\sigma_v\}}
              \mathbf1_{\{\omega_e=0\}}M_e]\\
&=\tfrac12E_\phi[|K(u)|;K(u)\subset C].
\end{aligned}
\]

No free-cell bond law is substituted in this identity. Critical cluster finiteness, already adopted in batch 03, suffices for the ordinary independent-color interpretation; the events and masses actually used here are finite-cell events.

Set

\[
\pi_c=P_\mu(\sigma_0=\sigma_{e_1})
=\frac{1+G(e_1)}2\in(0,1).
\tag{CL15}
\]

Cauchy--Schwarz gives
`E[1_agree I_e^2]>= (E[1_agree I_e])^2/pi_c`.
Sum only the boundary edges in CL12, average the original boundary law, divide by `r^3`, and use CL14. The resulting original-model estimate is

\[
\boxed{
g_r\ge \frac{p}{4(1-p)\pi_c}\,
\frac1{r^3}\sum_{\{u,v\}\in\partial_E C_r} A_r(u)^2.}
\tag{CL16}
\]

Corners and edges of the inner cube occur with their actual number of external neighbors; these multiplicities must be retained. Since `|partial_E C_r|=6(r-1)^2`, an equivalent weaker bound is

\[
g_r\ge\frac{p}{24(1-p)\pi_c}\,
\frac{\left(\sum_{\{u,v\}\in\partial_E C_r}A_r(u)\right)^2}
     {r^3(r-1)^2}.
\tag{CL17}
\]

This is a bound on the **geometry** portion separately, beyond the internal-color contribution `mathfrak m_r`. It remains true even if the first-order projection is not the leading part of that geometry variance.

As an explicit but non-growing consequence, isolate `u` by closing all six incident edges. Given spins each such edge has closed probability at least `1-p`; hence `A_r(u)>=(1-p)^6`. CL16 yields

\[
g_r\ge\frac{3p(1-p)^{11}}{2\pi_c}\,
          \frac{(r-1)^2}{r^3}>0.
\tag{CL18}
\]

This is of order `r^{-1}` and is **not** a critical susceptibility gain. A growing bound requires actual growth of the boundary susceptibility trace in CL16, or useful information from the interior-edge pivotal terms in CL12. Their moments are now identified precisely; neither growth is proved here.

## 5. What remains in the localization and physical-scale directions

The earlier exact escape estimate remains

\[
m_r\ge\tfrac18\{\chi_R-\mathcal E(R,T)\},\qquad
\mathcal E(R,T)=E_\phi[|K(0)\cap B_R|;K(0)\not\subset B_T],
\quad r\ge4T+2.
\tag{CL19}
\]

CL16 supplies a second route through the geometry term which CL19 omits. It does not convert `A_r(u)`, a row at the inner boundary with an entire-cluster confinement event, into a free-cell or bulk susceptibility. Applying a free-boundary finite-size lower bound to that row would still have the wrong observation law.

An attempted logarithmic averaging of the escape error has the exact interpretation

\[
\int_R^U\mathcal E(R,T)\,\frac{dT}{T}
=E_\phi\!\left[
 |K(0)\cap B_R|
 \log\!\left(\frac{\max\{R,\min(U,\mathsf R(K))\}}{R}\right)
 \right],
\tag{CL20}
\]

where `U>=R>=1` and `mathsf R(K)=max_{x in K}|x|_infinity`; changing equality at an integer radius affects no integral. The displayed maximum also includes a singleton root cluster without a logarithm of zero. Tonelli proves the formula at finite `U`. Letting `U` increase is legitimate as a nonnegative limit but need not produce a finite expectation. Ordinary almost-sure cluster finiteness does not control this mass-weighted logarithmic radius moment. Thus averaging does not remove the missing native localization input; it exposes a precise alternate moment.

Moreover an estimate of that moment would still concern how the grid radius is changed. In the physical curvature identity a fixed-grid derivative has `partial_log(L) m_r=0`, and the retained predictor covariance still evolves with `L`. The contact restoration already controls its local noise error. No implication from a bare averaged bound in CL20 to the required weighted retained-curvature integral has been proved. The additional physical-scale cancellation cannot be obtained by identifying these two scale parameters.

## 6. Source comparison and failed transfers

The proofs in Sections 1--4 use the original Edwards--Sokal joint law, conditional Ising FKG, and an elementary finite-product orthogonal projection. Their representation convention is the direct edge expansion of Edwards--Sokal, [*Physical Review D* 38 (1988), 2009--2012](https://doi.org/10.1103/PhysRevD.38.2009). The conditional-color and agreeing-edge-coin dictionaries were already audited and explicitly enumerated in batch 03. No new theorem concerning a three-dimensional critical exponent is imported.

Two complete fresh peer texts in unit 3.3.7 were read at commit `3a3508a4335e81173eb42b3517cce6b2e4fddad2`:

| Text | Blob | Relevance and non-adoption boundary |
| --- | --- | --- |
| `work/cluster-stein.md` | `7719d98be73535d7c7c001197adbba883947cdf3` | Uses ordinary one-replica FK and correctly retains square-mass Palm weighting. Its complete-graph Gaussian cancellation excludes a graph-uniform inference from macroscopic cluster mass alone. It supplies no confinement or boundary-trace estimate for the prescribed cubic grid. |
| `work/mean-field-cancellation.md` | `e31e8b8ca5eae064d11e44ce64a80f9ff09e2184` | Gives the companion exact Curie--Weiss Gaussian window and leading fourth deficit, at pair couplings `(1-n^(-alpha))/n`, `1/3<alpha<1/2`. Increasing degree and varying couplings differ from this problem. |

The peer's binomial argument and displayed FK/conditional-color deductions were inspected. Its imported random-graph contiguity theorem and full heat-bath endpoint dependency chain were not independently re-proved, since neither is a premise of CL7--CL20. The precise model distinction is retained; no critical rate is borrowed.

Other attempted transfers stopped at identifiable points:

* A product-coin derivative with frozen original spins is not the derivative of a temperature-varying FK measure. CL11 pays only the former.
* Product association of the **active coins given all spins** is legitimate; association of a mixed-color bond marginal given only the grid was not assumed and is not needed.
* The monotonicity needed for `H^tau` is that of the one-site conditional mean `beta_x`. No monotone coupling of the entire Swendsen--Wang output configuration is claimed.
* A large internal or geometry mass, even if subsequently proved, would not itself prove a positive limiting fourth deficit: random covariance compensation remains a separate issue. The freshly read ordinary-FK peer benchmark reinforces that boundary without being used as a critical theorem.

## 7. Verification and handoff

A targeted [exact finite checker](../check/check_geometry_pivotal.py), with [its saved result](../check/geometry-pivotal-result.json), passed **5,824 exact rational assertions** under `uv run python`. It enumerates a six-site path and a two-by-three ladder at `p=1/2`, with all four sign choices on two observed boundary sites for each graph. Separate conditioning on spins and on the boundary checks CL7, all three entrywise signs, every principal minor of the three kernels, the first-order projection and its PSD remainder, and the factor `1/[2(1-p)]` in CL14. It also checks the monotonicity of `beta_x` under every one-spin increase, including boundary spins, and the weighted Cauchy--Schwarz boundary trace bound. Previous batch checks were not repeated. These are finite bookkeeping checks; the original critical-model conclusions follow from the analytic arguments above, not from extrapolating these graphs.

The result to carry forward is the **native positive geometry response** and its quantitative pivotal/boundary-trace lower bound. The unresolved estimate is the growth of these actual original-state quantities at comparable scales, or their mass-weighted logarithmic escape control. The paper makes no fixed-power normalization, physical-scale contraction, full-sequence uniqueness, or conformal-limit claim.
