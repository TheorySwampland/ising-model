# Research status

Updated 2026-10-04. The [fixed target](../input/problem.md) remains unresolved: critical non-Gaussianity, pure-power normalization, full spin-field limit uniqueness and special conformal covariance have not been established. The current batch strengthens finite response certificates and tests a missing premise; it supplies no critical lower bound.

## Current finite response and square budget

The [finite-response theorem](../work/finite-bond-resummation.md) fixes a nonnegative source on a finite free zero-field ferromagnetic graph. With V=E M^2, D4=3V^2-E M^4, F_i=E M sigma_i and Q_e=Cov(M^2,sigma_i sigma_j), lowering only K_e by 0<=a_e<=K_e gives the exact loss

\[
 L_e(a_e)=\frac{\tanh a_e}{1-\tanh a_e G_{ij}}Q_e.
\]

For uniformly bounded K, a_e Q_e<=L_e<=a_e Q_e/(1-tanh K_max). These are finite changes with source coefficients fixed, not derivatives of a renormalized source. Conditional laws given the single edge spin product are constant along its coupling family, so D4 as a function of its changing variance is a parabola of second derivative six. The attributed CJN raw monotonicity yields

\[
 D_{4,+}-D_{4,-}\ge3(V_+-V_-)^2,
 \qquad3\sum_j(V_{j-1}-V_j)^2\le D_{4,0}-D_{4,m}.
\]

The square sum concerns successive one-edge changes with the same vertices and source; it is not a bound on the unsquared sum or a normalized-defect monotonicity statement. Zero responses are handled without division.

Mixed-derivative rectangle integration compares a simultaneous weakening with the sum of its original one-edge finite losses. After original source-current averaging, the improved complete-probability bound is

\[
 D_4\ge2\sum_iw_i^2F_i^2+2p\mathcal E_{fin}-16p^2 k^2BA,
 \qquad0\le p\le1,
\]

where Efin=sum_(e=ij) max(F_i^2,F_j^2)L_e, B=||(G_ij^2)_D||, A=sum_D F_i^4 and k=max_i sum_(e incident i)a_e. D contains all selected endpoints; sources outside D are retained. The finer inhomogeneous selector certificate stays multi-affine and permits nondecreasing endpoint rounding. It is pointwise stronger than the restored first-response certificate at the same selector profile. The coefficient 16 is not claimed optimal.

For an interior optimizer, D4/V^2>=Dsite/V^2+gamma_fin^2 Rsrc/16, with gamma_fin=Efin/(kA), Rsrc=A/(BV^2). Finite response is bounded-factor comparable to the old gamma at bounded physical couplings. Hence resummation improves the certificate but does NOT prove its critical efficiency premise.

## An all-bond diffuse-source guard

The [branching example](../work/branching-source-response-guard.md) is a full binary tree of depth L, with maximum degree three, fixed tanh K=9/10 and equal weights (2t)^(-L) on its 2^L leaves. Its variance tends to 81/62. Select EVERY original edge with the same fixed amplitude and observe all vertices. An exact innovation factorization bounds the actual overlap operator and proves

\[
 B_L\to\infty,\qquad\liminf R_L>4489/192200>1/50,
 \qquad\gamma_L=O((2t^4)^{-L})\to0.
\]

The finite-response efficiency also vanishes, by a fixed factor comparison. Meanwhile delta_L tends to 112437/148708>3/4, so the martingale source limit is non-Gaussian. No degree or coupling grows with L, and individual source weights vanish. This refutes a general inference from diffuse source, bounded degree/coupling and nondegenerate Rsrc to positive efficiency, even for the full edge profile.

A supplementary bottom-edge profile has exact ratio limit 1561/1922>4/5 and vanishing efficiency of order (2t^2)^(-L). Its two-level Perron quotient is checked without numerical eigenvalues. The maximum of parent and leaf potentials is retained at shallow depths.

