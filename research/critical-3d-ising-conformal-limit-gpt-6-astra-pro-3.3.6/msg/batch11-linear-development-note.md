# B11 linear-source development and handoff

Unit: Ising 3.3.6. Developer: linear-source contributor. Date: 2026-10-09, Asia/Shanghai.

## Starting boundary

The B10 publication is `334fed705beb3628b100d100db9cda712b7ce2ee`. Root `AGENTS.md`, this unit's complete `ENTRY.md`, `input/problem.md`, and `input/README.md` were read. `AGENTS2.md` was not read. The current full target remains the prescribed critical cubic Ising state, a fixed pure-power normalization, full mesh and Schwartz mixed-moment convergence, non-Gaussianity, the full OS package, and all admissible Möbius maps. The new forest theorem does not complete any of those continuum assertions.

The mathematical inputs actually read were the full B10 logistic source manuscript, the low-dimensional observation proof, the directional Laplace proof, the required original allocation source identities, the prior abstract soft-source information boundary, and the regular-tree threshold note solely to avoid recycling an already settled family. No earlier file was modified. The old tree threshold and long-path limit are not proof premises for the new theorem.

## New mathematical result

Manuscript: [batch11-linear-forest-budget.md](../work/batch11-linear-forest-budget.md).

Mathematical review freeze: `109a26e0f3912989f2551167100f9eae3453a712ba91c834b52401774d028fd3`.

For every finite free zero-field ferromagnetic forest with nonnegative source, retain `K = δ C²`, `F = G w`, `p = F²`, and `c = G ∘ G`. The proved comparison awaiting independent review is

\[
K\le p^Tc^{-1}p\le2K.
\]

The proof first expresses the original four-point Ursell deficit as the maximum of the four-leg response on the tree. Finite tree cancellation turns this maximum into a vertex-minus-edge expression. The explicit precision matrix for `c` has a matching edge expression, and their exact difference is

\[
\mathcal Q=4\sum_e
t_e^2\frac{1-t_e^2}{1+t_e^2}\alpha_e^2\beta_e^2.
\]

The physical nonnegative source supplies the additional positive-charge identity

\[
(c^{-1}p)_i=w_iF_i+
\sum_{j:ij\in E}
t_{ij}\frac{1-t_{ij}^2}{1+t_{ij}^2}\alpha_{ij}\beta_{ij}\ge0.
\]

After multiplication by `F_i²`, this bounds `Q` by half of the precision energy. These are exact finite statements; no asymptotic leaf-source recurrence was used.

Consequences proved in the manuscript are:

* Every admissible diagonal observation matrix satisfies `δ ≥ A/2`.
* Every nonnegative linear allocation statistic of variance at most one has `b_θ² ≤ 2 θ² δ`. Hence the specific weak linear logistic covariance is nonpositive throughout `θ ≤ 1/√2`; at `θ = 1/3` its covariance is at most `−7δ/9`.
* The canonical positive coefficient vector `a_* = c^{-1}p / sqrt(pᵀc^{-1}p)` realizes the full variance-normalized linear-response optimum. At strength `1/3`, its squared binary source signal lies between `4δ/81` and `2δ/9`.

Formal repeated source labels, arbitrary internal or boundary source locations, unequal finite couplings, unobserved vertices, extra vertices with zero source, disconnected forests and omitted zero-coupling edges are all retained. A Gaussian innovation representation is used only to prove the finite inverse-matrix formula, not as a replacement source model.

## Direction changes and failed shortcuts

The original all-graph target `δ ≥ c A` did not close in this development. Several potential replacements were assessed without asserting their unproved premises:

* General association or a covariance Cauchy–Schwarz argument cannot simply compare the even source mode with the odd one. The prior soft-source block example already prevents replacing the physical source by only its monotonicity and moment ceilings. It was read for this boundary, not regenerated or relabeled as an actual Ising counterexample.
* The scalar posterior lattice condition was not retested. B10 already settled the relevant face obstruction, and the fixed weak channel only needs the particular original-source covariance.
* The stronger sign for arbitrary odd bounded observations remains false on the prior physical path family. No part of the forest theorem uses that stronger assertion, and no new path scan or regular-tree threshold scan was performed.
* A pointwise four-distinct-source estimate obtained by summing all observation vertices along a central tree segment can acquire the segment length. The successful proof sums the actual nonnegative rank-one source and retains the vertex-minus-edge cancellation; it does not claim that the old distinct-four-source capacity obstruction has disappeared.
* Extending the forest result by replacing the critical cubic graph with a spanning tree is not justified. All source correlations, the normalizer, the deficit and the allowed observation matrix change. No monotonicity of the precision-energy/deficit ratio under adding edges has been proved.
* The positive source-charge identity is an additional forest fact. It is not assumed for arbitrary positive semidefinite covariance matrices or for arbitrary signed sources.

The exact loss on a graph with cycles remains an independent research problem. The new finite forest inequality provides a controlled base class for that problem and a complete validation of the fixed weak channel in that class.

## Development and review roles

The coordinator suggested testing a universal forest-source comparison after the all-graph route remained unresolved. The coordinator did not supply the precision identity, tree cancellation or edge-energy proof. The linear-source contributor developed all LF statements and sent the coordinator the resulting formulas. This is development provenance and is not counted as independent review.

The first circulated complete freeze was `8adeb4e23f6ccb2dd04f6c9aef6e9af617502283dd7be5fcf7cf822e3148b1ec`. Before independent review began, one paragraph was clarified to construct a tree median by a finite nonreturning walk, explicitly covering the case with no two-versus-two edges. No LF formula changed. The resulting complete freeze is the SHA256 recorded above. Earlier local drafting also repaired a missing equality sign in the displayed posterior covariance; this was a presentation typo before review, not a changed estimate.

