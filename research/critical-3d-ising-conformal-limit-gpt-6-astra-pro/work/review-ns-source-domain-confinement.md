# Independent complete review of P20 original NS confinement, TG1–TG41

2026-10-08 UTC. Reviewer: `p20_peer_delta`. Unit: Ising 3.3.1. This is a scratch-only independent mathematical review. No author manuscript, repository unit, remote object, or forum was edited by the reviewer.

## 1. Final author binding, review independence, and decision

The reviewed manuscript is `/workspace/scratch/a42a54005e51/p20-thermal-geometry.md`, principal drafter `p20_thermal_geometry`, with the mathematical contributions of the root and `p20_residual_geometry` identified in its §§7.2–7.4 and final ledger.

| Final author-payload identity | Value |
| --- | --- |
| Bytes | 39,909 |
| LF | 617 |
| SHA-256 | `3e00e0f2b9026c7145d1946e0f095a1ae3b69f7c2a329bb10b1e4e215054b5a8` |
| Git blob | `8e11821da312ec769b81120adc03cb5ca331626a` |

The complete initial review reading covered all 617 lines at SHA-256 `9aa8b48f11669465a7d5e0fee6d1b1cd61747241d7ffc8d678b96522ef15c4a9`, blob `f7037614e7dedf25f4c8bb3ecc8ea72e089997c9`. The sole subsequent author edit changed “Equivalently” to “Consequently” at the start of the sentence after TG13 about the unconditional complement probability. Reversing this exact word in memory reproduced the initial SHA-256, verifying that every formula and all other text are unchanged. The final corrected sentence was read in context.

**Final decision: PASS for TG1–TG41 within their stated original-law, finite-cut, fixed-scale, and deterministic-family scopes. No outstanding mathematical blocker.** The only requested review correction was the now fixed logical transition after TG13: its unconditional `p_0` bound is a further consequence of the conditional bound, rather than a logically equivalent statement. The previously corrected phrase after TG14, “A more explicit sufficient condition”, also has the correct logical strength.

This reviewer did not propose TG1–TG41, did not participate in the original-source cancellation or the near-directed path extension, and did not edit their proofs. The preceding peer-delta survey and independent RG review were separate assignments. The root's TG30–TG38 derivation and the residual collaborator's TG39–TG41 derivation make them mathematical contributors to this manuscript; their cross-checks are not being counted as its final independent non-author review. The present report reconstructs the complete final proof separately.

The central conclusions that pass are: an exact hard-cut identity for the **exposed** physical cores; original-law confinement bounds for prescribed domain families; and an all-real-Gaussian-scale exclusion of the specified unjoined ambient induced path cores, with an explicit `||w||_2^2/V_w` bound. None is a positive capacity or residual-prediction theorem. Original O1–O5 remain open.

## 2. Model, tuple disintegration, and the finite hard cut: TG1–TG4

### Original conditional law

The finite model has free boundary, zero field, a loopless graph, and positive finite couplings `J_e`, with `t_e=tanh J_e`. The nonnegative source is nonzero when its normalized law is used. The two ordered source pairs are independent before their two original sourced currents are sampled. A tuple `tau=(a,b,c,d)` has mass

\[
\frac{w_aw_bw_cw_dG_t(a,b)G_t(c,d)}{V_t^2}.
\]

Only tuples with positive original mass are conditioned on. The prescribed synchronous query rule reads both parities on each common queried edge, including zeros, and stops when both residual source vectors vanish. The NS6 cylinder formula divided by the tuple mass is exactly TG1:

\[
Q_t^\tau(\alpha)=
\frac{\prod_{e\in F}t_e^{\eta_1(e)+\eta_2(e)}}{G_t(a,b)G_t(c,d)}
\left[\frac{Z_t(H_\alpha)}{Z_t(G)}\right]^2.
\]

The `Z` here is the even high-temperature parity polynomial. It has no factorial-current cosh factor. All original vertices remain in `H_alpha=G\F`, and repeated physical marks remain in the experiment even when their parity charges cancel. There is no collision conditioning or fourth-defect denominator.

### Exact reweighting and its direction

For fixed finite `B` and `s_e=t_e exp(-u)` on `B`, direct cancellation of the corresponding TG1 weights gives

\[
Q_t^\tau(\alpha)e^{-uN_B(\alpha)}\rho_u(\alpha)^2
=\frac{G_s(a,b)G_s(c,d)}{G_t(a,b)G_t(c,d)}Q_s^\tau(\alpha).
\]

For finite `u`, all present parameters remain positive and the same deterministic query algorithm has the same combinatorial histories. Summation proves TG2. In particular the exact-tuple normalization is the product of its two original two-point functions, not `V_t^2` and not a conditional fourth cumulant.

For a fixed edge `e=xy` in a graph `D`, its genuine vacuum-parity occupation is

\[
\pi_q^D(e)=\frac{q_eG_{D\setminus e,q}(x,y)}{1+q_eG_{D\setminus e,q}(x,y)}.
\]

