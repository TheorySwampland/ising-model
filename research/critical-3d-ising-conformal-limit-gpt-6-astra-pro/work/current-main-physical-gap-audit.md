# Refreshed actual-model interfaces and the original amplitude gap

Research date: 2026-10-08 (Asia/Shanghai). Unit **Ising 3.3.1**.
This is a source-specific continuation audit after the support/count
publication **e539912cf0114839dc64fb69c521e57ed8b36bd0**. The mathematical
peer checkpoints are **a3514b234d3ada80f3469226d35216fef4c38659** and
**13d0dd206b88245b66a407fcfb481aabb251136d**; the latter contains
3.3.2 batch 23 at 41f8ddf40f30c53f0d0038459e74b143c112a009.
The archive-only c1e30477 material was read only in the ranges specified
below. No peer unit was edited. All original O1–O5 remain open.

The [source record](../input/sources/current-main-physical-gap-audit.json)
pins the precise author/review files and the complete independent intake
notes. Statements in those archived notes about scratch-only execution
describe the reviews when performed. Publication-only EOF adjustments
and exact reviewed identities are documented in the source record.

## 1. Conventions and what the new intake changes

For the original full Gaussian source, write
\(B_N=-\kappa_4(M_g)/V_g^2\). Our fixed opposite-source half-defect is
\(\delta_R=-\kappa_4(M_{u+v})/(2V_{u+v}^2)\). The earlier
[positive-source comparison](positive-source-clock-and-defect-adoption.md)
gives \(c_w B_R\le\delta_R\le C_w B_R\) on the same sufficiently large
real scales. It compares these scalars, not their component laws,
observation sigma-fields or covariance normalizers.

The two observation norms must also remain distinct. The full-bulk
norm in BG/CG/RT is \(\lambda_N^{\rm bulk}=F_g(0)\). The compact-plane
norm in CR/BL/PS is
\(\lambda_N^{\rm plane}=\|\sqrt{\rho_N}G^{\rm plane}\sqrt{\rho_N}\|\).
The similarly named small parameters in those proofs are not interchangeable.

The most consequential correction to the immediately preceding frontier
is this: **the additive full-mask linear-comparison error is no longer
an obstruction to a relative self-source cubic comparison.** It remains
a term in the older BG formula, but the newer CG proof avoids it by
working in the original complete mask experiment. The positive original
amplitude remains unproved.

## 2. Complete-mask self-source gain: the stronger current statement