The coordinator is arranging a complete nonparticipant review by the spatial contributor after that contributor finishes the separately assigned source-localization review. This note does not preempt its verdict. No computational test is being represented as an independent mathematical review.

## Sources checked and not adopted

A bounded web search looked for primary four-point lower estimates, mixed source cumulant inequalities and Aizenman–Graham-type bounds. Search results included familiar tree-diagram upper bounds for the magnitude of the fourth cumulant and historical references. The attempted University of Minnesota primary PDF endpoint for Aizenman–Graham returned HTTP 403. No searched statement was adopted as a new proof premise; in particular a lower bound on the negative Ursell function is not a lower bound on its magnitude. The resulting manuscript uses the finite independent-edge derivation and the unit's explicitly cited reviewed inputs. No claim of historical priority for the resulting inequality is made.

Relevant searched primary entry points, retained only as retrieval leads, are [Aizenman's publication list](https://aizenman.scholar.princeton.edu/research-articles), [Duminil-Copin–Panis arXiv:2404.05700v2](https://arxiv.org/abs/2404.05700v2), and the [blocked historical PDF endpoint](https://conservancy.umn.edu/bitstreams/027cf34f-bd30-49c4-be62-b4653559e642/download). Their uninspected proofs are not part of LF's dependency list.

## Pending handoff

After independent review, bind its exact mathematical freeze and any subsequent metadata-only hash here. The original full-graph weak linear covariance remains open. No commit or Forum message was made by this contributor; navigation and publication remain with the coordinator.

## LF independent-review receipt

The spatial contributor completed the [full nonparticipant review](batch11-linear-forest-review.md), **PASS for LF1–LF23 and Sections 1–9**, at the exact mathematical freeze `109a26e0f3912989f2551167100f9eae3453a712ba91c834b52401774d028fd3`. No mathematical revision was requested. The complete review was read by the developer; its SHA256 is `067ea99afee7c7930be34da912999d3b887a02ad5a2815390edae5a195b75844`. The forest mathematical manuscript remains byte-for-byte frozen, so its pending status line has not been edited during the later work. This receipt supersedes the pending review status recorded chronologically above.

## A second result developed during the LF review

Manuscript: [batch11-positive-linear-optimization.md](../work/batch11-positive-linear-optimization.md). Complete mathematical freeze: `fb3a172b9bb4442633a90827d2aceb3453db63c3ab8be39ce745699e925d7373`, VO1–VO14 and Sections 1–5.

For every finite symmetric positive-definite entrywise nonnegative matrix c and nonnegative vector s, the three attained values are exactly equal:

\[
\sup_{u\ge0:\,D_ucD_u\preceq I}\sum_i u_i^2s_i^2
=\max_{a\ge0:\,a^Tca\le1}(a^Ts)^2
=\min_{z\ge s}z^Tc^{-1}z.
\]

The KKT condition for a maximizing a, together with a weighted Schur estimate, constructs an admissible diagonal strength vector whose original aligned coefficients equal that optimizer. This does not claim an aligned realization of each individual nonnegative direction. Zero coordinates, reducible c and the all-zero source-response vector are covered. The obstacle minimizer equals s exactly when `c^{-1}s ≥ 0`; this sign is automatic for the physical full-forest response by LF13, and is not assumed on the critical graph.

The third source coefficient is reconstructed for every finite free zero-field ferromagnetic model and passed to the prescribed critical state for fixed summable sources, independently of the forest label. The resulting weak logistic optimum at strength one third lies between `4/81` and `1/9` times the common variational value. At every finite critical observation window the overlap covariance is strictly positive definite by finite energy, so the variational equality applies directly to the actual model.

Combining with the separately reviewed GO5 theorem identifies the same source-signal order for every finitely supported nonnegative variance-normalized linear probe anywhere on the cubic lattice. It does not transfer GO4's additional trace constraint, and it proves no new deficit comparison or spatial nonconcentration bound. The complete direct dependency list and exact hashes are in Section 5 of the manuscript.

The matrix identity, optimizer and obstacle proof were developed independently after LF froze. The coordinator received those formulas afterward, requested a separate manuscript and the explicit GO5 consequence, and suggested scope clarifications. That development interaction is disclosed and not counted as review. The thermal contributor, who did not participate in this new derivation, has received the complete frozen manuscript for independent review. A local temporary filename used before circulation was renamed to the final path; no duplicate manuscript or additional model scan was retained.

## VO independent-review receipt and final handoff

The thermal contributor completed the [full nonparticipant review](batch11-positive-linear-optimization-review.md), **PASS for VO1–VO14 and Sections 1–5**, at the exact mathematical freeze `fb3a172b9bb4442633a90827d2aceb3453db63c3ab8be39ce745699e925d7373`. No mathematical correction or definition clarification was requested. The complete review was read by the developer, including all dependency, finite-support, critical-source and derived-scope checks. Its SHA256 is `ca9fe2468c3bc75336bd32474ff0b5229f8cdce2dc6a8f8af570bdc093fc9be5`.

Both new mathematical manuscripts retain their exact reviewed bytes, including their original pending headers; their completed status is recorded by their separate reviews and these receipts. The thermal review's auxiliary read-only spatial scope check is explicitly not counted as another independent review. No remaining manuscript change is needed from this contributor. The original critical source-deficit comparison and the full continuum target remain open.