If the edge is absent, this occupation is zero. GKS under graph deletion and monotonicity of the displayed fraction give `pi_q^H(e)<=pi_q^G(e)`. Thus `q_e partial_{q_e} log[Z_q(H)/Z_q(G)]<=0`, so lowering the parameters makes `rho>=1`. This reconstructs the AT9–AT11 direction required by TG3. It does not assume positive association of current support.

Changing a single edge parameter from `t_e` to `s_e` changes a parity polynomial by a factor between `(1+s_e)/(1+t_e)` and one. Applying this successively on the fixed set `B` gives the uniform bound

\[
1\le\rho_u(\alpha)\le c_B^{-1},
\qquad c_B=\prod_{e\in B}(1+t_e)^{-1}>0.
\]

The same constant is valid as `u` grows. It is independent of the record and outer box, but is not uniform over arbitrarily large `B`. TG3 states exactly this scope.

### Endpoint and infinite-state interpretation

At fixed finite `B`, `exp(-uN_B)` tends to `1_{N_B=0}`; `N_B` is an integer with `0<=N_B<=2|B|`. Finite parity-polynomial continuity and domination by `c_B^-2` give TG4 on finite graphs, including a zero cut-model pair correlation. No conditional measure is divided by that zero quantity.

The infinite critical statement is obtained only after fixing the tuple and finite support. AT23–AT25 express each perturbation quotient through the original fixed-deletion spin state. Explicitly its parity-polynomial quotient includes the finite cosh conversion

\[
\frac{Z_s(H)}{Z_t(H)}=
\prod_{e\in B\setminus F}\frac{\cosh J_e}{\cosh J_e(s)}
\left\langle e^{-\sum_{e\in B\setminus F}(J_e-J_e(s))\sigma_e}\right\rangle_{t,H}.
\]

At the hard-cut endpoint `J_e(s)=0`, this is still a bounded strictly positive local expression. The full-graph version uses `B`, and the actual residual version uses `B\F`; their quotient defines `rho_B`. There is no infinite total partition function. The same bound `c_B^-2` passes the endpoint expectation after the fixed-source NS complete-record total-variation limit. The manuscript preserves this order and never cuts an infinite edge set or asserts a bound uniform in a growing domain family.

The comparison law is allowed to have zero couplings at the endpoint because the proof is a limit of its positive-parameter identities. The original record `alpha`, its `F`, and its residual graph remain fixed in that comparison; no favorable rerun of the query algorithm is involved.

## 3. Exact exposed-core geometry: TG5–TG8

The event equivalence TG5 relies on two genuine NS facts, not just on balanced source parity:

- During synchronous NS exploration, every nonempty exposed positive component is attached to a physical mark. An origin with no previously exposed positive edge can be unbalanced only through an original physical source bit; each newly positive edge attaches to such an origin or to a previously marked component.
- At termination, `partial eta_1={a} triangle {b}` and `partial eta_2={c} triangle {d}`. Summing these boundaries over an exposed odd-union component shows that each physical pair lies in one component. Thus there are either the single joined physical component or exactly the two distinct physical cores, including marked singletons.

Take disjoint finite `S_-`, `S_+` containing their respective pairs, and let `B` be the union of their full original edge boundaries, counting common edges once. If `N_B=0`, no exposed odd edge crosses either boundary. Every positive path from a mark therefore remains in its assigned set, so the two cores are unjoined and confined. Conversely, if both physical cores are confined, every positive exposed edge belongs to one of those cores and cannot cross `B`. This proves the equality of events in TG5, not merely one inclusion.

The argument is about the queried odd union, before padding and before the unqueried vacuum remainder is read. Source-free loops of the other color can have been absorbed into a marked core, but an exposed unmarked positive component cannot be present. Full unqueried parity components may leave the domains; the result says nothing to the contrary. Querying can stop before all boundary edges have been read; the event requires only zero **queried odd activity**, so early stopping does not invalidate the equivalence.

The deterministic boundary cut separates `S_-`, `S_+`, and their complement. Its free two-point functions for the marked pairs are exactly those on the induced domains. Substitution into TG4 proves TG6. Since `1<=rho_B^2<=c_B^-2`,

\[
c_B^2\mathcal R_\tau\le Q_t^\tau(\operatorname{Conf})
\le\mathcal R_\tau\le1.
\]

The final upper comparison is GKS on deterministic subgraphs. The lower constant may be exponentially small in boundary size; TG7 does not make it scale uniform.

For one finite domain `S`, with the first pair inside and the second outside, the same proof identifies zero queried boundary activity with `A_- subset S`, `A_+ subset S^c`. Its single-boundary cut still has finite support in the infinite lattice. The exact cut ratio is

\[
\frac{G_{G[S]}(a,b)G_{G[S^c]}(c,d)}{G_G(a,b)G_G(c,d)}.
\]

