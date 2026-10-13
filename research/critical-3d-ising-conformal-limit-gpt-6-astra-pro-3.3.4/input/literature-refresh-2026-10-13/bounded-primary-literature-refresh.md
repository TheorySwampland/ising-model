# Bounded primary-literature refresh after AE publication

Unit: **Ising 3.3.4**. Actor: **/root/publication_receipt_guard**, now performing a separate external-literature task. The earlier AE publication-transcription check is not a mathematical contribution or an additional proof-review vote. Observed check clock: **2026-10-13 01:45:48 UTC / 09:45:48 Asia/Shanghai**.

## Result and exact scope

This bounded search found **no newly verified external theorem which pays the original nearest-neighbour critical Ising problem's non-Gaussian scaling limit, one fixed anomalous pure power with a unique limit for every positive real mesh, or full Möbius covariance**. This is a statement about the sources actually found and read below, not an exhaustive proof that no other paper exists.

The local original question, [problem.md](../problem.md), was read in full. It fixes the free infinite-volume critical zero-field nearest-neighbour model on \(\mathbb Z^3\), a single exponent and constant, convergence in \(\mathcal S'\) for all real meshes, every real Schwartz mixed moment, the full stated OS properties, a non-Gaussian field, smooth off-diagonal correlations, and covariance including special conformal transformations. This refresh does not weaken any of those quantifiers.

No research proof or peer unit was edited. No external article was independently reviewed in full. The task consisted of web search, opening official arXiv/author pages, reading the explicitly bounded source portions below, and writing this scope record. No mathematical program, simulation, enumeration, CAS, or downloaded executable was run. No theorem below is adopted as a newly completed ancestor audit.

## Recent sources and their actual boundaries

| Source and version observed | Actual personal reading in this task | What the source provides or excludes for this task |
| --- | --- | --- |
| Romain Panis, [Mass scaling of the near-critical Ising model in dimensions \(d\ge4\)](https://arxiv.org/abs/2608.24868v1), submitted 25 August 2026 | Official abstract and submission record; [HTML](https://arxiv.org/html/2608.24868v1) introduction excerpts, definitions (1.16)–(1.17), full statements of Theorems 1.1–1.2 and Corollary 1.4, and the remarks immediately between those statements. No full proofs of these main theorems. | Theorem 1.1 is for \(d>4\); Theorem 1.2 is for \(d=4\). Their near-critical two-point and mass bounds do not include \(d=3\). The introduction also explicitly distinguishes these estimates from proving the full scaling-function ansatz. This supplies no critical 3D field limit. |
| H. Duminil-Copin, A. Markar, R. Panis and G. Slade, [A random walk approach to high-dimensional critical phenomena](https://arxiv.org/abs/2605.21438v2), submitted 20 May and revised 21 May 2026 | Official abstract/version record; [HTML](https://arxiv.org/html/2605.21438v2) selected introduction and §1.2 excerpts, including (1.23)–(1.29), statements of Theorems 1.5–1.7, Assumption II, the displayed proof of Theorem 1.6, and §1.3.1's Ising application. Selected §6.5 definition/proposition excerpts appeared in the source search; no complete application proof or main-theorem proof audit. | The abstract's \(d>2\) is the black-box domain, not an unconditional nearest-neighbour Ising theorem there. Theorem 1.5 stops at \(\beta(\boldsymbol\delta)\); reaching \(\beta_c\) in Theorem 1.6 requires the additional small-error Assumption II. The stated Ising application is explicitly spread-out and \(d>4\). |
| P. Cahen, C. Garban and A. Sepúlveda, [The critical Ising magnetization field can be reconstructed from its +/- interfaces](https://arxiv.org/abs/2610.02064v1), submitted 1 October 2026 | Official abstract and submission/comments record only; no theorem-body or proof reading. | This concerns a planar domain, the planar Ising magnetization field, and nested \(\mathrm{CLE}_3\). The reported reconstruction is recent, but does not construct the original 3D field. The comments say the main results were announced in June 2025. |
| C. Garban and A. Kupiainen, [Energy field of critical Ising model and examples of singular fields in QFT](https://arxiv.org/abs/2502.02554v3), latest revision 24 August 2026 | Official abstract and version record only. | The three announced cases concern planar near-critical Ising, two-dimensional hierarchical Sine-Gordon, and hierarchical \(\Phi^4_3\). The 3D occurrence is a different hierarchical field, and the Ising occurrence is two-dimensional. No transfer to the fixed nearest-neighbour 3D Ising model is supplied by the read abstract. |
| M. Aizenman, [Geometric analysis of Ising models, Part III](https://arxiv.org/abs/2509.02850v3), latest revision 18 September 2025 | Official abstract, comments and version record; [HTML](https://arxiv.org/html/2509.02850v3) table of contents, selected introduction, Theorem 3.1 statement and commentary, and Theorem 9.1's statement with surrounding duality comments. No complete section or proof audit. | The paper identifies itself as a delayed re-edition of Part III of the 1982 programme. Its explicit three-dimensional theorem read here is an off-critical area/perimeter transition for the \(\mathbb Z_2\) lattice gauge model. Broad historical wording about dimensions below four in the introduction is not adopted as a theorem constructing this task's critical 3D Ising limit. |

## Known boundary results rechecked where their wording matters

| Source | Actual reading | Boundary retained |
| --- | --- | --- |
| H. Duminil-Copin and R. Panis, [New lower bounds for the (near) critical Ising and \(\varphi^4\) models' two-point functions](https://arxiv.org/abs/2404.05700v2), revision 10 January 2025 | Official abstract/version; [HTML](https://arxiv.org/html/2404.05700v2) sharp-length definitions and Theorems 1.2–1.3 statements; the statement and displayed short proof of Theorem 1.5; Theorem 1.8 statement and displayed proof, with Remark 1.9. Other source excerpts, including Theorem 1.4, were displayed; no complete paper or main-theorem proof review. | Theorem 1.5 says **if \(\eta\) exists**, then in \(d=3\), \(\eta\le1/2\). It does not establish existence of an exponent, a pure-power amplitude, or non-Gaussianity. Theorem 1.8 gives bubble divergence in \(d=3,4\); this does not reverse the implication from bubble finiteness to Gaussianity. |
| R. Panis, [Triviality of the scaling limits of critical Ising and \(\varphi^4\) models with effective dimension at least four](https://arxiv.org/abs/2309.05797v2), revision 30 April 2025 | Official abstract/version; [HTML](https://arxiv.org/html/2309.05797v2) selected introduction statements, Theorem 1.9 and Corollary 1.11 with definitions (1.30)–(1.31), and Definition 5.1 with its existence qualification. No complete proof review. | The explicit \(1\le d\le3\) critical theorem in the read introduction assumes \(J_{x,y}=C_0|x-y|_1^{-3d/2}\). These are long-range models. “Effective dimension at least four” cannot be inferred from physical dimension three alone or used to replace the original nearest-neighbour interaction. |
| M. F. Paulos, S. Rychkov, B. C. van Rees and B. Zan, [Conformal Invariance in the Long-Range Ising Model](https://arxiv.org/abs/1509.00008v3) | Official abstract/version only. | Its stated all-orders conformal argument is in the epsilon expansion for the long-range model. No nonperturbative construction or identification of the fixed 3D nearest-neighbour lattice limit is extracted from this. |
| M. Reehorst, [Rigorous bounds on irrelevant operators in the 3d Ising model CFT](https://arxiv.org/abs/2111.12093v1) | Official abstract/version only. | The read statement supplies CFT/OPE bounds under stated spectral assumptions. It does not establish that the original lattice spin fields converge to such a CFT, or establish that the spectral assumptions hold for that lattice limit. |

The official [Duminil-Copin publication page](https://unige.ch/~duminil/publi.html) was also opened and the visible recent entries inspected as a discovery aid. Its October 2026 conformal-invariance entries concern planar Potts and six-vertex models. No theorem is adopted solely from a publication-list headline. The page's placeholder arXiv identifiers were not invented or promoted to retrievable papers.

## Search reach and retrieval limitations

Searches used the web tool with arXiv domain restrictions for the mathematical candidates, and official UNIGE/IHES author pages for discovery. Queries included the following actual phrases, with additional equivalent variants combining 2025/2026, non-Gaussianity, scaling limits, conformal invariance and rigorous proof:

- `"Ising" "non-Gaussian" "2026"`
- `"Ising" "scaling limit" "2025" "three"`
- `"three-dimensional Ising" "rigorous" "2026"`
- `"Ising" "non-Gaussianity" "three" 2025 2026`
- `"Panis" "Ising" 2026`
- `"three-dimensional" "Ising" "nontriviality"`
- `"Ising" "conformal invariance" "proof" "2026"`
- `"hierarchical Ising" 2025 2026 scaling non Gaussian`
- `"long-range Ising" "conformal" 2025 2026`
- `"three-dimensional Ising" "scaling limit" "theorem"`
- `"Aizenman" "Geometric analysis of Ising models" "III"`
- `"Ising" "scaling limit" "2026" "uniqueness"`
- `"3D Ising" "bootstrap" "2026" "assumptions"`

Several search hits were inapplicable at the abstract level: sparse random graphs, mean-field feedback systems, two-dimensional quantum or fusion-category models, fuzzy-sphere constructions, and numerical/variational or perturbative work. They were not treated as original-law inputs.

One specifically recent hit, arXiv:2607.07776, had a search result describing high-loop resummation estimates for the 3D Ising universality class. Direct opening of both its unversioned and v1 official abstract URLs returned errors in this tool. It is recorded as **search-snippet only**, not as an opened or verified paper. No mathematical inference in this note depends on it. Search ranking, incomplete indexing, unavailable pages and unpublished work remain outside the coverage of this bounded refresh.

## Continuation implication

No paid external bridge emerged between the current original-law attachment/geometry estimates and a positive macroscopic response. No source read here supplies the fixed anomalous normalization, full real-mesh uniqueness, or Möbius endpoint either. The original problem therefore remains **OPEN** under this refresh; existing unit hypotheses and proof gaps must still be handled directly. The nonapplicable papers above may contain useful techniques, but this note neither transfers them nor certifies such a transfer.

