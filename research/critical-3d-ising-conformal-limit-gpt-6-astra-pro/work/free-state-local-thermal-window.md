# Local growing thermal windows in the specified infinite free state

**Source qualification.** The conclusions here that import CJN coupling monotonicity (7) are conditional on an unresolved proof input; (7) itself is not refuted. The strengthened upper model is controlled; disputed raw domination and the lower-model weakening proof cannot be smuggled back into the signed result. See the [source reassessment](reassessment-2026-10-04.md) and [current registry](../input/research-plan.json) (`SIGNED_WINDOWS`).

Research date: 2026-10-04. This note explains exactly how the nontransitive bootstrap applies to local modifications of the original infinite-volume free critical state. It does not replace that state by a periodic model or by a free box the size of its observation window. The selected-scale and small-defect conditions below remain hypotheses. The new conclusion is conditional thermal stability, not an independently nonzero response.

## 1. The actual state and normalization

Let mu be the fixed infinite-volume critical free nearest-neighbor Ising state on Z^3 from `input/problem.md`, and G(x,y)=E_mu sigma_x sigma_y. Fix one nonnegative f in C_c^infinity, at least one on [-2,2]^3 and supported in [-3,3]^3. Let

\[
 \chi_N=\sum_{|z|_\infty\le N}G(0,z),\quad
 M_N=(N^3\chi_N)^{-1/2}\sum_i f(i/N)\sigma_i,
 \quad V_N=E_\mu M_N^2,
\]
\[
 \epsilon_N={3V_N^2-E_\mu M_N^4\over V_N^2},\qquad
 \widetilde M_N=M_N/\sqrt{V_N}.
 \tag{1}
\]

Take D_N={-N,...,N-1}^3, n_N=(2N)^3. Perturb only nearest-neighbor edges with both endpoints in D_N; write 0<=b_(N,e)<=1 for an arbitrary deterministic profile. Its weighted degree is at most six. The coupling and source outside D_N are NOT removed. In particular the source has sites outside the changed region.

Suppose an unbounded sequence of scales satisfies the already used susceptibility bounds, for fixed 3/2<alpha<2 and C_0,C_1<infinity,

\[
 \chi_r\le C_0\chi_N(r/N)^\alpha\quad(1\le r\le N),
 \qquad \chi_{6N}\le C_1\chi_N.
 \tag{2}
\]

Also suppose epsilon_N->0. Neither (2) nor the small-defect condition is newly established here. They are the precise conditions under which this implication is proved.

The previous selected-scale derivation, `selected-bubble-source-scales.md` (7)--(11), uses the dimension-three MMS inequalities and a dyadic shell sum to give

\[
 0<v_-\le V_N\le v_+<\infty,
\]
\[
 \max_{i\in D_N}\sum_{j\in D_N}G(i,j)^2
       \le C{\chi_N^2\over N^3},
 \quad
 \max_{i\in D_N}E_\mu(M_N\sigma_i)
       \le C\sqrt{\chi_N/N^3}.
 \tag{3}
\]

For the upper source potential, bound f by its supremum and sum correlations over a displacement cube of radius at most 4N, then use chi_(6N)<=C_1 chi_N. This also makes explicit that the source is not confined to the observation set. The square-row estimate includes the diagonal and follows because 2alpha-3>0. No critical power law or value of alpha is inferred. The MMS input is recorded in Duminil-Copin--Panis, arXiv:2404.05700v2, introduction footnote 1; no high-dimensional theorem is used.

For the variance-one source Mtilde_N, the nontransitive theorem's parameters now obey uniform bounds:

\[
 \min_{D_N}\sqrt{n_N\chi_N}\,\widetilde w_{N,i}
       \ge\sqrt8/\sqrt{v_+}>0,
\]
\[
 \max_{D_N}\sqrt{n_N/\chi_N}\,E(Mtilde_N\sigma_i)\le U_*,
 \quad {n_N\over\chi_N^2}\max_i\sum_{j\in D_N}G(i,j)^2\le Q_*.
 \tag{4}
\]

Take the reference amplitude a=beta_c (or any fixed positive lower bound below it), so K_e>=a b_e. Thus every premise of the nontransitive window follows from (2), the fixed source construction and epsilon_N->0. There is no additional assumption about a strengthened model's covariance, source potential, free boundary or defect.

## 2. Local changes in an infinite-volume free state are well-defined finite tilts

For EACH fixed N and finite signed profile h on the selected bonds, define

\[
 d\mu_{N,h}(\sigma)
 ={\exp(\sum_{e=ij}h_e\sigma_i\sigma_j)
   \over E_\mu\exp(\sum_e h_e\sigma_i\sigma_j)}d\mu(\sigma).
 \tag{5}
\]

This density depends on finitely many spins and is bounded above and below by positive finite constants at fixed N,h. It is exactly the thermodynamic free-boundary limit of finite outer boxes with those local couplings changed. To prove this statement, take any bounded local observable, include its support, f's finite lattice support and every changed edge in an outer box, and pass the numerator and denominator of the finite Gibbs-reweighting formula to the free-state limit. The denominator is strictly positive. This also proves convergence of every finite spin/source moment used here.