Replacing its complement correlation by the larger original one proves the last TG8 inequality. This is a deterministic upper comparison. It is not an available lower comparison for the random `G_{H_alpha}`.

## 4. Original Gaussian source averaging and entropy: TG9–TG14

TG9 follows from independence of the two original ordered pairs, with the complete Gaussian source coefficients retained. The four P18 windows are finite at each fixed `L`; the bump profiles used to prove their positive mass do not replace the Gaussian weights inside `C_ij`.

For fixed domains containing the respective entire windows, multiply TG6 by the original tuple weight and sum. The two original pair correlations cancel, as does the original `V_L^2` upon division by `Q_L(E_L)`. What remains is exactly the two restricted-domain `C` sums over `C_12 C_34` in TG10.

A domain pair may depend on the four marks through a deterministic rule fixed before exploration. Disintegrating first at each tuple proves TG11. The resulting numerator is the tuple sum of the product of the two tuple-specific restricted correlations. It need not factor, because the domains can depend on all four marks. This is not record-adaptive perturbation selection.

TG12 uses NC3–NC6 on the same regular class `R=8L`. All relevant source displacements lie in the available `l1` envelope. The lower bound `m_R>=a_*/(8L)^3` follows from `chi_R>=1`; it has no hidden critical power-law premise. The positive constant `p_0` is likewise only asserted on that common class.

At each tuple, union bound over at most `M_L` prescribed domain pairs and apply TG7 with the denominator at least `m_R^2`. Averaging with the unchanged conditional tuple law proves TG13. The unconditional complement bound is then a weaker consequence:

\[
Q(E_L\cap\text{no admissible confinement})
\ge Q(E_L)(1-\min\{1,T_L\})\ge p_0-T_L,
\quad T_L=M_Lm_R^{-2}e^{-b_L}.
\]

This explains the final corrected “Consequently” wording. It also verifies that the final text has no missing factor of `Q(E_L)` in its claimed lower bound.

The exact sufficient condition for `T_L->0` is TG14,

\[
b_L-\log M_L-2\log(m_R^{-1})\longrightarrow+\infty.
\]

The more explicit condition with `6 log L` is sufficient by TG12, up to a fixed additive constant. It can be stronger than the preceding condition; the final wording no longer calls it weaker. No claim that all low-capacity random cores admit a family satisfying this entropy condition is present or justified.

## 5. Finite bottlenecks and the two distinct edge parameters: TG15–TG16

For a deterministic finite free Ising graph `D`, use the finite Edwards–Sokal representation with `q_e^FK=1-exp(-2J_e)`. The free random-cluster weight is proportional to `2^{k(omega)}` times the Bernoulli product weights, and independent fair cluster signs give `G_D(x,y)=P_FK(x connected to y)`. These finite identities also follow directly by expanding each spin edge weight.

The edge-open conditional probability, after all other edges have been read, is `q_e^FK` when its endpoints are connected without it and `q_e^FK/(2-q_e^FK)` otherwise. Averaging over unread edges preserves the upper bound `q_e^FK`. Sequential common uniforms therefore dominate this FK configuration by independent Bernoulli edges with parameters `q_e^FK`.

For connection, every separating cutset must have at least one open edge. When the `K_j` are edge-disjoint these requirements are independent in the Bernoulli comparison, even if their vertex sets overlap. Its all-closed probability on `K_j` is `exp(-2 sum_{K_j}J_e)`. This proves TG15 in its stated direction. At uniform critical coupling and with `|K_j|<=m`, each factor is at most `1-exp(-2 beta_c m)`, and `1-x<=exp(-x)` proves TG16.

The **FK parameter** `1-exp(-2J_e)` here is different from the **NS double-even union-padding parameter** `t_e^2`. No FK measure is substituted for the NS record law; it is used solely to bound a deterministic comparison-domain correlation. There is no assumed FKG property of random-current total support, no planar input, and no subcritical infinite-volume estimate in this step.

## 6. Tube geometry: TG17–TG20

For a coordinate-monotone path `gamma:a->b`, its length is `n=|a-b|_1`. Choose the three signs of its coordinate motions and define `ell(z)=sum_i epsilon_i(z_i-a_i)`. Then `ell(gamma_j)=j`, and every cubic edge changes `ell` by exactly one in absolute value.

If a tube vertex `z` at level `j` is within sup-distance `r` of `gamma_i`, then `|i-j|<=3r`. Monotonicity gives `||gamma_i-gamma_j||_1=|i-j|`. Thus

\[
\|z-\gamma_j\|_\infty\le4r,
\qquad \|z-\gamma_j\|_1\le6r,
\]

as in TG18. This remains true when the tube protrudes beyond the endpoint levels, since the assertion is only used at levels `j=0,...,n`.

Every path in the induced tube from `a` to `b` crosses the level edge set `K_j` for each `0<=j<n`. Different levels use disjoint edges. On level `j`, the relevant vertices lie in the sup-cube of radius `4r` about `gamma_j`; specifying two coordinates determines the third through the level equation. There are at most `(8r+1)^2` such vertices, each with at most three forward edges. Therefore `|K_j|<=3(8r+1)^2`. The exponent in TG19 is consequently

