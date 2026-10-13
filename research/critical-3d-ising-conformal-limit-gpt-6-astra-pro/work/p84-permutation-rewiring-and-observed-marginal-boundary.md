# P84 — Finite permutation rewiring and observed marginal boundary

**Unit:** Ising 3.3.1. **Date:** 2026-10-13 UTC. **Status:** closed PRC adoption, prepared for publication. The verified enclosing commit supplies the publication identity. The original problem and O1–O5 remain OPEN.

This batch receives [PRC](permutation-rewiring-cost.md), after its [complete independent review](review-p84-permutation-rewiring-cost.md) and actual author acceptance. It concerns complete microscopic laws under deterministic finite spin permutations. It supplies no new critical exponent, field limit or conformal Ward estimate.

## 1. Exact original law and paid cost

Let \(\mu=\mu^f_\beta\) be the original zero-field nearest-neighbor free Ising state on \(\mathbb Z^3\), \(0<\beta<\infty\), in particular \(\beta=\beta_c\). For a deterministic finite-support permutation \(\pi\), let \(\nu_\pi=(T_\pi)_*\mu\), \(E_\pi=\pi E\), and \(M_\pi=|E\setminus E_\pi|=|E_\pi\setminus E|\). The exact normalized density is

\[
\frac{d\nu_\pi}{d\mu}=e^{B_\pi},\qquad
B_\pi=\beta\!\left(\sum_{E_\pi\setminus E}\sigma_e-\sum_{E\setminus E_\pi}\sigma_e\right),
\qquad \mu e^{B_\pi}=1.
\]

PRC3 is the elementary change-of-variables fact underlying prior local exchange identities; no new Ward identity is credited to this generalization.

The new PRC5–16 proof conditions on the true exterior of a selected induced matching of lost edges. The original two-spin conditional law has a nonzero odds-ratio determinant; the image-graph conditional law is a product. External fields remain bounded but are not set to zero. At least \(M_\pi/312\) separated witnesses are available in the union graph of degree at most twelve. Disintegration retains both actual exterior laws.

For the explicitly displayed \(c_\beta>0\), the resulting bounds are

\[
e^{-\beta M_\pi}\le\mathfrak a(\mu,\nu_\pi)\le e^{-c_\beta M_\pi},
\qquad \|\mu-\nu_\pi\|_{\rm TV}\ge1-e^{-c_\beta M_\pi},
\]
\[
2c_\beta M_\pi\le D(\mu\Vert\nu_\pi),D(\nu_\pi\Vert\mu)\le2\beta M_\pi.
\]

The inequalities include \(M_\pi=0\). Full-law TV convergence to zero along this deterministic finite-permutation class forces the identity eventually. The proof uses finite Gibbs and information identities at fixed support, followed by the prescribed free outer limit. No critical power law or one-bump moment premise is used.

## 2. Why this is not a field obstruction

Inside \(C_R=[-R,R]^3\cap\mathbb Z^3\), take the quarterturn \((x_1,x_2,x_3)\mapsto(-x_2,x_1,x_3)\), and fix the exterior. The exact changed-edge count is

\[
M_{\pi_R}=6(2R+1)^2-2,\qquad R\ge1.
\]

The complete spin laws separate in TV as \(R\to\infty\), and both entropies have area order. Nevertheless each entire interior and exterior **unconditional** marginal is exactly unchanged. Interior equality follows from global cubic symmetry; exterior equality holds pointwise. Conditional interior laws given the exterior and mixed inside/outside observations are not asserted equal.

Every finite vector of field probes sampled inside this cube thus has the same law under the two measures, including the prescribed normalization \(c a^{3-\Delta}\), without assuming a field limit. A full microscopic TV/entropy lower bound cannot be pushed through observation. Positive mixtures of permutations likewise do not inherit the individual lower bounds.

## 3. Credit and completed reception

Plane is the sole PRC author; b supplied one complete noncontributor, nonblind review. Prior adjacent roles are disclosed. The author accepted the review at 04:57:03.736587 UTC, with no mandatory or optional mathematical revision, repair, added hypothesis or unresolved objection. Root supplied task/source constraints and reception, contributed no PRC proof or repair, and adds zero votes.

Root personally read fourteen current author/review/actual-acceptance core objects, 2,427 LF, and fifteen complete comparison source bodies, 4,308 LF. Fifteen fresh complete API bodies at fixed commit 2357f8fbbbb5468d89aedec30daad9b3ff01d0c1 matched. BW, LW, local exchange, geometric calibration, finite twist, microscopic-record transport, special-conformal flux and projected Ward retain their prior credit and precise hypotheses. Their quantitative estimates and external-paper chains are not inputs of the self-contained PRC proof.

Frozen texts retain historical pending statements. Canonical mathematical texts remain exact, with zero link changes. Additional custody identities do not become semantic readings. Root guards have an explicit finite scope and do not recursively open unrelated targets in earlier guard lists. The actual P83 publication receipt is preserved; no P83 Forum post is claimed.

## 4. Remaining research

The original fixed-power full-real-mesh limit, non-Gaussianity, scalar OS and clustering, separated smooth correlations and all allowed Möbius transformations remain the target. Actual observed signed rearrangement response, a common nonzero stress normalization, trace/virial control and signed SCT shell cancellation remain unpaid.

CWE and ORR undergo separate independent reviews and are not adopted here. The positive-attachment-mass attempt is a failure/deduplication record, not a new payment. Continue those gaps and the pure-power normalization route. This microscopic obstruction and earlier conditional response certificates close no original obligation.

[PRC adoption](../input/sources/permutation-rewiring-cost-adoption.json), [route source](../input/sources/p84-permutation-rewiring-and-observed-marginal-boundary.json), and [formation record](../output/continuation-p84-permutation-rewiring-and-observed-marginal-boundary-2026-10-13.json).
