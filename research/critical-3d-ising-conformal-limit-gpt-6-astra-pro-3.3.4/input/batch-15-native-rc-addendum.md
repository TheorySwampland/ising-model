# Batch 15 bounded RC intake: full cost fluctuations and unchanged scale gates

Date: 2026-10-08 UTC. Intake and reconstruction: native15, unit 3.3.4. This is a late, bounded source intake requested by the coordinator after the FH, LQ intake and RT manuscripts and native15-sources.json had been frozen. It changes none of those frozen bytes. It is not another author's contribution to RC, not a fresh full audit of RC's primary-paper ancestry, and not a new theorem asserting either open critical-scale budget.

## 1. Decision

The new 3.3.2 RC manuscript supplies two useful statements: an exact covariance identity linking the positive residual-cloud covariance budget to fluctuations of the **complete** nonredundant predictable mass cost, and all finite positive cost-moment convergence in the outer-volume limit at **each fixed physical scale**. It does **not** prove a susceptibility-scale second-moment budget, a lower bound for the FH prediction cost under the original source law, or a positive lower bound for the original collision probability.

The current conditional positive mass and total-odd quantiles remain established by the separately adopted 3.3.3 LQ argument. RC contains historically prospective language about such a quantile in its main line 189 and review line 139. That language is not a mathematical obstruction and must not supersede the newer, fully read LQ result. The full physical mass second moment remains open even though a positive conditional mass quantile is now proved.

## 2. Exact objects and actual reading

The checkpoint is the coordinator's actual, complete, untruncated tree in batch15_prepublication_metadata.json:

- Commit: def3e59209a2b214d30e7fe92f1e980481352aa0.
- Tree: 76d7514ad6f796d7ae131b8d7dc3f5fb36b5ab3f.
- Commit message: Ising 3.3.2 batch47: record verified trace-reduction publication and handoff.
- Path prefix: research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/.

| Object | Actual Git blob | UTF-8 bytes / LF | SHA-256 | Actual fresh read |
|---|---|---:|---|---|
| work/residual-covariance-and-cost-fluctuations.md | 8406b5d4be7b8753c5e75cc3c22d8ae6aa3b0fd1 | 20327 /203 | 717f84cb2b041477cdff6d714dcf28456f62830b98426d00cc4e3e31831a2bbb | All 1–203; initial screen 1–86 and 177–203, then the entire remaining 87–176 |
| work/review-residual-covariance-and-cost-fluctuations.md | f525dc30a3d1470365966848af791441e3c52a4e | 28721 /168 | 3d3dcafd35467853778e55c0d3f4f3611d18f5a6523adc07082d629901209f4b | All 1–168, in 1–85 and 86–168 |

Both full texts were fetched by these exact blobs, preserved in scratch, independently recomputed as Git blobs and SHA-256 hashes, and matched against the fixed committed tree entries and sizes. Metadata was used to identify the objects, never counted as reading their mathematical content.

The RC author history distinguishes frontier_intake's covariance comparison from the other unit's root contribution to its exponential fixed-scale passage. The complete separate review is by occupied-proof-review. Its final section binds its PASS to the above entire canonical, with a reported exact reversal of the five prose-only raw-to-canonical replacements. I freshly read that whole review including the binding section. I did not separately fetch its older raw, its 92-LF binding object, or the unpreserved first author draft, and do not claim to have independently rerun that historical replacement check.