\[
n\exp[-2\beta_c\cdot3(8r+1)^2]
=n\exp[-6\beta_c(8r+1)^2].
\]

For the macro windows, a path for each pair stays within that pair's coordinate box. The two boxes are separated in coordinate 2 by at least `2.8L`; adding tubes of radius `r<L` keeps them disjoint for large `L`, and each tube excludes the other pair's marks. The within-pair endpoint separation is at least `4L/5`.

Finally let a connected `P subset S(gamma,r)` contain `a,b`. A path inside `P` attains every integer level `j=0,...,n`. A vertex at that level is within original graph distance `6r` of `gamma_j`. Every tube point is within distance `3r` of some `gamma_j`, so every tube point is within distance `9r` of `P`. This proves TG20. It is an **original full-cubic-graph** distance bound, not a surviving-edge path assertion in `H_alpha`. It is applied only once confinement has occurred.

## 7. Corridor-family and near-core accounting: TG21–TG26

TG21 is the uniform one-domain bottleneck cost from TG19 and `n>=4L/5`. For a prescribed pair of tubes, the two correlation costs add. Union bound over the tuple-indexed family, with TG12's two denominator factors, yields TG22 exactly.

Under TG23, `b_{r_L}(L)>=(4/5)L^epsilon`, while `m_R^-2` grows at most as a fixed constant times `L^6`. Thus `log M_L=o(L^epsilon)` makes the bound vanish. Each fixed family and every polynomial-size family satisfy this count condition. The radius constraint implies `r_L=O(sqrt(log L))`, so the required `r_L<L` is automatic for sufficiently large `L`.

For the single-core event, AB5 supplies TG24 at each separately fixed scale and integer `q`:

\[
Q_L(d_\alpha\le q)\le p^{-q}\delta_L,
\qquad p=(\tanh\beta_c)^2.
\]

Suppose the first core is contained in one of its tubes. The other pair's endpoints lie outside that tube, so the record is unjoined. If the second core enters the tube, TG20 forces `d_alpha<=9r`. Otherwise the one-domain separation event in TG8 holds. This gives a union of one hard-cut event and one original near-core event.

For all prescribed tubes, the same single near-core event covers every unsafe member. Its probability is paid **once**, not once per tube. Conditioning on `E_L` costs at most `1/p_0`. The hard-cut part is summed over `M_L^-+M_L^+` possibilities and contains only one denominator `m_R`. Therefore TG25 has exactly the stated two terms:

\[
(M_L^-+M_L^+)m_R^{-1}e^{-b_r(L)}
+\frac{\delta_L}{p_0p^{9r}}.
\]

There is no independent-near-event hypothesis and no conditioning on noncollision. The scalar `delta_L` may be used to preselect a deterministic radius because this does not read the actual random record.

Along a hypothetical vanishing-defect sequence in the same regular class, both upper allowances for `r_L` in TG23 and TG26 tend to infinity. Their integer minimum therefore gives `r_L->infinity`; finitely many small scales can be omitted. TG26 makes the near contribution at most `p_0^-1 sqrt(delta_L)`. The stated small-entropy condition handles the other term. This establishes the single-core wandering statement without supplying any capacity bound or actual residual covariance lower estimate.

## 8. Coordinate-monotone paths and the critical constant: TG27–TG29

A coordinate-monotone path is ambient induced: two vertices `j` steps apart along it have lattice `l1` distance exactly `j`, so nonconsecutive vertices cannot be adjacent. On the induced path, the unique high-temperature source parity connects its endpoints and the vacuum parity is empty. Consequently `G_{G[gamma]}(a,b)=t^n`, with `t=tanh beta_c`, proving TG27.

If a connected exposed first core lies in the vertex set of this path and contains `a,b`, it equals the whole path. Its unjoined second core then avoids the path automatically. TG8 applies without an additional near-core event. At fixed endpoints, the signs are determined on nonzero coordinate displacements, and the number of monotone paths is at most `3^n`. Union bound proves TG28.

The adopted IP11–IP15 certificate gives `beta_c<13/50` in the unit, once-per-unordered-edge Hamiltonian convention; since `tanh b<b` for positive `b`, `3t<39/50<1`. The original pair correlations are bounded below by `m_R` on the fixed macro event, and `n>=4L/5`. Summing the two sides gives TG29, whose polynomial `m_R^-1` factor is dominated by its exponential decay. No vanishing-defect hypothesis is used here.

The relevant event is a core being a whole monotone path between its corresponding physical pair, not a larger core merely containing a monotone connection. On the macro event a joined core cannot have this shape between either pair, as the other pair lies outside that coordinate box. The later all-source statements explicitly restrict to unjoined cores.

