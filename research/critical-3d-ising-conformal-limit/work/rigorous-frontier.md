# Rigorous frontier for the specified critical state

Checked 2026-09-29. This note separates exact-model theorems, deductions conditional on the target, and results for other models or assumed continuum theories. The search below did not establish the complete target or its negation; it is not an exhaustive claim about every publication.

## Critical-state baseline

For the zero-field nearest-neighbor ferromagnet on \(\mathbb Z^3\), critical spontaneous magnetization vanishes. The hypothesis in Aizenman–Duminil-Copin–Sidoravicius is satisfied because nearest-neighbor couplings are reflection positive and the associated simple random walk is transient. Their appendix proves that vanishing plus-state magnetization is equivalent to uniqueness of the infinite-volume Gibbs state. Thus the specified free state agrees with the plus and minus states at \(\beta_c\); no phase-mixture ambiguity remains. See [1311.1937v3, Corollary 1.3 and Appendix B](https://arxiv.org/abs/1311.1937v3), [archived source](../input/arxiv/1311.1937v3/source/main.tex).

Uniqueness identifies the input measure. It does not establish a field normalization, a continuum law, continuum clustering uniform in the lattice spacing, or additional spatial symmetries.

## Two-point theorem

Write

\[
G(x)=\langle\sigma_0\sigma_x\rangle_{\beta_c}^{\mathrm f},\qquad
q(n)=G(ne_1),\qquad
\chi_n=\sum_{|x|_\infty\leq n}G(x),\qquad
B_n=\sum_{|x|_\infty\leq n}G(x)^2.
\]

Duminil-Copin–Panis [2404.05700v2](https://arxiv.org/html/2404.05700v2), [archived source](../input/arxiv/2404.05700v2/source/mainv3.tex), defines exactly the nearest-neighbor free-volume limit in (1.1)–(1.3). Its relevant statements are:

| Source location | Statement in dimension three | Qualification |
| --- | --- | --- |
| (1.6), (1.7) | \(c|x|_\infty^{-2}\leq G(x)\leq C|x|_\infty^{-1}\), \(x\neq0\) | Classical Simon–Lieb lower bound and infrared/MMS upper bound. |
| Footnote 1 | \(q\) is nonincreasing and \(q(|x|_1)\leq G(x)\leq q(|x|_\infty)\) | No power-law hypothesis. |
| Theorem 1.3 | \(q(n)\geq (c_1/\beta_c)[\chi_{4n}+n\sum_{k=0}^{4n}(k+2)q(k)]^{-1}\) for sufficiently large \(n\) | An unconditional bound involving the same unknown correlations. |
| Theorem 1.5 | \(\eta\leq1/2\) | Assumes the logarithmic critical exponent exists. |
| Theorem 1.8; Remark 1.9 | \(\sum_xG(x)^2=\infty\), and \(B_{16n}^2\geq c\log n\) for \(n\geq2\) | Unconditional at criticality. |

The paper explicitly does not obtain a new explicit pointwise lower power in dimension three. In particular, replacing its result by \(G(x)\geq c|x|^{-3/2}\) is unjustified.

## Consequence for this target

The [exponent obstruction](exponent-obstruction.md) proves directly from the target's smeared second-moment convergence and the lattice inequalities that

\[
\frac12<\Delta_\sigma\leq\frac34.
\]

This is a necessary condition for the exact formulation, without postulating a lattice exponent. Bounded variance of one nonnegative bump forces \(G(x)\leq C(1+|x|)^{-2\Delta_\sigma}\); any \(\Delta_\sigma>3/4\) would make the bubble finite. Positive separated smearing further forces matching lower power bounds and hence \(\eta=2\Delta_\sigma-1\). Concentrating the separated bumps about points on a coordinate axis also recovers the exact axial amplitude from the requested two-point normalization. These deductions were independently checked against the archived MMS statement and Theorem 1.8.

The distinction matters operationally: establishing even a sharp pure-power axial asymptotic is a genuine obligation of this target. Existence of a logarithmic exponent alone would allow slowly varying corrections and would not provide the stipulated constant normalization.

## Gaussianity boundary

Bubble divergence is not a non-Gaussianity theorem. In dimension four, the bubble also diverges, while Aizenman–Duminil-Copin prove Gaussian scaling limits for nearest-neighbor critical and near-critical spin fluctuations. Their proof represents deviations from Wick's rule by random-current connectivity and gains a logarithmic improvement over a tree-diagram bound. See [1912.07973v4](https://arxiv.org/abs/1912.07973v4).

Panis extends Gaussianity to reflection-positive models of effective dimension at least four, including some long-range models in physical dimensions at most three. The effective-dimension hypothesis excludes the present nearest-neighbor \(\mathbb Z^3\) model; the occurrence of “three” in the physical-dimension discussion is insufficient for applicability. See [2309.05797v2](https://arxiv.org/abs/2309.05797v2).

The paper titled *Non-gaussianity of the critical 3d Ising model* computes a four-point quantity using conformal-bootstrap data. It does not construct the specified lattice limit. Its consistency with rigorous correlation inequalities must not be substituted for a uniformly positive continuum connected fourth moment. See [Rychkov–Simmons-Duffin–Zan, 1612.02436](https://arxiv.org/abs/1612.02436).

## Recent-result audit

| Source | Established scope or inspected premise | Effect on this task |
| --- | --- | --- |
| [Panis, 2406.15243v2](https://arxiv.org/abs/2406.15243v2), revised 2025-11-27 | Constructs the FK-Ising incipient infinite-cluster measure in \(d\geq3\) as a limit conditioned on \(0\leftrightarrow x\), using random-current mixing. Its susceptibility asymptotic requires \(d>4\). | The cluster construction applies in three dimensions, but is a conditioned infinite-distance lattice limit, not the requested magnetization-field scaling limit. |
| [Duminil-Copin–Markar–Panis–Slade, 2605.21438v2](https://arxiv.org/abs/2605.21438v2), 2026-05-21 | Random-walk approach to mean-field behavior under explicit assumptions; model applications are above their upper critical dimensions. | An abstract formulation on \(\mathbb Z^d\), \(d>2\), does not verify those assumptions for nearest-neighbor three-dimensional Ising. |
| [Ghosh–Zheng, 2608.06497v1](https://arxiv.org/abs/2608.06497v1) | Bootstrap constraints on continuum CFT data. | No identified exact-model probability-law convergence theorem. See the [input status](../input/current-status.md). |
| [Panis, 2608.24868v1](https://arxiv.org/abs/2608.24868v1), 2026-08-25 | Near-critical mass scaling: Theorem 1.1 requires \(d>4\); Theorem 1.2 treats \(d=4\). | Proposition 3.11 applies in \(d\ge2\), but does not itself extend the mass theorem to dimension three. |
| [Ibañez–Tissier–De Polsi, 2608.25103v1](https://arxiv.org/abs/2608.25103v1) | Conformal Ward identity in a derivative-expansion approximation. | Approximation control of that identity does not establish the target's lattice limit. |

A further result deserves an explicit assumption audit because its title claims certified three-dimensional exponents. Seer Kai's [2026 EPJB article](https://link.springer.com/article/10.1140/epjb/s10051-025-01109-8) exposes appendices despite the subscription restriction on its main text. Appendix A starts with CFT crossing/unitarity and truncation certificates. Appendix B postulates Gevrey bounds and Borel analyticity. Appendix C uses periodic finite lattices, assumed finite-size scaling forms, and concentration bounds with failure probability. These accessible arguments do not derive the exact nearest-neighbor critical free-state exponent or identify its continuum limit. The article's [linked author release](https://www.researchgate.net/publication/397730833_Certified_Three_Dimensional_Ising_Critical_Exponents?channel=doi&linkId=691ce7be1bb5f2388c21c365&showFulltext=true) reports `CB_DEMO=1`, `MC_MODE: surrogate`, and `ACCEPT_STRICT: 0` in its public release notes. The release was not executed. This evidence does not justify using the claimed intervals as proved premises for this unit.

## Mechanism worth pursuing

The [archived mass-scaling source](../input/arxiv/2608.24868v1/source/HighdimIsingExtMagv3.tex), Proposition 3.11, bounds a backbone kernel's coupling derivative from above by backbone weight whose explored edge set contains that edge. This is a one-sided bound, not an absolute derivative estimate. Our direct substitution of \(G(x)\le C(1+|x|)^{-p}\), \(1<p<3/2\), into its folded-current proof gives bulk and boundary majorants of order \(n^{3-2p}\). The core majorant is

\[
n^{-p}\sum_{|x|\le\varepsilon n}G(x)
\le C\varepsilon^{3-p}n^{3-2p}.
\]

A fixed \(\varepsilon\) therefore no longer makes that bound uniformly small. This diagnoses the unchanged proof's limitation, not divergence of the actual observable. The power loss disappears at \(p=3/2\), but the source still supplies no three-dimensional mass theorem. The research lead and an independent reviewer checked these scopes and substitutions against the complete source; its [archive metadata](../input/arxiv/2608.24868v1/metadata.json) records the verified version and checksums.

The subsequent [conditional magnetic mass proof](magnetic-mass-bound.md) avoids this unchanged-proof obstruction by retaining subcritical correlations in the interior term and integrating the actual cooling-depth backbone derivative. Under the explicit three-dimensional power upper bound with \(1<p<3/2\), it gives a correlation length at most \(C Q(h)^{1/D(p)}\), \(Q(h)=m_c(h)/h\), \(D(p)=2p/(5-2p)-(3-2p)>0\), together with the general \(CQ(h)\) bound. The first bound improves the second for \(p>(5-\sqrt5)/2\). At \(p=3/2\), the proved bound is \(C[Q(h)\log(e+Q(h))]^{2/3}\). These are new conditional deductions in this unit, not applications of the source's dimension-four-and-higher main theorems; the boundary exponent and the non-Gaussianity gap remain unchanged.

The reflected-current inequality behind Theorem 1.3 improves the deterministic Simon–Lieb boundary test by applying it to a random set produced from a reflected current. This identifies a concrete source of added information: geometry-dependent sets can retain connectivity information that a box boundary discards. A useful next question is whether a related construction can lower-bound the normalized four-point connectivity event across a macroscopic annulus. The existing two-point inequality alone does not do so.

The incipient infinite-cluster construction supplies another geometric object in the exact dimension. Its mixing argument concerns finitely many local observables under distant conditioning. A proposed use for field non-Gaussianity must additionally control intersections of source-carrying currents with all endpoints separated at the observation scale. Convergence of the conditioned measure by itself gives no positive uniform lower bound for that event.

For a full-limit strategy, two logically separate estimates remain central: control of normalization across scale ratios, and a macroscopic connected fourth moment bounded away from zero after normalization. A pure-power two-point theorem would substantially improve the first but would not settle the second or Möbius covariance. Duminil-Copin's [2022 review, §8.4](https://arxiv.org/abs/2208.00864v1), explicitly separates identifying a candidate CFT from proving convergence of the lattice model to it; the more recent sources audited here do not close that separation.

## Search record

Searches targeted exact-model critical two-point bounds, rigorous non-Gaussianity, exponent existence, random-current developments, and 2025–2026 claims. Primary sources inspected were the archived 2014 continuity paper and 2022 review, the full HTML and archived TeX of 2404.05700v2, the arXiv abstracts/version histories of 2406.15243, 1912.07973, 2309.05797 and 2605.21438, and the exposed publisher appendices of the certification claim. Search hits for numerical exponents, different boundary conditions, long-range interactions, or assumed CFTs were screened for model and quantifier mismatch. No completeness of the literature search is asserted.
