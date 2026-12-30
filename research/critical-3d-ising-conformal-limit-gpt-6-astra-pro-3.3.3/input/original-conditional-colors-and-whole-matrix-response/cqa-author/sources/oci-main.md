# Overlap covariance inflation by a doubled-temperature energy field

Research date: 2026-10-03. This note audits the uniform tilted-covariance hypothesis in [the microscopic curvature criterion](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/even-channel-curvature-criterion.md). The criterion itself remains valid. The conclusions below rule out deriving its useful covariance hypothesis from ferromagnetism alone. They do not negate that hypothesis for the fixed critical nearest-neighbor model on the cubic lattice, and do not negate the continuum target.

## 1. Result and conventions

For two independent copies of a finite zero-field Ising model, let `rho_x=sigma_x sigma'_x`. Its overlap marginal is `mu`, and

\[
 \mu_h(d\rho)=\frac{e^{h\cdot\rho}\mu(d\rho)}{\mu(e^{h\cdot\rho})},\qquad
 C_h=\operatorname{Cov}_{\mu_h}(\rho),\qquad B=\|C_0\|.
\tag{1}
\]

All matrix norms in this note are Euclidean operator norms. The observation set is the whole finite graph. At zero field, `C_0(x,y)=G(x,y)^2`. Fields in (1) couple replicas; they are not magnetic fields in one replica.

**Theorem A.** There is a fixed finite positive coupling `K` and a sequence of finite homogeneous ferromagnetic graphs of maximum degree four, with no fixed spins in the original models, such that

\[
 B_L\le16,\qquad
 \|C_{h_L}\|\ge c\log L-O(1)
\tag{2}
\]

for explicitly specified finite nonnegative fields of size `O(log L)`. These graphs are edge-subdivided square tori, not free cubic boxes.

**Theorem B.** There is another sequence of homogeneous finite ferromagnetic graphs, at that same coupling `K`, with

\[
 |V_L|=3L^2(1+L^2),\quad B_L\asymp L^2,\quad
 \|h_L\|_\infty=L^{-1/2},\quad
 \frac{\|C_{h_L}\|}{B_L}\ge c'\log L-O(1).
\tag{3}
\]

In particular `R_L^2 B_L` is comparable to `L` for `R_L=L^{-1/2}`. The degrees in Theorem B grow as `L^2`; neither bounded degree nor the fixed critical cubic model is covered by its vanishing-field counterexample. Couplings do not grow and are uniform within every graph.

Consequently no constant `C` bounds `sup_h ||C_h||/B` on all finite ferromagnetic models. Merely shrinking the maximum field to zero, even with `R^2 B` growing much faster than the logarithm of the number of sites, does not repair that all-model statement.

## 2. Exact subdivision and pinning identities

Let `F=(V,E)` be any finite simple backbone graph. Replace every edge `e={u,v}` by `u--a_e--v`. The subdivided graph `S(F)` has original vertices `V` and midpoint vertices `A={a_e}`. Put the same coupling `K` on every half-edge, and set

\[
 t=\tanh K,\qquad J=\operatorname{atanh}(t^2),\qquad
 T=\tanh(2K)=\frac{2t}{1+t^2},\qquad k=\frac{T^2}{2}.
\tag{4}
\]

Summing one midpoint spin gives `2 cosh(K(sigma_u+sigma_v))`, proportional to `exp(J sigma_u sigma_v)`. Thus the original-vertex marginal of one replica is exactly the zero-field Ising law on `F` at coupling `J`.

Now condition the two replicas on

\[
 \mathcal E=\{\rho_v=+1\text{ for every }v\in V\}.
\]

On this event their original-vertex configurations coincide. The common configuration `s` has the square of the preceding marginal probability, hence is the Ising law on `F` at coupling `2J`. This is a temperature doubling, not a change to the original unconditioned model.

Given `s`, the midpoint spins in both replicas are independent from edge to edge. Their conditional means are `(T/2)(s_u+s_v)`. Therefore, writing `E_e=s_u s_v`,

\[
 \mathbb E[\rho_{a_e}\mid s,\mathcal E]=k(1+E_e),
\]

\[
 \boxed{\operatorname{Cov}(\rho_A\mid\mathcal E)
 =k^2\operatorname{Cov}_{F,2J}(E)
 +\operatorname{diag}\!\left(\mathbb E[1-k^2(1+E_e)^2]\right).}
\tag{5}
\]

The diagonal matrix is positive semidefinite. In particular,