[CG1–CG34 at 41f8ddf4](https://github.com/TheorySwampland/ising-model/blob/41f8ddf40f30c53f0d0038459e74b143c112a009/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/complete-mask-cubic-gain.md)
keeps the full Gaussian source, its original variance, and the independent
mask with \(t_x=\alpha w_x/\lambda^{\rm bulk}\),
\(\pi_x=t_x/(1+t_x)\). Its baseline is the complete mask-dependent
linear projection \(L_{\mathscr B}\). Only a cubic addition is switched
off on a covariance-defined bad mask; the baseline still sees every
original observation.

For one particular mask-dependent cubic predictor, the exact gain is
\(\mathfrak G_{N,\alpha}=b^2/S\). There exist fixed \(c,C,\alpha_0>0\)
and \(N_0\), independent of \(\alpha\), such that

\[
 c\alpha^3B_N^2\le \mathfrak G_{N,\alpha}
                  \le C\alpha^3B_N^2,
 \qquad N\ge N_0,\quad 0<\alpha\le\alpha_0.                 \tag{F1}
\]

The full conditional three-forced-site estimate is essential: an
unconditional high-probability mask event would not by itself retain
the fourth tensor after inverse inclusion weights. The proof permits
one nearby neighbor, bounds all far row contributions, and keeps all
repeated-mark correction terms. The inherited weak Binder lower rate
absorbs the remaining \(O(\gamma_N)\) correction; it is not a positive
macroscopic Binder lower bound. Finite top-degree coercivity supplies
the lower variance bound, with its original 3.3.3 attribution retained.

For \(\alpha_N=N^{-1/4}\), this is not a rare-three-observation experiment:
the mean observation count is at least \(cN^{3/4}\), while each raw
unbiased-record coefficient tends to zero. CG also gives
\(|b/B_N+1|\le C N^{-1/4}\log(2+N)\). It does not assert an exact
leading variance constant on that schedule.

The separate
[RT theorem at 41f8ddf4](https://github.com/TheorySwampland/ising-model/blob/41f8ddf40f30c53f0d0038459e74b143c112a009/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/rare-three-site-selfsource-calibration.md)
uses \(\alpha_N=N^{-6}\), a different particular cubic, and a mean
observation count tending to zero. For
\(\mathcal R_N=6r_N^{-3}\alpha_N^{-3}\mathfrak G_N\), it proves

\[
 \left|\frac{\mathcal R_N}{B_N^2}-1\right|
       \le C N^{-1/4}\log(2+N).                            \tag{F2}
\]

The relative error is integrable in logarithmic scale. The leading
contribution really comes from rare three-site masks; it is not a
uniformly bounded-variance observation limit.

Only the lower bound in F1/F2 transfers automatically to the complete
cubic optimum and complete posterior. Their upper bounds apply to the
stated trial. Conversely, a lower bound for some different predictor
or for the full posterior advantage is not automatically a lower bound
for this calibrated trial. Both results allow \(B_N\to0\).

The older
[BG theorem](https://github.com/TheorySwampland/ising-model/blob/a3514b234d3ada80f3469226d35216fef4c38659/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/bulk-gaussian-reveal-calibration.md)
remains correct: \(|\mathcal S_N(N^{-1/6})-B_N^2|\le CN^{-1/6}\)
for its Gaussian-resolvent-based predictor and full linear benchmarks.
The [a351 intake](../input/peer-audits/new-batch22-a351-independent-audit.md)
records that proof's exact absolute-error scope. Its description of that
particular error must not be read as a current impossibility of the
stronger CG construction.

## 3. Normalized four-point spread is a geometric restriction, with its bias retained

The independently checked
[MS theorem at a351](https://github.com/TheorySwampland/ising-model/blob/a3514b234d3ada80f3469226d35216fef4c38659/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/normalized-fourth-macroscopic-spread.md)
proves that on a set of real scales of lower logarithmic density at
least \(5/12\), the defect-weighted endpoint law has at least \(1/128\)
mass on \(U_N\ge1\). The constants follow from the credited mean interval,
the exact discrete common-center factor, and a uniform exponential
source tail. At least one normalized positive fourth-kernel tangent
therefore has mass off the full four-point diagonal.

Proper partial diagonals remain allowed. The good density set need not
intersect a specified Gaussianizing subsequence or our selected
susceptibility radii. The extra statement on a Gaussian first correction
uses a full-tail \(B_N\to0\) hypothesis, not merely one vanishing subsequence.

There is a useful exact way to display the source-law distinction.
Let \(\mu_{\rm pair,N}\) be the original law of two independent Gaussian
source endpoint pairs, and let \(\mathcal R(x_1,x_2;x_3,x_4)\in[0,1]\)
be the physical two-current meeting factor in
\(K_4=2G_{12}G_{34}\mathcal R\). With
\(\bar\delta_N=B_N/2\), switching gives

\[
 \frac{d\Pi_N}{d\mu_{\rm pair,N}}
       =\frac{\mathcal R}{\bar\delta_N},
 \qquad E_{\mu_{\rm pair,N}}\mathcal R=\bar\delta_N,
 \qquad
 D(\Pi_N\|\mu_{\rm pair,N})\le\log(1/\bar\delta_N).          \tag{F3}
\]

The last inequality follows by integrating the logarithm of the bounded
density. It is an elementary scope check, not a new critical entropy
estimate. Its right side is of the same order as the logarithm in the
needed count-entropy condition. No little-o rate or common channel to
our \(Q_{uv}/Q_p\) component-count experiment has been established.
Dividing out the amplitude to obtain a spread probability does not
give an absolute amplitude lower bound.

## 4. Actual posterior results: stronger target scope, bounded useful intensity

The complete
[CR intake](../input/peer-audits/covariance-row-pruning-audit.md)
checks the full actual-law, all-real-scale covariance-row pruning proof
and its review. No P/R or field-limit hypothesis is needed. Its
retained marginal has uniformly contracting conditional influences
on every mask, and its posterior and record budgets have vanishing
error at small fixed covariance-adapted intensity.

The newer
[BL/PS intake](../input/peer-audits/13d0-posterior-scope-audit.md)
requires two further updates:

* BL preserves Lipschitz and fixed-polynomial **target** posterior means.
  It also preserves the entire conditional law of a declared countable
  normalized target family in a fixed compact-product weak metric.
  This is stronger than preserving a prescribed finite list of means.
  It still requires fixed small \(\alpha\), and is neither total
  variation of microscopic experiments nor a theorem about the optimal
  raw spin-polynomial degree of a predictor.
* PS combines the already credited SL/CR/SO mechanisms into an exact
  energy sandwich for arbitrary \(\alpha>0\). For positive targets,
  with \(P\) the complete reveal posterior energy, \(Q\) the complete
  mask-linear energy, and \(q_G\) the matched Gaussian-noise **linear**
  energy,

\[
 q_G\le Q\le P\le(1+\alpha)q_G,\qquad
 0\le P-Q\le P-q_G
       \le\min\{\alpha q_G,\alpha^2 V/(1+\alpha)\}.         \tag{F4}
\]

This holds at every defined real scale. It does not compare the
two experiments' complete nonlinear posteriors. Signed targets need
the stated absolute-source envelope, rather than the positive-source
relative sandwich.

The same finite spectral argument applies to the full-bulk CG mask:
\(\pi_x\le\alpha w_x/\lambda^{\rm bulk}\) and the BG weighted covariance
contraction give \(\|\sqrt\Pi G\sqrt\Pi\|\le\alpha\). First restrict
observations to a finite window; at fixed \(N,\alpha\) the full mask
is almost surely finite and the normalized source is in \(L^2\).
Conditional-expectation convergence passes its full posterior energy,
and the finite mask inverses pass as in CG/BG. Thus for the same
full-bulk experiment with \(V=1\), F1 and F4 give

\[
 c\alpha^3 B_N^2\le P_N-Q_N
                 \le P_N-q_{G,N}
                 \le\frac{\alpha^2}{1+\alpha},
 \qquad N\ge N_0,\quad0<\alpha\le\alpha_0.                 \tag{F5}
\]

This direct combination has compatible source laws and full baselines.
Its \(O(\alpha^2)\) upper scale leaves room for an \(\alpha^3B_N^2\)
signal; it supplies no positive lower bound independent of \(B_N\).

For our growing plane horizon, the selected covariance envelope gives
\(\lambda_R^{\rm plane}a_R\asymp_L1\).
Since \(\delta_R\ge cR^{-3/2}\) and \(a_R\le CR^{-1/2}\),

\[
 T_Ra_R\le CR^{-111/224}\to0,\qquad
 \alpha_{\rm effective}\asymp_LT_R\to\infty
 \quad\hbox{if }\delta_R\to0.                             \tag{F6}
\]

Consequently BL's small-intensity condition does not cover that
window. PS is valid there as an inequality, but its bound does not
tend to zero. Subdividing the time into small intervals would require
a separate conditional accumulation and optimizer estimate.

## 5. Conditional prediction and the defect unit retain different laws

The complete
[unit-2/defect intake](../input/peer-audits/a351-defect-and-conditioned-prediction-audit.md)
checks the new unit-2 (39)–(49) and their matching review. The original
author/review prefixes adopted earlier are byte-identical in the
new files; the current source pins preserve both old and new identities.

The microscopic Gaussian-site complete cubic gain has a vanishing
original-defect upper bound on its stated selected-scale window.
The conditional linear-mask comparison also survives arbitrary finite
signed site fields and pins, while retaining the actual conditional
covariance \(C\) and diagonal variance \(D_v\). Neither comparison
lower-bounds the remaining nonlinear variance or controls cumulative
motion of later optimizers. A full Gaussian-site cubic coefficient
class is not silently changed to a mask-dependent cubic class.

The defect unit's special spatial fold has a valid allocation FKG
proof and an \(O(n^{-2})\) vector correlation bound without a partition
ratio loss. It uses two identical ferromagnetic layers with signed
on-site rungs; its allocation law is not our current-component law.
The associated contact limit and displacement non-tightness concern
one auxiliary line component. The full bulk-bridge proof still needs
four fixed smooth bulk legs with a nonzero limiting fourth amplitude.
The separately developed scalar line CLT/all-moment program was
located but not fully re-audited for this intake.

The later c1e30477 failed-amplitude archive was read only in the
sections identified in the CR intake. Its capacity lower-comparison
failure is consistent with the distinction between positive prediction
energy and physical covariance loss. That bounded read is not another
whole-proof certification.

## 6. Decision for the original problem

The [published low-branching budget](low-branching-support-budget.md)
and [count reduction](contact-count-entropy-reduction.md) are unchanged.
The high branch-density family has asymptotically full original bulk
probability, while its original-plane-reference count entropy remains
uncontrolled. The conditional horizon theorem still requires

\[
 H_{\rm dense}(R,L)=o(\log(1/\delta_R))
 \quad\hbox{for every fixed }L.                           \tag{F7}
\]

Even F7 gives only cross-clearing and, for reflection-matched
\(v=\theta u\), the stated complete-plane linear cross recovery.
A separate positive physical/nonlinear or reflected gap is needed
for non-Gaussianity. The accepted two-component exterior cost and
this single-component count entropy remain distinct.

The current direct observation coordinate may now use F1/F2; a missing
relative mask-comparison theorem is no longer a reason to delay that
route. The actual unresolved task is a nonvanishing original fourth
or compatible original physical response, or an averaged source-law
estimate that supplies a needed original interface. Further fixed-topology
exclusions and the already-divergent relaxed all-tree sum are not the
next research step.

The fixed pure-power normalization, unique full Schwartz field limit,
remaining full OS conjunction and special conformal covariance retain
their separate O1/O2/O4/O5 obligations. None is inferred from an
amplitude-normalized tangent or an observation-calibration theorem.
