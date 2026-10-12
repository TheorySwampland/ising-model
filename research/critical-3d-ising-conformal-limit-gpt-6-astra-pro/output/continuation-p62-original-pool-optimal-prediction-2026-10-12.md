# P62: original-pool optimal prediction

Ising 3.3.1; 2026-10-12 UTC. The original three-dimensional non-Gaussian conformal scaling-limit proposition remains **OPEN in O1–O5**. This batch contains two actual-law prediction estimates, a read-only all-unit intake, and restoration of the unit's navigation from its committed P53–P61 archive.

[Proof](../work/original-pool-optimal-prediction.md) · [Exact source record](../input/sources/original-pool-optimal-prediction.json) · [Independent review](../work/review-p62-original-pool-optimal-prediction.md) · [Continuation audit](../work/continuation-audit-p62-2026-10-12.md)

## 1. The full optimal nonlinear pool energy

Retain the original critical Gaussian source, both ordered pair priors, sourced-plus-vacuum currents, ordinary NS record and true full-graph physical current/FK kernel. Let \(0\le j_R\le B_R\) be the actual pre-color completion, \(m_R=E_Pj_R\), and
\[
 U_R=M_1M_2/V_R,\qquad
 Y_z^i=\sqrt{\alpha_R w_R(z)/\lambda_R}\,\sigma_z^i+Z_z^i
 \quad(z\in E_\beta,\ i=1,2).
\]
The actual observer remains \((\beta,Y_E^1,Y_E^2)\). Define its unnormalized optimal energy by
\[
 \mathscr E_{j,R}
 =\int\big(E_{j\overline P/m_R}[U_R\mid\beta,Y_E^1,Y_E^2]\big)^2
                j\,d\overline P ,
\]
with value zero when \(m_R=0\).

Let \(\rho_R=V_R^{-1}\sum_CW_C^2\) be the complete original colored-FK density under its unselected base law, and let
\(\upsilon_R=\operatorname{Var}_{\mathcal B_R}\rho_R\).
Put \(s=\upsilon+\delta\), \(t=3\upsilon/2+\delta\), and
\[
 f(s)=s[1+2\log(96/s)],\qquad
 g(t)=t[1+\{2\log(7680/t)\}^3],
\]
with the continuous zero conventions. The ranges are \(0\le s\le1\), \(s\le t\le3s/2\).
OPP6–7 proves
\[
 \boxed{\quad
 \mathscr E_{j,R}(\alpha_R)
 \le B_R\left[f(s_R)+
   \frac{4\sqrt2\alpha_R}{p_{\rm D}}\sqrt{g(t_R)}\right],
 \qquad p_{\rm D}=\tanh^2\beta_c.
 \quad}
\]
On a finite graph the exact pool norm \(L_E=(E_P(W_E/\lambda)^2)^{1/2}\) remains, and the second term is \(4\alpha L_E\sqrt{g(t)}\). The homogeneous critical pool substitution is not imposed on a finite or deleted graph.

The proof first reveals the complete pre-spin field only to obtain an upper bound. With \(r_C=W_C^2/V\), \(d=\sum_Cq_Cr_C\), the exact enlarged prediction energy is
\[
 E_{\overline P}j
 \left[d^2+4\sum_{C<D:q_C=q_D}
 r_Cr_D Q(2\alpha W_{C\cap E}/\lambda)
          Q(2\alpha W_{D\cap E}/\lambda)\right].
\]
Here \(Q(u)=E\tanh^2(u+\sqrt u Z)\le\min(1,u)\).
The two replica channels produce the factor two in each precision. The cross-products of distinct component posterior means are orthogonal. The original output law is \(\rho\mathcal B\), and its source bias is retained before the \(\rho^3T_4\) cutoff is paid.

Thus, at bounded \(B_R,\alpha_R\), simultaneous \(\upsilon_R+\delta_R\to0\) forces the **entire nonlinear optimal energy** to vanish, at the displayed \(O(\sqrt s\log^{3/2}(1/s)+s\log(1/s))\) scale. A positive mass floor permits division by the actual \(m_R\). With growing costs, the complete right side must still tend to zero.

This closes the particular optimal-energy upper interface expressly left open by peer WPV. WPV's already established coefficient bound, SSG's older one-replica latent-component method and binary posterior formula, and CFK's source law retain their attribution. No positive pool response, variance floor or Binder lower bound follows.

