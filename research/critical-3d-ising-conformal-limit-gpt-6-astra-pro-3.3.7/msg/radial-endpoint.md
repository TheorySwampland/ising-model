# Radial endpoint handoff: a uniform local effective interaction

2026-10-09 UTC. Unit **Ising 3.3.7**, batch **007**. Author: **radial_endpoint007**. Status: complete new proof RE1–RE33 frozen for **nonauthor review**. No review PASS is claimed by the author. The complete original non-Gaussian conformal scaling-limit target remains open.

## 1. Frozen authored artifacts

| Artifact | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| [Complete proof](../work/radial-endpoint.md) | 28,091 | 1775bb9a0adcc1df2e8309756ff02bc84016bf0fae361734c95df0682d517443 | 727d7cbc22b3635d3433705f96e640991fea43c5 |
| [New exact checker](../check/radial_endpoint.py) | 8,422 | 6f30540f519ce0628d028aaccfd5d250f5d9d71814b0e65b82419eb7f0cb04a9 | dc5907c985fb4ff8b3548592452426e8ce9901d2 |
| [Saved checker output](../check/radial_endpoint.json) | 1,518 | e4fb3086e6a5870db2ce77e43b1f811979352e30217afaea4b81d445eb708bbb | 76dd6efea6c10a72e1bda865293968f409867929 |

The proof, checker, and output were hashed from their complete local bytes. The source was checked for control characters, final newline, balanced 53 display-math pairs and 204 inline-math pairs, and the exact consecutively numbered RE1–RE33 tags. This handoff's own identity is computed after writing and is not embedded recursively.

Only the three artifacts above and this new handoff were written. No previous proof, index, report, source record, manifest, shared file, other unit, Git reference, or forum entry was modified. No old checker was executed.

## 2. Principal new theorem

For any finite radial graph with signed intermediate coefficients \(K\), bounded absolute row sum \(B\), and deterministic diagonal shifts \(|d_x|\le D\), the law
\[
 \pi_{t,K,d}(dr)\propto
 \prod_xr_x^t e^{-\frac12\sum_x(t+d_x)r_x^2+\sum_{\{x,y\}}K_{xy}r_xr_y}dr
\]
satisfies, uniformly in containing volume and all signed coefficients in this class,
\[
 E(r_xr_y)=1+
     \frac{1-d_x-d_y+s_x+s_y}{2t}+O(t^{-2}),
 \qquad x\ne y,\quad s_x=\sum_yK_{xy}.
\]
Its explicit primitive is
\[
 \mathcal A(K,d)=\tfrac14\sum_x[s_x^2+(1-2d_x)s_x].
\]
Changing only a set of edges gives the partition-ratio remainder
\[
 \left|\Delta\log Z-\sum_e\Delta K_e-t^{-1}\Delta\mathcal A\right|
 \le Ct^{-2}\sum_e|\Delta K_e|.
\]
The key distinction from fixed-box GC41 is that the right side pays for **changed edges**. It is not a global log-partition expansion with an unproved volume-uniform remainder.

For the sign law, this yields:

- O(t^{-2}) single-spin log-odds error uniformly in every full exterior sign pattern.
- O(|Λ|t^{-2}) conditional TV error against the explicit first-order range-two effective Ising law, for every containing graph and every exterior pattern.
- For the actual original critical family and the corrected PT family, the improved finite-cylinder endpoint
  \[
   \|P_{t,H}|_K-\mu_{\beta_c}^{\rm f}|_K\|_{\rm TV}
   \le C_{\beta_c}|\Lambda_R|/t
      +\sum_{x\in K}\langle\sigma_x\rangle_{\Lambda_R}^+,
  \]
  with \(K\subset\Lambda_R\), \(H\supset\Lambda_{R+1}\), \(t\ge1\).

The full original-state endpoint proof uses exact original finite kernels and the already approved critical boundary estimate. It assumes no uniqueness of an effective model or a shifted-temperature state.

## 3. Proof steps needing close review