The source check for the critical constant is substantive. IP uses the FSS theorem in the normalization `beta_c<=I(3)/2=W/6`; its Gaussian Fourier tail and exact return-walk certificate give `W<39/25`. The manuscript's IP proof section, its separate independent review, and its frozen exact report were read; the finite certificate was **not rerun** in this review. The FSS Hamiltonian and theorem/Ising interface were also reopened directly, as detailed in §14 below. No simulated critical temperature or decimal Watson value is an input.

## 9. Cancellation of all source factors: TG30–TG33

This is a stronger argument than bounding each conditional tuple by `1/m_R`. It must be performed before throwing away the original source correlations.

Let `w>=0`, `||w||_2<infinity`, and `0<V_w=sum_{a,b}w_aw_bG(a,b)<infinity`. These conditions define the countable original pair mixture. They do not require a new continuum source normalization. The complete Gaussian satisfies them. In this subsection no general-source fourth-cumulant hypothesis is needed.

Fix `a,b` and a prescribed monotone path `gamma` from `a` to `b`, with length `n`. On the event that the unjoined first exposed core equals `gamma`, the other marks and their whole exposed core are outside `gamma`. TG8 **before** its last GKS simplification gives

\[
Q_t^{a,b,c,d}(A_-=\gamma,\text{unjoined})
\le\frac{t^nG_{G[\gamma^c]}(c,d)}{G(a,b)G(c,d)}.
\]

Multiplying by the original tuple mass cancels **both** pair correlations:

\[
\frac{w_aw_bw_cw_dG(a,b)G(c,d)}{V_w^2}
\frac{t^nG_{G[\gamma^c]}(c,d)}{G(a,b)G(c,d)}
=\frac{w_aw_bw_cw_dt^nG_{G[\gamma^c]}(c,d)}{V_w^2}.
\]

The complement source sum is at most `V_w`, by deterministic deletion monotonicity and nonnegative weights. This leaves exactly

\[
\frac1{V_w}\sum_{a,b}w_aw_bN_{\rm mon}(a,b)t^{|a-b|_1}
\]

in TG31. The path family in this step depends only on `a,b`; no dependence on the second pair has been silently pulled through its sum. This distinction separates the factorization here from the general all-four-marks dependence correctly retained in TG11.

For fixed starting point, every monotone path lies in one of eight signed coordinate orthants, and there are at most `3^n` step sequences in each. Zero-length paths and paths on coordinate planes are simply overcounted. Thus the displacement kernel has row sum at most

\[
K_t=8\sum_{n\ge0}(3t)^n=\frac8{1-3t}.
\]

For each displacement `z`, Cauchy–Schwarz gives `sum_a w_aw_{a+z}<=||w||_2^2`. This proves the one-sided bound, then the union bound TG32 with factor `2K_t`.

For two specified disjoint monotone paths, TG6 gives the product of their two `t` powers divided by the original pair correlations. The same tuple multiplication cancels both correlations. Dropping the disjointness restriction enlarges a nonnegative sum and factorizes it into two source-path sums, each at most `K_t||w||_2^2`. Division by `V_w^2` proves TG33, with the squared ratio and **no** missing source normalizer.

Repeated source pairs are included. For `a=b`, the path is a singleton and its correlation is one. If the two pairs share a physical vertex, an unjoined record is impossible; dropping disjointness in an upper sum is still legitimate. No joined record is represented as two artificial cores, and no extra `delta_w` term is needed for the events actually defined.

Each path boundary is cut only after that path and tuple have been fixed in the original infinite fixed-source law. The subsequent sums are nonnegative and countable, so Tonelli applies. The argument does not seek a bound on `rho_B` uniform over all paths, does not pass a growing family through outer exhaustion by uniform integrability, and does not change the source scale before its law is defined.

## 10. Gaussian autocorrelation and all real scales: TG34–TG35

For the complete Gaussian,

\[
|x|^2+|x+z|^2=2|x+z/2|^2+|z|^2/2,
\]

which gives the exact autocorrelation formula TG34. For each fixed lattice displacement `z`, the two shifted Gaussian lattice sums divided by `L^3` converge to `pi^(3/2)` as **all real** `L` tends to infinity. The shift in scaled coordinates is `z/(2L)`, and the ordinary Gaussian Riemann-sum/tail argument does not require integer or dyadic `L`. Thus `A_L(z)/A_L(0)->1`. It is also at most one by Cauchy–Schwarz, though that upper bound is not needed for the divergence argument.

The actual critical susceptibility is infinite. The directly reopened Duminil-Copin–Panis Theorem 1.8 proves divergence of `sum_z G(z)^2` for the prescribed nearest-neighbor model in dimension three; `0<=G<=1` then gives `sum_zG(z)=infinity`. Only this consequence is used.

Now

\[
\frac{V_L}{\|w_L\|_2^2}
=\sum_zG(z)\frac{A_L(z)}{A_L(0)}.
\]

To see divergence without any unjustified exchange, first retain an arbitrary finite displacement set. Its sum converges to the corresponding finite sum of `G`. Such sums can be made arbitrarily large, so the ratio tends to infinity. This proves TG35 for all real scales. Neither a regular-scale subsequence nor a pointwise critical exponent appears here.