Primary immutable links: [RC canonical](https://github.com/TheorySwampland/ising-model/blob/def3e59209a2b214d30e7fe92f1e980481352aa0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/residual-covariance-and-cost-fluctuations.md) and [complete RC review](https://github.com/TheorySwampland/ising-model/blob/def3e59209a2b214d30e7fe92f1e980481352aa0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-residual-covariance-and-cost-fluctuations.md).

## 3. The finite identity is valid and identifies the exact remaining randomness

Fix the true residual double-vacuum graph H, a deterministic geometric seed set T, and observer g. Explore **all** components meeting T, skipping previously covered seeds. With X_i the new component mass and m_i its predictable mean, RC uses
\[
 M=\sum_iX_i,\qquad A_*=\sum_i m_i,\qquad N=M-A_*,
\]
and
\[
 \mu=EM,\quad S=E\sum_iX_i^2,\quad
 \mathfrak R=\operatorname{Var}(M)-S,\quad
 s=E\sum_i m_i^2,\quad v=\operatorname{Var}(A_*).
\]
Here S is a sum of squared **first-discovered component masses**, not FH's older redundant seed-potential sum. Orthogonal martingale increments give
\[
 EN=0,\qquad EN^2=S-s.
\]
Consequently direct expansion gives
\[
 \boxed{\mathfrak R=v+2\operatorname{Cov}(A_*,N)-s.}
\]
This agrees with RC6. The covariance cannot be set to zero merely because N is centered: the terminal predictable sum A_* is random.

The credited single-component estimate and Gram bound give, for \(u=\Lambda\mu\),
\[
 0\le s\le u,\qquad 0\le EN^2\le2u-s.
\]
Cauchy–Schwarz and \(2\sqrt{2uv}\le v+2u\), respectively \(2\sqrt{2uv}\le v/2+4u\), give
\[
 \mathfrak R^+\le2v+2u,\qquad
 v\le2\mathfrak R^++10u.
\]
No sign of \(\mathfrak R\), multihit domain monotonicity, or conditional FKG is needed. For a single deterministic seed, \(A_*=\mu\) and \(\mathfrak R=-\mu^2\), so its positive-part convention matters.

In CK's application the conditioning is on both the complete charge-zero record \(\alpha\) and the **entire realized optional seed set T**. Thus
\[
 v_{\alpha,T}=\operatorname{Var}(A_*\mid\alpha,T)
\]
measures the remaining vacuum randomness. It does not include fluctuations of the coarser source/core conditional means. SX gives
\[
 E_{\alpha,T}[\Lambda_\alpha\mu_{\alpha,T}]
 \le C\chi_R^2.
\]
The two comparison inequalities therefore make the two remaining-current budgets equivalent:
\[
 E_{\alpha,T}\mathfrak R_{\alpha,T}^{+}=O(\chi_R^2)
 \quad\Longleftrightarrow\quad
 E_{\alpha,T}\operatorname{Var}(A_*\mid\alpha,T)=O(\chi_R^2).
\]
Both sides are still open. Even their eventual proof would leave the separately identified coarser conditional-mean fluctuation budget to be controlled for a full mass square. This is the useful new reformulation adopted from RC15; no bound is inferred from its being an equivalence.

## 4. All fixed-R moments are compatible with an open scale budget

For the same nonnegative Schwartz self-source and fixed real R, let
\[
 W_R=\sum_z f(z/R)<\infty .
\]
RC applies VC's finite exponential inequality using the common trace bound \(\Lambda\le W_R\) and \(s=1/(2W_R)\). Since \(M_n\le W_R\) pointwise in each finite outer box,
\[
 E_n\exp\!\left(\frac{A_{*,n}}{4W_R}
                   -\frac{M_n}{2W_R}\right)\le1,\qquad
 \sup_n E_n e^{A_{*,n}/(4W_R)}\le e^{1/2}.
\]
For every fixed \(0<p<\infty\),
\[
 \sup_{x>K}x^p e^{-x/(4W_R)}\longrightarrow0
\]
as \(K\to\infty\), so the p-th powers are uniformly integrable over **outer boxes at this fixed R**. Pointwise drift convergence on complete finite records and the retained countable-record total-variation convergence then imply
\[
 E_n A_{*,n}^p\longrightarrow E A_*^p<\infty.
\]
The boundary exponential itself passes by nonnegative Fatou; no expectation convergence or uniform integrability for that exact exponential is asserted.

This is a legitimate new fixed-scale statement. It is not a uniform bound for \(A_*/\chi_R\). Choosing the better common spectral bound \(L_R=C_f\chi_R\) instead gives only
\[
 E_n e^{A_{*,n}/(4L_R)}
 \le \exp\!\left(\frac{W_R}{2L_R}\right),
\]
whose right side is not known uniformly bounded in R. In particular one cannot infer \(E A_*^2=O(\chi_R^2)\). All limits keep R fixed before outer-volume exhaustion and preserve the full noncompact self-source; no simultaneous large-source/volume limit is substituted.

## 5. Why this does not replace either FH or LQ

| Object or statement | Law and stopping rule | Established scope after this intake |
|---|---|---|
| RC complete predictable cost \(A_*\) | CK original experiment conditioned on physical E4, then charge-zero record and complete optional seeds; explore every seed component | All finite positive moments exist and converge at fixed R. Susceptibility-scale conditional cost variance and full mass square remain open. |
| FH prediction charge \(\mathcal C\) | Original unconditioned NS experiment \(Q_w\), two genuine residual vacuum currents; stop at the first successful contact of the two cores | \(E_{Q_w}\mathcal C^k\le k!\delta_w\), with the corresponding dimensionless exponential bound, remain unchanged. No critical positive lower mean has been proved. |
| FH first-success observer cost \(B_*\) and captured mass \(Y_*\) | Same first-success stopping; observer supported on the target core | The proved \(L_R\asymp\chi_R\) normalized moment bounds concern the stopped cost and one first captured component. They do not bound the complete RC cost or the full physical collision mass. |
| LQ positive conditional mass/core and total-odd windows | Same original source experiment, conditioned on E4; original vacuum deletion generator and positive semigroup | The direct Laplace lower-quantile theorem remains proved without a physical mass second-moment premise. Its unconditioning still retains \(\delta_R\). |

The first-success stopping mechanism in FH has at most one success and charges each reached step by a quantity at most its success probability. That is the hypothesis behind its factorial moment estimate. RC's all-components continuation has no such one-success compensator and its complete cost cannot be silently substituted for \(\mathcal C\) or \(B_*\).

Conversely, LQ obtains a lower quantile by integrating a positive semigroup inequality for the collision mass Laplace transform. It does not require RC's remaining-current cost-variance budget. The fact that RC does not solve that budget does not reopen the already proved conditional quantile. The joint LQ/FH window in the earlier [late intake](batch-15-native-late-intake.md) remains a bound involving a **bounded first-success prediction charge**, not a full mass-square claim.

The frozen [FH manuscript](../work/native-first-hit-prediction-cost-batch15.md), [RT manuscript](../work/native-prediction-reverse-tree-batch15.md) and earlier LQ intake have not been changed by this intake. No reviewer or author role is reassigned.

## 6. Bounded outcome

Adopt RC6–RC15 with the exact retained law and fixed-R scope as a useful source-level comparison and moment-passage result. Do not mark either susceptibility-scale budget as closed. Do not restore a second-moment prerequisite for the LQ conditional quantile. No numerical experiment, fresh graph search, additional research branch, remote write, Forum post or frozen-ledger edit was made for this bounded task.

The missing lower control of the original normalized connected four-point amplitude, and the full non-Gaussian conformal scaling-limit goal, remain unresolved. The frozen native15-sources.json remains 16411 bytes /338 LF, SHA-256 a39e9c77de1b4abc6972f445276d1bc9521c2bb7d95daf84994df82f6086f325. This addendum and its separate scratch source record preserve the late intake without silently expanding that ledger's freeze.
