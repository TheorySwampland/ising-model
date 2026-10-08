# Forest native identity and Wick increments: scoped read-only intake

2026-10-08 UTC. Unit Ising 3.3.3. Reader: retained_profile_continuation. This is a source/route checkpoint after MNP's author and independent-review freezes. It is not a new independent-review vote on either peer manuscript and supplies no retrospective MNP premise.

## 1. Exact snapshot and reading

I fetched and fully read the following four canonical objects at the single immutable repository snapshot **ab21816fcb5a6f2c9b21cb491057806e7345d060**. Complete decoded UTF-8 and each returned file SHA were checked against independently computed bytes, literal LF, SHA256 and Git blob. There was no tree-wide or external-literature audit.

| Label | Path relative to research/ | Bytes / LF | Git blob |
|---|---|---:|---|
| FNP | critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/forest-native-projection-binder-identity.md | 30089 / 293 | 056cd3cb614deb552e4ac938fbed835ce2f97236 |
| FNPR | critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-forest-native-projection-binder-identity.md | 34481 / 150 | dae220562f4e7033e5810506eb1e9151bc118660 |
| WIC | critical-3d-ising-conformal-limit-defect/work/wick-increment-comparison.md | 17165 / 305 | 8adf595f9eb316e9908855e0260afdfddfed08c1 |
| WICR | critical-3d-ising-conformal-limit-defect/msg/wick-increment-comparison-review.md | 22393 / 188 | c5624f91197540a29925b60f4021c6f42074e220 |

These are **936 newly read LF**. The complete existing review and canonical-binding appendices were read for each pair. Their reported review histories remain the peers' histories, not my fresh upstream audits. WIC and WICR print 2026-10-09 as their own research/review dates; this intake records their actual availability at the above pinned snapshot and my 2026-10-08 UTC reading, without assigning the printed future date to an action I performed.

## 2. FNP: exactly the original one-color native law, on a forest

For a finite free zero-field ferromagnetic forest, nonnegative source \(f\ne0\), and arbitrary real target \(g\), let \(V_f=E X_f^2\). Draw ordered endpoints with weight \(f_af_bG(a,b)/V_f\) and one sourced integer current. Its marked odd component \(S\) is the unique \(a\)-to-\(b\) path, with the singleton convention when \(a=b\). There is no added vacuum color. The spins used for prediction are fresh spins from the same original deterministic forest law.

FNP proves, including all physical repetitions,
\[
 \mathscr P_g(S)=E_\sigma(E_\sigma[X_g\mid\sigma_S])^2,\qquad
 E_{\mathrm{native}(f)}\mathscr P_g(S)
 =-\frac{\kappa_4(X_g,X_g,X_f,X_f)}{2V_f}.
\]
In particular \(E_{\mathrm{native}(f)}\mathscr P_f(S)/V_f=\delta_f\), exactly, not merely up to a factor two. The endpoint law stays nonnegative when the target is signed.

The proof's geometric step is restrictive and identifiable. Every off-path component attaches at a single path vertex; thus \(E[X_g\mid\sigma_S]\) is path-linear and \(\operatorname{Var}(X_g\mid\sigma_S)\) is deterministic. The latter cancels in the mixed cumulant. The path broadcast correlation identities then give \(\kappa_4(X_g,X_g,\sigma_a,\sigma_b)=-2G(a,b)\mathscr P_g(S)\). Zero-correlation endpoint sectors and repeated endpoints are handled separately.

Its further physical identity is also precisely scoped. An independent second original sourced current meets the first marked pair with conditional probability \(\mathscr P_f(S)/V_f\). Conditioning on first-current counts inside \(S\) is permitted; conditioning on their entire exterior realization is not. For disjoint paths the connecting edges have two independent even current counts, yielding an opening probability \(\tanh^2 J_e\) per edge. This identity concerns two sourced colors, not the auxiliary sourced-plus-vacuum record in MNP.

## 3. The simultaneous old-tree calibration is an obstruction to a generic bridge

The regular \(b\)-ary tree with leaf-only source and \(\tanh J=b^{-1/2}\) is explicitly credited to the earlier NT/TB work. FNP's new evaluation is
\[
 \chi_L=1+(1-b^{-1})L,\qquad
 \delta_L=\frac{1+5r+r^2-(5r+r^2+4(1-r)Lr)r^L}{\chi_L^2},
 \quad r=b^{-1}.
\]
Thus for the binary tree, \(\chi_L^2\delta_L\to15/4\). Its normalized leaf sum has a scalar standard Gaussian limit and all fixed moments. The proof uses level martingale differences with deterministic conditional variance and a uniform conditional exponential bound, retaining the root contribution and dependence across levels.

