# Bounded primary-source intake for the inverse-bubble candidate

Unit: Ising 3.3.6. Contributor: endpoint-bridge. This is source verification only, requested for the next research batch. It is not development or review of a weak-observation proof, and is not part of the preceding FK/CMR batch.

**Outcome:** the inspected Duminil-Copin–Panis results do not state the proposed same-source fourth-deficit inequality. They provide two-point/reflected-propagator bounds and critical bubble divergence. The original Aizenman–Graham 1983 theorem-level text could not be retrieved in this bounded window, so its precise comparison inequality remains **unverified here**. No nonexistence or priority conclusion follows.

## Exact comparison being sought

For the original zero-field ferromagnet, use one fixed nonnegative source,
\[
X=\sum_xw_x\sigma_x,\qquad C=\mathbb EX^2,\qquad
F_i=\mathbb E(X\sigma_i),\qquad
\delta=\frac{3C^2-\mathbb EX^4}{2C^2}.
\]
The candidate has the form
\[
\delta\ \ge\ \frac{c}{B_I}
\sum_{i\in I}\frac{F_i^4}{C^2},
\qquad
B_I=\max_{i\in I}\sum_{j\in I}G(i,j)^2,
\]
or a separately specified full finite-graph bubble. This display fixes the question; it is **not proved or attributed** in this intake. The source, propagator law and observer index set must be the same on both sides.

## Duminil-Copin–Panis: directly checked fixed version

Primary document: [arXiv:2404.05700v2 PDF](https://arxiv.org/pdf/2404.05700v2), 10 January 2025; [fixed HTML](https://arxiv.org/html/2404.05700v2). The relevant statements concern the infinite-volume free nearest-neighbour Ising and \(\varphi^4\) states on \(\mathbb Z^d\), with \(d\ge3\) and \(0<\beta\le\beta_c\).

* **Theorem 1.2, PDF p. 4, (1.12):** a lower bound for a reflected sum of two-point products, for \(N_0\le n\le L(\beta)\).
* **Theorem 1.3, PDF p. 5, (1.13):** the pointwise lower bound
\[
G_\beta(0,ne_1)\ge
\frac{c_1/\beta}{
\chi_{4n}(\beta)+n^{d-2}\sum_{k=0}^{4n}(k+2)G_\beta(0,ke_1)}.
\]
* **Theorem 1.8, PDF p. 8:** \(B(\beta_c)=\infty\) for \(d=3,4\).
* **Remark 1.9, PDF p. 8, (1.41):** \(B_{16n}(\beta_c)^2\ge c\log n\) in \(d=3\), and \(c\log\log n\) in \(d=4\).

The nearby two-point estimate has PDF label **(1.40)**; the HTML renders it **(1.41)**. Likewise the quantitative bubble estimate is PDF **(1.41)** but HTML **(1.42)**. Cite the fixed PDF page and number together.

These are lower bounds for propagators or bubbles, not lower or upper bounds for the displayed same-source \(\delta\). Their constants and near-critical scale conditions are not arbitrary finite-graph hypotheses.

## Applicability distinction

The bubble theorem cannot be inserted as an already proved source-loss estimate: none of the directly checked displayed bounds contains \(\delta\), a fourth cumulant, the same-source factors \(F_i^4\), or the finite observer set \(I\).

There is also a denominator distinction. At the actual critical three-dimensional state, a whole-lattice row bubble is infinite by the checked theorem. With a finite observer window, \(B_I\) is a different object. Replacing an infinite or larger whole-volume divisor by this smaller localized divisor would strengthen a proposed lower bound and requires a separate proof. It is not a consequence of bubble divergence. This is a scope and normalization check, not a weak-channel argument.

The previously saved Defect literature interface was used only as a locator for these theorem numbers. The fixed primary PDF/HTML statements and the local equation-number discrepancy were checked directly in this window. No prior unit's broader literature audit was repeated or adopted as a substitute for the primary statements.

## Aizenman–Graham 1983: retrieval boundary

The bibliographic identification was verified through the [publisher record](https://www.sciencedirect.com/science/article/pii/0550321383900536) and the [Princeton institutional record](https://collaborate.princeton.edu/en/publications/on-the-renormalized-coupling-constant-and-the-susceptibility-in-%CF%86/):

M. Aizenman and R. Graham, *On the renormalized coupling constant and the susceptibility in \(\varphi^4_4\) field theory and the Ising model in four dimensions*, **Nuclear Physics B 225(2), 261–288 (1983)**, [DOI 10.1016/0550-3213(83)90053-6](https://doi.org/10.1016/0550-3213(83)90053-6).

The available primary abstract describes logarithmic control of four-dimensional susceptibility and a conditional triviality consequence, with Griffiths–Simon-class extension. It does not specify the finite-source inequality being sought. The publisher full-text/PDF endpoints failed to return theorem text, and the author's publication page supplied no downloadable original. The coordinator confirmed that no original AG83 cache was available.

Accordingly, this intake assigns **no AG83 theorem number, equation number, page-level bound, or inequality direction** to the proposed inverse-bubble estimate. Search results quoting named Aizenman–Graham inequalities in other works were not promoted to a primary theorem audit. In particular, there is no basis here to claim either that AG83 proves the candidate or that it proves its exact reverse.

## Search boundary and handoff

The bounded searches used the exact AG83 title, authors/year, DOI/PII, and “Aizenman-Graham inequality”/“bubble”; they also checked local saved literature locators and the fixed Duminil-Copin–Panis v2 references. Publisher, institutional, author and arXiv sources were preferred. Retrieval was stopped after the coordinator confirmed the absence of a cached original; no additional broad survey was undertaken.

The accepted source input is the explicitly listed Duminil-Copin–Panis scope. AG83 theorem-level verification is a retrieval gap, not a negative mathematical result. Any new finite-graph or actual-critical weak-observation estimate must be proved with its own original source normalizers and observer-domain assumptions. This intake supplies no part of that proof and preserves the contributor's nonparticipant-review role for a subsequently frozen manuscript.