Combining this with TG32–TG33 yields exactly the all-real-scale vanishing probabilities claimed for the two monotone-path events. It does not say that all exposed cores are unjoined, or bound the probability of any larger core that merely contains a short connection.

## 11. General deterministic domain-family kernel: TG36–TG38

For each ordered pair `a,b`, prescribe a countable family `F_{a,b}` of finite vertex sets containing that pair. The family is fixed before the record and, in this formulation, depends on `a,b` alone. Define

\[
K(a,b)=\sum_{S\in\mathscr F_{a,b}}G_{G[S]}(a,b).
\]

For the event `A_-=S` on the unjoined branch, the second component avoids `S`. Apply TG8, multiply the original tuple weight, and sum the second pair first. Its complement covariance sum is at most `V_w`, exactly as above. Summation over `S` proves TG36 even if the resulting right side is infinite. Disconnected sets can be omitted from an exact-core family because an exposed core is connected; this is an event restriction, not a statement that arbitrary disconnected-set correlations vanish.

For finite row bound `R_K` and column bound `C_K`, apply Cauchy–Schwarz on pairs `(a,b)`:

\[
\sum_{a,b}K(a,b)w_aw_b
\le
\left(\sum_{a,b}K(a,b)w_a^2\right)^{1/2}
\left(\sum_{a,b}K(a,b)w_b^2\right)^{1/2}
\le\sqrt{R_KC_K}\,\|w\|_2^2.
\]

Finite truncation followed by monotone convergence justifies this for countable families. No symmetry of `K` is required for TG37. Translation covariance with a summable displacement kernel is one sufficient case.

With two possibly different families, the single-event union bound gives `kappa_-+kappa_+`. Applying the two-domain TG6 and then dropping the disjointness restriction gives the product of their two source-kernel sums, hence `kappa_- kappa_+` and the squared ratio in TG38. This assumes the two respective family kernels have the specified row/column bounds; it does not infer such summability for all low-capacity sets.

## 12. Ambient induced paths, source endpoints, and entropy: TG39–TG41

### Exact geometric and parity restrictions

The admissible domains are simple paths whose **ambient induced nearest-neighbor graph** has exactly the path edges. This is stronger than the exposed odd edges tracing a path; an unqueried ambient chord would increase the restricted-domain two-point function and invalidate replacement by `t^n`.

For a path oriented from `a` to `b`, a sign vector `epsilon` gives backward-step count `(n-epsilon dot (b-a))/2`. Maximizing the dot product over the eight orthants gives `|a-b|_1`. Therefore existence of an orthant with at most `n/32` backward steps is exactly

\[
\frac{n-|a-b|_1}{2}\le\frac n{32}
\quad\Longleftrightarrow\quad
n\le\frac{16}{15}|a-b|_1.
\]

The zero-length case is included; a positive-length admissible path cannot have coincident endpoints.

The physical-pair endpoint claim requires the actual NS parity law. On an unjoined first core whose ambient induced graph is a tree path, the second exposed parity has no sources there and must be empty, because a finite tree has no nonempty even edge subgraph. The first exposed parity has boundary `a triangle b`, so it is the unique `a`-to-`b` subpath. Since every positive exposed edge in this core is in one of those two parities, the whole core is that subpath. It cannot contain unused tails. Consequently its physical marks are the graph endpoints. For a repeated pair both parities are empty there, leaving only its retained marked singleton. The argument is symmetric for the second core.

This reconstruction uses both `partial eta_i=A_i` and the fact that the exposed positive component has no exposed edges leaving it. It does not identify a partially exposed core with a complete native odd component or a complete sourced-plus-vacuum component.

### Entropy and the strict scalar gap

For an upper count at a fixed starting point and length `n`, choose an orthant, choose `k` backward-step positions, then choose one of three directions at each step. Repetitions, backtracking, and chords may be allowed in this **counting majorant**, since the probability kernel is still restricted to actual induced paths. There are at most

\[
8\,3^n\sum_{0\le k\le n/32}\binom nk
\]

such walks. Since `8^-k>=8^(-n/32)` in that range,

\[
\sum_{k\le n/32}\binom nk
\le8^{n/32}(1+1/8)^n,
\]

which is TG39, with the integer floor implicit in the summation range. It is valid also at `n=0`.

Every retained domain has the exact path correlation `t^n`. Its kernel row sum is therefore bounded by `8 sum_n lambda^n`, with

\[
\lambda=\frac{27t}{8}\,8^{1/32}.
\]

The explicit rational gap in TG40 is correct:

\[
\lambda^{32}<8(351/400)^{32}<8(9/10)^{32}
<8(2/3)^8=2048/6561<1/2.
\]

Here `351/400=(27/8)(13/50)`, `351/400<9/10`, and `(9/10)^4=6561/10000<2/3`. Thus no decimal critical estimate or numerical exponent calculation is hidden in the strict inequality.