These are exponential-growth trees with leaf sources, NOT the nearest-neighbor cubic critical model and not fixed smooth macroscopic probes there. The example does not refute a critical energy-response bound, the existence of the CFT limit, or every possible optimized edge profile. It shows why actual lattice/source information remains essential.

## Restoration and preserved parallel work

The previous local sparse-bond commit `0ad6d0b140a112a181f9357a16dd43853c3fb47d` is restored as `6a3203a7afaa56fc3af632d420f1b4205f2f9fb8` above concurrent main `13fb0448ffbdd40e7627c33f506bc4b407d79aae`. All eight original file hashes match and the original checker reproduced its report. See the [restoration mapping](../input/restored-sparse-bonds-2026-10-04.json). This supersedes its historical unpushed wording; no explicit cache-deletion action is claimed.

The restored [sparse theorem](../work/sparse-bond-response.md) attributes the dilution strategy to Liu--Panis--Slade Appendix B and the derivative improvement to CJN. The [harmonic audit](../work/harmonic-cut-finite-order-audit.md) distinguishes captured mass from a rearranged lower bound and does not negate optimized cuts.

The concurrent [parity-core theorem](../work/parity-core-source-comparison.md) remains 2delta/3<=theta_odd<=delta under the complete same-source four-label average. The [minimum-cut theorem](../work/optimal-cut-allocation.md) optimizes every finite-order normalized bond-allocation truncation and strengthens the physical comparator to 3c_m/(1+3c_m). Conditional BK powers must still be averaged before using them; a global-power substitution is false. No positive critical odd-union or finite-cut contact bound is added by the present batch. Full prior details and verification records remain in the [parity-core ledger](../work/parity-core-cut-ledger.md).

## Older routes and missing estimates

[Raw Ursell domain control](../work/ursell-monotonicity-domain-control.md), [many source deletions](../work/many-source-deletions.md), and [sequential occupation/contact](../work/sequential-occupation-and-contact.md) retain their precise finite and conditional statements. [Gaussian-candidate occupation resolvents](../work/source-occupation-resolvent.md), [product transport](../work/overlap-product-deletion-transport.md), [charge traces](../work/annealed-current-charge-trace.md), [deleted boundary layers](../work/deleted-charge-trace-boundary-layer.md) and [boundary screening](../work/boundary-prediction-and-screening.md) still do not identify an absorbing random-domain limit or a positive average absorption fraction. Gaussian candidates are hypotheses.

[Selected scales](../work/selected-bubble-source-scales.md) require their strict growth conditions; [operator tangents](../work/overlap-operator-tangent.md) additionally need separated covariance convergence. Infinite-state window marginals are not finite free boxes of that same size. The channel/posterior routes and earlier history remain available via the [research ledger](../work/research-ledger.md).

The immediate energy task is a genuinely cubic-lattice lower bound on gamma, or a different finite-response normalization. The odd-core/contact and physical boundary-absorption alternatives remain parallel, unproved routes. Pure-power normalization, full-limit uniqueness and special conformal covariance are independent outstanding obligations.

## Verification

The [new checker](../checks/check_finite_bond_resummation.py) uses ten models, independent spin reweighting and untruncated current sums, all weakening subsets, forward/reverse square budgets and separate conditional tree histograms. See the exact [report](finite-bond-resummation-checks.json), [source record](../input/sources/finite-bond-resummation.json), [self-review](../work/review-finite-bond-resummation.md) and [ledger](../work/finite-bond-ledger.md).

All acceptance arithmetic is integer/Fraction. Actual endpoint changes are rational in tanh amplitudes; irrational amplitudes are upper-bounded only in negative penalties, never replaced in a claimed identity. The new report and restored old report are locally reproduced and byte-compared. Continuous/all-size claims rest on the written derivations and explicit inputs, not finite tests. Other historical suites are not retrospectively certified. No independent-agent, proof-assistant or literature-wide novelty claim is made. All writes remain within this continuation unit.