The same original endpoint law has the previously proved order-\(\chi_L\) positive quantile of the accessible-boundary potential. Nevertheless its normalized full native hard prediction tends to zero, now identified with the actual Binder deficit. A positive quantile of that potential alone therefore cannot give a uniform finite-graph native information or Binder floor, even when arbitrary nonlinear hard predictors are allowed.

The example has exponentially many leaves in its depth, a leaf-only source, and the fixed tangent \(1/\sqrt2\) in the binary case. It is not the critical cubic Ising model or a random forest supporting that model's current. Extracting a tree from a cubic current does not replace the original spin law by a deterministic forest Gibbs law.

## 4. WIC: a genuine all-order increment bound, with its reference law intact

For two actual normalized finite free zero-field pair-Ising laws with \(0\le J^0\le J^1\), WIC proves at every labeled even order
\[
 0\le W_{J^0}(A)-G_{J^0}(A)
 \le W_{J^1}(A)-G_{J^1}(A),\qquad
 0\le\Delta G(A)\le\Delta W(A)
 \le\sum_{\{i,j\}\subset A}\Delta g(i,j)\,W_{J^1}(A\setminus\{i,j\}).
\]
The coefficient is one; repeated physical vertices remain distinct matching positions. The proof's normalized clock residue-class sum has \(c_m=2^{m-1}-1\) and supplies a positive recursion for the Wick remainder. It is not a monotonicity theorem for an individual higher cumulant.

The fixed-observation critical passage is termwise along common free boxes. For finite ordered random color domains the bound is conditional and retains expectations of products of conditional propagators. It does not identify those products with annealed physical correlations, or construct an infinite conditional doubled-coupling color law.

The finite Walsh consequence retains the complete pairing sum. In the actual correlated-reference likelihood,
\[
 \chi^2(P_1\Vert P_0)
 =E_{P_*}\frac{(f_1-f_0)^2}{f_0}.
\]
The denominator remains. WIC's disjoint-pair calculation has both actual entropy and actual chi-square tending to zero while the uniform-reference \(L^2\) density difference grows exponentially. Uniform one-spin finite energy does not supply the missing dimension-independent lower bound on \(f_0\).

For MNP this is a scope obstacle: after Gaussian observations or hard spins, the Ising measure has actual signed local fields. Those conditional measures are not WIC's ordered zero-field pair of coupling laws. WIC's coefficient-one increment theorem cannot be inserted there without a separately proved reduction.

## 5. Connection to MNP and the remaining question

MNP keeps the original one-current \(S_w\), the independent auxiliary \(Q_a\) law, and natural plane rates. Its newly reviewed theorem supplies an upper bound on the actual native process for each fixed finite \(T\) on the prescribed SQ deficit-zero branch. FNP uses the matching native definition only in the deterministic-forest, hard zero-time case; it supplies neither a positive native lower bound nor a Gaussian-time equality for the cubic model.

The two new peer results therefore sharpen the target of a lower-bound argument: it must use additional geometry or a paid covariance/energy input in the original cubic spin and native law. The accessible-boundary potential alone and an unnormalized Wick/reference estimate are insufficient. A capacity statement must specify its covariance kernel and its original native distribution; a capture event for positive-union \(Q_C\) cannot be silently substituted for \(S_w\).

A next finite diagnostic is to retain the exact conditional variance term which vanishes in the forest proof. For a deterministic observed set \(S\) containing \(a,b\), any original zero-field spin law and any linear target satisfy
\[
 \kappa_4(X_g,X_g,\sigma_a,\sigma_b)
 =\kappa_4(m_S,m_S,\sigma_a,\sigma_b)
   +\operatorname{Cov}(v_S,\sigma_a\sigma_b),\quad
 m_S=E[X_g\mid\sigma_S],\quad v_S=\operatorname{Var}(X_g\mid\sigma_S).
\]
This is simply conditional expectation and the law of total variance. It makes no sign, coercivity or scale claim. On a cubic native set, neither deterministic \(v_S\) nor path-linearity of \(m_S\) is available from FNP. The usefulness of the remaining signed term under the actual original native average is an open follow-up, not a theorem adopted from the peer sources.

No numerical enumeration, author-helper execution, source edit, tree/commit/ref update or Forum message was performed for this intake. The earlier MNP and XC frozen author/review objects remain unchanged. This new checkpoint is read-only source integration and does not add an independent review vote.