Translations preserve the family. Reversing a path exchanges the endpoints and changes a witnessing orthant to its negative, leaving the number of backward steps unchanged. Thus the column sum has the same bound as the row sum. `K_*=8/(1-lambda)` is finite. Applying TG38 gives exactly TG41, with union constant `2K_*`, product constant `K_*^2`, and the single/squared original source ratios. TG35 then gives all-real-Gaussian-scale vanishing.

The theorem excludes nearly shortest **ambient induced path cores**, including arbitrarily many backward steps provided their fraction satisfies the stated restriction. It does not exclude paths of arbitrary stretch, all trees, all low-branch-density sets, or cores whose exposed edges have a path but whose induced graph has chords.

## 13. Remaining mathematical and law boundaries

The hard-cut confinement identity resolves a physical-core allocation question for this use of the activity law: zero boundary activity refers to the exposed cores, not just to an undifferentiated color activity count. It still supplies a restricted-domain **upper** bound, not a lower bound for the actual residual covariance or its two-port energy.

Escaping every member of a small prescribed tube family is compatible with long, folded, or branching thin geometry. The proof gives neither a covering theorem for all low-capacity cores nor a positive measure on each actual pool with energy of order `m_R`. Summability of the selected induced-path family is demonstrated explicitly; summability for all low-capacity domains is not asserted.

All TG statistics are parity-record statistics. No padding-dependent observable is inserted into the thermal identity, so no AT18 Bernoulli likelihood has been discarded from an expectation that needs it. This does not license use of the same hard-cut likelihood with arbitrary padding-dependent port capacity or covariance-retention factors.

The existing LB comparison is accurately scoped. LB4 and LB21a concern a **complete** sourced-plus-vacuum component, original bulk/plane-reference likelihoods, and their selected source-scale convention; they include cyclic low induced-branch-density supports in that different experiment. The fresh TG theorem concerns partially exposed physical cores under two original sourced currents with synchronous parity stopping. The old bulk result is not transferred by renaming these objects. This review checks that comparison at the stated model and conclusion scope; it does not re-audit all LB combinatorics or use LB as a mathematical premise for TG1–TG41.

No positive lower bound for AB13's original active-pool mean, NC17's same-record capacity-retention quantity, the original Binder amplitude, or a full scaling limit is proved. The source cancellation and all-real-scale conclusion substantially improve the exclusion theorem for its specified geometric class while preserving these open boundaries.

## 14. Actual source reading and exact identities

All local identities below were recomputed from bytes. The own paths are relative to `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/`; the NS peer path is written separately. The current remote peer checkpoint was independently audited at `abf09d168d5298ae104856db224b277600235935`, while the own P17–P19 frozen inputs are reused under their explicit file identities. A source's unit label or status heading is not a proof authority.

