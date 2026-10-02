# Optimal posterior-FKG completion of a Gaussian block average

Written 2026-10-03, continuing commit `94810a435298de71ed4c71f293f21c185743a644`. This note uses the exact cubic admissibility criterion proved in [the readout note](gaussian-readout-admissibility.md), after checking its forest-saturation argument directly. The unchanged continuum target remains unresolved.

The previous rank bound concerns arbitrary admissible Gaussian observations. A stronger question is relevant to the research route: how many microscopic observations are required to augment a prescribed macroscopic observation without discarding its information? For a weak positive block average, both the minimum number of output coordinates and minimum total precision can be determined exactly.

## 1. Information-preserving Gaussian completion

Fix a finite induced cubic graph with free boundary and finite nonnegative couplings. Suppose one prescribed output is

\[
 Y_0=v^{\mathsf T}\rho+Z_0,\qquad Z_0\sim N(0,1),\qquad v_i>0.
\tag{1}
\]

Additional independent Gaussian observations contribute a PSD precision `R`. The combined input precision is

\[
 Q=vv^{\mathsf T}+R\succeq vv^{\mathsf T}.
\tag{2}
\]

Conversely every such `R` is realizable by factoring it into Gaussian linear measurements. At least `rank Q` nonredundant scalar outputs are required. More generally, (2) is the condition for the combined Gaussian experiment to dominate the prescribed one in the usual Gaussian degradation order.

By the exact criterion of the readout note, posterior FKG on the fixed cubic model requires and is implied by

\[
 Q_{ij}\le\beta_{ij}:=\operatorname{atanh}(\tanh(K_{ij})^2)\quad(i\ne j),
\tag{3}
\]

where `beta=0` at nonedges. In particular, a principal matrix indexed by an independent vertex set has nonpositive off-diagonal entries.

## 2. A positive source removes the singular M-matrix exception

**Lemma.** If `A` is PSD with nonpositive off-diagonal entries and `A\succeq uu^T` for a strictly positive vector `u`, then `A` is positive definite. Moreover

\[
\operatorname{tr} A\ge\left(\sum_i u_i\right)^2.
\tag{4}
\]

**Proof.** The dominance forces each diagonal to be positive. Decompose `A` into the connected blocks of its strictly negative off-diagonal entries. On each block, positive diagonal normalization writes it as `I-C`, where `C` is symmetric nonnegative and irreducible. If the block were singular, its Perron eigenvector would give a nonzero nonnegative vector `x` with `Ax=0`. But then

\[
0=x^{\mathsf T}Ax\ge(u\cdot x)^2>0,
\]

a contradiction. An isolated one-site block is positive because its diagonal is positive. For (4), evaluate `A\succeq uu^T` on the all-ones vector and use the off-diagonal signs:

\[
(\sum_i u_i)^2\le\mathbf1^{\mathsf T}A\mathbf1\le\operatorname{tr}A.
\]

This proves the lemma, including matrices without strict off-diagonal negativity. QED.

Let the two parity classes of the cubic graph be `V_0,V_1`, of sizes `n_0,n_1`. Apply the lemma to each principal matrix of (2). Every posterior-FKG completion of (1) satisfies

\[
\boxed{\operatorname{rank}Q\ge\max\{n_0,n_1\},}
\tag{5}
\]

\[
\boxed{\operatorname{tr}Q\ge
\left(\sum_{i\in V_0}v_i\right)^2+
\left(\sum_{i\in V_1}v_i\right)^2.}
\tag{6}
\]

The rank argument applies to any independent set: its size lower-bounds `rank Q`. It is stronger than the previous unrestricted `N_active<=4 rank Q` because the completed experiment must retain a strictly positive source direction. Positivity is indispensable: the earlier rank-one signed plaquette readout does not dominate a positive block average.

If `v` vanishes at some vertices, the same conclusions apply to the strictly positive support and its parity classes. They do not count zero-weight sites as compulsory observations.

## 3. Sharp result for a homogeneous weak block average

Assume that the graph has `N=2m` vertices and a perfect matching, with every matched coupling having `beta_e>=beta_min>0`. Its parity classes then both have size `m`. Prescribe

\[
 Y_0=\sqrt{\tau/N}\sum_{i=1}^N\rho_i+Z_0,
\qquad 0<\tau\le2\beta_{\min}.
\tag{7}
\]