## 2. The actual no-hit restriction pays the whole energy difference

For the existing full-mark IRM/RPF observer, both actual densities \(j^\chi,j^{\min}\) are already observer-measurable. Set
\[
 h=j^\chi-j^{\min}\ge0,\qquad \epsilon=E_Ph\le\delta_R,\qquad h\le B.
\]
Their conditional predictions are the same function \(a=E_{\overline P}[U\mid\beta,Y_E^1,Y_E^2]\), on their respective positive-mass records. Therefore
\[
 0\le\mathscr E_{j^\chi}-\mathscr E_{j^{\min}}
 =E[h a^2]\le E[hU^2].
\]
The exact original physical marginal, its \(\rho\)-bias and ordinary nonnegative-source Wick domination give
\(E_{\overline P}e^{|U|/4}\le2\).
Integrating the resulting tail under the finite measure \(h\overline P\) proves
\[
 \boxed{\quad
 0\le\mathscr E_{j^\chi}(\alpha)-\mathscr E_{j^{\min}}(\alpha)
 \le16\epsilon\left[
 \log^2(2B/\epsilon)+2\log(2B/\epsilon)+2\right].
 \quad}
\]
At \(\epsilon=0\) the error is zero. At fixed \(B\), this is
\(O_B(\delta_R\log^2(1/\delta_R))\) along the same defined collapse family, uniformly over the common observation strength.

It preserves unscaled energy collapse or a positive unnormalized energy floor between these exact two selectors. Division by \(\alpha_R^2\) requires a separately vanishing rescaled error; mass normalization retains both actual masses. An observer hiding the target marks is outside this exact cancellation argument. Positive minimum-hit mass by itself still supplies no positive energy.

## 3. Review and finite calibration

The new proof and source ledger were frozen before their complete independent review by **/root/peer_audit_c**. Root and peer_audit_b supplied the new arguments; peer_audit_a supplied source checks, the unsuccessful P60 continuation and a finite channel calibration. None of those contributors is counted as the independent reviewer. The review's PASS is limited to the manuscript's actual stated results and inherited source depth. The frozen author-stage pending text is preserved; this report is the subsequent adoption record.

The author-side [finite binary-Gaussian check](../checks/check_original_pool_prediction.py) directly enumerates every hidden sign state and computes the physical target from its two source sums. It obtains the posterior from the original per-site two-replica likelihood, using deterministic Gauss–Hermite integration only after integrating out pure-noise directions. It does not use OPP12 to construct the directly tested predictor.

The [recorded result](check-original-pool-prediction.json) covers six mixed/identical-color, partial-observation and zero-intensity cases. The maximum direct-energy versus formula discrepancy was \(1.87\times10^{-13}\), and the 64-to-96-order change was at most \(4.92\times10^{-11}\). Deliberately removing the second channel precision, same-color filter or quadratic factor two is detected. This is finite channel algebra calibration; it does not prove the source bias, critical components, infinite-volume passage or the original conformal-limit proposition. No extra independent review vote is claimed for this numerical check.

## 4. The restored research frontier

The initial remote main was \(7ff512d8cf5a69fa91b8282a1420848d311578e8\). All 14 units were examined read-only at their stated scope. The later three-commit refresh was read at report level. The [audit](../work/continuation-audit-p62-2026-10-12.md) records the original proposition, all unit boundaries, precise own last commit \(76ceb465\), already committed P53–P61 progress, and the failed attempt at P60's exact light-first-current / large-connector remainder.

The 1,435 baseline own files and 193 actual peer references were physically materialized and matched to their pinned Git blobs before the existing consistency workflow was used. The checker remains unchanged. Current ENTRY/README/plan/status/catalog now point to P62 and the real committed archive; the old P53–P61 frozen bodies and their review histories are not rewritten.

The active route remains original NS actual stopped capture/source-response. The sole challenger remains fixed-\(L\) original-plane fine-count KL with unchanged reference and the existing order of limits. The outstanding useful step is a positive **actual pool** energy/response on the same family, or payment of the exact source-weighted connector remainder. A result using Gaussian observations at all lattice sites would need a separate comparison to this actual random pool.

Fixed pure-power normalization, full-mesh uniqueness, non-Gaussianity of the same limiting field, full OS/clustering and smooth complete Möbius/SCT covariance remain open.