\[
 \|\operatorname{Cov}(\rho_A\mid\mathcal E)\|
 \ge\frac{k^2}{|E|}\operatorname{Var}_{F,2J}\!\left(\sum_{e\in E}E_e\right).
\tag{6}
\]

Equation (5) is an exact finite-model identity. It requires neither a scaling limit nor an information comparison.

## 3. A uniformly bounded zero-field covariance

Choose `F` as the `L` by `L` square torus with `L>=4`. Let

\[
 J_c=\tfrac12\log(1+\sqrt2),\qquad
 J=J_c/2,\qquad K=\operatorname{atanh}\sqrt{\tanh(J_c/2)}.
\tag{7}
\]

All these couplings are fixed, independent of `L`. Put `u=t^2=tanh(J_c/2)<1/4`. To verify the last inequality, use `exp(J_c)=sqrt(1+sqrt2)<5/3` in the formula for `tanh(J_c/2)`.

At coupling `J`, the positive high-temperature expansion gives a simple-path bound for the backbone two-point function. Any odd-boundary subgraph joining two vertices contains a simple connecting path; removing that path leaves an even-boundary subgraph. Summing all such choices overcounts positively and bounds the numerator by the zero-source partition sum times the path weights. Since there are at most `4*3^(ell-1)` simple paths of length `ell` from a vertex,

\[
 \max_x\sum_yG_F(x,y)
 \le 1+\frac{4u}{1-3u}<5,\qquad \|G_F\|<5.
\tag{8}
\]

This estimate is uniform on the tori, including paths winding around them.

For one replica on `S(F)`, define a matrix `P` whose original-vertex rows are unit coordinate vectors and whose midpoint row at `{u,v}` is `d(e_u+e_v)`, where `d=t/(1+t^2)<=1/2`. Conditional independence of midpoint spins gives

\[
 G_{S(F)}=P G_F P^{\mathsf T}+D_A,
\quad 0\preceq D_A\preceq I,
\quad P^{\mathsf T}P=I+d^2(\operatorname{Deg}_F+\operatorname{Adj}_F).
\tag{9}
\]

The last matrix has norm at most `1+8d^2<=3`, so `||G_S||<=16`. The Schur product theorem, applied to `G_S` and `||G_S||I-G_S`, shows

\[
 \boxed{C_0=G_S\circ G_S\preceq\|G_S\|I,\qquad B_L\le16.}
\tag{10}
\]

Here `diag G_S=1` is essential. No entrywise tilted-covariance claim is made.

## 4. Critical energy fluctuations and a finite field

The sole model-specific external input is the exact critical square-torus specific-heat asymptotic

\[
 \frac1{L^2}\operatorname{Var}_{F,J_c}\!\left(\sum_{e\in E}E_e\right)
 =\frac8\pi\log L+O(1).
\tag{11}
\]

The normalization is the second derivative of `log Z` with respect to the dimensionless edge coupling, divided by the number of vertices; it contains no extra `J_c^2`. It is checked against Salas, arXiv:cond-mat/0009054v3, equations (2.1), (2.8), (2.10), and (4.19), at aspect ratio one. The original leading asymptotic is due to Ferdinand and Fisher. See [the source audit](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/input/sources/critical-energy-variance.json). No assertion about three-dimensional energy exponents is used.

Since `|E|=2L^2`, equations (6) and (11) imply

\[
 \|\operatorname{Cov}(\rho_A\mid\mathcal E)\|
 \ge\frac{T^4}{\pi}\log L+O(1),\qquad T^2=2-\sqrt2.
\tag{12}
\]

The conditional event can be approximated with an explicit *finite* overlap field. Set `h_v=H_L` on original vertices and zero on midpoints, with

\[
 H_L=2\log L+4K.
\tag{13}
\]

In the two-layer spin representation, condition on the first replica and on all second-replica spins except `sigma'_v`. The field at `sigma'_v` is `H_L sigma_v` plus at most four neighbor contributions of magnitude `K`. Hence

\[
 \mathbb P_h(\rho_v=-1)\le e^{-2H_L+8K},\qquad
 \delta_L:=\mathbb P_h(\mathcal E^c)\le L^2e^{-2H_L+8K}=L^{-2}.
\tag{14}
\]

Conditional on `mathcal E`, the field factor is constant, so the conditional law remains exactly the pinned law used in (5). Total covariance, keeping the event label, yields

\[
 \operatorname{Cov}_{\mu_h}(\rho_A)
 \succeq(1-\delta_L)\operatorname{Cov}(\rho_A\mid\mathcal E).
\tag{15}
\]

