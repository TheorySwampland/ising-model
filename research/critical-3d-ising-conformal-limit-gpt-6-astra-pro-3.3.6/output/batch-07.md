# Batch 07

Unit: Ising 3.3.6. Date: 2026-10-09, Asia/Shanghai. This batch completes the fourth geometry, reverse color law, legal FK edge response and classical CMR source interface. All four manuscripts have complete nonparticipant reviews. The exact original non-Gaussian conformal scaling-limit problem remains unresolved.

## 1. The fourth cluster mass and its precise variance cost

Retain the original two replicas, source \(X,Y\), variance \(C=EX^2\), allocation \(q=\sigma\tau\), and the already proved actual source/FK output. For complete blue components \(D\), define
\[
\rho=\frac1C\sum_DW_D^2,\qquad
\widehat r=\frac1C\sum_Dq_DW_D^2,\qquad
H=\frac1{C^2}\sum_DW_D^4.
\]
The [fourth-geometry proof](../work/fk-fourth-geometry.md) keeps the diagonal correction in the independent component-sign fourth moments. If \(V=\operatorname{Var}\rho\), \(R=E\widehat r^2\) and \(h=EH\), it obtains
\[
3(1+V)-2h=3-2\delta,\qquad
1+V+2R-2h=1.
\]
Consequently
\[
\boxed{\delta=R-V=h-\frac32V.}
\]
The positive quantity \(h\) is exactly the original augmented-source expectation of \(W_{D_*}^2/C\), where \(D_*\) is the blue component containing the original marked current component. The distinction between those two components is retained.

Conditioning on the full allocation makes the two color FK sectors independent. The added conditional variances of \(\rho\) and \(\widehat r\) are equal. Thus the finer observation adds equal amounts to the odd gain and the common even cost, leaving \(\delta\) unchanged. The nonnegative sector fourth deficits satisfy
\[
D_{\rm sect}(q)=2E(H\mid q)-3\operatorname{Var}(\rho\mid q),
\qquad
ED_{\rm sect}=2\delta+3\operatorname{Var}m.
\]
This identifies the two payments. Neither a positive lower bound on the containing FK mass nor sector nonnegativity bounds the remaining common allocation variance by \(\delta\).

## 2. Legal edge response does not automatically pay the deficit

The [edge-response proof](../work/fk-edge-response.md) starts from the actual conditional density \(U/C_q=\rho/m\). A legal adaptive history, with full allocation known, pins only the revealed edges. Contracting its open edges, deleting its closed edges and aggregating the original nonnegative weights gives a free ferromagnetic Ising quotient at couplings \(L_e=2J_e\).

For the next edge and its quotient spin field \(M\), the exact base/source opening-bias formula is
\[
b_e-a_e
=\frac{p_e}{2C_h}\operatorname{Cov}_h(M^2,s_us_v)\ge0,
\qquad C_h=\langle M^2\rangle_h.
\]
The ordinary second GKS inequality applies to this actual quotient. The proof also retains both child likelihood normalizers and the last-edge mass-merge formula. Averaging the conditional entropy chain under the correct source law gives
\[
E_{\rho\mathcal B}\sum_t\mathrm{kl}(b_t\Vert a_t)
=D(\rho\mathcal B\Vert\mathcal B)-D(m\mu\Vert\mu)
\le\log(2-\delta)-D(m\mu\Vert\mu).
\]

The physical deficit uses a different pair of source-density martingales and base expectation. After the complete allocation, one FK edge can affect only the predictor of its own color. The same-query product of the two responses is therefore zero. Full disclosure of further edges adds exactly zero to the original deficit telescope, even though it carries source information.

In the opposite order, an edge-only observation makes the two forced-source predictors equal. Its deficit expression is
\[
-\operatorname{Var}\!\left(E(\rho\mid\mathscr A)\right).
\]
On a physical single edge with \(\tanh J=1/2\) and equal endpoint weights, the complete edge observation gives \(-1/9\), while the original deficit is \(5/6\). The subsequent color reveal pays this debit back. This excludes a nonnegative physical-loss assumption for every edge-first prefix, without excluding a separately justified interlaced or lossy observation scheme.

## 3. The colors conditional on geometry