**Theorem.** Among Gaussian experiments satisfying posterior FKG and dominating (7), the minimum rank is `N/2` and the minimum total precision is `tau N/2`. Both minima are attained by the same local experiment:

\[
\boxed{\min\operatorname{rank}Q=N/2,\qquad
\min\operatorname{tr}Q=\tau N/2.}
\tag{8}
\]

If the actual observed `Y_0` is retained and further independent-noise channels are appended, at least `N/2-1` additional scalar outputs are necessary and sufficient.

**Construction.** For each matched edge `{u_j,v_j}`, observe

\[
 W_j=\sqrt{\tau/2}(\rho_{u_j}+\rho_{v_j})+Z_j,
\qquad j=1,\ldots,m,
\tag{9}
\]

with independent standard Gaussian noises. Its precision `Q_*` has a block `(tau/2)[[1,1],[1,1]]` at every pair, and zero entries between pairs. Thus `rank Q_*=m`, `tr Q_*=tau m`, and (3) holds by the strength assumption. Also

\[
 \frac1{\sqrt m}\sum_j W_j
 =\sqrt{\tau/N}\sum_i\rho_i+\widetilde Z_0,
\qquad \widetilde Z_0\sim N(0,1).
\tag{10}
\]

So this experiment contains the prescribed channel. An orthogonal rotation of its `m` Gaussian outputs makes the first coordinate (10); the remaining `m-1` coordinates have independent Gaussian noises and are contrasts of the pair sums. This realizes an augmentation with the original `Y_0` retained, not merely an unrelated replacement having the same marginal law.

In matrix form, if `T` is the pair-sum incidence matrix, then

\[
 Q_*=(\tau/2)T^{\mathsf T}T,
\quad
 R_*:=Q_*-vv^{\mathsf T}
 =(\tau/2)T^{\mathsf T}
 \left(I_m-\frac1m\mathbf1\mathbf1^{\mathsf T}\right)T\succeq0.
\tag{11}
\]

The matrix `R_*` has rank `m-1`. Equations (5)-(6) give matching lower bounds for every completion. Since appending `k` scalar outputs to one original output yields rank at most `k+1`, they also prove the additional-output lower bound. QED.

Rectangular cubic boxes with an even side have the required matching. Unequal positive couplings are allowed; only the chosen matching's minimum beta enters the sufficient strength window. This finite statement can therefore be applied at the critical coupling, without needing its numerical value.

The original single output has total precision `tr(vv^T)=tau`. The optimal FKG completion costs a factor `N/2` more total precision. Its other outputs are indispensable microscopic information, even though they can be chosen orthogonal to the original uniform signal direction. The statement does not assert that their information about a nonlinear target vanishes.

## 4. What remains for non-Gaussianity

This construction supplies an admissible information-preserving observation rather than only prohibiting a coarse one. The finite-graph fourth-defect bound applies to its complete output. However, the number of necessary contrast observations grows with volume; convergence of the single macroscopic channel does not identify the full experiment's even prediction variance. A uniform bound on that variance, or a suitable control on the additional contrasts, is still required before a Gaussian critical tangent can be excluded.

The theorem is confined to Gaussian completions and the posterior-FKG mechanism. It neither asserts a universal impossibility of finite-dimensional nonlinear observation methods nor proves the original scaling-limit target.

## 5. Checks and self-review

[The checker](../checks/check_gaussian_completion.py) verifies the construction, PSD dominance, exact ranks, trace optimality, and the pair-contrast projection on multiple finite cubic boxes using rational matrices. It also checks weighted diagonal completions and the zero-weight-support convention. It imports only the exact rank and PSD routines from the previous checker, with both hashes recorded in [the report](../output/gaussian-completion-checks.json).

The written lower bounds use positive kernel vectors of singular symmetric M-matrices, not an unjustified assertion that every PSD singular matrix has such a vector. The two parity classes are independent sets, so their principal matrices do have the needed sign pattern. Their traces add, while their ranks need not add: (5) uses a maximum, not a sum. The attainable rank `N/2` would be missed by incorrectly adding the two principal ranks.

Computation and review were performed directly in the execution environment. This is self-review with exact finite regression checks, not independent-agent or proof-assistant certification. No literature-wide novelty is claimed. The old unit and all paths outside this continuation remain read-only.