The mode-centered one-site moment recursion is elementary: \(V''\ge q\), \(V'(r_0)=0\), and integration by parts with \((r-r_0)^{2k-1}\) give Gaussian moment bounds about the mode, uniformly in the possibly large signed field. The mode shift from one is at most \(|d-h|/q\). Solving a finite maximum-moment inequality uses the exact large-pinning gap \(B/q_{\min}<1\), with no containing-volume factor.

The sharpened t^{-2} error uses more than these rough radius errors. RE7 gives the conditional mean error in L² as O(t^{-1}). The three exact polynomial identities in RE9, with tests r, r(r−1), and r(r−1)², imply successively the signed third moment O(t^{-2}), the second moment (2t)^{-1}+O(t^{-2}), and the stated first moment coefficient. The distinct-site product uses the q^{-1}-Lipschitz conditional mean centered at the deterministic row sum s_x; its fluctuation is O(t^{-3/2}) in L² and multiplies an O(t^{-1/2}) radius fluctuation. This removes a would-be unknown O(t^{-1}) cross term.

RE12 interpolates **signed** K while holding d fixed. This includes PT: its covariance-derived d is fixed for the original containing graph when signs are changed; it is not recomputed from each signed interpolation. The sign law has positive weight on every finite spin pattern, so all conditional log-odds are well defined. The conditional-TV proof uses oscillation of the log density ratio, with its explicit |Λ| cost.

For the corrected PT endpoint, only the already established containing-set-uniform bound on G_H(x,x) is used. Neither the intermediate path's thermodynamic consistency nor a critical positive-time state is assumed.

## 4. Exact local obstruction and original-state insertion

For distance-two x,z with c_H(x,z) common neighbors, the first effective pair coefficient is β_c² c_H(x,z)/(2t). Hence the difference of one-site log-odds at x between two environments differing only at z is
\[
 2\beta_c^2c_H(x,z)/t+O(t^{-2}).
\]
It persists under all deterministic bounded diagonal choices and order-t^{-1} nearest-neighbor coupling changes. Every nearest-neighbor conditional law assigns the same probability in the two environments. This proves a positive t^{-1} lower bound on the best uniform local nearest-neighbor approximation. The claim concerns conditioned kernels; no unconditional cylinder-marginal lower bound is asserted.

For the original diagonal 6β_c, the complete first correction is exactly
\[
 A=-9\beta_c^2|H|+\tfrac12\mathcal E_{\beta_c,H}
       +\tfrac{\beta_c^2}{4}\|L_H\sigma\|_2^2,
 \qquad L_H=6I-A_H.
\]
The retained diagonal six is essential at boundary sites. RE28 gives the weighted full-lattice version. No claim that its lattice-Laplacian-square part is irrelevant is made; the new conditional contrast is a direct obstruction to eliminating the complete correction by temperature adjustment.

RE29–RE33 define an actual finite-support radial softening of μ_{β_c}^f, with radii fixed to one outside a finite S. For positive weights λ supported on S, its exact first derivative on any integrable F is Cov_μ(F,A_λ). This follows from a fixed-dimensional Laplace expansion over S and a uniformly bounded finite-cylinder remainder; it is deliberately not claimed uniform as S grows. The source fourth-deficit derivative includes both the fourth-moment covariance and the variance-normalization term, with no asserted sign.

## 5. New exact check: one author run

The new checker ran **once**, successfully, using:

```text
uv run --no-project --python "$CODEX_PRIMARY_RUNTIME_PYTHON" python check/radial_endpoint.py
```

It uses only standard-library exact fractions and a small polynomial ring. The saved PASS covers:

- 6 integration-by-parts polynomial identities.
- 410 distinct spin patterns on an isolated vertex, a three-site path, a square, a six-leaf star, and a 2×2×2 cube.
- 11,760 exact derivatives of the changed-edge primitive.
- 2,460 weighted lattice-Laplacian identities, including signed weights and boundary vertices retaining diagonal six.
- 3,774 distance-two conditioning/retuning contrasts across 30 distinct pairs, with heterogeneous diagonal shifts and signed nearest-neighbor first-order retuning.

The rational β samples 1/5, 2/9, and 3/7 are arbitrary finite coefficient checks, not estimates of β_c. The checker does not numerically approximate any radial integral or validate a thermodynamic theorem. Its code and saved output should be read statically during review; no rerun is needed without a concrete defect.

## 6. Source and dependency identities

The complete repository AGENTS.md and own ENTRY.md, input/problem.md, and input/README.md were read. AGENTS2 was not read. The problem's state, all-real mesh quantifier, fixed exponent/normalization, all Schwartz mixed moments, non-Gaussianity, OS/clustering, separated smoothness, and full Möbius domain remain unchanged.

| Actual dependency read | Bytes | SHA256 | Scope used |
|---|---:|---|---|
| work/gaussian-cluster.md | 47,436 | 43dc04db079e75efec5b650263ba970f3f70178b025bfbf1ab06766f58e8e846 | GC23–GC44 completely; radial family, existing coefficient, local endpoint and failure limits |
| msg/gaussian-cluster-review.md | 39,494 | 6548f0a203859ecee3f35663d2392923e6118c0f578dc1ca09cc8ad6b6290683 | Complete review read |
| work/pinning-tangent.md | 14,055 | dae4248120f2ef5bbc0553c2fb57427dcc4308c39c03e2d694222116e617ce0d | Complete proof read; corrected diagonal and uniform bounds used |
| msg/pinning-tangent-review.md | 17,511 | f185df11b33dd7b073313d6883d4d3bb49146f6f325da95b1b3a899581650354 | Complete review read, including its generic nonmonotonicity failure |
| work/information-flow.md | 12,473 | 6297624f8f8a45a6cef0ebcf642ee2eb132f8da2e3ed48fae54f75de584361ae | Opening through full IF1–IF3 argument; only critical plus-boundary continuity adopted |

Fresh primary retrieval: Aizenman–Duminil-Copin–Sidoravicius, *Random Currents and Continuity of Ising Model's Spontaneous Magnetization*, arXiv:1311.1937v3, https://arxiv.org/pdf/1311.1937v3 . The retrieved PDF identifies v3, 29 June 2014. The opening through the definitions C1–C4, Theorem 1.2 and Corollaries 1.4–1.5 was read (session ref turn216view0). This is a fresh model/statement check of the inherited critical-continuity input, not a new full proof reread. No shifted-temperature uniqueness, quantitative rate, or separate high-temperature theorem is imported. Root must open the source independently before using this session's web citation.

No technical theorem from another unit is newly adopted. No Brascamp–Lieb, Dobrushin or global cluster-expansion result is invoked: the new analytic estimates are derived in the manuscript. An attempted lookup of a nonexistent msg/information-flow-review.md returned a local missing-file result and supplied no premise; the actual complete GC/PT reviews already identify their IF3 dependency.

## 7. Retained failure records and next work

The initially plausible O(t^{-3/2}) local remainder could be sharpened after identifying the signed third-moment and conditional-mean cancellations. It was an intermediate bound, not an invalidated theorem. A crude Cauchy–Schwarz estimate alone would lose the range-two coefficient, so it is not a replacement for RE8–RE10.

The following shortcuts remain rejected or unproved:

- Fixed-volume Laplace expansion does not itself supply a containing-volume-uniform local error. RE12 supplies the missing local argument.
- Temperature and bounded diagonal tuning alone cannot eliminate all first-order microscopic response, by RE25–RE26.
- A lattice-Laplacian-square expression is not a proof of critical irrelevance or a Ward identity.
- The effective interaction's ferromagnetic sign gives no identified critical surface or justified whole-path response integral.
- The improved |Λ|/t endpoint still carries the critical boundary sum and growing-source moment costs.

The most concrete new continuation is to estimate the signed original-state insertion RE33 at growing source scales, possibly after separating the temperature component in RE28, or to construct a controlled critical adjustment of the explicit range-two interaction. Neither is proved here. The original full theorem remains open.