Consequently the finite GKS, cumulant signs, sparse-bond estimate and all derivative identities extend to (5), whenever every resulting physical coupling is nonnegative. Derivatives at fixed N are justified directly by bounded finite-support scores. Equivalently apply the finite theorem on successively larger outer free graphs and pass its finite inequalities to the limit. If variance-one normalization is used in those outer graphs, their normalizing variances tend to V_N, and the uniform budgets can first be slightly enlarged. This is an OUTER-volume limit at fixed N, not a quantitative estimate equating a window-sized free box with an infinite-state marginal.

The source-specific couplings needed for law comparison can likewise be obtained from finite outer couplings by compactness on pairs of countable spin configurations. Their prescribed full spin marginals and every bounded finite-source squared cost pass to the limit. No infinite-cluster coloring argument or interchange of N and outer-box limits is needed.

## 3. Conditional free-state conclusion

Fix 0<gamma<1, set kappa_*=6(1+sqrt(Q_*)), and put

\[
 \boxed{T_N={\gamma\over\kappa_*}\log\log(1/\epsilon_N).}
 \tag{6}
\]

For all sufficiently large selected N, this is positive, grows without bound and has T_N/chi_N->0. For every deterministic signed modification with

\[
 |h_(N,e)|\le T_N b_(N,e)/\chi_N,
\]

the actual locally modified free state (5) satisfies, for every fixed 0<eta<1/8,

\[
 \boxed{\left|{E_{\mu_{N,h}}M_N^2\over V_N}-1\right|
 \le C_\eta\epsilon_N^{1/4-\eta},}
\]
\[
 \boxed{{3(E_{\mu_{N,h}}M_N^2)^2-E_{\mu_{N,h}}M_N^4\over V_N^2}
 \le C_\eta\epsilon_N^{1-\eta}.}
 \tag{7}
\]

These estimates are uniform over all such profiles and sign patterns. The denominator in the second line is the ORIGINAL V_N^2; normalization by the changed variance adds its actual squared ratio, which tends to one by the first line. This is a weakening/strengthening comparison about the original infinite free critical state, under the explicit conditions above. It neither changes the target model nor asserts that the locally perturbed model is translation invariant or critical.

For positive profiles the local covariance operator also satisfies

\[
 \left\|{G_{N,h}|_{D_N\times D_N}-G|_{D_N\times D_N}\over\chi_N}\right\|_{op}
 \le C_\eta\epsilon_N^{1/8-\eta}.
 \tag{8}
\]

All unit l2 probes are included in (8); only the strengthening side of this particular operator increment estimate is asserted. For arbitrary signs the source-dominated field coupling, rather than a Loewner comparison, supplies (7) and the next conclusion.

For any fixed finite family of smooth tests g_j supported where f has a positive platform, the normalized lattice probes of the two models admit one coupling with total mean-square difference at most C epsilon_N^(1/4-eta). For cell-smoothed fields with a fixed smooth cutoff there, summing dominated Fourier tests gives the analogous local H^(-s) squared-distance bound for each s>3/2. Thus any existing original subsequential local field limit, and fixed smooth mixed moments, are preserved under these profiles. No full scaling-limit uniqueness, pure-power normalization, stronger Sobolev regularity or boundary-trace convergence follows. At a profile selected externally at random, condition first and then sample a fresh spin law; selecting the profile from that same spin realization is a different experiment.

## 4. Improvement, cost, and remaining problem

The preceding transitive theorem gives a FASTER log(1/D0) window, but requires exact symmetry and a constant total source on a finite periodic/transitive graph. The present result is SLOWER and uses an original uniform square-row bound. Its benefit is that it works with a fixed smooth source, local changes, and the specified infinite free state, via (2)--(5). It does not transfer a periodic theorem to a free box. The earlier fixed signed window and polynomially growing one-sided weakening window remain valid; none of their stronger rates is superseded numerically.

The two nested exponentials in the finite majorant identify a current proof loss: source-potential maxima can grow exponentially under the operator barrier, and the fourth tensor is then amplified exponentially in their integral. Exact transitivity removes this intermediate maximum. No theorem here says a logarithmic free-state window is impossible; improving that nonuniform control remains a possible route.

A positive physical response is still missing. Under (2), a small-defect sequence must tolerate (6). A proved local modification within this range that changes a fixed source variance by a nonvanishing fraction would contradict (7), but such a modification has not been exhibited for the critical model. The result does not itself rule out epsilon_N->0, nor show that the candidate Gaussian regime exists. Contact, absorption, scale normalization, uniqueness and special conformal covariance retain their separate obligations.

## 5. Evidence and scope

The new finite checker contains nontransitive free-boundary examples and changes restricted to proper local subsets. The infinite-state argument is the analytic finite-tilt/outer-limit argument above, not a numerical infinite-lattice simulation. The selected-scale bridge was reread at the actual baseline; its susceptibility growth and its cited MMS consequences are kept distinct. The external sixth sign and raw monotonicity remain those of CJN/Shlosman. Existing empirical counts are not an independent certification of those inputs. See the new ledger, self-review and exact report. No independent-agent, proof-assistant or literature-wide novelty claim is made.