There is no need to estimate a difference of variances by a volume-dependent supremum. Equations (10), (12), and (15) prove Theorem A. All tilts used in that theorem are finite and nonnegative.

## 5. A leaf cloud turns the large collective field into small local fields

Attach exactly `m` new leaves to **every** site of `S(F)`, with coupling `K` on each new edge as well. The zero-field original-spin marginal on `S(F)` is unchanged. In overlap variables, a leaf is a binary symmetric channel for its parent with reliability

\[
 a=t^2=u>0.
\]

Conditional on all core overlaps, different leaf overlaps are independent. Their mean is `a rho_parent` and their conditional variance is `1-a^2`. Thus the zero-field covariance of the entire graph is exactly

\[
 C^{(m)}_0=Q C_0 Q^{\mathsf T}+(1-a^2)P_{\rm leaves},
\qquad Q^{\mathsf T}Q=(1+ma^2)I,
\tag{16}
\]

where the core rows of `Q` are identity rows and every leaf row is `a` times its parent's row. Consequently

\[
 1+ma^2\le B^{(m)}\le16(1+ma^2)+(1-a^2).
\tag{17}
\]

Now put a common overlap field `epsilon` on the leaves attached to **original backbone vertices**, and put zero field everywhere else. Integrating each such leaf multiplies its parent's density by `cosh(epsilon)(1+a tanh(epsilon)rho_parent)`. The exact effective core field is therefore

\[
 \boxed{H_{m,\epsilon}=m\operatorname{atanh}(a\tanh\epsilon).}
\tag{18}
\]

The leaves attached to midpoint vertices are not tilted. Their conditional covariance identity is unchanged. If `C_{A,H}` is the core midpoint covariance in the effective field (18), their whole covariance is

\[
 a^2(C_{A,H}\otimes\mathbf1_m\mathbf1_m^{\mathsf T})+(1-a^2)I.
\tag{19}
\]

Its norm is `ma^2 ||C_{A,H}||+1-a^2`.

Choose `m=L^2` and `epsilon=L^(-1/2)`. Since `tanh epsilon>=epsilon/2` for `0<=epsilon<=1` and `atanh x>=x`,

\[
 H_{m,\epsilon}\ge(a/2)L^{3/2},\qquad
 \delta_L\le L^2\exp\{-aL^{3/2}+8K\}\longrightarrow0.
\tag{20}
\]

Equations (12), (15), (17), and (19) give

\[
 \liminf_{L\to\infty}\frac1{\log L}
 \frac{\|C^{(m)}_{h}\|}{B^{(m)}}
 \ge\frac{T^4}{16\pi}>0.
\tag{21}
\]

The vertex count and `R^2B` statements in Theorem B follow directly from `m=L^2`. This proves a small-local-field obstruction with fixed homogeneous finite couplings; its growing degree must not be suppressed in the scope statement.

## 6. Consequence for the research route

The previous criterion required an operator-norm hypothesis, not the stronger entrywise DSS inequality. Theorems A and B now show that **even an unspecified fixed-factor operator bound is false over the general ferromagnetic class**. An all-graph proof of that proposed auxiliary bound cannot finish the critical problem.

The precise fixed-cubic estimate remains a possible route: the large-field bounded-degree example is not in its shrinking field window, while the shrinking-field example has unbounded degree. Nor has a Gaussian fourth-moment branch satisfying the predecessor's Coulomb-scale assumptions been exhibited. Neither example is a counterexample to the target.

A separate [even spectral-gap criterion](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/even-spectral-gap-criterion.md) replaces pointwise control over all tilted laws by a property of the actual Gaussian observation distribution. It must still be proved for the critical model; the present obstruction is not an estimate on that gap.

## 7. Checks and evidence

[The exact checker](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/checks/check_covariance_inflation.py) compares the subdivision marginal, the complete pinned joint table, the energy-covariance decomposition, finite-field conditioning, and leaf-cloud identities using rational finite-spin enumeration. The large-torus asymptotic in (11) is an explicitly cited external theorem, not a numerical certificate produced by this checker. No continuum model is simulated. The general argument rests on (4)-(21), with a [labeled self-review](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-covariance-inflation.md).

Exploratory floating-point maximizations on small homogeneous graphs did not expose an operator-norm increase; they were not used as evidence of a supremum bound. An additional Curie--Weiss exploration suggested finite increases, also not used in this proof. The exact decimation construction provides the all-size obstruction without either optimization.

No independent-agent review, proof-assistant certification, or literature-wide novelty is claimed. The predecessor and all repository paths outside this continuation remain read-only.