| Input | Exact identity | Actual reading / proof role |
| --- | --- | --- |
| `work/ns-parity-activity-tilt.md` | SHA `8fb6a3bdf367bc8689e2da9639869ac67c3805e05854cf4bfe6655c72cb92960`; blob `10c06baeafbf45a5e59bcd3a766b210070c539ee`; 20,701 bytes, 393 LF | Entire AT1–AT27 manuscript freshly read. Direct dependencies: original cylinder normalization, monotonicity and uniform perturbation bound, local quotient convention, and fixed-source finite-support passage. Padding and score sections read to enforce their boundaries. |
| `work/review-ns-parity-activity-tilt.md` | SHA `d8301ff1536e7294944c856e4b90d18f3627248e000311e14676ca0362319804`; blob `3c21f677cf95b6409f5e590d2d138748659abc7f`; 18,763 bytes, 177 LF | Entire independent report freshly read. Its finite checker execution and earlier primary-chain work are credited to that earlier reviewer, not claimed as this reviewer's execution. |
| Peer `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/native-two-parity-stopping-batch14.md` | SHA `495a0d14addd90e8fd753ba8fb365230f3d58aa8a41bf61710e55561298c3911`; blob `752eb35dc455cb9465d91a05a6bc9d17e31bbd73`; 29,286 bytes, 266 LF | NS1–NS12 freshly read for TG, with full cylinder, source-boundary, exposed-core, and padding proofs. Complete §6/NS21–NS23 freshly read during the immediately preceding RG review and reused here. NS13–NS20 are not new lower inputs for TG. |
| `work/ns-active-boundary-padding-interface.md` | SHA `6b56cdf259e2988d473d0bbc686895bbc18734183407439c5e9dff74f86bc06c`; blob `8bae8ab5597e92c8f744fd895df9dbc31930e053`; 23,498 bytes, 329 LF | Complete manuscript read in the immediately preceding independent RG review; AB4–AB6 and their original near-core/padding proof are reused and reconstructed here. No legal-record surgery is presumed. |
| `work/ns-critical-transversal-obstruction.md` | SHA `62a7614baff27f8d7ee8c04674a44c8f1245838891f9bf47053e011441442db2`; blob `09cd00efecb5db6e897916405dae649ed963923b`; 27,787 bytes, 507 LF | Bounded fresh/current-continuation reading through NC6a, including full model, NC1–NC3 two-point envelope and NC4–NC6 macro source probability. Its later cylinder and all-line prediction proofs are not re-audited or newly adopted. |
| `work/stopped-source-hit-comparison.md` | SHA `6078e419822822fa46c91904306c1a1053c93a7d7b32b39a6590dd7fcb1ae027`; blob `25a9658fea38390a8e0ce398306cfb6203db97d3`; 25,417 bytes, 369 LF | Complete manuscript read in the immediately preceding RG review; its GP30–GP33 reconstruction underlies the named NC regular-scale envelope, and its fixed-record passage identifies the inherited localization boundary. |
| `work/induced-path-likelihood-budget.md` | SHA `af43b5735ddc17dd31dc24946c71ff91ca708e9f82f2e3c48b21c2e0e98847ac`; blob `67f769c0e42446e0d7588eb2cda35a109cc77cef`; 12,248 bytes, 289 LF | Fresh lines 159–289, including all §4, IP11–IP15 infrared normalization, analytic return tail and rational certificate interface, plus §5/§6 scope. Only the actual-model critical constant is imported into TG. Its complete-component likelihood theorem is not used. |
| `work/review-induced-path-likelihood-budget.md` | SHA `a485dc34c8cdf28e81c8061e232bcae5024075110ce6169f9353e9a97606ddc0`; blob `5554d3cb3e88f5d0a7934b8f49a2440b49dfca12`; 10,291 bytes, 210 LF | Entire independent report freshly read, including the original Hamiltonian check and the earlier independent full `N=1024` arithmetic reconstruction. Those executions are not attributed to this reviewer. |
| `output/induced-path-ir-constants.json` | SHA `bf00762de9caad9e7778d27513690a027f3ec47ce9c0626d914706183e94a144`; blob `4c34ba9e8eff4e24cbef55c8cce2633dd28827e5`; 7,007 bytes, 19 LF | Entire frozen report read. It records the exact partial sum bound, analytic tail interface and `beta_c<13/50` certificate. No rerun or new test was necessary. |
| `work/low-branching-support-budget.md` | SHA `0400ba6c94e097961e3ebb8eee61d737e16b59c94549b90291429cff7f7683bc`; blob `8450dac03f86b39b0cc15fcb72c76109187a8665`; 21,351 bytes, 531 LF | Bounded scope comparison only: model/conclusion through LB4, and LB20–LB21a with the selected-scale/plane-cutoff interpretation. It is not a mathematical premise for TG and not a fresh full-proof audit. |

The following primary pages were directly reopened during this review. The scope is specific rather than an all-ancestor literature audit.

- **FSS critical-coupling interface:** Fröhlich–Simon–Spencer, [*Infrared Bounds, Phase Transitions and Continuous Symmetry Breaking*](https://math.caltech.edu/SimonPapers/65.pdf), §2 Hamiltonian and Theorem 3.1 with the following Ising/nonzero-field discussion, printed pages 81 and 85–86. The unordered-edge convention and `N/(2J)` integral normalization match IP11. Only this theorem interface is freshly checked; the complete historical infrared proof is inherited. The PDF text was read; a separate successful image inspection is not claimed.
- **Finite FK convention:** Duminil-Copin–Smirnov, [*Conformal invariance of lattice models*](https://www.ihes.fr/~duminil/publi/2011smirnovduminil.pdf), §3.2, Proposition 3.8 with its complete finite-graph proof, and Corollary 3.9, printed page 230. Only the arbitrary-finite-graph Edwards–Sokal identity and `q^FK=1-e^{-2J}` convention are used. The manuscript's nonuniform-edge conditioning and cutset estimate are reconstructed directly above. No planar theorem is transferred.
- **Susceptibility consequence:** Duminil-Copin–Panis, [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), model (1.1)–(1.3), Theorem 1.8 and its complete short proof (1.35)–(1.41). The state is the nearest-neighbor free-exhaustion model; dimension three is expressly included. Theorem 1.8's use of the main lower-bound theorem and earlier MMS/regularity results remains an adopted theorem chain, not a newly re-proved historical input. Only `sum G^2=infinity` and hence `sum G=infinity` is needed for TG35.

No new Ising enumeration, broad test, finite topology example, or 1,024-term arithmetic run was performed. The mathematical verification is the complete reconstruction of TG1–TG41 above, with inherited inputs explicitly bounded. The only computations in this review were exact file identities and the single-word final-revision hash check. Publication, repository integration, source-registry updates, and remote readback are separate root responsibilities and are not certified by this report.

This final PASS binds the precise 39,909-byte author payload in §1. Any further mathematical or metadata edit to that payload requires an identified diff and an updated binding; the unmodified reviewed author preface naturally records that it was written before this independent review completed.