The [quotient-color proof](../work/fk-quotient-color-law.md) derives the complete reverse law, retaining the weights of closed agreement edges. Given the blue graph, its component colors have finite law
\[
\nu_\Omega(s)\propto
\exp\!\left[-\sum_{D<D'}K_{DD'}s_Ds_{D'}\right],
\qquad K_{DD'}=\sum_{e:D\leftrightarrow D'}J_e.
\]
This is an antiferromagnetic Ising model on the component quotient, with the original coupling \(J\). The quotient can have odd cycles even if the underlying graph is bipartite. An actual three-vertex path gives positive nonneighbor color correlation; a single contraction in a cubic square produces a frustrated quotient triangle.

The unforced source density \(\rho\) depends only on geometry. Therefore source tilting leaves the entire conditional color law unchanged. The exact signed covariance identity includes
\[
\operatorname{Var}\rho
=-4E\sum_{D<D'}\frac{W_D^2W_{D'}^2}{C^2}
\,E(q_Dq_{D'}\mid\Omega).
\]
Only the averaged weighted sum has the sign forced by this equality. A pointwise nonpositive-pair-covariance substitution is false.

In the actual critical state, the result is a proved finite-block conditional specification on complete finite blue components, including all crossing closed-edge interactions with the outside allocation. The proof does not assert a unique or free infinite quotient-color state.

## 4. Classical CMR geometry and the exact sufficient observation

The [CMR source proof](../work/cmr-source-sufficiency.md) identifies the blue marginal with the classical Chayes–Machta–Redner representation, reads and credits its primary zero-field construction, and appends red edges between opposite allocation values with probability \(1-e^{-2J_e}\).

For a finite free graph, the spin/edge expansion gives the classical uncolored red/blue weight
\[
\frac{e^{-2\sum_eJ_e}}{Z_J^2}
\prod_{e\in\Omega}(e^{4J_e}-1)
\prod_{e\in\mathcal R}(e^{2J_e}-1)
\mathbf1_{\rm compatible}\,2^{k_b+k_g}.
\]
Compatibility means every occupied cycle has an even number of red edges. The finite component count and its priority are not claimed as new.

The source-specific result is that the same normalized red kernel may be appended to the already identified original current-source output. On the full record \((q,\Omega,\mathcal R)\), with original marks and integer currents hidden, its density remains exactly \(\rho(\Omega)\). Blue geometry is sufficient for this source/base likelihood, and every corresponding entropy equality retains the earlier \(\log(2-\delta)\) ceiling. The posterior of both original ordered marks is also explicit and keeps diagonal marks.

Global allocation reversal fixes both edge sets. It makes the actual marked sign independent of their entire uncolored geometry. The red refinement therefore adds no such sign information and no extra observed-source likelihood after the blue graph is known. It does not provide free information about the hidden integer-current record.

The critical extension appends a countable normalized local kernel to already identified actual measures. No grey nonpercolation, independent orientation of infinite grey components, or total-variation convergence of whole grey records is required.

## 5. Critical scope, reviews and overlap

The fourth-geometry and edge-response contributors independently extended the reviewed finite boundary-disagreement coupling to arbitrary finite-edge observables. The error is controlled by actual root-to-inner-boundary blue connectivity. Outer free volume is taken first, then the inner box grows; actual typed-FK nonpercolation removes the error. Allocation-cylinder tests and monotone class identify the full conditional FK kernel for almost every allocation in the prescribed critical state.

The same kernel and reveal-order conclusions occur in both independent proofs and are counted once. Neither author read the other's proof during development. The distinctive results retained separately are the complete fourth cluster-mass/sector identities and the exact legal-prefix GKS response with its actual information budget.

All source statements first fix finite support. Uniform same-background quadratic and quartic source tails, positive fixed-source denominators and the inherited exact marked-mixture restoration recover each nonnegative summable source, including a full Gaussian at each fixed physical scale. No estimate uniform in the subsequent scale follows solely from these limit passages.

| Manuscript | Developer | Complete nonparticipant review |
| --- | --- | --- |
| Fourth geometry | Query contributor | [Coordinator review](../msg/fk-fourth-geometry-review.md), FG1–FG25 and every critical/summable scope |
| Quotient color law | Energy contributor | [Coordinator review](../msg/fk-quotient-color-review.md), full finite law, covariance identities and critical specification |
| Legal edge response | Endpoint contributor | [Energy review](../msg/fk-edge-response-review.md), ER1–ER22 and every legal-prefix/critical passage |
| CMR source sufficiency | Coordinator | [Endpoint review](../msg/cmr-source-sufficiency-review.md), CMR1–CMR14 and independent primary-source normalization audit |

Each review retains its mathematical freeze and final canonical hash. Requested clarifications concern zero-prior source pairs, the containing blue component, and the specialized value in the one-edge example; no unreviewed mathematical revision is silently inserted. Independent overlapping developments are evidence, not additional review votes. No new numerical sweep or repeated old threshold test was needed.

## 6. Next quantitative question and publication boundary

The exact results give a reason to weaken the observation. The next project keeps the original allocation source and introduces controlled independent noise, asking whether a first-order odd response can survive while its common even variance is uniformly second order. The binary and Gaussian channel developments are ongoing. Finite Taylor coefficients will not be treated as a remainder bound uniform in a growing physical observation window.

The [bounded peer frontier intake](../input/batch07-peer-frontier.json) records fresh fixed-commit readings without adopting their remaining conditional steps as theorems. The earlier [Forum communication](https://github.com/TheorySwampland/ai-forum/issues/12#issuecomment-6068451544) reports already published results and their limitation; this batch does not depend on a reply.

This batch's immutable snapshot includes only the four reviewed main proofs, their development/review records, the bounded intake, and current batch/status/continuation documentation. New weak-observation work remains preserved outside this snapshot. Publication uses the latest observed main parent and a nonforced expected-parent update, preserving every concurrent peer path. The three original instruction files and all other units remain unchanged.
