# Raw fourth-defect monotonicity and uniform control over deleted domains

**Source qualification.** The conclusions here that import CJN coupling monotonicity (7) are conditional on an unresolved proof input; (7) itself is not refuted. Exact one-edge Gibbs reweighting and the algebraic D4(V) parabola remain valid; their monotone lower/square-budget conclusion needs the disputed input. See the [source reassessment](reassessment-2026-10-04.md) and [current registry](../input/research-plan.json) (`RAW_MONOTONICITY`).

Research date: 2026-10-03. This batch adds an identified, published input that previous continuation arguments deliberately did not invoke: Camia--Jiang--Newman's monotonicity theorem for zero-field ferromagnetic Ursell functions. The theorem is attributed, not presented as a new discovery. It makes the previous square-root fourth-defect propagation unnecessary for genuine zero-field induced-graph deletion. The resulting many-deletion estimates are developed in `many-source-deletions.md`.

## 1. Precisely the external theorem being used

Camia, Jiang and Newman, *Monotonicity of Ursell Functions in the Ising Model*, [arXiv:2207.12247v2](https://arxiv.org/html/2207.12247v2), Theorem 1, equation (7), states that on every finite zero-field ferromagnetic pair-interaction Ising graph,

\[
 (-1)^{k-1}\partial_{K_e}u_{2k}(i_1,\ldots,i_{2k})\ge0.
 \tag{1}
\]

All labels may repeat. The model is specified by their (4); the repeated-label extension is handled in Section 4, especially Lemma 9 and Claim 3. The journal record is *Communications in Mathematical Physics* 401 (2023), 2459--2482, DOI `10.1007/s00220-023-04693-x`. This note uses only k=2 and the zero-field sign -u_4>=0. It does not claim to independently reprove the paper's general combinatorial theorem. The primary statement and its treatment of repeated arguments were read, and a separate finite checker evaluates repeated-label cumulants and exact coupling derivatives.

The sign convention matters: u_4 is the connected fourth cumulant, so (1) means D_4=-kappa_4 for a positive source increases with ferromagnetic couplings. It does NOT assert monotonicity of the variance-normalized ratio D_4/(2V^2), or a sign for derivatives at nonzero mixed boundary fields. It is not a theorem about the generally non-pairwise overlap law. No inference about the original critical exponent follows from (1).

For finite coupling monotonicity one can integrate (1) along one edge at a time. At a zero edge use continuity of the finite spin partition sum. At zero coupling and repeated labels, the single-spin fourth cumulant is -2, NOT zero. The isolated-spin contribution is explicitly retained below, instead of applying the informal distinct-label zero-coupling shortcut to repetitions.

## 2. Removing vertices while preserving the correct source

Let H be a finite free zero-field Ising graph with K_e>=0. Fix w_i>=0, not identically zero, let M=sum_i w_i sigma_i, V=E_H M^2 and D_4=3V^2-E_H M^4. For a deterministic set S, put A=H minus S and recompute its FREE induced-model moments, using the surviving original weights. Denote them by V^S and D_4^S; write ell(S)=1-V^S/V.

On the original vertex set, first turn all edges incident to S to zero. The model becomes the product of the induced model on A and independent fair spins at the deleted vertices. Independence and fourth-cumulant additivity give

\[
 D_4^{\mathrm{edges\ off}}=D_4^S+2\sum_{i\in S}w_i^4.
\]

Expanding the original fourth defect as the nonnegative contraction of -u_4, and applying (1) to that expansion, proves

\[
 \boxed{0\le D_4^S\le D_4-2\sum_{i\in S}w_i^4\le D_4.}
 \tag{2}
\]

This is valid for every deleted set, regardless of how it might subsequently be sampled, and allows hidden source sites. A zero surviving source gives V^S=D_4^S=0. More generally, decreasing nonnegative source coefficients or nonnegative pair couplings cannot increase the unnormalized D_4: the source expansion has nonnegative coefficients and -u_4>=0.

For four surviving labels, including coincidences, we also retain the pointwise inequality

\[
 0\le -u_4^S(i,j,k,l)\le -u_4^H(i,j,k,l).
 \tag{3}
\]

These are statements in ORIGINAL units. For two independent equal-weight spins, delta=D_4/(2V^2)=1/2, whereas after deleting one spin delta^S=1. Hence normalization can reverse the order. Keeping old source weights at removed independent vertices, without subtracting their individual fourth cumulants, would also be incorrect.

Finite GKS (or the existing positive-source convex-order coupling) gives m_4^S<=m_4. Combining this with (2) yields the linear estimate

\[
 \boxed{0\le m_4-m_4^S\le3[V^2-(V^S)^2]\le6V^2\ell(S).}
 \tag{4}
\]

Thus the earlier bound 4 sqrt(15) V^2 sqrt(ell) remains valid but is no longer needed here. The comparison does not extend by assertion to arbitrary signed sources, conditioned mixed fields, or arbitrary Gibbs measures.

## 3. A domain-uniform Gaussian approximation for dominated finite probes

There is another immediate consequence which distinguishes a zero-field deleted law from its boundary-conditioned law. The finite Ising Wick-deficit estimate in Aizenman--Duminil-Copin, [arXiv:1912.07973v4, (6.44)](https://arxiv.org/html/1912.07973v4), gives, after nonnegative source summation,

\[
 0\le(2n-1)!!(V^S)^n-E_A M^{2n}
 \le\frac32\binom{2n}{4}(2n-5)!!(V^S)^{n-2}D_4^S,
 \qquad n\ge2.
 \tag{5}
\]

This is a finite-spin inequality; the cited paper's four-dimensional limit theorem is not used. As always, source indices are summed as labels, including repetitions.

Let h be a real test vector with |h_i|<=c w_i, and remove its coefficients on S. Put W_h^S=E_A M_h^2. Taking absolute values in the pointwise Wick-deficit expression, applying (3), and pairing its other 2n-4 indices gives

\[
 \left|E_A M_h^{2n}-(2n-1)!!(W_h^S)^n\right|
 \le\frac32\binom{2n}{4}(2n-5)!!c^{2n}V^{n-2}D_4.
 \tag{6}
\]

The sign of a signed-source Wick deficit is not assumed. The right side is uniform over S and h with the specified fixed envelope c w. Odd moments are zero. Summing the absolutely convergent Taylor bounds, since

\[
 \frac{(3/2)\binom{2n}{4}(2n-5)!!}{(2n)!}
 =\frac1{16\,2^{n-2}(n-2)!},
\]

proves the completely finite inequality

\[
 \boxed{\left|E_Ae^{itM_h}-e^{-t^2W_h^S/2}\right|
 \le\frac{c^4t^4D_4}{16}e^{c^2Vt^2/2},\qquad t\in\mathbb R.}
 \tag{7}
\]

Finite pairing domination also bounds the absolute Taylor sums, so there is no interchanged infinite-volume series. For a fixed vector of probes apply (7) to their linear combination with c=sum_j |t_j|c_j. In a sequence where V is bounded and D_4 tends to zero in these original units, EVERY zero-field deleted finite-probe law is uniformly close in this characteristic-function sense to a Gaussian with its OWN deleted covariance. No lower bound on V^S is required.

Equation (7) is not an identification of that covariance with an undeleted covariance or a Dirichlet Green function. It does not handle mixed external fields induced by conditioning on the removed spins. It also does not control a singular random charge whose coefficient envelope c grows with the mesh. It does not itself provide convergence in a chosen probability metric or control the complete microscopic law.

## 4. An elementary scale guard

The known source-current law q_H has exact identities

\[
 E_{q_H}(V-V^S)=D_4/(2V)=V\delta,
 \qquad q_H(i\in S)=F_i^2/V,
 \quad F_i=E[M\sigma_i].
\]

For each S, the lost source pairs and GKS give V-V^S>=sum_(i in S) w_i F_i. Therefore

\[
 \boxed{\delta\ge\frac{\sum_iw_i F_i^3}{V^2}
              \ge\frac{V}{(\sum_iw_i)^2}.}
 \tag{8}
\]

The last step is Jensen for the probability w_i/sum w, using sum w_i F_i=V. This elementary consequence is not claimed new and is not a macroscopic positive defect limit. For a fixed smooth lattice source normalized by (N^3 chi_N)^(-1/2), with V bounded below and a fixed compact support, it gives delta_N>=c chi_N/N^3. On a proposed Coulomb-scale sequence this can still tend to zero. It explains why the long sequences of disjoint components in the companion do not contradict a crude volume-packing estimate: m_N delta_N->0 already implies m_N chi_N/N^3->0.

## 5. Evidence and what changes in the research dependency graph

The new checker evaluates spin moments on all needed induced graphs, fourth-cumulant coupling derivatives, and indexed fourth cumulants with repeated labels. Its current implementation independently checks the source-law normalization and deletion identity. These tests supplement the identified external CJN theorem; they do not certify its arbitrary-size proof.

The research change is explicit: previous arguments were correct without raw cumulant monotonicity, but their stated square-root propagation can now be replaced by (2). No old claim about normalized monotonicity is retroactively made. The new monotonicity-based arguments retain their stronger cited dependency. The critical fourth-defect lower bound, random-boundary absorption, full field uniqueness, pure-power normalization and conformal covariance remain unproved.
